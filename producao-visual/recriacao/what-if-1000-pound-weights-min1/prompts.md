# Prompts para gerar as imagens no ChatGPT — 1º minuto

_Gerado por `gerar_prompts.py` a partir da desmontagem (`producao-visual/desmontagem/what-if-1000-pound-weights-min1/`). PROPOSTA de 21/12/2026._

**Princípio:** recriar a *técnica* (enquadramento, ritmo, luz, paleta, recursos gráficos) com personagens e cenário **próprios**. O mascote, o roteiro e a arte pertencem ao canal original. O quadro original vai anexado só como guia de enquadramento.

## Como usar (leia antes)

1. **Gere primeiro as 3 folhas de referência (00a, 00b, 00c)** e salve em `imagens-geradas/`. Elas garantem que o personagem e o estilo fiquem iguais em todas as imagens.
2. **Para cada plano:** abra um chat, anexe as imagens listadas em *Anexar*, cole o bloco do prompt inteiro e gere.
3. **Uma imagem por mensagem.** Para corrigir, peça só a mudança: *"Keep everything exactly the same, only change ..."*.
4. **Mantenha um chat por personagem principal** (por exemplo, todos os planos do MARU no mesmo chat): a consistência melhora.
5. **Proporção:** os prompts pedem 16:9. Se vier em 3:2 ou quadrado, peça *"extend to 16:9 landscape"* ou recorte na edição (deixe margem). _Os tamanhos aceitos pelo ChatGPT vêm de memória, não conferidos._
6. **Salve como `imagens-geradas/plano_NN.png`** (NN com dois dígitos). Esse é o nome que a montagem espera (`montagem.csv`).
7. **Confira cada imagem** com a lista no fim deste arquivo antes de seguir.

Os códigos de cor (hex) de cada plano foram **medidos no original** (cores dominantes, da mais para a menos presente).
Os planos 6 e 17 não precisam de imagem: são feitos na edição. O plano 34 é opcional.

---

## 00a — Quadro de estilo

**Anexar:** `referencias-originais/plano_03.jpg` e `plano_20.jpg` (só como guia de técnica).

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: an empty sunlit athletics stadium beside a terracotta-brick academy hall with a teal copper dome and white trim; green lawn, red running track with white lanes, packed stands.
FRAMING: wide establishing shot. CAMERA: eye-level, 28mm lens.
LIGHTING: bright midday sun from the top-right with soft lens flare and light haze.
COLOR PALETTE: sky #2578c6 / #6f9ed2, grass #7b8b52 / #6b9d3e, track #853634, brick #874a43, outlines #1d1f2e, highlights #dbd5cd.
PURPOSE: this image is the STYLE REFERENCE for a whole animated short; make the rendering style very clear and consistent.
FORMAT: 16:9 landscape.
AVOID: people, photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

## 00b — Ficha do protagonista (MARU)

**Anexar:** `imagens-geradas/estilo.png`.

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: character turnaround sheet of MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
LAYOUT: five full-body views on a plain light-grey background (front, three-quarter, side, back, three-quarter back), plus a row of four head close-ups with expressions: neutral deadpan, determined frown, strained effort, small smile.
CONSISTENCY: same proportions in every view; head about 1/3 of total body height; skinny arms and legs.
FORMAT: 16:9 landscape.
AVOID: text labels, background scenery, photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

## 00c — Ficha do elenco

**Anexar:** `imagens-geradas/estilo.png` e `imagens-geradas/ficha_maru.png` (para escala).

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: cast line-up sheet, full-body front views side by side on a plain light-grey background, to scale with each other: BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin; VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk; ALTA, the tall one (see cast sheet): extremely tall slender woman, high black bun, deep brown skin, teal-and-orange jersey (#1f8a8a / #e8822e); COLOSSO, the giant (see cast sheet): enormous gentle-looking man, twice the width of a normal athlete, red curly hair, rust-orange tracksuit (#b4502d); the STARTER, an older official (see cast sheet): white cap, beige jacket, grey moustache, holds a starting pistol or a red flag.
Include MARU from the attached sheet at the far left for scale (he is the smallest).
FORMAT: 16:9 landscape.
AVOID: text labels, background scenery, photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 01 — 0:00.00 → 0:02.07 (2.07 s)

**Função:** Gancho: o peso voando em direção à câmera  
**Edição:** push-in rápido + tremor de câmera; linhas de velocidade animadas

**Anexar:** `referencias-originais/plano_01.jpg` (enquadramento), `imagens-geradas/estilo.png`

![referência plano 01](referencias-originais/plano_01.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: a heavy steel barbell with stacked iron plates flying straight toward the camera, spinning slightly.
ACTION / MOMENT: the instant before impact, motion blur on the bar, white comic speed lines streaking from the left.
FRAMING: extreme close-up of the plates, the bar crossing the frame diagonally from bottom-left.
CAMERA ANGLE & LENS: low angle, ultra-wide 18mm lens, strong perspective distortion.
COMPOSITION: plates fill the right two-thirds, bright blue sky and a blurred stadium edge and green field on the left.
LIGHTING: hard midday sun from top-right, metallic rim highlights on the plates.
COLOR PALETTE (measured from the reference, dominant first): #454a6b (35%), #2f7cc4 (23%), #dbd5cd (16%), #8892ac (15%), #6c894a (12%). Keep the overall brightness and saturation close to the reference.
MOOD: explosive, sudden, dangerous.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 02 — 0:02.07 → 0:03.07 (1.00 s)

**Função:** Apresenta o homem mais forte  
**Edição:** leve giro de câmera acompanhando o golpe

**Anexar:** `referencias-originais/plano_02.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 02](referencias-originais/plano_02.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: BRUTO. CHARACTER DESIGN: BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin.
ACTION / MOMENT: swinging the loaded barbell over his shoulder like a bat, grinning with effort.
FRAMING: medium close-up from chest up, barbell bar crossing the top of the frame.
CAMERA ANGLE & LENS: low angle looking up, 28mm lens.
COMPOSITION: BRUTO left of center, sky fills the background.
LIGHTING: bright sun behind him, warm rim light on his shoulders and beard.
COLOR PALETTE (measured from the reference, dominant first): #257cca (31%), #4d96d7 (25%), #d7a68d (16%), #895d57 (15%), #372532 (12%). Keep the overall brightness and saturation close to the reference.
MOOD: powerful, cocky.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 03 — 0:03.07 → 0:05.33 (2.27 s)

**Função:** Arremesso no estádio  
**Edição:** câmera estável; flare animado

**Anexar:** `referencias-originais/plano_03.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 03](referencias-originais/plano_03.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: BRUTO. CHARACTER DESIGN: BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin.
ACTION / MOMENT: in a wide throwing stance on the stadium grass, swinging the barbell around his body.
FRAMING: wide full-body shot; in the right foreground, a tall out-of-focus official's dark trouser leg, maroon towel and a camera bag occupy the frame edge.
CAMERA ANGLE & LENS: eye-level, 35mm lens, deep stadium background.
COMPOSITION: BRUTO center-left, stands full of tiny spectators behind, sun flare top-right.
LIGHTING: strong sunlight with lens flare and god rays from the top-right.
COLOR PALETTE (measured from the reference, dominant first): #7b8b52 (28%), #2c2947 (23%), #2578c6 (23%), #6f9ed2 (14%), #d5c9c3 (11%). Keep the overall brightness and saturation close to the reference.
MOOD: sporting spectacle.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 04 — 0:05.33 → 0:06.40 (1.07 s)

**Função:** Apresenta o protagonista, impassível  
**Edição:** corte seco; pequeno zoom-in

**Anexar:** `referencias-originais/plano_04.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 04](referencias-originais/plano_04.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: standing still, arms at his sides, serious unimpressed frown, facing slightly left.
FRAMING: medium shot, waist up.
CAMERA ANGLE & LENS: eye-level, 50mm lens.
COMPOSITION: MARU on the right third; behind him on the left, a terracotta-brick academy hall with a teal copper dome and white trim, green lawn and athletics track lines.
LIGHTING: clear midday sun, soft fill.
COLOR PALETTE (measured from the reference, dominant first): #7b9347 (33%), #6199d3 (23%), #b5bcd3 (22%), #5f656b (17%), #231c2e (4%). Keep the overall brightness and saturation close to the reference.
MOOD: calm, defiant.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 05 — 0:06.40 → 0:06.47 (0.07 s)

**Função:** Quadro de impacto (flash)  
**Edição:** dura 2 quadros (0,07 s); emenda com dissolução de 1 quadro para o plano 7

**Anexar:** `referencias-originais/plano_05.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 05](referencias-originais/plano_05.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: graphic impact frame: the barbell hits MARU's neck. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: the exact moment of contact, burst of radiating speed lines.
FRAMING: side view two-shot silhouette.
CAMERA ANGLE & LENS: eye-level, flat graphic.
COMPOSITION: inverted two-tone ink illustration: cream (#eee3cb) shapes on near-black navy (#1d1f2e); MARU silhouette on the right, barbell plates on both sides, explosion of radial lines from the contact point.
LIGHTING: no realistic light, pure two-tone graphic.
COLOR PALETTE (measured from the reference, dominant first): #1d1f2e (46%), #0e1017 (27%), #eee3cb (17%), #3a3e4f (7%), #8d8b88 (3%). Keep the overall brightness and saturation close to the reference.
MOOD: shock.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: color, gradients, background details, photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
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

**Anexar:** `referencias-originais/plano_07.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 07](referencias-originais/plano_07.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: BRUTO and MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'; BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin.
ACTION / MOMENT: BRUTO has swung the barbell into MARU's neck; the bar has bent around MARU, who stands completely unmoved with a bored look; small dust and paint flecks in the air.
FRAMING: medium two-shot, both waist up.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: BRUTO on the left, MARU on the right, bent bar between them; stadium stands in the background.
LIGHTING: very bright hazy sun, overexposed washed-out sky, strong bloom.
COLOR PALETTE (measured from the reference, dominant first): #d6dfe7 (29%), #859657 (23%), #a3a3b0 (19%), #6b6786 (17%), #343257 (12%). Keep the overall brightness and saturation close to the reference.
MOOD: comic, absurd strength.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 08 — 0:08.73 → 0:09.43 (0.70 s)

**Função:** Reação do forte: segura o ferro torto  
**Edição:** zoom-in rápido

**Anexar:** `referencias-originais/plano_08.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 08](referencias-originais/plano_08.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: BRUTO. CHARACTER DESIGN: BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin.
ACTION / MOMENT: holding the two bent pieces of the barbell bar, confused grimace.
FRAMING: medium close-up.
CAMERA ANGLE & LENS: slightly low angle, 35mm lens.
COMPOSITION: BRUTO centered, the two bent bars vertical in his fists; stadium and a scoreboard behind; a small blue towel flying in the top-right corner.
LIGHTING: bright daylight, blue sky.
COLOR PALETTE (measured from the reference, dominant first): #599dda (28%), #8e8862 (26%), #debda3 (23%), #324376 (12%), #352635 (12%). Keep the overall brightness and saturation close to the reference.
MOOD: disbelief.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 09 — 0:09.43 → 0:10.27 (0.83 s)

**Função:** Close no protagonista  
**Edição:** corte seco

**Anexar:** `referencias-originais/plano_09.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 09](referencias-originais/plano_09.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: close-up of his face, flat unbothered frown; the bent bar pieces slightly visible at frame edges.
FRAMING: close-up of head and shoulders.
CAMERA ANGLE & LENS: eye-level, 50mm lens, shallow depth of field.
COMPOSITION: MARU's face centered; blurred academy building and green field behind.
LIGHTING: soft daylight, cool lavender shadows on his face.
COLOR PALETTE (measured from the reference, dominant first): #d2cadc (28%), #8898be (22%), #769147 (22%), #5a616c (19%), #1c1729 (8%). Keep the overall brightness and saturation close to the reference.
MOOD: deadpan.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 10 — 0:10.27 → 0:12.90 (2.63 s)

**Função:** Revela a pulseira de 1000 lb  
**Edição:** leve push-in

**Anexar:** `referencias-originais/plano_10.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 10](referencias-originais/plano_10.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU's wrist. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: his other hand loosening the heavy gunmetal cuff on his wrist.
FRAMING: extreme close-up of the wrist and cuff.
CAMERA ANGLE & LENS: top-down slightly angled, macro 85mm lens.
COMPOSITION: cuff in the center with clear engraved letters, green grass and a red track lane out of focus behind.
LIGHTING: daylight with a sharp specular highlight on the metal.
COLOR PALETTE (measured from the reference, dominant first): #729247 (30%), #f7f1ee (20%), #44434c (18%), #a04131 (17%), #b3afca (15%). Keep the overall brightness and saturation close to the reference.
MOOD: revelation.
TEXT IN IMAGE: the cuff engraving reads exactly: 1000 LB.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 11 — 0:12.90 → 0:17.87 (4.97 s)

**Função:** Comparação: a pulseira pesa quase um recorde mundial  
**Edição:** o desenho de giz se desenha sozinho (animação de traço)

**Anexar:** `referencias-originais/plano_11.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 11](referencias-originais/plano_11.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU's arm holding an opened gunmetal cuff. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: beside it, a WHITE CHALK-LINE DRAWING of a weightlifter deadlifting a huge barbell, floating over the scene as a graphic overlay.
FRAMING: medium wide, arm entering from the left.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: arm and cuff on the left third, chalk-line weightlifter on the right half, stadium stands and green field behind, a few cumulus clouds.
LIGHTING: bright day, slightly desaturated background so the white lines read clearly.
COLOR PALETTE (measured from the reference, dominant first): #404744 (27%), #757463 (22%), #7f9bc1 (22%), #36599b (16%), #e2dcdd (13%). Keep the overall brightness and saturation close to the reference.
MOOD: explanatory, impressive.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: filled colors inside the chalk drawing, photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 12 — 0:17.87 → 0:19.47 (1.60 s)

**Função:** Estabelece o estádio lotado  
**Edição:** travelling lateral lento

**Anexar:** `referencias-originais/plano_12.jpg` (enquadramento), `imagens-geradas/estilo.png`

![referência plano 12](referencias-originais/plano_12.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: a huge packed athletics stadium.
ACTION / MOMENT: crowd of thousands, red running track, field events below.
FRAMING: extreme wide establishing shot.
CAMERA ANGLE & LENS: high angle from the top of the stands, 24mm lens.
COMPOSITION: stands curve from the left foreground to the distance, track and field fill the center.
LIGHTING: bright afternoon light, slight haze.
COLOR PALETTE (measured from the reference, dominant first): #8f967d (28%), #485258 (22%), #9fcaeb (22%), #d6c2b7 (15%), #a85448 (12%). Keep the overall brightness and saturation close to the reference.
MOOD: grand scale.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 13 — 0:19.47 → 0:20.10 (0.63 s)

**Função:** Mão do protagonista contra o céu  
**Edição:** tilt para cima

**Anexar:** `referencias-originais/plano_13.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 13](referencias-originais/plano_13.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU's hand. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: reaching up toward the sky, fingers relaxed.
FRAMING: close shot of the hand in the top-left.
CAMERA ANGLE & LENS: very low angle looking up, 24mm lens.
COMPOSITION: hand top-left, a stone wall and a stadium scoreboard with a cracked screen on the right, blue sky.
LIGHTING: sunny, soft shadows.
COLOR PALETTE (measured from the reference, dominant first): #4a91d2 (39%), #d3c5b9 (35%), #292f4c (12%), #838591 (8%), #f0eff1 (6%). Keep the overall brightness and saturation close to the reference.
MOOD: anticipation.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 14 — 0:20.10 → 0:22.60 (2.50 s)

**Função:** As tornozeleiras: quatro pesos  
**Edição:** grama balançando

**Anexar:** `referencias-originais/plano_14.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 14](referencias-originais/plano_14.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU's lower legs. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: standing in long grass, gunmetal cuffs on both ankles.
FRAMING: close-up from knees down.
CAMERA ANGLE & LENS: low angle at grass level, 35mm lens.
COMPOSITION: both ankles centered, long grass blades in the foreground, a blue-and-white towel lying to the right.
LIGHTING: daylight, warm sunlit grass.
COLOR PALETTE (measured from the reference, dominant first): #6b9d3e (27%), #434f65 (26%), #dfcdb6 (23%), #95b369 (15%), #24283f (9%). Keep the overall brightness and saturation close to the reference.
MOOD: weight, endurance.
TEXT IN IMAGE: each ankle cuff reads: 1000 LB.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 15 — 0:22.60 → 0:23.00 (0.40 s)

**Função:** Plano geral da academia  
**Edição:** estático, 0,4 s

**Anexar:** `referencias-originais/plano_15.jpg` (enquadramento), `imagens-geradas/estilo.png`

![referência plano 15](referencias-originais/plano_15.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: the academy grounds.
ACTION / MOMENT: a tiny figure throwing a javelin on the lawn.
FRAMING: extreme wide.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: terracotta-brick academy hall with a teal copper dome in the center background, wide green lawn and white track lines in the foreground.
LIGHTING: clear midday sun.
COLOR PALETTE (measured from the reference, dominant first): #779d45 (42%), #515c5e (20%), #5da2df (17%), #9dc3e2 (12%), #7d859d (9%). Keep the overall brightness and saturation close to the reference.
MOOD: calm before the action.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 16 — 0:23.00 → 0:23.07 (0.07 s)

**Função:** Quadro de impacto: o olho  
**Edição:** dura 2 quadros; leva ao plano 18

**Anexar:** `referencias-originais/plano_16.jpg` (enquadramento), `imagens-geradas/estilo.png`

![referência plano 16](referencias-originais/plano_16.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: graphic impact frame of a single eye.
ACTION / MOMENT: burst of radial speed lines from the center.
FRAMING: extreme close-up.
CAMERA ANGLE & LENS: flat graphic.
COMPOSITION: two-tone ink: near-black navy background (#1c1d2a) with cream (#ede3cc) radial lines; a dark almond eye shape left of center.
LIGHTING: no realistic light.
COLOR PALETTE (measured from the reference, dominant first): #1c1d2a (65%), #ede3cc (17%), #373a4c (12%), #6d6c6f (3%), #a19f9e (3%). Keep the overall brightness and saturation close to the reference.
MOOD: sudden focus.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: color, gradients, photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 17 — 0:23.07 → 0:23.10 (0.03 s)

**Função:** Primeiro quadro do 18  
**Edição:** use a imagem do plano 18 (dura 1 quadro)

_Não gerar imagem._

---

## Plano 18 — 0:23.10 → 0:24.60 (1.50 s)

**Função:** Olho do protagonista reflete o campo  
**Edição:** micro zoom-in

**Anexar:** `referencias-originais/plano_18.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 18](referencias-originais/plano_18.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU's face. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: extreme close-up of his eyes; a hand holds a pointed metal spike right next to his eye and he does not blink; the stadium and a running athlete are reflected in his green iris.
FRAMING: extreme close-up of the eye area.
CAMERA ANGLE & LENS: eye-level, macro lens.
COMPOSITION: eyes across the frame, spike entering from the right.
LIGHTING: soft even light on pale mint skin, cool lavender shadows.
COLOR PALETTE (measured from the reference, dominant first): #f0e8f1 (62%), #b1aad3 (27%), #1a1628 (4%), #585c53 (4%), #8c859b (3%). Keep the overall brightness and saturation close to the reference.
MOOD: intense focus.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 19 — 0:24.60 → 0:26.17 (1.57 s)

**Função:** Close no rosto, mão com a ponta no queixo  
**Edição:** corte seco

**Anexar:** `referencias-originais/plano_19.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 19](referencias-originais/plano_19.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: calm determined face; someone's hand holds the pointed spike under his chin.
FRAMING: close-up, face fills the left two-thirds.
CAMERA ANGLE & LENS: eye-level, 50mm lens.
COMPOSITION: face left, hand with spike at the bottom center, blurred stadium on the right.
LIGHTING: soft daylight, lavender shadows.
COLOR PALETTE (measured from the reference, dominant first): #f1e9f2 (52%), #aea8d1 (23%), #2a2a47 (12%), #81914c (7%), #75718d (6%). Keep the overall brightness and saturation close to the reference.
MOOD: resolve.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 20 — 0:26.17 → 0:34.10 (7.93 s)

**Função:** Três semanas antes: a pista na chuva  
**Edição:** travelling lento para a frente (7,9 s; o plano mais longo)

**Anexar:** `referencias-originais/plano_20.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 20](referencias-originais/plano_20.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: standing at the far end of a wet running track looking toward camera; muddy footprints on the track; puddles reflect the sky.
FRAMING: extreme wide, symmetrical one-point perspective down the lanes.
CAMERA ANGLE & LENS: eye-level at track height, 24mm lens.
COMPOSITION: track lanes converge to MARU in the center; the academy hall on the right, a long freight train and banners on the left.
LIGHTING: overcast after rain, soft diffused light, wet reflections.
COLOR PALETTE (measured from the reference, dominant first): #853634 (30%), #9ca0ae (24%), #927e75 (19%), #cec8c8 (15%), #484556 (12%). Keep the overall brightness and saturation close to the reference.
MOOD: melancholic, quiet.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 21 — 0:34.10 → 0:35.40 (1.30 s)

**Função:** Placar: 41 segundos  
**Edição:** corte seco

**Anexar:** `referencias-originais/plano_21.jpg` (enquadramento), `imagens-geradas/estilo.png`

![referência plano 21](referencias-originais/plano_21.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: a trackside digital timer board and a coach.
ACTION / MOMENT: the board displays 41; a coach in a navy tracksuit with a clipboard looks on, unimpressed.
FRAMING: medium shot.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: timer board on the left third, coach on the right, rainy stadium stands behind.
LIGHTING: overcast, flat.
COLOR PALETTE (measured from the reference, dominant first): #b0b3bb (24%), #364240 (23%), #425286 (21%), #787e9b (18%), #714342 (14%). Keep the overall brightness and saturation close to the reference.
MOOD: humiliation.
TEXT IN IMAGE: the timer shows only the large number: 41.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 22 — 0:35.40 → 0:39.90 (4.50 s)

**Função:** Comparação: carregando o peso de um carro  
**Edição:** o contorno do carro se desenha; leve travelling lateral

**Anexar:** `referencias-originais/plano_22.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 22](referencias-originais/plano_22.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: running slowly through puddles; a WHITE CHALK-LINE OUTLINE of a family car surrounds him as a graphic overlay.
FRAMING: wide shot.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: MARU center, car outline around him, stands full of spectators with yellow umbrellas behind.
LIGHTING: dark overcast, rain-soaked, cool tones.
COLOR PALETTE (measured from the reference, dominant first): #33354a (44%), #525260 (25%), #79757a (15%), #523335 (15%), #e2dfe9 (2%). Keep the overall brightness and saturation close to the reference.
MOOD: burden.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: filled colors inside the car outline, photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 23 — 0:39.90 → 0:40.80 (0.90 s)

**Função:** Plateia filma e ri  
**Edição:** leve tremor de mão

**Anexar:** `referencias-originais/plano_23.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 23](referencias-originais/plano_23.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: spectators' hands holding smartphones. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: POV from the crowd under a green umbrella; the phone screens show MARU running on the track with laughing-face emoji reactions.
FRAMING: POV medium shot.
CAMERA ANGLE & LENS: first-person, eye-level, 28mm lens.
COMPOSITION: main phone centered, two more phones at the edges, wet track blurred behind.
LIGHTING: overcast.
COLOR PALETTE (measured from the reference, dominant first): #6f8761 (30%), #a4a2af (27%), #9a4c4a (20%), #2b8084 (12%), #39353f (11%). Keep the overall brightness and saturation close to the reference.
MOOD: mockery.
TEXT IN IMAGE: small laughing emoji icons on the phone screen, no words.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 24 — 0:40.80 → 0:41.53 (0.73 s)

**Função:** Barra fixa: zero  
**Edição:** corte seco

**Anexar:** `referencias-originais/plano_24.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 24](referencias-originais/plano_24.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: hanging from a pull-up bar with straight arms, unable to pull up; a pigeon sits on the bar.
FRAMING: medium wide, full figure.
CAMERA ANGLE & LENS: low angle, 28mm lens.
COMPOSITION: MARU centered under the bar, grey stadium structure behind.
LIGHTING: overcast.
COLOR PALETTE (measured from the reference, dominant first): #9fa5b1 (49%), #687dad (18%), #ccc8c8 (15%), #485989 (13%), #2b2f4c (5%). Keep the overall brightness and saturation close to the reference.
MOOD: struggle.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 25 — 0:41.53 → 0:42.20 (0.67 s)

**Função:** Prancheta com o zero  
**Edição:** o 0 sendo escrito

**Anexar:** `referencias-originais/plano_25.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 25](referencias-originais/plano_25.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: a coach's clipboard. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: a hand writes a big 0 next to rows of tally marks; MARU hangs from the bar in the background.
FRAMING: close-up of the clipboard.
CAMERA ANGLE & LENS: over-the-shoulder, 35mm lens.
COMPOSITION: clipboard lower right, MARU small in the top-left.
LIGHTING: overcast.
COLOR PALETTE (measured from the reference, dominant first): #eee2d6 (33%), #b4abb0 (28%), #7f7c55 (19%), #5e6f94 (14%), #383340 (7%). Keep the overall brightness and saturation close to the reference.
MOOD: judgement.
TEXT IN IMAGE: only tally marks and a large handwritten 0.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 26 — 0:42.20 → 0:43.07 (0.87 s)

**Função:** A barra entorta antes dos braços  
**Edição:** tremor; barra entortando

**Anexar:** `referencias-originais/plano_26.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 26](referencias-originais/plano_26.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: straining with gritted teeth; the steel pull-up bar bends downward under the weight of his cuffs.
FRAMING: medium shot.
CAMERA ANGLE & LENS: low angle, 35mm lens.
COMPOSITION: MARU centered, bent bar arching above him.
LIGHTING: overcast.
COLOR PALETTE (measured from the reference, dominant first): #a6a5b1 (29%), #878254 (26%), #69769e (23%), #dcd2d1 (14%), #333960 (8%). Keep the overall brightness and saturation close to the reference.
MOOD: effort, comedy.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 27 — 0:43.07 → 0:44.23 (1.17 s)

**Função:** Outro aluno comemora  
**Edição:** corte seco

**Anexar:** `referencias-originais/plano_27.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 27](referencias-originais/plano_27.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: ALTA. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'; ALTA, the tall one (see cast sheet): extremely tall slender woman, high black bun, deep brown skin, teal-and-orange jersey (#1f8a8a / #e8822e).
ACTION / MOMENT: arms raised in celebration; MARU stands small beside her, looking up.
FRAMING: medium wide.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: ALTA right of center, MARU on the left edge, bent bar above.
LIGHTING: overcast.
COLOR PALETTE (measured from the reference, dominant first): #5b739c (28%), #9d9ca7 (26%), #807c56 (23%), #cfc6c3 (14%), #2e395e (8%). Keep the overall brightness and saturation close to the reference.
MOOD: contrast.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 28 — 0:44.23 → 0:45.80 (1.57 s)

**Função:** O ranking da academia  
**Edição:** pan lento

**Anexar:** `referencias-originais/plano_28.jpg` (enquadramento), `imagens-geradas/estilo.png`

![referência plano 28](referencias-originais/plano_28.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: the academy hall facade.
ACTION / MOMENT: a large gold ranking board hangs between the windows; students with umbrellas gather on the steps.
FRAMING: wide shot.
CAMERA ANGLE & LENS: eye-level, 28mm lens.
COMPOSITION: facade fills the frame, board at the top center.
LIGHTING: overcast, warm brick tones.
COLOR PALETTE (measured from the reference, dominant first): #874a43 (37%), #d4c2b7 (20%), #717a89 (16%), #3d353a (14%), #cda74d (12%). Keep the overall brightness and saturation close to the reference.
MOOD: status.
TEXT IN IMAGE: the board has rows of small unreadable names, no legible words.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 29 — 0:45.80 → 0:47.40 (1.60 s)

**Função:** Olhando para baixo: o ranking refletido na poça  
**Edição:** ondulação na poça

**Anexar:** `referencias-originais/plano_29.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 29](referencias-originais/plano_29.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: MARU's feet. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: POV looking straight down at his sneakers at the edge of a puddle that reflects the gold ranking board upside down.
FRAMING: top-down POV.
CAMERA ANGLE & LENS: first-person looking down, 24mm lens.
COMPOSITION: sneakers at the bottom, reflection fills the center, red wet track around.
LIGHTING: overcast with a bright reflection.
COLOR PALETTE (measured from the reference, dominant first): #8e483e (46%), #512e31 (24%), #c5b6a7 (11%), #b58f3c (10%), #7d7275 (8%). Keep the overall brightness and saturation close to the reference.
MOOD: introspection.
TEXT IN IMAGE: the reflected board is upside down and mostly unreadable.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 30 — 0:47.40 → 0:49.77 (2.37 s)

**Função:** O ranking de perto: último lugar  
**Edição:** push-in lento

**Anexar:** `referencias-originais/plano_30.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_maru.png`

![referência plano 30](referencias-originais/plano_30.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: the gold ranking board. CHARACTER DESIGN: MARU, the protagonist (see character sheet): small, skinny humanoid with a large smooth egg-shaped head, pale mint skin (#cfe8dc), short spiky charcoal hair, thick dark eyebrows, big round dark eyes with white highlights, tiny simple mouth; teal sleeveless training top (#2b8a8a) with white trim, navy shorts, white sneakers; matte gunmetal cuffs on BOTH wrists and BOTH ankles, each engraved '1000 LB'.
ACTION / MOMENT: close view of the board; MARU's head seen from behind at the bottom of frame.
FRAMING: close-up of the board.
CAMERA ANGLE & LENS: slightly low angle, 50mm lens.
COMPOSITION: board fills the top two-thirds, back of MARU's head bottom center.
LIGHTING: overcast, warm gold board.
COLOR PALETTE (measured from the reference, dominant first): #804a40 (31%), #d8ae4a (27%), #383339 (21%), #dcccc1 (16%), #7e8ea6 (6%). Keep the overall brightness and saturation close to the reference.
MOOD: defeat.
TEXT IN IMAGE: four lines with small icons: SPRINTER, THROWER, TALL ONE, GIANT; last line: 412 OF 412.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 31 — 0:49.77 → 0:53.60 (3.83 s)

**Função:** Os quatro campeões vêm até ele  
**Edição:** travelling para trás

**Anexar:** `referencias-originais/plano_31.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 31](referencias-originais/plano_31.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: VELOZ, BRUTO, ALTA and COLOSSO. CHARACTER DESIGN: VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk; BRUTO, the strongman/thrower (see cast sheet): huge muscular man, shaved head, thick black braided beard, warm tan skin, olive-green singlet (#5f7a3a), brown leather lifting belt, chalk on his hands, cocky grin; ALTA, the tall one (see cast sheet): extremely tall slender woman, high black bun, deep brown skin, teal-and-orange jersey (#1f8a8a / #e8822e); COLOSSO, the giant (see cast sheet): enormous gentle-looking man, twice the width of a normal athlete, red curly hair, rust-orange tracksuit (#b4502d).
ACTION / MOMENT: walking side by side toward the camera across the field, crowd with umbrellas parting.
FRAMING: wide shot, full bodies.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: the four champions in a row in the center, spectators on both sides.
LIGHTING: clearing sky, soft warm light breaking through.
COLOR PALETTE (measured from the reference, dominant first): #b2b4b9 (36%), #697655 (31%), #929398 (14%), #2d3445 (12%), #f9e8c1 (7%). Keep the overall brightness and saturation close to the reference.
MOOD: intimidating.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 32 — 0:53.60 → 0:54.37 (0.77 s)

**Função:** O velocista  
**Edição:** corte no passo

**Anexar:** `referencias-originais/plano_32.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 32](referencias-originais/plano_32.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: VELOZ. CHARACTER DESIGN: VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk.
ACTION / MOMENT: walking forward with a cocky grin, jacket half-zipped.
FRAMING: medium wide, full body.
CAMERA ANGLE & LENS: eye-level, 50mm lens.
COMPOSITION: VELOZ centered, blurred crowd behind.
LIGHTING: soft warm light.
COLOR PALETTE (measured from the reference, dominant first): #717e4e (34%), #999da8 (30%), #c4bfbb (26%), #333240 (9%), #b83037 (2%). Keep the overall brightness and saturation close to the reference.
MOOD: arrogance.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 33 — 0:54.37 → 0:54.63 (0.27 s)

**Função:** Largada: atletas nos blocos  
**Edição:** 0,27 s

**Anexar:** `referencias-originais/plano_33.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 33](referencias-originais/plano_33.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: a row of sprinters crouched in starting blocks. CHARACTER DESIGN: VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk; the STARTER, an older official (see cast sheet): white cap, beige jacket, grey moustache, holds a starting pistol or a red flag.
ACTION / MOMENT: set position, tense; the starter stands behind with his pistol raised.
FRAMING: wide shot.
CAMERA ANGLE & LENS: low angle at track level, 28mm lens.
COMPOSITION: sprinters diagonal from left to right, academy hall and gold board behind.
LIGHTING: warm late-afternoon light.
COLOR PALETTE (measured from the reference, dominant first): #d3b4a0 (32%), #964030 (27%), #817269 (25%), #3a2f3a (12%), #e19829 (4%). Keep the overall brightness and saturation close to the reference.
MOOD: tension.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 34 — 0:54.63 → 0:54.67 (0.03 s)

**Função:** Quadro de impacto da largada (opcional)  
**Edição:** 1 quadro. Alternativa sem gerar: inverter e posterizar o plano 33 na edição

**Anexar:** `referencias-originais/plano_34.jpg` (enquadramento), `imagens-geradas/estilo.png`

![referência plano 34](referencias-originais/plano_34.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: graphic impact frame of the start line.
ACTION / MOMENT: same composition as shot 33.
FRAMING: wide.
CAMERA ANGLE & LENS: low angle.
COMPOSITION: inverted two-tone ink: cream (#f7e4c3) shapes on near-black (#1d1522).
LIGHTING: no realistic light.
COLOR PALETTE (measured from the reference, dominant first): #f7e4c3 (51%), #1d1522 (41%), #8b7d73 (5%), #beb0a4 (2%), #544744 (2%). Keep the overall brightness and saturation close to the reference.
MOOD: bang.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: color, gradients, photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 35 — 0:54.67 → 0:54.97 (0.30 s)

**Função:** O tiro de largada  
**Edição:** 0,3 s

**Anexar:** `referencias-originais/plano_35.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 35](referencias-originais/plano_35.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: the sprinters launching from the blocks. CHARACTER DESIGN: VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk; the STARTER, an older official (see cast sheet): white cap, beige jacket, grey moustache, holds a starting pistol or a red flag.
ACTION / MOMENT: VELOZ explodes forward; a puff of white smoke from the starter's pistol.
FRAMING: wide shot.
CAMERA ANGLE & LENS: low angle, 28mm lens.
COMPOSITION: same layout as shot 33, smoke puff top right.
LIGHTING: warm late-afternoon light.
COLOR PALETTE (measured from the reference, dominant first): #7f3c2f (26%), #cfb5a0 (21%), #6f6462 (21%), #a98f7b (19%), #342b36 (13%). Keep the overall brightness and saturation close to the reference.
MOOD: explosion of speed.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 36 — 0:54.97 → 0:56.43 (1.47 s)

**Função:** Placar de reação  
**Edição:** números trocando

**Anexar:** `referencias-originais/plano_36.jpg` (enquadramento), `imagens-geradas/estilo.png`

![referência plano 36](referencias-originais/plano_36.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: a trackside reaction-time board.
ACTION / MOMENT: displays 0.110.
FRAMING: medium shot of the board.
CAMERA ANGLE & LENS: eye-level, 50mm lens.
COMPOSITION: board right of center, empty stands behind.
LIGHTING: golden hour.
COLOR PALETTE (measured from the reference, dominant first): #c0a697 (35%), #93868b (30%), #757a48 (19%), #883125 (10%), #222643 (6%). Keep the overall brightness and saturation close to the reference.
MOOD: precision.
TEXT IN IMAGE: the board reads REACTION and below it 0.110.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 37 — 0:56.43 → 0:57.13 (0.70 s)

**Função:** O juiz com a fumaça  
**Edição:** corte seco

**Anexar:** `referencias-originais/plano_37.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 37](referencias-originais/plano_37.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: the STARTER. CHARACTER DESIGN: the STARTER, an older official (see cast sheet): white cap, beige jacket, grey moustache, holds a starting pistol or a red flag.
ACTION / MOMENT: pistol raised, a white smoke puff above it; sprinters out of focus in the lanes.
FRAMING: wide shot.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: starter on the left third, track lanes to the right.
LIGHTING: golden hour, long shadows.
COLOR PALETTE (measured from the reference, dominant first): #cfb395 (48%), #867b79 (16%), #3c3648 (14%), #f2dfb1 (12%), #802d25 (11%). Keep the overall brightness and saturation close to the reference.
MOOD: officialdom.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 38 — 0:57.13 → 0:59.63 (2.50 s)

**Função:** Queima de largada: bandeira vermelha  
**Edição:** bandeira tremulando

**Anexar:** `referencias-originais/plano_38.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 38](referencias-originais/plano_38.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: the STARTER. CHARACTER DESIGN: the STARTER, an older official (see cast sheet): white cap, beige jacket, grey moustache, holds a starting pistol or a red flag.
ACTION / MOMENT: raising a red flag and pointing; the reaction board beside him reads 0.110.
FRAMING: medium shot.
CAMERA ANGLE & LENS: eye-level, 35mm lens.
COMPOSITION: board on the left, starter on the right.
LIGHTING: golden hour, warm sky.
COLOR PALETTE (measured from the reference, dominant first): #ebcc99 (36%), #af9a8e (20%), #7a873e (19%), #282d47 (15%), #a2372b (11%). Keep the overall brightness and saturation close to the reference.
MOOD: verdict.
TEXT IN IMAGE: the board reads REACTION and 0.110.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Plano 39 — 0:59.63 → 1:00.00 (0.37 s)

**Função:** Atletas voltam caminhando  
**Edição:** 0,37 s; corte no fim

**Anexar:** `referencias-originais/plano_39.jpg` (enquadramento), `imagens-geradas/estilo.png`, `imagens-geradas/ficha_elenco.png`

![referência plano 39](referencias-originais/plano_39.jpg)

```
STYLE: stylized animated-film still. Clean 3D-rendered environments with soft painterly textures, combined with cel-shaded 2D-looking characters drawn with bold dark-navy outlines (#1d1f2e), flat shading with a single soft shadow tone, crisp graphic shapes, gentle bloom and atmospheric haze, cinematic depth of field. The look of a high-end animated YouTube story/explainer. Rich but controlled saturation.
SUBJECT: three sprinters including VELOZ. CHARACTER DESIGN: VELOZ, the sprinter (see cast sheet): lean athletic young man, short platinum hair, electric-purple and white track jacket (#6b3fa0 / #ffffff), confident smirk.
ACTION / MOMENT: walking back toward the camera along the track.
FRAMING: medium wide.
CAMERA ANGLE & LENS: eye-level, 50mm lens.
COMPOSITION: athletes centered on the lanes, stands behind.
LIGHTING: golden hour backlight, warm glow.
COLOR PALETTE (measured from the reference, dominant first): #dcba8e (25%), #a13425 (21%), #fdecbb (20%), #362e41 (18%), #8a7d70 (17%). Keep the overall brightness and saturation close to the reference.
MOOD: aftermath.
TEXT IN IMAGE: none.
REFERENCE USE: the attached ORIGINAL FRAME is only a guide for camera position, framing, composition and light direction. Do NOT copy its characters, faces, costumes, buildings or logos. Characters must follow the attached CHARACTER SHEET(S) exactly.
FORMAT: 16:9 landscape, single frame, no panels.
AVOID: photorealism, anime screentones, watermark, logos, brand names, extra fingers, deformed hands, blurry faces, cropped heads, random unreadable text, borders or frames around the image.
```

---

## Conferência de cada imagem (antes de salvar)

- [ ] Enquadramento e ângulo batem com o quadro original (compare lado a lado).
- [ ] Personagem igual à ficha (cor da pele, cabelo, roupa, **4 pulseiras/tornozeleiras "1000 LB"** no MARU).
- [ ] Nenhum personagem, rosto ou logo copiado do original.
- [ ] Paleta próxima da medida (luz e saturação do momento: sol → chuva → fim de tarde dourado).
- [ ] Texto na imagem correto e legível só onde pedido (1000 LB, 41, 412 OF 412, REACTION 0.110).
- [ ] Mãos e dedos corretos; nada cortado na borda.
- [ ] 16:9 (ou com margem para recortar).

Depois de gerar tudo: eu monto o vídeo no tempo exato de cada plano (`montagem.csv`), com os movimentos de câmera e as transições da coluna *Edição*, e rodo `ferramentas/comparar.py` contra o original.
