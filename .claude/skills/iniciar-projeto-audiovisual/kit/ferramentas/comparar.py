#!/usr/bin/env python3
"""Compara uma recriação com o original (ou um vídeo novo com uma referência).

Uso:
    python3 ferramentas/comparar.py ORIGINAL RECRIACAO PASTA_DE_SAIDA [--idioma pt] [--sem-transcricao]
                                    [--sem-video] [--tolerancias arquivo.yaml]

ORIGINAL e RECRIACAO podem ser vídeos (o extrator roda neles) ou pastas que o
extrator já gerou (precisam ter planos.csv). Gera na saída:
    comparacao.md        relatório: cada medida com original, recriação, diferença, tolerância e status
    comparacao.json      os mesmos dados, para outras ferramentas
    pares-de-planos.jpg  cada plano do original ao lado do plano correspondente da recriação
    curvas.png           ritmo, energia sonora, brilho e saturação dos dois, sobrepostos
    lado-a-lado.mp4      os dois vídeos lado a lado (fora do git), se forem vídeos e sem --sem-video

Status: ✅ dentro da tolerância · ⚠️ até 2x a tolerância · ❌ acima disso.
O pareamento de planos é por tempo: cada plano do original é comparado ao plano
da recriação que está passando no meio dele.
"""
import argparse
import csv
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent

# Tolerâncias padrão (proposta). Podem ser trocadas com --tolerancias arquivo.yaml.
TOL = {
    "duracao_s": 0.5,             # diferença de duração total
    "corte_s": 0.20,              # um corte da recriação conta como "o mesmo" se estiver a até 0,20 s
    "cortes_pareados_pct": 90,    # % mínima de cortes do original reencontrados
    "duracao_plano_rel": 0.15,    # erro médio relativo na duração dos planos pareados
    "bpm_rel": 0.04,              # diferença relativa de BPM (aceita dobro/metade como aviso)
    "loudness_lu": 1.0,           # limiar local de comparação, não tolerância universal da EBU
    "lra_lu": 3.0,
    "avaliar_lra": False,
    "energia_corr_min": 0.7,      # correlação mínima entre as curvas de energia sonora
    "delta_e": 10.0,              # CIEDE2000 da cor dominante, limiar local a validar
    "brilho": 15.0,               # diferença média de brilho (0-255)
    "saturacao": 20.0,
    "ssim_min": 0.70,             # semelhança estrutural mínima entre quadros-chave pareados
    "texto_sim_min": 0.80,        # semelhança do texto na tela (OCR) em planos pareados
    "fala_sim_min": 0.80,         # semelhança da transcrição
    "ppm_rel": 0.15,              # palavras por minuto
    "corte_batida_pp": 20.0,      # diferença em pontos percentuais de cortes na batida
}


# ----------------------------------------------------------------- cor
def hex_lab(h):
    rgb = np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255.0
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    M = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
    xyz = M @ lin / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > (6 / 29) ** 3, np.cbrt(xyz), xyz / (3 * (6 / 29) ** 2) + 4 / 29)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])


def ciede2000(lab1, lab2):
    """Diferença de cor CIEDE2000 (Sharma, Wu & Dalal, 2005)."""
    L1, a1, b1 = lab1; L2, a2, b2 = lab2
    C1, C2 = np.hypot(a1, b1), np.hypot(a2, b2)
    Cm = (C1 + C2) / 2
    G = 0.5 * (1 - np.sqrt(Cm ** 7 / (Cm ** 7 + 25 ** 7)))
    a1p, a2p = (1 + G) * a1, (1 + G) * a2
    C1p, C2p = np.hypot(a1p, b1), np.hypot(a2p, b2)
    h1p = np.degrees(np.arctan2(b1, a1p)) % 360
    h2p = np.degrees(np.arctan2(b2, a2p)) % 360
    dLp, dCp = L2 - L1, C2p - C1p
    if C1p * C2p == 0:
        dhp = 0.0
    elif abs(h2p - h1p) <= 180:
        dhp = h2p - h1p
    else:
        dhp = h2p - h1p - 360 if h2p > h1p else h2p - h1p + 360
    dHp = 2 * np.sqrt(C1p * C2p) * np.sin(np.radians(dhp / 2))
    Lpm, Cpm = (L1 + L2) / 2, (C1p + C2p) / 2
    if C1p * C2p == 0:
        hpm = h1p + h2p
    elif abs(h1p - h2p) <= 180:
        hpm = (h1p + h2p) / 2
    else:
        hpm = (h1p + h2p + 360) / 2 if h1p + h2p < 360 else (h1p + h2p - 360) / 2
    T = (1 - 0.17 * np.cos(np.radians(hpm - 30)) + 0.24 * np.cos(np.radians(2 * hpm))
         + 0.32 * np.cos(np.radians(3 * hpm + 6)) - 0.20 * np.cos(np.radians(4 * hpm - 63)))
    dtheta = 30 * np.exp(-(((hpm - 275) / 25) ** 2))
    Rc = 2 * np.sqrt(Cpm ** 7 / (Cpm ** 7 + 25 ** 7))
    Sl = 1 + 0.015 * (Lpm - 50) ** 2 / np.sqrt(20 + (Lpm - 50) ** 2)
    Sc, Sh = 1 + 0.045 * Cpm, 1 + 0.015 * Cpm * T
    Rt = -np.sin(np.radians(2 * dtheta)) * Rc
    return float(np.sqrt((dLp / Sl) ** 2 + (dCp / Sc) ** 2 + (dHp / Sh) ** 2 + Rt * (dCp / Sc) * (dHp / Sh)))


# ----------------------------------------------------------------- leitura
def preparar(entrada, destino, args):
    entrada = Path(entrada)
    if entrada.is_dir():
        if not (entrada / "planos.csv").exists():
            sys.exit(f"{entrada} não parece uma pasta do extrator (falta planos.csv)")
        # acha o vídeo de origem pelos metadados, para poder gerar o lado a lado
        try:
            fn = json.loads((entrada / "metadados.json").read_text())["ffprobe"]["format"]["filename"]
            video = Path(fn) if Path(fn).exists() else None
        except Exception:
            video = None
        return entrada, video
    if destino.exists() and (destino / "planos.csv").exists() and (destino / "fonte.txt").exists() \
            and (destino / "fonte.txt").read_text().strip() == str(entrada.resolve()):
        print(f"  reaproveitando extração em {destino}")
        return destino, entrada
    cmd = [sys.executable, str(AQUI / "extrair.py"), str(entrada), str(destino)]
    if args.idioma:
        cmd += ["--idioma", args.idioma]
    if args.sem_transcricao:
        cmd += ["--sem-transcricao"]
    print(f"→ extraindo {entrada.name}", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if not (destino / "planos.csv").exists():
        sys.exit(f"extração falhou para {entrada}:\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
    if r.returncode != 0:
        print(f"  aviso: a extração de {entrada.name} teve checagens falhando; veja {destino}/relatorio.md")
    (destino / "fonte.txt").write_text(str(entrada.resolve()))
    return destino, entrada


def carregar(pasta):
    def j(nome):
        p = pasta / nome
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None
    planos = []
    for row in csv.DictReader(open(pasta / "planos.csv", encoding="utf-8")):
        planos.append({"n": int(row["plano"]), "inicio": float(row["inicio"]), "fim": float(row["fim"]),
                       "duracao": float(row["duracao"]), "brilho": float(row["brilho"]),
                       "saturacao": float(row["saturacao"]),
                       "movimento": float(row["movimento"]) if row["movimento"] not in ("", "None") else None,
                       "cor": row["paleta"].split()[0].split(":")[0] if row["paleta"] else None,
                       "texto": row["texto_ocr"], "quadro": pasta / row["quadro"]})
    meta = j("metadados.json")
    return {"pasta": pasta, "planos": planos, "resumo": meta["resumo"] if meta else {},
            "audio": j("audio.json"), "transc": j("transcricao.json"), "corr": j("correlacoes.json")}


def _dimensoes(caminho):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(caminho)], capture_output=True, text=True)
    try:
        w, h = (int(x) for x in r.stdout.strip().split(",")[:2]); return w, h
    except ValueError:
        return None


def ssim_imagens(a, b):
    """SSIM em tons de cinza, sem esticar para 9:16 (achado da revisão de 21/12). Se as resoluções diferirem mas a
    proporção for a mesma (ex.: original 1920x1080, recriação 960x540), a recriação é redimensionada para o tamanho do
    original. Proporções diferentes: devolve None (as imagens precisam ser alinhadas antes)."""
    da, db = _dimensoes(a), _dimensoes(b)
    if not da or not db:
        return None
    if da != db:
        if abs(da[0] / da[1] - db[0] / db[1]) > 0.01:
            return None
        filtro = f"[0]format=gray[x];[1]scale={da[0]}:{da[1]}:flags=bicubic,format=gray[y];[x][y]ssim"
    else:
        filtro = "[0]format=gray[x];[1]format=gray[y];[x][y]ssim"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(a), "-i", str(b), "-lavfi", filtro,
                        "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"All:([-0-9.]+)", r.stderr)
    return float(m.group(1)) if r.returncode == 0 and m else None


def sim_texto(a, b):
    a, b = re.sub(r"\W+", " ", a.lower()).split(), re.sub(r"\W+", " ", b.lower()).split()
    if not a and not b:
        return None
    return difflib.SequenceMatcher(None, a, b).ratio()


# ----------------------------------------------------------------- comparação
def comparar(O, R, tol):
    linhas = []  # (dimensão, medida, original, recriação, diferença, tolerância, status, peso)

    def add(dim, medida, vo, vr, dif, tolt, ok, quase=None, peso=1.0):
        st = "✅" if ok else ("⚠️" if quase else "❌")
        linhas.append({"dimensao": dim, "medida": medida, "original": vo, "recriacao": vr,
                       "diferenca": dif, "tolerancia": tolt, "status": st, "peso": peso})

    # --- técnico
    do, dr = O["resumo"].get("duracao", 0), R["resumo"].get("duracao", 0)
    add("técnico", "duração (s)", round(do, 2), round(dr, 2), round(dr - do, 2), f"±{tol['duracao_s']}",
        abs(dr - do) <= tol["duracao_s"], abs(dr - do) <= 2 * tol["duracao_s"])
    po, pr = O["resumo"].get("proporcao"), R["resumo"].get("proporcao")
    add("técnico", "proporção", po, pr, "igual" if po == pr else "diferente", "igual", po == pr, peso=2)

    # --- ritmo (montagem)
    co = [p["inicio"] for p in O["planos"][1:]]
    cr = [p["inicio"] for p in R["planos"][1:]]
    pares, usados = [], set()
    for c in co:
        cand = [(abs(c - x), j) for j, x in enumerate(cr) if j not in usados and abs(c - x) <= tol["corte_s"]]
        if cand:
            _, j = min(cand); usados.add(j); pares.append((c, cr[j]))
    faltando = [c for c in co if c not in [p[0] for p in pares]]
    sobrando = [x for j, x in enumerate(cr) if j not in usados]
    pct = 100 * len(pares) / len(co) if co else 100.0
    add("ritmo", "nº de planos", len(O["planos"]), len(R["planos"]), len(R["planos"]) - len(O["planos"]), "0",
        len(O["planos"]) == len(R["planos"]), abs(len(O["planos"]) - len(R["planos"])) <= 1, peso=2)
    if co:
        add("ritmo", f"cortes reencontrados (até {tol['corte_s']} s)", f"{len(co)} cortes", f"{len(pares)} pareados",
            f"{pct:.0f}%", f"≥{tol['cortes_pareados_pct']}%", pct >= tol["cortes_pareados_pct"],
            pct >= tol["cortes_pareados_pct"] / 2, peso=2)
    if pares:
        off = [r - o for o, r in pares]
        add("ritmo", "erro absoluto médio dos cortes (s)", "-", "-", round(float(np.mean(np.abs(off))), 4), f"≤{tol['corte_s'] / 2}", bool(np.mean(np.abs(off)) <= tol["corte_s"] / 2), True, peso=0)
        add("ritmo", "atraso médio dos cortes pareados (s)", "-", "-", round(float(np.mean(off)), 3),
            f"±{tol['corte_s'] / 2}", abs(np.mean(off)) <= tol["corte_s"] / 2, abs(np.mean(off)) <= tol["corte_s"])
    if faltando:
        add("ritmo", "cortes do original sem par", ", ".join(f"{c:.2f}" for c in faltando), "-", len(faltando), "0", False,
            len(faltando) <= 1, peso=1.5)
    if sobrando:
        add("ritmo", "cortes a mais na recriação", "-", ", ".join(f"{c:.2f}" for c in sobrando), len(sobrando), "0", False,
            len(sobrando) <= 1, peso=1.5)

    # pareamento de planos por tempo
    pp = []
    for p in O["planos"]:
        meio = (p["inicio"] + p["fim"]) / 2
        q = next((q for q in R["planos"] if q["inicio"] <= meio < q["fim"]), None)
        if q:
            pp.append((p, q))
    rel = [abs(q["duracao"] - p["duracao"]) / p["duracao"] for p, q in pp if p["duracao"] > 0]
    if rel:
        e = float(np.mean(rel))
        add("ritmo", "erro médio na duração dos planos", "-", "-", f"{100 * e:.0f}%", f"≤{100 * tol['duracao_plano_rel']:.0f}%",
            e <= tol["duracao_plano_rel"], e <= 2 * tol["duracao_plano_rel"])

    # --- som
    Ao, Ar = O["audio"], R["audio"]
    if Ao and Ar:
        bo, br = Ao["bpm"], Ar["bpm"]
        if bo and br:
            rel_b = abs(br - bo) / bo
            oitava = min(abs(br - 2 * bo), abs(br - bo / 2)) / bo < tol["bpm_rel"]
            add("som", "BPM", bo, br, round(br - bo, 1), f"±{100 * tol['bpm_rel']:.0f}%" + (" (dobro/metade?)" if oitava else ""),
                rel_b <= tol["bpm_rel"], rel_b <= 2 * tol["bpm_rel"] or oitava, peso=1.5)
        lo, lr = Ao["loudness"]["integrado_lufs"], Ar["loudness"]["integrado_lufs"]
        if lo is not None and lr is not None:
            add("som", "loudness integrado (LUFS)", lo, lr, round(lr - lo, 1), f"±{tol['loudness_lu']} LU",
                abs(lr - lo) <= tol["loudness_lu"], abs(lr - lo) <= 2 * tol["loudness_lu"])
        lo, lr = Ao["loudness"]["lra_lu"], Ar["loudness"]["lra_lu"]
        if tol.get("avaliar_lra") is True and lo is not None and lr is not None:
            add("som", "Loudness Range (LU)", lo, lr, round(lr - lo, 1), f"±{tol['lra_lu']} LU",
                abs(lr - lo) <= tol["lra_lu"], abs(lr - lo) <= 2 * tol["lra_lu"], peso=0.5)
        ko, kr = Ao.get("curva_energia_10hz"), Ar.get("curva_energia_10hz")
        if ko and kr:
            t = np.arange(0, min(ko["t"][-1], kr["t"][-1]), 0.1)
            a = np.interp(t, ko["t"], ko["db"]); b = np.interp(t, kr["t"], kr["db"])
            c = float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else 0.0
            add("som", "forma da curva de energia (correlação)", "-", "-", round(c, 2), f"≥{tol['energia_corr_min']}",
                c >= tol["energia_corr_min"], c >= tol["energia_corr_min"] / 2, peso=1.5)
        so, sr = len(Ao["silencios"]), len(Ar["silencios"])
        add("som", "nº de silêncios", so, sr, sr - so, "±1", abs(sr - so) <= 1, abs(sr - so) <= 2, peso=0.5)
        eo, er = Ao["estereo"]["tipo"], Ar["estereo"]["tipo"]
        add("som", "estéreo", eo, er, "igual" if eo == er else "diferente", "igual", eo == er, True, peso=0.3)

    # --- imagem (por plano pareado)
    det = []
    for p, q in pp:
        d = {"orig": p["n"], "rec": q["n"], "t": round(p["inicio"], 2)}
        if p["cor"] and q["cor"]:
            d["delta_e"] = round(ciede2000(hex_lab(p["cor"]), hex_lab(q["cor"])), 1)
            d["cor_o"], d["cor_r"] = p["cor"], q["cor"]
        d["brilho"] = round(q["brilho"] - p["brilho"], 1)
        d["saturacao"] = round(q["saturacao"] - p["saturacao"], 1)
        if p["quadro"].exists() and q["quadro"].exists():
            d["ssim"] = ssim_imagens(p["quadro"], q["quadro"])
        if p["movimento"] is not None and q["movimento"] is not None:
            d["mov_o"], d["mov_r"] = p["movimento"], q["movimento"]
        st = sim_texto(p["texto"], q["texto"])
        if st is not None:
            d["texto_sim"] = round(st, 2); d["texto_o"], d["texto_r"] = p["texto"], q["texto"]
        det.append(d)
    for chave, nome, lim, menor_melhor in (("delta_e", "cor dominante ΔE2000", tol["delta_e"], True),
                                           ("brilho", "brilho (dif. 0-255)", tol["brilho"], True),
                                           ("saturacao", "saturação (dif. 0-255)", tol["saturacao"], True),
                                           ("ssim", "semelhança estrutural SSIM", tol["ssim_min"], False),
                                           ("texto_sim", "texto na tela (semelhança)", tol["texto_sim_min"], False)):
        vals = [(d["orig"], d[chave]) for d in det if d.get(chave) is not None]
        if not vals:
            continue
        if menor_melhor:
            ruins = [(n, v) for n, v in vals if abs(v) > lim]
            pior = max(vals, key=lambda x: abs(x[1]))
        else:
            ruins = [(n, v) for n, v in vals if v < lim]
            pior = min(vals, key=lambda x: x[1])
        add("imagem", nome, "-", "-", f"{len(vals) - len(ruins)}/{len(vals)} planos ok; pior: plano {pior[0]} ({pior[1]})",
            ("≤" if menor_melhor else "≥") + str(lim), not ruins, len(ruins) <= max(1, len(vals) // 5),
            peso=1.5 if chave in ("delta_e", "ssim") else 1.0)
    movs = [(d["orig"], d["mov_o"], d["mov_r"]) for d in det if "mov_o" in d]
    if movs:
        trocas = [n for n, a, b in movs if (a > 0.3) != (b > 0.3)]
        add("imagem", "plano parado × em movimento", "-", "-",
            "todos coincidem" if not trocas else "divergem: planos " + ", ".join(map(str, trocas)),
            "coincidir", not trocas, len(trocas) <= 1)

    # --- fala
    To, Tr = O["transc"], R["transc"]
    if To and Tr:
        fo = " ".join(s["texto"] for s in To["segmentos"]); fr = " ".join(s["texto"] for s in Tr["segmentos"])
        s = sim_texto(fo, fr)
        if s is not None:
            add("fala", "texto falado (semelhança)", f"{len(fo.split())} palavras", f"{len(fr.split())} palavras",
                round(s, 2), f"≥{tol['fala_sim_min']}", s >= tol["fala_sim_min"], s >= tol["fala_sim_min"] / 2)
        def ppm(T, dur):
            n = sum(len(x["palavras"]) for x in T["segmentos"]); return n / (dur / 60) if dur else 0
        a, b = ppm(To, do), ppm(Tr, dr)
        if a:
            add("fala", "palavras por minuto", round(a), round(b), round(b - a), f"±{100 * tol['ppm_rel']:.0f}%",
                abs(b - a) / a <= tol["ppm_rel"], abs(b - a) / a <= 2 * tol["ppm_rel"])

    # --- encaixe
    ko, kr = (O["corr"] or {}).get("corte_x_batida"), (R["corr"] or {}).get("corte_x_batida")
    if ko and kr:
        a, b = ko["cortes_na_batida_pct"], kr["cortes_na_batida_pct"]
        add("encaixe", "cortes na batida (%)", a, b, round(b - a, 1), f"±{tol['corte_batida_pp']} p.p.",
            abs(b - a) <= tol["corte_batida_pp"], abs(b - a) <= 2 * tol["corte_batida_pp"], peso=1.5)
    return linhas, det, pp


# ----------------------------------------------------------------- saídas
def pares_img(saida, pp, det):
    from PIL import Image, ImageDraw, ImageFont
    L = 240
    try:
        fonte = ImageFont.truetype("DejaVuSans.ttf", 12)
    except OSError:
        fonte = ImageFont.load_default()
    blocos = []
    for (p, q), d in zip(pp, det):
        a = Image.open(p["quadro"]).convert("RGB"); b = Image.open(q["quadro"]).convert("RGB")
        a = a.resize((L, int(L * a.height / a.width))); b = b.resize((L, int(L * b.height / b.width)))
        h = max(a.height, b.height)
        blk = Image.new("RGB", (2 * L + 8, h + 34), "white")
        blk.paste(a, (0, 34)); blk.paste(b, (L + 8, 34))
        dr = ImageDraw.Draw(blk)
        dr.text((2, 2), f"original #{p['n']} {p['inicio']:.2f}s", fill="black", font=fonte)
        dr.text((L + 10, 2), f"recriação #{q['n']} {q['inicio']:.2f}s", fill="black", font=fonte)
        dr.text((2, 17), f"ΔE {d.get('delta_e', '-')}  SSIM {d.get('ssim') if d.get('ssim') is None else round(d['ssim'], 2)}"
                         f"  brilho {d['brilho']:+}", fill="#a00" if (d.get("delta_e") or 0) > TOL["delta_e"] else "#060", font=fonte)
        blocos.append(blk)
    if not blocos:
        return
    col = 3
    W = col * (blocos[0].width + 12)
    alt = max(b.height for b in blocos) + 12
    folha = Image.new("RGB", (W, ((len(blocos) + col - 1) // col) * alt), "#ddd")
    for i, b in enumerate(blocos):
        folha.paste(b, ((i % col) * (blocos[0].width + 12), (i // col) * alt))
    folha.save(saida / "pares-de-planos.jpg", quality=85)


def curvas_img(saida, O, R):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(3, 1, figsize=(15, 7), sharex=True)
    for X, cor, nome in ((O, "#1f5fa8", "original"), (R, "#d35400", "recriação")):
        pl = X["planos"]
        ax[0].step([p["inicio"] for p in pl] + [pl[-1]["fim"]], [p["duracao"] for p in pl] + [pl[-1]["duracao"]],
                   where="post", color=cor, label=nome)
        for p in pl[1:]:
            ax[0].axvline(p["inicio"], color=cor, lw=.6, ls=":")
        if X["audio"] and X["audio"].get("curva_energia_10hz"):
            k = X["audio"]["curva_energia_10hz"]; ax[1].plot(k["t"], k["db"], color=cor, lw=.8, label=nome)
        ax[2].step([p["inicio"] for p in pl], [p["brilho"] for p in pl], where="post", color=cor, label=f"brilho {nome}")
        ax[2].step([p["inicio"] for p in pl], [p["saturacao"] for p in pl], where="post", color=cor, ls="--",
                   label=f"saturação {nome}")
    ax[0].set_ylabel("duração do\nplano (s)"); ax[1].set_ylabel("energia (dB)"); ax[2].set_ylabel("imagem")
    for a in ax:
        a.legend(fontsize=7, loc="upper right")
    ax[-1].set_xlabel("tempo (s)")
    fig.tight_layout(); fig.savefig(saida / "curvas.png", dpi=100); plt.close(fig)


def lado_a_lado(saida, vo, vr):
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(vo), "-i", str(vr), "-filter_complex",
                        "[0:v]scale=-2:720,setsar=1,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:"
                        "text='ORIGINAL':x=10:y=10:fontsize=28:fontcolor=white:borderw=3[a];"
                        "[1:v]scale=-2:720,setsar=1,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:"
                        "text='RECRIAÇÃO':x=10:y=10:fontsize=28:fontcolor=white:borderw=3[b];"
                        "[a][b]hstack=inputs=2:shortest=0[v]",
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
                        str(saida / "lado-a-lado.mp4")], capture_output=True, text=True)
    return r.returncode == 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("original"); ap.add_argument("recriacao"); ap.add_argument("saida")
    ap.add_argument("--idioma"); ap.add_argument("--sem-transcricao", action="store_true")
    ap.add_argument("--sem-video", action="store_true", help="não gera o lado-a-lado.mp4")
    ap.add_argument("--tolerancias", help="YAML com tolerâncias a trocar")
    a = ap.parse_args()
    tol = dict(TOL)
    if a.tolerancias:
        import yaml
        tol.update(yaml.safe_load(open(a.tolerancias, encoding="utf-8")) or {})
    saida = Path(a.saida); saida.mkdir(parents=True, exist_ok=True)
    po, vo = preparar(a.original, saida / "extracao-original", a)
    pr, vr = preparar(a.recriacao, saida / "extracao-recriacao", a)
    O, R = carregar(po), carregar(pr)
    print("→ comparando", flush=True)
    linhas, det, pp = comparar(O, R, tol)
    pares_img(saida, pp, det)
    curvas_img(saida, O, R)
    lado = lado_a_lado(saida, vo, vr) if (vo and vr and not a.sem_video) else None

    pesos = sum(l["peso"] for l in linhas)
    pontos = sum(l["peso"] * (1 if l["status"] == "✅" else 0.5 if l["status"] == "⚠️" else 0) for l in linhas)
    nota = round(100 * pontos / pesos) if pesos else 0
    n = {s: sum(1 for l in linhas if l["status"] == s) for s in ("✅", "⚠️", "❌")}
    piores = sorted([l for l in linhas if l["status"] != "✅"], key=lambda l: (l["status"] != "❌", -l["peso"]))
    md = [f"# Comparação — {Path(a.original).name} × {Path(a.recriacao).name}", "",
          f"**Aderência: {nota}/100** (média ponderada: ✅ vale 1, ⚠️ vale 0,5, ❌ vale 0) — "
          f"{n['✅']} ✅ · {n['⚠️']} ⚠️ · {n['❌']} ❌", ""]
    validos = sum(x.get("ssim") is not None for x in det)
    md += [f"SSIM disponível em {validos}/{len(det)} pares por tempo. Quadro ausente, dimensões incompatíveis ou falha do filtro deixam o par sem medida. Conferir alinhamento e conteúdo. Nota parcial com pesos locais, sem aprovação automática. LRA habilitado no perfil: {tol.get('avaliar_lra') is True}.", ""]
    if piores:
        md += ["## O que mais afasta a recriação do original", ""]
        md += [f"{i}. {l['status']} **{l['dimensao']} — {l['medida']}**: original {l['original']}, recriação "
               f"{l['recriacao']}, diferença {l['diferenca']} (tolerância {l['tolerancia']})" for i, l in enumerate(piores, 1)]
        md.append("")
    md += ["## Todas as medidas", "", "| dimensão | medida | original | recriação | diferença | tolerância | status |",
           "|---|---|---|---|---|---|---|"]
    md += [f"| {l['dimensao']} | {l['medida']} | {l['original']} | {l['recriacao']} | {l['diferenca']} | {l['tolerancia']} | {l['status']} |"
           for l in linhas]
    md += ["", "## Plano a plano", "", "| original | recriação | início | ΔE cor | SSIM | brilho | saturação | texto |",
           "|---|---|---|---|---|---|---|---|"]
    for d in det:
        md.append(f"| #{d['orig']} | #{d['rec']} | {d['t']} | {d.get('delta_e', '-')} | "
                  f"{round(d['ssim'], 2) if d.get('ssim') is not None else '-'} | {d['brilho']:+} | {d['saturacao']:+} | "
                  f"{d.get('texto_sim', '-')} |")
    md += ["", "Arquivos: `pares-de-planos.jpg` (cada plano lado a lado), `curvas.png` (ritmo, energia e imagem sobrepostos)"
           + (", `lado-a-lado.mp4`" if lado else "") + ".", "",
           "_Os números apontam onde olhar. O julgamento final é de olho e ouvido no vídeo lado a lado._"]
    (saida / "comparacao.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (saida / "comparacao.json").write_text(json.dumps({"aderencia": nota, "tolerancias": tol, "medidas": linhas,
                                                       "planos": det}, ensure_ascii=False, indent=1, default=str),
                                           encoding="utf-8")
    print(f"\nAderência {nota}/100 — {n['✅']} ✅ {n['⚠️']} ⚠️ {n['❌']} ❌ — {saida}/comparacao.md")


if __name__ == "__main__":
    main()
