#!/usr/bin/env python3
"""Portão de entrega: nada é entregue sem passar aqui.

Uso:
    python3 ferramentas/portao.py VIDEO_OU_PASTA_EXTRAIDA PASTA_DE_SAIDA [--idioma en]

Passa só se as TRÊS condições forem verdadeiras:
  1. regras numéricas do padrão (verificar_identidade.py) aprovadas: código 0. Padrão sem regras = reprovado;
  2. estilo (estilo.py) calculado nos quadros-chave: é só informativo (ordena e aponta os piores planos),
     porque a medida ainda não é confiável como aprovação (ver a docstring do estilo.py);
  3. APROVAÇÃO HUMANA registrada em PASTA_DE_SAIDA/aprovacao.yaml: aprovado: true, nome, data e todos os itens
     da conferência manual marcados. Se o arquivo não existir, o portão cria o modelo e reprova.
Ao passar, registra a entrega em padrao/entregas.csv (usado pela revisão de deriva).
"""
import argparse
import csv
import datetime as dt
import subprocess
import sys
from pathlib import Path

import yaml

AQUI = Path(__file__).resolve().parent
PADRAO = AQUI.parent / "padrao"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video"); ap.add_argument("saida"); ap.add_argument("--idioma")
    a = ap.parse_args()
    saida = Path(a.saida); saida.mkdir(parents=True, exist_ok=True)
    P = yaml.safe_load((PADRAO / "identidade.yaml").read_text(encoding="utf-8"))
    res = []

    cmd = [sys.executable, str(AQUI / "verificar_identidade.py"), a.video, str(saida / "identidade")]
    if a.idioma:
        cmd += ["--idioma", a.idioma]
    r = subprocess.run(cmd, capture_output=True, text=True)
    msg = {0: "regras do padrão ok", 1: "regras do padrão FALHARAM", 2: "padrão sem regras definidas"}.get(r.returncode, r.stderr[-300:])
    res.append(("1. regras numéricas", r.returncode == 0, msg + f" — ver {saida}/identidade/identidade.md"))

    pasta = Path(a.video) if Path(a.video).is_dir() else saida / "identidade" / "extracao"
    modelo = PADRAO / "estilo-modelo.npz"
    if modelo.exists() and (pasta / "quadros").exists():
        subprocess.run([sys.executable, str(AQUI / "estilo.py"), "pontuar", "--modelo", str(modelo), str(pasta / "quadros"),
                        "--saida", str(saida / "estilo.md")], capture_output=True, text=True)
        res.append(("2. estilo (informativo)", True, f"notas por plano em {saida}/estilo.md (ordena; não aprova)"))
    else:
        res.append(("2. estilo (informativo)", True, "modelo de estilo ou quadros ausentes: não calculado"))

    apr_p = saida / "aprovacao.yaml"
    if not apr_p.exists():
        modelo_apr = {"aprovado": False, "nome": "", "data": "", "comentario": "",
                      "conferencia_manual": {item: False for item in P.get("conferencia_manual") or []}}
        apr_p.write_text("# Preencha depois de assistir ao vídeo lado a lado com a referência-ouro.\n"
                         + yaml.safe_dump(modelo_apr, allow_unicode=True, sort_keys=False), encoding="utf-8")
        res.append(("3. aprovação humana", False, f"modelo criado em {apr_p}: preencher e rodar de novo"))
    else:
        apr = yaml.safe_load(apr_p.read_text(encoding="utf-8")) or {}
        faltam = [k for k, v in (apr.get("conferencia_manual") or {}).items() if not v]
        ok = bool(apr.get("aprovado")) and bool(str(apr.get("nome", "")).strip()) and bool(str(apr.get("data", "")).strip()) and not faltam
        res.append(("3. aprovação humana", ok, "aprovado por " + str(apr.get("nome")) if ok else
                    "falta: " + ", ".join((["aprovado: true"] if not apr.get("aprovado") else []) +
                                          (["nome"] if not str(apr.get("nome", "")).strip() else []) +
                                          (["data"] if not str(apr.get("data", "")).strip() else []) + faltam)))

    passou = all(ok for _, ok, _ in res)
    L = [f"# Portão de entrega — {Path(a.video).name}", "", f"Padrão v{P.get('versao')} · **{'LIBERADO ✅' if passou else 'BLOQUEADO ❌'}**", "",
         "| condição | ok | detalhe |", "|---|---|---|"] + [f"| {n} | {'✅' if ok else '❌'} | {d} |" for n, ok, d in res]
    (saida / "portao.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    if passou:
        reg = PADRAO / "entregas.csv"
        apr = yaml.safe_load(apr_p.read_text(encoding="utf-8"))
        with open(reg, "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([dt.date.today().isoformat(), Path(a.video).name, str(pasta), P.get("versao"),
                                    apr.get("nome"), apr.get("comentario", "")])
    sys.exit(0 if passou else 1)


if __name__ == "__main__":
    main()
