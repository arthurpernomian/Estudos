#!/usr/bin/env python3
"""Revisão periódica de deriva: pega a mudança lenta que nenhuma checagem isolada vê.

Uso:
    python3 ferramentas/revisar_deriva.py [--entregas padrao/entregas.csv] [--saida padrao/deriva-AAAA-MM-DD.md] [--ultimas 8]

Lê as entregas aprovadas (portao.py), em ordem, e para cada uma mede: loudness, LRA, duração média do plano,
palavras/min, brilho e saturação médios. Compara com a referência-ouro (identidade.yaml → referencias_ouro[0]) e
aponta DERIVA quando, nas últimas N entregas (mínimo 4):
  - a medida anda sempre no mesmo sentido (Spearman |ρ| ≥ 0,8 contra a ordem das entregas), e
  - a diferença acumulada passa de 10% (ou 1 LU no loudness).
Cada entrega pode estar dentro da faixa e, ainda assim, a série mostrar deriva: é isso que esta revisão pega.
Sai com código 1 se houver deriva.
"""
import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np
import yaml

AQUI = Path(__file__).resolve().parent
PADRAO = AQUI.parent / "padrao"


def medir(pasta):
    pasta = Path(pasta)
    m = {}
    a = json.loads((pasta / "audio.json").read_text()) if (pasta / "audio.json").exists() else None
    if a:
        m["loudness_lufs"] = a["loudness"]["integrado_lufs"]; m["lra_lu"] = a["loudness"]["lra_lu"]
    durs, bri, sat = [], [], []
    for r in csv.DictReader(open(pasta / "planos.csv", encoding="utf-8")):
        durs.append(float(r["duracao"])); bri.append(float(r["brilho"])); sat.append(float(r["saturacao"]))
    w = np.array(durs)
    m["duracao_media_plano_s"] = float(w.mean())
    m["brilho"] = float(np.average(bri, weights=w)); m["saturacao"] = float(np.average(sat, weights=w))
    t = pasta / "transcricao.json"
    if t.exists():
        tr = json.loads(t.read_text()); n = sum(len(s["palavras"]) for s in tr["segmentos"])
        m["palavras_por_minuto"] = n / (w.sum() / 60)
    return m


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--entregas", default=str(PADRAO / "entregas.csv"))
    ap.add_argument("--padrao", default=str(PADRAO / "identidade.yaml"))
    ap.add_argument("--saida"); ap.add_argument("--ultimas", type=int, default=8)
    a = ap.parse_args()
    from scipy.stats import spearmanr
    P = yaml.safe_load(Path(a.padrao).read_text(encoding="utf-8"))
    ref_dir = (Path(a.padrao).parent / P["referencias_ouro"][0]).resolve()
    ref = medir(ref_dir)
    ent = list(csv.DictReader(open(a.entregas, encoding="utf-8")))[-a.ultimas:]
    serie = [(e["data"], e["video"], medir(e["pasta_extracao"])) for e in ent if Path(e["pasta_extracao"]).exists()]
    L = [f"# Revisão de deriva — {dt.date.today():%d/%m/%Y}", "", f"Referência-ouro: `{ref_dir.name}` · entregas analisadas: {len(serie)}", ""]
    alertas = []
    if len(serie) < 4:
        L.append("Menos de 4 entregas: ainda não dá para medir tendência.")
    else:
        L += ["| medida | referência | " + " | ".join(f"{i + 1}" for i in range(len(serie))) + " | tendência ρ | variação acumulada | deriva? |",
              "|---|---|" + "---|" * len(serie) + "---|---|---|"]
        for k in ref:
            vals = [s[2].get(k) for s in serie]
            if any(v is None for v in vals):
                continue
            rho = spearmanr(range(len(vals)), vals)[0] if len(set(vals)) > 1 else 0.0
            if k == "loudness_lufs":
                acum = vals[-1] - vals[0]; grande = abs(acum) > 1.0; txt = f"{acum:+.1f} LU"
            else:
                acum = (vals[-1] - vals[0]) / abs(vals[0]) if vals[0] else 0.0; grande = abs(acum) > 0.10; txt = f"{acum:+.0%}"
            deriva = abs(rho) >= 0.8 and grande
            if deriva:
                alertas.append(k)
            L.append(f"| {k} | {ref[k]:.2f} | " + " | ".join(f"{v:.2f}" for v in vals) + f" | {rho:+.2f} | {txt} | {'⚠️ SIM' if deriva else 'não'} |")
        L += ["", "**Deriva em: " + ", ".join(alertas) + "**" if alertas else "Sem deriva detectada.",
              "", "Deriva não é erro automático: pode ser uma evolução desejada. Se for, atualize o padrão (nova versão, com aprovação)."]
    txt = "\n".join(L) + "\n"
    saida = Path(a.saida) if a.saida else PADRAO / f"deriva-{dt.date.today().isoformat()}.md"
    saida.write_text(txt, encoding="utf-8"); print(txt)
    sys.exit(1 if alertas else 0)


if __name__ == "__main__":
    main()
