# Caso What If — teste do Estudo C

_Anexo de caso. Origem: seção 9 de `../../estudo-C-producao-personagens-cenarios.md` (separado em 21/12/2026 por decisão do usuário: "Separar em anexos"). Os estudos são base geral para qualquer produção; os testes em vídeos reais ficam aqui._

## Teste no caso real: What If, 1º minuto — **aguardando aprovação do usuário**

**Material.** `min1.mp4` (1920x1080, 30 qps, 1.800 quadros, primeiros 60 s do original; H.264 ~9,3 Mbit/s).
Planos: `producao-visual/desmontagem/what-if-1000-pound-weights-min1/planos.csv` (48 planos conferidos por
humano). Fichas visuais: `.../fichas-visuais/`. Medições feitas em 21/12/2026 com Python, NumPy, OpenCV 5.1
e FFmpeg, em quadros reduzidos para 960x540 em tons de cinza (exceto largura de linha, em 1920x1080).
Evidências em `producao-visual/referencias/estudos/evidencias/C/`. Tempos em segundos; quadro *n* = *n*/30 s.

### 9.1 Cadência da câmera e do mestre
- **Medido.** Diferença entre quadros vizinhos do quadro inteiro, por plano: dos 41 planos com 3 quadros ou
  mais (os 7 planos de 1 a 3 quadros ficaram de fora), 38 não têm nenhum par de quadros idênticos (fração de pixels com diferença > 10 abaixo de 0,3%). Pares
  idênticos só em pausas reais: plano 11 (3 pares), plano 25 (8 pares, 26,17–26,43 s), plano 38 (9 pares).
- **Inferido.** Não há padrão de duplicação de conversão 24→30 (que daria 1 duplicado a cada 5 quadros). O
  mestre foi produzido a 30 qps, ou a uma taxa maior reduzida; câmera e composição rodam em uns.

### 9.2 Cadência dos personagens (método calibrado)
**Método.** Para cada personagem: uma caixa inicial; a cada par de quadros, localiza-se a caixa no quadro
seguinte (correlação de modelo), estima-se uma transformação afim (ECC do OpenCV) usando só os pixels de
contorno (pixels escuros < 80, dilatados 5x5), desfaz-se essa transformação e mede-se a diferença residual
média nesses pixels. Uma pose repetida, apenas deslocada pela câmera, dá resíduo baixo; uma pose nova dá
resíduo alto. A **razão de periodicidade** r2 (ou r3) é a média da fase mais alta dividida pela média das
outras fases, para período 2 (ou 3).

**Calibração (medido).** Quatro clipes sintéticos feitos de quadros reais do plano 40, com zoom de 0,3% e
deslocamento de 0,8 px por quadro e recodificados em H.264 9 Mbit/s: pose fixa, em uns, em dois, em três.

| Controle | r2 | r3 |
|---|---|---|
| pose fixa | 1,06–1,13 | 1,11–1,14 |
| em uns | 1,04–1,05 | 1,01–1,05 |
| em dois | **2,28–3,36** | 1,11–1,13 |
| em três | 1,02–1,04 | **2,53–3,93** |

Limiar proposto: r ≥ 1,8 indica cadência em degraus daquele período; r ≤ 1,2 indica ausência de degraus
regulares. A pose fixa e os uns têm a mesma razão: a distinção entre eles é feita pelo nível do resíduo
(controle pose fixa: 4–14) e pela conferência visual.

**Resultados (medido, exceto onde indicado).**
| Plano e intervalo | Personagem | Pares | r2 | r3 | Leitura | Poses novas por segundo |
|---|---|---|---|---|---|---|
| 2 · 2,10–3,03 s | forte, rosto | 27 | 1,12 | 1,03 | uns | ~30 |
| 3 · 3,10–5,30 s | arremessador | 65 | **2,53** | 1,05 | **em dois**; série alterna 11/5, 13/6, 20/6 | **~15** |
| 7 · 6,57–8,70 s | forte | 35 | 1,07 | 1,04 | uns | ~30 |
| 7 · 6,57–8,70 s | MARU | 63 | 1,03 | 1,04 | uns | ~30 |
| 27 · 30,13–34,07 s | MARU (pequeno, ao fundo) | 117 | 1,04 | 1,03 | uns | ~30 |
| 29 · 35,43–39,87 s | MARU | 132 | 1,18 | 1,01 | uns (r2 levemente alto; mistura não descartada) | ~30 |
| 33 · 42,23–42,77 s | MARU | 15 | 1,08 | 1,16 | uns (série curta, confiança baixa) | — |
| 39 · 49,80–51,63 s | duas torcedoras | 28 e 54 | 1,04–1,05 | 1,07–1,38 | uns (r3 1,38 em série curta) | ~30 |
| 40 · 51,70–53,57 s | 4 atletas caminhando | 55 cada | 1,00–1,12 | 1,01–1,10 | **uns** | ~30 |
| 41 · 53,63–53,90 s | pernas | 7 | 1,09 | 1,07 | **indeterminado** (série curta) | — |
| 45 · 55,03–55,83 s | corredores na largada | 23 | 1,07 | 1,06 | uns | ~30 |
| 47 · 57,17–59,60 s | juiz com bandeira | 72 | 1,03 | 1,07 | uns nos gestos; entre gestos o resíduo cai para 3–7, no nível do controle "pose fixa" | gestos ~30; quase-pausas |

- **Observado (conferência visual).** Plano 3, quadros 130–137 (4,33–4,57 s): pares de quadros com a mesma
  pose (4,33=4,37; 4,40=4,43; 4,47=4,50; 4,53=4,57) enquanto a torcida ao fundo muda a cada quadro
  (`C01_plano03_em_dois_quadro_a_quadro.jpg`). Plano 40, quadros 1570–1576 (52,33–52,53 s): joelhos e
  bermuda mudam a cada quadro (`C11_plano40_pernas_quadro_a_quadro.jpg`).
- **Medido.** Camada de efeito em dois: no plano 11 (quadros 420–470, 14,0–15,67 s), o desenho de giz do
  atleta (região x 593–871, y 122–381 em 960x540) só muda nos pares ímpares: diferença média 3,39 nos ímpares
  contra 0,80 nos pares (`C12_plano11_giz_em_dois.jpg`).
- **Inferido.** A cadência é **mista por personagem e por camada**: a maior parte da atuação em uns; uma ação
  de corpo inteiro (o giro do arremessador) em dois; o efeito de giz em dois; câmera em uns. Isso combina com
  a prática de cadência variável descrita para Spider-Verse (fontes secundárias, §13).
- **Poses únicas por segundo (medido):** ~30 nos planos em uns,
  ~15 no plano 3. Não há plano medido em três.

**Decisão do usuário sobre cadência (21/12/2026):** não há número fixo. A cadência varia com o personagem, a ação e a
intensidade, para mais ou para menos. Se o resultado ficar ruim, use o padrão medido na referência (no What If, 30 poses
por segundo na maior parte dos personagens).

### 9.3 2D com rig, 3D com cel shading ou quadro a quadro?
| Indício | Onde | Rótulo | Favorece |
|---|---|---|---|
| Giro de corpo inteiro com a fivela do cinto passando para a lateral e voltando, volumes estáveis, anilhas que passam de círculo a elipse e a cilindro visto de lado com perspectiva correta | plano 3, 3,17–5,17 s (`C02`) | observado | 3D (ou 2D de altíssimo nível) |
| A fronteira de sombra do rosto desliza um pouco a cada quadro, acompanhando nariz, sobrancelha e bochecha | plano 2, 2,47–2,70 s (`C03`) | observado; cadência em uns medida | 3D com cel shading (sombra calculada por luz); em 2D exigiria redesenhar a sombra 30 vezes por segundo |
| Caminhada de frente para a câmera, em uns, com encurtamento das pernas e as linhas internas do joelho deslizando com a superfície | plano 40 (`C04`, `C11`) | observado e medido | 3D; difícil em rig recortado |
| Nenhuma troca súbita de parte (estalo de substituição) nem junta circular de pivô nos planos examinados | planos 2, 3, 7, 40, 47 | observado (amostra) | contra 2D recortado |
| Linha de contorno: mediana ~2 px com o personagem a ~364 px de altura (51,13 s) e ~4 px a ~900 px (53,53 s) | planos 39–40 (`C08`) | medido; precisão estimada ±1 px, **não calibrada** (sem teste com traços de largura conhecida; ver Estudo C §15) | linha cresce **menos** que o tamanho (2,5x de tamanho, ~2x de linha): compatível com contorno 3D com espessura limitada ou pós-processo ajustado à distância; **não decide** |
| Personagens distantes recebem névoa (pixel mais escuro da linha 38 e percentil 2 = 91 a distância, contra 0 e 15 de perto) e entram e saem de foco numa troca de foco | plano 39, 49,80–51,63 s (`C06`, `C08`) | medido e observado | personagens posicionados em profundidade na cena 3D (modelo 3D ou cartão 2D em 3D) |
| Grama na frente dos pés e manchas de sombra de contato sob cada pé | plano 39 (`C09`) | observado | integração em profundidade |
| Multidão grande e variada com o mesmo acabamento | planos 12–14, 39 | observado | 3D com instâncias (ou cartões) |
| Linhas internas de rugas e músculos que acompanham a forma | planos 2, 40 | observado | linhas na textura de modelo 3D, ou desenho |

**Conclusão (inferido, confiança média).** A hipótese mais provável é **personagens em 3D com cel shading
(sombra em 2 tons com fronteira nítida e contorno escuro), animados com cadência mista (maioria em uns, ações
de corpo em dois), compostos dentro de cenários 3D renderizados sem contorno**. Hipóteses concorrentes:
2D quadro a quadro de alto nível (confiança baixa a média: possível, mas o volume de poses em uns com
perspectiva exata seria muito caro); 2D recortado com rig (confiança baixa: nenhum sinal de partes rígidas ou
substituições); cartões 2D em espaço 3D para figurantes (possível em parte da multidão).

**Correção proposta a documentos anteriores (não editados aqui).** `como-o-original-e-feito.md` e
`diagnostico-recriacao-21-12.md` dizem que os personagens "são desenhos 2D com contorno". A medição daquele
dia (mais contorno e mais nitidez no personagem que no fundo) é correta, mas não distingue desenho 2D de
modelo 3D com cel shading. O texto deveria dizer "personagens **com aparência** 2D (contorno e sombra em
faixas), provavelmente 3D com cel shading". A decisão do usuário ("construir uma vez e animar") vale para as
duas hipóteses.

**O que distinguiria as hipóteses restantes (proposto).**
1. Marcar os mesmos pontos do corpo (topo da cabeça, queixo, ombros, cintura, pés) no mesmo personagem (o forte
   aparece nos planos 2, 3, 7, 8, 40) em ângulos diferentes e procurar uma única câmera que explique todos os pontos
   de cada vista. *Corrigido em 21/12/2026:* a versão anterior dizia que "um modelo 3D mantém as razões exatas em
   perspectiva", o que está errado: a perspectiva muda as razões medidas na tela (exemplo calculado no Estudo C §15,
   razão de 2 para 2,25 só com a câmera avançando). O que o 3D mantém é a coerência com uma câmera; desenhos com guias
   também podem ser coerentes.
2. Procurar artefatos típicos de 3D: mão atravessando corpo, contorno que falha em interseções, sombra com
   "dentes" na fronteira.
3. Assistir aos 14 minutos completos procurando giros lentos de cabeça (o 2D tende a trocar de desenho em
   ângulos-chave; o 3D gira continuamente).
4. Procurar créditos do estúdio e vagas de emprego do canal (programas exigidos) — fonte externa.

### 9.4 Cenário
**Método da paralaxe.** Pontos de canto rastreados quadro a quadro (Lucas-Kanade com verificação de ida e volta
< 0,3 px), do primeiro ao último quadro do intervalo, nas áreas sem personagem. Ajusta-se uma homografia (a
transformação que leva uma imagem plana para outra). Resíduo baixo em toda a imagem = fundo plano **ou** câmera
que só gira ou faz zoom sem se deslocar (corrigido em 21/12/2026; ver Estudo C §7.1 e o tutorial de homografia do
OpenCV). Resíduo que cresce numa faixa de profundidade = paralaxe real (cena 3D ou multiplano com câmera se deslocando).
As leituras de paralaxe abaixo continuam válidas; o plano 36 ("não decide") fica ainda mais aberto.
**Controle sintético:** um quadro parado com zoom de 0,4% e deslocamento de 1 px por quadro: 92,5% dos pontos
na homografia, resíduo mediano 0,44 px, percentil 90 = 0,90 px (medido).

| Plano e intervalo | Pontos | Na homografia | Resíduo mediano por faixa (topo / meio / baixo), px em 960x540 | Leitura |
|---|---|---|---|---|
| 27 · 30,17–32,17 s | 681 | 64,6% | 0,25 / 1,26 / **4,78** | paralaxe forte no chão próximo: câmera 3D em movimento |
| 47 · 57,20–59,53 s (fundo) | 86 | 76,7% | 0,55 / 0,31 / **8,28** | paralaxe no chão próximo |
| 20 · 22,60–22,97 s | 310 | 38,1% | 0,69 / 1,29 / **3,32** | paralaxe |
| 4 · 5,37–6,33 s | 298 | 65,4% | 0,62 / 0,80 / — (p90 2,75) | paralaxe moderada |
| 36 · 44,33–45,67 s | 291 | 82,5% | 0,36 / 0,37 / 0,41 | fachada quase plana: a homografia explica; **não decide** |
| 7, 14, 26, 40 | 8–42 | — | — | poucos pontos (borrão, céu, grama desfocada): **indeterminado** por este método |

- **Medido.** Paralaxe nos planos 4, 20, 27 e 47, acima do controle plano. **Inferido:** cenário 3D com câmera 3D.
- **Observado.** O mesmo prédio de tijolos, com a mesma cúpula, o mesmo placar amarelo e as mesmas janelas,
  aparece de quatro pontos de vista (planos 4, 20, 27, 36; `C07`). **Inferido:** um único modelo 3D.
- **Observado.** Reflexos do prédio e das bandeiras nas poças da pista (plano 27; plano 45), névoa que clareia o
  fundo, desfoque de fundo atrás dos atletas (plano 40; nitidez do personagem 1379 contra 242 do fundo,
  medida de 21/12 em `como-o-original-e-feito.md`), multidão de milhares de figuras (planos 12–14).
- **Observado.** Em planos próximos (36, 37), o cenário tem linhas finas escuras nos detalhes da fachada; nos
  planos abertos, quase não tem. Densidade de contorno medida antes: personagem 10,9–12,6% contra fundo
  2,4–8,5%. **Inferido:** o cenário tem pouca linha, talvez só em texturas; o contorno forte é exclusivo dos
  personagens.

### 9.5 Composição e integração
| Técnica | Presente? | Onde | Rótulo |
|---|---|---|---|
| Sombra de contato (mancha elíptica suave sob os pés) | sim | plano 39, 49,83 s (`C09`) | observado |
| Sombra projetada no chão | sim | plano 41, 53,63 s: sombra suave na grama, separada do personagem no ar (`C09`) | observado |
| Oclusão pelo cenário | sim | plano 39: folhas de grama na frente dos sapatos | observado |
| Halo claro fora do contorno (contraluz) | sim | plano 4, 5,50 s: faixa creme ao redor de MARU contra o sol (`C10`) | observado |
| Recorte de luz interno | sim | plano 40: filetes claros nas bordas dos braços e pernas | observado |
| Névoa no personagem por distância | sim | plano 39: contraste da linha cai com a distância (pixel mais escuro 38 contra 0) | medido |
| Profundidade de campo no personagem | sim | plano 39: troca de foco da torcida para os atletas | observado |
| Cor da linha | escura, pouco saturada, tingida pela cena | 47 planos com linha detectada: luminosidade mediana 27% (15–37%), saturação mediana 16%, matiz mediano ~258° (azul-violeta); nos planos de pôr do sol (37–48) a linha fica avermelhada (#6f3637, #603a36) | medido (a medida mistura linhas do cenário; conferência humana pendente) |
| Grão | **indeterminado** | a compressão do arquivo encobre grão fino | — |
| Linhas de velocidade e impacto desenhadas | sim | planos 1, 5–7, 21 (folha de contato) | observado |

### 9.6 Quais caminhos poderiam reproduzir este visual
| Caminho | Como faria cada camada | Fidelidade esperada | Custo e quem | O que dá para fazer por código aqui |
|---|---|---|---|---|
| **A. 3D completo no Blender** | personagens modelados e rigados, material de cel shading (2 tons) + contorno (casco invertido ou Line Art); cenário 3D sem contorno, luz suave, névoa, desfoque; câmera 3D; animação em uns e dois por plano | **alta** (é o caminho mais próximo da hipótese principal) | modelagem e rig de personagem = artista 3D (semanas); cenário e câmera = médio | **sim em parte:** instalar Blender headless, gerar cenário simples (pista, prédio de blocos), câmeras, materiais de cel shading, contorno e render na CPU (lento); modelar personagens com apelo **não** (precisa de artista ou de modelos prontos licenciados) |
| **B. Híbrido: personagens 2D rigados sobre cenário 3D** | personagens desenhados por artista em partes, rig em Moho, Harmony, Spine ou rig SVG por código; cenário 3D no Blender; composição com sombra de contato, névoa, desfoque | média-alta em planos frontais; baixa em giros (plano 3) e caminhadas para a câmera (plano 40) | artista 2D para desenhar partes e ângulos; rig e composição podem ser por código | **sim:** rig SVG por código, câmera e composição (Python, FFmpeg, Remotion), cenário 3D headless; **não:** desenhar as partes |
| **C. 2D quadro a quadro + cenário 3D** | animador desenha cada pose (TVPaint, OpenToonz, Harmony) | alta no visual; alto custo | animador por segundo de tela | só composição e cenário |
| **D. 3D com texturas pintadas** (estilo Arcane) | modelo 3D + pintura de luz na textura | média: o original parece ter sombra calculada, não pintada | alto | parcial |
| **E. IA de imagem para vídeo** | gerar planos a partir de quadros | baixa para personagens recorrentes (falhou no caso real; Estudo F) | créditos | não (usuário pediu para não gastar créditos) |

**Proposta (aguarda o usuário).** Para recriar no padrão do original, A ou B. A é o mais fiel; B é o mais
viável sem artista 3D, se o usuário (ou um artista) fornecer as partes desenhadas dos personagens. Em ambos,
o cenário 3D, a câmera, a cadência e a composição podem ser feitos por código aqui; o desenho ou a modelagem
dos personagens precisa de um artista ou de ativos prontos.

---

## Contexto do caso (tirado da introdução do estudo)
A recriação do vídeo What If falhou porque os personagens foram gerados como imagens paradas de IA. Decisão do usuário
(21/12/2026): personagens **não** são gerados como imagens; são construídos uma vez e animados.
