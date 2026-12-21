#!/usr/bin/env python3
"""Prompts v4: a geração parte da ESTRUTURA da imagem, não do texto.

Rodar da raiz do repositório:
    python3 producao-visual/recriacao/what-if-1000-pound-weights-min1/gerar_prompts_v4.py

Diferenças da v3 (diagnóstico em producao-visual/referencias/diagnostico-recriacao-21-12.md):
  - MODO ESTUDO: edita o próprio quadro original e troca só o personagem (seleção do ChatGPT). O estilo vem
    dos pixels, não da descrição. O resultado contém a arte original: só para estudo privado, nunca publicar.
  - MODO AUTORAL: gera do zero, mas seguindo o DESENHO DE LINHAS do plano (composição exata) e a FICHA
    VISUAL (recortes 1:1 de linha e sombra), com as medidas do próprio plano.
  - As fichas de personagem saem por edição de quadros originais (plano 4 → MARU; plano 40 → os quatro;
    plano 47 → juiz), para nascerem no estilo do vídeo.
  - Cada prompt traz as medidas do plano: cor e espessura da linha, nº de tons, cor da sombra e da luz, saturação.
"""
import csv
import json
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from gerar_prompts import ELENCO, P  # noqa: E402

DESM = AQUI.parents[1] / "desmontagem" / "what-if-1000-pound-weights-min1"
ATTR = json.loads((DESM / "fichas-visuais" / "atributos.json").read_text())
VERSAO = "v4.1"

# quem, no quadro original, ocupa o lugar de cada personagem nosso
NO_ORIGINAL = {
    "MARU": "the small character with the round white head and yellow tank top",
    "BRUTO": "the red-haired bearded strongman in the blue singlet",
    "VELOZ": "the blond sprinter in the red-and-white jacket",
    "ALTA": "the tall slim woman in the teal top",
    "COLOSSO": "the big muscular bald man",
    "JUIZ": "the older starter official in the cap",
}
REFS_PERSONAGEM = {"MARU": "maru_ref.png", "BRUTO": "elenco_ref.png", "VELOZ": "elenco_ref.png",
                   "ALTA": "elenco_ref.png", "COLOSSO": "elenco_ref.png", "JUIZ": "juiz_ref.png"}


def medidas(n):
    a = ATTR[str(n)]
    lc = a["linha_cor"] or "#1d1f2e"
    return (f"outline color {lc}; outline thickness about {a['linha_espessura_px'][0]:.0f} px at 1920x1080 "
            f"(up to {a['linha_espessura_px'][1]:.0f} px on outer silhouettes); about {a['niveis_de_tom']} distinct tone steps; "
            f"cel shading with hard-edged shadow shapes; shadow color {a['sombra_cor']}; light/rim color {a['luz_cor']}; "
            f"median saturation about {a['saturacao_mediana_pct']}%")


CONFERIR = """Put your result side by side with the ORIGINAL reference frame. List every difference in: (1) camera and framing,
(2) position and size of each element, (3) outline color and thickness, (4) shading: number of tones and hard edges,
(5) shadow and light colors, (6) saturation and contrast, (7) character proportions and face style, (8) anything
changed outside what was asked. Then make ONE new image that fixes every difference."""


ANCORA = ("Draw them EXACTLY like the untouched people and objects in this same image: the same simplified faces (small dark eyes, "
          "one short line for the nose, a short mouth line, very few wrinkles), the same flat two-tone shading with large shadow "
          "planes and hard edges, the same line weight and line color, the same light and haze. Bodies are simple shapes with only "
          "2-3 contour lines per limb: no muscle definition, no skin texture, no extra facial detail, no anime or comic-book rendering.")


def estudo(n, d):
    chars = d.get("chars", [])
    if not chars:
        return None
    alvo = "; ".join(f"replace {NO_ORIGINAL[c]} with {c} from the attached character reference" for c in chars)
    return (f"Edit ONLY the selected area of this image. {alvo[0].upper() + alvo[1:]}: same pose, same size, same position, "
            f"same lighting direction. Everything outside the selection must stay exactly as it is.\n"
            f"{ANCORA}\nMeasured on this frame: {medidas(n)}.\n"
            f"Do not change camera, framing, background, light, colors or line style. Our character designs: "
            + "; ".join(ELENCO[c].replace(" (see character sheet)", "").replace(" (see cast sheet)", "") for c in chars) + ".")


def autoral(n, d):
    chars = d.get("chars", [])
    return (f"Create a new image that follows the attached LINE DRAWING exactly: every contour, the camera, the framing and the "
            f"position of every element. Render it in the style shown in the attached STYLE SHEET (the 4 zoomed crops show the real "
            f"line and shading): {medidas(n)}.\n"
            f"Scene: {d['s']}. Moment: {d['a']}. Light: {d['l']}. Mood: {d['m']}. Text in image: {d['t']}.\n"
            + (f"The characters in the drawing become ours: " + "; ".join(f"{NO_ORIGINAL[c]} → {c}" for c in chars)
               + " (use the attached character reference for their design, keep the pose and size from the line drawing).\n" if chars else "")
            + "Buildings become our terracotta-brick academy hall with a teal copper dome. No logos. 16:9, one single frame.")


ETAPA0 = [  # (nome, plano, personagens editados NESTA passada, arquivo a salvar, passo)
    ("00a_maru", 4, ["MARU"], "maru_ref.png", ""),
    ("00b1_alta", 40, ["ALTA"], "elenco_passo1.png", "edite o quadro original do plano 40"),
    ("00b2_bruto", 40, ["BRUTO"], "elenco_passo2.png", "edite o resultado do passo 1 (elenco_passo1.png)"),
    ("00b3_colosso", 40, ["COLOSSO"], "elenco_passo3.png", "edite o resultado do passo 2"),
    ("00b4_veloz", 40, ["VELOZ"], "elenco_ref.png", "edite o resultado do passo 3"),
    ("00c_juiz", 47, ["JUIZ"], "juiz_ref.png", ""),
]

LEIA_ME = """COMO USAR (versão 4.1) — a imagem parte do QUADRO ORIGINAL, não do texto

O QUE MUDOU NA 4.1 (depois da etapa 0 da v4):
  - UM personagem por edição: seleções grandes fazem o modelo redesenhar no estilo dele.
  - NÃO anexe as fichas antigas (v1/v2): a imagem de referência transfere o estilo junto com o design.
    Foi isso que deixou os 4 atletas com cara de quadrinho.
  - O prompt manda copiar o desenho das pessoas que ficaram intactas na mesma imagem.
  - BRUTO e COLOSSO agora são "fortes com formas simples", não fisiculturistas.

Pastas:  referencias/ = quadros originais · linhas/ = desenho de linhas de cada plano · fichas/ = recortes do estilo
         prompts/ = um arquivo por imagem

ETAPA 0 — personagens no estilo do vídeo (faça primeiro):
  00a_maru e 00c_juiz: já feitos na v4 (juiz aprovado como próximo; MARU no estilo, mas parecido demais com o mascote original
  para o modo autoral). 00b1→00b4: os 4 atletas, UM POR VEZ, cada passo editando o resultado do anterior.
  O último salva como elenco_ref.png.

PLANOS — cada arquivo tem 2 modos:
  MODO ESTUDO (comece por ele): anexe o quadro original e a(s) ficha(s) de personagem, selecione só o personagem e cole.
     É o mais fiel. O resultado CONTÉM A ARTE DO CANAL ORIGINAL: serve só para estudo privado. Não publique.
  MODO AUTORAL: anexe o desenho de linhas, a ficha de estilo e as fichas de personagem e cole. A imagem é sua, mas fica menos fiel.
  CONFERÊNCIA: depois de gerar, cole o texto de conferência. Ele lista as diferenças e corrige.

Salve como plano_NN.png e me mande. Plano sem personagem não tem modo estudo (o quadro já é o original).
"""


def main():
    planos = {int(r["plano"]): r for r in csv.DictReader(open(DESM / "planos.csv", encoding="utf-8"))}
    pac = AQUI / "pacote-chatgpt-v4"
    if pac.exists():
        shutil.rmtree(pac)
    for sub in ("prompts", "referencias", "linhas", "fichas"):
        (pac / sub).mkdir(parents=True)
    for f in (AQUI / "referencias-originais").glob("*.jpg"):
        shutil.copy(f, pac / "referencias" / f.name)
    for f in (DESM / "fichas-visuais" / "linhas").glob("*.png"):
        shutil.copy(f, pac / "linhas" / f.name)
    for f in (DESM / "fichas-visuais").glob("plano_*.jpg"):
        shutil.copy(f, pac / "fichas" / f.name)
    md = [f"# Prompts {VERSAO} — a imagem parte do quadro original", "",
          "_Gerado por `gerar_prompts_v4.py`. 21/12/2026. PROPOSTA. Ver o LEIA-ME do pacote para o passo a passo._", "",
          "**Modo estudo** = editar o quadro original e trocar só o personagem (mais fiel; **contém a arte original: não publicar**). "
          "**Modo autoral** = gerar a partir do desenho de linhas + ficha de estilo (publicável, menos fiel).", "", "## Etapa 0 — personagens no estilo", ""]
    for nome, n, chars, salvar, passo in ETAPA0:
        txt = estudo(n, {"chars": chars}).replace(" from the attached character reference", " (design described below)")
        corpo = (f"{nome} ({VERSAO}) — salve como {salvar}\n"
                 + (f"PASSO: {passo}.\n" if passo else "")
                 + f"ANEXE SÓ a imagem a editar ({'referencias/plano_%02d.jpg' % n if not passo or 'original' in passo else 'o resultado anterior'}). "
                   "NÃO anexe fichas antigas: imagem de referência passa o ESTILO junto com o design.\n"
                 + "Selecione SÓ este personagem (seleção pequena, só o corpo dele) e cole:\n\n" + txt
                 + "\n\n-------- CONFERÊNCIA --------\n" + CONFERIR + "\n")
        (pac / "prompts" / f"{nome}.txt").write_text(corpo, encoding="utf-8")
        md += [f"### {nome} → `{salvar}` (editar o plano {n})", "", "```", corpo, "```", ""]
    for n in sorted(P):
        d, r = P[n], planos[n]
        if not d.get("gerar", True):
            md += [f"## Plano {n:02d} — só edição", "", d.get("ed", ""), ""]
            continue
        refs = sorted({REFS_PERSONAGEM[c] for c in d.get("chars", [])})
        partes = [f"plano_{n:02d} ({VERSAO}) — {d['f']} — {float(r['duracao']):.2f} s — salve como plano_{n:02d}.png", ""]
        e = estudo(n, d)
        if e:
            partes += ["==== MODO ESTUDO (mais fiel; contém a arte original — NÃO PUBLICAR) ====",
                       f"ANEXE: referencias/plano_{n:02d}.jpg (a imagem a editar) + {', '.join(refs)}",
                       "Selecione só o(s) personagem(ns) a trocar e cole:", "", e, ""]
        partes += ["==== MODO AUTORAL (publicável) ====",
                   f"ANEXE: linhas/plano_{n:02d}.png (composição) + fichas/plano_{n:02d}.jpg (estilo)" + (f" + {', '.join(refs)}" if refs else ""),
                   "", autoral(n, d), "", "-------- CONFERÊNCIA (depois de gerar) --------", CONFERIR]
        corpo = "\n".join(partes) + "\n"
        (pac / "prompts" / f"plano_{n:02d}.txt").write_text(corpo, encoding="utf-8")
        md += [f"## Plano {n:02d} — {d['f']}", "", f"![original](referencias-originais/plano_{n:02d}.jpg)", "", "```", corpo, "```", ""]
    (pac / "LEIA-ME.txt").write_text(LEIA_ME, encoding="utf-8")
    (AQUI / "prompts-v4.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    z = shutil.make_archive(str(AQUI / "pacote-chatgpt-v4"), "zip", AQUI, "pacote-chatgpt-v4")
    print(f"{VERSAO}: {len(list((pac / 'prompts').glob('*.txt')))} prompts → {z}")


if __name__ == "__main__":
    main()
