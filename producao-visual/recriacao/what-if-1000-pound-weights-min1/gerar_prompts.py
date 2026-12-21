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

VERSAO = "v3"
# DNA do estilo: observado nos quadros originais em 21/12/2026 (recortes ampliados dos planos 2, 9, 31)
# e nas medições (saturação média ~37%, contraste moderado, 33-39% de pixels com gradiente suave).
ESTILO = """STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black."""
NUNCA = ("chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, "
         "thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), "
         "anime-background painting style, copying any character, face, costume, logo or building from the reference")
EVITAR_BASE = ("watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, "
               "random unreadable text, borders, split panels")
OLHAR = ("LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) "
         "and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame "
         "(left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; "
         "(6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and "
         "two-tone shading style described in STYLE DNA.")
MUDAR = ("CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our "
         "terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in "
         "TEXT IN IMAGE.")
REF_USO = ""

# ---------------------------------------------------------------- elenco (desenhos próprios)
ELENCO = {
    "MARU": ("MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with "
             "believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin "
             "(#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; "
             "SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one "
             "short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white "
             "sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'"),
    "BRUTO": ("BRUTO, the strongman/thrower (see cast sheet): big, strong man drawn with SIMPLE broad shapes (not a "
              "bodybuilder: no individual muscle lines), shaved head, short thick black beard with one braid, warm tan skin, "
              "olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin"),
    "VELOZ": ("VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple "
              "and white track jacket (#6b3fa0 / #ffffff), confident smirk"),
    "ALTA": ("ALTA, the tall one (see cast sheet): extremely tall slender woman, high black bun, deep brown skin, "
             "teal-and-orange jersey (#1f8a8a / #e8822e)"),
    "COLOSSO": ("COLOSSO, the giant (see cast sheet): the tallest and heaviest athlete, drawn as one heavy simple silhouette "
                "(no muscle definition), short black flat-top haircut, calm serious face, slate-grey sleeveless top and "
                "charcoal track pants (#5a616c / #2e3440)"),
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

# ---------------------------------------------------------------- v3: planos conferidos por pessoa
# A v1/v2 usavam 39 planos da detecção automática; a conferência de 21/12/2026 achou 9 cortes perdidos
# (cortes-conferidos.csv na desmontagem). P_V1 fica como estava; P é a lista de 48 planos.
P_V1 = P
NOVOS = {
    12: dict(f="Quadro de impacto (flash) antes do estádio", gerar=False, ed="2 quadros: inverter/posterizar o plano 14 na edição"),
    13: dict(f="Estádio com linhas de impacto", gerar=False, ed="plano 14 com linhas radiais de impacto desenhadas na edição"),
    16: dict(f="Braço do protagonista avança (entra o chicote)", s="MARU's arm",
             a="reaching forward toward the camera over a sunlit stone wall; a small paper card flies away in the sky",
             e="close shot of forearm and hand entering from the bottom-left", c="low angle, 24mm lens",
             p="arm diagonal from bottom-left to center-right, blue sky, a stadium scoreboard top-right",
             l="sunny, soft shadows", m="momentum", t="none", chars=["MARU"], ed="termina em chicote (whip pan) borrado para o 17"),
    17: dict(f="Pulseira de 1000 lb em movimento", s="MARU's wrist with the gunmetal cuff",
             a="the cuff swings into view; strong directional motion blur in the background",
             e="close-up of the wrist and cuff", c="eye-level, 50mm lens",
             p="cuff center-left, a bystander's navy trouser leg on the right, grass and track blurred behind",
             l="daylight, specular highlight on the metal", m="weight in motion", t="the cuff reads exactly: 1000 LB",
             chars=["MARU"], ed="entra e sai com chicote (whip pan)"),
    19: dict(f="Chicote: a mão varre a tela", s="MARU's open hand",
             a="sweeping across the frame toward the right, heavy motion blur", e="close-up of the hand",
             c="eye-level, 35mm lens", p="hand on the right half, stadium smeared into streaks",
             l="daylight", m="speed", t="none", chars=["MARU"],
             ed="é quase uma transição; alternativa sem gerar: borrar o plano 18 na edição"),
    22: dict(f="Primeiro quadro do 23", gerar=False, ed="use a imagem do plano 23 (dura 1 quadro)"),
    25: dict(f="Olhar desconfiado", s="MARU's eyes",
             a="one eye half-closed in a skeptical squint, the other wide open; a tiny reflection of the field in the squinting eye",
             e="extreme close-up of both eyes, the face fills the frame", c="eye-level, macro lens",
             p="eyes across the upper middle of the frame", l="soft even light, lavender shadows", m="suspicion",
             t="none", chars=["MARU"], ed="micro push-in"),
    26: dict(f="Três semanas antes: zombaria na pista", s="MARU walking slowly on a wet red running track",
             a="spectators in the foreground raise their arms holding smartphones to film him; a trackside sign reads FINALS: 21 DAYS",
             e="wide shot", c="high angle from the stands, 35mm lens",
             p="sign top-left, MARU in the center, raised arms and phones across the bottom third, athletes training in the background",
             l="overcast, wet reflections", m="mockery", t="the sign reads exactly: FINALS: 21 DAYS", chars=["MARU"],
             ed="leve travelling lateral"),
    34: dict(f="A barra fixa vista de longe", s="MARU hanging from a pull-up rig",
             a="feet dangling over blue crash mats with small dust puffs; coaches with clipboards and spectators with umbrellas watch",
             e="wide shot", c="eye-level, 28mm lens", p="rig centered with MARU in the middle, observers on both sides, grey stadium behind",
             l="overcast", m="public failure", t="none", chars=["MARU"], ed="corte seco"),
    39: dict(f="A multidão se abre", s="spectators with umbrellas in the foreground and four distant figures",
             a="the crowd parts; the four champions are seen far away, walking toward the camera",
             e="wide shot", c="eye-level, 35mm lens, shallow depth of field",
             p="spectators framing the left and right edges, four small figures in the center",
             l="clearing sky, soft warm light", m="anticipation", t="none",
             chars=["VELOZ", "BRUTO", "ALTA", "COLOSSO"], ed="travelling para a frente"),
}
DE_V1 = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 10, 11: 11, 14: 12, 15: 13, 18: 14, 20: 15, 21: 16,
         23: 18, 24: 19, 27: 20, 28: 21, 29: 22, 30: 23, 31: 24, 32: 25, 33: 26, 35: 27, 36: 28, 37: 29, 38: 30,
         40: 31, 41: 32, 42: 33, 43: 34, 44: 35, 45: 36, 46: 37, 47: 38, 48: 39}
AJUSTE_ED = {21: "dura 2 quadros; leva ao plano 23", 27: "travelling lento para a frente (4,0 s)",
             43: "1 quadro. Alternativa sem gerar: inverter e posterizar o plano 42 na edição",
             40: "travelling para trás; os quatro mais perto da câmera"}
P = {}
for _n in range(1, 49):
    _d = dict(NOVOS[_n]) if _n in NOVOS else dict(P_V1[DE_V1[_n]])
    if _n in AJUSTE_ED:
        _d["ed"] = AJUSTE_ED[_n]
    P[_n] = _d

FOLHAS = [
    ("00a", "Quadro de estilo (style frame)", "estilo.png", []),
    ("00b", "Ficha do protagonista MARU", "ficha_maru.png", ["MARU"]),
    ("00c", "Ficha do elenco", "ficha_elenco.png", ["BRUTO", "VELOZ", "ALTA", "COLOSSO", "JUIZ"]),
]


MSG1 = """MESSAGE 1 of 3 - ANALYSE (do not generate an image yet).
Study the attached ORIGINAL FRAME{extra}. Answer in short bullet points:
1. Camera: height, angle, lens feel (wide/normal/tele).
2. Framing: what is cut by each frame edge.
3. Layout: what is in the foreground, midground and background, and where (left/center/right, thirds).
4. Light: direction, hardness, haze, time of day, color of the shadows.
5. Color: the 5 dominant colors, warm or cool, how saturated (muted/medium/vivid).
6. Lines: color, thickness, outer vs inner lines.
7. Shading: how many tones per surface, hard or soft shadow edges, rim light.
8. Characters: body proportions (head-to-body ratio), eye size, face detail.
9. Texture and detail: amount of detail, grain, softness in the distance.
Then list the 5 things that most define this frame's look. Do not draw anything yet."""

MSG3 = """MESSAGE 3 of 3 - SELF-CHECK AND FIX.
Compare the image you generated with the attached ORIGINAL FRAME and with your analysis from message 1.
Score each point from 1 to 5 and say what differs: (1) camera height and angle, (2) framing and crop,
(3) position of each element, (4) light direction and haze, (5) colors and saturation, (6) line color and weight,
(7) two-tone cel shading with hard-edged shadows and cream rim light, (8) body proportions, (9) face and eye style,
(10) world rendering (3D look, haze, grain), (11) our characters match the attached sheet(s), (12) nothing copied
from the original characters.
Then generate ONE corrected image that fixes every point scored below 4, keeping everything else the same."""


def montar(n, d, r, pal_txt):
    """Bloco da mensagem 2 (geração) para um plano."""
    descr = "; ".join(ELENCO[c] for c in d["chars"])
    sat = float(r["saturacao"]) / 255
    nivel = "muted" if sat < 0.33 else "medium" if sat < 0.45 else "fairly vivid"
    brilho = float(r["brilho"]) / 255
    expo = "dark" if brilho < 0.35 else "mid-tone" if brilho < 0.6 else "bright"
    return "\n".join([
        "MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.",
        ESTILO, "",
        OLHAR, MUDAR, "",
        f"SUBJECT: {d['s']}." + (f" CHARACTER DESIGN: {descr}." if descr else ""),
        f"ACTION / MOMENT: {d['a']}.",
        f"FRAMING: {d['e']}.",
        f"CAMERA ANGLE & LENS: {d['c']}.",
        f"COMPOSITION: {d['p']}.",
        f"LIGHTING: {d['l']}.",
        f"COLOR PALETTE (measured in the original, dominant first): {pal_txt}. Overall {expo} exposure "
        f"(~{brilho:.0%} brightness) and {nivel} saturation (~{sat:.0%}), like the reference.",
        f"MOOD: {d['m']}.",
        f"TEXT IN IMAGE: {d['t']}.",
        "FORMAT: 16:9 landscape, one single frame.",
        f"NEVER: {NUNCA}.",
        f"AVOID: {(d['x'] + ', ') if d.get('x') else ''}{EVITAR_BASE}.",
    ])


FOLHA_FUNDO = ("BACKGROUND: a softly blurred sunny athletics field with light haze (so the character is lit like in the "
               "film); characters stand on the grass, evenly spaced.")


def folhas():
    """(id, título, nome do arquivo a salvar, anexos, mensagem 2, referências originais p/ análise)."""
    return [
        ("00a", "Quadro de estilo", "estilo.png", ["referencias/plano_15.jpg", "referencias/plano_20.jpg"],
         "\n".join(["MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.", ESTILO, "",
                    "SUBJECT: an empty sunlit athletics field beside OUR terracotta-brick academy hall with a teal copper dome and white trim; "
                    "green lawn, red running track with white lanes, distant stands with a soft impression of a crowd.",
                    "FRAMING: wide establishing shot. CAMERA: eye-level, 28mm lens.",
                    "LIGHTING: hazy midday sun from the top-right, gentle bloom, aerial perspective (distance paler and softer).",
                    "COLOR PALETTE (measured): sky #5da2df / #9dc3e2, grass #779d45, track #853634, brick #874a43, stone #d6c2b7, shadows #515c5e. "
                    "Natural medium saturation (~45%, like the reference: not vivid, not washed out); soft contrast.",
                    "DETAIL: moderate - fewer, larger shapes than a detailed anime background; crowd as soft color noise, not individual heads.",
                    "FORMAT: 16:9 landscape.", f"NEVER: {NUNCA}.", f"AVOID: people in the foreground, {EVITAR_BASE}."])),
        ("00b", "Ficha do protagonista MARU", "ficha_maru.png", ["referencias/plano_04.jpg", "referencias/plano_09.jpg", "estilo.png"],
         "\n".join(["MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.", ESTILO, "",
                    f"SUBJECT: character turnaround sheet of {ELENCO['MARU'].replace(' (see character sheet)', '')}.",
                    "LAYOUT: five full-body views in a row (front, three-quarter, side, back, three-quarter back) and, below, four head "
                    "close-ups: deadpan, determined frown, strained effort, small smile.",
                    "STYLE CHECK: copy the line weight, two-tone hard-edged shading, cream rim light and muted colors of the attached "
                    "original frames - but NOT their character design.", FOLHA_FUNDO,
                    "FORMAT: 16:9 landscape.", f"NEVER: {NUNCA}.", f"AVOID: text labels, {EVITAR_BASE}."])),
        ("00c", "Ficha do elenco", "ficha_elenco.png", ["referencias/plano_31.jpg", "referencias/plano_02.jpg", "estilo.png", "ficha_maru.png"],
         "\n".join(["MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.", ESTILO, "",
                    "SUBJECT: cast line-up, full-body front views side by side, to scale: "
                    + "; ".join(ELENCO[k] for k in ("BRUTO", "VELOZ", "ALTA", "COLOSSO", "JUIZ"))
                    + ". MARU from the attached sheet stands at the far left for scale (the smallest).",
                    "STYLE CHECK: the humans must look like the people in the attached original frames - semi-realistic adult "
                    "proportions (head ~1/7.5 of height), small realistic eyes, angular faces with a few structure lines, two-tone "
                    "hard-edged cel shading, cream rim light, muted colors - but with OUR designs, not theirs.", FOLHA_FUNDO,
                    "FORMAT: 16:9 landscape.", f"NEVER: {NUNCA}.", f"AVOID: text labels, {EVITAR_BASE}."])),
    ]


def main():
    dados = {int(r["plano"]): r for r in csv.DictReader(open(PLANOS, encoding="utf-8"))}
    pac = AQUI / "pacote-chatgpt"
    (pac / "prompts").mkdir(parents=True, exist_ok=True)
    (pac / "referencias").mkdir(exist_ok=True)
    for f in (AQUI / "referencias-originais").glob("*.jpg"):
        (pac / "referencias" / f.name).write_bytes(f.read_bytes())
    for f in (pac / "prompts").glob("*.txt"):
        f.unlink()

    def txt(nome, anexos, msg2, salvar):
        extra = "" if len(anexos) <= 1 else " (and the other attached images)"
        corpo = (f"PROMPT {nome} ({VERSAO}) - salve o resultado final como: {salvar}\n"
                 f"ANEXE NA MENSAGEM 1: {', '.join(anexos)}\n"
                 "Mande as 3 mensagens em sequência, no mesmo chat. Copie só o texto entre as linhas.\n\n"
                 "-------- MENSAGEM 1 --------\n" + MSG1.format(extra=extra) +
                 "\n\n-------- MENSAGEM 2 --------\n" + msg2 +
                 "\n\n-------- MENSAGEM 3 --------\n" + MSG3 + "\n")
        (pac / "prompts" / f"{nome}.txt").write_text(corpo, encoding="utf-8")

    L = [f"# Prompts para o ChatGPT — 1º minuto ({VERSAO})", "",
         "_Gerado por `gerar_prompts.py`. v2 de 21/12/2026, depois de a v1 sair fora do estilo "
         "(fichas chapadas, olhos grandes, proporções de desenho infantil). PROPOSTA._", "",
         "## O método: 3 mensagens por imagem, no mesmo chat", "",
         "1. **Analisar.** Anexe a referência e peça ao ChatGPT para descrever, em 9 pontos, o que vê: câmera, enquadramento, "
         "posição dos elementos, luz, cor, linhas, sombreamento, proporções e textura. Ele **não desenha** ainda. Isso obriga o "
         "modelo a olhar a referência antes de gerar.",
         "2. **Gerar.** O prompt tem: o **DNA do estilo** (como o original é desenhado), **o que manter** da referência (8 itens), "
         "**o que mudar** (personagens e prédios próprios), os tópicos do plano e **o que nunca fazer**.",
         "3. **Autoavaliar e corrigir.** O ChatGPT dá nota de 1 a 5 em 12 pontos, comparando o resultado com a referência, e gera "
         "**uma** versão corrigida.",
         "4. **Medir (comigo).** Mande a imagem final; eu rodo `ferramentas/verificar_imagem.py` contra o quadro original do plano "
         "(brilho, saturação, contraste, sombreamento, detalhe, contorno, paleta). Fora da tolerância, a ferramenta diz o que pedir ao ChatGPT.",
         "",
         "**Ordem:** 00a → 00b → 00c → planos. As fichas agora são feitas sobre um fundo de campo desfocado e com a luz do filme, "
         "para já nascerem no estilo certo.", "",
         "## DNA do estilo (vai dentro de todo prompt)", "", "```", ESTILO, "```", "",
         "**O que manter da referência:** " + OLHAR.split(": ", 1)[1], "",
         "**O que mudar:** " + MUDAR.split(": ", 1)[1], "",
         "**Nunca:** " + NUNCA + ".", "", "---", ""]
    for fid, tit, arq, anexos, msg2, in [(f[0], f[1], f[2], f[3], f[4]) for f in folhas()]:
        txt(fid, anexos, msg2, arq)
        L += [f"## {fid} — {tit}", "", f"**Anexar:** {', '.join(anexos)} · **salvar como:** `{arq}` · texto completo em `pacote-chatgpt/prompts/{fid}.txt`", "",
              "```", msg2, "```", "", "---", ""]

    linhas_csv = []
    for n in sorted(P):
        d, r = P[n], dados[n]
        ini, fim, dur = float(r["inicio"]), float(r["fim"]), float(r["duracao"])
        pal = [x.split(":") for x in r["paleta"].split()]
        pal_txt = ", ".join(f"{h} ({float(q):.0%})" for h, q in pal[:5])
        gerar = d.get("gerar", True)
        linhas_csv.append([n, ini, fim, round(dur, 3), f"plano_{n:02d}.png" if gerar else "(edição)", d.get("ed", ""), d["f"]])
        L += [f"## Plano {n:02d} — {int(ini // 60)}:{ini % 60:05.2f} → {int(fim // 60)}:{fim % 60:05.2f} ({dur:.2f} s)", "",
              f"**Função:** {d['f']}  ", f"**Edição:** {d.get('ed', '-')}", ""]
        if not gerar:
            L += ["_Não gerar imagem._", "", "---", ""]
            continue
        anexos = [f"referencias/plano_{n:02d}.jpg", "estilo.png"]
        if "MARU" in d["chars"]:
            anexos.append("ficha_maru.png")
        if any(c != "MARU" for c in d["chars"]):
            anexos.append("ficha_elenco.png")
        msg2 = montar(n, d, r, pal_txt)
        txt(f"plano_{n:02d}", anexos, msg2, f"plano_{n:02d}.png")
        L += [f"**Anexar:** {', '.join(anexos)} · **salvar como:** `plano_{n:02d}.png` · texto completo em `pacote-chatgpt/prompts/plano_{n:02d}.txt`", "",
              f"![referência plano {n:02d}](referencias-originais/plano_{n:02d}.jpg)", "",
              "```", msg2, "```", "", "---", ""]
    L += ["## Mensagens 1 e 3 (iguais para todos)", "", "```", MSG1.format(extra=" (and the other attached images)"), "```", "",
          "```", MSG3, "```"]
    (AQUI / "prompts.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (pac / "LEIA-ME.txt").write_text(LEIA_ME, encoding="utf-8")
    with open(AQUI / "montagem.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["plano", "inicio", "fim", "duracao", "imagem", "edicao", "funcao"])
        w.writerows(linhas_csv)
    import shutil
    zipf = shutil.make_archive(str(AQUI / "pacote-chatgpt"), "zip", AQUI, "pacote-chatgpt")
    print(f"{VERSAO}: {len(list((pac / 'prompts').glob('*.txt')))} prompts; zip: {zipf}")


LEIA_ME = """COMO USAR (versão 2)

1. Descompacte. Pasta "prompts": um arquivo por imagem. Pasta "referencias": os quadros do vídeo original.
2. Para cada imagem, abra UM chat e mande 3 mensagens em sequência (estão separadas no arquivo .txt):
   MENSAGEM 1: anexe as imagens indicadas na 2ª linha do arquivo e cole o texto. O ChatGPT só analisa a referência.
   MENSAGEM 2: cole o texto. Ele gera a imagem.
   MENSAGEM 3: cole o texto. Ele compara com a referência, dá notas e gera a versão corrigida.
3. Baixe a versão final e salve com o nome indicado na 1ª linha (estilo.png, ficha_maru.png, ficha_elenco.png, plano_01.png...).
   Esses arquivos são os que VOCÊ gera; eles não existem antes.
4. Ordem: 00a, depois 00b (anexe estilo.png), depois 00c (anexe estilo.png e ficha_maru.png), depois os planos.
5. Me mande cada imagem final. Eu meço o estilo contra o original e digo o que corrigir antes de seguir.
"""


if __name__ == "__main__":
    main()
