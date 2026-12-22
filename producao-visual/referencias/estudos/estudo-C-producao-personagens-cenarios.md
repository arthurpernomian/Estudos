<!-- Estudo C da série de estudos por divisão da skill. Criado em 21/12/2026; revisado em 21/12/2026 (revisão do GPT verificada por Claude). Aprovado pelo usuário em 21/12/2026. -->
# Estudo C · Produção de personagens e cenários: construir, articular, animar e compor
**Versão 0.2 · 21/12/2026 · aprovado pelo usuário em 21/12/2026 · complementa a Bíblia de produção audiovisual sem repeti-la**

Use este estudo para três tarefas: descobrir **como** os personagens e os cenários de uma referência foram
construídos e animados; escolher um caminho de produção para recriar ou criar um vídeo; e revisar se o
personagem "cola" no cenário. Ele não diz qual técnica é a melhor. Para cada opção, diz o que é, como
reconhecê-la num vídeo pronto, que efeito produz, em que estilo, público e orçamento funciona e onde atrapalha.
O que é bom num estilo não é necessariamente bom em outro.

**Por que este estudo existe.** Personagens recorrentes não se fazem como imagens paradas geradas plano a plano: são
**construídos uma vez e animados** (regra do usuário, 21/12/2026; a origem da regra está no anexo de caso). Este estudo ensina como se constrói, articula (rig), anima e compõe um
personagem e um cenário, em todos os estilos.

**Rótulos de evidência** (os mesmos da Bíblia, usados em todo este estudo): **observado** (visível no material),
**medido** (calculado, com o método indicado), **inferido** (hipótese explicada), **indeterminado** (faltam dados),
**proposto** (decisão ainda não testada). Afirmações sobre livros e ferramentas trazem a situação da fonte:
**conferido em 21/12/2026** (aberto na sessão) ou **não conferido** (veio de memória e não foi aberto). Lista de fontes na §13.

*Esquema do padrão v2.0 (aprovado em 21/12/2026):* um esquema mais detalhado, que separa a **origem** da informação (observada,
medida, documentada, declarada, inferida ou simulada), a sua **situação** (confirmada, parcial, não confirmada,
indeterminada ou contraditória) e a **decisão** tomada com ela (reproduzir, aproximar, adaptar ou propor). Enquanto o
usuário não aprovar, valem os rótulos acima.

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
(animação de canal com narração), infantis, publicidade, motion graphics com personagem, vídeos híbridos com gente filmada.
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

## 5. Opções de produção documentadas nesta edição

Cada tabela lista opções lado a lado, sem "ideal". Colunas: **como reconhecer** (sinais visíveis), **efeito**,
**funciona em**, **atrapalha em**. Quando útil, também custo e se dá para fazer por código aqui.

### 5.1 Caminhos de produção do personagem
| Opção | Como reconhecer num vídeo pronto | Efeito | Funciona em | Atrapalha em | Custo e equipe |
|---|---|---|---|---|---|
| **2D quadro a quadro** (cada pose desenhada) | formas mudam livremente; linha "ferve" levemente entre desenhos; volumes deformam sem regra; giros de cabeça redesenhados; quase sempre em dois | expressividade máxima, calor do traço | longas e curtas autorais, anime, publicidade de prestígio, efeitos (fogo, água) | prazo curto, muitos personagens, perspectiva complexa repetida | alto; animador experiente por segundo de tela |
| **2D recortado com rig** (partes separadas movidas por ossos ou pivôs) | partes rígidas giram em torno de pivôs; juntas com sobreposição visível; troca súbita de desenho (mão, boca, cabeça) em ângulos-chave; linha com espessura constante; volume não muda ao girar | produção rápida, consistência total, visual "de papel" | séries de TV, explicativos, YouTube, jogos, motion graphics | giros em perspectiva, ação física intensa, estilos orgânicos | médio no rig, baixo por plano |
| **2D recortado com malha deformável** (pele de triângulos dobrada por ossos e pesos) | partes dobram suavemente; o desenho "estica" como borracha; textura e linha esticam junto | movimento mais orgânico sem redesenhar | personagens de jogo, VTubers (Live2D), explicativos com respiração | giros grandes (o desenho estica e denuncia); linhas esticadas ficam com espessura irregular | médio a alto no rig |
| **Motion comic** (ilustrações de quadrinho com poucos movimentos) | imagens paradas, câmera passeando, partes isoladas (olhos, boca) mexendo pouco; paralaxe entre camadas pintadas | leitura de quadrinho, foco na narração | adaptações de HQ, documentário ilustrado, orçamentos baixíssimos | ação contínua, atuação | baixo |
| **3D com cel shading** (modelo 3D renderizado com sombra em faixas e contorno) | volume aparentemente estável em diferentes vistas, sujeito a deformação de rig e ajustes artísticos; sombra que desliza suavemente sobre o rosto quando a cabeça gira; contorno de espessura uniforme ou ligada à distância; objetos giram com perspectiva exata | consistência total entre ângulos; visual de desenho com câmera 3D | séries e jogos com muitos ângulos e câmera livre (Guilty Gear Xrd, Spider-Verse), YouTube de estúdio | sem ajuste manual de normais e cadência, parece "3D barato"; expressões caricatas difíceis | alto para construir, médio por plano |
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
| Contorno por pós-processamento (detecção de bordas de profundidade e normais na imagem) | pode manter espessura em pixels se o filtro operar em espaço de tela com raio fixo; linhas em interseções | contorno uniforme e completo | render de vídeo, estilos gráficos | objetos distantes ficam "pretos" de tanta linha; serrilhado |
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
| IA para personagens | acelera estudos de variação (poses, roupas, expressões) | perde identidade e construção entre gerações: no caso What If, a recriação com IA mudou o personagem de um plano para outro (anexo de caso; Estudo F, limite L02). Um caso não prova que toda ferramenta falhe sempre | uso só em partes sem continuidade (Estudo F); para personagem recorrente, testar antes por ângulo e por cena, comparando todas as aparições lado a lado |

**O que a imagem pronta não revela.** O programa usado; se um personagem é 3D com cel shading ou 2D muito bem
desenhado, em muitos planos isolados; a taxa de quadros da animação antes da conversão para a entrega; se uma
sombra foi pintada ou calculada; se houve IA em alguma etapa. Esses itens só se tornam **inferidos** com
vários indícios convergentes; nunca **observados**.

**Limites dos métodos deste estudo.** O resíduo com compensação de movimento (§7.1) ajuda a distinguir pose nova de pose
repetida, mas perde precisão em séries curtas (menos de ~20 pares), em objetos pequenos e quando partes do
cenário entram na região medida. O teste de paralaxe só vale com pontos rastreáveis no fundo; superfícies
lisas (céu, grama desfocada) dão poucos pontos. A precisão da largura de linha medida (±1 pixel no anexo de caso) é uma **estimativa não calibrada**: depende da escala, da suavização das bordas (antisserrilhamento) e do limiar escolhido. Para calibrar, meça traços sintéticos de largura conhecida (§15).

---

## 7. Método passo a passo

### 7.1 Ao analisar uma referência
1. **Separe as camadas.** Em 3 a 5 quadros de planos diferentes, marque o que é personagem, cenário, efeito e
   texto. Compare contorno, sombra e nitidez de cada camada (ficha visual existente: `ferramentas/ficha_visual.py`).
2. **Meça a cadência da câmera.** Diferença entre quadros vizinhos do quadro inteiro. Pares idênticos em
   padrão fixo indicam conversão de taxa de quadros; ausência indica mestre nativo na taxa de entrega.
3. **Meça a cadência de cada personagem**, com compensação do movimento de câmera (§7.1). Rode o controle
   sintético (pausa, uns, dois, três) antes de interpretar. Registre a razão de periodicidade e confira
   visualmente 6 a 8 quadros seguidos.
4. **Procure os indícios decisivos de construção** (§7.1): giros de corpo e cabeça, troca de partes,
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

### 7.1 Métodos de medição (calibrados)
**Cadência de cada personagem (resíduo com compensação de movimento).** Para cada personagem: uma caixa inicial; a cada
par de quadros, localiza-se a caixa no quadro seguinte (correlação de modelo), estima-se uma transformação afim (ECC do
OpenCV) usando só os pixels de contorno (pixels escuros < 80, dilatados 5x5), desfaz-se essa transformação e mede-se a
diferença residual média nesses pixels. **Princípio:** se a pose se repete e só foi deslocada pela câmera, o resíduo
fica baixo; se a pose é nova, o resíduo sobe. **Limites:** um resíduo alto também pode vir de mudança de luz, textura,
compressão do vídeo ou erro no alinhamento; um resíduo baixo pode esconder um movimento pequeno. Por isso o resultado é
indício, a ser conferido quadro a quadro.
A **razão de periodicidade** r2 (ou r3) é a média da fase mais alta dividida pela média das outras fases, para
período 2 (ou 3).
Calibração (medido, em clipes sintéticos feitos de quadros reais, zoom 0,3% e 0,8 px por quadro, H.264 9 Mbit/s):

| Controle | r2 | r3 |
|---|---|---|
| pose fixa | 1,06–1,13 | 1,11–1,14 |
| em uns | 1,04–1,05 | 1,01–1,05 |
| em dois | **2,28–3,36** | 1,11–1,13 |
| em três | 1,02–1,04 | **2,53–3,93** |

Limiar exploratório desta calibração local (clipes sintéticos do anexo de caso), sem validação externa: r ≥ 1,8 indica degraus daquele período; r ≤ 1,2, ausência de degraus regulares. Pose fixa e "em uns"
têm a mesma razão: distinguem-se pelo nível do resíduo (controle pose fixa: 4–14) e pela conferência visual.

**Paralaxe do cenário (resíduo de homografia por faixa).** Pontos de canto rastreados quadro a quadro (Lucas-Kanade com
verificação de ida e volta < 0,3 px neste ensaio), nas áreas sem personagem. Ajusta-se uma **homografia** (a transformação
que leva uma imagem plana para outra). Separe alguns pontos que **não** entram no ajuste (pontos de conferência) e veja se
a homografia também os explica; isso evita que o ajuste "decore" os próprios pontos.
**O que um resíduo baixo em toda a imagem significa.** A homografia explica exatamente três situações: (a) o fundo é
**plano** (uma foto ou pintura movida); (b) a câmera só **gira** em torno do próprio centro óptico, sem se deslocar, mesmo
diante de uma cena 3D com várias profundidades; (c) a câmera só faz **zoom** (muda a distância focal), também sem se
deslocar. Logo, resíduo baixo = fundo plano **ou** câmera parada no lugar que gira ou faz zoom. Só quando a câmera **se
desloca** (translação) a profundidade aparece: resíduo que cresce numa faixa de profundidade indica paralaxe real (cena 3D
ou multiplano). Fonte: tutorial de homografia do OpenCV, conferido em 21/12/2026 pelo código-fonte oficial
(`opencv/doc/tutorials/features2d/homography/homography.markdown`: "a rotating camera around its axis of projection" e
"The homography transformation applies only for planar structure. But in the case of a rotating camera […] an arbitrary
world can be considered"; o zoom entra porque a homografia de rotação inclui a matriz da câmera, H = K₂·R·K₁⁻¹).
Antes de concluir, descarte outras causas de resíduo: distorção da lente, objetos que se movem sozinhos (folhas, água,
multidão) e deformações aplicadas na pós-produção. O ajuste mostra a geometria do movimento; não identifica sozinho a
técnica de produção. Controle sintético local (quadro parado, zoom 0,4%, 1 px por quadro):
92,5% dos pontos na homografia, resíduo mediano 0,44 px, percentil 90 = 0,90 px (medido). Poucos pontos (borrão, céu,
grama desfocada) tornam o método indeterminado.

**Testes para distinguir 3D com cel shading de 2D (quadro a quadro ou recortado).**
1. **Proporções entre vistas.** Atenção: num modelo 3D as razões de proporção **não** ficam iguais em ângulos diferentes,
   porque a perspectiva muda as medidas na tela (o que está perto cresce mais; o que gira encurta). Exemplo calculado na
   §15: a razão entre dois objetos rígidos passa de 2 para 2,25 só porque a câmera avançou. O que um modelo 3D mantém é a
   **coerência**: existe uma única câmera (posição, direção e lente) que explica todas as medidas daquela vista. Teste:
   marque 5 a 6 pontos do corpo (topo da cabeça, queixo, ombros, cintura, pés) em duas vistas e procure uma **câmera
   candidata** (uma câmera hipotética que, aplicada ao mesmo boneco, produziria aqueles pontos). Se uma câmera explica
   todos os pontos, isso favorece 3D; se nenhuma explica, favorece desenho. Ressalvas: desenho feito com guias de
   construção pode ser coerente; um rig 3D pode deformar o boneco de propósito.
2. Procurar artefatos típicos de 3D: mão atravessando o corpo, contorno que falha em interseções, sombra com "dentes".
3. **Giros lentos de cabeça ou corpo.** Indício (não prova): o 2D recortado tende a **trocar de desenho** em ângulos-chave
   (um "estalo" de uma vista para outra); o 3D tende a girar de forma contínua. Exceções: desenhos interpolados ou muito
   bem animados podem girar de forma contínua, e um plano 3D pode segurar uma pose fixa.
4. Sombra contínua pode ser calculada, desenhada ou composta. Compare as hipóteses com giros, oclusões e alterações independentes de luz.
5. Créditos ajudam a identificar equipes. Uma vaga indica ferramentas de interesse do estúdio. Para atribuir a técnica ao plano, procure um arquivo de produção ou demonstração identificada.
Aplicação e resultados num caso real: `casos/what-if/estudo-C.md`.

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
| O fundo parece cartão plano em movimento de câmera | imagem parada com zoom | camadas em profundidade (multiplano) ou 3D | teste de paralaxe (§7.1): resíduo de homografia por faixa |
| Personagem distante "salta" demais | sem névoa e desfoque por distância | aplicar névoa e desfoque também ao personagem | comparar contraste da linha perto e longe |
| A boca não acompanha a fala | conjunto de bocas pequeno para close, ou cadência diferente | conjunto maior em closes; mesma cadência de corpo e boca | assistir sem som: a boca sugere as vogais? |
| A caminhada escorrega | ciclo no lugar com velocidade de fundo diferente | IK com pés presos, ou casar a velocidade do fundo ao passo | traçar a posição do pé de apoio |

---

## 9. Teste em caso real
O método deste estudo é testado em vídeos reais, cada um num anexo de caso em `casos/<video>/estudo-C.md`.
Casos feitos: What If, 1º minuto (`casos/what-if/estudo-C.md`), com evidências em `evidencias/C/` (13 imagens anotadas). O vídeo (`min1.mp4`) fica fora do git por regra do projeto; para repetir as medições é preciso baixá-lo de novo.

**Conferência do pacote 2.10 do GPT (recebido em 22/12/2026; texto do GPT, números conferidos contra os dados do pacote em `revisoes/2026-12-22-gpt-v2.10/verificacao.md`).** A versão 2.10 dispõe do vídeo consultado, das marcações e do anexo original. A revisão está em `casos/what-if/CONFERENCIA.md`. Dos 48 planos, sete têm de um a três quadros. Portanto, o recorte com 41 planos considera durações **maiores que três quadros**. Ao arredondar o tempo e procurar o próximo quadro, uma seleção pode invadir o plano seguinte. A comparação das miniaturas encontrou esse indício nos planos 5, 6, 21, 22 e 43 da v4.

Para evitar o problema, delimite cada plano do primeiro quadro até antes do início do próximo. Selecione, entre os quadros exibidos nesse intervalo, o mais próximo do meio. Registre o índice e o tempo de apresentação. A nova extração confirmou 48 de 48 quadros nos respectivos intervalos. A série regular de 5 Hz deixou quatro planos sem amostra. A ferramenta agora usa a própria imagem do plano nessas situações e mantém o movimento indeterminado quando falta um segundo instante. O índice dos quadros (`validacao/what-if/quadros/indice.csv`) está no pacote 2.10, fora do git.

**Limite da inferência.** Poucos quadros quase iguais sustentam a descrição da composição final em movimento. Eles não permitem contar poses individuais nem identificar o programa usado na produção.

## 10. Modelo de entrega para outra IA

### Para análise de referência
1. **Camadas:** lista de camadas (personagem, cenário, efeitos, texto) com contorno, sombra e nitidez de cada uma.
2. **Caminho de produção:** hipótese principal e concorrentes, com os indícios da §7.1 e a confiança.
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
1. **Aprovação do usuário** do teste no anexo de caso (`casos/what-if/estudo-C.md`).
2. **Distinguir 3D cel shading de 2D quadro a quadro** com os testes da §7.1 (proporções do mesmo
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
| OpenCV 5.1 (findTransformECC, calcOpticalFlowPyrLK, findHomography) | métodos de medição da §7.1 | executados nesta sessão |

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

## 14. Autoavaliação histórica — padrão de sete itens (`padrao-de-estudo-v1.md`)

> Avaliação pelo padrão v2.0 pendente (padrão aprovado em 21/12/2026; esta autoavaliação ainda usa o de sete itens).

| # | Item | Situação | Observação |
|---|---|---|---|
| 1 | Escopo declarado | cumprido | §1, com "fora do escopo" e motivo |
| 2 | Fontes primárias citadas e datadas | parcial | documentação oficial conferida por trechos de busca; livros e o PDF do Guilty Gear Xrd não conferidos; lista separada na §13 |
| 3 | Taxonomia completa sem "ideal" | cumprido | §5, 12 tabelas com "funciona em" e "atrapalha em" |
| 4 | Visões divergentes e limites | cumprido | §6 |
| 5 | Método passo a passo | cumprido | §7 |
| 6 | Teste num caso real | cumprido, aguardando aprovação | anexo de caso, com calibração, intervalos, rótulos e evidências em `evidencias/C/`. Repetição pelo pacote 2.10 (22/12/2026): **parcial** — vídeo, anexo, pares de quadros e tempos conferidos; o rastreio de personagens e a análise de paralaxe ainda dependem de registros específicos |
| 7 | Fecho prático | cumprido | §8 (problema → correção → conferência), §11 (checklist), §12 (lacunas) |

## 15. Ensaio de personagem e cenário por camada (proposto)

**Marcar referências.** Defina a área que será medida e marque pontos de referência no personagem (nariz, queixo,
ombros, pés) e no cenário (cantos de prédios, postes). Registre, para cada quadro, as posições relativas desses pontos,
o tamanho da caixa que envolve o personagem e de que lado ele é visto.

**Medir a largura do traço.** Meça a linha atravessando-a em ângulo reto (perfil perpendicular), na resolução original
do vídeo, e anote o limiar de escuro usado. Antes de confiar no número, meça do mesmo jeito traços sintéticos de largura
**conhecida** (por exemplo 1, 2, 4 e 8 px), com várias inclinações e contrastes, e anote quanto a medição erra em cada
caso (erro médio e dispersão). Só assim o "±1 px" do anexo de caso deixa de ser estimativa. Cuidado com a máscara de
pixels escuros (< 80): ela pode incluir cabelo e sombra escura e deixar de fora linhas claras. Olhe a máscara antes de
comparar.

**Tendências de uso das técnicas (não regras).** Cada técnica aparece com mais frequência em certos contextos, mas todas
têm exceções conhecidas; o público e o gênero não determinam a técnica.

| Opção | Onde costuma aparecer (tendência) | Exceções e outros usos | Como extrair | Como reproduzir | Como verificar |
|---|---|---|---|---|---|
| Recorte e substituição | séries com muitas poses recorrentes e prazo curto (TV, explicativos, YouTube) | também em séries adultas e em motion design; não é exclusivo de público infantil | registrar pivôs, sobreposições (o que passa na frente do quê) e troca de boca por vista | um artista separa as partes; quem anima testa poses extremas e intermediárias | conferir articulações, silhueta e leitura no tamanho final de exibição |
| Cel shading em rig 3D | ação com câmera livre e muitos ângulos | também em cenas calmas, publicidade e videoclipes | rastrear os pontos marcados e a fronteira da sombra em diferentes profundidades | modelar um volume simples, ajustar as normais (direção da superfície) e os degraus da luz | comparar o giro com câmera parada e com câmera em movimento, separadamente |
| Multiplano | ilustração com profundidade aparente | também em documentário, abertura de série e animação de recortes | medir quanto cada faixa da imagem se desloca em relação às outras | separar planos e pintar as áreas que ficavam escondidas atrás deles | conferir bordas, buracos e velocidades de cada plano durante o movimento |
| Desenho livre (quadro a quadro) | deformação expressiva, frequente em comédia | também em drama, ação, anime e animação autoral | localizar pose de partida, extremo e retorno | desenhar as poses e escolher quantos quadros cada uma dura, por camada | conferir a leitura em movimento, sem tratar como erro a deformação intencional |

**Cuidados com as razões de periodicidade r2 e r3.** Agrupe os pares de quadros consecutivos pela posição dentro do
período (em r2: pares de índice par contra ímpar; em r3: resto da divisão por 3). Não junte pares que atravessem um corte,
uma lacuna ou uma mudança de taxa de quadros. A razão fica **inconclusiva** quando o denominador é zero ou próximo do
**piso de ruído** — o resíduo que aparece mesmo sem nenhuma mudança de pose, só por compressão e ruído do vídeo (no
controle "pose fixa" do anexo de caso, resíduo 4 a 14). Mostre o número de pares em cada fase, o resíduo absoluto (não só
a razão) e se o resultado muda quando se começa a contar um quadro depois. Use controles conhecidos: pose fixa, pose
nova a cada quadro, cada pose durando dois quadros e cada pose durando três. Inclua um trecho de controle com cadência
mista. Não deduza a cadência da obra inteira pela boca de um único personagem.

**Controle geométrico calculado (perspectiva muda razões).** Na projeção de câmera simples, a posição na tela é
x = f·X/Z (f = distância focal em pixels, X = posição lateral, Z = distância). Com f = 1000 px e dois segmentos rígidos de
1 unidade de largura, paralelos ao sensor, a Z = 5 e Z = 10, as larguras na tela são 200 e 100 px (razão 2). Se a câmera
avança 1 unidade (Z = 4 e Z = 9), as larguras passam a 250 e cerca de 111,1 px (razão 2,25). A geometria não mudou e a
razão mudou: por isso "razão de proporção igual entre vistas" não serve como teste de 3D (ver §7.1, teste 1). O tamanho
físico real só pode ser recuperado se houver uma referência de tamanho conhecido na cena.

Fontes: tutorial de homografia do OpenCV, **conferido** em 21/12/2026 pelo código-fonte oficial
(`https://github.com/opencv/opencv/blob/4.x/doc/tutorials/features2d/homography/homography.markdown`; a página
[docs.opencv.org](https://docs.opencv.org/4.x/d9/dab/tutorial_homography.html) estava bloqueada na conferência).
[OpenCV, modelo de câmera (calib3d)](https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html): **não conferido** nesta
verificação (página bloqueada); a fórmula x = f·X/Z foi conferida por cálculo. As tendências da tabela e os ensaios por
camada são **propostos** (não medidos).
