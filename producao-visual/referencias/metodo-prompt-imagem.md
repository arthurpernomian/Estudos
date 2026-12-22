# Método: como montar o prompt de uma geração de imagem a partir de uma referência medida

Estado: **PROPOSTA (22/12/2026), aguardando aprovação do usuário.**

Pedido do usuário: "está muito ruim, longe dos parametros de referencia. Eu acho que voce não está sabendo pedir e gerar o
prompt certo. Vamos arrumar isso. Como criar o prompt perfeito para uma geração de imagens. Partindo do pressuposto que
voce conseguiu extrair as informacoes do vídeo referencia. Faça o prompt extremamente detalhado"

**Fontes.**
- Abertas nesta sessão:
  - skill `image-generation`, com a regra da prosa, o esqueleto de 6 partes, o enquadramento positivo, a lista do que
    preservar e a regra de regerar em vez de editar uma base quebrada;
  - skill `nano-banana`, com as referências indexadas por papel e a descrição de estilo travada;
  - parâmetros dos modelos lidos na CLI do Higgsfield (`higgsfield model get`).
- O resto vem dos erros medidos nas gerações de 21 e 22/12 (`what-if-producao-3d/producao/higgsfield/bruto-2026-12-21.md`).
- Marcado "de memória, não conferido" onde for o caso.

**Teto, dito antes.** O prompt perfeito não existe. Nenhum texto garante uma medida exata, porque o modelo de imagem não
mede pixels. O método aumenta a chance de acertar e acrescenta uma régua para recusar o que não acerta. O que decide é a
medição depois da geração e a aprovação do usuário.

## Por que os prompts de 21 e 22/12 falharam (diagnóstico)
| erro | efeito medido | regra que corrige |
|---|---|---|
| números soltos ("6.7 heads tall") | o Rodin deu 4,3 cabeças; o conceito 1 acertou só de raspão | R3: traduzir cada número em marcos do corpo e em comparações |
| "realistic adult proportions" num desenho de cartum | puxou anatomia realista e de academia | R4: nenhuma palavra que puxe para outro estilo |
| negações ("no muscle lines", "do NOT copy") | as linhas de músculo continuaram | R5: dizer o que se quer, de forma positiva |
| a referência servia só para o estilo | a forma do corpo foi inventada pelo modelo | R2: a referência também serve de molde de proporção e silhueta |
| estilo descrito de forma vaga ("thick outline, flat colors") | linhas e sombras diferentes das do original | R6: usar os valores medidos (cor da linha, número de tons, borda dura, cor da sombra) |
| editar uma base errada (conceito 2) | a silhueta não mudou (medido) | R9: forma errada → regerar, não editar |
| uma tentativa por vez, sem régua de aceite | aprovar ou reprovar "no olho" | R10: 4 variantes, medidas com uma régua escrita antes |

## As regras
1. **Separar as duas fontes.** O **estilo** é *como* se desenha e vem medido do original. O **design** é *o que* o
   personagem é e pertence ao projeto. O prompt diz qual referência dá o quê.
2. **Toda referência tem um papel declarado.** Exemplo: "Imagem 1 = molde de proporção, silhueta, traço e sombreamento;
   copiar o corpo e o jeito de desenhar, trocar o rosto, a roupa e as cores pelos da descrição".
3. **Números viram marcos.**
   - Errado: "6,7 cabeças".
   - Certo: "o cinto fica na altura de 3 cabeças a partir do topo; as pontas dos dedos chegam ao gancho do short; a barra
     do short fica no meio da coxa; da barra do short à sola dos pés vai 1/3 da altura total; a cintura tem 3/4 da largura
     dos ombros".
   - O número entra como reforço, depois do marco.
4. **Nenhuma palavra que contradiga o estilo.** "Realistic", "detailed anatomy", "muscular definition" e "cinematic
   lighting" puxam o modelo para longe do desenho chapado.
5. **Enquadramento positivo.** Trocar "sem linhas de músculo" por "cada braço desenhado como uma forma lisa, com 2 a 3
   linhas de contorno". Exclusões duras (sem texto, sem fundo) só no fim.
6. **Estilo com os números da ficha**, em palavras que o modelo entende:
   - cor e peso da linha;
   - número de tons e se a borda é dura;
   - cor da sombra (fria ou quente);
   - de onde vem a luz;
   - saturação.
7. **Prosa em blocos rotulados:** PAPÉIS DAS IMAGENS → ENQUADRAMENTO → CORPO → ROSTO → ROUPA → CORES → TRAÇO E SOMBRA →
   FUNDO E EXCLUSÕES. Frases curtas, uma ideia por frase.
8. **Prompt do tamanho necessário.** Cada frase precisa mudar alguma coisa no resultado; repetir só o que é crítico
   (proporção), no máximo duas vezes.
9. **Editar só detalhe.** Proporção, silhueta e pose erradas pedem regeração. Quando for editar, o pedido leva a lista
   completa do que preservar.
10. **Régua de aceite escrita antes de gerar.** Gerar 4 variantes, medir cada uma com o mesmo script e mostrar ao usuário
    só as que passam. Se nenhuma passar, dizer isso e mexer no prompt, não na régua.
11. **Escolher o modelo pela tarefa e registrar a escolha:** modelo, versão, parâmetros, referências e custo
    (`padrao/prompts/`).
12. **Guardar cada versão do prompt ao lado da imagem.** A diferença entre a versão anterior e a nova ensina qual
    alavanca mexeu em quê.

## Modelo (escolha e alternativas)
| modelo (Higgsfield) | custo por imagem (conferido em 22/12) | por que usar ou não |
|---|---|---|
| Nano Banana 2 (`nano_banana_flash`) | 1,5 | padrão da skill para personagem de desenho; aceita várias referências |
| Nano Banana Pro (`nano_banana_2`) | 2 | mesma família, mais capaz (de memória, não conferido); **primeira escolha para o molde** |
| GPT Image 2.6 (`gpt_image_2_6`) | 0,75 | padrão geral do Higgsfield; bom para seguir instruções longas (de memória, não conferido) |
| Seedream 5.0 Pro (`seedream_v5_pro`) | 2,5 | indicado pela skill para folha de personagem |

Proposta: as mesmas 4 variantes no Nano Banana Pro e no GPT Image 2.6, cerca de 11 créditos no total. Comparar com a mesma
régua. O ganhador vira o padrão.
