# Como o vídeo de referência é feito, e o que precisamos para chegar lá

_21/12/2026. Responde ao usuário:_
> "Eu acho que são imagens geradas por código o do vídeo referência. O que precisamos fazer para chegar no resultao da referência?"

## O que o próprio vídeo mostra (evidência, 1º minuto)
| observação | onde | o que indica |
|---|---|---|
| O mesmo prédio aparece de ângulos diferentes com a geometria idêntica | planos 4, 20, 27, 36 | **cenário modelado em 3D** e renderizado de várias câmeras |
| Câmera avança, e as pessoas da frente se deslocam mais que o fundo (paralaxe) | plano 40 (51,7 s → 52,5 s) | **câmera 3D real**, não uma imagem parada com zoom |
| Personagens com contorno e sombra de dois tons sobre o cenário 3D | quase todos | **personagens 2D (ou 3D com shader de desenho)** compostos sobre o 3D |
| Multidão de milhares de figuras repetidas | planos 12-14 | **multidão instanciada** (cópias geradas pelo software 3D) |
| Quadros de impacto de 1-2 quadros, chicotes (whip pan), linhas de giz que se desenham, névoa, brilho | vários | **composição e edição** (camadas de efeito por cima) |

**Conclusão (inferência, não confirmada pelo canal):** é uma produção de estúdio de animação. A imagem é gerada por
computador, mas cada cenário, personagem e câmera foi construído e animado por artistas: 3D para cenários e câmera,
animação 2D para personagens, composição e edição por cima. Não são imagens soltas geradas por um prompt. Não dá para
saber pelo vídeo quais programas usaram, nem se usaram IA em alguma etapa.

## Personagem e cenário são camadas diferentes (medido em 21/12/2026, por sugestão do usuário)
| plano | contorno escuro: personagem × fundo | nitidez: personagem × fundo |
|---|---|---|
| 40 | 10,9% × 2,6% | 1379 × 242 |
| 47 | 11,4% × 2,4% | 1167 × 20 |
| 4 | 12,6% × 8,5% | 382 × 89 |

Os personagens têm **aparência de desenho 2D com contorno**, nítidos. **Atualização (Estudo C, 21/12/2026, inferido, confiança média):** provavelmente são **modelos 3D com sombreamento de desenho (cel shading)** e não desenhos 2D. Os indícios: giro de corpo inteiro com volumes corretos (plano 3), sombra do rosto que desliza a cada quadro (plano 2) e caminhada de frente em uns, com encurtamento (plano 40). Testes que decidiriam: §9.3 do Estudo C. O cenário é um **render 3D sem contorno**, com névoa e desfoque
de profundidade. As duas camadas são juntadas na composição. Gerar a cena inteira numa imagem só mistura os dois
jeitos de desenhar; por isso os personagens "escorregam" para o estilo do modelo.

## Por que o ChatGPT sozinho não chega lá
- Ele gera **imagens paradas e independentes**: cada uma reinventa o prédio, a luz e o personagem. No original, tudo vem do mesmo modelo 3D.
- Não há **movimento**: câmera, paralaxe, animação do personagem e efeitos são metade da identidade do vídeo.

## Caminhos
| caminho | o que é | fidelidade | custo | quem faz |
|---|---|---|---|---|
| **A. Imagens + animação 2,5D por código** (recomendado agora) | imagens do ChatGPT separadas em camadas (fundo sem personagem + personagem recortado); eu animo por código: câmera com paralaxe, push-in, chicote, impactos, linhas de giz, névoa, brilho, grão, placares, no tempo exato de cada plano | média: ritmo e efeitos fiéis, personagens com pouco movimento | sem créditos (só o ChatGPT do usuário) | usuário gera, eu monto (FFmpeg/Python) |
| B. A + IA de imagem para vídeo nos planos com ação | animar os planos de ação com um modelo de vídeo | média-alta, com risco de inconsistência | **créditos** (usuário pediu para não gastar) | eu, com aprovação de custo |
| C. Pipeline de estúdio | cenário 3D (ex.: Blender com shader de desenho), personagens 2D animados (ex.: Moho, Toon Boom, Grease Pencil), composição | a mais alta | semanas de trabalho de artista | artista; código ajuda só em partes (câmera, cenário, render) |

## Para o caminho A funcionar
1. Os prompts precisam pedir **fundo e personagem separados** (o fundo sem gente; o personagem em fundo liso para recorte).
2. Um **cenário-mestre** (o estádio e a academia) é reaproveitado como base em vários planos, imitando o modelo 3D único.
3. Prova antes de escala: montar 3 a 5 planos e comparar com o original (`comparar.py`) antes de gerar os 44.
