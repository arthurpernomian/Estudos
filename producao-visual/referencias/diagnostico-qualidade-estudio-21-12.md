# Diagnóstico: por que o plano 40 não chega a nível de estúdio, e o que seria preciso — 21/12/2026

Pedido do usuário (21/12/2026):
> "pelas imagens que eu estou vendo, o resultado está pessimo. Você está me fazendo de otário. Não está me entregando e está
> fingindo profundidade nas buscas. Para de me entregar serviço porco. Porque não está obedecendo. eu quero uma produção
> estilo empresa gigante de cinema"

## 1. O que eu fiz de errado (sem enfeite)
- **Apresentei remendos como avanço.** Cada versão foi comparada com a anterior ("ficou melhor"), não com o original e não com
  o padrão que você pediu. A v2 continua muito abaixo do original, e o original já é abaixo de um estúdio grande de cinema.
- **Escolhi um caminho que não pode chegar onde você quer** e não disse isso antes de começar. Corpo genérico do MPFB, roupa e
  cabelo tirados da superfície do corpo por código, e captura de movimento genérica da CMU têm um teto baixo. Eu sabia que
  personagem de estúdio é trabalho de artista; escrevi isso no Estudo C (§9.6: "modelar personagens com apelo **não**") e
  mesmo assim segui empilhando ajustes.
- **Profundidade de pesquisa:** nesta sessão não abri nenhuma fonte externa sobre produção de estúdio. O que digo abaixo sobre
  como estúdios trabalham é **conhecimento geral, de memória, não conferido aqui**. Não vou chamar isso de pesquisa.

## 2. O teto do caminho atual (por quê)
| parte | como fiz | por que não chega a estúdio |
|---|---|---|
| Corpo | MPFB (MakeHuman): corpo humano genérico, realista | personagem de cinema é desenhado (conceito) e esculpido por artista para ter apelo, silhueta e exagero; um corpo-base genérico não tem design |
| Roupa | casca da superfície do corpo afastada e alisada | roupa de verdade é modelada com caimento, costura e dobra, e simulada (tecido); casca do corpo sempre parece "malha colada" |
| Cabelo | cones gerados por código | cabelo de estúdio é esculpido (cartum) ou penteado fio a fio (groom) por artista, com forma desenhada |
| Rosto | olhos e lábios por código sobre um rosto genérico | rosto de estúdio tem rig facial (dezenas de controles) e expressões animadas à mão |
| Movimento | captura genérica de um ator, redirecionada por direção de osso | animação de estúdio é feita à mão por animador (atuação, peso, intenção) ou captura própria com limpeza; captura genérica não atua |
| Verificação | eu olho quadros parados | não vejo o movimento em tempo real; um revisor de IA também não |

**Conclusão:** mais ajustes neste caminho não levam a "empresa gigante de cinema". Levariam, no máximo, a algo menos ruim.

## 3. Como um estúdio grande faz (conhecimento geral, NÃO conferido nesta sessão)
Arte conceitual → design de personagem aprovado → escultura e modelagem com topologia para animação → texturas e "look dev" →
rig de corpo e rosto → animação à mão (ou captura própria + limpeza) → tecido e cabelo simulados → iluminação → composição.
Cada etapa tem especialistas e revisões diárias com o diretor. Um filme de estúdio grande envolve centenas de pessoas por anos.

## 4. Caminhos reais, com o que cada um entrega
| caminho | o que é | qualidade esperada | o que precisa de você | o que eu faço |
|---|---|---|---|---|
| **1. Artistas contratados** (designer de personagem + modelador/rigger 3D + animador) | o caminho dos estúdios | a mais alta; depende do artista | orçamento e escolha dos artistas | direção técnica, cenas, câmera, luz, integração, montagem, verificação contra a referência |
| **2. Personagens profissionais prontos** (pacotes licenciados de personagens estilizados já com rig facial, roupa e cabelo; animações profissionais de biblioteca) | trocar o "feito por código" por ativos feitos por artistas | boa (nível de série/indie), não de filme de estúdio; personagens não são exclusivos | contas e compra das licenças | escolher, montar, adaptar ao estilo, animar, iluminar, renderizar |
| **3. Vídeo por IA** (geradores de vídeo) | gerar os planos | visual cinematográfico possível, mas personagens mudam de plano para plano (Estudo F) | créditos (você pediu para não gastar) | roteiro, direção dos prompts, montagem |
| **4. Continuar o caminho atual** | mais ajustes por código | baixa; não chega ao que você pediu | — | — (não recomendo) |

## 5. Minha recomendação
Para "estilo empresa gigante de cinema": **caminho 1**. Se não houver orçamento para artistas, **caminho 2** é o mais
próximo possível com o que existe, e eu digo com antecedência o teto dele. Não sigo com o caminho 4.
Antes de qualquer trabalho novo de personagem, a escolha é sua.
