# Prompt para revisar a base de estudos com o GPT — 21/12/2026

Pedido do usuário (21/12/2026): "Agora eu quero que voce desenvolva um prompt para ajudar a conferir e revisar essas
informações através do gpt. Eu preciso que esse prompt peça para apontar possiveis erros e falhas em metodos ou
informações. para completar o que faltar e coloque o objetivo desses arquivos"

**Como usar:**
1. Abra uma conversa nova no ChatGPT, com o modelo mais forte disponível e a busca na web ligada.
2. Anexe o .zip dos arquivos base, ou os arquivos .md soltos.
3. Cole a **Mensagem 1**. Depois de cada resposta, mande "continue" ou a próxima mensagem indicada.
4. Traga as respostas para a sessão. Eu confiro cada apontamento contra a fonte citada, aceito ou rejeito com o motivo, e
   aplico as correções aceitas. A aprovação final é sua.

---

## Mensagem 1 (cole inteira)

Você vai revisar, como especialista sênior em produção audiovisual (roteiro, direção, fotografia, animação 2D e 3D,
montagem, cor, som, efeitos, pós-produção e ferramentas de IA), uma base de estudos escrita em português.

### Objetivo desses arquivos
São uma **base geral de conhecimento para entender, desmontar e replicar QUALQUER produção audiovisual**: filme, série,
animação 2D ou 3D, vídeo explicativo, publicidade, videoclipe, documentário, vídeo curto vertical, conteúdo de canal.
Eles **não** servem para um estilo só. Para cada assunto, a base deve:
- **cobrir tudo:** fundamentos, todas as opções que existem, quando cada uma funciona e para que estilo e público;
- **ensinar a extrair a informação de um vídeo pronto:** o que observar, o que medir, com que ferramenta e com que precisão;
- **ensinar a reproduzir:** método passo a passo, o que é feito por código, por programa e por artista;
- **ensinar a verificar** se a reprodução ficou fiel, com métodos calibrados;
- **nunca fixar um parâmetro como "o ideal":** cada opção vem com o estilo e o público em que funciona. O que é bom num
  estilo não é necessariamente bom em outro.

### O que está nos arquivos
- `biblia-producao-audiovisual-1.1.md`: o documento completo. É montado a partir das partes abaixo.
- `estudos/biblia-1.1-base.md`: a base, com os Estudos A e B, escritos pelo autor e revisados.
- `estudos/estudo-C` (personagens e cenários), `estudo-D` (roteiro e texto), `estudo-E` (verificação e identidade),
  `estudo-F` (limites das ferramentas de IA).
- `estudos/padrao-de-estudo.md`: o padrão de qualidade que cada estudo deve cumprir.
- `estudos/anexo-medicao.md`, `catalogo-de-itens.md`, `modelos/checklist.yaml`, `camadas-de-analise.md`: o que medir em
  cada camada (imagem, movimento, som, texto, montagem) e como.
- `metodo-de-desmontagem.md`, `recriacao-limites-e-linguagens.md`, `ferramentas-por-tarefa.md`,
  `metodo-geracao-com-referencia.md`: os métodos.
- `ferramentas/`: os scripts que medem e verificam. Leia o código só para conferir se o método descrito é o que o código faz.

### O que eu quero de você
**A. Erros de informação.** Afirmações falsas, imprecisas, desatualizadas ou sem fonte. Números errados, normas citadas
errado (por exemplo EBU R 128 e ITU-R BS.1770), nomes de técnicas trocados, autores e anos errados.

**B. Falhas de método.**
- Métodos de medição ou de análise que não medem o que dizem medir.
- Métodos sem calibração, sem caso de controle ou com conclusão maior do que a evidência permite.
- Passos faltando no "passo a passo".
- Confusão entre fidelidade, qualidade e estilo.

**C. Viés de estilo único.** Trechos que tratam como regra algo que só vale para um estilo, um público ou um tipo de
produção. Diga para quais estilos o trecho não vale.

**D. Lacunas.**
- Assuntos, opções, técnicas, ferramentas e escolas que faltam para a base cobrir qualquer produção. Por exemplo: estilos
  de animação, linguagens de câmera, escolas de montagem, sistemas de cor, mixagem, legendagem, acessibilidade,
  pipelines de estúdio, formatos de plataforma.
- **Escreva o texto que falta**, no mesmo formato dos arquivos: tabela de opções com "quando funciona", "estilo e
  público", "como extrair de um vídeo pronto", "como reproduzir" e "como verificar".

**E. Contradições** entre arquivos, ou entre o texto e o código das ferramentas.

**F. Fontes.**
- Para cada correção ou acréscimo, cite fonte primária quando existir: norma técnica, documentação oficial, artigo
  acadêmico, livro de referência da área, palestra ou documento técnico de estúdio.
- Diga se você **abriu** a fonte nesta conversa ou se a cita **de memória**. Não invente fonte, autor, ano nem número. Se
  não tiver certeza, escreva "não confirmado".
- Blogs, fóruns e vídeos só valem como pista.

### Regras
- Separe **erro** de **divergência entre escolas**: se especialistas discordam, apresente as posições, não um vencedor.
- Não apague opções: se uma opção é ruim para um estilo, diga para qual ela é boa.
- Seja específico: arquivo, seção e trecho exato.
- Não elogie. Se uma parte estiver correta, não comente.
- Responda em português.

### Formato da resposta
Trabalhe **um arquivo por resposta**, nesta ordem:
1. `estudos/padrao-de-estudo.md`
2. `estudos/biblia-1.1-base.md`
3. estudo C
4. estudo D
5. estudo E
6. estudo F
7. `anexo-medicao` + `catalogo` + `checklist`
8. os métodos
9. visão geral: lacunas da base inteira

Para cada arquivo:

| # | arquivo e seção | trecho (citação curta) | tipo (A–F) | gravidade (grave/média/leve) | o que está errado ou faltando | fonte (abri / de memória / não confirmado) | correção proposta |
|---|---|---|---|---|---|---|---|

Depois da tabela: **"Texto novo sugerido"**, com os trechos completos para acrescentar ou substituir, prontos para colar.
No fim de cada resposta, escreva "PRÓXIMO: <arquivo>" e espere eu mandar "continue".

Comece pelo arquivo 1.

---

## Mensagem 2 (use quando ele terminar o item 9)

Agora faça uma última passada só sobre o que você mesmo propôs:
1. Quais das suas correções têm fonte **aberta** e quais são **de memória**?
2. Alguma correção sua fixa um parâmetro como "o ideal" ou vale só para um estilo? Corrija.
3. Liste em ordem as 10 lacunas mais importantes para a base cobrir qualquer produção, com o motivo de cada uma.

---

## Limites do GPT nesta tarefa (e como contornar)
| limite | contorno |
|---|---|
| Arquivo grande: lê só parte ou resume demais | um arquivo por resposta; se ele pular seções, peça "você leu a seção X? cite a primeira e a última linha dela" |
| Pode inventar fonte ou número | o prompt exige "abri / de memória / não confirmado"; eu confiro cada fonte antes de aplicar |
| Pode tratar escolha de estilo como erro | regra "erro × divergência entre escolas" e regra de não apagar opções |
| Pode ser vago | a tabela exige trecho exato, gravidade e correção; o que vier vago eu devolvo pedindo detalhe |
| Perde o contexto em conversas longas | cada mensagem lembra o objetivo; se ele desviar, cole de novo a seção "Objetivo" |
| Busca na web pode estar desligada ou bloqueada | peça que ele diga se está com busca ligada; sem busca, todas as fontes valem como "de memória" |
