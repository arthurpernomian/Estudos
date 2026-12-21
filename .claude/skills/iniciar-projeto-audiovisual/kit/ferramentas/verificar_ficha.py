#!/usr/bin/env python3
"""Verifica se uma ficha de desmontagem está completa, com evidência e coerente.

Uso:
    python3 ferramentas/verificar_ficha.py PASTA/ficha.yaml [--salvar]
    python3 ferramentas/verificar_ficha.py --catalogo SAIDA.md   (gera o catálogo legível do checklist)

Regras (todas precisam passar para a ficha ser aprovada):
  1. Completude    todo item do modelo está na ficha e nenhum está 'pendente'.
  2. Evidência     item 'feito' tem 'valor' e 'evidencia'; a evidência aponta para
                   tempos dentro da duração do vídeo e/ou arquivos que existem na pasta.
  3. Conferência   item 'semi' marcado 'feito' tem 'conferencia' preenchida (a pessoa
                   conferiu a detecção automática e anotou os erros).
  4. Justificativa item 'nao_se_aplica' tem 'justificativa'.
  5. Dependências  correlação só pode estar 'feito' se os itens de que depende estão resolvidos.
  6. Integridade   os arquivos da extração não foram apagados nem alterados (hash SHA-256).
Sai com código 0 só se tudo passar.
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
MODELO = RAIZ / "producao-visual" / "modelos" / "checklist.yaml"
STATUS = {"pendente", "feito", "nao_se_aplica"}
RE_TEMPO = re.compile(r"^(?:(\d+):)?(\d{1,2}):(\d{2}(?:[.,]\d+)?)$|^(\d+):(\d{2}(?:[.,]\d+)?)$|^(\d+(?:[.,]\d+)?)s$")


def seg(txt):
    """'1:02.5' / '0:03' / '12.5s' / '1:00:03' -> segundos, ou None."""
    txt = txt.strip()
    m = RE_TEMPO.match(txt)
    if not m:
        return None
    if m.group(6):
        return float(m.group(6).replace(",", "."))
    if m.group(4):
        return int(m.group(4)) * 60 + float(m.group(5).replace(",", "."))
    h = int(m.group(1) or 0)
    return h * 3600 + int(m.group(2)) * 60 + float(m.group(3).replace(",", "."))


def checar_evidencia(evid, pasta, duracao):
    """Devolve (n_validas, erros)."""
    validas, erros = 0, []
    for tok in re.split(r"[;\n]+|,\s+", str(evid)):
        tok = tok.strip()
        if not tok:
            continue
        partes = re.split(r"\s*[–-]\s*(?=\d)", tok)
        tempos = [seg(p) for p in partes]
        if all(t is not None for t in tempos):
            fora = [p for p, t in zip(partes, tempos) if duracao and t > duracao + 0.05]
            if fora:
                erros.append(f"tempo {tok} passa da duração do vídeo ({duracao:.2f} s)")
            elif len(tempos) == 2 and tempos[1] < tempos[0]:
                erros.append(f"intervalo invertido: {tok}")
            else:
                validas += 1
            continue
        if (pasta / tok).exists():
            validas += 1
            continue
        if re.search(r"[\w-]+\.\w{2,4}$", tok) or "/" in tok:
            erros.append(f"arquivo de evidência não existe: {tok}")
        # texto livre é permitido, mas não conta como evidência verificável
    return validas, erros


def verificar(caminho):
    caminho = Path(caminho)
    pasta = caminho.parent
    ficha = yaml.safe_load(caminho.read_text(encoding="utf-8"))
    modelo = yaml.safe_load(MODELO.read_text(encoding="utf-8"))
    dur = float(ficha.get("duracao_s") or 0)
    mod = {i["id"]: i for i in modelo["itens"]}
    itens = {i["id"]: i for i in ficha.get("itens", [])}
    erros, avisos = [], []

    if len(itens) != len(ficha.get("itens", [])):
        erros.append("ID duplicado na ficha")
    if ficha.get("modelo_versao") != modelo["versao"]:
        avisos.append(f"ficha feita com o modelo v{ficha.get('modelo_versao')}, modelo atual é v{modelo['versao']}")
    for i in mod:
        if i not in itens:
            erros.append(f"{i}: item do modelo ausente na ficha")
    for i in itens:
        if i not in mod:
            avisos.append(f"{i}: item não existe no modelo")

    def resolvido(i):
        return itens.get(i, {}).get("status") in ("feito", "nao_se_aplica")

    for i, it in itens.items():
        st = it.get("status")
        m = mod.get(i, {})
        if st not in STATUS:
            erros.append(f"{i}: status inválido '{st}'")
            continue
        if st == "feito":
            if it.get("valor") is None or not str(it["valor"]).strip():
                erros.append(f"{i}: marcado feito sem 'valor'")
            ev = it.get("evidencia") or ""
            if not str(ev).strip():
                erros.append(f"{i}: marcado feito sem 'evidencia'")
            else:
                n, errs = checar_evidencia(ev, pasta, dur)
                erros += [f"{i}: {e}" for e in errs]
                if n == 0 and not errs:
                    erros.append(f"{i}: evidência sem tempo nem arquivo verificável ('{str(ev)[:50]}')")
            if m.get("como") == "semi" and (not isinstance(it.get("conferencia"), str) or not it["conferencia"].strip()):
                erros.append(f"{i}: item semiautomático feito sem 'conferencia'")
            for d in m.get("depende_de", []):
                if not resolvido(d):
                    erros.append(f"{i}: depende de {d}, que ainda está pendente")
        elif st == "nao_se_aplica" and not str(it.get("justificativa") or "").strip():
            erros.append(f"{i}: 'nao_se_aplica' sem 'justificativa'")

    integ = []
    for arq, h in (ficha.get("arquivos_extracao") or {}).items():
        p = pasta / arq
        if not p.exists():
            integ.append(f"arquivo da extração sumiu: {arq}")
        elif hashlib.sha256(p.read_bytes()).hexdigest() != h:
            integ.append(f"arquivo da extração foi alterado: {arq}")
    erros += integ

    # cobertura por camada
    cam = {}
    for i, m in mod.items():
        c = cam.setdefault(i.split(".")[0], {"total": 0, "feito": 0, "nao_se_aplica": 0, "pendente": 0})
        c["total"] += 1
        st = itens.get(i, {}).get("status", "pendente")
        c[st if st in STATUS else "pendente"] += 1
    return modelo, cam, erros, avisos


def relatorio(caminho, modelo, cam, erros, avisos):
    tot = sum(c["total"] for c in cam.values())
    res = sum(c["feito"] + c["nao_se_aplica"] for c in cam.values())
    pend = tot - res
    ok = not erros and pend == 0
    L = [f"# Verificação da ficha — {Path(caminho).parent.name}", "",
         f"**Resultado: {'COMPLETA NA VERIFICAÇÃO ESTRUTURAL ✅' if ok else 'INCOMPLETA ❌'}** — {res}/{tot} itens resolvidos "
         f"({100 * res / tot:.0f}%), {pend} pendente(s), {len(erros)} erro(s).", "",
         "| camada | itens | feito | não se aplica | pendente |", "|---|---|---|---|---|"]
    for k, c in cam.items():
        L.append(f"| {modelo['camadas'].get(k, k)} | {c['total']} | {c['feito']} | {c['nao_se_aplica']} | {c['pendente']} |")
    if erros:
        L += ["", "## Erros", ""] + [f"- {e}" for e in erros]
    if avisos:
        L += ["", "## Avisos", ""] + [f"- {a}" for a in avisos]
    return ok, "\n".join(L) + "\n"


def catalogo(destino):
    modelo = yaml.safe_load(MODELO.read_text(encoding="utf-8"))
    rot = {"auto": "🤖 auto", "semi": "🤖+👁 semi", "manual": "👁 manual"}
    L = ["# Catálogo de itens da desmontagem", "",
         "_Este catálogo é a lista de MEDIÇÃO da Bíblia de produção audiovisual: cada item aponta para o fundamento que "
         "mede (coluna Bíblia). Não é um documento paralelo; o critério de análise está na Bíblia._", "",
         "_Gerado de `producao-visual/modelos/checklist.yaml` por `ferramentas/verificar_ficha.py --catalogo`. "
         "Não edite à mão: edite o YAML e gere de novo._", "",
         "Legenda: **🤖 auto** = o script mede e preenche · **🤖+👁 semi** = o script dá os dados, uma pessoa confere "
         "e interpreta · **👁 manual** = olho e ouvido.", ""]
    for k, nome in modelo["camadas"].items():
        its = [i for i in modelo["itens"] if i["id"].startswith(k + ".")]
        L += [f"## {nome}", "", "| id | item | o que observar | como extrair | Bíblia |", "|---|---|---|---|---|"]
        for i in its:
            como = rot[i["como"]] + (f" — {i['ferramenta']}" if i.get("ferramenta") else "")
            dep = f" _(cruza: {', '.join(i['depende_de'])})_" if i.get("depende_de") else ""
            L.append(f"| {i['id']} | {i['item']} | {i['detalhe']}{dep} | {como} | {i.get('biblia', '')} |")
        L.append("")
    n = {c: sum(1 for i in modelo["itens"] if i["como"] == c) for c in rot}
    L.append(f"Total: {len(modelo['itens'])} itens — {n['auto']} automáticos, {n['semi']} semiautomáticos, {n['manual']} manuais.")
    Path(destino).write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"catálogo salvo em {destino}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ficha", nargs="?")
    ap.add_argument("--salvar", action="store_true", help="grava verificacao.md ao lado da ficha")
    ap.add_argument("--catalogo", metavar="SAIDA.md")
    a = ap.parse_args()
    if a.catalogo:
        catalogo(a.catalogo)
        return
    if not a.ficha:
        ap.error("informe a ficha")
    modelo, cam, erros, avisos = verificar(a.ficha)
    ok, txt = relatorio(a.ficha, modelo, cam, erros, avisos)
    print(txt)
    if a.salvar:
        (Path(a.ficha).parent / "verificacao.md").write_text(txt, encoding="utf-8")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
