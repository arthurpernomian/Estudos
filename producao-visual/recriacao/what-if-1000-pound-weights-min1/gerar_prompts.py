#!/usr/bin/env python3
"""Gera prompts.md (um prompt por plano, para o ChatGPT) e montagem.csv a partir da desmontagem.

Rodar da raiz do repositório:
    python3 producao-visual/recriacao/what-if-1000-pound-weights-min1/gerar_prompts.py
A paleta medida e os tempos vêm de producao-visual/desmontagem/what-if-1000-pound-weights-min1/planos.csv.
"""
import csv
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PLANOS = AQUI.parents[1] / "desmontagem" / "what-if-1000-pound-weights-min1" / "planos.csv"

ESTILO = (
    "STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, "
    "combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading "
    "with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth "
    "of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation."
)
EVITAR_BASE = ("photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, "
               "blurry faces, cropped heads, random unreadable text, borders or frames around the image")
REF_USO = ("REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition "
           "and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must "
           "follow the attached CHARACTER SHEET(S) exactly.")

# ---------------------------------------------------------------- elenco (desenhos próprios)
ELENCO = {
    "MARU": ("MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped "
             "head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes "
             "with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, "
             "navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved "
             "'1000 LB'"),
    "BRUTO": ("BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided "
              "beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, "
              "cocky grin"),
    "VELOZ": ("VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple "
              "and white track jacket (#6b3fa0 / #ffffff), confident smirk"),
    "ALTA": ("ALTA, the tall one (see cast sheet): extremely tall slender woman, high black bun, deep brown skin, "
             "teal-and-orange jersey (#1f8a8a / #e8822e)"),
    "COLOSSO": ("COLOSSO, the giant (see cast sheet): enormous gentle-looking man, twice the width of a normal "
                "athlete, red curly hair, rust-orange tracksuit (#b4502d)"),
    "JUIZ": ("the STARTER, an older official (see cast sheet): white cap, beige jacket, grey moustache, "
             "holds a starting pistol or a red flag"),
}

# ---------------------------------------------------------------- planos
# f = função na história · s = assunto · a = ação/momento · e = enquadramento · c = ângulo e lente
# p = composição · l = luz · m = clima · t = texto na imagem · x = evitar extra · ed = nota de edição
# chars = fichas a anexar · gerar=False -> feito na edição
P = {
1: dict(f="Gancho: o peso voando em direção à câmera",
        s="a heavy steel barbell with stacked iron plates flying straight toward the camera, spinning slightly",
        a="the instant before impact, motion blur on the bar, white comic speed lines streaking from the left",
        e="extreme close-up of the plates, the bar crossing the frame diagonally from bottom-left",
        c="low angle, ultra-wide 18mm lens, strong perspective distortion",
        p="plates fill the right two-thirds, bright blue sky and a blurred stadium edge and green field on the left",
        l="hard midday sun from top-right, metallic rim highlights on the plates",
        m="explosive, sudden, dangerous", t="none", chars=[],
        ed="push-in rápido + tremor de câmera; linhas de velocidade animadas"),
2: dict(f="Apresenta o homem mais forte",
        s="BRUTO", a="swinging the loaded barbell over his shoulder like a bat, grinning with effort",
        e="medium close-up from chest up, barbell bar crossing the top of the frame",
        c="low angle looking up, 28mm lens", p="BRUTO left of center, sky fills the background",
        l="bright sun behind him, warm rim light on his shoulders and beard", m="powerful, cocky",
        t="none", chars=["BRUTO"], ed="leve giro de câmera acompanhando o golpe"),
3: dict(f="Arremesso no estádio",
        s="BRUTO", a="in a wide throwing stance on the stadium grass, swinging the barbell around his body",
        e="wide full-body shot; in the right foreground, a tall out-of-focus official's dark trouser leg, maroon towel "
          "and a camera bag occupy the frame edge",
        c="eye-level, 35mm lens, deep stadium background",
        p="BRUTO center-left, stands full of tiny spectators behind, sun flare top-right",
        l="strong sunlight with lens flare and god rays from the top-right", m="sporting spectacle",
        t="none", chars=["BRUTO"], ed="câmera estável; flare animado"),
4: dict(f="Apresenta o protagonista, impassível",
        s="MARU", a="standing still, arms at his sides, serious unimpressed frown, facing slightly left",
        e="medium shot, waist up", c="eye-level, 50mm lens",
        p="MARU on the right third; behind him on the left, a terracotta-brick academy hall with a teal copper dome "
          "and white trim, green lawn and athletics track lines",
        l="clear midday sun, soft fill", m="calm, defiant", t="none", chars=["MARU"],
        ed="corte seco; pequeno zoom-in"),
5: dict(f="Quadro de impacto (flash)",
        s="graphic impact frame: the barbell hits MARU's neck",
        a="the exact moment of contact, burst of radiating speed lines",
        e="side view two-shot silhouette", c="eye-level, flat graphic",
        p="inverted two-tone ink illustration: cream (#eee3cb) shapes on near-black navy (#1d1f2e); MARU silhouette on "
          "the right, barbell plates on both sides, explosion of radial lines from the contact point",
        l="no realistic light, pure two-tone graphic", m="shock",
        t="none", chars=["MARU"], x="color, gradients, background details",
        ed="dura 2 quadros (0,07 s); emenda com dissolução de 1 quadro para o plano 7"),
6: dict(f="Dissolução (1 quadro) entre 5 e 7", gerar=False, ed="fazer na edição: fusão de 1 quadro entre 5 e 7"),
7: dict(f="O peso não move o protagonista",
        s="BRUTO and MARU", a="BRUTO has swung the barbell into MARU's neck; the bar has bent around MARU, who stands "
        "completely unmoved with a bored look; small dust and paint flecks in the air",
        e="medium two-shot, both waist up", c="eye-level, 35mm lens",
        p="BRUTO on the left, MARU on the right, bent bar between them; stadium stands in the background",
        l="very bright hazy sun, overexposed washed-out sky, strong bloom", m="comic, absurd strength",
        t="none", chars=["MARU", "BRUTO"], ed="tremor curto no impacto; clarão branco que se dissipa"),
8: dict(f="Reação do forte: segura o ferro torto",
        s="BRUTO", a="holding the two bent pieces of the barbell bar, confused grimace",
        e="medium close-up", c="slightly low angle, 35mm lens",
        p="BRUTO centered, the two bent bars vertical in his fists; stadium and a scoreboard behind; a small blue towel "
          "flying in the top-right corner",
        l="bright daylight, blue sky", m="disbelief", t="none", chars=["BRUTO"], ed="zoom-in rápido"),
9: dict(f="Close no protagonista",
        s="MARU", a="close-up of his face, flat unbothered frown; the bent bar pieces slightly visible at frame edges",
        e="close-up of head and shoulders", c="eye-level, 50mm lens, shallow depth of field",
        p="MARU's face centered; blurred academy building and green field behind",
        l="soft daylight, cool lavender shadows on his face", m="deadpan", t="none", chars=["MARU"],
        ed="corte seco"),
10: dict(f="Revela a pulseira de 1000 lb",
         s="MARU's wrist", a="his other hand loosening the heavy gunmetal cuff on his wrist",
         e="extreme close-up of the wrist and cuff", c="top-down slightly angled, macro 85mm lens",
         p="cuff in the center with clear engraved letters, green grass and a red track lane out of focus behind",
         l="daylight with a sharp specular highlight on the metal", m="revelation",
         t="the cuff engraving reads exactly: 1000 LB", chars=["MARU"], ed="leve push-in"),
11: dict(f="Comparação: a pulseira pesa quase um recorde mundial",
         s="MARU's arm holding an opened gunmetal cuff",
         a="beside it, a WHITE CHALK-LINE DRAWING of a weightlifter deadlifting a huge barbell, floating over the scene "
           "as a graphic overlay",
         e="medium wide, arm entering from the left", c="eye-level, 35mm lens",
         p="arm and cuff on the left third, chalk-line weightlifter on the right half, stadium stands and green field "
           "behind, a few cumulus clouds",
         l="bright day, slightly desaturated background so the white lines read clearly", m="explanatory, impressive",
         t="none", chars=["MARU"], x="filled colors inside the chalk drawing",
         ed="o desenho de giz se desenha sozinho (animação de traço)"),
12: dict(f="Estabelece o estádio lotado",
         s="a huge packed athletics stadium", a="crowd of thousands, red running track, field events below",
         e="extreme wide establishing shot", c="high angle from the top of the stands, 24mm lens",
         p="stands curve from the left foreground to the distance, track and field fill the center",
         l="bright afternoon light, slight haze", m="grand scale", t="none", chars=[],
         ed="travelling lateral lento"),
13: dict(f="Mão do protagonista contra o céu",
         s="MARU's hand", a="reaching up toward the sky, fingers relaxed",
         e="close shot of the hand in the top-left", c="very low angle looking up, 24mm lens",
         p="hand top-left, a stone wall and a stadium scoreboard with a cracked screen on the right, blue sky",
         l="sunny, soft shadows", m="anticipation", t="none", chars=["MARU"], ed="tilt para cima"),
14: dict(f="As tornozeleiras: quatro pesos",
         s="MARU's lower legs", a="standing in long grass, gunmetal cuffs on both ankles",
         e="close-up from knees down", c="low angle at grass level, 35mm lens",
         p="both ankles centered, long grass blades in the foreground, a blue-and-white towel lying to the right",
         l="daylight, warm sunlit grass", m="weight, endurance", t="each ankle cuff reads: 1000 LB",
         chars=["MARU"], ed="grama balançando"),
15: dict(f="Plano geral da academia",
         s="the academy grounds", a="a tiny figure throwing a javelin on the lawn",
         e="extreme wide", c="eye-level, 35mm lens",
         p="terracotta-brick academy hall with a teal copper dome in the center background, wide green lawn and "
           "white track lines in the foreground",
         l="clear midday sun", m="calm before the action", t="none", chars=[], ed="estático, 0,4 s"),
16: dict(f="Quadro de impacto: o olho",
         s="graphic impact frame of a single eye", a="burst of radial speed lines from the center",
         e="extreme close-up", c="flat graphic",
         p="two-tone ink: near-black navy background (#1c1d2a) with cream (#ede3cc) radial lines; a dark almond eye "
           "shape left of center",
         l="no realistic light", m="sudden focus", t="none", chars=[], x="color, gradients",
         ed="dura 2 quadros; leva ao plano 18"),
17: dict(f="Primeiro quadro do 18", gerar=False, ed="use a imagem do plano 18 (dura 1 quadro)"),
18: dict(f="Olho do protagonista reflete o campo",
         s="MARU's face", a="extreme close-up of his eyes; a hand holds a pointed metal spike right next to his eye "
         "and he does not blink; the stadium and a running athlete are reflected in his green iris",
         e="extreme close-up of the eye area", c="eye-level, macro lens",
         p="eyes across the frame, spike entering from the right",
         l="soft even light on pale mint skin, cool lavender shadows", m="intense focus",
         t="none", chars=["MARU"], ed="micro zoom-in"),
19: dict(f="Close no rosto, mão com a ponta no queixo",
         s="MARU", a="calm determined face; someone's hand holds the pointed spike under his chin",
         e="close-up, face fills the left two-thirds", c="eye-level, 50mm lens",
         p="face left, hand with spike at the bottom center, blurred stadium on the right",
         l="soft daylight, lavender shadows", m="resolve", t="none", chars=["MARU"], ed="corte seco"),
20: dict(f="Três semanas antes: a pista na chuva",
         s="MARU", a="standing at the far end of a wet running track looking toward camera; muddy footprints on the "
         "track; puddles reflect the sky",
         e="extreme wide, symmetrical one-point perspective down the lanes", c="eye-level at track height, 24mm lens",
         p="track lanes converge to MARU in the center; the academy hall on the right, a long freight train and "
           "banners on the left",
         l="overcast after rain, soft diffused light, wet reflections", m="melancholic, quiet",
         t="none", chars=["MARU"], ed="travelling lento para a frente (7,9 s; o plano mais longo)"),
21: dict(f="Placar: 41 segundos",
         s="a trackside digital timer board and a coach", a="the board displays 41; a coach in a navy tracksuit with "
         "a clipboard looks on, unimpressed",
         e="medium shot", c="eye-level, 35mm lens",
         p="timer board on the left third, coach on the right, rainy stadium stands behind",
         l="overcast, flat", m="humiliation", t="the timer shows only the large number: 41",
         chars=[], ed="corte seco"),
22: dict(f="Comparação: carregando o peso de um carro",
         s="MARU", a="running slowly through puddles; a WHITE CHALK-LINE OUTLINE of a family car surrounds him as a "
         "graphic overlay",
         e="wide shot", c="eye-level, 35mm lens",
         p="MARU center, car outline around him, stands full of spectators with yellow umbrellas behind",
         l="dark overcast, rain-soaked, cool tones", m="burden", t="none", chars=["MARU"],
         x="filled colors inside the car outline", ed="o contorno do carro se desenha; leve travelling lateral"),
23: dict(f="Plateia filma e ri",
         s="spectators' hands holding smartphones", a="POV from the crowd under a green umbrella; the phone screens "
         "show MARU running on the track with laughing-face emoji reactions",
         e="POV medium shot", c="first-person, eye-level, 28mm lens",
         p="main phone centered, two more phones at the edges, wet track blurred behind",
         l="overcast", m="mockery", t="small laughing emoji icons on the phone screen, no words", chars=["MARU"],
         ed="leve tremor de mão"),
24: dict(f="Barra fixa: zero",
         s="MARU", a="hanging from a pull-up bar with straight arms, unable to pull up; a pigeon sits on the bar",
         e="medium wide, full figure", c="low angle, 28mm lens",
         p="MARU centered under the bar, grey stadium structure behind",
         l="overcast", m="struggle", t="none", chars=["MARU"], ed="corte seco"),
25: dict(f="Prancheta com o zero",
         s="a coach's clipboard", a="a hand writes a big 0 next to rows of tally marks; MARU hangs from the bar in the "
         "background",
         e="close-up of the clipboard", c="over-the-shoulder, 35mm lens",
         p="clipboard lower right, MARU small in the top-left",
         l="overcast", m="judgement", t="only tally marks and a large handwritten 0", chars=["MARU"],
         ed="o 0 sendo escrito"),
26: dict(f="A barra entorta antes dos braços",
         s="MARU", a="straining with gritted teeth; the steel pull-up bar bends downward under the weight of his cuffs",
         e="medium shot", c="low angle, 35mm lens", p="MARU centered, bent bar arching above him",
         l="overcast", m="effort, comedy", t="none", chars=["MARU"], ed="tremor; barra entortando"),
27: dict(f="Outro aluno comemora",
         s="ALTA", a="arms raised in celebration; MARU stands small beside her, looking up",
         e="medium wide", c="eye-level, 35mm lens", p="ALTA right of center, MARU on the left edge, bent bar above",
         l="overcast", m="contrast", t="none", chars=["MARU", "ALTA"], ed="corte seco"),
28: dict(f="O ranking da academia",
         s="the academy hall facade", a="a large gold ranking board hangs between the windows; students with "
         "umbrellas gather on the steps",
         e="wide shot", c="eye-level, 28mm lens", p="facade fills the frame, board at the top center",
         l="overcast, warm brick tones", m="status", t="the board has rows of small unreadable names, no legible words",
         chars=[], ed="pan lento"),
29: dict(f="Olhando para baixo: o ranking refletido na poça",
         s="MARU's feet", a="POV looking straight down at his sneakers at the edge of a puddle that reflects the gold "
         "ranking board upside down",
         e="top-down POV", c="first-person looking down, 24mm lens",
         p="sneakers at the bottom, reflection fills the center, red wet track around",
         l="overcast with a bright reflection", m="introspection",
         t="the reflected board is upside down and mostly unreadable", chars=["MARU"], ed="ondulação na poça"),
30: dict(f="O ranking de perto: último lugar",
         s="the gold ranking board", a="close view of the board; MARU's head seen from behind at the bottom of frame",
         e="close-up of the board", c="slightly low angle, 50mm lens",
         p="board fills the top two-thirds, back of MARU's head bottom center",
         l="overcast, warm gold board", m="defeat",
         t="four lines with small icons: SPRINTER, THROWER, TALL ONE, GIANT; last line: 412 OF 412",
         chars=["MARU"], ed="push-in lento"),
31: dict(f="Os quatro campeões vêm até ele",
         s="VELOZ, BRUTO, ALTA and COLOSSO", a="walking side by side toward the camera across the field, crowd with "
         "umbrellas parting",
         e="wide shot, full bodies", c="eye-level, 35mm lens",
         p="the four champions in a row in the center, spectators on both sides",
         l="clearing sky, soft warm light breaking through", m="intimidating",
         t="none", chars=["VELOZ", "BRUTO", "ALTA", "COLOSSO"], ed="travelling para trás"),
32: dict(f="O velocista",
         s="VELOZ", a="walking forward with a cocky grin, jacket half-zipped",
         e="medium wide, full body", c="eye-level, 50mm lens", p="VELOZ centered, blurred crowd behind",
         l="soft warm light", m="arrogance", t="none", chars=["VELOZ"], ed="corte no passo"),
33: dict(f="Largada: atletas nos blocos",
         s="a row of sprinters crouched in starting blocks", a="set position, tense; the starter stands behind with "
         "his pistol raised",
         e="wide shot", c="low angle at track level, 28mm lens",
         p="sprinters diagonal from left to right, academy hall and gold board behind",
         l="warm late-afternoon light", m="tension", t="none", chars=["VELOZ", "JUIZ"], ed="0,27 s"),
34: dict(f="Quadro de impacto da largada (opcional)",
         s="graphic impact frame of the start line", a="same composition as shot 33",
         e="wide", c="low angle", p="inverted two-tone ink: cream (#f7e4c3) shapes on near-black (#1d1522)",
         l="no realistic light", m="bang", t="none", chars=[], x="color, gradients",
         ed="1 quadro. Alternativa sem gerar: inverter e posterizar o plano 33 na edição"),
35: dict(f="O tiro de largada",
         s="the sprinters launching from the blocks", a="VELOZ explodes forward; a puff of white smoke from the "
         "starter's pistol",
         e="wide shot", c="low angle, 28mm lens", p="same layout as shot 33, smoke puff top right",
         l="warm late-afternoon light", m="explosion of speed", t="none", chars=["VELOZ", "JUIZ"], ed="0,3 s"),
36: dict(f="Placar de reação",
         s="a trackside reaction-time board", a="displays 0.110",
         e="medium shot of the board", c="eye-level, 50mm lens", p="board right of center, empty stands behind",
         l="golden hour", m="precision", t="the board reads REACTION and below it 0.110", chars=[],
         ed="números trocando"),
37: dict(f="O juiz com a fumaça",
         s="the STARTER", a="pistol raised, a white smoke puff above it; sprinters out of focus in the lanes",
         e="wide shot", c="eye-level, 35mm lens", p="starter on the left third, track lanes to the right",
         l="golden hour, long shadows", m="officialdom", t="none", chars=["JUIZ"], ed="corte seco"),
38: dict(f="Queima de largada: bandeira vermelha",
         s="the STARTER", a="raising a red flag and pointing; the reaction board beside him reads 0.110",
         e="medium shot", c="eye-level, 35mm lens", p="board on the left, starter on the right",
         l="golden hour, warm sky", m="verdict", t="the board reads REACTION and 0.110", chars=["JUIZ"],
         ed="bandeira tremulando"),
39: dict(f="Atletas voltam caminhando",
         s="three sprinters including VELOZ", a="walking back toward the camera along the track",
         e="medium wide", c="eye-level, 50mm lens", p="athletes centered on the lanes, stands behind",
         l="golden hour backlight, warm glow", m="aftermath", t="none", chars=["VELOZ"], ed="0,37 s; corte no fim"),
}

FOLHAS = [
    ("00a", "Quadro de estilo (style frame)", "estilo.png", []),
    ("00b", "Ficha do protagonista MARU", "ficha_maru.png", ["MARU"]),
    ("00c", "Ficha do elenco", "ficha_elenco.png", ["BRUTO", "VELOZ", "ALTA", "COLOSSO", "JUIZ"]),
]


def main():
    dados = {int(r["plano"]): r for r in csv.DictReader(open(PLANOS, encoding="utf-8"))}
    L = ["# Prompts para gerar as imagens no ChatGPT — 1º minuto",
         "",
         "_Gerado por `gerar_prompts.py` a partir da desmontagem (`producao-visual/desmontagem/what-if-1000-pound-weights-min1/`). "
         "PROPOSTA de 21/12/2026._",
         "",
         "**Princípio:** recriar a *técnica* (enquadramento, ritmo, luz, paleta, recursos gráficos) com personagens e cenário "
         "**próprios**. O mascote, o roteiro e a arte pertencem ao canal original. O quadro original vai anexado só como guia de "
         "enquadramento.",
         "",
         "## Como usar (leia antes)",
         "",
         "1. **Gere primeiro as 3 folhas de referência (00a, 00b, 00c)** e salve em `imagens-geradas/`. Elas garantem que o "
         "personagem e o estilo fiquem iguais em todas as imagens.",
         "2. **Para cada plano:** abra um chat, anexe as imagens listadas em *Anexar*, cole o bloco do prompt inteiro e gere.",
         "3. **Uma imagem por mensagem.** Para corrigir, peça só a mudança: *\"Keep everything exactly the same, only change ...\"*.",
         "4. **Mantenha um chat por personagem principal** (por exemplo, todos os planos do MARU no mesmo chat): a consistência melhora.",
         "5. **Proporção:** os prompts pedem 16:9. Se vier em 3:2 ou quadrado, peça *\"extend to 16:9 landscape\"* ou recorte "
         "na edição (deixe margem). _Os tamanhos aceitos pelo ChatGPT vêm de memória, não conferidos._",
         "6. **Salve como `imagens-geradas/plano_NN.png`** (NN com dois dígitos). Esse é o nome que a montagem espera (`montagem.csv`).",
         "7. **Confira cada imagem** com a lista no fim deste arquivo antes de seguir.",
         "",
         "Os códigos de cor (hex) de cada plano foram **medidos no original** (cores dominantes, da mais para a menos presente).",
         "Os planos 6 e 17 não precisam de imagem: são feitos na edição. O plano 34 é opcional.",
         "",
         "---", ""]

    # folhas de referência
    L += ["## 00a — Quadro de estilo", "", "**Anexar:** `referencias-originais/plano_03.jpg` e `plano_20.jpg` (só como guia de técnica).", "",
          "```", ESTILO,
          "SUBJECT: an empty sunlit athletics stadium beside a terracotta-brick academy hall with a teal copper dome and white trim; "
          "green lawn, red running track with white lanes, packed stands.",
          "FRAMING: wide establishing shot. CAMERA: eye-level, 28mm lens.",
          "LIGHTING: bright midday sun from the top-right with soft lens flare and light haze.",
          "COLOR PALETTE: sky #2578c6 / #6f9ed2, grass #7b8b52 / #6b9d3e, track #853634, brick #874a43, outlines #1d1f2e, highlights #dbd5cd.",
          "PURPOSE: this image is the STYLE REFERENCE for a whole animated short; make the rendering style very clear and consistent.",
          "FORMAT: 16:9 landscape.",
          f"AVOID: people, {EVITAR_BASE}.", "```", "",
          "## 00b — Ficha do protagonista (MARU)", "", "**Anexar:** `imagens-geradas/estilo.png`.", "",
          "```", ESTILO,
          f"SUBJECT: character turnaround sheet of {ELENCO['MARU']}.",
          "LAYOUT: five full-body views on a plain light-grey background (front, three-quarter, side, back, three-quarter back), "
          "plus a row of four head close-ups with expressions: neutral deadpan, determined frown, strained effort, small smile.",
          "CONSISTENCY: same proportions in every view; head about 1/3 of total body height; skinny arms and legs.",
          "FORMAT: 16:9 landscape.",
          f"AVOID: text labels, background scenery, {EVITAR_BASE}.", "```", "",
          "## 00c — Ficha do elenco", "", "**Anexar:** `imagens-geradas/estilo.png` e `imagens-geradas/ficha_maru.png` (para escala).", "",
          "```", ESTILO,
          "SUBJECT: cast line-up sheet, full-body front views side by side on a plain light-grey background, to scale with each other: "
          + "; ".join(ELENCO[k] for k in ("BRUTO", "VELOZ", "ALTA", "COLOSSO", "JUIZ")) + ".",
          "Include MARU from the attached sheet at the far left for scale (he is the smallest).",
          "FORMAT: 16:9 landscape.",
          f"AVOID: text labels, background scenery, {EVITAR_BASE}.", "```", "", "---", ""]

    linhas_csv = []
    for n in sorted(P):
        d, r = P[n], dados[n]
        ini, fim, dur = float(r["inicio"]), float(r["fim"]), float(r["duracao"])
        pal = [x.split(":") for x in r["paleta"].split()]
        pal_txt = ", ".join(f"{h} ({float(q):.0%})" for h, q in pal[:5])
        arq = f"imagens-geradas/plano_{n:02d}.png"
        linhas_csv.append([n, ini, fim, round(dur, 3), arq if d.get("gerar", True) else "(edição)",
                           d.get("ed", ""), d["f"]])
        L += [f"## Plano {n:02d} — {int(ini // 60)}:{ini % 60:05.2f} → {int(fim // 60)}:{fim % 60:05.2f} ({dur:.2f} s)", "",
              f"**Função:** {d['f']}  ", f"**Edição:** {d.get('ed', '-')}", ""]
        if not d.get("gerar", True):
            L += ["_Não gerar imagem._", "", "---", ""]
            continue
        anexos = [f"`referencias-originais/plano_{n:02d}.jpg` (enquadramento)", "`imagens-geradas/estilo.png`"]
        if "MARU" in d["chars"]:
            anexos.append("`imagens-geradas/ficha_maru.png`")
        if any(c != "MARU" for c in d["chars"]):
            anexos.append("`imagens-geradas/ficha_elenco.png`")
        L += [f"**Anexar:** {', '.join(anexos)}", "",
              f"![referência plano {n:02d}](referencias-originais/plano_{n:02d}.jpg)", ""]
        sujeito = d["s"]
        for c in d["chars"]:
            if sujeito.startswith(c) or c in sujeito:
                pass
        descr = "; ".join(ELENCO[c] for c in d["chars"])
        L += ["```", ESTILO,
              f"SUBJECT: {sujeito}." + (f" CHARACTER DESIGN: {descr}." if descr else ""),
              f"ACTION / MOMENT: {d['a']}.",
              f"FRAMING: {d['e']}.",
              f"CAMERA ANGLE & LENS: {d['c']}.",
              f"COMPOSITION: {d['p']}.",
              f"LIGHTING: {d['l']}.",
              f"COLOR PALETTE (measured from the reference, dominant first): {pal_txt}. Keep the overall brightness and "
              f"saturation close to the reference.",
              f"MOOD: {d['m']}.",
              f"TEXT IN IMAGE: {d['t']}.",
              REF_USO,
              "FORMAT: 16:9 landscape, single frame, no panels.",
              f"AVOID: {(d['x'] + ', ') if d.get('x') else ''}{EVITAR_BASE}.",
              "```", "", "---", ""]

    L += ["## Conferência de cada imagem (antes de salvar)", "",
          "- [ ] Enquadramento e ângulo batem com o quadro original (compare lado a lado).",
          "- [ ] Personagem igual à ficha (cor da pele, cabelo, roupa, **4 pulseiras/tornozeleiras \"1000 LB\"** no MARU).",
          "- [ ] Nenhum personagem, rosto ou logo copiado do original.",
          "- [ ] Paleta próxima da medida (luz e saturação do momento: sol → chuva → fim de tarde dourado).",
          "- [ ] Texto na imagem correto e legível só onde pedido (1000 LB, 41, 412 OF 412, REACTION 0.110).",
          "- [ ] Mãos e dedos corretos; nada cortado na borda.",
          "- [ ] 16:9 (ou com margem para recortar).", "",
          "Depois de gerar tudo: eu monto o vídeo no tempo exato de cada plano (`montagem.csv`), com os movimentos de câmera e "
          "as transições da coluna *Edição*, e rodo `ferramentas/comparar.py` contra o original."]
    (AQUI / "prompts.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    with open(AQUI / "montagem.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["plano", "inicio", "fim", "duracao", "imagem", "edicao", "funcao"])
        w.writerows(linhas_csv)
    print(f"prompts.md: {sum(1 for n in P if P[n].get('gerar', True))} planos + 3 folhas; montagem.csv: {len(linhas_csv)} linhas")


if __name__ == "__main__":
    main()
