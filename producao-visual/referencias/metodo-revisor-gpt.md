# Método do revisor externo (GPT) — PROPOSTA de 21/12/2026, aguarda aprovação do usuário

Pedido do usuário (21/12/2026):
> "Antes eu preciso que você crie um método para deixarmos ele o mais profissional possivel. eu preciso que ele saiba tudo,
> porque só assim ele vai conseguir apontar o defeito e saber como corrigir. Além disso, preciso que você aapresente os
> limites dele e como podemos contornar. Você vai ensinar o gpt e ele vai te ensinar. o que ele apresentar de maneira
> insatisfatatoria voce vai precisar corrigir"

Origem: a 1ª versão dos personagens do plano 40 foi reprovada ("você está passando pano para suas decisões"). Eu comparava
cada versão com a anterior, não com o original. O revisor existe para impedir isso: um segundo modelo, de outra empresa,
olha o nosso render **contra o original** e aponta o que falta, antes de eu entregar.

## 1. Papéis
| quem | faz | não faz |
|---|---|---|
| **GPT (revisor)** | compara nosso render com o original; lista erros com lugar, evidência, gravidade e correção | aprovar entrega; medir números; ver código |
| **Claude (eu, executor)** | monta o briefing; mede; renderiza; corrige; julga cada apontamento do revisor e explica quando rejeita | entregar sem passar pelo revisor; rejeitar apontamento sem motivo escrito |
| **Usuário** | aprova o método, as versões e as regras | — |

## 2. O que o revisor precisa saber (briefing) — "ele precisa saber tudo"
O GPT não lembra de uma chamada para a outra. **Todo o conhecimento vai em cada chamada**, num briefing versionado
(`ferramentas/revisor/briefing-plano40.md`), montado a partir das fontes do projeto:

1. **O que é o projeto e o que queremos:** recriar o estilo do original, com personagens próprios (design diferente não é erro;
   estilo, qualidade e movimento são).
2. **Medidas do original** (Estudo C §9, Bíblia 1.1, e as medidas do plano 40 feitas em 21/12): cadência de poses, ritmo do
   passo, base dos pés, cor e espessura da linha, sombra de 2 tons, névoa, foco, sombra de contato, proporções.
3. **Como o nosso render é feito e quais botões existem:** a lista de parâmetros que eu posso mudar (caminhada, abertura
   de braços e pernas, folga e alisamento das roupas, mechas do cabelo, linha, câmera). Assim a correção que ele propõe vira
   uma mudança concreta, não um conselho vago.
4. **Os designs dos personagens** (gerar_prompts.py): para ele não marcar como erro uma cor ou um figurino escolhido.
5. **A checklist por parte** (§4), para ele cobrir tudo e não só o que salta aos olhos.
6. **O que ele já errou antes** (`ferramentas/revisor/correcoes-ao-revisor.md`): apontamentos rejeitados, com o motivo.
   É assim que eu "ensino" o GPT: as correções entram no briefing das próximas chamadas.

## 3. O que o revisor recebe a cada revisão
| material | para quê |
|---|---|
| Quadros do original e nossos **no mesmo instante** do plano, lado a lado | estilo, proporção, roupa, cabelo, rosto |
| **Recortes ampliados** (rosto, mãos, pés, barra da roupa) | detalhe que some quando a imagem é reduzida |
| **Folhas de quadros numerados** (sequência inteira, só pés ou só corpo) | movimento: ele não vê vídeo, vê a sequência |
| **Tabela de medidas** feitas por mim (original × nosso) | números que ele não consegue medir bem numa imagem |

## 4. Checklist que o revisor deve cobrir (plano 40)
- **Caminhada:** ritmo (passos/s), base dos pés (afastamento, sem cruzar), peso (descida do corpo no apoio), balanço dos
  braços, pé escorregando no chão, contato do pé com o chão, pose de cada quadro natural.
- **Roupas:** volume e folga (não "tinta no corpo"), barras e acabamentos, caimento, dobras, espessura, borda limpa.
- **Cabelos:** volume, mechas, silhueta, linhas internas, não parecer bloco único.
- **Rostos:** olhos (pálpebra, íris, brilho), sobrancelha, nariz, boca, expressão, linhas do rosto.
- **Proporções e formas:** cabeça, ombros, mãos, pés, como no estilo do original.
- **Linha:** cor, espessura, onde aparece (silhueta, dobras internas), consistência.
- **Sombra e luz:** 2 tons, borda dura, direção da luz, recorte de luz.
- **Integração:** sombra no chão, névoa, foco, cor geral.

## 5. Formato da resposta (obrigatório)
JSON: para cada erro → `gravidade` (grave/média/leve), `onde` (personagem, parte, quadro), `evidencia` (qual imagem e o que se
vê nela), `o_que`, `como_corrigir`, `parametro` (o botão da lista do briefing, ou "fora da lista"), `confianca` (alta/média/baixa).
Mais: `nota_aderencia` (0-10), `aprovado` (sim/não), `resumo`, e `nao_avaliavel` (o que não dá para julgar com o material).

## 6. Limites do GPT e como contornar
| limite | efeito | como contornar |
|---|---|---|
| Não vê movimento numa imagem parada; vídeo não entra direto | não julga ritmo nem escorregão | folhas de quadros numerados + tabela de medidas (ritmo, base, deslocamento) feitas por mim |
| Não mede bem pixels, cores e tamanhos | números inventados ou vagos | eu meço; ele julga a medida; números dele não valem como medida |
| Pode inventar defeito (alucinação) | correção errada | toda falha precisa de evidência numa imagem; eu confiro cada uma; controle "original × original" deve sair quase limpo |
| Pode ser vago ("melhorar o cabelo") | não dá para agir | formato exige `como_corrigir` e `parametro`; apontamento vago volta para ele pedir detalhe |
| Muda de opinião entre chamadas | resultado instável | rodar 2 vezes nos pontos de decisão; vale o que aparece nas duas |
| Imagem reduzida (~1280 px) perde detalhe fino | não vê linha fina, olho, barra | recortes ampliados |
| Não vê o código nem a cena 3D | sugere o que não dá para fazer | lista de parâmetros no briefing; "fora da lista" vira tarefa à parte |
| Não lembra das chamadas anteriores | repete erros já corrigidos | briefing completo + histórico de correções em cada chamada |
| Tende a agradar ou a sempre achar algo | nota inflada ou crítica inventada | calibração com casos de resposta conhecida (§7); comparar sempre com o original, nunca com a versão anterior |
| Crédito e limite de uso da API | 21/12: o erro 429 era **falta de crédito** na conta (`credit_balance_exhausted`), não limite de uso | a ferramenta para na hora e avisa; o usuário adiciona crédito em platform.openai.com > Billing; limite de uso real: espera crescente; uso de tokens registrado em cada relatório |
| Gosto não é medida | discordância de estilo | a aprovação final é sempre do usuário |

## 7. Calibração (antes de valer)
Casos com resposta conhecida, rodados com o mesmo briefing:
1. **Original × outro quadro do original:** deve sair aprovado, nota alta, sem erro grave (mede falso positivo).
2. **Original × versão "pintada" antiga (reprovada):** deve sair reprovado, com roupa pintada e rosto vazio entre os erros.
3. **Original × 1ª versão modelada (reprovada pelo usuário):** deve achar os problemas que o usuário apontou
   (caminhar pouco natural, roupa como tinta, cabelo em bloco).
4. **Defeitos plantados** (no nosso render do quadro 40): sem contorno, personagens desfocados, cor geral errada (ciano).
   Deve achar cada um.
Critério proposto: acerta 1, 2 e 3; acha os 3 defeitos plantados; resultado registrado em
`ferramentas/revisor/calibracao.md`. Mudou o modelo ou o briefing: calibrar de novo.

## 8. Ciclo de trabalho (eu ensino, ele ensina)
1. Eu monto o material (§3) e chamo o revisor com o briefing.
2. Para cada apontamento, eu decido e escrevo: **aceito** (vira correção e, se for regra geral, entra na checklist) ou
   **rejeito** (com o motivo; entra em `correcoes-ao-revisor.md` e no próximo briefing). Apontamento vago volta para ele.
3. Corrijo e renderizo de novo; nova revisão, **sempre contra o original**.
4. Paro quando não sobra erro grave e o que sobra está explicado. Só então levo ao usuário, com o relatório do revisor junto.
5. Tudo fica registrado em `producao-visual/recriacao/.../3d/plano40/revisoes/` (relatório, decisões minhas, uso de tokens).

## 9. Situação em 21/12/2026, 19:00
- Método, briefing (`ferramentas/revisor/briefing-plano40.md`) e ferramenta (`ferramentas/revisor_gpt.py`) prontos.
- **Calibração não rodou:** a conta da OpenAI do usuário está sem créditos. Nenhuma revisão do GPT foi feita ainda.
- Até haver crédito e calibração aprovada, o revisor **não vale**; nenhuma entrega é apresentada como "revisada pelo GPT".

## 10. Revisor substituto: um Claude separado (decisão de 21/12/2026, enquanto não há crédito na OpenAI)
Pedido: "não consegui colocar créditos lá. Use outro claude para isso por enquanto."
- **Como roda:** um agente novo, sem acesso à minha conversa nem às minhas conclusões. Recebe só o briefing, a checklist, as
  imagens (original × nosso), as medidas e o arquivo de correções. Responde no mesmo formato JSON do §5.
- **Calibração:** os mesmos casos do §7, com os pares **embaralhados e sem rótulo** (ele não sabe qual é o controle).
- **Limites a mais, e como contornar:**
  | limite | contorno |
  |---|---|
  | mesma família de modelo que eu: pode ter os mesmos pontos cegos | não recebe o meu julgamento; o critério é sempre o original; a aprovação final é do usuário; volta ao GPT quando houver crédito |
  | pode ser complacente com o trabalho de "outro Claude" | o pedido diz que o trabalho foi reprovado antes e exige comparar com o original, sem "melhorou" |
  | vê imagens paradas, como o GPT | folhas de quadros numerados e medidas |
- **Vantagem:** pode ler o código e conferir se a correção que propõe existe como parâmetro.
