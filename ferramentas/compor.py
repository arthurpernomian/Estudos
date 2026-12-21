#!/usr/bin/env python3
"""Composição em camadas: placa de fundo + personagens, integrados com medidas do quadro de referência.

Uso:
    python3 ferramentas/compor.py CENA.yaml SAIDA.png [--relatorio rel.md] [--sem-integracao]

CENA.yaml (caminhos relativos ao YAML):
    fundo: fundo.png                      # placa sem personagens
    referencia: referencia_plano40.png    # quadro original (para medir os alvos); opcional
    mascara_referencia: mascara_personagens.png   # onde estão os personagens no original
    personagens:
      - {img: bruto.png, caixa: [0.30, 0.27, 0.50, 0.93]}   # caixa (0-1) onde o personagem fica; encaixa pela altura, base no chão
    integracao: {desfoque_fundo: auto, cor_linha: auto, tingir: 0.4, sombra_contato: 0.35}

Personagem: PNG com transparência ou fundo magenta (#ff00ff).
Integração (cada item pode ser desligado com false):
  desfoque_fundo  desfoca a placa até a nitidez dela igualar a do fundo da referência (o original desfoca o cenário 3D)
  cor_linha       troca os contornos quase pretos do personagem pela cor de linha medida nos personagens da referência
  tingir          aproxima a luz e a cor média dos personagens (Lab) da dos personagens da referência (0 = nada, 1 = total)
  sombra_contato  sombra difusa sob os pés
O relatório compara com a referência: nitidez do fundo, contraste de nitidez personagem/fundo, contorno e cor média.
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np
import yaml

W, H = 1920, 1080


def ler(p, alfa=False):
    img = cv2.imread(str(p), cv2.IMREAD_UNCHANGED)
    if img is None:
        sys.exit(f"não abriu: {p}")
    if img.ndim == 2:
        img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
    if alfa:
        if img.shape[2] == 3:
            d = np.linalg.norm(img.astype(np.float32) - np.array([255, 0, 255], np.float32), axis=2)
            a = np.clip((d - 40) * 4, 0, 255).astype(np.uint8)
            img = np.dstack([img, cv2.GaussianBlur(a, (3, 3), 0)])
        ys, xs = np.where(img[..., 3] > 20)
        img = img[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        return img
    return img[..., :3] if img.shape[2] == 4 else img


def cobrir(img):
    h, w = img.shape[:2]; s = max(W / w, H / h)
    z = cv2.resize(img, (int(w * s + .5), int(h * s + .5)), interpolation=cv2.INTER_AREA)
    y0, x0 = (z.shape[0] - H) // 2, (z.shape[1] - W) // 2
    return z[y0:y0 + H, x0:x0 + W]


def nitidez(img, mask):
    """Nitidez das bordas: percentil 95 do |Laplaciano| na região (não é dominada por áreas lisas como o céu)."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    lap = np.abs(cv2.Laplacian(g, cv2.CV_64F))
    return float(np.percentile(lap[mask > 0], 95)) if (mask > 0).sum() > 100 else 0.0


def croma_l(img, m):
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    c = np.hypot(lab[..., 1] - 128, lab[..., 2] - 128)
    return float(lab[..., 0][m].mean()), float(c[m].mean())


def linhas_escuras(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    loc = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 31, 18)
    return cv2.bitwise_and(loc, (g < 110).astype(np.uint8) * 255)


def medir(img, mask_p):
    mask_f = cv2.erode(255 - mask_p, np.ones((15, 15), np.uint8))
    lin = linhas_escuras(img)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    m = mask_p > 0
    return {"nitidez_fundo": nitidez(img, mask_f), "nitidez_personagem": nitidez(img, mask_p),
            "contorno_personagem_pct": float((lin[m] > 0).mean() * 100) if m.any() else 0.0,
            "contorno_fundo_pct": float((lin[mask_f > 0] > 0).mean() * 100),
            "lab_personagem": lab[m].mean(0).tolist() if m.any() else [0, 0, 0],
            "L_personagem": croma_l(img, m)[0] if m.any() else 0.0, "croma_personagem": croma_l(img, m)[1] if m.any() else 0.0,
            "cor_linha": img[(lin > 0) & m].mean(0).tolist() if ((lin > 0) & m).sum() > 50 else None}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cena"); ap.add_argument("saida"); ap.add_argument("--relatorio"); ap.add_argument("--sem-integracao", action="store_true")
    a = ap.parse_args()
    base = Path(a.cena).parent
    C = yaml.safe_load(Path(a.cena).read_text(encoding="utf-8"))
    integ = ({"desfoque_fundo": False, "cor_linha": False, "tingir": 0, "sombra_contato": 0} if a.sem_integracao
             else dict(C.get("integracao") or {}))
    fundo = cobrir(ler(base / C["fundo"]))
    ref = alvo = None
    if C.get("referencia"):
        ref = cobrir(ler(base / C["referencia"]))
        mref = cv2.resize(cv2.imread(str(base / C["mascara_referencia"]), 0), (W, H), interpolation=cv2.INTER_NEAREST)
        alvo = medir(ref, mref)

    # 1. fundo: desfocar até a nitidez da referência
    if alvo and integ.get("desfoque_fundo", "auto") == "auto":
        mfundo = cv2.erode(255 - mref, np.ones((15, 15), np.uint8))
        alvo_n = alvo["nitidez_fundo"]; sig = 0.0
        while nitidez(fundo if sig == 0 else cv2.GaussianBlur(fundo, (0, 0), sig), mfundo) > alvo_n * 1.1 and sig < 12:
            sig += 0.25
        if sig > 0:
            fundo = cv2.GaussianBlur(fundo, (0, 0), sig)
        integ["_sigma_fundo"] = sig

    saida = fundo.astype(np.float32)
    mask_comp = np.zeros((H, W), np.uint8)
    for p in C.get("personagens", []):
        im = ler(base / p["img"], alfa=True)
        x0, y0, x1, y1 = p["caixa"]; bx0, by0, bx1, by1 = int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)
        s = (by1 - by0) / im.shape[0]
        im = cv2.resize(im, (max(1, int(im.shape[1] * s)), by1 - by0), interpolation=cv2.INTER_AREA)
        cor, al = im[..., :3].astype(np.float32), im[..., 3].astype(np.float32) / 255
        # 2. contornos quase pretos → cor de linha medida
        if alvo and alvo["cor_linha"] is not None and integ.get("cor_linha", "auto") == "auto":
            g = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
            peso = np.clip((90 - g) / 50, 0, 1)[..., None]
            cor = cor * (1 - peso) + np.array(alvo["cor_linha"], np.float32) * peso
        # 3. tingir: aproxima luz (L) e intensidade de cor (croma) dos personagens da referência
        t = float(integ.get("tingir", 0.4)) if alvo else 0.0
        if t > 0:
            lab = cv2.cvtColor(np.clip(cor, 0, 255).astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32)
            m = al > 0.5
            if m.any():
                L0, C0 = float(lab[..., 0][m].mean()), float(np.hypot(lab[..., 1] - 128, lab[..., 2] - 128)[m].mean())
                lab[..., 0] += (alvo["L_personagem"] - L0) * t
                k = (alvo["croma_personagem"] / max(C0, 1e-3)) ** t
                lab[..., 1] = 128 + (lab[..., 1] - 128) * k; lab[..., 2] = 128 + (lab[..., 2] - 128) * k
                cor = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
        cx = (bx0 + bx1) // 2; px0 = cx - im.shape[1] // 2; py0 = by0
        # 4. sombra de contato
        sc = float(integ.get("sombra_contato", 0.35))
        if sc > 0:
            sh = np.zeros((H, W), np.float32)
            cv2.ellipse(sh, (cx, by1 - 4), (int(im.shape[1] * 0.42), max(6, int(im.shape[0] * 0.025))), 0, 0, 360, 1.0, -1)
            sh = cv2.GaussianBlur(sh, (0, 0), 9) * sc
            saida *= (1 - sh[..., None])
        # colar
        xa, ya = max(0, px0), max(0, py0); xb, yb = min(W, px0 + im.shape[1]), min(H, py0 + im.shape[0])
        cs = cor[ya - py0:yb - py0, xa - px0:xb - px0]; as_ = al[ya - py0:yb - py0, xa - px0:xb - px0][..., None]
        saida[ya:yb, xa:xb] = cs * as_ + saida[ya:yb, xa:xb] * (1 - as_)
        mask_comp[ya:yb, xa:xb] = np.maximum(mask_comp[ya:yb, xa:xb], (as_[..., 0] > 0.5).astype(np.uint8) * 255)
    out = np.clip(saida, 0, 255).astype(np.uint8)
    cv2.imwrite(a.saida, out)

    if a.relatorio:
        m = medir(out, mask_comp)
        L = [f"# Composição — {Path(a.saida).name}", "", f"Desfoque aplicado ao fundo: σ = {integ.get('_sigma_fundo', 0)}", ""]
        if alvo:
            def lin(nome, k, fmt="{:.1f}"):
                return f"| {nome} | {fmt.format(alvo[k])} | {fmt.format(m[k])} |"
            L += ["| medida | referência | composição |", "|---|---|---|",
                  lin("nitidez do fundo", "nitidez_fundo", "{:.0f}"), lin("nitidez dos personagens", "nitidez_personagem", "{:.0f}"),
                  f"| contraste de nitidez personagem/fundo | {alvo['nitidez_personagem'] / max(alvo['nitidez_fundo'], 1):.1f}x | {m['nitidez_personagem'] / max(m['nitidez_fundo'], 1):.1f}x |",
                  lin("contorno nos personagens (%)", "contorno_personagem_pct"), lin("contorno no fundo (%)", "contorno_fundo_pct"),
                  lin("luz dos personagens (L)", "L_personagem"), lin("intensidade de cor dos personagens (croma)", "croma_personagem"),
                  f"| cor da linha nos personagens | {'#%02x%02x%02x' % tuple(int(v) for v in alvo['cor_linha'][::-1]) if alvo['cor_linha'] else '-'} | {'#%02x%02x%02x' % tuple(int(v) for v in m['cor_linha'][::-1]) if m['cor_linha'] else '-'} |"]
        Path(a.relatorio).write_text("\n".join(L) + "\n", encoding="utf-8")
        print("\n".join(L))


if __name__ == "__main__":
    main()
