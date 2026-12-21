# Prompts para o ChatGPT — 1º minuto (v3)

_Gerado por `gerar_prompts.py`. v2 de 21/12/2026, depois de a v1 sair fora do estilo (fichas chapadas, olhos grandes, proporções de desenho infantil). PROPOSTA._

## O método: 3 mensagens por imagem, no mesmo chat

1. **Analisar.** Anexe a referência e peça ao ChatGPT para descrever, em 9 pontos, o que vê: câmera, enquadramento, posição dos elementos, luz, cor, linhas, sombreamento, proporções e textura. Ele **não desenha** ainda. Isso obriga o modelo a olhar a referência antes de gerar.
2. **Gerar.** O prompt tem: o **DNA do estilo** (como o original é desenhado), **o que manter** da referência (8 itens), **o que mudar** (personagens e prédios próprios), os tópicos do plano e **o que nunca fazer**.
3. **Autoavaliar e corrigir.** O ChatGPT dá nota de 1 a 5 em 12 pontos, comparando o resultado com a referência, e gera **uma** versão corrigida.
4. **Medir (comigo).** Mande a imagem final; eu rodo `ferramentas/verificar_imagem.py` contra o quadro original do plano (brilho, saturação, contraste, sombreamento, detalhe, contorno, paleta). Fora da tolerância, a ferramenta diz o que pedir ao ChatGPT.

**Ordem:** 00a → 00b → 00c → planos. As fichas agora são feitas sobre um fundo de campo desfocado e com a luz do filme, para já nascerem no estilo certo.

## DNA do estilo (vai dentro de todo prompt)

```
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.
```

**O que manter da referência:** (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.

**O que mudar:** every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

**Nunca:** chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.

---

## 00a — Quadro de estilo

**Anexar:** referencias/plano_15.jpg, referencias/plano_20.jpg · **salvar como:** `estilo.png` · texto completo em `pacote-chatgpt/prompts/00a.txt`

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

SUBJECT: an empty sunlit athletics field beside OUR terracotta-brick academy hall with a teal copper dome and white trim; green lawn, red running track with white lanes, distant stands with a soft impression of a crowd.
FRAMING: wide establishing shot. CAMERA: eye-level, 28mm lens.
LIGHTING: hazy midday sun from the top-right, gentle bloom, aerial perspective (distance paler and softer).
COLOR PALETTE (measured): sky #5da2df / #9dc3e2, grass #779d45, track #853634, brick #874a43, stone #d6c2b7, shadows #515c5e. Natural medium saturation (~45%, like the reference: not vivid, not washed out); soft contrast.
DETAIL: moderate - fewer, larger shapes than a detailed anime background; crowd as soft color noise, not individual heads.
FORMAT: 16:9 landscape.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: people in the foreground, watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## 00b — Ficha do protagonista MARU

**Anexar:** referencias/plano_04.jpg, referencias/plano_09.jpg, estilo.png · **salvar como:** `ficha_maru.png` · texto completo em `pacote-chatgpt/prompts/00b.txt`

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

SUBJECT: character turnaround sheet of MARU, the protagonist: the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
LAYOUT: five full-body views in a row (front, three-quarter, side, back, three-quarter back) and, below, four head close-ups: deadpan, determined frown, strained effort, small smile.
STYLE CHECK: copy the line weight, two-tone hard-edged shading, cream rim light and muted colors of the attached original frames - but NOT their character design.
BACKGROUND: a softly blurred sunny athletics field with light haze (so the character is lit like in the film); characters stand on the grass, evenly spaced.
FORMAT: 16:9 landscape.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: text labels, watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## 00c — Ficha do elenco

**Anexar:** referencias/plano_31.jpg, referencias/plano_02.jpg, estilo.png, ficha_maru.png · **salvar como:** `ficha_elenco.png` · texto completo em `pacote-chatgpt/prompts/00c.txt`

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

SUBJECT: cast line-up, full-body front views side by side, to scale: BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin; VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk; ALTA, the tall one (see cast sheet): extremely tall slender woman, high black bun, deep brown skin, teal-and-orange jersey (#1f8a8a / #e8822e); COLOSSO, the giant (see cast sheet): enormous man, twice the width of a normal athlete, semi-realistic proportions, short black flat-top haircut, dark stubble, calm serious face, slate-grey sleeveless compression top and charcoal track pants (#5a616c / #2e3440); the STARTER, an older official (see cast sheet): white cap, beige jacket, grey moustache, holds a starting pistol or a red flag. MARU from the attached sheet stands at the far left for scale (the smallest).
STYLE CHECK: the humans must look like the people in the attached original frames - semi-realistic adult proportions (head ~1/7.5 of height), small realistic eyes, angular faces with a few structure lines, two-tone hard-edged cel shading, cream rim light, muted colors - but with OUR designs, not theirs.
BACKGROUND: a softly blurred sunny athletics field with light haze (so the character is lit like in the film); characters stand on the grass, evenly spaced.
FORMAT: 16:9 landscape.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: text labels, watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 01 — 0:00.00 → 0:02.07 (2.07 s)

**Função:** Gancho: o peso voando em direção à câmera  
**Edição:** push-in rápido + tremor de câmera; linhas de velocidade animadas

**Anexar:** referencias/plano_01.jpg, estilo.png · **salvar como:** `plano_01.png` · texto completo em `pacote-chatgpt/prompts/plano_01.txt`

![referência plano 01](referencias-originais/plano_01.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: a heavy steel barbell with stacked iron plates flying straight toward the camera, spinning slightly.
ACTION / MOMENT: the instant before impact, motion blur on the bar, white comic speed lines streaking from the left.
FRAMING: extreme close-up of the plates, the bar crossing the frame diagonally from bottom-left.
CAMERA ANGLE & LENS: low angle, ultra-wide 18mm lens, strong perspective distortion.
COMPOSITION: plates fill the right two-thirds, bright blue sky and a blurred stadium edge and green field on the left.
LIGHTING: hard midday sun from top-right, metallic rim highlights on the plates.
COLOR PALETTE (measured in the original, dominant first): #464b6c (34%), #3681c6 (25%), #cfcccb (19%), #6b8b47 (12%), #7c849b (11%). Overall mid-tone exposure (~47% brightness) and medium saturation (~39%), like the reference.
MOOD: explosive, sudden, dangerous.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 02 — 0:02.07 → 0:03.07 (1.00 s)

**Função:** Apresenta o homem mais forte  
**Edição:** leve giro de câmera acompanhando o golpe

**Anexar:** referencias/plano_02.jpg, estilo.png, ficha_elenco.png · **salvar como:** `plano_02.png` · texto completo em `pacote-chatgpt/prompts/plano_02.txt`

![referência plano 02](referencias-originais/plano_02.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: BRUTO. CHARACTER DESIGN: BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin.
ACTION / MOMENT: swinging the loaded barbell over his shoulder like a bat, grinning with effort.
FRAMING: medium close-up from chest up, barbell bar crossing the top of the frame.
CAMERA ANGLE & LENS: low angle looking up, 28mm lens.
COMPOSITION: BRUTO left of center, sky fills the background.
LIGHTING: bright sun behind him, warm rim light on his shoulders and beard.
COLOR PALETTE (measured in the original, dominant first): #257cca (31%), #4d96d7 (25%), #d7a68d (16%), #895d57 (15%), #372532 (12%). Overall mid-tone exposure (~46% brightness) and fairly vivid saturation (~59%), like the reference.
MOOD: powerful, cocky.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 03 — 0:03.07 → 0:05.33 (2.27 s)

**Função:** Arremesso no estádio  
**Edição:** câmera estável; flare animado

**Anexar:** referencias/plano_03.jpg, estilo.png, ficha_elenco.png · **salvar como:** `plano_03.png` · texto completo em `pacote-chatgpt/prompts/plano_03.txt`

![referência plano 03](referencias-originais/plano_03.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: BRUTO. CHARACTER DESIGN: BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin.
ACTION / MOMENT: in a wide throwing stance on the stadium grass, swinging the barbell around his body.
FRAMING: wide full-body shot; in the right foreground, a tall out-of-focus official's dark trouser leg, maroon towel and a camera bag occupy the frame edge.
CAMERA ANGLE & LENS: eye-level, 35mm lens, deep stadium background.
COMPOSITION: BRUTO center-left, stands full of tiny spectators behind, sun flare top-right.
LIGHTING: strong sunlight with lens flare and god rays from the top-right.
COLOR PALETTE (measured in the original, dominant first): #7b8b52 (28%), #2c2947 (23%), #2578c6 (23%), #6f9ed2 (14%), #d5c9c3 (11%). Overall mid-tone exposure (~45% brightness) and fairly vivid saturation (~52%), like the reference.
MOOD: sporting spectacle.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 04 — 0:05.33 → 0:06.40 (1.07 s)

**Função:** Apresenta o protagonista, impassível  
**Edição:** corte seco; pequeno zoom-in

**Anexar:** referencias/plano_04.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_04.png` · texto completo em `pacote-chatgpt/prompts/plano_04.txt`

![referência plano 04](referencias-originais/plano_04.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: standing still, arms at his sides, serious unimpressed frown, facing slightly left.
FRAMING: medium shot, waist up.
CAMERA ANGLE & LENS: eye-level, 50mm lens.
COMPOSITION: MARU on the right third; behind him on the left, a terracotta-brick academy hall with a teal copper dome and white trim, green lawn and athletics track lines.
LIGHTING: clear midday sun, soft fill.
COLOR PALETTE (measured in the original, dominant first): #7b9347 (33%), #6199d3 (23%), #b5bcd3 (22%), #5f656b (17%), #231c2e (4%). Overall mid-tone exposure (~51% brightness) and medium saturation (~42%), like the reference.
MOOD: calm, defiant.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 05 — 0:06.40 → 0:06.47 (0.07 s)

**Função:** Quadro de impacto (flash)  
**Edição:** dura 2 quadros (0,07 s); emenda com dissolução de 1 quadro para o plano 7

**Anexar:** referencias/plano_05.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_05.png` · texto completo em `pacote-chatgpt/prompts/plano_05.txt`

![referência plano 05](referencias-originais/plano_05.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: graphic impact frame: the barbell hits MARU's neck. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: the exact moment of contact, burst of radiating speed lines.
FRAMING: side view two-shot silhouette.
CAMERA ANGLE & LENS: eye-level, flat graphic.
COMPOSITION: inverted two-tone ink illustration: cream (#eee3cb) shapes on near-black navy (#1d1f2e); MARU silhouette on the right, barbell plates on both sides, explosion of radial lines from the contact point.
LIGHTING: no realistic light, pure two-tone graphic.
COLOR PALETTE (measured in the original, dominant first): #d4c7ae (46%), #292b3f (21%), #e7dec7 (16%), #464556 (8%), #aca18f (8%). Overall dark exposure (~26% brightness) and muted saturation (~32%), like the reference.
MOOD: shock.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: color, gradients, background details, watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 06 — 0:06.47 → 0:06.50 (0.03 s)

**Função:** Dissolução (1 quadro) entre 5 e 7  
**Edição:** fazer na edição: fusão de 1 quadro entre 5 e 7

_Não gerar imagem._

---

## Plano 07 — 0:06.50 → 0:08.73 (2.23 s)

**Função:** O peso não move o protagonista  
**Edição:** tremor curto no impacto; clarão branco que se dissipa

**Anexar:** referencias/plano_07.jpg, estilo.png, ficha_maru.png, ficha_elenco.png · **salvar como:** `plano_07.png` · texto completo em `pacote-chatgpt/prompts/plano_07.txt`

![referência plano 07](referencias-originais/plano_07.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: BRUTO and MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'; BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin.
ACTION / MOMENT: BRUTO has swung the barbell into MARU's neck; the bar has bent around MARU, who stands completely unmoved with a bored look; small dust and paint flecks in the air.
FRAMING: medium two-shot, both waist up.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: BRUTO on the left, MARU on the right, bent bar between them; stadium stands in the background.
LIGHTING: very bright hazy sun, overexposed washed-out sky, strong bloom.
COLOR PALETTE (measured in the original, dominant first): #d6dfe7 (29%), #859657 (23%), #a3a3b0 (19%), #6b6786 (17%), #343257 (12%). Overall bright exposure (~63% brightness) and muted saturation (~26%), like the reference.
MOOD: comic, absurd strength.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 08 — 0:08.73 → 0:09.43 (0.70 s)

**Função:** Reação do forte: segura o ferro torto  
**Edição:** zoom-in rápido

**Anexar:** referencias/plano_08.jpg, estilo.png, ficha_elenco.png · **salvar como:** `plano_08.png` · texto completo em `pacote-chatgpt/prompts/plano_08.txt`

![referência plano 08](referencias-originais/plano_08.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: BRUTO. CHARACTER DESIGN: BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin.
ACTION / MOMENT: holding the two bent pieces of the barbell bar, confused grimace.
FRAMING: medium close-up.
CAMERA ANGLE & LENS: slightly low angle, 35mm lens.
COMPOSITION: BRUTO centered, the two bent bars vertical in his fists; stadium and a scoreboard behind; a small blue towel flying in the top-right corner.
LIGHTING: bright daylight, blue sky.
COLOR PALETTE (measured in the original, dominant first): #599dda (28%), #8e8862 (26%), #debda3 (23%), #324376 (12%), #352635 (12%). Overall mid-tone exposure (~52% brightness) and medium saturation (~44%), like the reference.
MOOD: disbelief.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 09 — 0:09.43 → 0:10.27 (0.83 s)

**Função:** Close no protagonista  
**Edição:** corte seco

**Anexar:** referencias/plano_09.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_09.png` · texto completo em `pacote-chatgpt/prompts/plano_09.txt`

![referência plano 09](referencias-originais/plano_09.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: close-up of his face, flat unbothered frown; the bent bar pieces slightly visible at frame edges.
FRAMING: close-up of head and shoulders.
CAMERA ANGLE & LENS: eye-level, 50mm lens, shallow depth of field.
COMPOSITION: MARU's face centered; blurred academy building and green field behind.
LIGHTING: soft daylight, cool lavender shadows on his face.
COLOR PALETTE (measured in the original, dominant first): #d2cadc (28%), #8898be (22%), #769147 (22%), #5a616c (19%), #1c1729 (8%). Overall mid-tone exposure (~56% brightness) and muted saturation (~31%), like the reference.
MOOD: deadpan.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 10 — 0:10.27 → 0:12.90 (2.63 s)

**Função:** Revela a pulseira de 1000 lb  
**Edição:** leve push-in

**Anexar:** referencias/plano_10.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_10.png` · texto completo em `pacote-chatgpt/prompts/plano_10.txt`

![referência plano 10](referencias-originais/plano_10.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU's wrist. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: his other hand loosening the heavy gunmetal cuff on his wrist.
FRAMING: extreme close-up of the wrist and cuff.
CAMERA ANGLE & LENS: top-down slightly angled, macro 85mm lens.
COMPOSITION: cuff in the center with clear engraved letters, green grass and a red track lane out of focus behind.
LIGHTING: daylight with a sharp specular highlight on the metal.
COLOR PALETTE (measured in the original, dominant first): #729247 (30%), #f7f1ee (20%), #44434c (18%), #a04131 (17%), #b3afca (15%). Overall mid-tone exposure (~52% brightness) and medium saturation (~36%), like the reference.
MOOD: revelation.
TEXT IN IMAGE: the cuff engraving reads exactly: 1000 LB.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 11 — 0:12.90 → 0:17.87 (4.97 s)

**Função:** Comparação: a pulseira pesa quase um recorde mundial  
**Edição:** o desenho de giz se desenha sozinho (animação de traço)

**Anexar:** referencias/plano_11.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_11.png` · texto completo em `pacote-chatgpt/prompts/plano_11.txt`

![referência plano 11](referencias-originais/plano_11.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU's arm holding an opened gunmetal cuff. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: beside it, a WHITE CHALK-LINE DRAWING of a weightlifter deadlifting a huge barbell, floating over the scene as a graphic overlay.
FRAMING: medium wide, arm entering from the left.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: arm and cuff on the left third, chalk-line weightlifter on the right half, stadium stands and green field behind, a few cumulus clouds.
LIGHTING: bright day, slightly desaturated background so the white lines read clearly.
COLOR PALETTE (measured in the original, dominant first): #404744 (27%), #757463 (22%), #7f9bc1 (22%), #36599b (16%), #e2dcdd (13%). Overall mid-tone exposure (~48% brightness) and medium saturation (~34%), like the reference.
MOOD: explanatory, impressive.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: filled colors inside the chalk drawing, watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 12 — 0:17.87 → 0:17.93 (0.07 s)

**Função:** Quadro de impacto (flash) antes do estádio  
**Edição:** 2 quadros: inverter/posterizar o plano 14 na edição

_Não gerar imagem._

---

## Plano 13 — 0:17.93 → 0:18.03 (0.10 s)

**Função:** Estádio com linhas de impacto  
**Edição:** plano 14 com linhas radiais de impacto desenhadas na edição

_Não gerar imagem._

---

## Plano 14 — 0:18.03 → 0:19.47 (1.43 s)

**Função:** Estabelece o estádio lotado  
**Edição:** travelling lateral lento

**Anexar:** referencias/plano_14.jpg, estilo.png · **salvar como:** `plano_14.png` · texto completo em `pacote-chatgpt/prompts/plano_14.txt`

![referência plano 14](referencias-originais/plano_14.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: a huge packed athletics stadium.
ACTION / MOMENT: crowd of thousands, red running track, field events below.
FRAMING: extreme wide establishing shot.
CAMERA ANGLE & LENS: high angle from the top of the stands, 24mm lens.
COMPOSITION: stands curve from the left foreground to the distance, track and field fill the center.
LIGHTING: bright afternoon light, slight haze.
COLOR PALETTE (measured in the original, dominant first): #8d967c (29%), #485058 (23%), #a1cbeb (22%), #d6c2b6 (15%), #a95448 (11%). Overall bright exposure (~62% brightness) and muted saturation (~30%), like the reference.
MOOD: grand scale.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 15 — 0:19.47 → 0:20.10 (0.63 s)

**Função:** Mão do protagonista contra o céu  
**Edição:** tilt para cima

**Anexar:** referencias/plano_15.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_15.png` · texto completo em `pacote-chatgpt/prompts/plano_15.txt`

![referência plano 15](referencias-originais/plano_15.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU's hand. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: reaching up toward the sky, fingers relaxed.
FRAMING: close shot of the hand in the top-left.
CAMERA ANGLE & LENS: very low angle looking up, 24mm lens.
COMPOSITION: hand top-left, a stone wall and a stadium scoreboard with a cracked screen on the right, blue sky.
LIGHTING: sunny, soft shadows.
COLOR PALETTE (measured in the original, dominant first): #4a91d2 (39%), #d3c5b9 (35%), #292f4c (12%), #838591 (8%), #f0eff1 (6%). Overall mid-tone exposure (~59% brightness) and medium saturation (~41%), like the reference.
MOOD: anticipation.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 16 — 0:20.10 → 0:20.60 (0.50 s)

**Função:** Braço do protagonista avança (entra o chicote)  
**Edição:** termina em chicote (whip pan) borrado para o 17

**Anexar:** referencias/plano_16.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_16.png` · texto completo em `pacote-chatgpt/prompts/plano_16.txt`

![referência plano 16](referencias-originais/plano_16.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU's arm. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: reaching forward toward the camera over a sunlit stone wall; a small paper card flies away in the sky.
FRAMING: close shot of forearm and hand entering from the bottom-left.
CAMERA ANGLE & LENS: low angle, 24mm lens.
COMPOSITION: arm diagonal from bottom-left to center-right, blue sky, a stadium scoreboard top-right.
LIGHTING: sunny, soft shadows.
COLOR PALETTE (measured in the original, dominant first): #dac9b8 (35%), #373f58 (25%), #62a0d9 (19%), #f9f3f3 (11%), #959d6f (10%). Overall bright exposure (~61% brightness) and muted saturation (~30%), like the reference.
MOOD: momentum.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 17 — 0:20.60 → 0:21.03 (0.43 s)

**Função:** Pulseira de 1000 lb em movimento  
**Edição:** entra e sai com chicote (whip pan)

**Anexar:** referencias/plano_17.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_17.png` · texto completo em `pacote-chatgpt/prompts/plano_17.txt`

![referência plano 17](referencias-originais/plano_17.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU's wrist with the gunmetal cuff. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: the cuff swings into view; strong directional motion blur in the background.
FRAMING: close-up of the wrist and cuff.
CAMERA ANGLE & LENS: eye-level, 50mm lens.
COMPOSITION: cuff center-left, a bystander's navy trouser leg on the right, grass and track blurred behind.
LIGHTING: daylight, specular highlight on the metal.
COLOR PALETTE (measured in the original, dominant first): #484c66 (28%), #7c9c48 (25%), #282f58 (24%), #beb2b6 (14%), #f1e8e3 (9%). Overall mid-tone exposure (~47% brightness) and medium saturation (~40%), like the reference.
MOOD: weight in motion.
TEXT IN IMAGE: the cuff reads exactly: 1000 LB.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 18 — 0:21.03 → 0:21.57 (0.53 s)

**Função:** As tornozeleiras: quatro pesos  
**Edição:** grama balançando

**Anexar:** referencias/plano_18.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_18.png` · texto completo em `pacote-chatgpt/prompts/plano_18.txt`

![referência plano 18](referencias-originais/plano_18.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU's lower legs. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: standing in long grass, gunmetal cuffs on both ankles.
FRAMING: close-up from knees down.
CAMERA ANGLE & LENS: low angle at grass level, 35mm lens.
COMPOSITION: both ankles centered, long grass blades in the foreground, a blue-and-white towel lying to the right.
LIGHTING: daylight, warm sunlit grass.
COLOR PALETTE (measured in the original, dominant first): #404c64 (29%), #6c9e3e (27%), #dfcdb6 (24%), #94b169 (14%), #22242d (6%). Overall mid-tone exposure (~51% brightness) and medium saturation (~40%), like the reference.
MOOD: weight, endurance.
TEXT IN IMAGE: each ankle cuff reads: 1000 LB.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 19 — 0:21.57 → 0:22.60 (1.03 s)

**Função:** Chicote: a mão varre a tela  
**Edição:** é quase uma transição; alternativa sem gerar: borrar o plano 18 na edição

**Anexar:** referencias/plano_19.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_19.png` · texto completo em `pacote-chatgpt/prompts/plano_19.txt`

![referência plano 19](referencias-originais/plano_19.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU's open hand. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: sweeping across the frame toward the right, heavy motion blur.
FRAMING: close-up of the hand.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: hand on the right half, stadium smeared into streaks.
LIGHTING: daylight.
COLOR PALETTE (measured in the original, dominant first): #363e56 (26%), #c8bdc9 (24%), #f8f3f3 (22%), #889455 (16%), #709fd3 (12%). Overall bright exposure (~61% brightness) and muted saturation (~30%), like the reference.
MOOD: speed.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 20 — 0:22.60 → 0:23.00 (0.40 s)

**Função:** Plano geral da academia  
**Edição:** estático, 0,4 s

**Anexar:** referencias/plano_20.jpg, estilo.png · **salvar como:** `plano_20.png` · texto completo em `pacote-chatgpt/prompts/plano_20.txt`

![referência plano 20](referencias-originais/plano_20.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: the academy grounds.
ACTION / MOMENT: a tiny figure throwing a javelin on the lawn.
FRAMING: extreme wide.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: terracotta-brick academy hall with a teal copper dome in the center background, wide green lawn and white track lines in the foreground.
LIGHTING: clear midday sun.
COLOR PALETTE (measured in the original, dominant first): #779d45 (42%), #515c5e (20%), #5da2df (17%), #9dc3e2 (12%), #7d859d (9%). Overall mid-tone exposure (~53% brightness) and fairly vivid saturation (~45%), like the reference.
MOOD: calm before the action.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 21 — 0:23.00 → 0:23.07 (0.07 s)

**Função:** Quadro de impacto: o olho  
**Edição:** dura 2 quadros; leva ao plano 23

**Anexar:** referencias/plano_21.jpg, estilo.png · **salvar como:** `plano_21.png` · texto completo em `pacote-chatgpt/prompts/plano_21.txt`

![referência plano 21](referencias-originais/plano_21.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: graphic impact frame of a single eye.
ACTION / MOMENT: burst of radial speed lines from the center.
FRAMING: extreme close-up.
CAMERA ANGLE & LENS: flat graphic.
COMPOSITION: two-tone ink: near-black navy background (#1c1d2a) with cream (#ede3cc) radial lines; a dark almond eye shape left of center.
LIGHTING: no realistic light.
COLOR PALETTE (measured in the original, dominant first): #d4c7b0 (61%), #434355 (17%), #b5a995 (13%), #292b40 (6%), #847b74 (4%). Overall dark exposure (~29% brightness) and muted saturation (~28%), like the reference.
MOOD: sudden focus.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: color, gradients, watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 22 — 0:23.07 → 0:23.10 (0.03 s)

**Função:** Primeiro quadro do 23  
**Edição:** use a imagem do plano 23 (dura 1 quadro)

_Não gerar imagem._

---

## Plano 23 — 0:23.10 → 0:24.60 (1.50 s)

**Função:** Olho do protagonista reflete o campo  
**Edição:** micro zoom-in

**Anexar:** referencias/plano_23.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_23.png` · texto completo em `pacote-chatgpt/prompts/plano_23.txt`

![referência plano 23](referencias-originais/plano_23.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU's face. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: extreme close-up of his eyes; a hand holds a pointed metal spike right next to his eye and he does not blink; the stadium and a running athlete are reflected in his green iris.
FRAMING: extreme close-up of the eye area.
CAMERA ANGLE & LENS: eye-level, macro lens.
COMPOSITION: eyes across the frame, spike entering from the right.
LIGHTING: soft even light on pale mint skin, cool lavender shadows.
COLOR PALETTE (measured in the original, dominant first): #f0e8f1 (62%), #b1aad3 (27%), #1a1628 (4%), #585c53 (4%), #8c859b (3%). Overall bright exposure (~78% brightness) and muted saturation (~13%), like the reference.
MOOD: intense focus.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 24 — 0:24.60 → 0:26.17 (1.57 s)

**Função:** Close no rosto, mão com a ponta no queixo  
**Edição:** corte seco

**Anexar:** referencias/plano_24.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_24.png` · texto completo em `pacote-chatgpt/prompts/plano_24.txt`

![referência plano 24](referencias-originais/plano_24.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: calm determined face; someone's hand holds the pointed spike under his chin.
FRAMING: close-up, face fills the left two-thirds.
CAMERA ANGLE & LENS: eye-level, 50mm lens.
COMPOSITION: face left, hand with spike at the bottom center, blurred stadium on the right.
LIGHTING: soft daylight, lavender shadows.
COLOR PALETTE (measured in the original, dominant first): #f1e9f2 (52%), #aea8d1 (23%), #2a2a47 (12%), #81914c (7%), #75718d (6%). Overall bright exposure (~71% brightness) and muted saturation (~18%), like the reference.
MOOD: resolve.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 25 — 0:26.17 → 0:26.93 (0.77 s)

**Função:** Olhar desconfiado  
**Edição:** micro push-in

**Anexar:** referencias/plano_25.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_25.png` · texto completo em `pacote-chatgpt/prompts/plano_25.txt`

![referência plano 25](referencias-originais/plano_25.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU's eyes. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: one eye half-closed in a skeptical squint, the other wide open; a tiny reflection of the field in the squinting eye.
FRAMING: extreme close-up of both eyes, the face fills the frame.
CAMERA ANGLE & LENS: eye-level, macro lens.
COMPOSITION: eyes across the upper middle of the frame.
LIGHTING: soft even light, lavender shadows.
COLOR PALETTE (measured in the original, dominant first): #f0ebeb (57%), #aeadc9 (21%), #e0dade (16%), #161025 (5%), #4d4c67 (1%). Overall bright exposure (~82% brightness) and muted saturation (~9%), like the reference.
MOOD: suspicion.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 26 — 0:26.93 → 0:30.10 (3.17 s)

**Função:** Três semanas antes: zombaria na pista  
**Edição:** leve travelling lateral

**Anexar:** referencias/plano_26.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_26.png` · texto completo em `pacote-chatgpt/prompts/plano_26.txt`

![referência plano 26](referencias-originais/plano_26.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU walking slowly on a wet red running track. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: spectators in the foreground raise their arms holding smartphones to film him; a trackside sign reads FINALS: 21 DAYS.
FRAMING: wide shot.
CAMERA ANGLE & LENS: high angle from the stands, 35mm lens.
COMPOSITION: sign top-left, MARU in the center, raised arms and phones across the bottom third, athletes training in the background.
LIGHTING: overcast, wet reflections.
COLOR PALETTE (measured in the original, dominant first): #779754 (36%), #9f4740 (26%), #526166 (15%), #262332 (12%), #bfb1b1 (11%). Overall mid-tone exposure (~49% brightness) and medium saturation (~40%), like the reference.
MOOD: mockery.
TEXT IN IMAGE: the sign reads exactly: FINALS: 21 DAYS.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 27 — 0:30.10 → 0:34.10 (4.00 s)

**Função:** Três semanas antes: a pista na chuva  
**Edição:** travelling lento para a frente (4,0 s)

**Anexar:** referencias/plano_27.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_27.png` · texto completo em `pacote-chatgpt/prompts/plano_27.txt`

![referência plano 27](referencias-originais/plano_27.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: standing at the far end of a wet running track looking toward camera; muddy footprints on the track; puddles reflect the sky.
FRAMING: extreme wide, symmetrical one-point perspective down the lanes.
CAMERA ANGLE & LENS: eye-level at track height, 24mm lens.
COMPOSITION: track lanes converge to MARU in the center; the academy hall on the right, a long freight train and banners on the left.
LIGHTING: overcast after rain, soft diffused light, wet reflections.
COLOR PALETTE (measured in the original, dominant first): #853634 (28%), #9b9fad (23%), #cac5c8 (18%), #917b73 (18%), #464256 (13%). Overall mid-tone exposure (~49% brightness) and muted saturation (~30%), like the reference.
MOOD: melancholic, quiet.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 28 — 0:34.10 → 0:35.40 (1.30 s)

**Função:** Placar: 41 segundos  
**Edição:** corte seco

**Anexar:** referencias/plano_28.jpg, estilo.png · **salvar como:** `plano_28.png` · texto completo em `pacote-chatgpt/prompts/plano_28.txt`

![referência plano 28](referencias-originais/plano_28.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: a trackside digital timer board and a coach.
ACTION / MOMENT: the board displays 41; a coach in a navy tracksuit with a clipboard looks on, unimpressed.
FRAMING: medium shot.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: timer board on the left third, coach on the right, rainy stadium stands behind.
LIGHTING: overcast, flat.
COLOR PALETTE (measured in the original, dominant first): #b0b3bb (24%), #364240 (23%), #425286 (21%), #787e9b (18%), #714342 (14%). Overall mid-tone exposure (~42% brightness) and muted saturation (~33%), like the reference.
MOOD: humiliation.
TEXT IN IMAGE: the timer shows only the large number: 41.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 29 — 0:35.40 → 0:39.90 (4.50 s)

**Função:** Comparação: carregando o peso de um carro  
**Edição:** o contorno do carro se desenha; leve travelling lateral

**Anexar:** referencias/plano_29.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_29.png` · texto completo em `pacote-chatgpt/prompts/plano_29.txt`

![referência plano 29](referencias-originais/plano_29.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: running slowly through puddles; a WHITE CHALK-LINE OUTLINE of a family car surrounds him as a graphic overlay.
FRAMING: wide shot.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: MARU center, car outline around him, stands full of spectators with yellow umbrellas behind.
LIGHTING: dark overcast, rain-soaked, cool tones.
COLOR PALETTE (measured in the original, dominant first): #33354a (44%), #525260 (25%), #79757a (15%), #523335 (15%), #e2dfe9 (2%). Overall dark exposure (~34% brightness) and muted saturation (~30%), like the reference.
MOOD: burden.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: filled colors inside the car outline, watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 30 — 0:39.90 → 0:40.80 (0.90 s)

**Função:** Plateia filma e ri  
**Edição:** leve tremor de mão

**Anexar:** referencias/plano_30.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_30.png` · texto completo em `pacote-chatgpt/prompts/plano_30.txt`

![referência plano 30](referencias-originais/plano_30.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: spectators' hands holding smartphones. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: POV from the crowd under a green umbrella; the phone screens show MARU running on the track with laughing-face emoji reactions.
FRAMING: POV medium shot.
CAMERA ANGLE & LENS: first-person, eye-level, 28mm lens.
COMPOSITION: main phone centered, two more phones at the edges, wet track blurred behind.
LIGHTING: overcast.
COLOR PALETTE (measured in the original, dominant first): #6f8761 (30%), #a4a2af (27%), #9a4c4a (20%), #2b8084 (12%), #39353f (11%). Overall mid-tone exposure (~47% brightness) and medium saturation (~36%), like the reference.
MOOD: mockery.
TEXT IN IMAGE: small laughing emoji icons on the phone screen, no words.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 31 — 0:40.80 → 0:41.53 (0.73 s)

**Função:** Barra fixa: zero  
**Edição:** corte seco

**Anexar:** referencias/plano_31.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_31.png` · texto completo em `pacote-chatgpt/prompts/plano_31.txt`

![referência plano 31](referencias-originais/plano_31.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: hanging from a pull-up bar with straight arms, unable to pull up; a pigeon sits on the bar.
FRAMING: medium wide, full figure.
CAMERA ANGLE & LENS: low angle, 28mm lens.
COMPOSITION: MARU centered under the bar, grey stadium structure behind.
LIGHTING: overcast.
COLOR PALETTE (measured in the original, dominant first): #9da4b4 (48%), #5d73a8 (25%), #ccc6c7 (15%), #363d64 (10%), #ae884a (2%). Overall mid-tone exposure (~58% brightness) and muted saturation (~23%), like the reference.
MOOD: struggle.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 32 — 0:41.53 → 0:42.20 (0.67 s)

**Função:** Prancheta com o zero  
**Edição:** o 0 sendo escrito

**Anexar:** referencias/plano_32.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_32.png` · texto completo em `pacote-chatgpt/prompts/plano_32.txt`

![referência plano 32](referencias-originais/plano_32.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: a coach's clipboard. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: a hand writes a big 0 next to rows of tally marks; MARU hangs from the bar in the background.
FRAMING: close-up of the clipboard.
CAMERA ANGLE & LENS: over-the-shoulder, 35mm lens.
COMPOSITION: clipboard lower right, MARU small in the top-left.
LIGHTING: overcast.
COLOR PALETTE (measured in the original, dominant first): #eee2d6 (33%), #b4abb0 (28%), #7f7c55 (19%), #5e6f94 (14%), #383340 (7%). Overall bright exposure (~64% brightness) and muted saturation (~22%), like the reference.
MOOD: judgement.
TEXT IN IMAGE: only tally marks and a large handwritten 0.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 33 — 0:42.20 → 0:43.07 (0.87 s)

**Função:** A barra entorta antes dos braços  
**Edição:** tremor; barra entortando

**Anexar:** referencias/plano_33.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_33.png` · texto completo em `pacote-chatgpt/prompts/plano_33.txt`

![referência plano 33](referencias-originais/plano_33.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: straining with gritted teeth; the steel pull-up bar bends downward under the weight of his cuffs.
FRAMING: medium shot.
CAMERA ANGLE & LENS: low angle, 35mm lens.
COMPOSITION: MARU centered, bent bar arching above him.
LIGHTING: overcast.
COLOR PALETTE (measured in the original, dominant first): #a6a5b1 (29%), #878254 (26%), #69769e (23%), #dcd2d1 (14%), #333960 (8%). Overall mid-tone exposure (~56% brightness) and muted saturation (~27%), like the reference.
MOOD: effort, comedy.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 34 — 0:43.07 → 0:43.67 (0.60 s)

**Função:** A barra fixa vista de longe  
**Edição:** corte seco

**Anexar:** referencias/plano_34.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_34.png` · texto completo em `pacote-chatgpt/prompts/plano_34.txt`

![referência plano 34](referencias-originais/plano_34.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU hanging from a pull-up rig. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: feet dangling over blue crash mats with small dust puffs; coaches with clipboards and spectators with umbrellas watch.
FRAMING: wide shot.
CAMERA ANGLE & LENS: eye-level, 28mm lens.
COMPOSITION: rig centered with MARU in the middle, observers on both sides, grey stadium behind.
LIGHTING: overcast.
COLOR PALETTE (measured in the original, dominant first): #beb9b9 (27%), #7d89a7 (24%), #446290 (24%), #7c8854 (17%), #2f354b (8%). Overall mid-tone exposure (~52% brightness) and muted saturation (~31%), like the reference.
MOOD: public failure.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 35 — 0:43.67 → 0:44.23 (0.57 s)

**Função:** Outro aluno comemora  
**Edição:** corte seco

**Anexar:** referencias/plano_35.jpg, estilo.png, ficha_maru.png, ficha_elenco.png · **salvar como:** `plano_35.png` · texto completo em `pacote-chatgpt/prompts/plano_35.txt`

![referência plano 35](referencias-originais/plano_35.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: ALTA. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'; ALTA, the tall one (see cast sheet): extremely tall slender woman, high black bun, deep brown skin, teal-and-orange jersey (#1f8a8a / #e8822e).
ACTION / MOMENT: arms raised in celebration; MARU stands small beside her, looking up.
FRAMING: medium wide.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: ALTA right of center, MARU on the left edge, bent bar above.
LIGHTING: overcast.
COLOR PALETTE (measured in the original, dominant first): #5a739d (27%), #9a98a5 (27%), #817c55 (23%), #cbc3c4 (16%), #303960 (8%). Overall mid-tone exposure (~53% brightness) and muted saturation (~30%), like the reference.
MOOD: contrast.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 36 — 0:44.23 → 0:45.80 (1.57 s)

**Função:** O ranking da academia  
**Edição:** pan lento

**Anexar:** referencias/plano_36.jpg, estilo.png · **salvar como:** `plano_36.png` · texto completo em `pacote-chatgpt/prompts/plano_36.txt`

![referência plano 36](referencias-originais/plano_36.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: the academy hall facade.
ACTION / MOMENT: a large gold ranking board hangs between the windows; students with umbrellas gather on the steps.
FRAMING: wide shot.
CAMERA ANGLE & LENS: eye-level, 28mm lens.
COMPOSITION: facade fills the frame, board at the top center.
LIGHTING: overcast, warm brick tones.
COLOR PALETTE (measured in the original, dominant first): #874a43 (37%), #d4c2b7 (20%), #717a89 (16%), #3d353a (14%), #cda74d (12%). Overall mid-tone exposure (~49% brightness) and medium saturation (~40%), like the reference.
MOOD: status.
TEXT IN IMAGE: the board has rows of small unreadable names, no legible words.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 37 — 0:45.80 → 0:47.40 (1.60 s)

**Função:** Olhando para baixo: o ranking refletido na poça  
**Edição:** ondulação na poça

**Anexar:** referencias/plano_37.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_37.png` · texto completo em `pacote-chatgpt/prompts/plano_37.txt`

![referência plano 37](referencias-originais/plano_37.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: MARU's feet. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: POV looking straight down at his sneakers at the edge of a puddle that reflects the gold ranking board upside down.
FRAMING: top-down POV.
CAMERA ANGLE & LENS: first-person looking down, 24mm lens.
COMPOSITION: sneakers at the bottom, reflection fills the center, red wet track around.
LIGHTING: overcast with a bright reflection.
COLOR PALETTE (measured in the original, dominant first): #8e483e (46%), #512e31 (24%), #c5b6a7 (11%), #b58f3c (10%), #7d7275 (8%). Overall mid-tone exposure (~39% brightness) and fairly vivid saturation (~48%), like the reference.
MOOD: introspection.
TEXT IN IMAGE: the reflected board is upside down and mostly unreadable.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 38 — 0:47.40 → 0:49.77 (2.37 s)

**Função:** O ranking de perto: último lugar  
**Edição:** push-in lento

**Anexar:** referencias/plano_38.jpg, estilo.png, ficha_maru.png · **salvar como:** `plano_38.png` · texto completo em `pacote-chatgpt/prompts/plano_38.txt`

![referência plano 38](referencias-originais/plano_38.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: the gold ranking board. CHARACTER DESIGN: MARU, the protagonist (see character sheet): the only simple, geometric character. Slim body with believable limbs (not chibi); a large smooth egg-shaped head about 1/3 of his height, pale mint skin (#cfe8dc) with a lavender-grey shadow tone and cream rim light; a single tuft of spiky charcoal hair on top; SMALL dark oval eyes with a tiny highlight (not big anime eyes); short thick eyebrow strokes; mouth is one short line; no nose, no ears; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: close view of the board; MARU's head seen from behind at the bottom of frame.
FRAMING: close-up of the board.
CAMERA ANGLE & LENS: slightly low angle, 50mm lens.
COMPOSITION: board fills the top two-thirds, back of MARU's head bottom center.
LIGHTING: overcast, warm gold board.
COLOR PALETTE (measured in the original, dominant first): #804a40 (31%), #d8ae4a (27%), #383339 (21%), #dcccc1 (16%), #7e8ea6 (6%). Overall mid-tone exposure (~50% brightness) and fairly vivid saturation (~48%), like the reference.
MOOD: defeat.
TEXT IN IMAGE: four lines with small icons: SPRINTER, THROWER, TALL ONE, GIANT; last line: 412 OF 412.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 39 — 0:49.77 → 0:51.67 (1.90 s)

**Função:** A multidão se abre  
**Edição:** travelling para a frente

**Anexar:** referencias/plano_39.jpg, estilo.png, ficha_elenco.png · **salvar como:** `plano_39.png` · texto completo em `pacote-chatgpt/prompts/plano_39.txt`

![referência plano 39](referencias-originais/plano_39.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: spectators with umbrellas in the foreground and four distant figures. CHARACTER DESIGN: VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk; BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin; ALTA, the tall one (see cast sheet): extremely tall slender woman, high black bun, deep brown skin, teal-and-orange jersey (#1f8a8a / #e8822e); COLOSSO, the giant (see cast sheet): enormous man, twice the width of a normal athlete, semi-realistic proportions, short black flat-top haircut, dark stubble, calm serious face, slate-grey sleeveless compression top and charcoal track pants (#5a616c / #2e3440).
ACTION / MOMENT: the crowd parts; the four champions are seen far away, walking toward the camera.
FRAMING: wide shot.
CAMERA ANGLE & LENS: eye-level, 35mm lens, shallow depth of field.
COMPOSITION: spectators framing the left and right edges, four small figures in the center.
LIGHTING: clearing sky, soft warm light.
COLOR PALETTE (measured in the original, dominant first): #aaadb4 (36%), #758452 (30%), #3f3f4c (15%), #e8ddc8 (11%), #be9b5b (8%). Overall mid-tone exposure (~54% brightness) and muted saturation (~29%), like the reference.
MOOD: anticipation.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 40 — 0:51.67 → 0:53.60 (1.93 s)

**Função:** Os quatro campeões vêm até ele  
**Edição:** travelling para trás; os quatro mais perto da câmera

**Anexar:** referencias/plano_40.jpg, estilo.png, ficha_elenco.png · **salvar como:** `plano_40.png` · texto completo em `pacote-chatgpt/prompts/plano_40.txt`

![referência plano 40](referencias-originais/plano_40.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: VELOZ, BRUTO, ALTA and COLOSSO. CHARACTER DESIGN: VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk; BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin; ALTA, the tall one (see cast sheet): extremely tall slender woman, high black bun, deep brown skin, teal-and-orange jersey (#1f8a8a / #e8822e); COLOSSO, the giant (see cast sheet): enormous man, twice the width of a normal athlete, semi-realistic proportions, short black flat-top haircut, dark stubble, calm serious face, slate-grey sleeveless compression top and charcoal track pants (#5a616c / #2e3440).
ACTION / MOMENT: walking side by side toward the camera across the field, crowd with umbrellas parting.
FRAMING: wide shot, full bodies.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: the four champions in a row in the center, spectators on both sides.
LIGHTING: clearing sky, soft warm light breaking through.
COLOR PALETTE (measured in the original, dominant first): #b4b4b8 (40%), #6b7454 (25%), #919497 (16%), #2f3646 (13%), #f9e7c2 (6%). Overall mid-tone exposure (~56% brightness) and muted saturation (~22%), like the reference.
MOOD: intimidating.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 41 — 0:53.60 → 0:54.37 (0.77 s)

**Função:** O velocista  
**Edição:** corte no passo

**Anexar:** referencias/plano_41.jpg, estilo.png, ficha_elenco.png · **salvar como:** `plano_41.png` · texto completo em `pacote-chatgpt/prompts/plano_41.txt`

![referência plano 41](referencias-originais/plano_41.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: VELOZ. CHARACTER DESIGN: VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk.
ACTION / MOMENT: walking forward with a cocky grin, jacket half-zipped.
FRAMING: medium wide, full body.
CAMERA ANGLE & LENS: eye-level, 50mm lens.
COMPOSITION: VELOZ centered, blurred crowd behind.
LIGHTING: soft warm light.
COLOR PALETTE (measured in the original, dominant first): #717e4e (34%), #999da8 (30%), #c4bfbb (26%), #333240 (9%), #b83037 (2%). Overall mid-tone exposure (~56% brightness) and muted saturation (~26%), like the reference.
MOOD: arrogance.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 42 — 0:54.37 → 0:54.63 (0.27 s)

**Função:** Largada: atletas nos blocos  
**Edição:** 0,27 s

**Anexar:** referencias/plano_42.jpg, estilo.png, ficha_elenco.png · **salvar como:** `plano_42.png` · texto completo em `pacote-chatgpt/prompts/plano_42.txt`

![referência plano 42](referencias-originais/plano_42.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: a row of sprinters crouched in starting blocks. CHARACTER DESIGN: VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk; the STARTER, an older official (see cast sheet): white cap, beige jacket, grey moustache, holds a starting pistol or a red flag.
ACTION / MOMENT: set position, tense; the starter stands behind with his pistol raised.
FRAMING: wide shot.
CAMERA ANGLE & LENS: low angle at track level, 28mm lens.
COMPOSITION: sprinters diagonal from left to right, academy hall and gold board behind.
LIGHTING: warm late-afternoon light.
COLOR PALETTE (measured in the original, dominant first): #d3b4a0 (32%), #964030 (27%), #817269 (25%), #3a2f3a (12%), #e19829 (4%). Overall mid-tone exposure (~49% brightness) and medium saturation (~39%), like the reference.
MOOD: tension.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 43 — 0:54.63 → 0:54.67 (0.03 s)

**Função:** Quadro de impacto da largada (opcional)  
**Edição:** 1 quadro. Alternativa sem gerar: inverter e posterizar o plano 42 na edição

**Anexar:** referencias/plano_43.jpg, estilo.png · **salvar como:** `plano_43.png` · texto completo em `pacote-chatgpt/prompts/plano_43.txt`

![referência plano 43](referencias-originais/plano_43.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: graphic impact frame of the start line.
ACTION / MOMENT: same composition as shot 33.
FRAMING: wide.
CAMERA ANGLE & LENS: low angle.
COMPOSITION: inverted two-tone ink: cream (#f7e4c3) shapes on near-black (#1d1522).
LIGHTING: no realistic light.
COLOR PALETTE (measured in the original, dominant first): #f7e4c3 (51%), #1d1522 (41%), #8b7d73 (5%), #beb0a4 (2%), #544744 (2%). Overall mid-tone exposure (~50% brightness) and medium saturation (~39%), like the reference.
MOOD: bang.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: color, gradients, watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 44 — 0:54.67 → 0:54.97 (0.30 s)

**Função:** O tiro de largada  
**Edição:** 0,3 s

**Anexar:** referencias/plano_44.jpg, estilo.png, ficha_elenco.png · **salvar como:** `plano_44.png` · texto completo em `pacote-chatgpt/prompts/plano_44.txt`

![referência plano 44](referencias-originais/plano_44.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: the sprinters launching from the blocks. CHARACTER DESIGN: VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk; the STARTER, an older official (see cast sheet): white cap, beige jacket, grey moustache, holds a starting pistol or a red flag.
ACTION / MOMENT: VELOZ explodes forward; a puff of white smoke from the starter's pistol.
FRAMING: wide shot.
CAMERA ANGLE & LENS: low angle, 28mm lens.
COMPOSITION: same layout as shot 33, smoke puff top right.
LIGHTING: warm late-afternoon light.
COLOR PALETTE (measured in the original, dominant first): #7f3c2f (26%), #cfb5a0 (21%), #6f6462 (21%), #a98f7b (19%), #342b36 (13%). Overall mid-tone exposure (~45% brightness) and medium saturation (~36%), like the reference.
MOOD: explosion of speed.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 45 — 0:54.97 → 0:56.43 (1.47 s)

**Função:** Placar de reação  
**Edição:** números trocando

**Anexar:** referencias/plano_45.jpg, estilo.png · **salvar como:** `plano_45.png` · texto completo em `pacote-chatgpt/prompts/plano_45.txt`

![referência plano 45](referencias-originais/plano_45.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: a trackside reaction-time board.
ACTION / MOMENT: displays 0.110.
FRAMING: medium shot of the board.
CAMERA ANGLE & LENS: eye-level, 50mm lens.
COMPOSITION: board right of center, empty stands behind.
LIGHTING: golden hour.
COLOR PALETTE (measured in the original, dominant first): #c0a697 (35%), #93868b (30%), #757a48 (19%), #883125 (10%), #222643 (6%). Overall mid-tone exposure (~51% brightness) and muted saturation (~30%), like the reference.
MOOD: precision.
TEXT IN IMAGE: the board reads REACTION and below it 0.110.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 46 — 0:56.43 → 0:57.13 (0.70 s)

**Função:** O juiz com a fumaça  
**Edição:** corte seco

**Anexar:** referencias/plano_46.jpg, estilo.png, ficha_elenco.png · **salvar como:** `plano_46.png` · texto completo em `pacote-chatgpt/prompts/plano_46.txt`

![referência plano 46](referencias-originais/plano_46.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: the STARTER. CHARACTER DESIGN: the STARTER, an older official (see cast sheet): white cap, beige jacket, grey moustache, holds a starting pistol or a red flag.
ACTION / MOMENT: pistol raised, a white smoke puff above it; sprinters out of focus in the lanes.
FRAMING: wide shot.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: starter on the left third, track lanes to the right.
LIGHTING: golden hour, long shadows.
COLOR PALETTE (measured in the original, dominant first): #cfb395 (48%), #867b79 (16%), #3c3648 (14%), #f2dfb1 (12%), #802d25 (11%). Overall mid-tone exposure (~60% brightness) and muted saturation (~32%), like the reference.
MOOD: officialdom.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 47 — 0:57.13 → 0:59.63 (2.50 s)

**Função:** Queima de largada: bandeira vermelha  
**Edição:** bandeira tremulando

**Anexar:** referencias/plano_47.jpg, estilo.png, ficha_elenco.png · **salvar como:** `plano_47.png` · texto completo em `pacote-chatgpt/prompts/plano_47.txt`

![referência plano 47](referencias-originais/plano_47.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: the STARTER. CHARACTER DESIGN: the STARTER, an older official (see cast sheet): white cap, beige jacket, grey moustache, holds a starting pistol or a red flag.
ACTION / MOMENT: raising a red flag and pointing; the reaction board beside him reads 0.110.
FRAMING: medium shot.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: board on the left, starter on the right.
LIGHTING: golden hour, warm sky.
COLOR PALETTE (measured in the original, dominant first): #ebcc99 (36%), #af9a8e (20%), #7a873e (19%), #282d47 (15%), #a2372b (11%). Overall mid-tone exposure (~57% brightness) and medium saturation (~40%), like the reference.
MOOD: verdict.
TEXT IN IMAGE: the board reads REACTION and 0.110.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Plano 48 — 0:59.63 → 1:00.00 (0.37 s)

**Função:** Atletas voltam caminhando  
**Edição:** 0,37 s; corte no fim

**Anexar:** referencias/plano_48.jpg, estilo.png, ficha_elenco.png · **salvar como:** `plano_48.png` · texto completo em `pacote-chatgpt/prompts/plano_48.txt`

![referência plano 48](referencias-originais/plano_48.jpg)

```
MESSAGE 2 of 3 - GENERATE. Use your analysis from message 1.
STYLE DNA - match the RENDERING of the attached ORIGINAL FRAME exactly (not its characters):
- WORLD: looks 3D-rendered with soft global illumination, painted textures, atmospheric haze and aerial perspective; distant things are softer and paler; very subtle film grain. Colors are natural and slightly muted (saturation 30-45% depending on the scene, see COLOR PALETTE), never neon, never washed-out grey.
- CHARACTERS: 2D cel-shaded figures placed in that 3D world. Each surface has exactly two tones: base color plus ONE shadow tone with crisp, hard-edged shadow shapes (not airbrushed), and a thin warm cream rim light (#e8dbcf) on the side facing the sun. Characters are lit by the same light and haze as the scene.
- LINES: dark navy outlines (#1d1f2e), never pure black, medium weight (about 3 px at 1080p): a bit thicker on the outer silhouette, thinner inside. Few interior lines.
- HUMAN PROPORTIONS: semi-realistic adults; head about 1/7.5 of body height; small realistic eyes with small irises; angular faces with a few structure lines (cheekbones, brow, nasolabial folds); realistic hands with 5 fingers. NOT chibi, NOT big cartoon eyes, NOT caricature.
- PROTAGONIST: the ONLY deliberately simple, geometric character (minimal face), drawn with the same lines and two-tone shading so he still belongs in the world.
- LIGHT: hazy sunlight with gentle bloom and soft backlight; shadows are cool lavender-grey, not black.

LOOK AT THE ATTACHED ORIGINAL FRAME AND KEEP EXACTLY: (1) camera height and angle; (2) lens feel (wide/normal/tele) and perspective; (3) framing and crop - what the frame edges cut; (4) where each element sits in the frame (left/center/right, thirds, foreground/midground/background); (5) light direction, haze and time of day; (6) color temperature, brightness and saturation level; (7) amount of detail and texture; (8) the line and two-tone shading style described in STYLE DNA.
CHANGE (make it ours): every character must be OUR character from the attached sheet(s); buildings become our terracotta-brick academy hall with a teal copper dome; remove all logos; show only the text written in TEXT IN IMAGE.

SUBJECT: three sprinters including VELOZ. CHARACTER DESIGN: VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk.
ACTION / MOMENT: walking back toward the camera along the track.
FRAMING: medium wide.
CAMERA ANGLE & LENS: eye-level, 50mm lens.
COMPOSITION: athletes centered on the lanes, stands behind.
LIGHTING: golden hour backlight, warm glow.
COLOR PALETTE (measured in the original, dominant first): #dcba8e (25%), #a13425 (21%), #fdecbb (20%), #362e41 (18%), #8a7d70 (17%). Overall mid-tone exposure (~55% brightness) and medium saturation (~41%), like the reference.
MOOD: aftermath.
TEXT IN IMAGE: none.
FORMAT: 16:9 landscape, one single frame.
NEVER: chibi or super-deformed proportions, big shiny anime/cartoon eyes, flat vector clip-art with no shadows, thick uniform black outlines, neon or oversaturated colors, glossy plastic 3D characters (Pixar look), anime-background painting style, copying any character, face, costume, logo or building from the reference.
AVOID: watermark, logos, brand names, extra or missing fingers, deformed hands, cropped heads, random unreadable text, borders, split panels.
```

---

## Mensagens 1 e 3 (iguais para todos)

```
MESSAGE 1 of 3 - ANALYSE (do not generate an image yet).
Study the attached ORIGINAL FRAME (and the other attached images). Answer in short bullet points:
1. Camera: height, angle, lens feel (wide/normal/tele).
2. Framing: what is cut by each frame edge.
3. Layout: what is in the foreground, midground and background, and where (left/center/right, thirds).
4. Light: direction, hardness, haze, time of day, color of the shadows.
5. Color: the 5 dominant colors, warm or cool, how saturated (muted/medium/vivid).
6. Lines: color, thickness, outer vs inner lines.
7. Shading: how many tones per surface, hard or soft shadow edges, rim light.
8. Characters: body proportions (head-to-body ratio), eye size, face detail.
9. Texture and detail: amount of detail, grain, softness in the distance.
Then list the 5 things that most define this frame's look. Do not draw anything yet.
```

```
MESSAGE 3 of 3 - SELF-CHECK AND FIX.
Compare the image you generated with the attached ORIGINAL FRAME and with your analysis from message 1.
Score each point from 1 to 5 and say what differs: (1) camera height and angle, (2) framing and crop,
(3) position of each element, (4) light direction and haze, (5) colors and saturation, (6) line color and weight,
(7) two-tone cel shading with hard-edged shadows and cream rim light, (8) body proportions, (9) face and eye style,
(10) world rendering (3D look, haze, grain), (11) our characters match the attached sheet(s), (12) nothing copied
from the original characters.
Then generate ONE corrected image that fixes every point scored below 4, keeping everything else the same.
```
