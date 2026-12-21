# Método: gerar imagens no estilo de uma referência (ChatGPT e similares)

_De 21/12/2026, aprovado pelo usuário em 21/12/2026. Nasceu do 1º teste real: com prompts de texto e a referência só "anexada", as fichas de
personagem saíram fora do estilo (chapadas, olhos grandes, proporções infantis) e só o cenário ficou próximo._

## O que aconteceu na v1 (observado) e as hipóteses para explicar
Observado no 1º teste (caso What If, ver `padrao/anti-exemplos/README.md`): fichas chapadas, olhos grandes,
proporções infantis; só o cenário ficou próximo. As explicações abaixo são **hipóteses**: pela saída não dá para
ver como o modelo processou a imagem anexada. Cada uma vem com o teste que a confirma ou derruba.

- **A referência foi anexada, mas parece não ter sido "lida".** O modelo pode ter usado a imagem só como sugestão vaga.
  Lição prática que adotamos: pedir que o modelo descreva a referência antes de desenhar. Teste: gerar a mesma
  imagem com e sem essa etapa de descrição e mostrar os resultados a um avaliador em ordem embaralhada.
- **O estilo foi descrito com adjetivos** ("cel-shaded", "bold outlines"). Cada modelo interpreta do seu jeito;
  no teste, "cartoon" puxou para o desenho infantil genérico. Teste: trocar adjetivos por regras visuais
  verificáveis (ver "Como escrever o DNA do estilo").
- **As fichas foram feitas sobre fundo cinza liso** e saíram chapadas, sem a luz do filme, contaminando as imagens
  seguintes. Opções: o fundo neutro facilita comparar a silhueta (bom para a equipe de modelagem); o teste sob a luz
  da cena mostra se o personagem se integra (bom para a direção de arte). Quando a luz importa, faça os dois.
- **Não havia o que proibir.** Chibi, olho grande e vetor chapado apareceram como "padrão" do modelo. **Neste projeto**
  eles são vetados por nome (anti-exemplos do padrão). Na base geral, não são defeito: em mangá chibi, desenho
  infantil ou ilustração plana podem ser exatamente o estilo pedido. Liste exclusões quando elas conflitarem com
  a intenção da obra.

## Método por imagem, com registro que permita repetir em outra sessão
1. **Analisar:** anexar a referência e pedir uma descrição em 9 pontos (câmera, corte, posição, luz, cor, linha,
   sombreamento, proporções, textura). O modelo "olha" antes de desenhar, e você confere se ele entendeu, apontando na referência onde está cada coisa descrita (ex.: "sombra de borda dura no lado esquerdo do rosto").
2. **Gerar:** o prompt traz:
   - **DNA do estilo:** como o original é desenhado, observado e medido;
   - **o que manter** da referência: os atributos que não podem mudar, escolhidos conforme a finalidade (a v1 usou uma lista de 8 itens);
   - **o que mudar** (personagens e cenário próprios);
   - os tópicos do plano;
   - **o que nunca fazer:** exclusões justificadas (neste projeto, a lista nominal dos vícios do modelo) e o que pode mudar.
3. **Autoavaliar e corrigir:** o modelo compara a imagem com a referência, ponto por ponto e região por região (a v1 usou notas de 1 a 5 em 12 pontos), e gera uma versão corrigida. Essa autoavaliação só orienta a próxima tentativa; quem decide é a medição e o seu olho.
4. **Medir:** `ferramentas/verificar_imagem.py GERADA REFERENCIA` compara brilho, saturação, contraste, sombreamento suave,
   detalhe, contorno escuro e paleta (ΔE2000). Fora da tolerância, a ferramenta diz o que pedir na correção.
5. **Conferir de olho:** enquadramento, conteúdo, construção e intenção, lado a lado. A ferramenta mede alguns números de imagem (brilho, saturação, contorno etc.); eles ajudam, mas não provam que o estilo é o mesmo nem que a composição está certa.

## Como escrever o DNA do estilo
Observar recortes ampliados do original e escrever **regras verificáveis**, não adjetivos:
- quantos tons por superfície;
- se a borda da sombra é dura ou suave;
- cor e espessura da linha (em px a 1080p);
- proporção cabeça/corpo;
- tamanho do olho;
- nível de saturação em %;
- cor da sombra;
- névoa e grão.

Medir o que dá para medir (`verificar_imagem.py` nos próprios quadros originais) e colocar os números no texto.

## Calibração
`ferramentas/teste_verificar_imagem.py`: um quadro original levemente recortado e recomprimido **passa**; saturado,
clareado, achatado e com contorno grosso **reprovam** no critério esperado. Resultado: 5/5 em 21/12/2026, repetido
na verificação das etapas 7–9 no mesmo dia, com o quadro
`producao-visual/recriacao/what-if-1000-pound-weights-min1/referencias-originais/plano_31.jpg`.
Limite: são só 5 alterações num único quadro. Isso mostra que a ferramenta reage às alterações testadas; não é uma
taxa de acerto para imagens novas.

## Limites
- A ferramenta compara com **um** quadro de referência. Dois planos diferentes do próprio original já podem "reprovar"
  entre si, porque o conteúdo muda as medidas. Por isso compare sempre com o quadro do **mesmo** plano.
- Fichas de personagem não têm quadro equivalente no original: a medida serve de indício, e o julgamento é de olho.
- As notas que o ChatGPT dá a si mesmo (mensagem 3) não são confiáveis sozinhas: a medição e o seu olho decidem.

## Matriz de variações controladas (opções)

| Opção | Quando e para quem | O que extrair da referência | Como reproduzir | Como verificar |
|---|---|---|---|---|
| Ficha neutra (fundo liso) | Equipe de modelagem, que precisa ver forma e proporção | Proporções, ângulo e silhueta | Gerar as mesmas vistas (frente, perfil, três quartos) | Comparar pontos de referência (olhos, ombros, mãos) em poses que não foram usadas no ajuste |
| Teste de cena | Direção de arte e público final | Luz, contraste, materiais e o que fica na frente do quê | Colocar o personagem em fundos com iluminações diferentes | Ver o contato com o chão e o contorno do recorte em movimento |
| Edição localizada | Continuidade entre planos | A região a editar e uma faixa de transição em volta | Editar só a região e manter o resto igual ao original | Medir quanto mudou fora da região, como no Estudo F §16 |

Antes de comparar, decida quantas tentativas cada opção terá, para nenhuma ganhar só por ter tido mais chances.
Registre o modelo, a conversa ou contexto, as entradas, os parâmetros, as falhas e o tempo até uma saída utilizável.
Mostre as imagens ao avaliador em ordem trocada a cada vez, para ele não adivinhar qual é qual. Se a forma do
personagem continuar instável, teste outros caminhos separadamente (desenho à mão, boneco 3D com esqueleto,
composição em camadas) e compare o custo total, incluindo as correções.
