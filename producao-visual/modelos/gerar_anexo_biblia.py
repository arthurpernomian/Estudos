#!/usr/bin/env python3
"""Gera o anexo da Bíblia "Como medir cada fundamento" a partir de producao-visual/modelos/checklist.yaml.

Rodar da raiz: python3 producao-visual/modelos/gerar_anexo_biblia.py
Saída: producao-visual/referencias/estudos/anexo-medicao.md (entra na Bíblia 1.1 como anexo).
"""
import re
from collections import defaultdict
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parents[2]
M = yaml.safe_load((RAIZ / "producao-visual/modelos/checklist.yaml").read_text(encoding="utf-8"))
NOMES = {"C": "Estudo C · Produção de personagens e cenários", "D": "Estudo D · Roteiro e texto",
         "E": "Estudo E · Verificação e identidade", "F": "Estudo F · Limites das ferramentas de IA"}
COMO = {"auto": "🤖 automático", "semi": "🤖+👁 automático + conferência", "manual": "👁 manual"}


def chave(ref):
    ref = ref.strip()
    m = re.match(r"([AB])(\d\d)", ref)
    if m:
        return (0 if m.group(1) == "A" else 1, int(m.group(2)), ref)
    if ref in NOMES:
        return (2, ord(ref), NOMES[ref])
    return (3, 0, ref)


grupos = defaultdict(list)
for it in M["itens"]:
    for ref in it["biblia"].split(";"):
        grupos[chave(ref)].append(it)
L = ["# Anexo · Como medir cada fundamento", "",
     "_Gerado de `producao-visual/modelos/checklist.yaml` por `producao-visual/modelos/gerar_anexo_biblia.py`. " f"O catálogo de {len(M['itens'])} itens "
     "foi fundido na Bíblia: o que observar e por quê está nos estudos; aqui fica COMO extrair cada fundamento e com qual "
     "ferramenta. Um item pode medir mais de um fundamento._", "",
     "Legenda: " + " · ".join(COMO.values()) + ".", ""]
secao_atual = None
for k in sorted(grupos):
    sec = {0: "Estudo A · Direção visual", 1: "Estudo B · Direção de áudio", 2: "Novos estudos", 3: "Seções gerais da Bíblia"}[k[0]]
    if sec != secao_atual:
        L += [f"## {sec}", "", "| fundamento | itens de medição | como extrair | ferramenta | critério e limites |", "|---|---|---|---|---|"]
        secao_atual = sec
    for it in grupos[k]:
        L.append(f"| {k[2]} | {it['id']} {it['item']} | {COMO[it['como']]} | {it.get('ferramenta', '—')} | {it['detalhe']} |")
L += ["", "Itens sem ferramenta são de olho e ouvido. Ferramentas: `ferramentas/README.md`. Limites de cada medição: Estudo E."]
out = RAIZ / "producao-visual/referencias/estudos/anexo-medicao.md"
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print(out, len(M["itens"]), "itens")
