#!/usr/bin/env python3
"""Ficha visual por plano: mede e MOSTRA o que define o desenho (linha, sombra, tons, detalhe).

Uso:
    python3 ferramentas/ficha_visual.py VIDEO PLANOS.csv SAIDA_DIR [--planos 1-10]

Para cada plano (quadro do meio, na resolução original do vídeo) gera:
    linhas/plano_NN.png  só o desenho de linhas, na resolução do vídeo (guia de composição para a geração)
    plano_NN.jpg   folha: quadro | mapa de linhas | mapa de tons; 4 recortes ampliados (1:1) das áreas
                   de mais detalhe; e os números abaixo
    atributos.json todos os planos:
      linha_espessura_px (mediana e p90, na resolução do vídeo), linha_cor (hex), linha_cobertura_pct
      niveis_de_tom: quantos tons de luz bem separados existem (picos do histograma de luminância)
      sombra_cor / luz_cor (hex): cor média das áreas mais escuras e mais claras que a vizinhança
      saturacao_mediana_pct, contraste
Os números servem para escrever o prompt com medidas (ex.: "outline 3 px, #1d1f2e"). A folha serve para
você CONFERIR de olho que as medidas descrevem o que se vê. Não é avaliação automática de estilo.
"""
import argparse
import csv
import json
import subprocess
from pathlib import Path

import cv2
import numpy as np


def hexcor(bgr):
    b, g, r = [int(round(x)) for x in bgr]
    return f"#{r:02x}{g:02x}{b:02x}"


def quadro(video, t):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    return cv2.imdecode(np.frombuffer(r.stdout, np.uint8), cv2.IMREAD_COLOR)


def mapa_linhas(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    loc = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 31, 18)
    escuro = (g < 110).astype(np.uint8) * 255
    m = cv2.bitwise_and(loc, escuro)
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))


def espessura(m):
    if m.sum() == 0:
        return 0.0, 0.0
    d = cv2.distanceTransform((m > 0).astype(np.uint8), cv2.DIST_L2, 3)
    # eixo central aproximado: máximos locais da distância
    eixo = (d >= cv2.dilate(d, np.ones((3, 3), np.uint8)) - 1e-3) & (d > 0)
    v = 2 * d[eixo]
    return float(np.median(v)), float(np.percentile(v, 90))


def niveis_tom(img, linhas):
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    L = lab[..., 0][linhas == 0]
    h, _ = np.histogram(L, bins=64, range=(0, 256))
    h = np.convolve(h, np.ones(3) / 3, mode="same")
    picos = [i for i in range(1, 63) if h[i] > h[i - 1] and h[i] >= h[i + 1] and h[i] > 0.02 * h.max()]
    # funde picos muito próximos (menos de 3 caixas)
    unidos = []
    for p in picos:
        if unidos and p - unidos[-1] < 3:
            if h[p] > h[unidos[-1]]:
                unidos[-1] = p
        else:
            unidos.append(p)
    return len(unidos)


def sombra_luz(img, linhas):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    viz = cv2.GaussianBlur(g, (0, 0), 25)
    livre = linhas == 0
    somb = livre & (g < viz - 18)
    luz = livre & (g > viz + 18)
    sc = img[somb].mean(0) if somb.sum() > 50 else np.array([0, 0, 0])
    lc = img[luz].mean(0) if luz.sum() > 50 else np.array([255, 255, 255])
    return hexcor(sc), hexcor(lc), somb, luz


def recortes(img, n=4, lado=300):
    h, w = img.shape[:2]
    e = cv2.Canny(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 60, 140).astype(np.float32)
    integ = cv2.integral(e)
    cand = []
    for y in range(0, h - lado, lado // 3):
        for x in range(0, w - lado, lado // 3):
            s = integ[y + lado, x + lado] - integ[y, x + lado] - integ[y + lado, x] + integ[y, x]
            cand.append((s, x, y))
    cand.sort(reverse=True)
    esc = []
    for s, x, y in cand:
        if all(abs(x - a) >= lado or abs(y - b) >= lado for _, a, b in esc):
            esc.append((s, x, y))
        if len(esc) == n:
            break
    return [(img[y:y + lado, x:x + lado], x, y) for _, x, y in esc]


def folha(img, linhas, somb, luz, attrs, n):
    h, w = img.shape[:2]
    lw = 640; lh = int(lw * h / w)
    a = cv2.resize(img, (lw, lh), interpolation=cv2.INTER_AREA)
    lin = cv2.resize(255 - linhas, (lw, lh), interpolation=cv2.INTER_AREA)
    lin = cv2.cvtColor(lin, cv2.COLOR_GRAY2BGR)
    L = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)[..., 0]
    tons = cv2.applyColorMap(((L // 43) * 43).astype(np.uint8), cv2.COLORMAP_BONE)
    tons[somb] = (tons[somb] * 0.5 + np.array([160, 60, 60]) * 0.5).astype(np.uint8)
    tons[luz] = (tons[luz] * 0.5 + np.array([60, 200, 230]) * 0.5).astype(np.uint8)
    tons = cv2.resize(tons, (lw, lh), interpolation=cv2.INTER_AREA)
    topo = np.hstack([a, lin, tons])
    rs = recortes(img)
    linha2 = np.hstack([cv2.resize(r, (lw * 3 // 4, lw * 3 // 4), interpolation=cv2.INTER_NEAREST) for r, _, _ in rs]) if rs else None
    if linha2 is not None and linha2.shape[1] != topo.shape[1]:
        linha2 = cv2.resize(linha2, (topo.shape[1], int(linha2.shape[0] * topo.shape[1] / linha2.shape[1])))
    txt = np.full((120, topo.shape[1], 3), 255, np.uint8)
    linhas_txt = [f"PLANO {n:02d}  |  quadro | linhas | tons (azul = sombra, amarelo = luz)  |  abaixo: 4 recortes 1:1 de mais detalhe",
                  f"linha: {attrs['linha_espessura_px'][0]:.1f} px (p90 {attrs['linha_espessura_px'][1]:.1f}) cor {attrs['linha_cor']}  cobertura {attrs['linha_cobertura_pct']}%   "
                  f"tons separados: {attrs['niveis_de_tom']}   sombra {attrs['sombra_cor']}   luz {attrs['luz_cor']}",
                  f"saturação mediana {attrs['saturacao_mediana_pct']}%   contraste {attrs['contraste']}   (medidas a {w}x{h})"]
    for i, t in enumerate(linhas_txt):
        cv2.putText(txt, t, (10, 30 + i * 34), cv2.FONT_HERSHEY_SIMPLEX, 0.62, (20, 20, 20), 1, cv2.LINE_AA)
    partes = [txt, topo] + ([linha2] if linha2 is not None else [])
    for y, (cor, nome) in enumerate(((attrs["linha_cor"] or "#ffffff", "linha"), (attrs["sombra_cor"], "sombra"), (attrs["luz_cor"], "luz"))):
        c = tuple(int(cor[i:i + 2], 16) for i in (5, 3, 1))
        cv2.rectangle(txt, (topo.shape[1] - 300 + y * 100, 10), (topo.shape[1] - 210 + y * 100, 60), c, -1)
        cv2.putText(txt, nome, (topo.shape[1] - 300 + y * 100, 85), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (20, 20, 20), 1)
    return np.vstack(partes)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video"); ap.add_argument("planos"); ap.add_argument("saida")
    ap.add_argument("--planos-sel", "--planos", dest="sel")
    a = ap.parse_args()
    sel = None
    if a.sel:
        i, j = (a.sel.split("-") + [a.sel])[:2]; sel = set(range(int(i), int(j) + 1))
    out = Path(a.saida); out.mkdir(parents=True, exist_ok=True)
    todos = {}
    for r in csv.DictReader(open(a.planos, encoding="utf-8")):
        n = int(r["plano"])
        if sel and n not in sel:
            continue
        img = quadro(a.video, (float(r["inicio"]) + float(r["fim"])) / 2)
        if img is None:
            continue
        lin = mapa_linhas(img)
        med, p90 = espessura(lin)
        sc, lc, somb, luz = sombra_luz(img, lin)
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        attrs = {"linha_espessura_px": [round(med, 1), round(p90, 1)],
                 "linha_cor": hexcor(img[lin > 0].mean(0)) if (lin > 0).sum() > 50 else None,
                 "linha_cobertura_pct": round(float((lin > 0).mean() * 100), 1),
                 "niveis_de_tom": niveis_tom(img, lin), "sombra_cor": sc, "luz_cor": lc,
                 "saturacao_mediana_pct": round(float(np.median(hsv[..., 1]) / 2.55)),
                 "contraste": round(float(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).std()), 1)}
        todos[n] = attrs
        (out / "linhas").mkdir(exist_ok=True)
        cv2.imwrite(str(out / "linhas" / f"plano_{n:02d}.png"), 255 - lin)  # desenho de linhas, fundo branco
        cv2.imwrite(str(out / f"plano_{n:02d}.jpg"), folha(img, lin, somb, luz, attrs, n), [cv2.IMWRITE_JPEG_QUALITY, 80])
        print(n, attrs)
    (out / "atributos.json").write_text(json.dumps(todos, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
