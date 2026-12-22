#!/usr/bin/env python3
"""Reaplica os cinco controles a todos os quadros únicos do inventário.

Uso: python ferramentas/testar_lote_imagem.py saida.csv
O resultado é descritivo. O código de saída indica execução, sem ajuste automático de limites.
"""
import csv
import hashlib
from pathlib import Path
import sys
import tempfile
from collections import Counter

import cv2
from teste_verificar_imagem import variantes
from verificar_imagem import verificar

ROOT = Path(__file__).resolve().parent.parent


def referencias():
    with (ROOT / 'validacao/referencias/inventario.csv').open(encoding='utf-8', newline='') as f:
        itens = list(csv.DictReader(f))
    vistos = {}
    for item in itens:
        rel = item['arquivo_no_estudo']
        arq = (ROOT / rel).resolve()
        if not arq.is_relative_to(ROOT) or hashlib.sha256(arq.read_bytes()).hexdigest() != item['sha256']:
            raise ValueError(f"Referência divergente ou fora da pasta. Confira {rel}")
        vistos.setdefault(item['sha256'], arq)
    if len(itens) != 87 or len(vistos) != 53:
        raise ValueError("Inventário da edição 2.10 está incompleto")
    return list(vistos.values())


def ensaiar(saida, refs=None):
    cv2.setNumThreads(1)
    if refs is None:
        refs = referencias()
    resultados = []
    totais = Counter()
    acertos = Counter()
    with tempfile.TemporaryDirectory(prefix='controle-') as tmp:
        p = Path(tmp) / 'controle.jpg'
        for ref in refs:
            img = cv2.imread(str(ref))
            if img is None:
                raise ValueError(f"Imagem ilegível em {ref}")
            for nome, (var, esperado, medida) in variantes(img).items():
                if not cv2.imwrite(str(p), var, [cv2.IMWRITE_JPEG_QUALITY, 70]):
                    raise OSError("Falha na conversão JPEG")
                linhas = verificar(p, ref)
                falhas = [l[0] for l in linhas if not l[5]]
                alvo = next((l for l in linhas if medida and l[0].startswith(medida)), None)
                if medida and alvo is None:
                    raise ValueError(f"Medida ausente no verificador. Confira {medida}")
                passou = not falhas
                correto = passou == esperado and (alvo is None or not alvo[5])
                resultados.append([ref.name, nome, 'passar' if esperado else 'reprovar',
                                   medida or 'todas', 'passou' if passou else 'reprovou',
                                   'sim' if correto else 'nao', ' | '.join(falhas),
                                   *([alvo[1], alvo[2], alvo[3], alvo[4]] if alvo else [''] * 4)])
                totais[nome] += 1
                acertos[nome] += int(correto)
    with saida.open('x', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['quadro','controle','esperado','alvo','resultado_geral','corresponde_ao_esperado',
                    'medidas_fora_da_faixa','base_alvo','variante_alvo','diferenca_alvo','tolerancia_alvo'])
        w.writerows(resultados)
    for nome, n in totais.items():
        print(f"{nome} — {acertos[nome]}/{n}")
    print(f"Total descritivo — {sum(acertos.values())}/{len(resultados)} controles com a resposta esperada")


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    ensaiar(Path(sys.argv[1]))
