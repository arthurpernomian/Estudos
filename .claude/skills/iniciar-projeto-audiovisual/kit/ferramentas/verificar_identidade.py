#!/usr/bin/env python3
"""Confere se um vídeo novo está dentro do padrão de identidade (padrao/identidade.yaml).

Uso:
    python3 ferramentas/verificar_identidade.py VIDEO_OU_PASTA_EXTRAIDA PASTA_DE_SAIDA
                                                [--padrao padrao/identidade.yaml] [--idioma pt]

Para cada regra numérica definida no padrão: ✅ dentro ou ❌ fora, com o valor medido.
Campos ainda não definidos (null) são listados e não são cobrados.
Se o padrão tiver referências-ouro, o vídeo também é comparado com cada uma (comparar.py).
No fim vem a lista de conferência manual. Sai com código 0 só se nenhuma regra falhar,
1 se alguma falhar e 2 se o padrão ainda não tiver nenhuma regra definida.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import yaml

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from comparar import carregar, ciede2000, hex_lab, preparar  # noqa: E402

PADRAO = AQUI.parent / "padrao" / "identidade.yaml"


def dentro(v, faixa):
    return faixa[0] <= v <= faixa[1]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video"); ap.add_argument("saida")
    ap.add_argument("--padrao", default=str(PADRAO))
    ap.add_argument("--idioma"); ap.add_argument("--sem-transcricao", action="store_true")
    a = ap.parse_args()
    padrao_p = Path(a.padrao)
    P = yaml.safe_load(padrao_p.read_text(encoding="utf-8"))
    saida = Path(a.saida); saida.mkdir(parents=True, exist_ok=True)
    pasta, _ = preparar(a.video, saida / "extracao", a)
    X = carregar(pasta)
    res, nao_def = [], []

    def regra(grupo, nome, valor_padrao, medido, ok, det=""):
        res.append({"grupo": grupo, "regra": nome, "padrao": valor_padrao, "medido": medido, "ok": bool(ok), "detalhe": det})

    def campo(grupo, chave):
        g = P.get(grupo)
        v = g.get(chave) if isinstance(g, dict) else g  # grupo pode apontar para um arquivo (ex.: texto_e_tom)
        if v is None:
            nao_def.append(f"{grupo}.{chave}")
        return v

    r = X["resumo"]; planos = X["planos"]; dur = r.get("duracao", 0)
    pesos = np.array([p["duracao"] for p in planos])

    # formato
    v = campo("formato", "proporcao")
    if v is not None:
        regra("formato", "proporção", v, r.get("proporcao"), r.get("proporcao") == v)
    v = campo("formato", "resolucao_min")
    if v is not None:
        regra("formato", "resolução mínima", f"{v[0]}x{v[1]}", f"{r.get('largura')}x{r.get('altura')}",
              r.get("largura", 0) >= v[0] and r.get("altura", 0) >= v[1])
    v = campo("formato", "fps")
    if v is not None:
        regra("formato", "fps", v, r.get("fps"), abs((r.get("fps") or 0) - v) <= 0.1)
    v = campo("formato", "duracao_s")
    if v is not None:
        regra("formato", "duração (s)", v, round(dur, 1), dentro(dur, v))

    # cor
    pal = campo("cor", "paleta")
    tmin = campo("cor", "tempo_na_paleta_min_pct")
    if pal:
        labs = [hex_lab(h) for h in pal]
        demax = (P.get("cor") or {}).get("delta_e_max", 12)
        dist = [min(ciede2000(hex_lab(p["cor"]), l) for l in labs) if p["cor"] else 99 for p in planos]
        na = pesos[np.array(dist) <= demax].sum() / pesos.sum() * 100
        fora = [f"#{p['n']} {p['cor']} (ΔE {d:.0f})" for p, d in zip(planos, dist) if d > demax]
        if tmin is not None:
            regra("cor", "tempo com cor dominante da paleta", f"≥{tmin}%", f"{na:.0f}%", na >= tmin,
                  "fora da paleta: " + ", ".join(fora[:8]) if fora else "")
    v = campo("cor", "brilho_medio")
    if v is not None:
        m = float(np.average([p["brilho"] for p in planos], weights=pesos))
        regra("cor", "brilho médio", v, round(m), dentro(m, v))
    v = campo("cor", "saturacao_media")
    if v is not None:
        m = float(np.average([p["saturacao"] for p in planos], weights=pesos))
        regra("cor", "saturação média", v, round(m), dentro(m, v))
    campo("cor", "lut")

    # ritmo
    v = campo("ritmo", "duracao_media_plano_s")
    if v is not None:
        m = float(pesos.mean())
        regra("ritmo", "duração média do plano (s)", v, round(m, 2), dentro(m, v))
    v = campo("ritmo", "primeiro_corte_max_s")
    if v is not None:
        pc = planos[1]["inicio"] if len(planos) > 1 else dur
        regra("ritmo", "primeiro corte até (s)", v, round(pc, 2), pc <= v)
    v = campo("ritmo", "cortes_na_batida_min_pct")
    if v is not None:
        cb = (X["corr"] or {}).get("corte_x_batida", {}).get("cortes_na_batida_pct")
        regra("ritmo", "cortes na batida (%)", f"≥{v}", cb, cb is not None and cb >= v)
    v = campo("ritmo", "palavras_por_minuto")
    if v is not None:
        if X["transc"]:
            n = sum(len(s["palavras"]) for s in X["transc"]["segmentos"])
            ppm = n / (dur / 60)
            regra("ritmo", "palavras por minuto", v, round(ppm), dentro(ppm, v))
        else:
            regra("ritmo", "palavras por minuto", v, "sem transcrição", False, "rode sem --sem-transcricao")

    # som
    A = X["audio"]
    v = campo("som", "loudness_lufs")
    if v is not None:
        tol = (P.get("som") or {}).get("loudness_tol_lu", 1.0)
        li = A["loudness"]["integrado_lufs"] if A else None
        regra("som", "loudness integrado (LUFS)", f"{v} ±{tol}", li, li is not None and abs(li - v) <= tol)
    v = campo("som", "pico_real_max_dbtp")
    if v is not None:
        pk = A["loudness"]["pico_real_dbtp"] if A else None
        regra("som", "pico real (dBTP)", f"≤{v}", pk, pk is not None and pk <= v)
    v = campo("som", "bpm")
    if v is not None:
        b = A["bpm"] if A else None
        regra("som", "BPM", v, b, b is not None and dentro(b, v), "o estimador pode errar o dobro/metade: conferir")
    for k in ("voz", "vinheta", "efeitos"):
        campo("som", k)
    for g, ks in (("tipografia", ("titulo", "legenda")), ("layout", ("zona_segura",)),
                  ("movimento", ("entrada_texto", "transicoes_permitidas")), ("estrutura", ("receitas",)),
                  ("texto_e_tom", ("voz_da_marca", "usar", "evitar"))):
        for k in ks:
            campo(g, k)

    # referências-ouro
    comps = []
    for ref in P.get("referencias_ouro") or []:
        rp = (padrao_p.parent / ref)
        destino = saida / f"comparacao-{Path(ref).name}"
        subprocess.run([sys.executable, str(AQUI / "comparar.py"), str(rp), str(pasta), str(destino), "--sem-video"],
                       capture_output=True, text=True)
        cj = destino / "comparacao.json"
        if cj.exists():
            comps.append((ref, json.loads(cj.read_text())["aderencia"]))
            regra("referência", f"aderência a {ref}", "informativo", comps[-1][1], True,
                  f"detalhes em {destino.name}/comparacao.md")

    falhas = [x for x in res if not x["ok"]]
    L = [f"# Verificação de identidade — {Path(a.video).name}", "",
         f"Padrão: `{padrao_p}` v{P.get('versao')} · **{'SEM REGRAS DEFINIDAS ⚠️' if not res else 'DENTRO DO PADRÃO ✅' if not falhas else 'FORA DO PADRÃO ❌'}** — "
         f"{len(res) - len(falhas)}/{len(res)} regras ok", ""]
    if not res:
        L += ["**Nenhuma regra numérica definida no padrão ainda**: nada foi cobrado.", ""]
    else:
        L += ["| grupo | regra | padrão | medido | ok | detalhe |", "|---|---|---|---|---|---|"]
        L += [f"| {x['grupo']} | {x['regra']} | {x['padrao']} | {x['medido']} | {'✅' if x['ok'] else '❌'} | {x['detalhe']} |" for x in res]
    if nao_def:
        L += ["", f"## Campos ainda não definidos no padrão ({len(nao_def)})", "", ", ".join(f"`{c}`" for c in nao_def)]
    L += ["", "## Conferência manual (pessoa marca)", ""] + [f"- [ ] {c}" for c in P.get("conferencia_manual") or []]
    (saida / "identidade.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[:3]))
    for x in falhas:
        print(f"  ❌ {x['grupo']} — {x['regra']}: padrão {x['padrao']}, medido {x['medido']} {x['detalhe']}")
    sys.exit(2 if not res else 1 if falhas else 0)  # 2 = padrão vazio: nada a aprovar


if __name__ == "__main__":
    main()
