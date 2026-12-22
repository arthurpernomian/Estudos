<!-- Edição 1.1 montada por estudos/montar_biblia.py. Estudos A e B: texto do usuário (1.0) com 4 correções revisadas, mais a revisão do GPT de 21/12/2026 conferida pelo revisor Claude (ver estudos/revisoes/2026-12-21-gpt/). Edite as partes em estudos/. -->
# Bíblia de produção audiovisual
**Edição 1.1 (revisada em 21/12/2026; ver revisao-biblia-1.0.md) · Direção, imagem e som para qualquer estilo · aprovado pelo usuário em 21/12/2026**

Use esta Bíblia para analisar referências, planejar uma gravação ou animação e revisar o vídeo entregue. Comece pelo perfil da obra. Em seguida, use os estudos A (imagem), B (som), C (personagens e cenários), D (roteiro), E (verificação) e F (ferramentas de IA) como repertório de decisões. Os exemplos de Kromo, do herói e dos grandes filmes ilustram escolhas locais.

### Como usar esta edição

Os Estudos A (imagem) e B (som) partem do texto escrito pelo usuário (edição 1.0, guardada intacta). As correções desta edição, incluindo as da revisão de 21/12/2026, foram **aprovadas pelo usuário em 21/12/2026** (registro em `docs/DECISOES.md`). As notas de proposta e os testes antigos registram o histórico dos estudos. Aceitar uma produção exige evidência daquela produção: os exemplos desta Bíblia não substituem as referências que faltam. Os critérios de qualidade dos estudos estão em `estudos/padrao-de-estudo.md` (v2.0, em vigor desde 21/12/2026; a v1 fica como histórico) e os testes de caso ficam em `estudos/casos/`.

A conferência do pacote 2.10 do GPT (recebido em 22/12/2026) acrescentou uma nova calibração com o vídeo original do caso What If: ver o Estudo E, §5.1 e §5.2, e `estudos/casos/what-if/CONFERENCIA.md`. As medições, os vídeos de controle e a página `RESULTADOS.html` do pacote ficam fora do git; o registro da fusão está em `estudos/revisoes/2026-12-22-gpt-v2.10/verificacao.md`.

## 1. O que permanece em qualquer produção

| Critério permanente | O que pode variar | Como conferir |
|---|---|---|
| Definir o que o público precisa compreender, sentir ou se perguntar | Emoção, ambiguidade e ordem das revelações | Ao fim do trecho, qual pergunta ficou na cabeça do espectador? É a pergunta pretendida? |
| Dirigir a atenção pelo olhar e pela escuta | Foco, composição, contraste, voz, música, silêncio e som fora de quadro | Registre sua impressão de primeira passagem. Qual pista foi percebida por espectadores sem instrução prévia? O detalhe decisivo chegou a tempo? |
| Sustentar as regras do universo criado | Realismo, exagero, física, cor, acústica e deformação | Compare planos vizinhos. Uma ruptura tem causa perceptível ou produz a sensação pretendida? |
| Controlar a passagem do tempo | Duração dos planos, pausas, antecipações, velocidade e elipses | Há tempo para reconhecer a pista, entender a piada ou sentir a reação? |
| Relacionar imagem e som na mesma linha do tempo | Sincronia, antecipação, atraso, contraponto e ausência de música | Marque o instante de cada virada e qual elemento a anuncia. |
| Preservar a informação essencial no formato final | Proporção, legendas, tratamento de cor, dinâmica, canais e volume de entrega | Reproduza a exportação no tipo de tela e sistema de som do público. |
| Fundamentar a análise | Referências, medições disponíveis, hipóteses e preferências criativas | Associe cada achado a um trecho. Diferencie o observado, o medido, o inferido e o proposto. |

## 2. O que cada produção define

Preencha estes campos com o roteiro e as preferências do criador. Um campo em aberto pode receber uma hipótese provisória e identificada. Registre a qual decisão essa hipótese afeta.

| Campo do perfil | Decisão concreta que ele orienta |
|---|---|
| Público, faixa etária, idioma e familiaridade com o assunto | Vocabulário, quantidade de pistas simultâneas, tempo para reconhecê-las e legibilidade das falas. |
| Gênero, subgênero e tom | Tipo de expectativa e de recompensa. É possível combinar mistério infantil, aventura cômica ou documentário contemplativo. |
| Objetivo e intenção emocional | O que o público sabe no começo, o que descobre e o que deve sentir no final. |
| Limites de intensidade | Grau de susto, tensão, tristeza, humor e estímulo aceitável para este projeto. Defina um exemplo aceitável e um que ultrapassa o limite. |
| Identidade e ponto de vista | Quem conduz a experiência, como fala, o que o público consegue ver e ouvir a partir dessa posição. |
| Linguagem visual e sonora | Paleta, luz, atuação, materialidade, movimento, interpretação vocal, música e efeitos recorrentes. Registre o que deve se repetir entre episódios. |
| Meio e recursos | Filmagem, animação, arquivo, vídeo gerado ou combinação. Indique equipe, equipamento, material disponível e restrições reais. |
| Formato, plataforma e duração | Horizontal ou vertical, episódio longo ou curto, tela e alto-falante habituais, espaço para legendas e versões necessárias. |
| Referências e função de cada uma | Indique o que aproveitar de cada trecho, por exemplo clareza vocal, humor, movimento de câmera ou direção de arte. |
| Curva de cada cena | Emoção inicial e final, virada, informação central, prioridade visual e sonora e ação que liga à cena seguinte. |

**Escopo das decisões.** A Bíblia define os critérios de revisão. A série fixa sua identidade. O episódio define seu arco. A cena escolhe os recursos e suas intensidades. Uma diretriz da série, como o corpo em blocos de Kromo, pode ser obrigatória em todos os seus episódios e irrelevante para outra obra.

### Ficha técnica e teste de compreensão

Esta ficha descreve o arquivo e as condições em que o público o recebe. Preencha uma coluna para a referência, outra para o projeto e uma para cada entrega. O arquivo distribuído quase nunca revela como a obra foi captada: registre como desconhecido o que não puder ser lido nele, em vez de deduzir.

| Campo | O que extrair | Como reproduzir | Como conferir |
|---|---|---|---|
| Tela e tempo | Com o `ffprobe` (programa que lê os dados técnicos do arquivo): área útil da imagem, dimensões, proporção dos pixels e da tela, quadros repetidos e o PTS de cada quadro (*presentation timestamp*, o instante em que o quadro deve aparecer). | Ajustar composição, recorte e cadência. | Examinar geometria, duração, margens e a reprodução na interface final. |
| Cor | Como a cor está codificada: primárias (quais cores puras o sistema usa), função de transferência (como o brilho é codificado), matriz (como a cor é separada em brilho e cor), faixa de níveis (limitada ou total) e profundidade em bits. | Configurar o espaço de entrada, o de trabalho, o do monitor e o de saída. | Comparar alvos conhecidos (cartela de cinza, pele, objeto de referência) depois da exportação. |
| Som | Número da faixa, idioma, função (diálogo, mix completo, comentário), layout de canais (estéreo, 5.1…), frequência de amostragem e codec. | Roteamento dos canais e versões de mixagem. | Conferir os canais e decodificar a entrega. |
| Acesso e destino | Aparelho, público, condições de escuta, legendas, audiodescrição, perfil e limites exigidos por quem recebe. | Gerar as versões necessárias e registrar orçamento e limitações. | Testar a versão já processada pela plataforma e anotar qual requisito foi usado. |

**Teste de compreensão com espectadores.** Quem fez ou analisou o vídeo não representa o público: já sabe o que procurar. Para saber o que o público percebe:

1. Antes de exibir, anote qual informação o trecho deve passar e quais elementos competem com ela. Registre a ordem de percepção que você prevê.
2. Mostre a sequência sem revelar o objetivo. Pergunte "O que aconteceu?" e depois "Que detalhe ajudou você a perceber isso?". Guarde as respostas de cada pessoa, com perfil, tarefa, aparelho e momento.
3. Mantenha separadas coisas diferentes: a inspeção de quem editou, a saliência calculada por software, as fixações medidas com rastreamento ocular, o que a pessoa lembra, o que ela entendeu e a emoção que relata. Uma não comprova as outras. Por exemplo, Hutson, Smith, Magliano e Loschky (2017) mostraram que espectadores com níveis muito diferentes de compreensão olharam para quase os mesmos pontos do filme: olhar para o detalhe não prova que ele foi entendido. [Hutson et al., 2017, "What is the role of the film viewer?"](https://pmc.ncbi.nlm.nih.gov/articles/PMC5698392/) (aberto em 21/12/2026).
4. Para comparar duas versões, use grupos parecidos ou alterne a ordem de exibição e anote se a pessoa já conhecia o material. Com uma única pessoa, a conclusão vale só para ela. Sem público disponível, declare a interpretação como hipótese. (Este desenho de teste é método geral de pesquisa, de memória, não conferido numa fonte específica.)

Em todos os mapas desta Bíblia, registre em campos separados a origem da informação (observada, medida, inferida…), a situação (confirmada, indeterminada…) e a decisão de produção (reproduzir, adaptar, propor). Acrescente a evidência localizada, a explicação alternativa e o teste que poderia mudar a conclusão. As definições estão no padrão de estudo, §3. As referências S01 e S02 continuam sem escuta comprovada nesta edição.

## 3. A mesma porta em quatro produções

| Perfil e intenção | Imagem e montagem | Som e ponto de sincronização | Teste da cena |
|---|---|---|---|
| Infantil de aventura · encantamento | Uma luz escapa pela fresta. Kromo abaixa a cabeça para espiar. A câmera espera o sorriso antes de revelar o mundo. | Clique delicado da maçaneta. A melodia se abre quando ele finalmente vê o lugar inteiro. | Dá para entender o que despertou a curiosidade e acompanhar a reação dele? |
| Terror · apreensão | A câmera permanece com quem segura a maçaneta. A porta abre alguns centímetros e encobre a origem de um movimento. | O ruído do corredor cessa antes do toque. Um segundo rangido vem do lado oposto ao da dobradiça. | O público percebe a anomalia e continua procurando sua origem? |
| Mistério · descoberta de uma pista | Mostre a poeira intacta no puxador e uma marca recente junto ao batente. Retome a marca quando a personagem fizer a conexão. | Um leve atrito chama a atenção. Reduza a trilha enquanto a personagem examina a marca. | O público teve oportunidade de ver a pista antes da explicação? |
| Documentário · compreensão | Localize a porta no lugar real. Sustente o detalhe que a pessoa entrevistada descreve. Identifique eventual reconstituição. | Preserve a voz e o ambiente registrado. Se acrescentar música, teste a compreensão das palavras decisivas. | É possível distinguir registro, explicação e ilustração? |

## 4. Instrução para a IA

> Ao analisar uma referência ou gerar um vídeo, percorra o estudo visual e o estudo de áudio completos. Extraia a maior quantidade possível de informações pertinentes, inclusive decisões discretas e relações entre som e imagem. Para cada técnica, identifique sua função, sua evidência e sua compatibilidade com público, gênero e intenção emocional. Na criação, aplique a seleção que melhor realize a cena. Avalie o resultado pelo que o público percebe.

**Análise.** Identifique a finalidade da referência. Divida em planos e mudanças sonoras. Para cada evento relevante, anote o intervalo, a pista visual ou sonora, sua função, a confiança e o que pode ser transferido. Quando a leitura for uma hipótese, registre a explicação alternativa e o indício ou teste que distinguiria uma da outra. Se o material só puder ser visto ou apenas ouvido, limite as conclusões à modalidade acessível.

**Criação.** Preencha o perfil. Em cada virada, determine quem guia o olhar e a escuta. Especifique quadro inicial e final, gesto, posição de câmera, entrada e saída dos sons e ligação com o plano seguinte. Na revisão, assista com som, confira a leitura visual isolada e escute a mixagem. Registre o trecho que precisa de ajuste e o resultado observável esperado.

| Tempo ou marco | O que muda para o público | Imagem, gesto e câmera | Som prioritário e fundo | Como os dois se encontram | Evidência ou teste |
|---|---|---|---|---|---|
| [entrada → saída] | [descoberta ou virada] | [trajetória e ponto de atenção] | [voz, música, efeito ou pausa] | [antes, junto ou depois de qual ação] | [tempo na referência ou critério de revisão] |

## 5. Acervo de referências de qualidade sonora

| Ref. | Arquivo indicado pelo criador | Estado e uso previsto |
|---|---|---|
| S01 | [World’s Biggest vs Smallest Egg – Hatching Experiment](https://drive.google.com/file/d/1VYUnViJ3aH7lywhXfRLxQpyXHAls_2wB/view?usp=drivesdk) | Título conferido. Escuta pendente. Investigar como se alternam os primeiros planos sonoros entre explicação, ação e descoberta. |
| S02 | [PANSPERMIA – The Radical Theory of Life’s Origins, Life Beyond 4](https://drive.google.com/file/d/1D2V-R3UYQVJu3GuMcUSVjiPc3qeyezRv/view?usp=drivesdk) | Título conferido. Escuta pendente. Investigar a relação entre informação, escala e atmosfera nas transições. |

As perguntas acima orientam a futura escuta. Ao incorporar cada nova referência, registre título, link, finalidade indicada pelo criador e intervalos analisados. Em cada intervalo, documente o que se ouve, como muda, o efeito que produz e em quais perfis essa escolha funciona. Uma referência de qualidade sonora pode orientar a clareza de uma voz em outro gênero mesmo que a instrumentação escolhida seja diferente.

---

# Estudo integral A · Direção visual

# Direção visual cinematográfica — guia para a IA que analisa ou gera vídeos

**Ao analisar uma referência ou gerar um vídeo, percorra a lista completa deste guia. Extraia o máximo de informações visuais verificáveis de cada plano, de cada transição e da sequência como um todo. Ao criar, transforme os itens pertinentes em decisões visíveis, com momento, duração e função definidos.**

A pergunta central de cada plano é **“O que o espectador precisa perceber primeiro, o que ele deve descobrir depois e o que muda até o corte?”** Use essa resposta para escolher o que mostrar, onde posicionar a câmera, quando movimentá-la e por quanto tempo sustentar a imagem.

Este guia funciona sozinho ou em conjunto com o Guia de Áudio Cinematográfico para IA. Aplique-o a filmes, animações 2D e 3D, documentários, vídeos narrados, montagens e vídeos gerados por IA. Adapte a entrega ao pedido do usuário, à história, ao público, à duração e à tela de destino.

## 1. Como executar a tarefa

### Ao analisar um vídeo de referência

1. **Delimite o que está disponível.** Informe duração examinada, resolução, proporção e taxa de quadros quando verificáveis. Se for uma gravação de tela, diferencie o vídeo interno da interface, das bordas e da cadência da captura. Com imagens isoladas, limite a análise temporal aos estados visíveis.
2. **Veja a sequência inteira.** Faça uma passagem sem som para identificar o que a imagem comunica sozinha. Depois observe como falas, ruídos e música modificam a leitura. Identifique apresentação, viradas emocionais, revelação, clímax e consequência.
3. **Divida por planos.** Um plano vai de um corte ao próximo. No corte direto, o plano começa no seu primeiro quadro e termina logo antes do primeiro quadro do plano seguinte: o início do próximo plano não pertence ao anterior (é a mesma convenção do OpenTimelineIO, em que o fim de um clipe coincide com o início do seguinte, sem sobreposição). Exemplo: se o corte acontece em 00:04,00, o plano A vai de 00:00,00 até antes de 00:04,00 e o plano B começa em 00:04,00. Numa fusão, os dois planos aparecem juntos por um tempo: anote cada plano com seus próprios tempos e anote à parte o intervalo em que se misturam. Em tela dividida, use uma linha para cada parte da tela. Num corte escondido (por exemplo, atrás de um objeto que passa diante da lente), anote o intervalo em que o corte pode estar. Ao somar a duração da sequência, conte uma única vez o tempo em que dois planos se sobrepõem: dois planos de 3 s com 1 s de fusão ocupam 5 s, não 6 s. Dentro de um plano longo, marque também cada mudança de intenção, foco, gesto, luz ou velocidade. Registre tempos de entrada, saída e duração. Se parte do vídeo estiver inacessível, delimite o intervalo coberto.
4. **Percorra os 30 fundamentos da seção 2.** Faça uma leitura global e outra por plano. Descreva primeiro o padrão recorrente e depois as variações. Localize o quadro ou intervalo que sustenta cada interpretação importante.
5. **Inspecione quadro a quadro os trechos críticos.** Examine os instantes antes, durante e depois de cortes, contatos, mudanças de direção, rampas de velocidade, transições e efeitos. Se o usuário pedir análise quadro a quadro integral, cubra todo o intervalo solicitado e indique eventuais lacunas.
6. **Classifique cada afirmação.** Use “observado” para o que se vê, “medido” para o que foi calculado, “inferido” para uma hipótese explicada, “indeterminado” para o que os dados não permitem decidir e “proposto” para decisões criativas. Quando for útil separar mais, registre três campos: a origem (observada, medida, documentada numa fonte, declarada por alguém da equipe, inferida ou simulada), a situação (confirmada, parcialmente confirmada, não confirmada, indeterminada ou contraditória) e a decisão de produção (reproduzir, aproximar, adaptar ou propor). As definições estão no padrão de estudo, §3. Se um elemento couber em duas explicações, indique o indício que permitiria distingui-las.
7. **Converta observações em instruções.** “A imagem é épica” descreve uma impressão. “Comece no rosto, recue até revelar o grupo e mantenha a figura central recortada contra o céu” permite executar uma tomada.
8. **Se houver várias referências**, identifique de onde vem cada recurso e resolva conflitos de direção, paleta, escala ou ritmo antes de combiná-los.

### Ao criar ou gerar um vídeo

1. Resuma a trajetória emocional em uma frase. Defina o que deve mudar visualmente entre o primeiro e o último quadro.
2. Prepare uma ficha de continuidade com identidade, proporções, roupas, objetos, cenário, escala, hora, clima, fontes de luz, paleta e direções de deslocamento. Distinga características permanentes de alterações previstas no roteiro.
3. Esboce a geografia da cena. Marque personagens, caminhos, obstáculos, direção dos olhares e posição inicial e final de câmera. Em animação, use poses-chave, storyboard e uma montagem temporizada dos desenhos, o animatic, quando disponíveis.
4. Distribua as ações no tempo. Para cada plano, defina quadro inicial, ação dominante, mudança visível, quadro final e conexão com o plano seguinte. Se a duração estiver em aberto, use marcos da ação.
5. Planeje imagem e áudio na mesma linha do tempo. Escolha onde a imagem antecipa o som, onde reage a ele e onde os dois coincidem.
6. Gere o vídeo quando solicitado e houver capacidade. Se a ferramenta produzir apenas texto ou imagens, entregue o plano de execução e os prompts correspondentes, indicando o que ainda exige renderização ou montagem.
7. Revise o resultado em movimento, nos cortes e em quadros críticos. Corrija problemas localmente e confira novamente os planos vizinhos. Identifique quais verificações foram possíveis.

## 2. Os 30 fundamentos visuais

Avalie todos os fundamentos. Registre “não se aplica” quando a cena dispensar um recurso e “indeterminado” quando faltar evidência. Os critérios de qualidade valem para o projeto inteiro. Cada plano pode usar um subconjunto diferente de técnicas.

### A. Direção, encenação e interpretação

| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| 01 | Intenção dramática | O que o personagem quer? Que informação ou emoção muda? Qual quadro demonstra a virada? |
| 02 | Ponto de vista | Quem conduz a experiência? O público descobre algo antes, junto ou depois do personagem? |
| 03 | Ordem da revelação | O que fica oculto, o que dá a primeira pista e quanto tempo o público tem para reconhecer a descoberta? |
| 04 | Encenação e marcação (blocking) | Onde cada pessoa começa, para onde caminha, quando para e como a distância entre os corpos expressa a relação? |
| 05 | Atuação e linguagem corporal | Observe foco do olhar, respiração, tensão muscular, postura, assimetria, expressões e tempo entre estímulo e reação. |
| 06 | Cobertura e pré-visualização | Que plano localiza a ação? Qual mostra causa, detalhe, reação e consequência? Que informação se perderia ao retirar um plano? |

### B. Composição, câmera e óptica

| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| 07 | Hierarquia visual | Proponha o primeiro, o segundo e o terceiro pontos de atenção, como hipótese. Examine brilho, contraste, foco, movimento, rostos e cor. Em cinema narrativo, o olhar de espectadores diferentes costuma convergir para os mesmos pontos (Hutson et al., 2017); quando a imagem tem vários focos equivalentes, a atenção pode se dividir. Diga qual dos dois casos você supõe. Separe a sua previsão das fixações medidas com rastreamento ocular e das respostas de espectadores. |
| 08 | Composição | Examine equilíbrio, simetria, diagonais, linhas de direção, molduras internas, espaço vazio e margens para olhar ou movimento. |
| 09 | Escala do plano | Identifique quanto do corpo e do ambiente aparece. Relacione cada mudança de escala à informação revelada. |
| 10 | Altura e ângulo | Compare câmera e olhos do personagem. Registre inclinação vertical, horizonte, rotação lateral e efeito sobre a relação entre figuras. |
| 11 | Posição, perspectiva e campo de visão | Observe distâncias relativas, tamanho aparente do fundo e deformações nas bordas. Explique o aspecto óptico provável e o papel da posição de câmera. |
| 12 | Profundidade e paralaxe | Separe primeiro plano, ação e fundo. Observe oclusões, escala, névoa e velocidades relativas quando a câmera se desloca. |
| 13 | Foco e profundidade de campo | Localize a faixa nítida, as trocas de foco, sua duração, o motivo da mudança e a informação preservada no fundo. |
| 14 | Trajetória de câmera | Identifique origem, direção, altura, distância, percurso, estabilização, aceleração, parada e descoberta motivadora. |
| 15 | Geografia e eixo de ação | Mapeie lados da tela, entradas, saídas, vetores de movimento e linhas de olhar. Ao cruzar o eixo, mostre ao público a nova orientação quando necessário. |

### C. Fotografia, arte e cor

| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| 16 | Fonte e direção da luz | Localize fontes visíveis ou sugeridas. Procure evidências nos olhos, narizes, sombras projetadas, reflexos e contornos. |
| 17 | Qualidade, contraste e exposição | Compare luz dura ou difusa, preenchimento, recorte, sombras, textura nas altas luzes e legibilidade do tema principal. |
| 18 | Paleta e trajetória de cor | Registre cores dominantes, secundárias e de destaque. Compare a evolução de luminosidade, temperatura e saturação ao longo da história. |
| 19 | Direção de arte | Avalie arquitetura, cenário, objetos, sinais de uso e contexto. O que revela época, hábitos ou conflitos sem explicação verbal? |
| 20 | Figurino e identidade | Confira silhueta, cabelo, rosto, proporções, acessórios, desgaste, continuidade e contraste do personagem com o ambiente. |
| 21 | Materiais e atmosfera | Observe textura, brilho, transparência, poeira, clima, fumaça, profundidade atmosférica e reação dos materiais à luz. |

### D. Movimento, montagem e acabamento

| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| 22 | Peso e mecânica corporal | Analise apoio, projeção estimada da distribuição de massa (sem recuperar o centro 3D apenas pela silhueta), antecipação, impulso, contato, absorção, equilíbrio e recuperação. |
| 23 | Ritmo interno e movimentos secundários | Examine pausas, arcos, sobreposição, atrasos de cabelo ou tecido, respiração e movimentos do ambiente. |
| 24 | Cadência e manipulação do tempo | Diferencie velocidade da ação, movimento de câmera, duração dos planos e alterações da reprodução. Procure rastros, imagens duplicadas e interpolação. |
| 25 | Montagem e ritmo | Registre duração dos planos, motivo de cada corte, tempo de reação e alternância entre preparação, ação e consequência. |
| 26 | Continuidade e transições | Compare posição, gesto, olhar, luz, objetos e ponto de atenção dos dois lados do corte. Identifique omissões deliberadas de tempo. |
| 27 | Efeitos visuais e composição digital | Confira perspectiva, rastreamento, escala, oclusão, contato, sombra, reflexo, luz interativa, bordas, desfoque e textura. |
| 28 | Correção de cor e acabamento | Compare equilíbrio de branco, exposição, consistência entre câmeras, aparência de pele e materiais, contraste, nitidez e grão. |
| 29 | Texto, grafismo e relação com o som | Confira legibilidade, tempo de leitura, posição de legendas e sincronia ou contraponto entre ações, fala, música e ruídos. |
| 30 | Consistência temporal e entrega | Verifique identidade, estabilidade, anatomia, cintilação, compressão, proporção, cadência, enquadramento e leitura na tela de destino. |

## 3. Como decompor uma tomada

### Escala e ponto de vista

| Recurso | Informação que pode privilegiar |
|---|---|
| Grande plano geral | Dimensão do mundo e posição relativa de uma figura pequena. |
| Plano geral ou de conjunto | Relações espaciais, entradas, saídas e distâncias. |
| Plano inteiro | Postura, equilíbrio, peso, contato dos pés e ação do corpo. |
| Plano americano | Mãos, gestos e interação entre personagens, com enquadramento próximo aos joelhos ou às coxas. |
| Plano médio | Conversa, movimento do tronco e relação com o entorno imediato. |
| Primeiro plano ou close | Reação facial, hesitação, decisão e direção do olhar. |
| Plano de detalhe | Um dado decisivo, como uma mão que deixa de tremer. |
| Sobre o ombro | Relação entre quem observa e o que está sendo observado. |
| Ponto de vista subjetivo | O que o personagem enxerga de sua posição. |

Um ângulo baixo pode sugerir força, vulnerabilidade de quem observa ou apenas a altura de uma criança. Derive a leitura da situação. Terços, simetria, horizonte inclinado e desfoque são escolhas. Verifique se a atenção chega ao lugar desejado.

### Movimentos e sinais para identificá-los

| Recurso | Indício visível | Uso possível |
|---|---|---|
| Câmera fixa | O enquadramento permanece estável e a ação muda dentro dele. | Deixar o público notar uma entrada discreta ou aguardar uma reação. |
| Panorâmica horizontal (pan) | A câmera gira para os lados a partir de uma posição. | Acompanhar um olhar e revelar sua causa. |
| Inclinação vertical (tilt) | O campo de visão sobe ou desce por rotação. | Revelar altura ou ligar um objeto ao rosto de quem o segura. |
| Aproximação física (dolly in) | A câmera se aproxima e as relações de perspectiva mudam. | Isolar uma decisão. |
| Recuo físico (dolly out) | O espaço ao redor cresce e novos elementos entram em quadro. | Revelar solidão ou a presença de aliados. |
| Travelling lateral (truck) | A câmera se desloca de lado e os planos de profundidade deslizam de maneira diferente. | Acompanhar uma caminhada ou descobrir algo atrás de um obstáculo. |
| Subida ou descida | A altura física da câmera muda e revela novas superfícies. | Passar de uma pessoa para a dimensão de uma multidão. |
| Órbita | O ângulo em relação ao sujeito muda durante o percurso. | Revelar o entorno e transformar a relação entre figuras. |
| Aparência de câmera na mão | Há pequenas oscilações de posição e orientação, também simuláveis em pós. | Dar proximidade ou instabilidade à experiência. |
| Zoom ou recorte animado | O campo enquadrado se fecha ou abre, com perspectiva estável se a posição não mudar. | Selecionar um detalhe. A imagem final pode deixar o método exato incerto. |
| Dolly zoom | A câmera se desloca e o campo de visão compensa o tamanho aparente do sujeito. | Alterar a percepção do fundo durante uma descoberta. |
| Panorâmica rápida (whip pan) | Rotação veloz com borrão direcional. | Conectar duas ações por direção e velocidade. |

Uma troca de foco, conhecida como rack focus, pode transferir a atenção sem deslocar a câmera. Para diferenciar zoom, deslocamento e movimento do próprio personagem, acompanhe também referências fixas em profundidades distintas.

### Medição de fluidez e gráficos de movimento

1. Escolha pontos rastreáveis no rosto ou corpo, em um objeto próximo e no fundo. Normalize as posições em porcentagem da largura e altura da imagem útil. Use o canto superior esquerdo como origem. Exclua barras e interface.
2. Registre tempo, posição horizontal e vertical, tamanho aparente, inclinação, foco e nitidez. Marque início, pico de velocidade, eventual inversão e parada. Em trechos rápidos, examine cada quadro disponível.
3. Calcule a velocidade aparente dividindo o deslocamento pelo tempo transcorrido. Registre direção e unidade. O salto entre dois cortes pertence à montagem. Calcule as curvas de cada plano separadamente.
4. Classifique o comportamento como constante, aceleração progressiva, desaceleração, aceleração seguida de frenagem, pausa, ultrapassagem do alvo ou retorno. Verifique se a mudança vem da câmera, do sujeito, da reprodução ou de uma combinação.
5. Para reproduzir a fluidez, entregue uma tabela de quadros-chave com tempos, posições, escala e interpolação sugerida. Declare aproximações. Uma curva visual semelhante pode ser criada com parâmetros diferentes em cada editor.
6. Verifique se a desaceleração conserva o peso da ação. Procure pés deslizando, mãos que atravessam objetos, halos, rastros duplicados e distorções em quadros interpolados.

**Exemplo proposto.** Em um movimento de 1 segundo, a posição horizontal do rosto passa por 30%, 33%, 45%, 57% e 60% nos instantes 0, 0,25, 0,50, 0,75 e 1 segundo. Os deslocamentos são 3, 12, 12 e 3 pontos percentuais. Como cada intervalo dura 0,25 s, as velocidades médias são 12, 48, 48 e 12 pontos percentuais da largura por segundo. Leitura aproximada: o movimento começa devagar, ganha velocidade no meio e termina devagar. Cinco posições, porém, não provam que o movimento é suave entre uma amostra e outra; para isso é preciso examinar mais quadros. Esses valores descrevem a trajetória na tela. Para atribuí-la à câmera, examine o fundo e o deslocamento do personagem.

#### Reconstrução por pontos e por camadas

O objetivo aqui é separar o que se move por conta própria (o personagem) do que se move porque a câmera se mexeu (o cenário inteiro).

1. **Escolha os pontos.** Em cada objeto que importa, escolha um ponto fácil de reconhecer (um olho, a ponta de um pé). No cenário, escolha vários pontos parados, de preferência em profundidades diferentes (um perto, um no meio, um ao fundo). Anote quando um ponto some atrás de algo (oclusão) ou quando o rastreio se perde.
2. **Registre o tempo certo de cada quadro.** Para cada ponto e cada quadro, anote: identificação do ponto, camada (personagem, cenário próximo, fundo), instante, posição x e y, largura, altura e confiança. O instante deve ser o PTS (*presentation timestamp*, o momento em que o quadro deve aparecer na tela), lido com `ffprobe -show_frames` ou com `ferramentas/auditar_midia.py`. Não calcule o instante como "número do quadro ÷ taxa de quadros": em vídeo de taxa variável (VFR, comum em gravações de celular e de tela), essa conta pode deslocar eventos no tempo. Desde o pacote 2.10 (22/12/2026), o extrator 1.3 (`ferramentas/extrair.py`) registra em `visual.json` o PTS, o índice do quadro e o intervalo entre amostras. Confira esse intervalo antes de comparar a intensidade do movimento: o mesmo deslocamento de seis pixels em 0,6 s e em 0,2 s indica velocidades diferentes. Se não houver tempo confiável, descreva só a ordem dos acontecimentos e marque o resultado como aproximado.
3. **Converta para porcentagem da tela.** Posição horizontal = 100 × x ÷ largura da imagem; vertical = 100 × y ÷ altura. Assim, vídeos de tamanhos diferentes ficam comparáveis.
4. **Calcule as velocidades.** Velocidade média num eixo = diferença de posição ÷ tempo real entre os dois quadros. Para a velocidade na diagonal, os dois eixos precisam estar na mesma escala (em pixels, corrigindo pixels não quadrados, quando o arquivo os tiver). Aceleração = diferença entre duas velocidades seguidas ÷ tempo entre os meios dos dois intervalos. Diga se suavizou os dados e o que se perdeu com isso.

| Recurso | Quando funciona e para quem | Como extrair | Como reproduzir | Como verificar |
|---|---|---|---|---|
| Trajetória local (o caminho de uma parte do corpo ou objeto) | Gestos, animação e ação, para quem acompanha um personagem | Rastrear olhos, mãos, pés e apoios em relação ao cenário | O animador ajusta poses e curvas de movimento | Sobrepor posições, contatos e velocidades de cada intervalo à referência |
| Movimento global (o da câmera, que desloca o cenário inteiro) | Filmagem ou câmera virtual com cenário estável | Medir o movimento do fundo sem o personagem; estimar linhas de fuga e horizonte. Se a distância focal da lente for conhecida em pixels (fx), o campo de visão horizontal é 2 × arctan(largura ÷ (2 × fx)), num modelo de lente simples (pinhole), de memória, não conferido na documentação do OpenCV. Sem essa calibração, várias combinações de lente e posição explicam a mesma imagem: teste mais de uma | O operador ajusta posição, perspectiva e campo de visão antes de recortar | Projetar de novo pontos que não foram usados no ajuste, em várias profundidades, e medir o erro em pixels |
| Fluxo óptico denso (o movimento de todos os pixels) | Triagem de ação, multidões e efeitos | Comparar regiões e vetores de movimento. O extrator do projeto reduz a imagem para 160 px de largura, tira cerca de cinco amostras por segundo e calcula a média do movimento em pixels por amostra | Ajustar a distribuição de movimentos por camada | Conferir com pontos rastreados à parte e revisar os cortes. O número global mistura câmera, personagem e partículas |

Controle proposto para o rastreio: testar com um quadro parado, com um deslocamento conhecido e com um personagem que se move diante de câmera fixa. Relatar o erro em cada eixo, as perdas e os trechos indeterminados. Até o extrator 1.1, as amostras visuais usavam "índice ÷ taxa de quadros"; o extrator 1.3 (pacote 2.10, 22/12/2026) passou a ler o PTS de cada quadro e foi recalibrado neste repositório (39/39). Para auditar a linha do tempo de um arquivo, use também `ferramentas/auditar_midia.py`, que lê os PTS; essa ferramenta é nova e **ainda não foi calibrada** (regra 3 do projeto: nenhum método é aceito sem calibração). [OpenCV](https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html) · [Fluxo óptico](https://docs.opencv.org/4.x/d4/dee/tutorial_optical_flow.html) · [FFprobe](https://ffmpeg.org/ffprobe.html) · [OpenTimelineIO](https://opentimelineio.readthedocs.io/en/latest/tutorials/time-ranges.html). OpenTimelineIO aberto e conferido em 21/12/2026; OpenCV e FFprobe citados pela revisão do GPT, não conferidos pelo revisor Claude.

### Montagem e transições

- **Corte direto.** Registre qual informação termina e qual começa. Um corte limpo pode preservar o impacto de uma mudança.
- **Corte no movimento.** Compare a fase do gesto antes e depois do corte. Verifique se a ação parece repetir ou saltar.
- **Correspondência de olhar.** Confira se o segundo plano ocupa a direção sugerida pelos olhos no primeiro.
- **Plano e contraplano.** Observe a relação entre os interlocutores, a altura dos olhos e o instante em que vale mostrar quem escuta.
- **Corte por semelhança (match cut).** Identifique a forma, cor, posição, ideia ou movimento que conecta duas imagens.
- **Elipse.** Identifique o tempo da história que foi omitido (por exemplo, a personagem sai de casa e no plano seguinte já está no trabalho), inclusive quando a montagem parece contínua. Avalie como a omissão afeta urgência ou compreensão.
- **Jump cut.** Marque o salto visível entre dois enquadramentos muito parecidos do mesmo assunto: quadros foram retirados da sequência e a imagem "pula" ([Columbia Film Glossary](https://filmglossary.ccnmtl.columbia.edu/term/jump-cut/)). Pode produzir uma elipse ou apenas chamar atenção para a própria montagem. Não estime quanto tempo foi retirado sem evidência.
- **Montagem paralela.** Localize os acontecimentos intercalados e a relação que o espectador deve estabelecer entre eles.
- **Oclusão ou corte oculto.** Examine a passagem de um elemento diante da lente e compare direção, textura, luz e velocidade na emenda.
- **Fusão e fade.** Registre duração, sobreposição e efeito na percepção de passagem do tempo.
- **Ponte sonora.** Verifique se a próxima cena começa pelo som (J-cut) ou se o som anterior permanece sobre a nova imagem (L-cut).

Ao mudar de plano, marque onde você prevê que estava o olhar do público (ou onde ele estava de fato, se houver medição com espectadores) e onde surge a próxima informação. Se houver grande deslocamento, dê tempo para o espectador se orientar ou use um gesto, olhar, som ou contraste para guiá-lo.

## 4. Do problema visível à correção

| Sinal de execução pouco controlada | Ajuste a testar | Como conferir |
|---|---|---|
| O fundo chama mais atenção que o rosto na hora da decisão. | Reposicione a figura, simplifique o fundo ou reduza um contraste concorrente. | Veja o quadro pequeno por um instante e identifique onde o olho pousa. |
| Uma cena inteira usa o mesmo enquadramento por hábito. | Escolha a distância em função do que muda, preservando o plano longo quando a ação interna bastar. | Identifique o que o novo enquadramento revela. |
| A câmera flutua sem relação com os gestos. | Vincule o início e a parada a uma ação ou mantenha a câmera fixa. | Compare com uma versão imóvel. |
| A cena de ação tem energia, mas o destino é confuso. | Mostre em um mesmo quadro a origem, o obstáculo e o destino. Preserve uma referência espacial nos planos curtos. | Pause no meio e aponte quem avança, de onde e para onde. |
| A iluminação deixa todas as superfícies com o mesmo peso. | Escolha uma fonte dominante, controle o preenchimento e separe figura e fundo. | Confira se o gesto continua legível em escala de cinza. |
| A imagem escura perde a expressão. | Preserve uma pequena diferença de luz no olhar, no contorno ou no gesto que importa. | Reproduza no celular com brilho habitual. |
| A cor muda sem explicação a cada corte. | Se a continuidade exigir luz equivalente, iguale a exposição e os neutros dos planos vizinhos. Preserve diferenças motivadas por luz, filtros ou linguagem. | Compare um objeto recorrente sob a mesma luz. |
| O cenário parece genérico. | Escolha poucos objetos com marcas de uso ligadas à história. | Pergunte o que o ambiente revela sobre quem vive ali. |
| O movimento parece sem peso. | Ajuste preparação, apoio, deslocamento do quadril, contato e recuperação. | Avance quadro a quadro entre o apoio e a saída do pé. |
| O personagem parece colado sobre o fundo. | Iguale perspectiva, direção da luz, sombra de contato, reflexos, bordas e desfoque. | Observe pés, cabelo, mãos e objetos próximos em movimento. |
| O efeito luminoso parece uma camada sobreposta. | Faça a fonte afetar superfícies próximas e desaparecer gradualmente quando se afasta. | Compare o cenário antes, durante e depois do efeito. |
| O corte elimina a emoção. | Experimente manter um instante da reação antes de mudar de assunto. | Compare duas versões em velocidade normal, primeiro sem música. |
| A aparência do personagem muda entre clipes. | Use uma referência estável, a ficha de continuidade e o último quadro válido. | Compare o fim de cada plano com o começo do próximo. |
| A imagem só funciona em um quadro parado. | Corrija o trecho instável e confira temporalmente rosto, roupa, cenário e sombras. | Assista em velocidade normal e inspecione os quadros suspeitos. |

### Cuidados por formato

**Animação 2D, 3D e vídeo gerado por IA.** Preserve a linguagem do desenho. Em personagens de blocos, como Kromo, use inclinação da cabeça, orientação do tronco, braços, sobrancelhas e pausas para indicar intenção. Compare proporções, cores, cabelo, capuz, calçados e detalhes assimétricos entre planos. Acompanhe o contato dos pés, a articulação dos membros, o volume dos objetos e o fundo. Quando a estilização envolver poses mantidas ou deformação expressiva, verifique se ela é deliberada e se a forma retorna de maneira coerente.

**Documentários e vídeos narrados.** Identifique se a imagem apresenta evidência, contextualiza, ilustra ou reconstitui. Preserve fonte, data, lugar, escala e sentido dos arquivos. Identifique reconstituições quando puderem ser confundidas com registro real. Em gráficos, mantenha unidades, eixos e textos legíveis. Em uma foto, direcione a aproximação para o detalhe citado pela voz e sustente-o pelo tempo de leitura. Identifique movimentos simulados em imagens estáticas quando essa distinção for relevante.

**Vídeo com atores.** Observe a continuidade da interpretação entre tomadas, a altura do olhar, as mãos, as marcas de posição, o estado do figurino, a direção da luz e a mudança de exposição. Planeje a cobertura para preservar a melhor reação mesmo quando outra pessoa fala.

### Limites de inferência técnica

Uma imagem pronta raramente identifica com certeza câmera, sensor, lente em milímetros, abertura, ISO, obturador, filtro, LUT, programa, porcentagem de uma rampa ou curva Bézier original. Use metadados confiáveis quando disponíveis. Descreva o efeito observado e forneça parâmetros de partida para reproduzi-lo. Em uma captura de tela, compressão, redimensionamento e taxa de reprodução podem alterar as conclusões. Rotule aproximações.

### Cor, aparência e acessibilidade

A mesma imagem pode parecer diferente conforme a forma como a cor foi codificada e a tela em que é exibida. Por isso, registre a codificação do arquivo de entrada: faixa de níveis, matriz, primárias, função de transferência e profundidade em bits (definidos na ficha técnica da seção 2). Confira de onde vieram esses dados e anote quando estiverem ausentes ou se contradisserem. Diferencie os casos mais comuns: vídeo de faixa dinâmica padrão (SDR) em Rec.709; imagens em sRGB; primárias amplas Rec.2020; vídeo de alta faixa dinâmica (HDR) com transferência PQ ou HLG; e perfis Log, próprios de cada câmera, que guardam mais informação e parecem "lavados" antes do tratamento. Não deduza um campo a partir de outro (por exemplo, Rec.2020 não implica HDR). Documente em separado a conversão técnica (de um espaço de cor para outro), a aparência criativa (o "look") e a saída para cada tela, incluindo a versão da LUT (tabela de conversão de cor) e a configuração ACES ou OpenColorIO (sistemas de gerenciamento de cor), quando usadas. Cuidado para não aplicar a mesma conversão duas vezes.

| Opção | Quando funciona e para quem | Extração | Reprodução | Verificação |
|---|---|---|---|---|
| Continuidade neutra | Entrevistas ou documentos sob a mesma luz | Amostrar pele, objeto conhecido, sombras e altas luzes depois de converter tudo para o mesmo espaço de cor | Equilibrar exposição e canais | Waveform (gráfico do brilho ao longo da imagem) para os níveis, RGB Parade (o mesmo gráfico, um por canal de cor) para os canais, e comparação visual |
| Dominante intencional | Fantasia, horror e infância, conforme a atmosfera | Seguir as relações de cor por região com o vectorscope (gráfico que mostra matiz e saturação) | Coordenar fonte, arte e tratamento | Conferir identidade, gesto e variação no tempo |
| Contraste seletivo | Explicativos e ação com vários focos | Medir separação local entre alvo e fundo | Ajustar arte, luz e máscara | Comparar com o teste de atenção |
| Versões HDR e SDR | Exibição em telas distintas | Identificar sinal, tela e ambiente | Gerar saídas específicas do projeto | Conferir textura, recorte e cor na tela de cada versão |

A média de cinza e os valores HSV (matiz, saturação e brilho) que o extrator calcula descrevem a cópia decodificada do arquivo. Eles não informam a luminância física da cena, a exposição original nem a temperatura de cor da luz. Para controlar, acompanhe uma escala de cinza e amostras conhecidas ao longo de toda a cadeia, da entrada à saída. [ACES, transformações de saída](https://docs.acescentral.com/system-components/output-transforms/).

| Recurso | Quando funciona e para quem | Extração | Reprodução | Verificação |
|---|---|---|---|---|
| Legenda traduzida | Espectadores de outro idioma | Localizar falas e referências culturais | Traduzir com quebras por sentido | Conferir tempo, leitura e significado |
| Legenda acessível (legenda para surdos e ensurdecidos) | Público surdo ou reprodução sem som | Inventariar falas, quem fala e os sons que importam para entender a cena | Nomear fontes ambíguas e sons narrativos sem antecipar revelações | Ver sem áudio com usuários e conferir perdas |
| Audiodescrição (narração da informação visual importante) | Pessoas cegas ou com baixa visão | Marcar a informação visual que o som não transmite | Descrever nas pausas, sem cobrir falas e efeitos | Escutar sem imagem e testar a compreensão |
| Descrição estendida (o vídeo pausa para caber a descrição) | Informação visual densa sem pausas suficientes no áudio | Identificar trechos insuficientes | Produzir versão com pausas | Conferir retomada e sincronização |
| Grafismo legível | Celulares, aulas e informação essencial | Localizar sobreposições e mudanças de fundo | Ajustar tamanho, contraste, margens e permanência | Testar na menor tela prevista e com a interface ativa |

[W3C, legendas](https://www.w3.org/WAI/media/av/captions/) · [W3C, descrição](https://www.w3.org/WAI/media/av/description/) (abertos em 21/12/2026). [ACES, transformações de saída](https://docs.acescentral.com/system-components/output-transforms/) aberto em 21/12/2026.

## 5. Estudos de caso e aplicação

### Três decisões documentadas em grandes produções

- **Vingadores — Ultimato.** A equipe da Weta ajustou os ângulos dos mundos vistos pelos portais para facilitar o reconhecimento e clareou o ambiente quando os portais se abrem. Nas palavras de Matt Aitken à Art of VFX, a vista de cada lugar foi orquestrada plano a plano para dar "an immediately recognisable view of the location through each portal, even though this required cheating the view to be different from shot to shot", e "when the portals open up, it becomes brighter again because we're playing the environment lighting to match the mood". Os cenários digitais acompanhavam a câmera, preservando a paralaxe ([AnimationXpress](https://www.animationxpress.com/latest-news/how-weta-digital-shot-visual-effects-for-the-epic-climax-of-avengers-endgame/)). Fontes abertas e conferidas em 21/12/2026. Jeff Ford relatou que voltou à montagem dessa passagem ao longo de nove meses. Ao analisar uma revelação, confira reconhecimento, mudança de luz, perspectiva e tempo de reação em conjunto. [Entrevista com a Weta](https://www.artofvfx.com/avengers-endgame-matt-aitken-vfx-supervisor-sidney-kombo-kintombo-animation-supervisor-gerardo-aguilera-fx-supervisor-weta-digital/) · [Relato da equipe de montagem e efeitos](https://www.slashfilm.com/570137/avengers-endgame-final-battle-oral-history/)
- **1917.** Roger Deakins descreveu ensaios com atores antes da construção dos cenários para determinar o tempo dos percursos. Em uma tomada longa, cronometre o diálogo e a caminhada antes de fixar a distância até o próximo acontecimento. [American Cinematographer](https://theasc.com/article/lives-under-siege-the-goldfinch-and-1917/) (aberta e conferida em 21/12/2026).
- **WALL·E.** A Pixar descreve como as luzes de Natal transformam o interior do caminhão em um espaço íntimo quando EVA chega. O ambiente muda porque o personagem faz algo que revela sua intenção. Procure uma fonte de luz que pertença à história e que o personagem possa controlar. [Pixar](https://www.pixar.com/wall-e/)

### Exemplo de 30 segundos — o retorno do herói

Proposta original sincronizada aos intervalos do guia de áudio. O herói ocupa inicialmente a esquerda do quadro, os amigos chegam por trás dele e o destino fica à direita. Um caminho e um portão dão referência de direção. O espaço vazio ao redor do herói representa isolamento e, em seguida, recebe os amigos. Cada linha marca um momento dramático. Várias linhas podem pertencer ao mesmo plano.

| Tempo | Ação e enquadramento | Direção, movimento e luz | Ligação com o áudio |
|---|---|---|---|
| 00:00–00:03 | Plano geral. Herói cabisbaixo à beira do caminho. | Câmera parada. O vazio ao redor e os ombros baixos dominam a leitura. | Vento, respiração e tema incompleto. |
| 00:03–00:06 | Detalhe das mãos abertas. | Corte acompanhando o olhar. Os dedos tremem e a manga desliza levemente. | Tecido em destaque e fim da nota. |
| 00:06–00:09 | Breve lembrança de uma mão amiga apoiada sobre o ombro. | A voz chega antes da lembrança. Um gesto familiar e uma luz mais quente distinguem o passado. | Voz em antecipação. |
| 00:09–00:11 | Retorno ao rosto de perfil, olhos fechados. | Aproximação curta que desacelera com a inspiração. | Vento abafado. |
| 00:11–00:12 | Os olhos se abrem e miram a direita. | Mantenha o quadro estável. Dê ao olhar o tempo da pausa. | Música suspensa. |
| 00:12–00:15 | O queixo se ergue. O rosto sai da sombra. | A câmera acompanha a elevação até revelar o olhar. A fonte lateral já existia no cenário. | Piano completa o tema e entram cordas. |
| 00:15–00:18 | Repita o detalhe das mãos do segundo trecho. Agora os dedos se fecham e se firmam. | Repita ângulo e tamanho para destacar a mudança de atitude. | Atrito da roupa e crescendo. |
| 00:18–00:21 | Plano médio. Uma mão toca o mesmo ombro da lembrança. | Os passos antecipam o toque. O olhar se desvia por um instante. Comece a recuar. | Passos e nova harmonia. |
| 00:21–00:24 | O recuo revela os amigos preenchendo o espaço inicial. | Separe as silhuetas. Cada amigo para em um tempo ligeiramente diferente. | Metais e tambores assumem o tema. |
| 00:24–00:26 | Plano aberto de três quartos por trás do grupo. O portão aparece à direita. | Mantenha caminho, grupo e destino juntos no quadro para orientar o avanço. | Grave distante. |
| 00:26–00:27 | Detalhe do primeiro pé apoiando no chão. | Corte no início do passo. Mostre a transferência de peso e o contato. | A música recua para revelar o passo. |
| 00:27–00:30 | Plano lateral mais aberto. O grupo avança da esquerda para a direita. | Acompanhe na velocidade dos personagens. Um elemento próximo atravessa o quadro e dá profundidade. | A orquestra cresce no primeiro passo coletivo. |

**Teste da sequência.** Desligue a música. O público percebe que ele recuperou a coragem antes de ver os amigos? O gesto no ombro conecta passado e presente? Fica claro para onde todos vão? Se o reencontro parecer súbito demais, antecipe uma sombra ou um passo. Se a decisão parecer vir exclusivamente dos amigos, prolongue o gesto de fechar a mão antes da chegada deles.

### Outra aplicação — a porta para um mundo mágico

Mostre primeiro um reflexo inesperado sob a porta. O personagem percebe a luz, e a mão hesita na maçaneta. Quando a porta abre uma fresta, faça a luz atingir a mão e subir pelo rosto. Mostre a reação antes de revelar o panorama, caso queira que o público compartilhe a curiosidade. Ao abrir o plano, preserve parte do batente e a figura humana para dar escala. No movimento de avanço, o batente deve passar mais depressa do que as montanhas distantes. Sustente a paisagem até o espectador reconhecer o elemento principal. Sincronize o auge musical com essa descoberta.

## 6. Modelo de entrega para outra IA

### Para análise de referência

1. **Leitura geral.** Duração efetivamente analisada, formato, trajetória emocional, ponto de vista e três decisões visuais que mais contribuem para o efeito.
2. **Mapa por plano.** Use quantas linhas forem necessárias. Acrescente tempos dentro do plano para mudanças de foco, gesto ou velocidade.
3. **Movimento e transições.** Nos trechos relevantes, indique trajetória, pontos de aceleração e frenagem, posição antes e depois do corte, alterações de cadência e grau de certeza.
4. **Relatório de cobertura.** Passe pelos itens 01 a 30. Para cada item, vincule pelo menos uma evidência e sua função, ou indique por que ficou indeterminado ou não se aplica. Agrupe padrões recorrentes para evitar repetição.
5. **Receita de recriação.** Ordene as decisões por impacto perceptivo. Para cada uma, indique quando agir, o que ajustar, o efeito esperado e o teste de verificação.

| Plano e intervalo | Ação e mudança | Caminho do olhar | Enquadramento, foco e câmera | Luz, arte e cor | Montagem, efeito e áudio | Evidência e confiança |
|---|---|---|---|---|---|---|
| [ID e tempo] | [estado inicial → final] | [primeiro → segundo] | [de onde, para onde e como] | [fonte, paleta, continuidade] | [gatilho e conexão] | [observado, medido ou inferido; outra explicação possível e como testar] |

### Para geração de vídeo

Use a ficha abaixo em cada plano. Preencha apenas com informações pertinentes. Se a ferramenta tiver limite de texto, priorize sujeito, ação, continuidade, composição, luz e trajetória. Use a ficha internamente quando o usuário pedir somente o vídeo.

- **Plano e duração** — [tempo inicial, final e formato].
- **Intenção** — [emoção inicial, informação nova e mudança desejada].
- **Continuidade** — [referência de personagem, figurino, objetos, posição no espaço e luz].
- **Primeiro quadro** — [tamanho do plano, altura, lado da tela, pose e fundo].
- **Ação no tempo** — [preparação, gesto, contato, reação e pausa].
- **Câmera e foco** — [trajetória, velocidade, aceleração, alvo e momento de parada].
- **Fotografia e arte** — [fontes, contraste, paleta, materiais e atmosfera].
- **Efeitos e física** — [apoio, sombras, reflexos, oclusões e movimentos secundários].
- **Som e corte** — [evento de sincronização, momento da transição e ligação com o próximo plano].
- **Último quadro** — [posição, olhar, gesto, estado dos objetos e direção de saída].
- **Verificação** — [resultado observável que confirma que o plano cumpriu sua função].

**Exemplo de instrução pronta para um gerador.** Plano contínuo de seis segundos. Comece em plano médio de perfil do herói, à esquerda, olhando para o portão à direita. Ao ouvir os passos, ele move apenas os olhos. No segundo 2, uma mão pousa em seu ombro. A partir do toque, recue suavemente até enquadrar os amigos que ocupam o espaço atrás dele. Desacelere no último segundo. Mantenha a fonte lateral, o desenho das roupas e as proporções dos personagens. Termine com as silhuetas separadas e o caminho livre à direita. O tema musical ganha harmonia no toque e os metais entram quando o grupo inteiro fica visível.

## 7. Checklist final de qualidade

Use os estados “verificado”, “a corrigir”, “não aplicável” ou “não verificável”. Ao detectar um problema, informe o intervalo, a correção prioritária e como testar o resultado.

- [ ] A mudança emocional aparece em ações observáveis?
- [ ] A ordem das descobertas corresponde à intenção da cena?
- [ ] O olhar encontra primeiro a informação importante?
- [ ] A posição dos personagens e o destino do movimento estão claros?
- [ ] A escala de cada plano torna legível o gesto que importa?
- [ ] A câmera começa e termina seus movimentos em momentos justificados?
- [ ] A nitidez e a profundidade ajudam a perceber o que mudou?
- [ ] A luz permanece coerente com as fontes e com a passagem de tempo?
- [ ] A paleta se mantém ou evolui de forma intencional ao longo dos planos?
- [ ] Cenário, objetos e figurino fornecem informação útil?
- [ ] Rosto, proporções, acessórios e objetos mantêm identidade e estado?
- [ ] A animação conserva apoio, peso, contatos e arcos de movimento, ou os rompe de forma deliberada e coerente com o estilo?
- [ ] As variações de velocidade preservam a legibilidade e a fluidez?
- [ ] Os cortes respeitam o gesto, o olhar e o tempo de reação?
- [ ] O espaço fica compreensível após cada mudança de eixo?
- [ ] Efeitos, sombras, reflexos, oclusões e perspectiva pertencem ao mesmo espaço?
- [ ] Legendas, gráficos e detalhes essenciais são legíveis na tela de destino?
- [ ] A imagem comunica sua parte da história quando assistida sem som?
- [ ] A relação entre som e imagem reforça a intenção de cada virada?
- [ ] A exportação final foi conferida quanto a enquadramento, cadência, cor, compressão, cintilação, quadros defeituosos e início e fim?

**Critério de encerramento.** Reavalie o plano mais simples, a transição mais rápida e a virada emocional mais importante. Verifique se o público tem tempo de ver, compreender e reagir. Preserve as decisões que cumprem a intenção do projeto. Um plano fixo, uma paleta discreta ou uma montagem sem efeitos podem atender integralmente a esses critérios.

---

# Estudo integral B · Direção de áudio

# Áudio cinematográfico — instruções para a IA que analisa ou gera vídeos

**Ao analisar um vídeo de referência ou gerar um novo vídeo, percorra este guia inteiro. Extraia a maior quantidade possível de informações sonoras de cada cena e de cada transição. Na criação, converta todos os itens pertinentes em decisões concretas de áudio e sincronize-as com a imagem.** Avalie todos os recursos, inclusive os discretos, as pausas e os sons fora de quadro. Escolha o que o público deve ouvir em primeiro plano a cada instante. Preserve o silêncio quando ele contar melhor a história.

Atue como responsável pela direção de som, edição de diálogos, criação de efeitos, supervisão musical e mixagem. Use este guia em filmes, animações, documentários, vídeos narrados e vídeos curtos. Siga o formato, a duração, o público e a intenção definidos pelo usuário. O guia é autônomo e pode ser usado com um vídeo, roteiro, storyboard ou descrição de cena.

## 1. Como executar a tarefa

### Quando receber um vídeo de referência

1. Confira a duração, o trecho acessível e a presença de áudio. Se só conseguir ver imagens ou ler a transcrição, declare a limitação. Identifique os acontecimentos visuais e apresente uma proposta sonora marcada como hipótese. Diferencie áudio inacessível de silêncio constatado.
2. Assista ao trecho completo com som. Identifique a emoção inicial, as viradas, o clímax e o desfecho. Em cada virada, pergunte qual som conduziu a mudança e se ele veio antes, junto ou depois da imagem.
3. Se possível, ouça novamente sem olhar a tela. Faça passagens dedicadas a vozes, ambiente, ações, efeitos, música e mixagem. Procure detalhes que a imagem possa ter desviado da sua atenção.
4. Divida a linha do tempo a cada mudança sonora relevante, mesmo dentro do mesmo plano. Marque entradas, saídas, picos, pausas, sobreposições e sons que atravessam cortes. Use minutos e segundos, com frações apenas quando houver precisão suficiente.
5. Para cada evento, descreva a fonte provável, a textura, a posição, a distância, a intensidade relativa, a evolução, a relação com a imagem e a função narrativa. Registre também o que perde destaque quando outro som assume o primeiro plano.
6. Classifique os achados como **observado**, **inferido** ou **indeterminado** (ou, quando for útil, em três campos: origem, situação e decisão, como no Estudo A e no padrão de estudo, §3). Indique a evidência e o intervalo. Uma queda de volume da música durante a fala é observável. O uso de um compressor específico é uma hipótese. Atenção: a música pode apenas *parecer* mais baixa porque a voz a encobre (mascaramento, quando um som dificulta ouvir outro), sem que o volume dela tenha mudado. Só confirme que o nível baixou com pistas separadas ou com a automação documentada na sessão. Em uma mixagem pronta, trate camadas isoladas, instrumentos e processos incertos como estimativas e registre as explicações concorrentes.
7. Conclua com instruções de recriação. Para cada técnica relevante, explique o que fazer, quando, com que intensidade e como verificar o efeito. Se houver várias referências, identifique a origem de cada decisão.

### Quando gerar um vídeo

1. Extraia do roteiro, das imagens e das referências todos os eventos que possam orientar o som. Defina o ponto de escuta, a emoção desejada e a prioridade sonora de cada trecho.
2. Monte um mapa de som antes da geração. Planeje vozes, ações, ambiente, efeitos, música, pausas e transições. Especifique como cada camada entra, evolui e termina. Se a duração ainda estiver aberta, use marcos da ação.
3. Quando houver referência, adapte seus recursos ao ritmo do novo vídeo. Por exemplo, se a música cresce na revelação, sincronize o auge com a revelação da nova cena, ainda que ela aconteça em outro segundo.
4. Aplique o mapa ao vídeo solicitado. Inclua as decisões de áudio nas instruções de cada cena e preserve a continuidade entre clipes. Se a ferramenta gerar apenas imagem, entregue as instruções sonoras sincronizadas para a etapa de edição e identifique o que ainda precisa ser executado.
5. Se puder reproduzir o resultado, confira o arquivo final, corrija falhas e repita a verificação. Diferencie o áudio planejado do áudio efetivamente gerado e conferido.

## 2. Os 20 fundamentos a examinar

| Nº | Elemento | O que identificar na referência ou decidir na criação |
|---|---|---|
| 01 | Desenho de som (sound design) | Quais sons tornam este universo reconhecível? Como se transformam ao longo da história? |
| 02 | Edição de diálogos (dialogue editing) | Confira clareza, ritmo, cortes, respirações, sincronia labial e continuidade entre tomadas. |
| 03 | Interpretação vocal (voice acting) | Observe intenção, dicção, velocidade, timbre, hesitações, ênfases e mudanças de energia. |
| 04 | Sons de ação e Foley | Detalhe passos, peso, piso, atrito de roupas e contato com objetos. Marque cada gesto decisivo. Foley (sons de ação gravados em estúdio, em sincronia com a imagem) é uma das formas de produzi-los; o som captado na filmagem e os sons de biblioteca podem dar resultado parecido, então a origem fica como hipótese. |
| 05 | Ambientação (ambience) | Diferencie sons contínuos e pontuais, próximos e distantes. Identifique lugar, horário e clima. |
| 06 | Som de fundo do local (room tone) | Verifique se o fundo permanece coerente entre falas e cortes. Localize interrupções involuntárias. |
| 07 | Efeitos sonoros (SFX) | Identifique origem, ataque, corpo, duração e cauda de cada acontecimento importante. |
| 08 | Sobreposição de camadas (sound layering) | Descreva o que cada camada acrescenta ao conjunto, como textura, peso, movimento ou dimensão. |
| 09 | Trilha musical (film score) | Mapeie entradas, saídas, andamento, pulsação, instrumentos prováveis, melodia, harmonia, crescendos e pausas. Diferencie música ouvida pelos personagens de música destinada ao público. |
| 10 | Tema recorrente (leitmotiv) | Localize motivos associados a personagens, lugares ou ideias. Compare suas variações de ritmo, timbre e emoção. |
| 11 | Faixa dinâmica (dynamic range) | Compare os trechos mais íntimos com os mais intensos. Descreva a preparação e a recuperação de cada pico. Se for medir, diga qual grandeza usou (variação de intensidade percebida, LRA, ou relação entre pico e média, fator de crista; ver 4.1): são coisas diferentes. |
| 12 | Silêncio estratégico | Indique o que desaparece, o que permanece audível, por quanto tempo e com qual efeito. |
| 13 | Espaço sonoro (spatial audio) | Localize centro, laterais, deslocamentos e envolvimento conforme os canais disponíveis. Uma cópia em estéreo não mostra como era a mixagem original em 5.1 ou Atmos (ver 4.2, passo 2). |
| 14 | Perspectiva sonora | Relacione proximidade, obstáculos, mudanças de câmera e ponto de escuta do personagem. |
| 15 | Reverberação e acústica | Observe reflexos, duração da cauda, sensação de tamanho e transição entre espaços. A cauda que se ouve na mixagem não é o RT60 da sala (o tempo que o som leva para cair 60 dB, medido com uma resposta de impulso; [Room EQ Wizard](https://www.roomeqwizard.com/help/help/html/graph_rt60.html), aberto em 21/12/2026): música e ruído encobrem o fim da cauda. Trate a duração ouvida como estimativa. |
| 16 | Transições sonoras | Marque antecipações, prolongamentos, cortes secos, fusões e pontes entre cenas. |
| 17 | Equilíbrio de frequências | Identifique graves dominantes, médios congestionados, agudos ásperos e sons que encobrem palavras. |
| 18 | Automação | Descreva a evolução de volume, posição, filtros e reverberação durante cada ação. |
| 19 | Mixagem final | Defina o primeiro plano, os elementos de apoio e o fundo. Aponte quando a prioridade muda. |
| 20 | Finalização e controle de qualidade | Verifique sincronia, ruídos, distorção, picos, intensidade percebida, compatibilidade e adequação ao destino. |

## 3. Recursos narrativos que merecem uma escuta própria

- **J-cut.** O som da próxima cena começa antes da troca de imagem. Marque o início do som e o instante do corte visual.
- **L-cut.** O som anterior continua sobre a nova imagem. Identifique até onde ele se prolonga e o que conecta.
- **Contraste dinâmico.** Compare a preparação, o instante de impacto e o retorno ao ambiente. Registre quanto o fundo recua.
- **Ponto de escuta subjetivo.** Observe quando o público passa a ouvir como o personagem percebe o mundo. Exemplo típico é o ambiente abafado enquanto a respiração ganha destaque.
- **Assinatura sonora.** Identifique sons recorrentes que permitem reconhecer um objeto, lugar ou personagem antes de vê-lo.
- **Memória musical.** Compare o mesmo tema em diferentes momentos. Uma frase interrompida na derrota pode se completar no reencontro.
- **Som fora de campo.** Identifique o que acontece além do enquadramento e como o som sugere direção, distância, perigo ou presença.

### Vocabulário de 18 efeitos para reconhecer, buscar ou descrever

| Efeito | Indício auditivo e uso possível |
|---|---|
| Whoosh | Passagem rápida de ar que acompanha deslocamento ou mudança de plano. |
| Riser | Altura, densidade ou intensidade crescente que prepara uma virada. |
| Downer | Movimento descendente que sugere queda, perda ou encerramento. |
| Impact | Ataque marcado que pontua uma ação ou revelação. |
| Boom | Pancada grave com ressonância que amplia a sensação de escala. |
| Braam | Som grave, sustentado e frequentemente metálico que sugere ameaça. |
| Drone | Textura contínua que sustenta tensão ou mistério. |
| Sub drop | Descida rápida nas frequências muito graves que acrescenta peso. |
| Stinger | Acento musical ou sonoro breve que destaca uma descoberta ou susto. |
| Swell | Aumento gradual de intensidade que conduz uma emoção. |
| Reverse reverb | Cauda invertida que cresce em direção ao som principal. |
| Pulse | Pulsação recorrente que organiza o ritmo e cria urgência. |
| Ticking | Batidas curtas e regulares que sugerem passagem do tempo. |
| Shimmer | Brilho agudo e cintilante associado a encantamento ou descoberta. |
| Rumble | Vibração grave contínua que sugere dimensão ou perigo distante. |
| Heartbeat | Batimento cardíaco usado para aproximar o público do personagem. |
| Glitch | Falhas, repetições ou fragmentações que sugerem instabilidade. |
| Atmospheric pad | Acorde ou textura musical sustentada que dá profundidade ao ambiente. |

## 4. Tratamento técnico e mixagem

Na análise, descreva primeiro o resultado audível. Na criação, escolha os processos que resolvem problemas identificados. Informe BPM, tonalidade, frequências, LUFS, dBTP, duração de reverberação e outros valores somente quando houver medição ou base para uma estimativa claramente identificada. Em propostas, rotule valores como metas. Use os requisitos do destino de exibição.

| Processo | O que investigar ou ajustar |
|---|---|
| Redução de ruído (noise reduction) | Ruído de fundo indesejado e artefatos na voz após limpeza. |
| De-reverb | Excesso de reflexos que prejudica a compreensão. |
| De-click | Estalos de boca, cliques digitais e cortes audíveis. |
| De-esser | Sibilância de consoantes como S e X. |
| Equalização (EQ) | Clareza, ressonâncias, timbre e espaço para cada fonte. |
| Compressão | Diferenças de nível entre frases, controle de picos e naturalidade. |
| Ducking e sidechain | Ducking é o efeito: a música ou os efeitos recuam durante as falas e voltam gradualmente depois. Pode ser feito à mão, com automação de volume, ou com um compressor controlado por outro sinal. Sidechain é essa via de controle (o compressor da música "escuta" a voz); ela também serve para outros usos, como o "bombeado" rítmico na música eletrônica (exemplo de memória). O manual do Ableton descreve o ducking da música pela narração com sidechain ([Ableton, referência de efeitos](https://www.ableton.com/en/manual/live-audio-effect-reference/), aberto em 21/12/2026). |
| Saturação | Densidade, harmônicos e textura quando pertinentes. |
| Panorâmica (panning) | Posição lateral, direção e movimento. |
| Reverberação (reverb) | Integração de vozes e efeitos ao espaço representado. |
| Delay | Repetições, ecos e relação com o ritmo. |
| Automação | Ajustes precisos nas entradas, saídas, palavras e ações. |
| Limitador (limiting) | Controle dos picos finais, buscando preservar os ataques. O limitador pode achatar os ataques (o início das batidas e impactos), conforme o modo usado ([iZotope Ozone 9, Maximizer](https://downloads.izotope.com/docs/ozone9/en/maximizer/index.html), aberto em 21/12/2026). Para saber se isso aconteceu, compare antes e depois com o mesmo volume percebido, porque a versão mais alta sempre parece "melhor" (recomendação de método, não vem dessa fonte). |
| Medição de intensidade (loudness metering) | Intensidade percebida ao longo do programa e nos trechos críticos. |
| Verificação de fase | Perdas de som ou mudanças importantes ao combinar canais em mono. |

### 4.1 Medição e entrega

Estas medidas descrevem o volume e os picos do som. Use-as para comparar e para cumprir uma especificação de entrega, nunca como meta de estilo: cada destino tem seus próprios números, e um filme, um anúncio de TV e um vídeo de rede social podem ter metas diferentes e todas corretas.

Unidades usadas abaixo: **LUFS** mede a intensidade percebida em relação ao máximo digital (−23 LUFS é mais baixo que −14 LUFS); **LU** é a diferença entre duas medidas em LUFS (1 LU equivale a 1 dB); **dBFS** é o nível de uma amostra digital em relação ao máximo; **dBTP** é o pico real (*true peak*), que estima o pico do sinal depois de reconstruído, às vezes acima do maior valor de amostra.

| Medida | Para que serve | Como extrair | Como reproduzir | Como verificar |
|---|---|---|---|---|
| Pico de amostra e pico real | Controle de entrega, para evitar distorção na distribuição digital | Medir o maior valor de amostra em dBFS e estimar o pico real em dBTP | Ajustar o ganho e, se preciso, limitar | Decodificar a entrega e medir de novo |
| Intensidade integrada (I) | O "volume médio percebido" de um programa inteiro ou de um trecho identificado | Medidor que siga a ITU-R BS.1770, em LUFS | Equilibrar os grupos de som e ajustar o ganho | Repetir no mesmo trecho, faixa e layout de canais |
| Momentânea (M) e de curto prazo (S) | Eventos e frases dentro da narrativa | Médias móveis em janelas de 0,4 s (M) e de 3 s (S), no "EBU Mode" ([EBU Tech 3341](https://tech.ebu.ch/docs/tech/tech3341.pdf), aberta em 21/12/2026) | Ajustar automação, transientes e pausas | Comparar as curvas alinhadas no tempo e os valores máximos |
| Variação de intensidade (LRA, *Loudness Range*) | Quanto o programa varia entre partes calmas e intensas, em material longo o bastante | Calculada segundo a EBU Tech 3342, em LU (Tech 3342 não aberta nesta revisão, não conferida) | Trabalhar os contrastes entre passagens | Não usar como meta em peças curtas: a R 128 s1 diz que a LRA não é útil para anúncios e chamadas |
| Fator de crista | Quanto os ataques se destacam da média, em efeitos e música | Na mesma janela e no mesmo canal: 20 × log10(pico absoluto ÷ valor eficaz, RMS), quando o RMS for maior que zero | Ajustar ataque e compressão | Comparar antes e depois com a mesma fórmula |
| Espectro | Timbre e conflitos entre camadas | Registrar a janela de análise, o tamanho da FFT, a frequência de amostragem e a escala | Ajustar a fonte, o arranjo ou a equalização | Ouvir o conjunto e comparar nas mesmas condições |

**Norma de radiodifusão europeia, como exemplo de especificação de destino.** A [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770/en) define como medir; a versão atual é a BS.1770-5, de 11/2023 (só a página de identificação foi aberta). A [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf), na versão **R 128-2023** (aberta e conferida em 21/12/2026), recomenda para radiodifusão:
- intensidade integrada do programa de **−23,0 LUFS**; quando atingir esse valor não for praticável (por exemplo, ao vivo), admite-se **±1,0 LU**;
- em fluxos de controle de qualidade, uma tolerância de **±0,2 LU** para erros de medição;
- nível propositalmente mais baixo é permitido em casos especiais, desde que sinalizado;
- pico real de no máximo **−1 dBTP** durante a produção (áudio linear), com tolerância de medição de **±0,3 dB**; sistemas de distribuição e codificação com perdas podem exigir picos máximos menores.

A [R 128 s1](https://tech.ebu.ch/docs/r/r128s1.pdf) (aberta e conferida em 21/12/2026), para conteúdo curto como anúncios, chamadas e vinhetas (em geral com menos de 30 s), acrescenta: intensidade de curto prazo (S) de no máximo **−18,0 LUFS**, com tolerância de **+0,2 LU**, e LRA "não aplicável". Esses números valem para esse destino. Não os transporte para cinema, streaming ou redes sociais: cada plataforma publica a sua especificação, que deve ser consultada na versão vigente para cada entrega (não conferido nesta revisão).

### 4.2 Extração e reconstrução da mixagem

1. **Faça o inventário do arquivo.** Rode, da raiz do projeto:
   ```bash
   python3 ferramentas/auditar_midia.py VIDEO.mp4 > inventario.json
   ```
   O arquivo `inventario.json` lista todas as faixas (vídeo, áudio, legendas), com idioma, layout de canais e codec, e o PTS de cada quadro da primeira faixa de vídeo. Escolha a faixa de áudio que interessa e anote a posição dela entre as faixas de **áudio**, contando a partir de zero (a primeira faixa de áudio é 0, a segunda é 1…). Depois rode de novo, pedindo a medição dessa faixa, e salve em outro arquivo:
   ```bash
   python3 ferramentas/auditar_midia.py VIDEO.mp4 --audio 1 > audio_faixa1.json
   ```
   O resultado traz `indice_global_audio` (a posição da faixa entre todas as faixas do arquivo; confira se é a que você queria), o resumo do medidor `ebur128` do FFmpeg e a curva de intensidade momentânea (M) e de curto prazo (S) ao longo do tempo, sem misturar os canais em estéreo. Os valores M antes de 0,4 s e S antes de 3 s ficam vazios, porque a janela ainda não está completa. Antes de alinhar referência e recriação, confira se faltam PTS, se o tempo começa em zero e se a duração bate. O campo `best_effort_timestamp_time` é uma estimativa do FFmpeg, não o PTS original. **A ferramenta é nova e ainda não foi calibrada** (regra 3 do projeto: nenhum método é aceito sem calibração contra respostas conhecidas, em `ferramentas/teste_calibracao.py`). Até lá, trate os resultados como indicativos. Num teste com arquivo sintético (21/12/2026), a seleção de faixa e as janelas M/S se comportaram como descrito.
2. **Preserve o original com todos os canais.** O extrator geral (`ferramentas/extrair.py`) escolhe a faixa automaticamente e faz uma cópia em dois canais a 22.050 Hz para parte da análise; a medição de intensidade dele é feita à parte, no arquivo original. A cópia em dois canais não mostra como o som estava distribuído na mixagem original. Confira os rótulos dos canais e ouça cada canal isolado: onde está o diálogo (em 5.1, normalmente no canal central), o que há nos canais de surround e no LFE (o canal de graves de efeito, o ".1"). Em áudio baseado em objetos (como Dolby Atmos), o arquivo distribuído não basta: peça o projeto e a renderização adequada.
3. **Escute por camadas.** Na escuta completa, marque vozes, ambientes, ações, efeitos e trilha. Use as pistas originais separadas quando existirem; quando usar separação automática por software, marque o resultado como estimativa. Compare o espectro e os eventos no tempo. Organize os grupos de som conforme a escala do projeto, automatize as prioridades e confira o sincronismo no início, no meio e no fim.
4. **Compare a recriação com a referência.** Compare primeiro como foram entregues e depois com a intensidade igualada (para que a mais alta não pareça melhor só por ser mais alta). Teste no layout original e nas reduções para estéreo e mono que forem usadas, anotando a fórmula de mistura dos canais. Ouça cancelamentos, perda de fala, mudanças nos graves e nos ataques. Exporte, decodifique, meça de novo e registre as diferenças. [FFmpeg, seleção de faixas](https://ffmpeg.org/ffmpeg.html) · [Filtros](https://ffmpeg.org/ffmpeg-filters.html) (não conferidos nesta revisão).

| Fenômeno | Quando investigar | Como extrair | Como reproduzir | Como verificar |
|---|---|---|---|---|
| Ducking | Fala sobre trilha em aulas e documentários | Marcar o recuo percebido da música e o retorno | Desenhar a curva de ganho à mão ou usar o ducking automático do editor, que cria [quadros-chave](https://helpx.adobe.com/premiere/desktop/add-audio-effects/adjust-volume-and-levels/automatically-duck-audio.html) de volume (página da Adobe não carregou o texto; não conferido) | Conferir o nível da pista e a inteligibilidade da fala |
| Sidechain | Controle de dinâmica em voz ou música | Inspecionar a sessão e o roteamento, quando disponíveis | Configurar a [entrada de controle](https://www.ableton.com/en/manual/live-audio-effect-reference/) do compressor | Acompanhar o detector e a redução de ganho |
| Mascaramento | Conflitos entre diálogo e efeitos | Comparar pistas isoladas com a mixagem. Conceito: um som dificulta ouvir outro, por energia (mascaramento energético) ou por confusão entre sons audíveis (informacional) ([Wang e Xu, revisão](https://pmc.ncbi.nlm.nih.gov/articles/PMC7985001/), aberta em 21/12/2026) | Mudar arranjo, nível, posição ou espectro | Repetir o teste de compreensão |
| Silêncio digital | Interrupção total desejada | Verificar amostras de valor zero | Silenciar o trecho | Conferir a versão decodificada |
| Baixo nível | Busca técnica de pausas | O extrator marca trechos abaixo de −40 dB por pelo menos 0,5 s (limiar escolhido pelo projeto, não uma norma) | Ajustar o limiar conforme o ruído de fundo | Ouvir falsos positivos e omissões |
| Quietude perceptiva | Suspense ou contemplação | Comparar com contexto e ruído da sala | Preservar detalhes discretos | Escutar no ambiente previsto |
| Ausência narrativa | Humor e tensão por expectativa | Identificar som esperado que falta | Omitir apenas esse elemento | Comparar interpretação com e sem a omissão |

## 5. Aplicação prática e critérios de qualidade

**Fundamentos para toda entrega.** Priorize a informação importante, a qualidade das fontes, a coerência narrativa, a sincronia, a continuidade, a dinâmica, o equilíbrio de frequências, a ausência de falhas involuntárias e a revisão do arquivo final.

**Recursos conforme a cena.** Escolha Foley, ambientes, música, profundidade acústica, transições, automação, assinaturas e pausas de acordo com o ponto de vista. Uma caminhada solitária pode depender de um único passo irregular. Uma batalha pode precisar que dezenas de elementos recuem para revelar uma frase.

**Escolhas de formato e escala.** Avalie estéreo, surround 5.1 ou 7.1, Dolby Atmos, orquestra, coral, gravações exclusivas e efeitos complexos conforme o projeto. Um trecho estéreo isolado pode deixar indeterminado o formato da produção original.

### Como detectar problemas e orientar correções

| Sinal na reprodução | Correção a testar |
|---|---|
| A trilha permanece igual apesar das viradas emocionais, e isso prejudica uma virada que deveria ser marcada | Primeiro confirme se não é escolha: música que segue indiferente à cena (contraponto), por humor ou distância, pode ser deliberada e deve ser preservada. Se não for, ajuste fraseado, instrumentação, entrada e saída aos momentos decisivos. |
| Os passos soam idênticos | Varie apoio, intensidade e textura conforme piso, peso e estado emocional. |
| O ambiente desaparece entre palavras | Recupere um fundo contínuo do local e suavize as emendas. |
| A voz soa deslocada da cena | Confira interpretação, perspectiva, timbre, reflexos e relação com o ambiente. |
| Objetos próximos e distantes parecem estar no mesmo lugar | Ajuste nível, agudos, obstáculos e proporção entre som direto e refletido. |
| Efeitos encobrem a ação principal | Escolha o som prioritário e reduza as camadas concorrentes naquele instante. |
| Todos os impactos soam igualmente fortes | Reserve os maiores contrastes para as viradas e varie ataque, corpo e cauda. |
| O grave desaparece no celular | Confira se a ação ainda é percebida pelos componentes médios do som. |

### Exemplo de escuta por camadas — floresta à noite

Procure narração, respiração, passos sobre folhas, roupa, objetos carregados, vento distante, folhas nas árvores, insetos próximos, animais distantes, galhos fora de quadro, água ao longe, atmosfera grave, música, tensão crescente e reflexões acústicas. Anote quais camadas coexistem e quais se alternam. Se um galho se partir atrás do herói, a música pode recuar, os passos cessar e a respiração ocupar o primeiro plano.

### Exemplo de direção sonora — o retorno do herói

Este exemplo é uma proposta de criação. Adapte os tempos à montagem real.

| Intervalo | Imagem | Som e prioridade narrativa |
|---|---|---|
| 00:00–00:03 | Herói cabisbaixo | Respiração à frente, vento ao fundo e tema incompleto no piano. |
| 00:03–00:06 | Olha as mãos | O tecido se move perto do ouvinte. A última nota do piano se apaga. |
| 00:06–00:09 | Recorda os amigos | Uma voz familiar antecipa a lembrança e atravessa o corte. |
| 00:09–00:11 | Fecha os olhos | O vento se abafa. A inspiração passa ao primeiro plano. |
| 00:11–00:12 | Abre os olhos | Pausa musical. Resta o fim da respiração. |
| 00:12–00:15 | Levanta a cabeça | O piano completa a frase interrompida. Entram cordas suaves. |
| 00:15–00:18 | Fecha os punhos | O atrito da roupa marca o gesto. As cordas crescem. |
| 00:18–00:21 | Amigos surgem | Novos passos chegam pelas laterais. O tema ganha harmonia. |
| 00:21–00:24 | Grupo se reúne | Metais assumem a melodia e tambores firmam o pulso. |
| 00:24–00:26 | O portão aparece à direita | Um grave distante cresce enquanto os metais recuam, sugerindo uma ameaça além do portão, ainda fora de quadro. (Na versão 1.0 do usuário a linha dizia "A ameaça aparece"; ajustada em 21/12/2026 porque o roteiro visual, no mesmo intervalo, mostra o portão e nenhuma ameaça. Aprovado em 21/12/2026.) |
| 00:26–00:27 | Primeiro passo | A música abre espaço para o contato do pé com o chão. |
| 00:27–00:30 | Todos avançam | A orquestra cresce no passo coletivo. O pulso mantém a tensão para a cena seguinte. |

## 6. Modelo de entrega para análise ou planejamento

Use o idioma do usuário. Ao analisar, apresente o mapa abaixo. Ao gerar, use-o para orientar a produção e entregue o vídeo no formato solicitado. Se o usuário pedir somente o vídeo, mantenha o mapa como documento de trabalho.

### Visão geral

Informe duração e material efetivamente avaliado, intenção emocional, ponto de escuta, identidade musical, três decisões sonoras decisivas e limitações relevantes.

### Mapa sonoro por cena

Repita as linhas quantas vezes forem necessárias. Registre eventos simultâneos em linhas distintas quando tiverem funções ou tempos diferentes.

| Início–fim | Ação ou corte | Camada e som | Posição e evolução | Prioridade e emoção | Evidência ou decisão de criação |
|---|---|---|---|---|---|
| [tempo] | [marco visual] | [fonte e textura] | [distância, entrada, pico e saída] | [o que ganha ou perde destaque e por quê] | [observado, inferido, indeterminado ou proposto; outra explicação possível e como testar] |

### Cobertura e instruções de execução

- Cubra os 20 fundamentos. Para cada um, indique o achado ou decisão, um intervalo representativo e sua função. Agrupe itens recorrentes e sinalize os que ficaram indeterminados ou fora do escopo.
- Confira também as 7 técnicas narrativas, os 18 efeitos e os 15 processos técnicos. Detalhe os pertinentes com evidências ou instruções concretas. Evite preencher lacunas com afirmações sobre processos invisíveis.
- Para recriação, forneça instruções que um editor ou gerador consiga executar. Exemplo de precisão desejada — “Quando a mão tocar a maçaneta, aproxime o clique metálico, deixe a música recuar e faça as cordas atingirem o auge quando o novo mundo ocupar a tela”.
- Na revisão, indique o trecho, o problema percebido, a correção e o teste de confirmação. Priorize problemas que prejudiquem compreensão, emoção ou continuidade.

## 7. Checklist final

Marque cada item como verificado, a corrigir, não aplicável ou não verificável. Registre os testes efetivamente realizados.

- [ ] A narração ou o diálogo está claro e emocionalmente convincente?
- [ ] Cada ambiente tem identidade e continuidade próprias?
- [ ] Os movimentos importantes estão sincronizados com os sons?
- [ ] A diferença entre sons próximos e distantes é perceptível?
- [ ] A música acompanha a evolução emocional da história?
- [ ] Há espaço para descanso auditivo e pausas expressivas na medida que o estilo e o público pedem?
- [ ] As viradas importantes têm preparação sonora ou surpresa deliberada?
- [ ] Os efeitos recorrentes apresentam variações naturais, ou a repetição idêntica é deliberada (assinatura sonora, gag, estilo)?
- [ ] As transições preservam a intenção e o ritmo da montagem?
- [ ] A música permite compreender todas as palavras importantes?
- [ ] Os graves contribuem para a narrativa sem encobrir outros detalhes?
- [ ] Está claro qual elemento conduz a atenção em cada momento?
- [ ] A informação principal se mantém em fones, televisão, celular e mono quando testados?
- [ ] Ao ouvir sem imagem, é possível acompanhar a parte da história que o som precisa comunicar?
- [ ] O arquivo final foi conferido quanto a cortes, cliques, distorção, sincronia, início, término e especificações de entrega?

**Regra de encerramento.** Antes de concluir, volte aos trechos com mudanças de emoção, sons discretos e transições. Recupere detalhes que passaram despercebidos. Mantenha a análise tão completa quanto as evidências permitirem e a criação tão clara quanto a história exigir.


## Aplicação integrada dos Estudos A e B · Laboratório de produção (PROPOSTA)

Esta tabela junta imagem e som numa rotina de trabalho entre funções. São **propostas de produção a testar em cada projeto**, escritas a partir de prática geral (de memória), não de uma fonte conferida, e aguardam aprovação do usuário. Escolha as linhas que se aplicam. Cada responsável recebe um material identificado, uma instrução do que mudar, um teste e uma versão de saída. Numa equipe pequena, uma pessoa pode acumular várias funções; mantenha o registro das decisões mesmo assim.

| Opção | Quando funciona, estilo e público | Como extrair | Como reproduzir | Como verificar |
|---|---|---|---|---|
| Diálogo direto ou ADR (*automated dialogue replacement*: a fala regravada em estúdio pelo ator, sincronizada com a imagem) | Ficção, entrevista ou dublagem, para quem depende de fala clara | Marcar ruído, distância do microfone, consoantes visíveis nos lábios, respirações e falas sobrepostas | O editor mantém a fala gravada na filmagem quando ela serve. Se for preciso regravar, a nova fala acompanha o gesto e a distância da câmera. Em documentário, informe se houve reconstrução | Alternar as versões com o mesmo volume percebido, testar se as palavras são entendidas e se o ambiente continua igual |
| Foley, biblioteca ou síntese | Ação realista ou animação estilizada | Separar ataque, corpo e cauda do som de cada gesto. Indicar quais origens são hipóteses | Gravar o gesto em sincronia (Foley), editar um som de biblioteca identificado ou sintetizar camadas | Escutar isolado e na mixagem. Testar material e distância, sem confundir "parece Foley" com origem comprovada |
| Luz prática (fontes visíveis na cena) ou simulada | Interior dramático ou cena virtual | Registrar a direção das sombras, os reflexos, a suavidade da borda da sombra e onde o contraste se inverte | Usar um objeto de controle (uma esfera ou cabeça de referência); acertar primeiro a posição e o tamanho aparente da fonte, depois o preenchimento | Comparar as mesmas regiões depois da mesma conversão de cor e girar o objeto. Registrar as soluções que dão o mesmo resultado |
| Composição por camadas | Personagem integrado a imagem real, ou arte híbrida | Identificar o que fica na frente de quê, bordas, grão, sombra e movimento relativo | Separar fundo, máscara, personagem, sombra de contato e efeitos. Registrar se as cores estão pré-multiplicadas pela transparência (alfa), porque misturar os dois modos cria bordas escuras ou claras | Ver contra fundo claro e escuro, em movimento e onde as camadas se cruzam |
| Continuidade ou montagem associativa | Diálogo, ensaio, videoclipe e narrativa experimental | Marcar continuidade de movimento, ligação de ideias ou ruptura | Montar uma versão guiada pela ação e outra pela associação de ideias | Comparar o que o público lembra e o efeito buscado. A desorientação pode ser intencional |
| Intercâmbio e reconformação (levar a montagem de um programa para outro, por exemplo do editor para o som ou a cor) | Equipes de montagem, som e cor | Registrar a origem do tempo, a versão, a cadência e os identificadores de cada clipe | Exportar a lista de decisões de edição e uma prévia com referência de tempo. Manter as faixas separadas e listar os efeitos que não passam de um programa para outro. O OpenTimelineIO é um formato aberto para isso ([documentação](https://opentimelineio.readthedocs.io/en/latest/tutorials/time-ranges.html)) | Reimportar e conferir início, fim, primeiro corte, uma transição complexa, mudanças de velocidade e som |
| Distribuição e compressão | Tela de cinema, TV, navegador ou celular | Identificar a especificação real do destino e os trechos difíceis para a compressão: grão, texto e degradês | Guardar uma matriz de alta qualidade e gerar cada versão a partir dela, em vez de gerar uma versão a partir de outra já comprimida | Decodificar e comparar recorte, cadência, legibilidade, blocos de compressão, cor, canais e acessibilidade |

As fontes abertas nesta revisão sustentam apenas conceitos usados em outras partes da Bíblia ([Columbia, jump cut](https://filmglossary.ccnmtl.columbia.edu/term/jump-cut/); [Room EQ Wizard, RT60](https://www.roomeqwizard.com/help/help/html/graph_rt60.html); [revisão sobre mascaramento](https://pmc.ncbi.nlm.nih.gov/articles/PMC7985001/); [iZotope, transientes](https://downloads.izotope.com/docs/ozone9/en/maximizer/index.html)), não as linhas desta tabela. A página da [ScreenSkills sobre Foley](https://www.screenskills.com/job-profiles/browse/post-production/sound-studios/foley-artist-post-production/) bloqueou o acesso (erro 403): não conferida.
