<!-- Estudo C da série de estudos por divisão da skill. Criado em 21/12/2026. PROPOSTA: aguardando aprovação do usuário. -->
# Estudo C · Produção de personagens e cenários: construir, articular, animar e compor
**Versão 0.1 (proposta) · 21/12/2026 · complementa a Bíblia de produção audiovisual 1.0 sem repeti-la**

Use este estudo para três tarefas: descobrir **como** os personagens e os cenários de uma referência foram
construídos e animados; escolher um caminho de produção para recriar ou criar um vídeo; e revisar se o
personagem "cola" no cenário. Ele não diz qual técnica é a melhor. Para cada opção, diz o que é, como
reconhecê-la num vídeo pronto, que efeito produz, em que estilo, público e orçamento funciona e onde atrapalha.
O que é bom num estilo não é necessariamente bom em outro.

**Por que este estudo existe.** A recriação do vídeo What If falhou porque os personagens foram gerados como
imagens paradas de IA. A decisão do usuário (21/12/2026): personagens **não** são gerados como imagens; são
**construídos uma vez e animados**. Este estudo ensina como se constrói, articula (rig), anima e compõe um
personagem e um cenário, em todos os estilos.

**Rótulos de evidência** (os mesmos da Bíblia): **observado** (visível no material), **medido** (calculado, com
o método indicado), **inferido** (hipótese explicada), **indeterminado** (faltam dados), **proposto** (decisão
ainda não testada). Afirmações sobre livros e ferramentas trazem a situação da fonte: **conferido em
21/12/2026** ou **não conferido** (veio de memória e não foi aberto nesta sessão). Lista completa na §13.

**Jargão traduzido na primeira vez em que aparece.** Rig = esqueleto de controle que move as partes de um
personagem. Cel shading ou toon shading = sombreamento em faixas chapadas, imitando desenho. Composição
(compositing) = juntar camadas numa imagem final. Hold = quadro ou pose mantida por vários quadros.

---

## 1. Escopo

### O que o estudo cobre
| Bloco | Conteúdo |
|---|---|
| Caminhos de produção | 2D quadro a quadro; 2D recortado (cut-out) com rig; motion comic; 3D com cel shading; híbridos 2D/3D; stop-motion e suas imitações digitais; rotoscopia; live-action com animação; caminhos assistidos por IA |
| Construção do personagem | folha de modelo, turnaround (o personagem visto de vários ângulos), folha de expressões, color key (estudo de cor por cena), sistema de proporção, linguagem de forma, sistema de linha, sistema de sombra, manter "no modelo" |
| Rig e animação | substituição de desenhos, ossos com FK e IK, deformadores, malha com pesos, cadência (uns, dois, três, mista), animação limitada, holds, smears, os 12 princípios, ciclos de caminhada, sincronia labial, movimento secundário, câmera 2,5D, taxa de quadros |
| Cenários | pintado em 2D, render 3D, matte painting, fotomontagem, procedural, gerado; luz e atmosfera; consistência entre planos |
| Composição e integração | sombra de contato, light wrap, recorte de luz (rim), névoa por distância, profundidade de campo, correção de cor unificadora, grão, cor da linha, ordem das camadas, oclusão, paralaxe |
| Ferramentas | o que cada uma faz bem, onde limita, e o que dá para automatizar por código neste ambiente |

### Fora do escopo, e por quê
| Fica de fora | Motivo | Onde está |
|---|---|---|
| Direção, encenação, composição de quadro, câmera como linguagem, luz como linguagem, montagem | já estão nos 30 fundamentos visuais da Bíblia (A01–A30) | Bíblia 1.0, Estudo A |
| Som, voz e trilha | Bíblia, Estudo B (áudio) | Bíblia 1.0 |
| Roteiro e texto na tela | estudo próprio | `estudo-D-roteiro-texto.md` |
| Conferência de identidade e portão de entrega | estudo próprio | `estudo-E-verificacao-identidade.md` |
| Capacidades e falhas de cada modelo de IA, com datas | estudo próprio; aqui só o que importa para construir personagem e cenário | `estudo-F-limites-ferramentas-ia.md` |
| Tutorial de cada programa (menus, atalhos) | muda a cada versão; a documentação oficial é a fonte | links na §13 |
| Escultura 3D avançada, simulação de tecido e cabelo, captura de movimento em detalhe | profundidade de especialista; citados apenas como opções | lacuna registrada na §12 |
| Direitos e licenças de uso de personagens de terceiros | jurídico, não técnico | — |

### Para que vídeos vale
Qualquer vídeo com personagem ou cenário construído: animação 2D e 3D, explicativos, vídeos de curiosidade
(como o What If), infantis, publicidade, motion graphics com personagem, vídeos híbridos com gente filmada.
Para vídeo só com pessoas filmadas, valem apenas as partes de cenário, integração e rotoscopia.

---

## 2. Relação com a Bíblia (para não duplicar)

| Fundamento da Bíblia | O que a Bíblia já pede | O que este estudo acrescenta |
|---|---|---|
| A05 Atuação e linguagem corporal | observar olhar, postura, reação | como a atuação é **produzida**: poses-chave, rig, expressões, sincronia labial |
| A12 Profundidade e paralaxe | observar velocidades relativas | **teste de paralaxe medido** e como se constrói cada camada (multiplano, 3D) |
| A16–A18 Luz, contraste, cor | observar fontes e paleta | como a luz é **aplicada** ao personagem (faixas de sombra, normais editadas, sombra pintada) |
| A20 Figurino e identidade | conferir silhueta, proporções | **folhas de modelo**, turnaround, sistema de proporção, "no modelo" |
| A22–A24 Peso, ritmo interno, cadência | analisar apoio, arcos, cadência | **parâmetros de cadência** (uns, dois, três, mista) com método de medição calibrado |
| A27 Efeitos e composição digital | conferir contato, sombra, bordas | **catálogo de técnicas de integração** com sinais de reconhecimento |
| A28 Acabamento | comparar cor, nitidez, grão | ordem de camadas e cor de linha como escolhas de estilo |

---

## 3. O que permanece em qualquer estilo

| Critério permanente | O que pode variar | Como conferir |
|---|---|---|
| O personagem é reconhecível em todos os planos | grau de estilização, detalhe, ângulo | ponha lado a lado o personagem em 4 planos: a silhueta preenchida de preto ainda identifica quem é? |
| O personagem pertence ao mesmo mundo que o cenário | linha, sombra e cor podem ser diferentes entre personagem e cenário, de propósito | o contato com o chão, a direção da luz e a névoa concordam? |
| O movimento tem uma cadência coerente com o estilo | uns, dois, três, mista, pausas | a cadência muda só onde há motivo (impacto, ênfase, personagem diferente)? |
| O cenário é o mesmo lugar de plano para plano | pintado, 3D, fotográfico | o mesmo prédio, árvore ou placa mantém forma e posição relativa? |
| Construir uma vez, reutilizar muitas | personagem desenhado, rig, modelo 3D, cenário-mestre | a produção tem uma "fonte única" de cada personagem e cenário? |

---

## 4. Os 30 fundamentos de produção de personagens e cenários

Avalie todos. Registre "não se aplica" ou "indeterminado" quando for o caso. Cada um tem a pergunta de análise
e a decisão de criação.

### C-A. Caminho de produção
| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| C01 | Caminho de produção do personagem | Quadro a quadro, recortado com rig, 3D com cel shading, híbrido, stop-motion, rotoscopia, filmado ou gerado? Qual indício decide? (§5.1) |
| C02 | Caminho de produção do cenário | Pintado, render 3D, matte painting, fotomontagem, procedural, miniatura, gerado? (§5.10) |
| C03 | Separação em camadas | Personagem, cenário, efeitos e textos estão em camadas diferentes, com tratamentos diferentes? Quais? |
| C04 | Fonte única e reaproveitamento | O mesmo personagem, objeto ou cenário reaparece idêntico em ângulos diferentes? Há multidões copiadas? |

### C-B. Construção do personagem
| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| C05 | Proporção | Altura em cabeças, tamanho relativo de mãos, pés e olhos, diferença de proporção entre personagens |
| C06 | Linguagem de forma | Formas dominantes (círculo, quadrado, triângulo, blocos, curvas e retas), o que comunicam sobre cada personagem |
| C07 | Silhueta | O personagem é legível só pela silhueta? Pose em linha de ação clara? |
| C08 | Rosto e expressões | Quantos elementos móveis (olhos, pálpebras, sobrancelhas, boca); repertório de expressões; olhos simples ou detalhados |
| C09 | Sistema de linha | Com ou sem contorno; cor; espessura; variação de peso; linhas internas; comportamento com distância (§5.3) |
| C10 | Sistema de sombra e luz | Chapado, 2 ou 3 tons, gradiente, hachura, recorte de luz, sombra pintada, sombra que acompanha a luz (§5.4) |
| C11 | Paleta e color key do personagem | Cores fixas, variação por luz de cena, cor de sombra (escurecida, azulada, complementar) |
| C12 | Textura e materialidade | Liso, papel, pincel, granulado, texturas pintadas, materiais diferenciados (pele, tecido, metal) |
| C13 | Consistência "no modelo" | O personagem mantém proporção, cor e detalhes entre planos e ângulos? Onde deriva? |

### C-C. Rig e animação
| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| C14 | Tipo de rig | Substituição de desenhos, ossos FK ou IK, deformadores, malha com pesos, esqueleto 3D com formas de mistura (blendshapes) (§5.5) |
| C15 | Cadência | Uns, dois, três, mista, variável; por personagem, por camada ou por ação (§5.6) |
| C16 | Pausas e "moving holds" | Pausas totais, pausas com respiração, pausas com câmera em movimento |
| C17 | Recursos de velocidade | Smears (borrão desenhado), múltiplos, linhas de velocidade, borrão de movimento renderizado |
| C18 | Princípios de animação | Comprimir e esticar, antecipação, arcos, sobreposição, entrada e saída lentas etc. (§5.7), e com que intensidade |
| C19 | Locomoção | Caminhada e corrida: número de quadros por passo, altura do quadril, balanço dos braços (§5.8) |
| C20 | Sincronia labial | Conjunto de bocas, cadência da boca, sincronia com a fala (§5.9) |
| C21 | Movimento secundário | Cabelo, roupa, acessórios, respiração, piscadas |
| C22 | Câmera relativa às camadas | Câmera 3D real, multiplano 2,5D, recorte animado sobre imagem parada (§5.11) |

### C-D. Cenário
| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| C23 | Geometria e perspectiva do cenário | Construído em 3D, desenhado em perspectiva, colagem plana? |
| C24 | Luz e atmosfera do cenário | Fonte, hora, névoa, volume de luz, reflexos, chuva |
| C25 | Nível de detalhe por distância | O detalhe cai com a distância? O fundo é mais simples ou mais desfocado? |
| C26 | Consistência do cenário entre planos | Mesmos objetos e posições; cenário-mestre |

### C-E. Composição e integração
| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| C27 | Contato e sombras | Sombra de contato, sombra projetada, oclusão pelo cenário (grama, objetos na frente) |
| C28 | Luz compartilhada | Recorte de luz, light wrap, halo, luz colorida do ambiente sobre o personagem |
| C29 | Profundidade compartilhada | Névoa e desfoque aplicados também ao personagem conforme a distância |
| C30 | Acabamento unificador | Correção de cor única, grão, cor da linha, nitidez relativa entre camadas |

---

## 5. Taxonomia completa de opções

Cada tabela lista opções lado a lado, sem "ideal". Colunas: **como reconhecer** (sinais visíveis), **efeito**,
**funciona em**, **atrapalha em**. Quando útil, também custo e se dá para fazer por código aqui.

### 5.1 Caminhos de produção do personagem
| Opção | Como reconhecer num vídeo pronto | Efeito | Funciona em | Atrapalha em | Custo e equipe |
|---|---|---|---|---|---|
| **2D quadro a quadro** (cada pose desenhada) | formas mudam livremente; linha "ferve" levemente entre desenhos; volumes deformam sem regra; giros de cabeça redesenhados; quase sempre em dois | expressividade máxima, calor do traço | longas e curtas autorais, anime, publicidade de prestígio, efeitos (fogo, água) | prazo curto, muitos personagens, perspectiva complexa repetida | alto; animador experiente por segundo de tela |
| **2D recortado com rig** (partes separadas movidas por ossos ou pivôs) | partes rígidas giram em torno de pivôs; juntas com sobreposição visível; troca súbita de desenho (mão, boca, cabeça) em ângulos-chave; linha com espessura constante; volume não muda ao girar | produção rápida, consistência total, visual "de papel" | séries de TV, explicativos, YouTube, jogos, motion graphics | giros em perspectiva, ação física intensa, estilos orgânicos | médio no rig, baixo por plano |
| **2D recortado com malha deformável** (pele de triângulos dobrada por ossos e pesos) | partes dobram suavemente; o desenho "estica" como borracha; textura e linha esticam junto | movimento mais orgânico sem redesenhar | personagens de jogo, VTubers (Live2D), explicativos com respiração | giros grandes (o desenho estica e denuncia); linhas esticadas ficam com espessura irregular | médio a alto no rig |
| **Motion comic** (ilustrações de quadrinho com poucos movimentos) | imagens paradas, câmera passeando, partes isoladas (olhos, boca) mexendo pouco; paralaxe entre camadas pintadas | leitura de quadrinho, foco na narração | adaptações de HQ, documentário ilustrado, orçamentos baixíssimos | ação contínua, atuação | baixo |
| **3D com cel shading** (modelo 3D renderizado com sombra em faixas e contorno) | volume perfeito em qualquer ângulo; sombra que desliza suavemente sobre o rosto quando a cabeça gira; contorno de espessura uniforme ou ligada à distância; objetos giram com perspectiva exata | consistência total entre ângulos; visual de desenho com câmera 3D | séries e jogos com muitos ângulos e câmera livre (Guilty Gear Xrd, Spider-Verse), YouTube de estúdio | sem ajuste manual de normais e cadência, parece "3D barato"; expressões caricatas difíceis | alto para construir, médio por plano |
| **3D com texturas pintadas à mão** (luz e sombra pintadas na textura) | pinceladas visíveis que acompanham o modelo; sombra que não muda com a luz da cena | aparência de pintura com câmera 3D | Arcane (Fortiche), jogos estilizados | iluminação dinâmica (a sombra pintada contradiz a luz) | alto |
| **3D realista ou semi-realista** | sombras suaves, oclusão ambiente, materiais físicos, borrão de movimento | presença física | publicidade, filme de estúdio, divulgação científica | integração com linguagem de desenho | alto |
| **Híbrido: personagem 2D sobre cenário 3D** | personagem com contorno e sombra em faixas; cenário sem contorno, com luz suave, névoa e desfoque | destaque forte do personagem; profundidade do cenário | séries de TV modernas, YouTube de estúdio, Klaus (cenários pintados com luz volumétrica) | quando contato, luz e névoa não concordam (personagem "colado") | médio a alto |
| **Híbrido: cenário 3D com sombreamento 2D** (o cenário também recebe linha e cel shading) | mesmo contorno e faixas no cenário e no personagem | mundo coeso "todo desenho" | jogos e séries estilizadas | cenários muito detalhados ficam poluídos de linhas | médio |
| **Cartões 2D em espaço 3D** (personagens desenhados aplicados em planos dentro da cena 3D) | personagens planos recebem névoa, desfoque e oclusão da cena; vistos de lado, somem ou achatam; multidões viradas sempre para a câmera | integração de profundidade barata | multidões, figurantes, motion design | câmera que gira em volta do personagem | baixo a médio |
| **Stop-motion real** | marcas de dedo, textura de material, pequenas variações de quadro a quadro, iluminação física, geralmente em dois | tato, artesanal | autoral, publicidade, infantil | prazos curtos, câmera livre | alto, artesanal |
| **Imitação digital de stop-motion** | 3D ou 2D com cadência em dois ou três, texturas de massa, leve tremor de posição | estética artesanal sem set físico | publicidade, jogos | quando o tremor parece erro em vez de material | médio |
| **Rotoscopia** (desenhar sobre filmagem) | movimento humano muito realista com traço desenhado; peso e tempo naturais; às vezes tremor de linha | realismo de movimento com estética gráfica | videoclipes, documentário animado (Waking Life, não conferido) | personagens caricatos; exagero | médio a alto |
| **Live-action com animação** | gente filmada interagindo com personagens desenhados ou 3D; olhares e contatos precisam de marcação | mistura de mundos | publicidade, infantil, explicativo com apresentador | sem rastreamento e sombra, o personagem flutua | alto |
| **Assistido por IA** (imagem para vídeo, ferramentas de consistência) | variações de detalhe entre quadros, mãos e objetos que derretem, texturas "fervendo", linha que muda de espessura sozinha | rapidez em planos isolados | estudo, pré-visualização, planos de fundo, efeitos | personagem recorrente, estilo de estúdio com linha definida, continuidade entre planos (ver Estudo F) | baixo em créditos, alto em retrabalho |

### 5.2 Construção do personagem: documentos e sistemas
| Opção | O que é | Como reconhecer o resultado | Funciona em | Atrapalha ou é desnecessário em |
|---|---|---|---|---|
| Folha de modelo (model sheet) | desenho de referência com proporções, detalhes e notas ("olhos sempre a 1/2 da cabeça") | personagem idêntico entre planos e animadores | qualquer produção com mais de um plano | — (sempre útil) |
| Turnaround (frente, 3/4, perfil, costas) | o mesmo personagem em ângulos fixos, alinhados por linhas horizontais | giros sem mudança de proporção | rig recortado (cada ângulo vira um jogo de partes), modelagem 3D | personagem que só aparece de um ângulo |
| Folha de expressões | repertório de rostos (alegre, bravo, surpreso…) | expressões repetidas com exatidão | séries, rig com substituição de bocas e olhos | atuação muito sutil e única |
| Folha de bocas | conjunto de formas de boca para fala (§5.9) | bocas recorrentes | qualquer personagem que fala | personagem sem boca ou que não fala |
| Color key | estudo de cor do personagem sob a luz de cada cena | a cor do personagem muda com a cena de forma planejada | longas, séries com mudanças de hora e clima | estilo de cor fixa (cartoon chapado) |
| Sistema de proporção em cabeças | altura total dividida em alturas de cabeça (2 a 3 para fofos, 6 a 8 para realistas, 9 ou mais para heróis estilizados; faixas comuns, não regra) | leitura de idade e de gênero do estilo | definir o "tipo" de elenco | misturar sistemas sem motivo cria personagens de mundos diferentes |
| Linguagem de forma | formas base (círculo = amável, quadrado = estável ou forte, triângulo = perigoso ou dinâmico; convenção do design de personagem, não lei) | silhuetas distintas por papel | elencos grandes; público infantil | quando todo personagem é "o mesmo boneco com outra cor" |
| Diferença de estilo entre personagens | protagonista desenhado de outro jeito que o elenco (ex.: cabeça simples sobre corpo detalhado) | o protagonista salta à vista | séries com mascote | quando a diferença parece erro |

### 5.3 Sistema de linha (contorno)
| Opção | Como reconhecer | Efeito | Funciona em | Atrapalha em |
|---|---|---|---|---|
| Sem contorno | formas definidas só por cor e luz | pictórico, suave | pintura, 3D estilizado tipo livro ilustrado | legibilidade em telas pequenas; separação de figura e fundo |
| Contorno preto uniforme | mesma espessura em toda parte | gráfico, infantil, "vetor" | explicativos, infantil, motion graphics | estilos realistas; cenas com luz muito colorida |
| Contorno colorido (cor escura do próprio material, ou linha tingida pela luz) | linha marrom na pele, azul-escura na roupa; muda de cor com a cena | integração com a paleta | longas, séries com cor de cena forte | estética "cartum" chapada |
| Peso variável (mais grosso na sombra, nas pontas e nas sobreposições) | linha engrossa embaixo e nas juntas | volume, peso, desenho à mão | 2D tradicional, quadrinho | rig com escala (a linha engrossa junto com a parte) |
| Contorno externo grosso e linhas internas finas | silhueta forte, detalhes delicados | leitura de silhueta + detalhe | personagens em telas pequenas | — |
| Linhas internas como textura (rugas, dobras pintadas no modelo) | linhas finas que deslizam junto com a superfície 3D | detalhe de desenho em 3D | 3D cel shading (Guilty Gear Xrd usa linhas na textura, não conferido nos detalhes) | câmera muito próxima (a linha pixeliza) |
| Casco invertido (inverted hull: cópia do modelo, inflada, com faces de trás pretas) | contorno que fica mais grosso em partes próximas da câmera; falhas em cantos vivos; espessura controlável por vértice | contorno 3D barato, em tempo real | jogos, séries 3D cel shading | interseções (a linha some onde objetos se cruzam) |
| Contorno por pós-processamento (detecção de bordas de profundidade e normais na imagem) | espessura em pixels constante, independente da distância; linhas em interseções | contorno uniforme e completo | render de vídeo, estilos gráficos | objetos distantes ficam "pretos" de tanta linha; serrilhado |
| Linhas geradas por análise da geometria (Freestyle, Line Art do Blender, Sketch and Toon do Cinema 4D) | linhas vetoriais com estilo (pincel, afinamento nas pontas), tipos separados: contorno, vinco, borda de material, interseção | traço "desenhado" controlável por tipo de aresta | render de série e filme, ilustração técnica | tempo de render; ajuste fino por plano |
| Linha que "ferve" (boil: pequena variação em cada desenho) | contorno tremendo levemente mesmo em pausa | vida, artesanal | quadro a quadro, estilos rabiscados, efeitos de giz | corporativo e infantil muito limpo |

### 5.4 Sistema de sombra e luz no personagem
| Opção | Como reconhecer | Efeito | Funciona em | Atrapalha em |
|---|---|---|---|---|
| Chapado (sem sombra) | uma cor por área | gráfico, leitura rápida | infantil, explicativo, flat design | cenários com luz dramática |
| 2 tons (luz e sombra com borda nítida) | uma faixa de sombra recortada | anime, cel clássico | maioria das séries 2D e 3D cel shading | realismo |
| 3 tons (sombra, meio-tom, luz) ou com brilho especular | faixa extra, brilho em cabelo e metal | mais volume mantendo o desenho | jogos e longas estilizados | prazos curtos em 2D (cada tom é uma camada a pintar) |
| Gradiente suave | transição contínua | volume pictórico | 3D estilizado, ilustração | estética de linha forte |
| Hachura (linhas paralelas) | sombra feita de traços | gravura, quadrinho | estilos editoriais, retrô | telas pequenas (as linhas tremulam na compressão) |
| Recorte de luz (rim light) desenhado | filete claro ao longo da borda do lado da luz de fundo | separa do fundo, contraluz | personagens sobre fundos escuros ou contra o céu | luz frontal (fica sem justificativa) |
| Sombra pintada à mão por desenho | sombra muda de forma entre desenhos, nem sempre coerente | controle artístico | 2D tradicional | giro contínuo (a sombra "pula") |
| Sombra calculada por luz em 3D com normais editadas | a fronteira de sombra desliza suavemente com o giro; formas limpas no rosto | consistência com controle | 3D cel shading de alto nível (técnica descrita no Guilty Gear Xrd, não conferido nos detalhes) | sem edição de normais, a sombra fica suja e "3D" |
| Sombra projetada (de outro objeto sobre o personagem) | forma de sombra que corresponde a um objeto vizinho | integração com o mundo | 3D, composição cuidadosa | quando a forma não bate com o objeto |
| Luz ambiente colorida | o personagem pega a cor do céu ou do pôr do sol | unidade com a cena | cenas com mudança de hora | estilos de cor fixa |

### 5.5 Rig: como as partes se movem
| Opção | O que é | Como reconhecer | Funciona em | Atrapalha em |
|---|---|---|---|---|
| Sem rig (redesenho) | cada pose é um desenho novo | qualquer forma possível | 2D quadro a quadro | volume de produção |
| Pivôs e hierarquia simples | partes giram em torno de um ponto; filho segue o pai | rotações rígidas, juntas circulares | motion graphics, personagens simples | atuação sutil |
| Ossos com FK (cinemática direta: gira-se do ombro para a mão) | arcos naturais de cada articulação | arcos limpos em balanços | gestos, balanços, cauda | mãos e pés presos a um ponto (escorregam) |
| Ossos com IK (cinemática inversa: move-se a mão e o braço se ajusta) | pés grudados no chão, mãos presas a objetos | contatos firmes | caminhadas, apoio, segurar objetos | arcos de balanço (ficam retos) |
| Substituição de desenhos (drawing substitution) | troca do desenho de uma parte num quadro (boca, mão, cabeça em 3/4) | "estalo" de troca num único quadro | rig 2D de série, sincronia labial, giros de cabeça | transição suave entre ângulos |
| Deformadores (curva, envelope, malha) | a parte dobra ao longo de uma curva ou grade | braços em "borracha", torções suaves | Toon Boom Harmony, Moho, After Effects | dobras extremas (linha estica) |
| Malha com pesos (skinning) | vértices seguem vários ossos com pesos | dobra orgânica, respiração | Spine, Live2D, 3D | giros grandes de um desenho plano |
| Deformador de grade com parâmetros (Live2D) | cada parâmetro (ângulo X, Y) guarda formas-chave e o programa interpola | rosto "gira" alguns graus sem redesenho | VTubers, jogos móveis | giros acima de ~30° (não conferido o limite; depende do desenho) |
| Ações e ossos inteligentes (Smart Bones no Moho, formas corretivas) | um osso dispara deformações pré-desenhadas | joelho e cotovelo com forma corrigida | rigs 2D profissionais | rig simples (excesso de trabalho) |
| Esqueleto 3D com formas de mistura (blendshapes) | ossos para o corpo, formas esculpidas para o rosto | expressões contínuas com volume | 3D | estilos caricatos que exigem desenho impossível em 3D |
| Máquinas de estado (Rive) | animações trocadas por regras em tempo real | personagens interativos | apps, jogos, web | vídeo linear (desnecessário) |
| Rig de multidão (agentes ou instâncias) | muitas cópias com variação de cor e tempo | multidões consistentes | estádios, cidades | primeiro plano (repetição fica evidente) |

### 5.6 Cadência e tempo
| Opção | O que é | Como reconhecer (medindo) | Efeito | Funciona em | Atrapalha em |
|---|---|---|---|---|---|
| Em uns (1 pose nova por quadro) | 24 ou 30 poses por segundo | diferença entre quadros vizinhos sempre acima do ruído; sem padrão alternado | suave, fluido | 3D realista, ações rápidas em 2D, câmera rápida | estilo de desenho (pode parecer "3D genérico") |
| Em dois | cada pose dura 2 quadros (12 ou 15 poses/s) | resíduo alto num quadro, baixo no seguinte, alternando | caráter de desenho, ritmo nítido | anime, 2D clássico, 3D estilizado (Spider-Verse) | câmera rápida com personagem em dois (o personagem "trepida" contra o fundo) |
| Em três | cada pose dura 3 quadros (8 a 10 poses/s) | padrão de período 3 | econômico, staccato | anime de TV, movimentos lentos | ações rápidas (fica travado) |
| Mista ou variável | uns para ações rápidas, dois ou três para movimentos lentos; ou cadência por personagem | o período muda dentro do plano ou entre personagens | ênfase por tempo | estúdios que escolhem tempo por ação; Across the Spider-Verse dá cadências diferentes por personagem (fonte secundária) | quando a troca parece acidente |
| Por camada | personagem em dois, câmera e efeitos em uns (ou o contrário) | o fundo muda todo quadro e o personagem só a cada dois | desenho sobre câmera fluida | híbridos 2D/3D | se a câmera arrasta o personagem em dois, ele "vibra" |
| Animação limitada | poucas partes se mexem (boca, olhos), o resto parado | grandes áreas sem mudança por segundos | econômico, estilizado | TV clássica (Hanna-Barbera), explicativos | atuação física |
| Pausa total (hold) | pose congelada | resíduo no nível do ruído por vários quadros | ênfase, leitura | piadas, reações | 3D realista (parece travamento) |
| Pausa com vida (moving hold) | pose quase parada com pequena deriva ou respiração | resíduo baixo mas acima do ruído | mantém vida na pausa | 3D e rig | — |
| Smear (borrão desenhado) e múltiplos | um quadro com o objeto esticado ou repetido | quadro isolado com forma impossível | velocidade em cadência baixa | cartum, ação | realismo |
| Borrão de movimento renderizado | desfoque direcional calculado | rastro suave | 3D realista, câmera | estilo de desenho (amolece a linha) |
| Taxa de quadros do mestre | 24, 25, 30, 60 | quadros duplicados em padrão fixo (ex.: 24 para 30 gera 1 duplicado a cada 5 quadros) | entrega | escolher pela plataforma e pela câmera | converter sem interpolar cria trepidação |

### 5.7 Os 12 princípios (Thomas e Johnston, 1981) como parâmetros, não como regra
| Princípio | Sinal visível | Intensidade varia de… a… | Muito útil em | Contraproducente em |
|---|---|---|---|---|
| Comprimir e esticar | o volume achata no impacto e alonga na velocidade | zero (rígido) a borracha | cartum, objetos elásticos | realismo, personagens "duros" de propósito |
| Antecipação | movimento contrário antes da ação | imperceptível a exagerado | ações que o público precisa ler | surpresa, susto |
| Encenação | pose e posição clara para a ideia | — | sempre | — |
| Direto (straight ahead) × pose a pose | fluido e caótico × controlado | — | fogo, água (direto); atuação (pose a pose) | — |
| Continuidade e sobreposição | partes param depois do corpo (cabelo, roupa) | nenhuma a muita | personagens com cabelo, roupa solta | estilos rígidos, motion graphics secos |
| Entrada e saída lentas | aceleração e frenagem nas poses | linear a muito suave | quase tudo | movimentos mecânicos, impactos secos |
| Arcos | trajetórias curvas | retas a arcos amplos | movimentos orgânicos | robôs, ações mecânicas |
| Ação secundária | gesto de apoio à ação principal | — | atuação | quando compete com a ação principal |
| Tempo (timing) | número de quadros por ação | — | sempre | — |
| Exagero | amplitude além do real | sutil a extremo | comédia, infantil | drama realista |
| Desenho sólido | volume convincente em 3D | — | 2D com giros; base do 3D | estilos planos de propósito (flat) |
| Apelo | personagem interessante de olhar | — | sempre | — |

Fonte: Thomas e Johnston, *The Illusion of Life* (1981); lista conferida em fonte secundária em 21/12/2026, livro não conferido.

### 5.8 Locomoção (caminhada e corrida)
| Parâmetro | Opções | Como reconhecer | Efeito |
|---|---|---|---|
| Quadros por passo | ~8 (corrida), ~12 (caminhada rápida ou "padrão" de desenho), ~16 (relaxada), 20+ (lenta, cansada), a 24 qps (valores de referência de Williams, não conferido) | contar quadros entre dois contatos do mesmo pé | ritmo, humor, peso |
| Posições-chave | contato, abaixamento (down), passagem, elevação (up) | observar o quadril subir e descer | peso e personalidade |
| Altura do quadril | quase fixa × saltitante | linha do quadril em gráfico | leve × pesado ou alegre |
| Braços | opostos às pernas; amplitude; atraso | — | energia |
| Ciclo no lugar × deslocamento real | o personagem anda no lugar e o fundo corre, ou anda no espaço | pés escorregam se a velocidade do fundo não casar | economia × precisão |
| Caminhada de frente para a câmera | escala e perspectiva mudam | difícil em rig recortado; natural em 3D | — |

### 5.9 Sincronia labial
| Conjunto | Nº de bocas | Como reconhecer | Funciona em | Atrapalha em |
|---|---|---|---|---|
| Aberta e fechada | 2 | boca abre e fecha com o volume da voz | animação muito limitada, bonecos simples | primeiro plano com fala |
| Anime clássico (fechada, meia, aberta) | 3 | boca troca sem forma de vogal | anime de TV | dublagem em close |
| Preston Blair (A/I, E, O, U, C/D/G/K/N/R/S/T/Y/Z, F/V, L/Th, M/B/P, W/Q, repouso) | ~10 | bocas de vogal e consoante distintas | animação ocidental clássica e rig 2D | quando a cadência da boca é maior que a do corpo |
| Conjuntos de ferramentas (ex.: Rhubarb Lip Sync, formas A–H e X; não conferido) | 6 a 9 | detecção automática a partir do áudio | rig 2D por código | idiomas não suportados pelo reconhecedor |
| Visemas 3D (formas de mistura por som) | 10 a 15+ | boca contínua | 3D | estilos de desenho com bocas gráficas |
| Sem boca ou boca fixa | 0 | personagem não fala visivelmente | narração em off, mascotes | diálogos |

### 5.10 Cenários
| Opção | Como reconhecer | Efeito | Funciona em | Atrapalha em |
|---|---|---|---|---|
| Pintado em 2D (digital ou guache) | pinceladas, perspectiva desenhada, um ângulo por pintura | autoral, atmosférico | 2D clássico, Klaus, anime | muitos ângulos do mesmo lugar (cada um é uma pintura) |
| Render 3D sem contorno, luz suave | perspectiva exata, mesmo lugar de vários ângulos, paralaxe real, névoa, reflexos | consistência e câmera livre | híbridos, YouTube de estúdio, séries | se a luz "3D" contrasta demais com personagem desenhado |
| Render 3D com cel shading e contorno | o cenário tem a mesma linguagem do personagem | mundo coeso de desenho | jogos e séries estilizadas | excesso de linha em cenas detalhadas |
| Matte painting (pintura sobre base 3D ou foto) | detalhe pintado em fundos distantes; câmera limitada | grandiosidade com custo controlado | panoramas, céus | câmera que gira muito |
| Projeção de pintura em geometria simples (camera mapping) | pintura com paralaxe leve | 2,5D convincente | travelling curto | órbita grande (a pintura estica) |
| Fotomontagem (photobash) | texturas fotográficas, às vezes pintadas por cima | realismo rápido | concept art, fundos | coerência de luz entre fotos |
| Procedural (gerado por regras: árvores, cidades, multidões) | repetição com variação; padrões sistemáticos | escala | estádios, cidades, florestas | primeiro plano (repetição visível) |
| Miniatura física ou cenário real fotografado | textura material, luz física | tato | stop-motion, híbridos | mudanças rápidas |
| Gerado por IA | detalhes que mudam entre planos; perspectiva inconsistente | rapidez | pré-visualização, fundos distantes únicos | mesmo lugar em vários planos |
| Multiplano (camadas pintadas em profundidades) | camadas planas deslizando em velocidades diferentes; sem mudança de perspectiva interna | profundidade clássica | 2D, motion comic | travelling longo e giro |

### 5.11 Composição e integração
| Técnica | Como reconhecer | Efeito | Funciona em | Atrapalha em |
|---|---|---|---|---|
| Sombra de contato (mancha escura sob os pés) | elipse escura e suave sob o apoio | aterra o personagem | qualquer híbrido | se a mancha não acompanha o pé |
| Sombra projetada (forma do personagem no chão) | silhueta alongada na direção oposta à luz | luz coerente | cenas com sol forte | luz difusa (fica falsa) |
| Oclusão pelo cenário | grama, objetos ou multidão na frente do personagem | personagem "dentro" do lugar | híbridos, 2D sobre 3D | — |
| Light wrap (a luz do fundo "invade" a borda do personagem) | borda clara e borrada do lado da luz | integração em contraluz | contraluz, céu claro | estilos de linha dura |
| Halo ou brilho fora do contorno | faixa clara ao redor da silhueta | destaque, magia, contraluz | personagem principal, momentos especiais | uso constante (cansa) |
| Recorte de luz interno (rim) | filete claro dentro da linha | volume, separação | qualquer | luz frontal |
| Névoa por distância aplicada ao personagem | personagem distante mais claro e com menos contraste, linha clareada | mesma atmosfera | cenas com profundidade | personagem principal distante que precisa ser lido |
| Profundidade de campo compartilhada | personagem fora de foco quando está fora do plano focal | câmera "física" | híbridos, cinematográfico | estilos gráficos planos |
| Correção de cor unificadora | personagem e fundo puxados para a mesma tonalidade | unidade | qualquer | quando apaga a identidade de cor do personagem |
| Cor da linha ligada à cena | contorno tingido pela luz da cena (azulado de dia, avermelhado no pôr do sol) | integração | longas, séries | cartum de cor fixa |
| Grão e textura de tela | ruído uniforme sobre todas as camadas | unidade, "filme" | longas, retrô | compressão de plataforma (grão vira blocos) |
| Nitidez relativa | personagem mais nítido que o fundo | hierarquia | híbridos | quando a diferença é tão grande que parece colagem |
| Ordem das camadas | fundo, chão, sombra, personagem, oclusores, efeitos, textos | — | sempre | — |

### 5.12 Ferramentas (o que cada uma faz bem; nenhuma é "a melhor")
| Ferramenta | Bom para | Limites | Pode rodar aqui (Linux, sem GPU, por código)? |
|---|---|---|---|
| Toon Boom Harmony | 2D quadro a quadro e recortado com deformadores, substituição de desenhos; padrão de séries de TV | licença paga; curva de aprendizado; deformadores de curva e envelope só na versão Premium (conferido em resultado de busca) | não |
| Moho | rig 2D com ossos, Smart Bones, malhas vetoriais; produção rápida | estética vetorial; scripts em Lua | não (só Windows e macOS) |
| Adobe Animate | quadro a quadro vetorial e símbolos; web | rig limitado | não |
| After Effects (+ Duik, + ferramenta Puppet) | composição, motion graphics, rig de recortes com Duik, deformação por pinos | não é animação quadro a quadro; render lento | não |
| Spine | rig 2D com malhas e pesos para jogos; exporta para motores | foco em jogos; vídeo é exportação | não (editor); runtimes sim |
| Live2D Cubism | rosto e corpo "giram" com deformadores de grade e parâmetros | giros grandes, corpo inteiro em ação | não (editor) |
| Rive | animação interativa com ossos e máquinas de estado | vídeo linear não é o foco | runtime sim; editor não |
| Blender (Grease Pencil, Line Art, Freestyle, toon shading em EEVEE ou Cycles) | 3D cel shading, 2D dentro do 3D, contorno por análise de geometria, cenários 3D, câmera, render | aprender; render de qualidade pede GPU para ser rápido | **sim, em modo sem interface (headless) e por Python**, com render lento na CPU (não instalado hoje) |
| Cinema 4D (Sketch and Toon) | linhas e cel shading sobre 3D, motion design | licença paga | não |
| Unreal / Unity com toon shading | render em tempo real, iteração rápida de câmera e luz | sem GPU é inviável | não |
| Krita, TVPaint, OpenToonz | pintura e animação 2D quadro a quadro; OpenToonz é livre e usado em anime | trabalho de artista | parcialmente (OpenToonz e Krita rodam em Linux; uso por script limitado) |
| Python + SVG (bonecos vetoriais), Cairo, Skia | rig 2D recortado gerado por código: partes SVG com pivôs, ossos simples, cadência controlada | não desenha; precisa das partes desenhadas | **sim** |
| Remotion (React) e FFmpeg | montagem, camadas, câmera 2,5D, efeitos, texto, render por código | não cria personagens | **sim** |
| Imagem para vídeo com IA | planos isolados, efeitos | consistência do personagem (Estudo F) | não aqui (serviços pagos; o usuário pediu para não gastar créditos) |

---

## 6. Visões divergentes e limites do conhecimento

| Tema | Posição A | Posição B | Como este estudo trata |
|---|---|---|---|
| 3D "fingindo" 2D | é a forma mais eficiente de ter desenho com câmera livre (Guilty Gear Xrd, Spider-Verse) | perde a liberdade de deformação e o calor do traço; parece "3D tentando" se mal ajustado | as duas são opções; o reconhecimento depende de sinais (§5.1) |
| Cadência em dois no 3D | dá caráter de desenho e ritmo | causa trepidação contra câmera fluida e complica cabelo e tecido (relatos de Imageworks em fontes secundárias) | é parâmetro por plano e por camada |
| Os 12 princípios | base universal da animação | foram formulados para o estilo Disney; anime, animação limitada e motion design quebram vários de propósito | tratados como parâmetros com intensidade, não regras |
| Sincronia labial detalhada | mais bocas = mais crível | bocas demais em cadência alta parecem "mastigar"; anime usa 3 | escolher pelo plano (close ou distante) e pela cadência do corpo |
| Linhas em cenários | unificam o mundo | poluem e competem com o personagem | escolha de hierarquia |
| IA para personagens | acelera | não mantém identidade nem construção; falhou no caso real | uso só em partes sem continuidade (Estudo F) |

**O que a imagem pronta não revela.** O programa usado; se um personagem é 3D com cel shading ou 2D muito bem
desenhado, em muitos planos isolados; a taxa de quadros da animação antes da conversão para a entrega; se uma
sombra foi pintada ou calculada; se houve IA em alguma etapa. Esses itens só se tornam **inferidos** com
vários indícios convergentes; nunca **observados**.

**Limites dos métodos deste estudo.** O resíduo com compensação de movimento (§9.2) separa pose nova de pose
repetida, mas perde precisão em séries curtas (menos de ~20 pares), em objetos pequenos e quando partes do
cenário entram na região medida. O teste de paralaxe só vale com pontos rastreáveis no fundo; superfícies
lisas (céu, grama desfocada) dão poucos pontos. A largura de linha medida tem precisão de ±1 pixel.

---

## 7. Método passo a passo

### 7.1 Ao analisar uma referência
1. **Separe as camadas.** Em 3 a 5 quadros de planos diferentes, marque o que é personagem, cenário, efeito e
   texto. Compare contorno, sombra e nitidez de cada camada (ficha visual existente: `ferramentas/ficha_visual.py`).
2. **Meça a cadência da câmera.** Diferença entre quadros vizinhos do quadro inteiro. Pares idênticos em
   padrão fixo indicam conversão de taxa de quadros; ausência indica mestre nativo na taxa de entrega.
3. **Meça a cadência de cada personagem**, com compensação do movimento de câmera (§9.2). Rode o controle
   sintético (pausa, uns, dois, três) antes de interpretar. Registre a razão de periodicidade e confira
   visualmente 6 a 8 quadros seguidos.
4. **Procure os indícios decisivos de construção** (§9.3): giros de corpo e cabeça, troca de partes,
   sombra que desliza, linha que muda com a distância, deformação de partes.
5. **Teste o cenário:** paralaxe medida em faixas de profundidade, o mesmo objeto visto de vários ângulos,
   névoa, desfoque, reflexos.
6. **Liste as técnicas de integração** de §5.11 presentes e ausentes, com o quadro onde aparecem.
7. **Formule hipóteses concorrentes** de caminho de produção (§5.1) e diga qual indício distinguiria cada uma.
8. **Rotule tudo** (observado, medido, inferido, indeterminado) e escreva o mapa por plano (§10).

### 7.2 Ao criar
1. Escolha o caminho de produção pelo **perfil da obra** (Bíblia §2): número de personagens, número de
   ângulos, prazo, equipe, se há câmera livre, se há fala em close.
2. **Construa a fonte única** de cada personagem: folha de modelo, turnaround, expressões, bocas, color key.
   Para 3D: modelo, rig, material de cel shading e contorno. Para 2D recortado: partes separadas por ângulo.
3. **Construa o cenário-mestre** (3D ou conjunto de pinturas) e defina câmeras por plano.
4. **Defina a cadência** por personagem, por camada e por ação, com a razão.
5. **Defina o sistema de integração**: sombra de contato, oclusão, névoa, desfoque, cor da linha, correção de cor.
6. **Prove em 3 planos** antes de produzir todos: um parado, um com caminhada, um com câmera em movimento.
7. **Compare com a referência** usando as mesmas medições de §7.1 e a aprovação do usuário (métricas são
   indício, não aprovação; decisão de 21/12/2026).

### 7.3 O que registrar
Para cada plano: caminho de produção provável, cadência medida por camada, técnicas de integração presentes,
quadro de evidência, confiança e o que distinguiria a hipótese concorrente.

---

## 8. Do problema visível à correção

| Sinal | Causa provável | Correção a testar | Como conferir |
|---|---|---|---|
| O personagem muda de rosto ou de roupa entre planos | gerado como imagem independente em cada plano | construir uma fonte única (modelo, rig ou folha) e animar | sobrepor o personagem de dois planos na mesma escala |
| O personagem parece "recorte animado" | rig sem deformação nem troca de desenhos; só translação e escala | adicionar ossos, deformação, substituições ou animação de pose | assistir em velocidade normal: há poses novas ou só deslocamento? |
| O personagem flutua sobre o cenário | falta sombra de contato, oclusão ou luz compartilhada | sombra de contato, grama ou objeto na frente dos pés, mesma direção de luz | olhar pés e mãos em contato em 3 quadros |
| O personagem trepida contra a câmera | personagem em dois e câmera em uns, com o personagem preso à câmera | animar o deslocamento do personagem em uns e as poses em dois, ou câmera em dois no plano | quadro a quadro: o contorno salta em relação ao fundo? |
| O 3D com cel shading parece "3D barato" | sombra suja por normais não editadas, cadência em uns em tudo, contorno uniforme demais | editar normais do rosto, sombras em 2 tons limpos, cadência em dois em atuações, linhas internas desenhadas | comparar o rosto em 3 ângulos com a folha de modelo |
| O giro de cabeça "estala" | rig recortado com substituição em ângulos distantes | ângulos intermediários, deformação de grade, ou smear no quadro de troca | quadro a quadro no giro |
| A linha muda de espessura sem motivo | escala do rig engrossando a linha, ou linha de IA | linha independente da escala, ou espessura ligada à distância de forma consistente | medir a largura em 2 tamanhos do mesmo personagem |
| O cenário muda de forma entre planos | cada plano pintado ou gerado separadamente | cenário-mestre 3D ou pintura base reaproveitada | sobrepor o mesmo objeto de 2 planos |
| O fundo parece cartão plano em movimento de câmera | imagem parada com zoom | camadas em profundidade (multiplano) ou 3D | teste de paralaxe (§9.4): resíduo de homografia por faixa |
| Personagem distante "salta" demais | sem névoa e desfoque por distância | aplicar névoa e desfoque também ao personagem | comparar contraste da linha perto e longe |
| A boca não acompanha a fala | conjunto de bocas pequeno para close, ou cadência diferente | conjunto maior em closes; mesma cadência de corpo e boca | assistir sem som: a boca sugere as vogais? |
| A caminhada escorrega | ciclo no lugar com velocidade de fundo diferente | IK com pés presos, ou casar a velocidade do fundo ao passo | traçar a posição do pé de apoio |

---

## 9. Teste no caso real: What If, 1º minuto — **aguardando aprovação do usuário**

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
| Linha de contorno: mediana ~2 px com o personagem a ~364 px de altura (51,13 s) e ~4 px a ~900 px (53,53 s) | planos 39–40 (`C08`) | medido, precisão ±1 px | linha cresce **menos** que o tamanho (2,5x de tamanho, ~2x de linha): compatível com contorno 3D com espessura limitada ou pós-processo ajustado à distância; **não decide** |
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
1. Sobrepor o mesmo personagem (o forte aparece nos planos 2, 3, 7, 8, 40) em ângulos diferentes e medir
   razões de proporção: um modelo 3D mantém as razões exatas em perspectiva; desenhos variam.
2. Procurar artefatos típicos de 3D: mão atravessando corpo, contorno que falha em interseções, sombra com
   "dentes" na fronteira.
3. Assistir aos 14 minutos completos procurando giros lentos de cabeça (o 2D tende a trocar de desenho em
   ângulos-chave; o 3D gira continuamente).
4. Procurar créditos do estúdio e vagas de emprego do canal (programas exigidos) — fonte externa.

### 9.4 Cenário
**Método da paralaxe.** Pontos de canto rastreados quadro a quadro (Lucas-Kanade com verificação de ida e volta
< 0,3 px), do primeiro ao último quadro do intervalo, nas áreas sem personagem. Ajusta-se uma homografia (a
transformação que explica qualquer movimento de uma imagem **plana**). Resíduo baixo em toda a imagem = fundo
plano (foto com zoom). Resíduo que cresce numa faixa de profundidade = paralaxe real (cena 3D ou multiplano).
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

## 10. Modelo de entrega para outra IA

### Para análise de referência
1. **Camadas:** lista de camadas (personagem, cenário, efeitos, texto) com contorno, sombra e nitidez de cada uma.
2. **Caminho de produção:** hipótese principal e concorrentes, com os indícios da §9.3 e a confiança.
3. **Cadência:** tabela por plano e camada, com r2, r3, poses por segundo e quadros de conferência visual.
4. **Cenário:** paralaxe medida, objetos repetidos entre planos, atmosfera.
5. **Integração:** técnicas da §5.11 presentes e ausentes.
6. **Receita de recriação:** caminho escolhido, o que é artista e o que é código.

| Plano e intervalo | Camada | Caminho provável | Cadência (r2/r3) | Linha e sombra | Integração | Evidência e confiança |
|---|---|---|---|---|---|---|
| [ID, tempo] | [personagem X] | [3D cel, 2D rig…] | [uns, dois…] | [cor, espessura, tons] | [contato, névoa…] | [quadro, rótulo] |

### Para criação (por personagem e por cenário)
- **Personagem** — [nome; função; proporção em cabeças; formas base; silhueta].
- **Fonte única** — [folha de modelo, turnaround, expressões, bocas; ou modelo 3D e rig].
- **Linha** — [com/sem; cor; espessura; comportamento com distância].
- **Sombra** — [tons; direção da luz; rim; cor de sombra].
- **Rig** — [tipo; partes; substituições; IK/FK].
- **Cadência** — [por ação; por camada].
- **Bocas** — [conjunto].
- **Cenário** — [caminho; cenário-mestre; câmeras].
- **Integração** — [contato; oclusão; névoa; desfoque; cor da linha; correção de cor].
- **Verificação** — [as medições de §7.1 que o resultado deve repetir e a aprovação do usuário].

---

## 11. Checklist final

Estados: "verificado", "a corrigir", "não aplicável", "não verificável".

- [ ] Cada personagem tem uma fonte única (folha, rig ou modelo) e não é gerado plano a plano?
- [ ] O caminho de produção escolhido é compatível com os ângulos e as ações do roteiro (giros, caminhadas para a câmera)?
- [ ] O personagem é reconhecível pela silhueta?
- [ ] Proporção, cores e detalhes batem com a folha de modelo em todos os planos?
- [ ] O sistema de linha (cor, espessura, comportamento com distância) é o mesmo em todos os planos?
- [ ] A sombra segue a direção de luz do cenário?
- [ ] A cadência de cada camada foi medida na referência e reproduzida, ou mudada com motivo?
- [ ] Não há trepidação do personagem contra a câmera?
- [ ] As caminhadas não escorregam?
- [ ] A boca acompanha a fala com o conjunto adequado ao tamanho do plano?
- [ ] O cenário é o mesmo lugar em todos os planos que o mostram?
- [ ] A paralaxe do cenário é compatível com o movimento de câmera?
- [ ] Há contato com o chão (sombra de contato, sombra projetada ou oclusão)?
- [ ] Névoa e desfoque atingem o personagem conforme a distância?
- [ ] A correção de cor unifica sem apagar a identidade do personagem?
- [ ] O que foi feito por código e o que foi feito por artista está registrado?
- [ ] A comparação com a referência foi aprovada pelo usuário (não só pelas métricas)?

---

## 12. Lacunas abertas e próximos passos
1. **Aprovação do usuário** do teste da §9 e da correção proposta a `como-o-original-e-feito.md`.
2. **Distinguir 3D cel shading de 2D quadro a quadro** com os 4 testes da §9.3 (proporções do mesmo
   personagem entre planos; artefatos de 3D; giros lentos nos 14 minutos; créditos).
3. **Cadência em séries curtas** (planos 33, 41): o método precisa de ~20 pares; testar com caixas menores e
   séries agrupadas de vários personagens.
4. **Largura de linha** com precisão subpixel (perfil perpendicular à linha) em mais tamanhos do mesmo personagem.
5. **Cor da linha só nos personagens** (máscara de personagem) para separar da linha do cenário.
6. **Prova de caminho** (proposta): 3 planos (parado, caminhada, câmera em movimento) no caminho A ou B,
   comparados com os planos 4, 40 e 27.
7. **Fontes primárias pendentes:** abrir o PDF de Motomura (GDC 2015) e o artigo SIGGRAPH 2019 de Oskarsson e
   Chazot; conferir as páginas do manual do Blender (bloqueadas por 403 nesta sessão); conferir Williams e Blair
   nos livros.
8. **Lacunas de escopo:** simulação de tecido e cabelo, captura de movimento, escultura 3D — sem estudo.

---

## 13. Fontes

Data de acesso de todas as conferidas: **21/12/2026**. "Conferido" = página aberta ou trecho lido em
resultado de busca nesta sessão. "Não conferido" = veio de memória.

### Conferidas nesta sessão
| Fonte | O que sustenta | Como foi conferida |
|---|---|---|
| Toon Boom, *How to Use Deformers* (docs.toonboom.com, Harmony 22–25) — https://docs.toonboom.com/help/harmony-22/advanced/getting-started/deformation.html | deformadores ampliam poses de rigs recortados sem redesenhar; curva e envelope só no Premium | trecho em resultado de busca |
| Blender Manual, *Line Art Modifier* — https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/generate/line_art.html | tipos de aresta: contorno, bordas de material, marcas de aresta, interseções, vinco | trecho em resultado de busca (abertura direta deu 403) |
| Blender Manual, *Grease Pencil — Introduction* — https://docs.blender.org/manual/en/dev/grease_pencil/introduction.html | Grease Pencil para animação 2D tradicional, recortada, motion graphics e storyboard | trecho em resultado de busca |
| Maxon, *Cinema 4D Help — Sketch and Toon* — https://help.maxon.net/c4d/en-us/Content/html/5570.html | efeito de pós-processo, material Sketch, "Quantize" para faixas de brilho, shaders Art, Cel, Hatch, Spots | trecho em resultado de busca |
| Adobe, *Animating with Puppet tools* — https://helpx.adobe.com/en/after-effects/using/animating-puppet-tools.html | pinos Deform, Overlap, Starch; malha de triângulos; usar poucos pinos | trecho em resultado de busca |
| Esoteric Software, *Spine — Weights view* — https://esotericsoftware.com/spine-weights | pesos fazem ossos deformarem malhas; ligação automática | trecho em resultado de busca |
| Live2D, *Glossary* e *Warp Deformer* — https://docs.live2d.com/en/cubism-editor-manual/glossary/ | ArtMesh; deformadores de grade e de rotação; parâmetros e formas-chave | trecho em resultado de busca |
| Rive, *State Machines* — https://rive.app/docs/editor/state-machine/overview | máquinas de estado e animação com ossos | trecho em resultado de busca |
| Lost Marble, *Moho manual — Bone Layers / Bone Tools* — https://www.lostmarble.com/moho/manual/bone_tools.html | ossos no Moho; Smart Bones descritos em fórum (fonte secundária) | trecho em resultado de busca |
| GDC Vault, *GuiltyGearXrd's Art Style: The X Factor Between 2D and 3D* (Junya C. Motomura, Arc System Works, 2015) — https://gdcvault.com/play/1022031/ | existência e objetivo da palestra (reconstruir um jogo 2D em 3D mantendo aparência 2D) | título e resumo em resultado de busca; o PDF (ggxrd.com) deu erro 503 |
| Game Developer, nota sobre a palestra GDC 2015 — https://www.gamedeveloper.com/art/see-i-guilty-gear-xrd-i-s-striking-2d-3d-art-deconstructed-at-gdc-2015 | resumo geral; **não** detalha técnicas | página aberta |
| Befores & Afters, *Here's what made the 2D animation in Klaus look 3D* (2019) — https://beforesandafters.com/2019/11/14/heres-what-made-the-2d-animation-in-klaus-look-3d/ | ferramenta KLaS de luz e sombra sobre 2D (SPA Studios e Les Films du Poisson Rouge) | trecho em resultado de busca |
| Fontes sobre Spider-Verse (Cartoon Brew, VFX Voice, CG Spectrum; SIGGRAPH History: Oskarsson e Chazot, *Fitting variable rate animation into a modern feature film pipeline*) — https://history.siggraph.org/learning/fitting-variable-rate-animation-into-a-modern-feature-film-pipeline-by-oskarsson-and-chazot | animação principalmente em dois, também em uns e três; cadência variável | trechos em resultado de busca; **artigo SIGGRAPH não lido** |
| Fontes sobre Arcane (AWN, VFX Voice, SyncSketch) — https://awn.com/animationworld/unveiling-arcane-conversation-pascal-charrue-and-alexis-wanneroy | 3D com texturas pintadas e efeitos 2D compostos | trechos em resultado de busca (fontes secundárias) |
| Lista dos 12 princípios (handout Duke University) — https://www.cs.duke.edu/brd/Teaching/Previous/Animation/Papers/principles.pdf | nomes dos 12 princípios de Thomas e Johnston | trecho em resultado de busca (fonte secundária do livro) |
| OpenCV 5.1 (findTransformECC, calcOpticalFlowPyrLK, findHomography) | métodos de medição da §9 | executados nesta sessão |

### Não conferidas (de memória)
| Fonte | O que sustentaria |
|---|---|
| Frank Thomas e Ollie Johnston, *The Illusion of Life: Disney Animation* (1981) | 12 princípios, conceitos de pose a pose e direto |
| Richard Williams, *The Animator's Survival Kit* (2001) | quadros por passo em caminhadas, uns e dois, posições-chave da caminhada |
| Preston Blair, *Cartoon Animation* (1994; edições anteriores *Animation*, anos 1940) | conjunto de bocas para sincronia labial |
| Junya C. Motomura, handout GDC 2015 (PDF em ggxrd.com) | contorno por casco invertido, edição de normais, linhas na textura, animação por poses mantidas em Guilty Gear Xrd |
| Rhubarb Lip Sync (Daniel Wolf, GitHub) | formas de boca A–H e X detectadas por áudio |
| Waking Life (2001, rotoscopia) | exemplo de rotoscopia |
| Faixas de proporção em cabeças e convenções de linguagem de forma | convenções de design de personagem (livros de design não abertos) |
| OpenToonz, TVPaint, Krita, Toon Boom Animate, Duik, Remotion — capacidades gerais | descrições da tabela de ferramentas |

---

## 14. Autoavaliação contra o padrão de estudo (`padrao-de-estudo.md`)

| # | Item | Situação | Observação |
|---|---|---|---|
| 1 | Escopo declarado | cumprido | §1, com "fora do escopo" e motivo |
| 2 | Fontes primárias citadas e datadas | parcial | documentação oficial conferida por trechos de busca; livros e o PDF do Guilty Gear Xrd não conferidos; lista separada na §13 |
| 3 | Taxonomia completa sem "ideal" | cumprido | §5, 12 tabelas com "funciona em" e "atrapalha em" |
| 4 | Visões divergentes e limites | cumprido | §6 |
| 5 | Método passo a passo | cumprido | §7 |
| 6 | Teste num caso real | cumprido, aguardando aprovação | §9, com calibração, intervalos, rótulos e evidências em `evidencias/C/` |
| 7 | Fecho prático | cumprido | §8 (problema → correção → conferência), §11 (checklist), §12 (lacunas) |
