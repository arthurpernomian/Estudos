# Lições medidas na geração de imagem (registro reutilizável)

Estado: **aprovado pelo usuário em 22/12/2026** ("Aprovar e gerar B5"). Complementa `molde-prompt-personagem.md` (v2, §7
"Registro reutilizável") e `metodo-prompt-imagem.md`.

**Por que este arquivo existe.** Eu não aprendo sozinho entre uma sessão e outra: a sessão seguinte só sabe o que está
escrito no repositório. Cada lição entra aqui com a evidência (rodada, quantas imagens passaram) e é lida **antes** de
escrever um prompt novo. Lição sem medida fica como hipótese.

Caso de origem: BRUTO (what-if-producao-3d, `producao/higgsfield/`), Nano Banana 3, 9:16, 2K.

| # | lição | evidência | situação |
|---|---|---|---|
| L1 | Texto para 3D não obedece medidas ("6.7 heads") | Rodin: 4,3 cabeças | confirmada (1 caso) |
| L2 | Números soltos no prompt não fixam proporção; uma **imagem-guia de pose** fixa | conceitos 1 e 2 erraram; com `pose_bruto.png`, 31/31 ficaram entre 93,2% e 94,4% de altura (alvo 93,95%) | confirmada |
| L3 | Editar uma base com a forma errada não muda a silhueta | conceito 2: largura igual à do conceito 1 (medido) | confirmada |
| L4 | Referência de estilo com uma pessoa musculosa puxa todos para fisiculturista | rodada 1: 2/2 | provável |
| L5 | "One smooth, heavy rounded mass ... single short line at the elbow and knee" tira a definição muscular | B3: 12/12 lisos | confirmada |
| L6 | Cor da pele em hex (lit/shadow) é seguida com precisão | B3 e B4: 28/28 entre #e9c29f e #ebc49f (alvo #e9c4a2) | confirmada |
| L7 | "Intimidating, serious" sozinho dá cara de preocupado (sobrancelha erguida no meio) | B3: 2/12 duras | confirmada |
| L8 | "Eyebrows pulled down and together ... inner ends lowest ... never worried or sad" endurece a expressão | B4-A: 5/8 duras | confirmada |
| L9 | "Head shaped like the head in Image 1" traz a forma **e o cabelo** da referência | B4-B: 5/8 com cabelo | confirmada; corrigido com "Take only the shape of that head, not its hair: ... completely bald" (B5: 8/8 carecas) |
| L10 | Pedir contorno "bold ... thicker on the outer silhouette" engrossa a linha | densidade de linha 3× maior (B4-B contra B4-A) | confirmada |
| L11 | Mudar 3 coisas de uma vez acerta duas e quebra uma sem dar para saber qual | B4-B | confirmada; preferir uma variável por vez |
| L12 | GPT Image 2.6 ignorou o fundo magenta (preto com halo) | 1/1 | hipótese (1 imagem) |
| L13 | Pela CLI o `--batch_size 4` gera 4 imagens, mas devolve só a 1ª; as outras estão em `generate list` | B3 e B4 | confirmada |
| L15 | Pedir sombra de borda dura "covering about the right third" de cada parte **não** aumenta os planos de sombra | B5: 0/8 | confirmada (1 rodada); tentar uma imagem de referência de sombreamento |
| L16 | "Eyes fully open and alert ... never sleepy" tira o olhar sonolento | B5: 6/8 duras e abertas (B4-B: 2/8) | confirmada |
| L14 | O Unlimited do Higgsfield vale só no site, com o botão ligado; pela CLI cobra, e automação é proibida | página oficial aberta em 22/12 | confirmada |

**Como usar:** antes de escrever um prompt, ler esta tabela; depois de cada rodada, acrescentar ou atualizar a linha, com
o número de imagens que passaram.
