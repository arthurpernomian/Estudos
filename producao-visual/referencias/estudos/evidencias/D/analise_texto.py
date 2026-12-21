"""Estudo D — métricas de roteiro/texto a partir de transcrição com tempos por palavra.
Uso: python3 -I analise_texto.py transcricao.json [planos.csv] [t_ini t_fim]
Saída: JSON com métricas (impresso). Sílabas: heurística por grupos vogais (aprox., ver calibração)."""
import json, re, sys, csv, random, statistics as st

def silabas_en(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    if not w: return 0
    g = re.findall(r"[aeiouy]+", w)
    n = len(g)
    if w.endswith("e") and not w.endswith(("le","ee","ye")) and n > 1: n -= 1
    if w.endswith("ed") and not w.endswith(("ted","ded")) and n > 1: n -= 1
    return max(n, 1)

NUM_PAL = {"0":"zero"}
def num_para_silabas(tok):
    # números escritos em algarismo são falados; estimativa de sílabas faladas
    d = re.sub(r"[^0-9]", "", tok)
    if not d: return None
    tab = {"400":3, "10":1, "11":2, "41":3, "4,000":4, "4000":4, "412":6, "1000":3, "3":1}
    return tab.get(d, max(2, len(d)))

def main():
    tj = json.load(open(sys.argv[1]))
    planos = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2].endswith(".csv") else None
    rng = [float(x) for x in sys.argv[-2:]] if len(sys.argv) >= 5 else None
    segs = tj["segmentos"]
    if rng: segs = [s for s in segs if s["inicio"] >= rng[0] and s["inicio"] < rng[1]]
    words = [w for s in segs for w in s["palavras"]]
    t0 = rng[0] if rng else 0.0
    t1 = rng[1] if rng else max(w["f"] for w in words)
    janela = t1 - t0
    texto = " ".join(s["texto"] for s in segs)
    # frases
    frases = [f.strip() for f in re.split(r"(?<=[.!?])\s+", texto) if f.strip()]
    tam = [len(f.split()) for f in frases]
    # fala: soma das durações de segmento; e de palavras
    fala_seg = sum(s["fim"] - s["inicio"] for s in segs)
    fala_pal = sum(w["f"] - w["i"] for w in words)
    # pausas entre palavras
    gaps = [b["i"] - a["f"] for a, b in zip(words, words[1:])]
    sil = 0
    for w in words:
        n = num_para_silabas(w["p"])
        sil += n if n is not None else silabas_en(w["p"])
    nw = len(words)
    asl = nw / len(frases); asw = sil / nw
    fre = 206.835 - 1.015 * asl - 84.6 * asw
    fkgl = 0.39 * asl + 11.8 * asw - 15.59
    nums = re.findall(r"\b\d[\d,\.]*\b|\b(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|million|billion|first|second|third)\b", texto, re.I)
    pron = {k: len(re.findall(r"\b%s\b" % k, texto, re.I)) for k in ["you","your","i","my","we","he","his","they"]}
    out = dict(janela_s=round(janela,2), palavras=nw, frases=len(frases),
        palavras_por_frase=dict(media=round(st.mean(tam),2), mediana=st.median(tam), min=min(tam), max=max(tam), lista=tam),
        frases_ate_4_palavras=sum(1 for x in tam if x <= 4),
        wpm_total=round(nw / janela * 60, 1), wpm_durante_segmentos=round(nw / fala_seg * 60, 1),
        wpm_articulacao_palavras=round(nw / fala_pal * 60, 1),
        fracao_tempo_com_fala_seg=round(fala_seg / janela, 3),
        pausas_entre_palavras=dict(n_maior_0_3s=sum(1 for g in gaps if g > 0.3), n_maior_1s=sum(1 for g in gaps if g > 1.0), maior=round(max(gaps),2)),
        silabas_aprox=sil, silabas_por_palavra=round(asw,3), silabas_por_seg_fala=round(sil / fala_seg, 2),
        flesch_reading_ease_en=round(fre,1), flesch_kincaid_grade_en=round(fkgl,1),
        flesch_pt_martins_se_aplicado=round(248.835 - 1.015*asl - 84.6*asw,1),
        numeros_e_quantificadores=nums, pronomes=pron)
    if planos:
        cortes = [float(r["inicio"]) for r in csv.DictReader(open(planos))][1:]
        if rng: cortes = [c for c in cortes if t0 < c < t1]
        inicios_frase = []
        # início de frase = primeira palavra após ponto final
        prev_end = True
        for w in words:
            if prev_end: inicios_frase.append(w["i"])
            prev_end = bool(re.search(r"[.!?]$", w["p"]))
        def dist_min(t, arr): return min(abs(t - a) for a in arr)
        def em_fala(c): return any(w["i"] < c < w["f"] for w in words)
        def em_pausa(c):
            for a, b in zip(words, words[1:]):
                if a["f"] <= c <= b["i"]: return True
            return c < words[0]["i"] or c > words[-1]["f"]
        fronteiras = [w["i"] for w in words] + [w["f"] for w in words]
        d_frase = [dist_min(c, inicios_frase) for c in cortes]
        d_front = [dist_min(c, fronteiras) for c in cortes]
        # linha de base: cortes aleatórios uniformes na mesma janela (1000 sorteios)
        random.seed(1)
        base_frase, base_front, base_fala = [], [], []
        for _ in range(1000):
            rc = [random.uniform(t0, t1) for _ in cortes]
            base_frase.append(sum(1 for c in rc if dist_min(c, inicios_frase) <= 0.5) / len(rc))
            base_front.append(sum(1 for c in rc if dist_min(c, fronteiras) <= 0.1) / len(rc))
            base_fala.append(sum(1 for c in rc if em_fala(c)) / len(rc))
        out["alinhamento_cortes"] = dict(
            n_cortes=len(cortes),
            cortes_dentro_de_palavra=sum(1 for c in cortes if em_fala(c)),
            cortes_em_pausa_ou_entre_palavras=sum(1 for c in cortes if em_pausa(c)),
            fracao_cortes_a_0_5s_de_inicio_de_frase=round(sum(1 for d in d_frase if d <= 0.5) / len(cortes), 3),
            base_aleatoria_mesma_medida=round(st.mean(base_frase), 3),
            fracao_cortes_a_0_1s_de_fronteira_de_palavra=round(sum(1 for d in d_front if d <= 0.1) / len(cortes), 3),
            base_aleatoria_fronteira=round(st.mean(base_front), 3),
            fracao_cortes_dentro_de_palavra=round(sum(1 for c in cortes if em_fala(c)) / len(cortes), 3),
            base_aleatoria_dentro_de_palavra=round(st.mean(base_fala), 3),
            frases_com_corte_a_0_5s_do_inicio=sum(1 for f in inicios_frase if any(abs(f - c) <= 0.5 for c in cortes)),
            n_inicios_frase=len(inicios_frase),
            detalhe=[dict(corte=round(c,3), dist_inicio_frase=round(a,2), dist_fronteira=round(b,2), dentro_de_palavra=em_fala(c)) for c, a, b in zip(cortes, d_frase, d_front)])
    print(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
