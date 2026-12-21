#!/usr/bin/env python3
"""Medida de estilo treinada: ORDENA imagens por proximidade com o estilo de referência. NÃO é portão.

Estado em 21/12/2026 (calibração honesta, depois de corrigir 3 vazamentos):
  - versão 1 parecia perfeita, mas reconhecia o CONTEÚDO do vídeo (dava 1,00 a quadros originais em lápis ou pintura);
  - versão 2 aprendeu a nitidez do redimensionamento (o mesmo quadro ia de 0,19 a 0,99);
  - versão 3 aprendeu "ter artefato de JPEG" (o mesmo quadro: 0,18 em PNG, 0,89 em JPG);
  - versão atual: tudo é normalizado (mesma redução e o mesmo JPEG). Separa as rodadas reprovadas pelo usuário
    (AUC 0,93–0,97 com a rodada fora do treino), mas quadros originais novos vão de 0,34 a 1,00.
    Nenhum limiar aprova todo original e reprova todo erro.
Uso correto hoje: comparar VARIANTES do mesmo plano e mostrar o quadrante que mais foge. A aprovação é do usuário.
Para virar portão: treinar com quadros de OUTROS vídeos do mesmo estilo (conteúdo diferente), para o modelo
aprender estilo e não conteúdo.

Substitui o verificar_imagem.py como portão. As medidas globais daquele script (brilho, saturação...) deram
"ok" para imagens que o usuário reprovou. Esta ferramenta aprende o estilo a partir de exemplos
(positivos = quadros das referências-ouro; negativos = anti-exemplos reprovados pelo usuário) e é validada
numa rodada de imagens que não entrou no treino.

Uso:
    python3 ferramentas/estilo.py treinar --pos DIR [DIR...] --neg DIR [DIR...] --saida padrao/estilo-modelo.npz
    python3 ferramentas/estilo.py pontuar --modelo padrao/estilo-modelo.npz IMAGEM [IMAGEM...] [--saida rel.md]

Como funciona:
  - cada imagem vira 5 vetores CLIP (ViT-B-32, laion2b_s34b_b79k): a imagem inteira e os 4 quadrantes;
  - uma regressão logística aprende a separar positivos de negativos;
  - validação: os negativos são agrupados por rodada (prefixo do nome antes de '__', ex.: v1__x.png);
    treina sem uma rodada e testa nela, com metade dos positivos fora do treino;
  - 'pontuar' dá a nota da imagem inteira e de cada quadrante, para mostrar ONDE o estilo foge.
Faixas: ≥ 0,90 dentro · 0,50–0,90 duvidoso (vai para o seu olho) · < 0,50 fora.
"""
import argparse
import datetime as dt
import sys
from pathlib import Path

import numpy as np

EXT = {".jpg", ".jpeg", ".png", ".webp"}
MODELO_CLIP = ("ViT-B-32", "laion2b_s34b_b79k")
FAIXAS = (0.90, 0.50)  # só indicativas (ver docstring)


def imagens(dirs):
    out = []
    for d in dirs:
        p = Path(d)
        out += sorted(x for x in (p.rglob("*") if p.is_dir() else [p]) if x.suffix.lower() in EXT)
    return out


def normalizar(bgr, largura=512):
    """Mesma redução e a mesma suavização para toda imagem, venha de onde vier.
    Na calibração de 21/12/2026, quadros idênticos iam de 0,19 a 0,99 só mudando o jeito de redimensionar."""
    import cv2
    h, w = bgr.shape[:2]
    z = cv2.resize(bgr, (largura, max(2, int(largura * h / w))), interpolation=cv2.INTER_AREA)
    # recodifica tudo no mesmo JPEG: os artefatos de compressão deixam de ser pista
    # (na calibração, o modelo tinha aprendido "tem artefato de JPEG = original")
    ok, enc = cv2.imencode(".jpg", z, [cv2.IMWRITE_JPEG_QUALITY, 70])
    return cv2.imdecode(enc, cv2.IMREAD_COLOR)


def variantes_tecnicas(bgr):
    """Variações técnicas (não de estilo) para o modelo ficar indiferente a nitidez e compressão."""
    import cv2
    h, w = bgr.shape[:2]
    out = []
    z = cv2.resize(cv2.resize(bgr, (w // 3, h // 3), interpolation=cv2.INTER_CUBIC), (w, h), interpolation=cv2.INTER_CUBIC)
    out.append(z)
    out.append(cv2.addWeighted(bgr, 1.8, cv2.GaussianBlur(bgr, (0, 0), 2), -0.8, 0))  # mais nítida
    ok, enc = cv2.imencode(".jpg", bgr, [cv2.IMWRITE_JPEG_QUALITY, 35])
    out.append(cv2.imdecode(enc, cv2.IMREAD_COLOR))
    return out


class Extrator:
    def __init__(self):
        import open_clip
        import torch
        torch.set_grad_enabled(False)
        self.torch = torch
        self.m, _, self.pre = open_clip.create_model_and_transforms(MODELO_CLIP[0], pretrained=MODELO_CLIP[1])
        self.m.eval()

    def __call__(self, caminho):
        from PIL import Image
        import cv2
        bgr = caminho if isinstance(caminho, np.ndarray) else cv2.cvtColor(np.array(Image.open(caminho).convert("RGB")), cv2.COLOR_RGB2BGR)
        im = Image.fromarray(cv2.cvtColor(normalizar(bgr), cv2.COLOR_BGR2RGB))
        w, h = im.size
        partes = [im] + [im.crop((x, y, x + w // 2, y + h // 2)) for y in (0, h // 2) for x in (0, w // 2)]
        e = self.m.encode_image(self.torch.stack([self.pre(c) for c in partes]))
        return self.torch.nn.functional.normalize(e, dim=-1).numpy()  # 5 x 512


def filtros_de_estilo():
    """Alterações que mantêm o conteúdo e trocam o estilo (negativos sintéticos)."""
    import cv2

    def lapis(im):
        g, _ = cv2.pencilSketch(im, sigma_s=60, sigma_r=0.07, shade_factor=0.05)
        return cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)

    def chapado(im):
        z = cv2.pyrMeanShiftFiltering(cv2.resize(im, None, fx=.5, fy=.5), 10, 30)
        return cv2.resize((z // 64) * 64 + 32, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_NEAREST)

    def saturado(im):
        h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(float); h[..., 1] = np.clip(h[..., 1] * 1.9, 0, 255)
        return cv2.cvtColor(h.astype(np.uint8), cv2.COLOR_HSV2BGR)

    def aerografo(im):
        return cv2.bilateralFilter(cv2.GaussianBlur(im, (0, 0), 3), 9, 80, 80)

    def contorno_preto(im):
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        e = cv2.dilate(cv2.Canny(g, 50, 120), np.ones((4, 4), np.uint8))
        z = cv2.bilateralFilter(im, 9, 120, 120); z[e > 0] = 0
        return z

    def foto(im):  # contraste e nitidez "fotográficos"
        z = cv2.detailEnhance(im, sigma_s=12, sigma_r=0.2)
        return cv2.convertScaleAbs(z, alpha=1.3, beta=-25)

    return {"pintura": lambda im: cv2.stylization(im, sigma_s=60, sigma_r=0.45), "lapis": lapis,
            "cinza": lambda im: cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR),
            "chapado": chapado, "saturado": saturado, "aerografo": aerografo, "contorno_preto": contorno_preto,
            "foto": foto}


def ajustar(X, y):
    from sklearn.linear_model import LogisticRegression
    mu, sd = X.mean(0), X.std(0) + 1e-6
    clf = LogisticRegression(C=0.5, max_iter=5000, class_weight="balanced").fit((X - mu) / sd, y)
    return clf.coef_[0], clf.intercept_[0], mu, sd


def prob(X, w, b, mu, sd):
    return 1 / (1 + np.exp(-(((X - mu) / sd) @ w + b)))


def treinar(a):
    import cv2
    from sklearn.metrics import roc_auc_score
    pos, neg = imagens(a.pos), imagens(a.neg)
    if len(pos) < 20 or len(neg) < 4:
        sys.exit(f"poucos exemplos: {len(pos)} positivos, {len(neg)} negativos (mínimo 20 e 4)")
    ex = Extrator()
    print(f"extraindo {len(pos)} positivos e {len(neg)} anti-exemplos...", flush=True)
    P = np.array([ex(p).mean(0) for p in pos]); N = np.array([ex(p).mean(0) for p in neg])
    # positivos extras: as mesmas imagens com variações técnicas (nitidez, reamostragem, compressão)
    print("gerando variações técnicas dos positivos...", flush=True)
    Pv = np.array([ex(v).mean(0) for p in pos for v in variantes_tecnicas(cv2.imread(str(p)))])
    idx_v = np.repeat(np.arange(len(pos)), 3)
    grupos_n = [p.name.split("__")[0] if "__" in p.name else p.parent.name for p in neg]
    # negativos sintéticos: mesmo conteúdo dos positivos, outro estilo (impede que o modelo aprenda só o conteúdo)
    filtros = filtros_de_estilo()
    rng = np.random.default_rng(0)
    amostra = rng.choice(len(pos), min(len(pos), a.sinteticos_por_filtro), replace=False)
    Ns, grupos_s, origem_s = [], [], []
    print(f"gerando negativos sintéticos: {len(filtros)} filtros x {len(amostra)} quadros...", flush=True)
    for nome, f in filtros.items():
        for i in amostra:
            Ns.append(ex(f(cv2.imread(str(pos[i])))).mean(0)); grupos_s.append("filtro:" + nome); origem_s.append(i)
    Ns = np.array(Ns)
    X_neg = np.vstack([N, Ns]); g_neg = np.array(grupos_n + grupos_s); orig = np.array([-1] * len(N) + origem_s)
    metade = np.zeros(len(P), int); metade[rng.permutation(len(P))[len(P) // 2:]] = 1
    val = []
    for g in sorted(set(g_neg)):
        # tira do treino o grupo testado e os quadros positivos de onde os sintéticos testados vieram
        tr_n = (g_neg != g) & ~np.isin(orig, np.where(metade == 1)[0])
        te_n = (g_neg == g) & ((orig == -1) | np.isin(orig, np.where(metade == 1)[0]))
        if te_n.sum() == 0:
            continue
        Ptr = np.vstack([P[metade == 0], Pv[metade[idx_v] == 0]])
        Pte = np.vstack([P[metade == 1], Pv[metade[idx_v] == 1]])
        w, b, mu, sd = ajustar(np.vstack([Ptr, X_neg[tr_n]]), np.r_[np.ones(len(Ptr)), np.zeros(tr_n.sum())])
        pp, pn = prob(Pte, w, b, mu, sd), prob(X_neg[te_n], w, b, mu, sd)
        auc = roc_auc_score(np.r_[np.ones(len(pp)), np.zeros(len(pn))], np.r_[pp, pn])
        val.append({"grupo_testado": g, "auc": round(float(auc), 3), "neg_max": round(float(pn.max()), 3),
                    "pos_p5": round(float(np.percentile(pp, 5)), 3)})
        print(f"  sem '{g}' no treino: AUC {auc:.3f} · maior nota negativa {pn.max():.2f} · positivos p5 {np.percentile(pp, 5):.2f}")
    w, b, mu, sd = ajustar(np.vstack([P, Pv, X_neg]), np.r_[np.ones(len(P) + len(Pv)), np.zeros(len(X_neg))])
    np.savez(a.saida, w=w, b=b, mu=mu, sd=sd,
             meta=np.array([str({"clip": MODELO_CLIP, "data": dt.date.today().isoformat(), "positivos": len(pos),
                                 "anti_exemplos": len(neg), "sinteticos": len(Ns), "grupos": sorted(set(g_neg.tolist())),
                                 "validacao": val, "faixas": FAIXAS})]))
    print(f"modelo salvo em {a.saida}")
    ruins = [v for v in val if v["auc"] < 0.9]
    if ruins:
        print("ATENÇÃO: grupos mal separados (AUC < 0,90): " + ", ".join(v["grupo_testado"] for v in ruins))


def pontuar(a):
    d = np.load(a.modelo, allow_pickle=True)
    w, b, mu, sd = d["w"], d["b"], d["mu"], d["sd"]
    ex = Extrator()
    nomes_q = ["sup. esq.", "sup. dir.", "inf. esq.", "inf. dir."]
    L = [f"# Estilo — {dt.date.today():%d/%m/%Y}", "", f"Modelo: `{a.modelo}` · {d['meta'][0]}", "",
         "| imagem | nota | resultado | " + " | ".join(nomes_q) + " |", "|---|---|---|" + "---|" * 4]
    pior = 1.0
    for p in imagens(a.imagens):
        E = ex(p)
        geral = float(prob(E.mean(0, keepdims=True), w, b, mu, sd)[0])
        q = prob(E[1:], w, b, mu, sd)
        res = "mais perto" if geral >= FAIXAS[0] else "intermediário" if geral >= FAIXAS[1] else "longe"
        L.append(f"| {p.name} | {geral:.2f} | {res} | " + " | ".join(f"{x:.2f}" for x in q) + " |")
        pior = min(pior, geral)
    L += ["", "Use para ORDENAR variantes do mesmo plano; quadrantes com nota baixa mostram onde o estilo foge.",
          "NÃO é aprovação: quadros originais novos variam de 0,34 a 1,00 nesta versão (ver docstring).",
          "_Limite: o modelo aprende com as referências-ouro e os anti-exemplos que existem hoje. Sua avaliação continua decidindo._"]
    txt = "\n".join(L) + "\n"
    print(txt)
    if a.saida:
        Path(a.saida).write_text(txt, encoding="utf-8")
    sys.exit(0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("treinar"); t.add_argument("--pos", nargs="+", required=True); t.add_argument("--neg", nargs="+", required=True)
    t.add_argument("--saida", required=True)
    t.add_argument("--sinteticos-por-filtro", type=int, default=30)
    s = sub.add_parser("pontuar"); s.add_argument("--modelo", required=True); s.add_argument("imagens", nargs="+"); s.add_argument("--saida")
    a = ap.parse_args()
    treinar(a) if a.cmd == "treinar" else pontuar(a)


if __name__ == "__main__":
    main()
