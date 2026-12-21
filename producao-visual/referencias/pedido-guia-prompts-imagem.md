# Pedido reescrito: guia de prompts para gerar imagens (RASCUNHO para o usuário aprovar)

_21/12/2026. Versão melhorada destes pedidos do usuário:_
> "Vamos usar o caminho C também. Eu preciso que você entenda como fazer um prompt para gerar imagens a fim de obter o melhor resultado possivel da IA. para chegar em um resultado de imagem, voce vai ter que primeiro entender quais informacoes extrair da imagem e o que cada uma delas influencia no prompt. Depois você tem que entender como pedir. Se é em partes ou de uma vez. Quais as limitações do gpt, como contorna-las"
> "Eu quero que você melhore o meu prompt acima"

---

## O pedido, reescrito

**Objetivo.** Criar um guia de prompts para gerar imagens com IA (ChatGPT em primeiro lugar) que chegue o mais perto possível de uma imagem de referência. Ele será usado em dois caminhos:
- **Caminho A:** imagens em camadas, animadas por código.
- **Caminho C:** material de pré-produção para um pipeline de estúdio: fichas de personagem, cenário-mestre e arte conceitual para 3D e animação 2D.

**Contexto.** Projeto de recriação do 1º minuto de "What If You Wore 1,000-Pound Weights for 10 Years?", com personagens e cenário próprios. Já existem:
- o DNA do estilo;
- os prompts v3;
- a ferramenta `verificar_imagem.py`;
- o método de 3 mensagens.

As tentativas v1 e v2 mostraram os problemas: imagens chapadas, olhos grandes, saturação errada e cenário que muda de uma imagem para outra.

**Faça em 4 etapas, nesta ordem:**

1. **O que extrair de uma imagem de referência.** Monte a lista completa de atributos visuais:
   - câmera e lente;
   - enquadramento e composição;
   - profundidade e atmosfera;
   - luz;
   - cor;
   - linha;
   - sombreamento e técnica de renderização;
   - proporções e anatomia;
   - rosto e olhos;
   - materiais e textura;
   - estilo e mídia;
   - conteúdo e ação;
   - texto na imagem.

   Para cada atributo, informe:
   - **como extrair:** de olho, medido com ferramenta, ou pedindo ao modelo que descreva;
   - **como escrever no prompt:** com as palavras que funcionam e as que atrapalham;
   - **o que ele muda no resultado e quanto pesa:** alto, médio ou baixo;
   - **como conferir** se o resultado respeitou esse atributo.

2. **Como pedir.** Compare as estratégias:
   - prompt único;
   - em partes (fichas → cenário-mestre → camadas → plano);
   - várias mensagens (analisar → gerar → autoavaliar);
   - editar a imagem anterior ou gerar de novo;
   - texto ou imagem de referência.

   Diga quando usar cada uma, com o motivo, e qual é a ordem recomendada para este projeto.

3. **Limites do modelo e como contornar.** Para cada limite, informe:
   - **o sintoma:** como aparece;
   - **a causa provável;**
   - **o contorno:** no prompt, no fluxo ou na edição por código;
   - **como verificar** se o contorno funcionou.

   No mínimo, estes limites:
   - consistência entre imagens;
   - tendência a estilos genéricos;
   - texto dentro da imagem;
   - mãos e anatomia;
   - proporção 16:9 e tamanhos de saída;
   - fundo transparente;
   - contagem e posição exata de objetos;
   - perspectiva e escala;
   - perda de qualidade a cada nova edição;
   - memória do chat;
   - recusas por personagens ou marcas de terceiros.

4. **Caminho C.** Explique:
   - o que a geração de imagem entrega para um pipeline de estúdio (ficha de giro, folha de expressões, cenário-mestre, arte conceitual de cor, storyboard);
   - em que formato cada coisa deve sair para ser usada em 3D (Blender) e em animação 2D;
   - quais partes do caminho C o código consegue automatizar daqui e quais precisam de artista.

**Fontes.** Siga a regra do `CLAUDE.md`:
- primeiro a documentação oficial dos modelos e ferramentas;
- depois livros e artigos de referência;
- cite a fonte de cada recomendação;
- marque como "não conferido" o que vier de memória.

**Teste antes de recomendar.** Cada recomendação importante precisa ser validada num caso real deste projeto:
- **com teste A/B:** o mesmo plano gerado com e sem a técnica, medido com `verificar_imagem.py` e conferido de olho;
- **quem gera:** o usuário gera no ChatGPT, porque não gastamos créditos;
- **sem teste:** o que não puder ser testado fica marcado como hipótese.

**Entregas:**
- `producao-visual/referencias/guia-prompts-imagem.md`, com as 4 etapas;
- um modelo de prompt atualizado no `gerar_prompts.py`, que gera a v4;
- uma lista de conferência por imagem;
- uma tabela de limites e contornos;
- o plano de testes A/B, com o que o usuário precisa gerar.

**Critério de pronto:**
- as próximas imagens passam no `verificar_imagem.py` (7/7) e na sua avaliação de olho;
- o mesmo personagem e o mesmo cenário se mantêm reconhecíveis entre planos diferentes.

**Restrições:**
- sem gastar créditos dos serviços conectados;
- personagens, cenário e roteiro próprios;
- texto do guia em português; prompts em inglês.

---

## O que mudou em relação ao pedido original
- **Escopo fechado:** a lista de atributos e de limites é explícita, para nada ficar de fora.
- **Cada item tem 4 respostas:** como extrair, como escrever, efeito e como conferir. Assim o guia vira uma ferramenta, não um texto.
- **O caminho C tem pergunta própria:** o que a imagem entrega para o 3D e para a animação 2D.
- **Fontes e testes viraram obrigação:** um guia de prompt sem teste é opinião.
- **Entregas, critério de pronto e restrições** estão definidos, para dar para saber quando terminou.
