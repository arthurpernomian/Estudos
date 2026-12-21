#!/usr/bin/env python3
"""Animação 2,5D por código: monta planos a partir de camadas de imagem, com câmera, paralaxe e efeitos.

Uso:
    python3 ferramentas/animar.py CENAS.yaml SAIDA.mp4 [--planos 1-7] [--rascunho] [--marca "TEXTO"]

CENAS.yaml (caminhos relativos ao próprio YAML):
    fps: 30
    tamanho: [1920, 1080]
    tempos: montagem.csv            # colunas plano, duracao (opcional; senão use 'duracao' em cada plano)
    planos:
      - n: 1
        duracao: 2.067              # opcional se houver 'tempos'
        camadas:
          - img: fundo.png          # PNG com transparência, ou fundo magenta (#ff00ff) que vira transparente
            encaixe: cobrir         # cobrir = preenche o quadro | ou x, y (centro, 0-1) e altura (0-1 do quadro)
            profundidade: 4         # 1 = perto da câmera (mexe mais); maior = longe (paralaxe menor)
            anim: {escala: [[0, 1.0], [1, 1.1]], x: [[0, 0.5], [1, 0.55]], rot: [[0, 0], [1, 5]], opac: ...}
            facil: entra_sai        # curva: linear | entra | sai | entra_sai
        camera: {zoom: [[0, 1], [1, 1.12]], x: [[0, 0], [1, 0.02]], y: ..., rot: ..., tremor: {amp: 6, freq: 14, ate: 0.3}}
        efeitos:
          - {tipo: linhas_velocidade, modo: radial|direcional, angulo: 200, qtd: 60, opac: 0.8}
          - {tipo: borrao, angulo: 0, forca: [[0, 0], [1, 40]]}     # borrão de movimento (chicote)
          - {tipo: clarao, opac: [[0, 1], [1, 0]]}                  # flash branco
          - {tipo: nevoa, cor: "#e8dbcf", opac: 0.15}
          - {tipo: brilho, limiar: 200, forca: 0.5}                  # bloom
          - {tipo: lente, x: 0.85, y: 0.1, forca: 0.6}               # reflexo de lente
          - {tipo: impacto, claro: "#eee3cb", escuro: "#1d1f2e", limiar: 120, raios: true}
          - {tipo: grao, forca: 6}
        transicao: {tipo: fusao, quadros: 1}   # entre o plano anterior e este; padrão = corte seco
Keyframes: [t, valor] com t de 0 a 1 dentro do plano. Valores entre keyframes são interpolados pela curva 'facil'.
"""
import argparse
import csv
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
import yaml

CURVAS = {
    "linear": lambda t: t,
    "entra": lambda t: t * t,
    "sai": lambda t: 1 - (1 - t) ** 2,
    "entra_sai": lambda t: 3 * t * t - 2 * t * t * t,
}


def hex_bgr(h):
    h = h.lstrip("#")
    return np.array([int(h[4:6], 16), int(h[2:4], 16), int(h[0:2], 16)], dtype=np.float32)


def valor(k, t, padrao, facil="linear"):
    """k: número, ou lista de [t, v] keyframes."""
    if k is None:
        return padrao
    if not isinstance(k, list):
        return k
    k = sorted(k)
    if t <= k[0][0]:
        return k[0][1]
    if t >= k[-1][0]:
        return k[-1][1]
    for (t0, v0), (t1, v1) in zip(k, k[1:]):
        if t0 <= t <= t1:
            u = CURVAS.get(facil, CURVAS["linear"])((t - t0) / (t1 - t0) if t1 > t0 else 1)
            return v0 + (v1 - v0) * u
    return k[-1][1]


def carregar(caminho):
    img = cv2.imread(str(caminho), cv2.IMREAD_UNCHANGED)
    if img is None:
        sys.exit(f"imagem não encontrada: {caminho}")
    if img.ndim == 2:
        img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    if img.shape[2] == 3:
        a = np.full(img.shape[:2], 255, np.uint8)
        # fundo magenta vira transparente (tolerância larga e borda suavizada)
        dist = np.linalg.norm(img.astype(np.float32) - np.array([255, 0, 255], np.float32), axis=2)
        if (dist < 60).mean() > 0.05:
            a = np.clip((dist - 40) * 4, 0, 255).astype(np.uint8)
            a = cv2.GaussianBlur(a, (3, 3), 0)
        img = np.dstack([img, a])
    img = img.astype(np.float32)
    img[..., :3] *= img[..., 3:4] / 255.0  # pré-multiplicado
    return img


def compor(base, camada, M, W, H):
    w = cv2.warpAffine(camada, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    a = w[..., 3:4] / 255.0
    return w[..., :3] + base * (1 - a)


def efeito(f, e, t, quadro, W, H, rng):
    tipo = e["tipo"]
    if tipo == "borrao":
        forca = int(valor(e.get("forca"), t, 0))
        if forca >= 2:
            k = np.zeros((forca, forca), np.float32)
            k[forca // 2, :] = 1.0 / forca
            R = cv2.getRotationMatrix2D((forca / 2 - .5, forca / 2 - .5), e.get("angulo", 0), 1)
            k = cv2.warpAffine(k, R, (forca, forca)); k /= max(k.sum(), 1e-6)
            f = cv2.filter2D(f, -1, k)
    elif tipo == "clarao":
        o = valor(e.get("opac"), t, 0)
        f = f * (1 - o) + 255 * o
    elif tipo == "nevoa":
        o = valor(e.get("opac"), t, 0.15)
        f = f * (1 - o) + hex_bgr(e.get("cor", "#e8dbcf")) * o
    elif tipo == "brilho":
        lim, forca = e.get("limiar", 200), valor(e.get("forca"), t, 0.4)
        claro = np.clip(f - lim, 0, None)
        f = f + cv2.GaussianBlur(claro, (0, 0), W / 60) * forca * 3
    elif tipo == "grao":
        f = f + rng.normal(0, e.get("forca", 5), (H, W, 1)).astype(np.float32)
    elif tipo == "vinheta":
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2))
        f = f * (1 - e.get("forca", 0.3) * np.clip(d - 0.6, 0, 1))[..., None]
    elif tipo == "lente":
        cx, cy = e.get("x", .85) * W, e.get("y", .1) * H
        forca = valor(e.get("forca"), t, .5) * (0.85 + 0.15 * math.sin(quadro * 0.3))
        cam = np.zeros_like(f)
        for i, (r, a) in enumerate(((W * .05, .9), (W * .012, .45), (W * .022, .3), (W * .008, .45))):
            px = cx + (W / 2 - cx) * i * 0.6
            py = cy + (H / 2 - cy) * i * 0.6
            cv2.circle(cam, (int(px), int(py)), int(r), (230 * a, 245 * a, 255 * a), -1)
        f = f + cv2.GaussianBlur(cam, (0, 0), W / 80) * forca
    elif tipo == "linhas_velocidade":
        o = valor(e.get("opac"), t, .8)
        cam = np.zeros((H, W), np.float32)
        r2 = np.random.default_rng(quadro // max(1, e.get("troca", 2)) + 7)
        for _ in range(e.get("qtd", 60)):
            if e.get("modo", "radial") == "radial":
                ang = r2.uniform(0, 2 * math.pi)
                r0 = r2.uniform(.35, .6) * W
                p0 = (W / 2 + math.cos(ang) * r0, H / 2 + math.sin(ang) * r0)
                p1 = (W / 2 + math.cos(ang) * W, H / 2 + math.sin(ang) * W)
            else:
                ang = math.radians(e.get("angulo", 200))
                y0 = r2.uniform(-.2, 1.2) * H; x0 = r2.uniform(-.2, 1.2) * W
                L = r2.uniform(.2, .6) * W
                p0 = (x0, y0); p1 = (x0 + math.cos(ang) * L, y0 + math.sin(ang) * L)
            cv2.line(cam, tuple(map(int, p0)), tuple(map(int, p1)), 1.0, int(r2.integers(1, 4)), cv2.LINE_AA)
        f = f * (1 - cam[..., None] * o) + 255 * cam[..., None] * o
    elif tipo == "impacto":
        g = cv2.cvtColor(np.clip(f, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)
        m = (g > e.get("limiar", 120)).astype(np.float32)[..., None]
        f = m * hex_bgr(e.get("claro", "#eee3cb")) + (1 - m) * hex_bgr(e.get("escuro", "#1d1f2e"))
        if e.get("raios", True):
            f = efeito(f, {"tipo": "linhas_velocidade", "modo": "radial", "qtd": 90, "opac": 1}, t, quadro, W, H, rng)
    return f


def renderizar(cfg, base, planos_sel, saida, rascunho=False, marca=None):
    fps = cfg.get("fps", 30)
    W, H = cfg.get("tamanho", [1920, 1080])
    if rascunho:
        W, H = W // 2, H // 2
    tempos = {}
    if cfg.get("tempos"):
        for r in csv.DictReader(open(base / cfg["tempos"], encoding="utf-8")):
            tempos[int(r["plano"])] = float(r["duracao"])
    planos = [p for p in cfg["planos"] if planos_sel is None or p["n"] in planos_sel]
    cache = {}
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
                             "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                             "-crf", "18", "-pix_fmt", "yuv420p", str(saida)], stdin=subprocess.PIPE)
    rng = np.random.default_rng(0)
    anterior = None
    acumulado = 0.0
    total_quadros = 0
    for p in planos:
        dur = p.get("duracao", tempos.get(p["n"]))
        if dur is None:
            sys.exit(f"plano {p['n']} sem duração")
        # quadros pelo tempo acumulado, para não deslizar em relação ao original
        ini_q = round(acumulado * fps); acumulado += dur; fim_q = round(acumulado * fps)
        nq = max(1, fim_q - ini_q)
        trans = p.get("transicao", {})
        for q in range(nq):
            t = q / max(1, nq - 1)
            cam = p.get("camera", {})
            zoom = valor(cam.get("zoom"), t, 1.0, cam.get("facil", "entra_sai"))
            cx = valor(cam.get("x"), t, 0.0, cam.get("facil", "entra_sai")) * W
            cy = valor(cam.get("y"), t, 0.0, cam.get("facil", "entra_sai")) * H
            crot = valor(cam.get("rot"), t, 0.0, cam.get("facil", "entra_sai"))
            tr = cam.get("tremor")
            if tr and t <= tr.get("ate", 1.0):
                dec = 1 - t / tr.get("ate", 1.0) if tr.get("decai", True) else 1
                amp = tr.get("amp", 6) * dec * (W / 1920)
                cx += amp * math.sin(q * tr.get("freq", 14) * 0.7)
                cy += amp * math.cos(q * tr.get("freq", 14) * 0.9)
            f = np.zeros((H, W, 3), np.float32)
            for c in p.get("camadas", []):
                chave = c["img"]
                if chave not in cache:
                    cache[chave] = carregar(base / chave)
                img = cache[chave]
                ih, iw = img.shape[:2]
                a = c.get("anim", {}); fc = c.get("facil", "entra_sai")
                prof = c.get("profundidade", 1.0)
                if c.get("encaixe") == "cobrir":
                    s0 = max(W / iw, H / ih)
                    px, py = W / 2, H / 2
                else:
                    s0 = c.get("altura", .5) * H / ih
                    px, py = c.get("x", .5) * W, c.get("y", .5) * H
                s = s0 * valor(a.get("escala"), t, 1.0, fc)
                px = valor(a.get("x"), t, px / W, fc) * W
                py = valor(a.get("y"), t, py / H, fc) * H
                rot = valor(a.get("rot"), t, 0.0, fc)
                # câmera com paralaxe: longe mexe menos
                z = 1 + (zoom - 1) / prof
                qx = (px - W / 2 - cx / prof) * z + W / 2
                qy = (py - H / 2 - cy / prof) * z + H / 2
                if c.get("encaixe") == "cobrir":
                    # o fundo nunca pode descobrir a borda do quadro: garante escala mínima e limita o deslocamento
                    ang = math.radians(abs(rot + crot / prof))
                    s = max(s, s0 * (1 + math.sin(ang) * 1.2) / z)
                    meia_w, meia_h = iw * s * z / 2, ih * s * z / 2
                    qx = min(max(qx, W - meia_w), meia_w)
                    qy = min(max(qy, H - meia_h), meia_h)
                M = cv2.getRotationMatrix2D((iw / 2, ih / 2), rot + crot / prof, s * z)
                M[0, 2] += qx - iw / 2; M[1, 2] += qy - ih / 2
                op = valor(a.get("opac"), t, 1.0, fc)
                camada = img if op >= 1 else img * op
                f = compor(f, camada, M, W, H)
            for e in p.get("efeitos", []):
                f = efeito(f, e, t, total_quadros, W, H, rng)
            if trans.get("tipo") == "fusao" and anterior is not None and q < trans.get("quadros", 1):
                u = (q + 1) / (trans.get("quadros", 1) + 1)
                f = anterior * (1 - u) + f * u
            out = np.clip(f, 0, 255).astype(np.uint8)
            if marca:
                cv2.putText(out, marca, (int(W * .02), int(H * .96)), cv2.FONT_HERSHEY_SIMPLEX, H / 1400,
                            (255, 255, 255), max(1, H // 540), cv2.LINE_AA)
            proc.stdin.write(out.tobytes())
            total_quadros += 1
        anterior = f
    proc.stdin.close(); proc.wait()
    return total_quadros, total_quadros / fps


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cenas"); ap.add_argument("saida")
    ap.add_argument("--planos", help="ex.: 1-7 ou 1,3,5")
    ap.add_argument("--rascunho", action="store_true", help="metade da resolução, mais rápido")
    ap.add_argument("--marca", help="texto no canto (ex.: IMAGENS PROVISORIAS)")
    a = ap.parse_args()
    sel = None
    if a.planos:
        sel = set()
        for parte in a.planos.split(","):
            if "-" in parte:
                i, j = parte.split("-"); sel |= set(range(int(i), int(j) + 1))
            else:
                sel.add(int(parte))
    cfg_p = Path(a.cenas)
    cfg = yaml.safe_load(cfg_p.read_text(encoding="utf-8"))
    n, s = renderizar(cfg, cfg_p.parent, sel, a.saida, a.rascunho, a.marca)
    print(f"{n} quadros, {s:.2f} s → {a.saida}")


if __name__ == "__main__":
    main()
