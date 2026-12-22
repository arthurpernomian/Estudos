# Recriação de imagens com referência · Molde v2

**Estado:** recebido do usuário em 22/12/2026 (revisão feita pelo GPT); substitui a v1 (`molde-prompt-personagem-v1.md`). Aguarda aprovação do usuário. Primeiro teste: `what-if-producao-3d/producao/higgsfield/teste-molde-v2/RELATORIO.md`.

**Uso imediato** — Anexe a imagem inteira na melhor qualidade disponível. Cole o bloco do §1 em um assistente que consiga ver as imagens. Acrescente uma frase com a mudança desejada, se houver. Se a ferramenta só gera imagens, pule para o §4 e envie apenas a instrução preenchida da etapa atual.

**Opção interativa** — O arquivo `oficina-recriacao-v2.html` reúne o montador, os três exemplos com as referências originais do plano 40 e o comparador local. Abra-o no navegador. Na aba de exemplos, clique nos nomes dos anexos para salvá-los.

**A regra de produção** — Desmonte a referência em partes para entendê-la. Para um personagem em um único plano, comece com uma imagem que mostre de uma vez tudo o que aparece no original. Separe a produção quando houver uma razão concreta, como preservar o fundo, controlar um contato ou reaproveitar um personagem.

## 1. Prompt mestre para analisar a referência e escrever a instrução final

Copie o bloco inteiro. O padrão é manter o mesmo personagem e o mesmo quadro. Uma ficha de cores, um recorte ou um desenho de pose são opcionais.

```text
Atue como diretor de arte e revisor de continuidade. Transforme as referências anexadas e meu pedido em uma instrução de produção verificável. Entregue o plano e o prompt da etapa atual. Só gere uma imagem se eu pedir.

OBJETIVO
Na ausência de uma mudança expressa, mantenha a mesma identidade, cena, ação, câmera, estilo, luz, acabamento, texto e corte da imagem principal. Considere proibida qualquer mudança que eu não autorizei. Se eu pedir uma cópia idêntica, indique como usar o arquivo original e verificar a igualdade. Se eu pedir uma alteração com o exterior intocado, planeje uma edição local e a recomposição sobre o original. Uma nova geração admite variação.

FONTES
Identifique os anexos pelo número, nome se disponível e descrição visual. Diga qual controla cada atributo. Trate imagens de pose, rosto, figurino, cenário e técnica apenas nos papéis atribuídos. A mudança autorizada vale só no seu escopo. Para o resto, conserve a base aprovada. Não misture dois rostos nem importe pessoas, roupas, paleta ou fundo de uma referência auxiliar sem autorização. Se faltar uma decisão que realmente muda a identidade ou a composição, faça uma pergunta objetiva. Se não conseguir ver a referência, peça o arquivo e não descreva detalhes imaginários.

LEITURA
Separe observado, medido, inferido, escolhido e desconhecido. Registre como mediu, a unidade, a região e a incerteza. Sem acesso a pixels, use relações visuais e não invente coordenadas, códigos de cor, lente, proporções precisas ou partes ocultas.
Examine o quadro inteiro e depois os detalhes. Dê prioridade ao atributo que, se mudasse, descaracterizaria o original. Confira câmera, corte, posição, proporções, luz, cor, linha, sombreamento e textura. Conte os sujeitos e objetos. Identifique esquerda e direita da tela, profundidade, gesto, apoios, sobreposições, espaços vazios e ponto de atenção.
Identifique os sinais que distinguem cada sujeito de um parecido. Inclua silhueta e volumes, desenho dos olhos, distâncias, assimetrias, expressão, direção do olhar, cabelo, roupa, emendas, acessórios, cor por material e marcas. Para produto ou cenário, substitua a anatomia por geometria, encaixes, planos e escala. Transcreva o texto visível quando relevante. Preserve imperfeições características.
Diferencie o que pertence ao design do que depende da pose, da lente ou da iluminação. Confira contorno exterior e interior, direção e borda das sombras, reflexos, foco, grão e fundo. Se uma nova vista revelar algo oculto, marque a escolha como proposta ou peça a vista necessária.

PLANO
Escolha entre reutilizar o arquivo, editar uma região, recriar o quadro em conjunto ou trabalhar em camadas. Comece pela relação espacial entre os elementos. Mantenha juntos os que se tocam. Reserve correções locais para desvios isolados. Descreva como verificar cada etapa antes de seguir.

SAÍDA
1. Resuma o objetivo, as fontes e a única lista de mudanças permitidas.
2. Faça uma ficha curta com os sinais decisivos, a evidência e como verificar cada um. Marque como pendente o que for crítico e não puder ser conferido.
3. Indique a ordem de trabalho. Separe configurações reais da interface, como formato, proporção e máscara, de instruções de desenho. Omita controles que a ferramenta não ofereça.
4. Escreva em um bloco copiável somente o prompt da próxima operação que exigir geração ou edição. Use o idioma solicitado, preserve o texto que deve aparecer na arte e mantenha os nomes dos anexos reconhecíveis. Comece pela operação e suas fontes. Declare o que preservar e o que mudar. Organize o restante conforme o risco principal. Use atributos visíveis, sem opções alternativas, lacunas, explicações, medidas sem base ou instruções incompatíveis. Se bastar reutilizar o arquivo, dispense o prompt de geração.
5. Dê os critérios de aprovação, inclusive falhas que anulam a imagem. Se eu fornecer uma tentativa, compare as regiões críticas com a referência, indique a primeira divergência que causa as demais e escreva apenas a próxima correção. Não declare que uma imagem foi testada ou aprovada sem inspecioná-la.
```

**Exemplo de pedido complementar** — “Mantenha o personagem e o estádio. Troque apenas o azul do uniforme do segundo atleta, contado da esquerda entre os quatro do primeiro plano, por verde-oliva. Preserve a sombra do tecido, o cinto, o acabamento claro e os outros atletas. Escreva a instrução para o gerador em inglês.”

## 2. Antes de escrever, defina o significado de “igual”

| Resultado pedido | Caminho de produção | Teste decisivo |
|---|---|---|
| Mesmo arquivo | Faça uma cópia direta, sem reexportação. | Mesma quantidade de bytes e comparação integral byte a byte. |
| Mesma imagem decodificada | Preserve tamanho, orientação, perfil e transparência. Se precisar converter, use formato sem perdas e verifique. | Compare as matrizes na mesma representação e profundidade de cor. Arquivos diferentes podem exibir os mesmos pixels. |
| Uma alteração com todo o resto idêntico | Use o original como base. Defina a área editável incluindo a transição. Componha o trecho corrigido sobre o original. | Zero pixels diferentes fora da área autorizada, mais inspeção do conteúdo alterado e da borda. |
| Recriação visual do mesmo quadro | Trate a imagem inteira como fonte da cena. Reproduza a composição e depois os sinais de identidade. | Compare lado a lado, por sobreposição no mesmo quadro e por recortes. Inspecione cada requisito obrigatório. |
| Mesmo personagem em nova pose, cena ou vista | Preserve os sinais de identidade. Atualize projeção, roupa, dobras e sombras conforme o movimento. | Compare partes visíveis em vistas compatíveis. Confira contato, volumes e consistência em uma vista adicional. |
| Personagem novo na mesma linguagem | Separe design próprio de construção, traço, tom, luz e textura da amostra. | Verifique se o novo design está presente e se a técnica permanece coerente. |

**O que entra primeiro.** Na montagem dos anexos, prefira a base inteira, depois recortes de identidade, guia de pose e referências complementares. Nomeie cada arquivo e confira a numeração real. No texto, antecipe o que decide o sucesso. Essa ordem serve para organizar as instruções. Ela não pressupõe um peso fixo para as primeiras palavras.

| Pedido | Começo do texto | Em seguida |
|---|---|---|
| Repetir o quadro | Operação, base, pessoas e relações espaciais | Câmera e corte, identidade, gesto, materiais, acabamento, luz e fundo |
| Alterar um detalhe | Qual região muda, de qual estado para qual estado, o que proteger | Borda, sombra, reflexo e interação com a superfície vizinha |
| Mudar a ação | Quem deve permanecer reconhecível, qual guia controla o gesto | Apoios e sobreposição, câmera, roupa, traço e integração |
| Reproduzir uma técnica | Técnica recebida de cada amostra e limites da transferência | Design novo, formas, pose, materiais, luz e apresentação |
| Cena com vários sujeitos | Quantidade, ordem, escala, ação e ponto de contato | Uma descrição por sujeito, depois profundidade, luz comum e acabamento |

**Como desempatar.** Se a foto A define a pessoa e o desenho B define a pose, conserve o rosto de A e siga a postura de B. Se B também trouxer outro figurino, descarte esse figurino. Se trocar a roupa muda a borda externa, preserve as proporções do corpo e autorize apenas o novo volume da roupa. Se houver duas fontes de igual autoridade para o mesmo atributo, resolva esse ponto antes da geração.

## 3. Ficha completa de leitura

Guarde esta ficha como registro do projeto. Envie ao gerador os dados que distinguem a imagem de outra parecida. Resolva instruções conflitantes antes de descrever a câmera ou a forma de um objeto.

Para cada atributo, preencha **valor · anexo e região · origem · condição de comparação · margem admitida · consequência do desvio**. Use *observado* para o que se vê, *medido* para uma leitura com método, *inferido* para uma hipótese, *escolhido* para uma decisão de produção e *desconhecido* para informação ausente.

| Bloco | O que extrair | Como conferir |
|---|---|---|
| Finalidade e entrega | Uso, público, tamanho de exibição, proporção da tela, orientação, dimensões, formato, perfil, transparência e margens úteis | Ver a peça no tamanho final. Conferir o arquivo exportado e o canal alfa se necessário. |
| Quadro e câmera | Ponto de vista, altura, inclinação, horizonte, convergência, encurtamento, plano, corte, respiro, foco e desfoque | Marcar bordas, linhas de fuga e o que sai de quadro. Só usar distância focal conhecida ou explicitamente proposta. |
| Composição | Quantidade, posição, escala relativa, ordem de leitura, espaços negativos, primeiro plano, fundo e quem cobre quem | Marcar caixas, centros, distâncias, linha de chão e contatos. Ver a miniatura. |
| Forma do corpo | Cabeça, pescoço, ombros, tronco, cintura, quadril, articulações, braços, antebraços, mãos, coxas, panturrilhas, pés, espessuras e curvas | Comparar eixo, silhueta e marcos no mesmo ângulo. Distinguir pele, tecido, cabelo e acessório. |
| Rosto e identidade | Formato craniano, testa, implantação do cabelo, olhos, íris, pálpebras, sobrancelhas, nariz, boca, orelhas, queixo, barba e sinais únicos | Ver lado a lado em escala compatível. Comparar largura dos olhos, espaço entre eles, alinhamento e assimetrias. |
| Ação e expressão | Fase do gesto, cabeça e tronco, eixo dos ombros e quadris, mão ativa, dedos visíveis, direção do olhar, apoio e distribuição de peso | Distinguir lado do personagem e lado da tela. Conferir o ponto em que dedos encontram objeto ou pé encontra solo. |
| Roupa e objetos | Camadas, bordas, bainhas, fechos, estampas, desgaste, encaixes, função de cada peça e deformação por contato | Conferir posição relativa, o que está por cima e continuidade das formas ocultas. |
| Técnica e superfície | 2D, foto, pintura, vetor, render ou mistura por plano. Cor, variação e interrupção do contorno, linhas internas, pincelada, textura, rugosidade e grão | Amostrar trechos equivalentes na mesma escala. Se não houver traço visível, descrever a transição de valor ou de material. |
| Cor e luz | Cor local aparente por região, áreas iluminadas e sombreadas, luz dominante, preenchimento, recorte, reflexos, sombra própria, projetada e de contato | Amostrar interiores longe das bordas. Registrar posição, tamanho da amostra e método. Conferir direção, dureza e faixa tonal por material. |
| Ambiente e texto | Profundidade, perspectiva, clima, reflexos, detalhes ao fundo, placas e letras, caixa, acentos, família aparente, alinhamento e contraste | Transcrever literalmente. Se grafia ou marca exigir precisão, aplicar a arte original em camada própria e verificar caractere a caractere. |

### Medidas que podem ser repetidas

- **Tela** — Use largura W e altura H. A origem fica no canto superior esquerdo. x aumenta à direita, y para baixo. Registre a caixa por bordas esquerda, topo, direita e base, com as duas últimas exclusivas. A fração de altura é (base − topo) ÷ H. O centro horizontal relativo é (esquerda + direita) ÷ (2W). Registre também largura e margens laterais.
- **Corpo** — Em vista compatível, defina h como a altura projetada do topo do crânio ao queixo e w como largura da cabeça. Especifique se cabelo, barba, calçado ou adereço entram. Meça ombros entre dois pontos nomeados. Diga “2,25 alturas de cabeça” ou “2,25 larguras de cabeça”. Se o crânio estiver oculto, use outro marco visível ou declare a estimativa. A caixa de quem caminha mede a projeção daquele passo.
- **Posição** — A altura relativa de um marco é (y do marco − topo da caixa) ÷ altura da caixa. Cinto e barra pertencem à roupa. Posição dos dedos também depende do gesto. Para formas sem anatomia humana use o diâmetro, eixo, roda, módulo ou vão visível mais estável.
- **Acabamento** — Compare espessura perpendicular ao contorno, separando exterior e interior, em vários trechos sem quina. Registre resolução e variação. Em cor chapada, anote amostras por região. Em gradiente, pele, vidro ou metal, descreva também a transição e o reflexo. Um código de cor do JPEG representa uma amostra daquele arquivo.
- **Incerteza** — Remarque os limites ambíguos. Se duas leituras dão 20 e 23 px, registre a variação. Uma exigência de 1 px fica sem comprovação com essa leitura. Use uma referência melhor ou redefina o marco.

## 4. Molde modular da instrução de imagem

Substitua cada campo por uma frase completa. Apague as linhas dispensáveis. Para uma edição isolada, use o bloco curto logo abaixo. Use inglês se for o idioma escolhido para o gerador. Conserve literalmente qualquer texto que deva aparecer na arte.

```text
{{OPERATION}}
{{SOURCES}}
{{PRESERVE}}
{{CHANGE}}
{{LAYOUT}}
{{CAMERA}}
{{IDENTITY}}
{{ACTION}}
{{WARDROBE_PROPS}}
{{RENDERING}}
{{LIGHT_COLOR}}
{{ENVIRONMENT}}
{{VISIBLE_TEXT}}
{{LIMITS}}
```

| Campo | Conteúdo a escrever | Origem |
|---|---|---|
| OPERATION | Recriar, editar, reposicionar ou criar. Especifique uma saída. | Pedido |
| SOURCES | Um papel por arquivo e limites de uso de cada recorte. | Anexos identificados |
| PRESERVE | Sinais indispensáveis e regiões protegidas. | Base aprovada e pedido |
| CHANGE | Diferenças permitidas e seus efeitos necessários. Omitir se não houver. | Pedido |
| LAYOUT | Quantidade, ordem, escala, proporção do quadro, centros e margens. | Composição medida ou definida |
| CAMERA | Vista, perspectiva, distância aparente, corte, foco e ângulo. | Leitura do quadro |
| IDENTITY | Construção, proporções e detalhes discriminantes do sujeito ou objeto. | Referência de identidade |
| ACTION | Postura, fase do movimento, expressão, olhar, apoio, mãos e contatos. | Referência de ação ou decisão |
| WARDROBE_PROPS | Peças, formas, posição de acessórios, materiais e sobreposições. | Figurino e objetos conferidos |
| RENDERING | Técnica por plano, contornos, modelagem de volumes, textura e acabamento. | Amostras visuais |
| LIGHT_COLOR | Cor por parte, luz e sombra, transições, reflexos e atmosfera. | Amostras e direção de arte |
| ENVIRONMENT | Fundo, profundidade, chão, sombras projetadas e relação entre planos. | Cena ou finalidade da ficha |
| VISIBLE_TEXT | Grafia literal entre aspas, posição e tratamento. | Arte ou texto aprovado |
| LIMITS | Falhas específicas que descaracterizam a peça e restrições de saída visíveis. | Critérios de aprovação |

**Edição curta** — Exemplo preenchido para o plano 40. Selecione previamente só o tecido azul visível. Preserve as partes do cinto e o acabamento claro que cruzam a região.

```text
In Image 1, recolor only the blue fabric worn by the second foreground athlete from the left. Change that fabric to olive green, keeping its existing light and shadow shapes, folds, seams and pale trim. Preserve the dark belt, buckle, skin, hair, beard, wristbands and hands. Keep the same contours, walking pose, other athletes, stadium, framing and lighting. Keep all areas outside the selected fabric unchanged.
```

## 5. Quando trabalhar em partes

| Situação | Primeira entrega | Próxima etapa se necessária |
|---|---|---|
| Um personagem com leitura clara | Uma imagem na pose e no corte pedidos. Mantenha cabeça, mãos e corpo conectados. | Ver rosto e mãos ampliados. Corrigir uma região de cada vez se o resto estiver correto. |
| Vários sujeitos em interação | Um esboço conjunto com escala, perspectiva e pontos de contato. | Tratar cada identidade em sua área. Unir mão e objeto na mesma passagem se o encaixe falhar. |
| Figura desenhada sobre outro tipo de fundo | Definir posição, escala, horizonte e luz no quadro inteiro. Manter a placa original se existir. | Separar figura, fundo e elementos à frente. Reintegrar sombras, desfoque e grão. O fundo encoberto precisa de fonte ou reconstrução declarada. |
| Personagem recorrente em vários ângulos | Fixar uma imagem-base com sinais de identidade e uma vista adicional de controle, se houver. | Produzir as vistas necessárias mantendo escala, chão, queixo, ombros, quadris e joelhos alinhados. Voltar à base aprovada em cada variação. |
| Referência para modelagem | Escolher vistas e pose conforme o uso. Frente e perfil na mesma escala ajudam a definir volume. | Acrescentar costas e três quartos para resolver dúvidas. Pose A só se útil ao projeto. Validar o modelo 3D em vistas correspondentes. |
| Rótulo, logo ou tipografia exata | Reservar a área e determinar sua perspectiva. | Inserir a arte aprovada como camada e conferir bordas, reflexos e leitura. |

**Para conservar pixels fora de uma edição** — Trabalhe na grade do original. Delimite a região permitida antes de editar. Inclua nela toda a faixa de mistura. Em um editor de camadas, mantenha a base intacta, coloque a correção por cima e limite a visibilidade da correção à região autorizada. Fora dela a opacidade da correção deve ser zero. Exporte sem perdas, sem redimensionar, e compare o arquivo exportado com a base decodificada no mesmo espaço de cor. Se a alteração exigir nova sombra fora da área permitida, resolva esse conflito antes de editar.

## 6. Dois pedidos diferentes para o mesmo plano

Os exemplos usam os arquivos do pacote v5 do plano 40. O primeiro busca a composição visual original. O segundo segue o novo design do BRUTO. O desenho de pose tem margens próprias. Usá-las no quadro completo mudaria a escala.

### A · Recriar visualmente o quadro original

Anexe somente **plano_40_original.jpg**. Configure 16:9. O arquivo de referência tem 1920 × 1080 px. Preserve-o diretamente se precisar de uma cópia exata. Para uma reconstrução visual, use a instrução a seguir.

```text
Recreate the composition of Image 1, the wide stadium shot. Keep the same four foreground athletes walking toward the viewer at the same instant. Match the 16:9 crop, the open sky above their heads, their relative heights and the grass visible below their shoes. Preserve their spacing and the original left-to-right order.

On screen left, keep the tall, slender athlete with long dark hair falling across the face, a pale teal tank and long dark shorts. Just left of center, keep the broad red-haired athlete with a squared red beard, a blue lifting suit with pale trim, a dark belt with a light buckle, gold wristbands and chalked hands. His center lies near 40% of the frame width and his visible height is about two thirds of the frame. Keep the forward leg on screen right.

To his right, keep the dark-skinned athlete with close-cropped hair, the asymmetric off-white top, green trousers and white shoes. On screen right, keep the blond athlete with swept-back hair, a red-and-white jacket, dark trousers and gold shoes. Preserve each face, gaze, arm position and step from Image 1.

Keep the thin dark contours, sparse interior lines and distinct shadow shapes on the athletes. Match the warm backlight along their edges, the cooler sky and the soft, out-of-focus stadium structures. Preserve the spectators and umbrellas at the edges, the track-side building, the grass and the small splashes near the feet. Keep the background softer than the figures. Add no new lettering or people.
```

**Primeiro teste** — Confira a ordem dos quatro atletas e o passo de cada um. Depois amplie o segundo rosto, a fivela e as mãos. Compare as duas bordas da tela. Um segundo atleta de cabeça raspada já reprova esta versão, mesmo com o estádio perfeito.

### B · Produzir o BRUTO como figura separada

Anexe **1. pose_bruto.png** e **2. estilo_para_bruto.jpg**. A segunda imagem é uma montagem com três pessoas. Use-a para a técnica. O desenho e o pedido v5 controlam a construção e o novo design, respectivamente. O exemplo conserva o fundo magenta solicitado naquela produção para recorte posterior. Se usar alfa real, substitua essa frase e configure o canal de transparência.

```text
Draw one full-body character, BRUTO, walking toward the viewer. Use Image 1, the black-and-white drawing, for the camera, projected body proportions, stride, arm positions and placement inside the tall crop. Use Image 2, the three color samples, only for the way the figures are drawn and shaded. Draw the single new design described below.

Keep the broad rounded shoulders, heavy forearms, large lowered hands, thick thighs and the advanced leg on screen right. Match the visible spacing between the hands and hips. Keep both shoes and the top of the head inside the frame, with roughly 3% of the image height clear above and below. Leave out the stray ground marks from the pose guide.

Give BRUTO a shaved head, a short thick black beard ending in one braid, warm tan skin and a cocky grin. Dress him in an olive-green lifting singlet with a brown leather weight belt. Show chalk on his hands. Preserve the body mass while adapting the head outline and clothing edges to this design.

Use the restrained dark contours, sparse joint lines, simplified facial features and distinct flat shadow shapes visible on the figures in Image 2. Keep the broad limbs visually simple. Place this single isolated figure on a uniform magenta field (#FF00FF), with no scenery, cast shadow, lettering or panel dividers.
```

**Primeiro teste** — Confira passo, volume, mãos e enquadramento contra a imagem 1. Confira traço e sombra contra a imagem 2. Compare a barba, a cabeça e a roupa com o texto v5. A barba ruiva que identifica o original no exemplo A reprova o novo design em B.

### C · Solicitar uma correção sem perder o restante

Envie a última tentativa, a referência principal e o pedido aprovado. Se o erro for só na cor, preserve o desenho. Se o erro vier do ângulo, corrija a câmera antes de ajustar olhos ou dedos.

```text
Compare a tentativa com a referência segundo o pedido aprovado. Verifique primeiro contagem, pose, enquadramento e identidade. Depois confira contatos, roupa, luz, acabamento e texto. Para cada falha, indique região, diferença observável, gravidade e o que precisa ficar protegido. Descarte diferenças que eu autorizei. Localize a causa mais ampla. Se o erro for isolado, escreva uma instrução curta para corrigir só essa região. Se afetar toda a perspectiva, retome a base e corrija a estrutura. Se tudo passar, pare. Registre o que ainda não foi possível verificar.
```

## 7. Decisão de aprovação

Antes de gastar uma tentativa, transforme o pedido em critérios explícitos. Defina o que reprova sozinho e o que admite variação. Os limites dependem do uso, da precisão da leitura e da variação aceita pelo responsável pela arte.

| Critério | Referência e método | Decisão para o exemplo A |
|---|---|---|
| Conteúdo | Contar e verificar a ordem dos sujeitos principais | Exatamente quatro atletas na ordem indicada. Figurantes ficam ao fundo. |
| Identidade | Comparar rosto, cabelo, traje e acessórios em recortes | Troca de pessoa, barba, uniforme ou lado da passada reprova. |
| Geometria | Sobrepor na mesma tela sem alinhar artificialmente o erro de posição | Verificar centros, altura, margens e linha do chão. Usar as faixas combinadas antes da geração. |
| Técnica e legibilidade | Ver contorno, sombras e separação de planos no tamanho final | Sinalizar desvio de técnica e perda de leitura separadamente. |
| Entrega | Conferir dimensões reais, corte, cores e formato solicitados | A razão 16:9 sozinha não confirma 1920 × 1080. |

**Exemplo de tolerância, apenas para ensaio** — Se a meta for altura de 714 px e a direção aceitar uma variação de 8 px, passam alturas de 706 a 722 px na mesma grade. Uma figura de 684 px falha. Uma de 714 px com o rosto errado também falha. Se faltar evidência para um item obrigatório, ele permanece pendente.

**Uso do comparador local** — Nas imagens estáticas, a comparação binária confere o arquivo inteiro. O segundo teste compara os pixels que o navegador lê em RGBA de 8 bits por canal. Para testar uma área protegida, forneça uma máscara PNG opaca do mesmo tamanho, com preto puro onde deve ser preservado e branco puro onde pode mudar. Essa é a convenção do comparador. Confira a convenção do editor antes de usar a mesma máscara.

**Como encerrar a revisão** — Classifique cada requisito como aprovado, reprovado ou pendente. Uma falha obrigatória reprova a versão. Uma verificação obrigatória em aberto impede a aprovação final. Separe fidelidade, qualidade técnica, coerência do estilo, eficácia da imagem e conformidade da entrega.

**Registro reutilizável** — Guarde a base, versões dos anexos, ferramenta e modelo, controles efetivos, texto enviado, imagem resultante, custo, falha principal e veredito. Mantenha o último resultado aprovado. Se um desvio se repetir, altere uma variável por tentativa e registre o efeito. Se a geração continuar deslocando a mesma geometria, passe a um desenho controlado, composição ou modelo 3D conforme o uso.

**Teste da ordem ou das etapas** — Compare duas estratégias sob orçamento igual. Mude só uma variável por teste. Exemplo 1, mesma instrução com a composição no início ou no fim. Exemplo 2, cena completa ou montagem em camadas, incluindo o custo de integração. Mantenha os anexos, a versão do modelo e a entrega final comparáveis. Embaralhe os resultados, inclua a referência e uma falha conhecida como controles, registre todas as tentativas e valide em outro quadro. Escolha pela proporção de entregas aprovadas e pelo custo por entrega aprovada. Sem esse teste, a ordem proposta aqui continua sendo uma recomendação de trabalho.

