#!/usr/bin/env python3
"""Recorta personagens desenhados (com contorno) de um quadro: fecha o contorno, preenche o que fica dentro.

Uso:
    python3 ferramentas/mascara_personagem.py QUADRO.png SAIDA_DIR nome=x0,y0,x1,y1 [nome=...]   (caixas em 0-1)
Gera mascara_<nome>.png, mascara_personagens.png e caixas.json (caixa justa de cada personagem, em 0-1 e em px).
Funciona porque, no estilo de referência, só os personagens têm contorno fechado (o cenário quase não tem linha).
Confira sempre a imagem de conferência: interior sem contorno fechado pode escapar.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ficha_visual import mapa_linhas  # noqa: E402


def mascara(img, caixa, fechar=9, area_min=0.004):
    H, W = img.shape[:2]
    x0, y0, x1, y1 = int(caixa[0] * W), int(caixa[1] * H), int(caixa[2] * W), int(caixa[3] * H)
    l = cv2.dilate(mapa_linhas(img[y0:y1, x0:x1]), np.ones((fechar, fechar), np.uint8))
    h, w = l.shape
    ff = l.copy(); m = np.zeros((h + 2, w + 2), np.uint8)
    for sx, sy in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (0, h // 2), (w - 1, h // 2)]:
        if ff[sy, sx] == 0:
            cv2.floodFill(ff, m, (sx, sy), 128)
    dentro = np.where(ff != 128, 255, 0).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(dentro)
    keep = np.zeros_like(dentro)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] >= area_min * h * w:
            keep[lab == k] = 255
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    # preenche buracos internos (regiões cercadas pela máscara)
    cont, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(keep, cont, -1, 255, -1)
    keep = cv2.erode(keep, np.ones((3, 3), np.uint8))
    out = np.zeros((H, W), np.uint8); out[y0:y1, x0:x1] = keep
    return out


def main():
    quadro, saida = sys.argv[1], Path(sys.argv[2]); saida.mkdir(parents=True, exist_ok=True)
    img = cv2.imread(quadro); H, W = img.shape[:2]
    tot = np.zeros((H, W), np.uint8); info = {}
    for arg in sys.argv[3:]:
        nome, cx = arg.split("="); cx = [float(v) for v in cx.split(",")]
        mk = mascara(img, cx)
        x, y, w, h = cv2.boundingRect(mk)
        info[nome] = {"caixa": [round(x / W, 4), round(y / H, 4), round((x + w) / W, 4), round((y + h) / H, 4)],
                      "caixa_px": [x, y, x + w, y + h]}
        cv2.imwrite(str(saida / f"mascara_{nome}.png"), mk); tot |= mk
    cv2.imwrite(str(saida / "mascara_personagens.png"), tot)
    (saida / "caixas.json").write_text(json.dumps(info, indent=1))
    v = img.copy(); v[tot > 0] = (v[tot > 0] * 0.4 + np.array([255, 0, 255]) * 0.6).astype(np.uint8)
    cv2.imwrite(str(saida / "conferencia_mascaras.jpg"), cv2.resize(v, (960, int(960 * H / W))))
    print(json.dumps(info))


if __name__ == "__main__":
    main()
