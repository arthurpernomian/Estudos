# Revisão crítica do molde de personagem · v2

**Arquivo examinado** — `molde-prompt-personagem.md`, 87 linhas.  
**Texto substituto integral** — `molde-prompt-personagem-v2.md`.  
**Escopo** — Reproduzir um personagem ou uma cena, preservar a identidade nas variações e separar essas tarefas da criação de outro personagem. Critérios adaptados da revisão A–F e dos Estudos v2.10.

## Parecer

**O molde de origem pode produzir uma imagem obediente ao texto e ainda assim errada para a finalidade pedida.** As linhas 17–21 exigem trocar os sinais de identidade. Se o trabalho é recuperar o mesmo personagem, o erro começa antes de gerar.

O segundo problema é confundir uma decisão de apresentação com uma propriedade da figura. A pose do BRUTO ocupa cerca de **94%** da altura do guia. A figura correspondente no quadro de estádio ocupa perto de **66%** da altura da cena. O valor fixo de **90%** altera os dois enquadramentos.

A igualdade matemática pode ser exigida sobre o arquivo ou sobre uma região de pixels conhecida. Para uma nova vista ou uma interpretação gerada, escreva quais atributos precisam coincidir, o que pode variar e como reprovar um erro. Uma nota alta para a imagem inteira pode ocultar justamente o defeito mais importante.

## 1. Conferência por trecho

**22 apontamentos** — 14 graves, 7 médios e 1 leve. A gravidade se refere ao objetivo de reproduzir imagens em diferentes situações.

**Tipos** — A, erro ou imprecisão factual. B, falha de método. C, imposição de um estilo ou uso. D, lacuna. E, contradição. F, origem ou comprovação insuficiente.  
**Gravidade** — Grave muda o alvo, impede a verificação de requisito essencial ou permite aprovar uma imagem errada. Média reduz repetibilidade ou limita a aplicação. Leve dificulta o uso sem mudar sozinha o objetivo.  
**Leitura da tabela** — Todas as linhas se referem ao arquivo examinado. Os códigos de fonte remetem ao §5. “Proposta” identifica uma escolha de revisão. Os números de seção na última coluna remetem ao molde v2.

| # | Arquivo e seção | Trecho curto | Tipo | Gravidade | Problema e consequência | Fonte e situação | Correção aplicada |
|---|---|---|---|---|---|---|---|
| 01 | Molde · abertura, L3–7 | “prompt v3 do BRUTO” | F | Média | Faltam os dois documentos citados para rastrear a derivação. A data impressa é posterior à data local desta análise. | M aberto. V3 não confirmado | Documento autônomo. Distinguir o material v5 do v3 no §6. |
| 02 | Uso, L10–12 | “medido ou decidido” | B/D | Grave | Duas categorias ocultam estimativas, observações e partes invisíveis. Uma vista de frente não revela as costas. | P, C, E abertos | Registrar evidência e incerteza. Solicitar vista adicional só quando crítica. §§1 e 3. |
| 03 | Uso, L12 | “os modelos seguem melhor” | A/F | Média | Generaliza a preferência por inglês para todos os modelos e tarefas. Não há comparação neste projeto. | H aberto. Superioridade geral não confirmada | Definir idioma de saída e proteger grafia literal. Testar se necessário. §§1 e 4. |
| 04 | Referências, L17–21 | “Replace everything” | E | Grave | O pedido de identidade nova inverte o objetivo de recriar a pessoa original. | M e V abertos | Manter a identidade por padrão. Abrir um modo próprio de criação. §§1, 2 e 6. |
| 05 | Referências, L17–20 | “the silhouette” | E | Grave | Alterar cabelo, cabeça ou roupa pode mudar a borda externa que o texto exige copiar integralmente. | M e C abertos | Identificar quais volumes e contornos são fixos e quais podem mudar. §2. |
| 06 | Referências, L17–22 e L64 | “master reference” | B/D | Grave | Sem prioridade por atributo, pose, identidade e desenho podem vir de fontes concorrentes. | G, O e V abertos | Associar cada anexo à função, às proibições e ao desempate. §§1, 2 e 6. |
| 07 | Enquadramento, L25–28 | “stands still” | C/E | Grave | Impõe figura parada, inteira e central. Apaga ação, corte e relações com o cenário. | V aberto. Conferência §2 | Reproduzir o instante e o corte em uso. Ficha neutra fica condicional. §§2, 3 e 5. |
| 08 | Enquadramento, L26 e L65 | “orthographic-like” | A/C | Média | Aparência frontal não determina projeção ortográfica. Uma vista não especifica o volume em profundidade. | T e C abertos | Descrever pistas visuais. Para 3D conferir projeção real, escala e outras vistas. §§3 e 5. |
| 09 | Enquadramento, L27 e L66 | “fixo: 90” | B/C | Grave | A altura relativa varia com a tela. A fórmula ignora largura, margens e braços abertos. | V aberto. Cálculo §2 | Medir caixa em ambas as direções e preservar centro e respiro. §3. |
| 10 | Corpo, L31–36 e L68–71 | “heads wide” | B | Grave | A unidade pode ser altura ou largura de cabeça. Topo do cabelo, crânio e ponta da barba produzem escalas diferentes. | C e M abertos | Nomear os pontos, eixos, unidade e vista. §3. |
| 11 | Corpo, L32–33 e L69 | “LANDMARK_FINGERTIPS” | B | Grave | Dedos, barra e cinto mudam com ação e roupa. Fixá-los no corpo pode deformar braços e tronco. | C e V abertos | Separar marcos anatômicos, traje e gesto. §§3 e 4. |
| 12 | Rosto, L40–42 e L73–74 | “small and close together” | B/D | Grave | Descrição qualitativa aparece como medida. Faltam distâncias, assimetrias, direção do olhar e sinais obrigatórios de identidade. | C e E abertos | Usar relações visíveis ou medir com pontos identificados. Conferir recorte próprio. §§3 e 7. |
| 13 | Corpo e legenda, L26–35 e L60–79 | “{{NECK}}” | D | Média | Cinco campos nominais ficam sem origem na legenda. O campo de cor contém uma instrução dentro do nome. | M aberto. Inspeção §3 | Usar campos consistentes, com origem e escopo. §4. |
| 14 | Técnica, L37–38 e L50–54 | “exactly … flat tones” | C | Grave | Obriga contorno, poucas linhas e tons planos em toda superfície. Conflita com fotografia, pelo, vidro, pintura ou 3D contínuo. | C, G e O abertos | Descrever a técnica por plano e material. Contar tons apenas onde são discretos. §§3 e 4. |
| 15 | Cor e linha, L48–54 e L76–78 | “cooler and slightly violet” | B/F | Média | Duas amostras não provam a luz física da cena. O par de pele não demonstra por si só um tom violeta. Uma espessura sem escala não se transfere. | M aberto. Cálculo §3 | Medir por região, nomear amostra, escala e transições. §3. |
| 16 | Fundo, L57 e L79 | “Single character only” | C/E | Grave | Fundo cinza e proibição de texto ou outros sujeitos descartam informação real de cenas, produtos e cartazes. | V e O abertos | Condicionar cenário, alfa, texto e exclusões à entrega. §§2–5. |
| 17 | Regras, L82–84 | “sempre”, “nunca”, “só” | C/F | Média | Uma medida pode se referir à tela ou a um objeto. Realismo pode ser exigido. Restrições locais podem precisar aparecer junto da edição. | H e O abertos. Posição ótima não confirmada | Colocar a unidade junto do objeto. Priorizar o risco da tarefa e testar a ordem. §§2, 4 e 7. |
| 18 | Regras, L85 | “Uma ideia por frase” | E | Leve | O próprio bloco inicial acumula cópia, substituição e resultado em várias instruções encadeadas. | M aberto | Separar operações e responsabilidades. §§1 e 4. |
| 19 | Aceite, L86 | “faixas para os campos” | B/D | Grave | Faltam origem da tolerância, testes separados por região e critério para falhas críticas. | E e Q abertos | Definir condições e rejeições antes da tentativa. Controlar quadro, identidade, técnica e entrega. §7. |
| 20 | Correção, L87 | “gerar de novo” | B | Grave | Um desvio pequeno pode ser resolvido sem perder o restante. Uma câmera errada afeta todo o quadro. | F, G e O2 abertos | Corrigir a primeira causa. Compor sobre a base e verificar o exterior protegido. §§5 e 6. |
| 21 | Uso e aceite, L9–13 e L86 | “Antes de gerar” | D | Grave | Falta um caminho para igualdade absoluta, além dos controles efetivos de tamanho, perfil, transparência e exportação. | F, O, O2 abertos. Proposta | Escolher arquivo, pixels, edição ou equivalência visual. Conferir a saída final. §§2, 3 e 5. |
| 22 | Método completo, L9–87 | “Como usar” | B/D | Média | Não estabelece quando separar a produção nem como comparar estratégias sem escolher apenas a melhor tentativa. | P, G e F abertos. Proposta | Registrar orçamento, variáveis, falhas, custo e teste em outra cena. §§5 e 7. |

## 2. Ensaio com os arquivos do plano 40

**Escopo do ensaio** — Conferência da referência e da coerência dos prompts. Nenhuma nova imagem foi gerada para este relatório. O pacote do plano 40 identifica um desenho de pose, uma montagem de estilo e uma proposta própria de personagem. Isso permite testar o significado de cada instrução antes de consumir créditos.

### 2.1. A altura muda quando a tela muda

1. Abri `pose_bruto.png`, imagem binária de 419 × 760 px. Selecionei pixels de intensidade inferior a 128 e agrupei vizinhos nas oito direções com `scipy.ndimage.label`. O maior grupo contém 27.638 pixels escuros. Conferi visualmente que suas extremidades incluem cabeça, mãos e pés. A caixa mede a extensão do traço principal, sem somar marcas de chão soltas.
2. A caixa, em coordenadas iniciadas em zero, ocupa [23, 401) em x e [23, 737) em y. Largura de 378 px. Altura de 714 px. Sobram 23 px no topo e na base. A ocupação é 714 ÷ 760 = **93,95%**. O antigo valor produziria 684 px se seguido à risca. A diferença é de **30 px**.
3. No quadro de 1920 × 1080, localizei o mesmo gesto do segundo atleta. Testei translações inteiras do desenho sem mudar a escala. Em cada deslocamento, calculei a média da magnitude do gradiente do JPEG em tons de cinza sob os pixels desse grupo. Usei `scipy.ndimage.sobel` nos eixos x e y e `hypot`, com dados em ponto flutuante. A busca local cobriu x de 548 a 572 e y de 256 a 280, inclusive.
4. O pico fica em x + 559 e y + 266. A caixa projetada fica próxima de [582, 960) e [289, 1003). O centro horizontal é de **40,16%** da tela e a altura corresponde a **66,11%**. O melhor deslocamento vertical em subtrechos variou de 266 a 269 px. Trata-se de uma aproximação da pose sobre a cena. A caixa não delimita com exatidão os pixels do atleta.
5. Se o valor fixo de 90% fosse aplicado diretamente à cena, a altura pretendida seria de 972 px, cerca de 258 px a mais que a projeção do guia. Por isso o exemplo de cena usa “cerca de dois terços” e o de figura isolada mantém as margens do guia.

### 2.2. A identidade muda quando a função da fonte muda

| Atributo | Quadro original | Proposta BRUTO do pacote v5 |
|---|---|---|
| Cabeça e barba | Cabelo e barba ruivos | Cabeça raspada, barba preta curta e espessa com uma trança |
| Roupa | Azul, acabamento claro e cinto escuro | Macacão verde-oliva e cinto de couro marrom |
| Enquadramento | Quatro atletas, estádio, espectadores e céu | Uma figura isolada em fundo magenta |
| Origem da pose | O instante da cena inteira | Desenho preto e branco em tela vertical |
| Referência de técnica | A própria imagem | Montagem de três figuras que orienta o acabamento |

O verde-oliva `#5F7A3A` é uma decisão escrita no pedido v5. O azul abaixo vem de pixels do quadro original. O veredito depende de qual coluna foi solicitada.

### 2.3. Amostras locais do quadro

Li `plano_40_original.jpg` com Pillow em RGB, sem redimensionar. Para cada centro (x, y), calculei a mediana de cada canal em uma janela de 9 × 9 px, quatro de cada lado. A origem é o canto superior esquerdo. Outra decodificação JPEG pode mudar os níveis ligeiramente.

| Região do segundo atleta | Centro | Mediana RGB em hexadecimal |
|---|---|---|
| Tecido azul, peito | (795, 530) | `#1E4192` |
| Tecido em sombra lateral | (717, 551) | `#0F245D` |
| Cinto | (816, 617) | `#442822` |
| Cabelo | (780, 307) | `#7E3327` |
| Barba, faixa inferior | (781, 382) | `#461619` |
| Braço iluminado do lado esquerdo da tela | (688, 496) | `#BE9279` |

São amostras da aparência final sob aquela luz. Use-as para confrontar regiões equivalentes. A cor de material de um modelo 3D e a temperatura física da fonte luminosa continuam indeterminadas.

## 3. Testes de consistência do texto

- **Campos** — O bloco antigo contém 58 ocorrências entre chaves. Mesmo admitindo os grupos de prefixo da tabela, faltam `PRONOUN`, `HEAD_SHAPE`, `SHOULDER_SHAPE`, `NECK` e `TORSO_SHAPE`. `COLOR_LIST` carrega uma descrição dentro das próprias chaves. O novo molde usa 14 campos nomeados e definidos. Os exemplos preenchidos dispensam substituições.
- **Escala** — Num exercício de 1000 × 1500 px, uma figura de 90% mede 1350 px. Se sua altura for de 6,75 alturas de cabeça, cada unidade mede 200 px. Ombros de 2,25 dessas unidades correspondem a 450 px. Cintura de 75% dos ombros equivale a 337,5 px. Se a largura da cabeça fosse 150 px e se usasse essa unidade para os ombros, o resultado seria 337,5 px em lugar de 450 px. Os números são uma demonstração aritmética com valores do molde, sem atribuí-los à anatomia do BRUTO.
- **Cor** — A conversão HSV por `colorsys.rgb_to_hsv` dos dois códigos da linha 76, com canais RGB divididos por 255, dá matizes de aproximadamente 25,4° e 17,0°. A sombra indicada fica mais próxima do vermelho nesse círculo. É preciso especificar se a descrição “violeta” se refere a outra superfície, a uma influência de luz ou a uma escolha de arte. Esta leitura não determina temperatura da luz.
- **Conflito de câmera** — O desenho do guia mostra o avanço de uma perna. A pose A parada da antiga ficha não poderia manter simultaneamente essa passada. A ficha neutra continua útil para construir o personagem em outras vistas.

## 4. Como os estudos anteriores mudaram o teste de aceite

No ensaio anterior do juiz, o índice de semelhança estrutural em luminância foi **0,963179** no quadro inteiro e **0,668803** no recorte estimado da cabeça. No caso Maru, a diferença média absoluta nas primeiras 650 colunas foi **8,1236** níveis de 255, ante **0,8661** no controle de recodificação. Os números vêm dos arquivos Q. Referem-se àqueles pares de imagens. Não são percentuais de fidelidade, limites universais ou resultados do novo prompt.

Aplique cinco verificações separadas.

| Verificação | Pergunta que decide |
|---|---|
| Fidelidade | Os elementos que identificam a pessoa, a ação e a cena continuam corretos nos recortes críticos? |
| Qualidade técnica | Existem bordas ruins, anatomia incoerente com o desenho, artefatos, ruído ou defeitos de composição? |
| Coerência estilística | Cada plano mantém o tratamento que deveria ter, mesmo com materiais diferentes? |
| Eficácia | No tamanho de uso, o olhar vai para a ação certa e entende o que acontece? |
| Conformidade | As mudanças ficaram no escopo autorizado e o arquivo atende a dimensões, texto, perfil e transparência? |

Para alegar vantagem de um idioma, de uma ordem de palavras ou de um método de montagem, ainda é preciso executar o teste comparativo do §7 do molde com o gerador e o modelo de destino. Permanece em aberto qual estratégia ganha nesse ambiente.

### Controles da ferramenta entregue

Conferi o montador em seis modos e os três exemplos. Comparei o JPEG de 1920 × 1080 consigo mesmo. Os 2.073.600 pixels coincidiram. Em um ensaio de 2 × 2 px, uma máscara autorizou um pixel e protegeu os outros três. A alteração de um nível em um canal acusou zero mudanças protegidas quando feita no interior autorizado e uma mudança quando aplicada ao exterior. A leitura também distinguiu variação no alfa, máscara inválida, dimensões incompatíveis e arquivos com uma diferença após o primeiro MiB. Testei a lógica em JavaScript e repeti a montagem de edição, a troca de exemplos e a conferência de imagens no navegador local.

Os ensaios testam contagem e preservação. A fidelidade de uma produção inédita depende da comparação com sua própria referência.

## 5. Fontes e limites

**Material do projeto aberto e conferido**

- **M** — `molde-prompt-personagem.md` e `prompt-revisao-base-gpt.md`. São a origem das passagens e da classificação A–F.
- **P, C, E, F** — No pacote `Estudos-v2.10.zip`, pasta `producao-visual/referencias/estudos/`. P corresponde ao `padrao-de-estudo.md`, §§1–3. C cobre ficha e vistas em `estudo-C-producao-personagens-cenarios.md`. E cobre identidade e limites de similaridade em `estudo-E-verificacao-identidade.md`, itens M02, M13 e M14. F cobre preservação e registro em `estudo-F-limites-ferramentas-ia.md`, §16.
- **G** — `metodo-geracao-com-referencia.md`, análise em nove dimensões e variações controladas.
- **Q** — `estudos/casos/what-if/CONFERENCIA.md` e as tabelas `validacao/what-if/edicoes/similaridade.csv` e `preservacao.csv` do mesmo pacote. Conferi os valores nas tabelas.
- **V** — `pacote-v5-plano40.zip`, arquivos `plano_40_original.jpg`, `pose_bruto.png`, `estilo_para_bruto.jpg` e `LEIA-ME_e_PROMPTS.txt`, seção 2.2. As medições da seção 2 são desta revisão.

**Documentação aberta em 21/12/2026**

- **H** — [Higgsfield · How to Write a Good AI Prompt](https://higgsfield.ai/creator-hub/help-center/getting-started/how-do-i-write-a-good-prompt). Orientação da plataforma sobre idioma e especificidade. Não estabelece uma ordem universal.
- **O** — [OpenAI · Image prompting](https://developers.openai.com/api/docs/guides/image-prompting). Papéis de referências, troca de roupa, preservação de identidade e fundo transparente, conforme o modelo.
- **O2** — [OpenAI · Image generation](https://developers.openai.com/api/docs/guides/image-generation). A seção de edição com máscara explica a possibilidade de desvio da forma selecionada. A conclusão se limita ao mecanismo descrito.
- **T** — [Three.js · OrthographicCamera](https://threejs.org/docs/pages/OrthographicCamera.html). Projeção ortográfica e invariância do tamanho em relação à distância.
- **D** — [MDN · getImageData](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/getImageData) e [ImageData.data](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/data). Representação dos pixels no comparador local. A leitura RGBA do navegador tem alcance diferente da comparação binária integral.

**Não confirmado** — O arquivo `metodo-prompt-imagem.md` e o `prompt-bruto-v3.md` mencionados na origem não estavam disponíveis para inspeção. O exemplo v5 é documentado separadamente. A revisão não certifica fidelidade de uma geração ainda inexistente, aprovação do usuário, taxa de acerto ou comportamento de um modelo específico.

