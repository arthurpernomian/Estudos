#!/usr/bin/env python3
"""Confere se uma imagem gerada está no estilo de um quadro de referência (medição objetiva).

Uso:
    python3 ferramentas/verificar_imagem.py GERADA.png REFERENCIA.jpg [--saida relatorio.md]

Mede nos dois arquivos e compara:
  brilho, saturação, contraste       tom geral da imagem
  sombreamento suave (%)             pixels com transição suave de tom (sombra e volume); baixo = "chapado"
  bordas (%)                         densidade de contornos e detalhe
  contorno escuro (%)                pixels quase pretos (linhas grossas e escuras)
  paleta (ΔE2000)                    distância entre as 5 cores dominantes de cada imagem
O teste_verificar_imagem.py confere as tolerâncias locais em controles com alterações conhecidas.
Sai com código 0 se tudo estiver dentro da tolerância.

Mede estilo, não conteúdo: uma imagem pode passar aqui e estar com o enquadramento errado.
O enquadramento se confere de olho, lado a lado.
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comparar import ciede2000, hex_lab  # noqa: E402

# tolerâncias relativas à referência (proposta, 21/12/2026)
TOL = {"brilho": 0.20, "saturacao": 0.25, "contraste": 0.25, "sombreamento_suave": 0.25,
       "bordas": 0.60, "contorno_escuro_pp": 2.5, "paleta_delta_e": 15.0}


def medir(caminho):
    img = cv2.imread(str(caminho))
    if img is None:
        sys.exit(f"não consegui abrir {caminho}")
    img = cv2.resize(img, (960, int(960 * img.shape[0] / img.shape[1])), interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    grad = np.hypot(cv2.Sobel(g, cv2.CV_64F, 1, 0), cv2.Sobel(g, cv2.CV_64F, 0, 1))
    from sklearn.cluster import KMeans
    px = cv2.cvtColor(cv2.resize(img, (160, 90)), cv2.COLOR_BGR2RGB).reshape(-1, 3).astype(float)
    km = KMeans(n_clusters=5, n_init=4, random_state=0).fit(px)
    ordem = np.argsort(-np.bincount(km.labels_, minlength=5))
    paleta = ["#%02x%02x%02x" % tuple(int(c) for c in km.cluster_centers_[j]) for j in ordem]
    return {"brilho": float(g.mean()), "saturacao": float(hsv[..., 1].mean()), "contraste": float(g.std()),
            "sombreamento_suave": float(((grad > 2) & (grad < 20)).mean() * 100),
            "bordas": float(cv2.Canny(g, 80, 160).mean() / 255 * 100),
            "contorno_escuro": float((g < 40).mean() * 100), "paleta": paleta}


def comparar_paletas(a, b):
    """Média, para cada cor de A, da distância à cor mais próxima de B (e vice-versa)."""
    la, lb = [hex_lab(h) for h in a], [hex_lab(h) for h in b]
    d1 = [min(ciede2000(x, y) for y in lb) for x in la]
    d2 = [min(ciede2000(y, x) for x in la) for y in lb]
    return float(np.mean(d1 + d2))


def verificar(gerada, referencia):
    G, R = medir(gerada), medir(referencia)
    linhas = []

    def rel(nome, chave, dica_alto, dica_baixo):
        r, g = R[chave], G[chave]
        if r == 0 and g != 0:
            linhas.append((nome, r, round(g, 3), "indefinida", "base zero", False,
                           "A diferença percentual não existe com referência zero. Conferir a diferença absoluta."))
            return
        dif = (g - r) / r if r else 0.0
        ok = abs(dif) <= TOL[chave]
        dica = "" if ok else (dica_alto if dif > 0 else dica_baixo)
        linhas.append((nome, round(r, 1), round(g, 1), f"{dif:+.0%}", f"±{TOL[chave]:.0%}", ok, dica))

    rel("brilho", "brilho", "mais clara que a referência: peça 'match the reference exposure, less bright'",
        "mais escura: peça 'brighter, match the reference exposure'")
    rel("saturação", "saturacao", "saturada demais: peça 'more muted, desaturated pastel colors, match the reference saturation'",
        "apagada demais: peça 'richer colors, match the reference saturation'")
    rel("contraste", "contraste", "dura demais: peça 'softer contrast, atmospheric haze'",
        "lavada: peça 'stronger contrast, deeper shadows'")
    rel("sombreamento suave", "sombreamento_suave", "volume/gradiente demais: peça 'crisper two-tone cel shading'",
        "chapada: peça 'add the two-tone cel shading with hard-edged shadow shapes and soft ambient gradients from the reference'")
    rel("bordas e detalhe", "bordas", "detalhe ou contorno demais: peça 'fewer interior lines, simpler shapes'",
        "pouco detalhe: peça 'more texture and detail like the reference'")
    r, g = R["contorno_escuro"], G["contorno_escuro"]
    ok = abs(g - r) <= TOL["contorno_escuro_pp"]
    linhas.append(("contorno escuro (% de pixels)", round(r, 1), round(g, 1), f"{g - r:+.1f} p.p.",
                   f"±{TOL['contorno_escuro_pp']} p.p.", ok,
                   "" if ok else ("linhas grossas ou escuras demais: peça 'thinner dark-navy outlines, not black'" if g > r
                                  else "faltam contornos: peça 'dark-navy outlines like the reference'")))
    de = comparar_paletas(G["paleta"], R["paleta"])
    ok = de <= TOL["paleta_delta_e"]
    linhas.append(("paleta (ΔE2000 médio)", " ".join(R["paleta"]), " ".join(G["paleta"]), round(de, 1),
                   f"≤{TOL['paleta_delta_e']}", ok, "" if ok else "cores fora da paleta: repita os hex da referência no prompt"))
    return linhas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("gerada"); ap.add_argument("referencia"); ap.add_argument("--saida")
    a = ap.parse_args()
    linhas = verificar(a.gerada, a.referencia)
    ok = all(l[5] for l in linhas)
    md = [f"# Estilo — {Path(a.gerada).name} × {Path(a.referencia).name}", "",
          f"**{'DENTRO DO ESTILO ✅' if ok else 'FORA DO ESTILO ❌'}** — {sum(l[5] for l in linhas)}/{len(linhas)} medidas ok", "",
          "| medida | referência | gerada | diferença | tolerância | ok | como corrigir no ChatGPT |", "|---|---|---|---|---|---|---|"]
    md += [f"| {n} | {r} | {g} | {d} | {t} | {'✅' if o else '❌'} | {c} |" for n, r, g, d, t, o, c in linhas]
    md += ["", "_Mede estilo, não enquadramento: confira a composição lado a lado com a referência._"]
    txt = "\n".join(md) + "\n"
    print(txt)
    if a.saida:
        Path(a.saida).write_text(txt, encoding="utf-8")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
