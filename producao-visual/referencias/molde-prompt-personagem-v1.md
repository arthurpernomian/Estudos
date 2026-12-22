# Molde de prompt: personagem a partir de uma referência medida

Este é o molde vazio (o prompt bruto). Foi a partir dele que montei o prompt v3 do BRUTO
(`what-if-producao-3d/producao/higgsfield/prompt-bruto-v3.md`).

- Método e regras: `metodo-prompt-imagem.md`, nesta pasta.
- Estado: **PROPOSTA (22/12/2026), aguardando aprovação do usuário.**

Como usar:
- Troque cada `{{CAMPO}}` pelo valor medido ou decidido.
- A tabela no fim diz de onde vem cada campo.
- O prompt vai em inglês, porque os modelos seguem melhor nessa língua.
- Bloco que não se aplica: apague inteiro; não deixe campo vazio.

```
IMAGE ROLES
Image 1 is the master reference. Copy from Image 1 exactly: the body proportions, the silhouette, the length of the
arms and legs, the size of the head relative to the body, the thickness of the arms, forearms, thighs and calves, the
drawing style, the line work and the shading. Replace everything that makes him/her a specific person: give the new
character the face, head, hair, clothes and colors described below. The result is a new original character drawn by
the same {{STUDIO_TYPE}}, with the same body template as the {{REFERENCE_SUBJECT}} in Image 1.
{{EXTRA_IMAGE_ROLES}}

FRAMING
A clean character model sheet: one character, full body from the top of the head to the soles of the feet,
{{VIEW}} view, centered, eye-level orthographic-like camera with no perspective distortion. {{PRONOUN}} stands still in
{{POSE}}: {{POSE_DETAILS}}. The figure fills about {{FILL_PERCENT}} percent of the image height with a small margin
above the head and below the feet.

BODY (same template as Image 1)
{{BODY_ARCHETYPE}}, built from {{SHAPE_LANGUAGE}}. The head is {{HEAD_SHAPE}}. The whole figure is about
{{HEIGHT_IN_HEADS_WORDS}} heads tall. Body landmarks, measured from the top of the head: the chin sits at one head;
{{LANDMARK_WAIST}}; {{LANDMARK_FINGERTIPS}}; {{LANDMARK_GARMENT_HEM}}; {{LANDMARK_KNEES}}; {{LANDMARK_LEGS}}.
The shoulders are about {{SHOULDER_WIDTH_HEADS}} heads wide, {{SHOULDER_SHAPE}}, with {{NECK}}. The torso is
{{TORSO_SHAPE}} that narrows to a waist about {{WAIST_TO_SHOULDER}} of the shoulder width. Each upper arm is
{{UPPER_ARM}}; each forearm is {{FOREARM}}; the hands are {{HANDS}}. {{LEGS_AND_FEET}}. Each limb is drawn with its
outer contour plus at most {{INTERIOR_LINES_PER_LIMB}} short interior lines at the elbow and the knee;
{{TORSO_SURFACE}}.

FACE AND HEAD
{{HAIR_OR_SCALP}}, {{SKIN}}. {{EXPRESSION}} expression: {{BROWS}}; {{EYES}}; {{NOSE}}; {{MOUTH}}. {{EARS}}.
{{JAW_AND_FACIAL_HAIR}}. The face features are {{FEATURE_SIZE_AND_SPACING}}, like in Image 1.

CLOTHES
{{TOP}}. {{BOTTOM}}. {{ACCESSORIES}}. {{SOCKS_AND_SHOES}}. {{SURFACE_MARKS}}.

COLORS
{{COLOR_LIST: each material = lit hex + shadow hex}}.

LINE AND SHADING (same as Image 1)
{{MEDIUM}}. Outline color {{OUTLINE_COLOR_WORDS}} ({{OUTLINE_HEX}}). The outer silhouette has a {{SILHOUETTE_LINE}}
line; interior lines are {{INTERIOR_LINE}}. Each material has exactly {{TONES_PER_MATERIAL}} flat tones: a lit tone and
{{SHADOW_TONES}} with a {{SHADOW_EDGE}} edge; the shadow tone is {{SHADOW_TEMPERATURE}}. {{KEY_LIGHT}}.
{{RIM_LIGHT}}. {{SURFACE_FINISH}}.

BACKGROUND AND EXCLUSIONS
{{BACKGROUND}} ({{BACKGROUND_HEX}}). Single character only. No text, no labels, no logo, no watermark.
```

## De onde vem cada campo
| campo | fonte | exemplo (BRUTO) |
|---|---|---|
| STUDIO_TYPE, REFERENCE_SUBJECT | o original | animation studio; man |
| EXTRA_IMAGE_ROLES | uma linha por imagem a mais ("Image 2 is ... use it only for ...") | — (apagado) |
| VIEW, POSE, POSE_DETAILS | uso do desenho (molde para 3D = frente, pose A) | front; a relaxed A-pose; arms held slightly away... |
| FILL_PERCENT | fixo: 90 | 90 |
| BODY_ARCHETYPE, SHAPE_LANGUAGE | design próprio + estilo medido | a big, heavy strongman; a few large, simple shapes |
| HEIGHT_IN_HEADS_WORDS | **medido** no original (altura ÷ cabeça), por extenso | six and three-quarter |
| LANDMARK_* | **medido** no original, em cabeças a partir do topo; sempre com o nome da parte do corpo | the bottom of the belt sits at about three heads |
| SHOULDER_WIDTH_HEADS, WAIST_TO_SHOULDER | **medido** | two and a quarter; three quarters |
| UPPER_ARM, FOREARM, HANDS, LEGS_AND_FEET | **medido** (grossura em cabeças) + forma | one smooth, heavy rounded shape about half a head thick |
| INTERIOR_LINES_PER_LIMB, TORSO_SURFACE | **contado** no original | two or three |
| HAIR_OR_SCALP, SKIN, EXPRESSION, BROWS, EYES, NOSE, MOUTH, EARS, JAW_AND_FACIAL_HAIR | design próprio, desenhado no jeito do original (tamanho dos olhos e linhas do rosto medidos) | small narrow eyes, each a short dark almond... |
| FEATURE_SIZE_AND_SPACING | **medido** no original | small and close together in the middle of the head |
| TOP, BOTTOM, ACCESSORIES, SOCKS_AND_SHOES, SURFACE_MARKS | design próprio; cada peça com forma, comprimento por marco, borda e acabamento | separate, loose shorts ending at mid-thigh, thin cream trim |
| COLOR_LIST | design próprio; sombra = mesma cor puxada para a cor de sombra medida | Skin #c68a5e with shadow #8f5a45 |
| MEDIUM, OUTLINE_*, SILHOUETTE_LINE, INTERIOR_LINE | **medido** (cor da linha, espessura na silhueta e por dentro) | very dark plum-brown (#45363f); medium-heavy |
| TONES_PER_MATERIAL, SHADOW_*, KEY_LIGHT, RIM_LIGHT, SURFACE_FINISH | **medido** (número de tons, borda, cor da sombra, direção da luz) | two; hard, clean; cooler and slightly violet |
| BACKGROUND, BACKGROUND_HEX | fixo: cinza claro liso | plain flat light grey (#d9d9dc) |

## Regras de preenchimento (resumo de `metodo-prompt-imagem.md`)
1. Número sempre junto de um marco do corpo; nunca solto.
2. Nenhuma palavra de outro estilo ("realistic", "detailed anatomy", "cinematic").
3. Positivo no corpo do texto; negações só nas exclusões do fim.
4. Uma ideia por frase.
5. Antes de gerar, escrever a régua de aceite (faixas para os campos medidos).
6. Forma errada: gerar de novo, não editar.
