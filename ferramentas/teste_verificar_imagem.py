#!/usr/bin/env python3
"""Calibração do verificar_imagem.py com alterações conhecidas de um quadro original.

Uso: python3 ferramentas/teste_verificar_imagem.py [QUADRO.jpg]
Espera: leve recorte/recompressão PASSA; saturar, clarear, achatar (sem sombra) e engrossar contornos REPROVAM
na medida certa.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

AQUI = Path(__file__).resolve().parent
PADRAO = AQUI.parent / "producao-visual/recriacao/what-if-1000-pound-weights-min1/referencias-originais/plano_31.jpg"


def variantes(img):
    """Os mesmos cinco controles são usados no ensaio principal e na extensão por lote."""
    h, w = img.shape[:2]
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(float)
    sat = hsv.copy(); sat[..., 1] = np.clip(sat[..., 1] * 1.6, 0, 255)
    plano = cv2.pyrMeanShiftFiltering(img, 12, 40)                     # tira gradientes: imagem "chapada"
    plano = (plano // 48) * 48 + 24
    grosso = img.copy()
    bordas = cv2.dilate(cv2.Canny(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 60, 140), np.ones((5, 5), np.uint8))
    grosso[bordas > 0] = (10, 10, 10)
    return {
        "leve (recorte 92% + jpeg 70)": (cv2.resize(img[int(h * .04):int(h * .96), int(w * .04):int(w * .96)], (w, h)), True, None),
        "saturação x1,6": (cv2.cvtColor(sat.astype(np.uint8), cv2.COLOR_HSV2BGR), False, "saturação"),
        "clareada +45": (cv2.convertScaleAbs(img, alpha=1, beta=45), False, "brilho"),
        "achatada (sem gradiente)": (plano, False, "sombreamento suave"),
        "contornos pretos grossos": (grosso, False, "contorno escuro"),
    }


def executar(ref, tmp):
    img = cv2.imread(str(ref))
    if img is None:
        sys.exit(f"Quadro ilegível ou ausente. Confira {ref}")
    casos = variantes(img)
    falhas = 0
    for nome, (im, espera_ok, medida) in casos.items():
        p = tmp / (nome.split()[0] + ".jpg")
        if not cv2.imwrite(str(p), im, [cv2.IMWRITE_JPEG_QUALITY, 70]):
            sys.exit(f"Falha ao gravar {p}")
        r = subprocess.run([sys.executable, str(AQUI / "verificar_imagem.py"), str(p), str(ref)], capture_output=True, text=True)
        if r.returncode not in (0, 1) or "| medida |" not in r.stdout:
            sys.exit(f"Erro ao comparar {nome}. {r.stderr}")
        ok_ferr = r.returncode == 0
        acertou = ok_ferr == espera_ok and (medida is None or any(l.startswith(f"| {medida}") and "❌" in l for l in r.stdout.splitlines()))
        falhas += not acertou
        print(("✅" if acertou else "❌"), nome, "→", "passou" if ok_ferr else "reprovou",
              "" if medida is None else f"(esperado reprovar em '{medida}')")
    print(f"\n{len(casos) - falhas}/{len(casos)} ok")
    return 1 if falhas else 0


def main():
    ref = Path(sys.argv[1]) if len(sys.argv) > 1 else PADRAO
    with tempfile.TemporaryDirectory(prefix="vimg-") as pasta:
        sys.exit(executar(ref, Path(pasta)))


if __name__ == "__main__":
    main()
