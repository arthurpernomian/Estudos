# Verificação independente — etapas 5 (Estudo E + portao.py) e 6 (Estudo F) da revisão do GPT

21/12/2026 · Revisor: Claude (sessão separada). Comparação por `diff` entre o repositório (`/home/user/Estudos`) e o pacote do GPT
(`.../gpt/Estudos-v2.9-etapa-09-Geral/`). Fontes abertas nesta verificação: OpenAI (guia de imagens, lido inteiro em duas partes),
Hugging Face Diffusers (inpainting), Google (página de vídeo, que agora redireciona de `ai.google.dev/gemini-api/docs/video` para
`aistudio.google.com/docs/video`), SciPy `binomtest`. A função `pendencias()` do `portao.py` novo foi testada **offline** numa cópia
no scratchpad (sem rede, sem rodar o portão).

**Conferência do cálculo binomial.** 0.02138697262853384 = P(X ≥ 21) com **n = 30, p = 0,5** (exato: 22 964 087 / 2³⁰).
Numa busca de n = 1 a 200 com p = 0,5, é o **único** par (n, k) que dá esse valor (por simetria, é igual a P(X ≤ 9)).
`scipy.stats.binomtest(21, 30, 0.5, alternative='greater')` dá 0,021386972628533847; o bilateral dá 0,042773945257067694 = 2 × unilateral.
Os números do GPT estão certos. A página da SciPy **não** explica como calcula o bilateral (remete à Wikipedia e a Zar §24.5); que
"bilateral = dobro" vale aqui porque p = 0,5 deixa a distribuição simétrica — isso é cálculo meu, não está na página.

**Conferência do contexto.** Os anexos que o GPT diz estarem "ausentes" **existem** no repositório:
`producao-visual/referencias/estudos/casos/what-if/estudo-E.md` e `estudo-F.md`, mais `estudos/evidencias/E/` (`metricas_v4.csv`,
`medir_v4.py`, `estilo_pontuar_v4.md`). O que realmente falta, e o próprio anexo F já diz, são as **imagens da v5**.
A Bíblia 1.1 está registrada em `docs/DECISOES.md` como **aguardando aprovação do usuário**.

## Tabela

| etapa | item | veredito | motivo curto | fonte que abri | ajuste necessário |
|---|---|---|---|---|---|
| 5 | E-1 Fidelidade "estes pixels" | aceitar com ajuste | A definição antiga já incluía som ("esta onda sonora"). O problema é pequeno: fidelidade pode ser pedida em outros níveis, como tempo ou forma. Mas o texto novo é vago e apaga o contraste concreto com "estilo", que é o ponto da seção ("a confusão mais comum") | arquivo; não abri fonte externa | Manter "quanto reproduz estes pixels/esta onda" e acrescentar: "ou outro atributo declarado antes (tempo, forma)". Manter o exemplo SSIM como exemplo, com a ressalva "parcial" |
| 5 | E-2 H15 "única medida" | aceitar com ajuste | O diagnóstico do GPT é **falso** ("confunde estabilidade e acordo"): a frase antiga só diz que, com uma pessoa, não há concordância entre pessoas. A ressalva nova (memória, aprendizagem, fadiga) é boa. A fonte citada (κ do scikit-learn) não trata de teste-reteste | não abri (κ não se aplica a este item) | Manter "com uma pessoa só, é a única medida de confiabilidade possível" + ressalvas do GPT. Repor "10–15% dos pares" como **ponto de partida proposto, não fixo** |
| 5 | E-3 "30 pares" | aceitar com ajuste | Problema real: pares tirados da mesma ordenação não são independentes, e a binomial supõe independência. Número correto (n = 30, k = 21, p = 0,5). Mas a reescrita apagou três informações úteis e ficou opaca para leigo | SciPy binomtest + cálculo local | Repor: (a) BT.500 ≈ 15 observadores *não conferido*; (b) "para um decisor, importam itens e rodadas"; (c) "com 2 itens, qualquer métrica acerta 50% por acaso". Dizer a dependência em linguagem simples: "10 pares do mesmo plano contam como um plano, não como 10 provas" |
| 5 | E-4 deriva, "diferença acumulada" | aceitar com ajuste | Descrição confere com `revisar_deriva.py` (L72–76): 1 LU no loudness, 10% do valor inicial nos demais, base zero → variação 0, nunca alerta. Também é boa a observação de que medir só as pontas não vê ida e volta. Apagou "os números de corte são propostos, não validados" | código local (`revisar_deriva.py`) | Repor "cortes propostos, não validados". Registrar a base zero como **limitação do código** em "Limites conhecidos", não só no texto |
| 5 | E-5 "90%" | aceitar | Aritmética certa: em 8 planos, 7/8 = 87,5%, então "≥ 90%" exige 8/8. Contar em fração com empates é mais claro | cálculo | Manter o rótulo **proposto**, que caiu |
| 5 | E-6 "30 pares por rodada" | aceitar com ajuste | Problema real: 5 versões → C(5,2) = 10 pares por plano; 8 planos = 80 pares, mas só 8 unidades independentes. A troca por "Predefina nível de utilidade, erro tolerável… reamostragem por agrupamento" é jargão e tira do usuário um ponto de partida concreto (o texto antigo já dizia que o corte é decisão dele) | cálculo | Exemplo simples: "conte planos, não pares; relate o acerto de cada plano; o corte é do usuário (sugestão a discutir: X de Y planos em duas rodadas novas)" |
| 5 | E-7 portao.py `if not v` | **aceitar** | Bug real no código antigo (L61–62). Só eram conferidos os itens que estavam no próprio `aprovacao.yaml`, e por "verdade" solta: apagar um item, escrever `"false"` como texto, `aprovado: "sim"` ou `nome:`/`data:` nulos (viram a palavra "None") **passavam**. O código novo confere contra a lista oficial de `identidade.yaml` e exige `True` e data AAAA-MM-DD. Teste offline: aceita a ficha correta; recusa omissão, `"false"`, `aprovado` em texto, data nula, data com hora e YAML não-dicionário. Não quebra o modelo gerado pelo próprio portão | código antigo e novo; teste local da função | Opcional: (1) no comentário do modelo `aprovacao.yaml`, dizer "data no formato AAAA-MM-DD", porque `21/12/2026` agora é recusado; (2) seguir o estilo de espaçamento do repositório |
| 5 | E-8 portao.py estilo silencioso | **aceitar** | Bug real: o código antigo ignorava o código de retorno do `estilo.py` e dizia "notas em estilo.md" mesmo após falha. O código novo informa a falha e continua informativo (não bloqueia), o que é coerente com a docstring | código | Repor no texto a lembrança "(ordena; não aprova)", que caiu |
| 5 | fora do relatório: cabeçalho/estado "integrado à Bíblia 1.1", "Pacote 2.9" | **rejeitar** | Tira o rótulo PROPOSTA sem aprovação do usuário. A 1.1 está "aguardando aprovação" em DECISOES | `docs/DECISOES.md` | Manter "Edição 0.1 (proposta)" e "Estado: PROPOSTA" |
| 5 | fora: catálogo "vinculado pelo anexo de medição"; §15.8 "Integração realizada" | aceitar com ajuste | `anexo-medicao.md` existe e liga itens VER/VIS/ENC ao Estudo E, então o vínculo é verdadeiro. "Integração realizada" afirma demais: são vínculos, não fusão do conteúdo | arquivo local | "Vínculo feito no anexo de medição; conferir ao alterar o catálogo" |
| 5 | fora: Deriva (glossário) | aceitar com ajuste | É bom lembrar que a mudança pode ser intencional (troca de formato), o que evita "ideal" fixo. Mas apagou a ideia central: "mudança lenta que nenhuma conferência isolada vê" | arquivo | Juntar as duas ideias |
| 5 | fora (09-Geral #2): H14 e §8.1 referência escondida | aceitar com ajuste | Diagnóstico melhor que "está cansado": empate, interpretação e tela também explicam. "Excluir controles do placar" está certo. Texto em jargão ("placar preditivo") | não abri BS.1534 | Escrever: "não conte o original e o anti-exemplo na nota da ferramenta; eles só servem para ver se a rodada é confiável" |
| 5 | fora: M02 SSIM janela "verificar implementação" | aceitar | Correto: 11×11 gaussiana σ 1,5 é a configuração do artigo; outras bibliotecas usam outra janela por padrão (*de memória, não conferido*). O `comparar.py` usa FFmpeg em cinza, 360×640 (L150), e o §17 diz isso certo | código local | — |
| 5 | fora: §7 "Anexo e julgamentos originais ausentes" | **rejeitar** | Falso: o anexo `casos/what-if/estudo-E.md` e as evidências `evidencias/E/` existem. Os veredictos do usuário estão em DECISOES | repositório | Manter "Casos feitos: What If, 1º minuto (`casos/what-if/estudo-E.md`)" e, se quiser, "2 veredictos; não generalizar" |
| 5 | fora: §16 renomeado para `padrao-de-estudo-v1.md` / "padrão v2.0" / "manifesto de evidências" | **rejeitar** | No repositório não existe `padrao-de-estudo-v1.md` nem manifesto (link quebrado). O padrão v2.0 é do pacote do GPT e não foi aprovado | repositório | Manter o título antigo; só mudar se o usuário aprovar o padrão novo |
| 5 | fora: §17 novo (como testar antes de liberar) | aceitar com ajuste | Conteúdo útil e correto: área protegida e erro máximo por região; teste por atributo; κ/τ-b; separar por obra; "o registro local não autentica a pessoa"; nova pasta por versão. Linguagem telegráfica | links de SciPy/sklearn/skimage não reabertos (salvo SciPy) | Reescrever em frases completas, marcar PROPOSTA e deixar cada linha com "quando serve / para quem" |
| 6 | F-1 Veo 22/10/2026 "não reconfirmada" | **rejeitar** | A página oficial do Google, aberta agora, diz que a Veo 3.1 Preview na API Gemini foi desligada (*shut down*) em **22 de outubro de 2026** e manda migrar para Gemini Omni Flash ou para os modelos GA. A data original estava **certa**; o GPT tirou informação conferida. O link do GPT agora redireciona (301) para `aistudio.google.com/docs/video` | Google (redirecionada) | Manter "desligada em 22/10/2026 (conferido 21/12/2026)", atualizar o link e manter o aviso geral |
| 6 | F-2 área total | **aceitar** | A OpenAI confirma: lados múltiplos de 16; proporção de 1:3 a 3:1; nenhum lado acima de 3840; total de 655 360 a 8 294 400 px; acima de 2560×1440 é experimental na 2.5; tamanho livre só em Sunburst/Flare. 3840×3840 ultrapassa a área; 1536×864 (exemplo da própria página) cabe | OpenAI | — |
| 6 | F-3 "modelos mais novos" | aceitar | Confirmado: xhigh e max em Sunburst/Flare da 2.5 e 2.6, padrão `auto`; modelos anteriores vão até `high` | OpenAI | Acrescentar "modelos anteriores: até high" |
| 6 | F-4 SVG e GIF | aceitar com ajuste | A frase "exceções não reconfirmadas" é falsa: a página documenta as duas. GIF: `output_format: "gif"` em generations/edits, sem streaming, imagens parciais ou compressão. SVG: precisa de modelo compatível e **acesso do projeto**, `n = 1`, e a edição exige entrada raster. A página cita os dois modelos 2.6 com SVG e GIF | OpenAI | Escrever as condições documentadas em vez de "não reconfirmadas" |
| 6 | F-5 inpainting "preservam por construção" | **aceitar** | A documentação do Diffusers diz que checkpoints de inpainting "are more likely to change your unmasked area" e indica `apply_overlay()` para forçar a área de fora a ficar igual, "at the expense of some more unnatural transitions". A afirmação antiga (já marcada "não conferido") estava errada | Diffusers | Citar a troca de qualidade: sem `apply_overlay` a transição fica natural e a borda muda; com ele, pixel preservado e costura visível. A escolha depende do uso |
| 6 | F-6 "borda suavizada" invade a área protegida | aceitar com ajuste | Ponto lógico correto: suavizar por cima da linha da máscara mistura pixels gerados na área que devia ficar intacta. A fonte dada ("proposta sobre Diffusers") não sustenta isso; é **inferido**. Faltou a alternativa | Diffusers (`blur_factor` suaviza a borda da máscara) | Rotular "inferido". Dar as duas opções: suavizar só por dentro (área protegida intacta, costura mais provável) ou dos dois lados (transição natural, área protegida alterada). Escolher conforme o que precisa ser exato |
| 6 | F-7 §9 "Anexo e arquivos de geração ausentes" | **rejeitar** | Falso para o anexo: `casos/what-if/estudo-F.md` existe e lista as imagens v1/v2/v4 no repositório. Só as imagens da **v5** faltam, e o anexo já diz isso (linha 28) | repositório | Manter "Casos feitos…" + "imagens da v5 não estão no repositório" |
| 6 | fora: bloco "Rótulos de evidência" trocado por "Evidência na v2.0" | **rejeitar** (até aprovação) | Muda o padrão de rótulos sem aprovação e apaga a regra "o que veio de memória está marcado *não conferido*", que é uma regra do usuário (CLAUDE.md) | CLAUDE.md, DECISOES | Manter o bloco antigo. A v2.0 só entra se o usuário aprovar |
| 6 | fora: aviso "Todo parâmetro abaixo é um retrato datado" apagado | rejeitar a remoção | Informação útil perdida | — | Repor |
| 6 | fora: linha seed/negativo/CFG | aceitar com ajuste | "Registrar só o que a interface mostra" é bom. Mas apagou que esses controles existem em modelos abertos e faltam no ChatGPT (observado no projeto) | Diffusers mostra `negative_prompt`, `guidance_scale`, `strength` | Repor as duas informações e acrescentar a regra do GPT |
| 6 | fora: "Força da edição" | aceitar com ajuste | Apagou "ChatGPT não expõe" | Diffusers (`strength`) | Repor |
| 6 | fora: §16 novo (ensaio por versão e interface) e controle aritmético | aceitar com ajuste | Útil: separa "documentado", "visível", "aceito" e "efetivo"; guarda falhas e custo por saída aprovada. As contas conferem | OpenAI, Google | Marcar PROPOSTA; frases completas; corrigir o link do Google |
| 6 | fora: cabeçalho "Parte editável da Bíblia 1.1", sem "PROPOSTA" | **rejeitar** | Mesma razão do E: não há aprovação | DECISOES | Manter "PROPOSTA: aguardando aprovação" |

## Informação apagada (repor)
- **E:** "mudança lenta que nenhuma conferência isolada vê" (deriva); "com uma pessoa só, é a única medida de confiabilidade"; "10–15% de repetição" (como proposta); BT.500 ≈ 15 observadores (*não conferido*); "com 2 itens, qualquer métrica acerta 50% por acaso"; "cortes propostos, não validados" (deriva e §8.3); a sugestão concreta de corte para o usuário discutir; "(ordena; não aprova)" no portão; a referência ao anexo do caso real.
- **F:** a data **conferida** de 22/10/2026 do Veo; "todo parâmetro é um retrato datado"; a regra "de memória = não conferido"; a lista de rótulos observado/medido/inferido/indeterminado/proposto; "existem em modelos abertos, ausentes no ChatGPT" (seed, negativo, CFG, força); a referência ao anexo `casos/what-if/estudo-F.md`.

## Regras fixas ou viés
- Não vi nenhum "ideal" novo fixado. As mudanças do GPT tendem a **tirar números fixos**, o que segue a regra do usuário. O risco é o contrário: tirar **pontos de partida concretos** (10–15%, ≥ 30 pares, 90%) sem pôr nada no lugar. Pela regra da base, cada número deve continuar como **opção rotulada "proposto"**, com quando funciona, e não sumir.
- **Viés de processo:** o GPT trocou o estado PROPOSTA por "integrado à Bíblia 1.1"/"Pacote 2.9" e criou o "padrão v2.0" de rótulos. Isso é decisão do usuário, não do revisor.
- **Viés por falta de material:** o GPT afirmou "anexo ausente" e "data não reconfirmada" sobre coisas que existem ou foram confirmadas. Ele trabalhou sem os anexos, e essas frases não podem entrar.

## Clareza (leitor não engenheiro)
O texto novo é telegráfico e cheio de termos técnicos ("placar preditivo", "reamostragem por agrupamento", "bilateral simétrico",
"τ-b com tratamento de empates", "dependentes"), com frases sem verbo. Os relatórios 05/06 usam colunas de uma ou duas palavras
("Fidelidade restrita", "Inflação da amostra") que não dizem ao leitor o que estava errado. Cada correção aceita deve ser
reescrita em frases completas, com um exemplo do próprio projeto (ex.: "8 planos com 5 versões dão 80 comparações, mas são 8 provas").

## Recomendação final
**Aplicar seletivamente; não substituir os arquivos.**
- Aplicar já: E-5, E-7, E-8 (o portão tinha uma brecha real de aprovação), F-2, F-3, F-5 e a nota da janela do SSIM.
- Aplicar com ajuste, repondo o que foi apagado e escrevendo em linguagem clara: E-1, E-2, E-3, E-4, E-6, H14, Deriva, §17, F-4, F-6, §16, seed/CFG.
- Rejeitar: F-1 (a data é confirmada pela fonte oficial), F-7 e E §7 (os anexos existem), a troca de estado PROPOSTA → integrado, o padrão v2.0 de rótulos e o link para `padrao-de-estudo-v1.md`.
- Tudo o que for aplicado continua **PROPOSTA, aguardando aprovação do usuário**.

## Aplicado (21/12/2026, a pedido do coordenador)

Base: a versão do GPT de cada arquivo, copiada para o repositório e corrigida com os vereditos acima. Não rodei `montar_biblia.py`,
não mexi em arquivos de outros revisores e não fiz commit.

**`producao-visual/referencias/estudos/estudo-E-verificacao-identidade.md`**
- Cabeçalho e estado: "Edição 0.2 (proposta)", "PROPOSTA, aguardando aprovação do usuário", com aviso de que incorpora a revisão do GPT
  conferida (`revisoes/2026-12-21-gpt/`). Tirei "Pacote 2.9" e "integrado à Bíblia 1.1".
- Catálogo: voltou o "deve ser fundido…" e ficou registrado que a **ligação** já existe no `anexo-medicao.md`. O item 15.8 voltou a ser tarefa ("Fundir…").
- Fidelidade: definição antiga ("estes pixels / esta onda") + "ou outro atributo combinado antes"; exemplo SSIM com a ressalva.
- Deriva: voltou "mudança lenta que nenhuma conferência isolada vê" + a ressalva do GPT sobre mudança de formato de propósito.
- H14: explicado em frases completas (causas possíveis; o original e o anti-exemplo ficam fora da nota da ferramenta).
  H15: tirei o diagnóstico falso; voltaram "única medida de confiabilidade com uma pessoa" e "10–15% (proposto, a validar)";
  ficou a ressalva de memória, aprendizagem e cansaço.
- 3.C: voltaram BT.500 ≈ 15 (*não conferido*), "um decisor = itens e rodadas" e "2 itens = 50% por acaso". A binomial ficou explicada
  em português (0,0214 / 0,0428, conferida com SciPy), com o aviso de pares dependentes.
- M02 SSIM: nota da janela reescrita.
- §6 deriva: regra do `revisar_deriva.py` em frases, com "propostos, não validados" e os dois limites do código (base zero; ida e volta).
- §7: aponta para `casos/what-if/estudo-E.md` e `evidencias/E/`; não diz mais "anexo ausente".
- §8.1/8.3/8.4: o corte de 90% voltou como **proposto, a validar** (contado como 8 de 8); τ-b explicado; voltaram "≥ 80% de pares,
  ≥ 30 pares" como ponto de partida **proposto, a validar**, com a regra de contar planos e o exemplo 5 versões → 10 pares.
- §16: link para `padrao-de-estudo-v1.md` mantido (o arquivo agora existe no repositório, criado por outro revisor). Tirei o "manifesto de
  evidências", que não existe. Escrito que o padrão v2.0 é **proposta**.
- §17: reescrita em frases completas, marcada "proposta", com colunas "quando serve e para quem". As fontes que não abri ficaram marcadas *não conferido*.

**`producao-visual/referencias/estudos/estudo-F-limites-ferramentas-ia.md`**
- Comentário e cabeçalho: "PROPOSTA: aguardando aprovação", Versão 0.2. Tirei "Parte editável da Bíblia 1.1" e "Pacote 2.9".
- Voltaram os rótulos observado/medido/inferido/indeterminado/proposto e a regra "de memória = não conferido". O esquema v2.0 aparece só como proposta.
- Aviso de validade: Veo 3.1 desligado em **22/10/2026** (fonte oficial aberta, link novo `aistudio.google.com/docs/video`). Voltou
  "Todo parâmetro abaixo é um retrato datado". O mesmo vale na linha "Modelos" da §6.
- Tabela de imagem: tamanho e área (com exemplos 3840×3840 e 1536×864), qualidade (inclui "modelos anteriores até high") e formatos.
  GIF e SVG agora trazem as condições que a documentação dá.
- Seed/negativo/CFG e força da edição: voltaram "existem em modelos abertos" e "ausentes no ChatGPT", com os nomes no Diffusers + a regra do GPT de registrar só o que a interface mostra.
- Inpainting: texto do Diffusers (mais chance de mudar a área de fora; `apply_overlay` com costura menos natural).
  Borda suavizada: as duas opções e a troca entre elas, rotulado **inferido**.
- §9: aponta para `casos/what-if/estudo-F.md`; diz que só faltam as imagens da v5.
- §15: mesma nota do E (padrão v2.0 é proposta; sem manifesto).
- §16: reescrita em frases completas, marcada "proposta"; conta de controle marcada como medida; links conferidos.

**`ferramentas/portao.py`**
- Versão do GPT (função `pendencias()`, que ainda é importada por `testar_revisao.py`).
- No modelo de `aprovacao.yaml` gerado: comentários dizendo que `aprovado` e cada item são `true` sem aspas e que a **data vai no formato
  AAAA-MM-DD** (ex.: 2026-12-21).
- A mensagem de estilo voltou a dizer "(ordena; não aprova)".
- Verificação: sintaxe ok. `pendencias()` testada offline (modelo vazio → 4 pendências; ficha correta → nenhuma). O portão não foi executado.
