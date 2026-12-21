#!/usr/bin/env python3
"""Monta a Bíblia de produção audiovisual 1.1 a partir das partes (edite as partes, não o arquivo montado).

Rodar da raiz: python3 producao-visual/referencias/estudos/montar_biblia.py
Partes (em producao-visual/referencias/estudos/):
  biblia-1.1-base.md                      texto do usuário revisado (Estudos A e B); revisão em revisao-biblia-1.0.md
  estudo-C-producao-personagens-cenarios.md
  estudo-D-roteiro-texto.md
  estudo-E-verificacao-identidade.md
  estudo-F-limites-ferramentas-ia.md
  anexo-medicao.md                        gerado de producao-visual/modelos/checklist.yaml
Saída: producao-visual/referencias/biblia-producao-audiovisual-1.1.md (a 1.0 do usuário fica intacta ao lado).
"""
from pathlib import Path

E = Path(__file__).resolve().parent
PARTES = [("biblia-1.1-base.md", None),
          ("estudo-C-producao-personagens-cenarios.md", "Estudo integral C · Produção de personagens e cenários"),
          ("estudo-D-roteiro-texto.md", "Estudo integral D · Roteiro e texto"),
          ("estudo-E-verificacao-identidade.md", "Estudo integral E · Verificação e identidade"),
          ("estudo-F-limites-ferramentas-ia.md", "Estudo integral F · Limites das ferramentas de IA"),
          ("anexo-medicao.md", None)]
txt = []
for arq, titulo in PARTES:
    corpo = (E / arq).read_text(encoding="utf-8").strip()
    if titulo:
        cab, _, resto = corpo.partition("\n")
        if cab.startswith("<!--") and resto.startswith("# "):
            _, _, resto = resto.partition("\n")
        txt.append(f"\n---\n\n# {titulo}\n\n_Estudo novo da edição 1.1 (21/12/2026). Status: **aprovado pelo usuário em 21/12/2026**. Revisado pelo GPT e conferido em 21/12/2026 (`estudos/revisoes/`). Casos reais ficam em `estudos/casos/`. "
                   f"[Padrão v2.0](estudos/padrao-de-estudo.md) · [Evidências](estudos/evidencias/)._\n" + resto)
    elif arq == "anexo-medicao.md":
        txt.append("\n---\n\n" + corpo)
    else:
        txt.append(corpo)
indice = ("\n\n> **Edição 1.1 — o que mudou:** Estudos A e B atualizados, com revisão de movimento, cor, acessibilidade e mixagem "
          "(revisão de 21/12/2026 em `estudos/revisoes/`); novos Estudos C (produção de personagens e cenários), D (roteiro e texto), "
          "E (verificação e identidade) e F (limites das ferramentas de IA); anexo \"Como medir cada fundamento\", que incorpora "
          "o catálogo de 94 itens. Os estudos A e B partem do texto do autor. Regra da edição: nenhum parâmetro é \"o ideal\"; cada "
          "opção vale para um estilo e um público.\n")
partes = txt[0].split("\n", 3)
out = "\n".join(partes[:3]) + indice + "\n" + (partes[3] if len(partes) > 3 else "") + "\n".join(txt[1:]) + "\n"
dest = E.parent / "biblia-producao-audiovisual-1.1.md"
dest.write_text(out, encoding="utf-8")
print(dest, len(out.splitlines()), "linhas")
