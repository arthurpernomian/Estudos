# Verificação independente — etapas 1 (Padrão) e 2 (A/B) e item 10 de 09-Geral

Revisor: Claude (sessão de 21/12/2026). Comparação feita com `diff` entre o repositório
(`/home/user/Estudos/producao-visual/referencias/estudos/`) e o pacote do GPT
(`.../Estudos-v2.9-etapa-09-Geral/producao-visual/referencias/estudos/`).
`padrao-de-estudo-v1.md` do GPT é **idêntico** ao `padrao-de-estudo.md` atual do repositório (diff vazio).

## Fontes que abri nesta verificação (e o que confirmam)

| Fonte | Resultado |
|---|---|
| EBU R 128-2023 (PDF, texto extraído com pdftotext) | Confirma: −23,0 LUFS; ±1,0 LU quando não for praticável (ex.: ao vivo); ±0,2 LU para erro de medição em fluxos de QC; nível menor deliberado deve ser sinalizado; −1 dBTP em produção (áudio linear), **tolerância de medição ±0,3 dB** (o GPT omitiu); tetos menores para distribuição/codecs (remete a Tech 3344). Versão vigente = **R 128-2023 (V5)**, o texto do GPT não cita a versão. |
| EBU R 128 s1 (PDF) | Confirma: máx. Short-term −18,0 LUFS (+5 LU), tolerância +0,2 LU; LRA "não é útil" / "não aplicável" a conteúdo curto (anúncios, promos, interprogramas, geralmente < 30 s). |
| EBU Tech 3341 (PDF) | Confirma janelas M = 0,4 s e S = 3 s (EBU Mode). |
| ITU-R BS.1770 (página de identificação) | Versão atual BS.1770-5 (11/2023). Texto normativo não aberto. |
| Art of VFX, entrevista Weta (Ultimato) | **Confirma** literalmente: ângulo de cada mundo "orchestrated ... immediately recognisable view ... cheating the view to be different from shot to shot" e "when the portals open up, it becomes brighter again". |
| AnimationXpress (Matt Aitken) | Confirma paralaxe e ajuste de ângulo; não fala do clareamento. |
| American Cinematographer (1917) | **Abriu inteira** para mim: Deakins ensaiou com atores "without a set, to figure out the timing" e calculou o comprimento da trincheira. |
| Columbia Film Glossary, jump cut | "some frames are taken out of a sequence"; serve para chamar atenção às convenções. |
| Room EQ Wizard, RT60 | RT60 = queda de 60 dB estimada por T20/T30 na curva de Schroeder; EDT não é RT60. |
| iZotope Ozone 9, Maximizer | Confirma que o limitador pode afetar transientes (modos IRC, Transient Emphasis). **Não** traz procedimento de comparação com nível equiparado. |
| PMC7985001 | Revisão "Speech perception in noise: Masking and unmasking" (Wang & Xu): define mascaramento energético e informacional. Apoia o conceito, não a prática de mixagem. |
| Springer s41235-017-0080-5 | Springer bloqueou (redirect de login). Identifiquei pelo Europe PMC e li no PMC5698392: **Hutson, Smith, Magliano & Loschky (2017), "What is the role of the film viewer?"** — compreensão muda pouco o olhar ("tyranny of film"); só uma tarefa concorrente muda as fixações. |
| ACES, Output Transforms | Confirma: transformação para um display e condição de visualização (SDR e HDR). |
| W3C WAI, legendas / descrição | Confirma: legendas incluem sons não-fala e identificação de falante; audiodescrição e descrição estendida (WCAG 1.2.7). |
| OpenTimelineIO, time ranges | Confirma fim exclusivo (`end_time_exclusive` = início do clipe seguinte). |
| Ableton, Audio Effect Reference | Confirma sidechain e o exemplo de ducking de música pela narração. |
| ScreenSkills, Foley | **403 (bloqueado)** — não confirmei. |
| Adobe, auto-ducking | Página abriu (200), mas o conteúdo é carregado por script; **não confirmei** o texto. |
| OpenCV, NIST, W3C QA/PROV, NAS, WCAG-EM, scikit-learn, BT.500 (padrão §8) | **Não abri.** |

Teste da ferramenta nova `ferramentas/auditar_midia.py` (FFmpeg 6.1.1 local, arquivo sintético com 1 vídeo + 2 áudios):
`--audio 1` → índice global 2 (correto); M nulo antes de 0,4 s e S nulo antes de 3 s (correto); resumo ebur128 e 125 PTS
de vídeo registrados; `--audio 5` → erro "Faixa ausente" (correto). Funciona. Limites: JSON enorme em vídeos longos
(um registro por quadro), não sinaliza PTS ausentes ("N/A"), e o rótulo do pico verdadeiro no FFmpeg sai como "dBFS".

## Tabela de vereditos

| etapa | item | veredito | motivo curto | fonte que você abriu | ajuste necessário |
|---|---|---|---|---|---|
| 1 | Padrão: 7 → 15 critérios (escopo, fontes, taxonomia, divergências, execução, caso real, fecho) | aceitar com ajuste | Problema real: o padrão antigo não pedia incerteza, controles, validação, manutenção nem separava parecer técnico de decisão do usuário. Mas a v2.0 perdeu a regra central do usuário como **conferência explícita** ("nenhum ideal universal"; "sem frases do tipo 'o correto é'") e a exigência "executável por outra IA". | não abri (fontes do §8) | Recolocar no critério 5 o teste: "nenhuma opção apresentada como ideal; cada uma com quando funciona / quando atrapalha / estilo e público". Recolocar "passos executáveis por outra IA" no critério 9. Recolocar a citação do pedido do usuário no topo. |
| 1 | Padrão §3 (três dimensões: origem / situação / decisão) | aceitar com ajuste | Resolve mistura real de rótulos. Fica pesado para uso rápido. | — | Manter um exemplo curto por rótulo (o da pausa é bom) e um "modo curto" para fichas simples. |
| 1 | Padrão §5 "Mantenha o primeiro minuto de *What If* como caso-base" | aceitar com ajuste | Conflita com a decisão do usuário de 21/12/2026 ("Separar em anexos": testes do What If fora dos estudos, base geral). Herdado do v1, mas devia ter sido corrigido. | DECISOES.md (lido) | Trocar por: "cada estudo indica seu caso-base e casos contrastantes; testes de caso ficam em `estudos/casos/`". |
| 1 | Padrão §8 fontes metodológicas | aceitar com ajuste | Bem marcadas como "trechos específicos" e BT.500 "não conferido". | não abri | Marcar como "não conferido por este revisor" até alguém abrir. |
| 1 | 01-Padrao.md: "revisão aprovada na versão 2.1" | rejeitar (a frase) | Não há aprovação do usuário registrada em `docs/DECISOES.md`; também mistura "v2.0" e "2.1". | DECISOES.md | Escrever "proposta v2.0, aguardando aprovação do usuário". |
| 2 | 1 · L5 apresentação | aceitar com ajuste | Real: texto citava "dois estudos". Mas o bloco novo "Como usar esta edição" afirma "A autorização editorial cobre as correções desta revisão" — falso — e manda para `LEIA-ME.md` e `REVISOES/` "na raiz", que não existem no repositório. | — | Remover a frase de autorização; apontar para caminhos que existam no repo. |
| 2 | 2 · L12 dirigir a atenção | aceitar | Real: o analista não representa o público. Mantém a impressão de primeira passagem. | Hutson et al. 2017 (PMC) | — |
| 2 | 3 · L32 ficha de destino | aceitar com ajuste | Lacuna real (cor, canais, acesso). Texto técnico demais ("primárias, transferência, matriz, faixa"). | ACES, W3C | Uma linha de explicação leiga por campo ou link para o glossário. |
| 2 | 4 · L49 protocolo com espectadores | aceitar com ajuste | Útil. A fonte citada como "Estudo de atenção em cinema" é Hutson et al. 2017; ela apoia "olhar ≠ compreensão", não o desenho experimental (grupos equivalentes, ordem alternada), que é método geral de memória. | PMC5698392 | Citar autores/título; marcar o desenho de teste como "método geral, de memória". |
| 2 | 5 · L51 hipótese e controle | aceitar com ajuste | O parágrafo L51 **não foi alterado**; o ajuste ficou só no bloco genérico "Em todos os mapas…". | — | Acrescentar em L51: "registre a hipótese alternativa e o que a distinguiria". |
| 2 | 6 · S01/S02 pendentes | aceitar | Correto e honesto. | — | — |
| 2 | 7 · L86 planos (intervalos, fusões, camadas) | aceitar | Fim exclusivo confere com OTIO; trata fusão, tela dividida e corte oculto. | OpenTimelineIO | Clareza: trocar "Some a duração sem duplicar a sobreposição" por um exemplo numérico. |
| 2 | 8 · L89 rótulos em três campos | aceitar com ajuste | Coerente com o padrão. Ficou telegráfico e **perdeu os exemplos** do texto antigo. | — | Manter a definição curta de cada rótulo (como no texto antigo). |
| 2 | 9 · L122 hierarquia visual | aceitar com ajuste | Separar previsão de fixação medida está certo. Mas "admita atenção distribuída" vai contra a fonte: em cinema narrativo o olhar tende a **convergir** (Hutson et al.). Perdeu a instrução concreta "primeiro, segundo e terceiro ponto". | PMC5698392 | "Proponha 1º/2º/3º ponto como hipótese; registre se a atenção converge ou se distribui". |
| 2 | 10 · L126 câmera/campo de visão | aceitar | Fórmula 2·atan(W/2fx) correta para pinhole (de memória); avisa que sem calibração há várias soluções. | não abri (OpenCV) | Texto de engenharia: explicar fx em uma frase. |
| 2 | 11 · L137 cadeia de cor | aceitar | Real: média de cinza/HSV não é luminância física; separa técnica, look e saída. | ACES | — |
| 2 | 12 · L147 massa | aceitar | Correto: centro de massa 3D não sai da silhueta. | dedução | — |
| 2 | 13 · L187 câmera na mão | aceitar | Correto (pode ser simulada em pós). | — | — |
| 2 | 14 · L198 fluxo × trajetória | aceitar | Real; os números do extrator (160 px, ~5 amostras/s, i/fps) conferem com `ferramentas/extrair.py`. | código local | — |
| 2 | 15 · L198 PTS × FPS médio | aceitar | Real para VFR; a ferramenta nova extrai PTS (testei). | teste local | — |
| 2 | 16 · L203 exemplo | aceitar | Cálculo correto (12, 48, 48, 12 p.p./s); retirar "suavidade" é correto. | cálculo | Manter a frase leiga "começa devagar, acelera no meio e desacelera" como leitura aproximada. |
| 2 | 17 · L212 elipse × jump cut | aceitar | Separação útil; Columbia confirma o jump cut como remoção de quadros. | Columbia | — |
| 2 | 18 · L230 cor entre cortes | aceitar | Remove viés de neutralizar sempre. | — | — |
| 2 | 19 · L255 Ultimato | **rejeitar** | A fonte já citada **confirma** o ajuste de ângulo e o clareamento ao abrir os portais. O GPT rebaixou informação verdadeira para "pendente". | Art of VFX (citação literal), AnimationXpress | Restaurar o texto antigo; trocar "na chegada dos aliados" por "quando os portais se abrem" e acrescentar o link AnimationXpress. |
| 2 | 19b · 1917 "consulta parcial" | aceitar com ajuste | A página abre por inteiro e confirma o trecho. | American Cinematographer | Remover "Página integral pendente"; marcar como conferida em 21/12/2026. |
| 2 | 20 · L336 acesso não visual | aceitar | Lacuna real; tabela correta. | W3C (2 páginas) | — |
| 2 | 21 · L362 classificação no áudio | aceitar com ajuste | Mascaramento é explicação concorrente real. Perdeu o exemplo didático (queda de volume observável × compressor = hipótese) e "camadas isoladas são estimativas". | PMC7985001 | Restaurar os dois exemplos antigos junto do novo. |
| 2 | 22 · L380 Foley | aceitar | Correto: som direto e biblioteca podem dar o mesmo resultado. | ScreenSkills bloqueou (403) | Marcar a fonte como "não conferida". |
| 2 | 23 · L387 faixa dinâmica | aceitar | Linha 11 não mudou; grandezas (LRA, crista, M/S) entram em 4.1. Correto. | EBU Tech 3342 não aberta; S1 aberta | — |
| 2 | 24 · L389 espaço sonoro | aceitar | Real: o extrator faz cópia de 2 canais a 22.050 Hz (confere com o código). | código local | — |
| 2 | 25 · L391 RT60 | aceitar | Correto. | REW | — |
| 2 | 26 · L433 parâmetros condicionais (seção 4.1) | aceitar com ajuste | Valores EBU conferem e estão com escopo. Faltam versão e um dado. | R128-2023, S1, Tech 3341 | Citar "R 128-2023"; acrescentar tolerância de medição do pico verdadeiro ±0,3 dB; dizer que plataformas de streaming/redes têm alvos próprios a consultar por destino. |
| 2 | 27 · L443 ducking/sidechain | aceitar com ajuste | Distinção correta. Perdeu "retorno gradual" (a recuperação). | Ableton; Adobe sem texto | Recolocar "e retorno gradual"; marcar Adobe como não conferida. |
| 2 | 28 · L449 limitador | aceitar com ajuste | iZotope confirma que transientes podem mudar; a comparação com nível equiparado é recomendação do revisor, não da fonte. Frase ficou confusa. | iZotope | "Controla os picos finais. Pode achatar ataques: compare antes/depois com o mesmo volume percebido." |
| 2 | 29 · L450 medição M/S (ferramenta nova) | aceitar com ajuste | Ferramenta funciona (testada). Instrução no texto é críptica ("Repita com --audio 0 antes do redirecionamento"). | teste local; Tech 3341 | Mostrar os dois comandos literais; incluir a ferramenta na calibração (`teste_calibracao.py`), regra 3 do projeto. |
| 2 | 30 · L459 roteamento | aceitar | Real; passos de layout, reduções e decodificação corretos. | FFmpeg (não abri) | — |
| 2 | 31 · L465 trilha igual | aceitar | Remove viés: contraponto pode ser deliberado. | — | — |
| 2 | 32 · L493 ameaça | aceitar com ajuste | Inconsistência real (a imagem não mostra ameaça). É exemplo do texto do usuário. | leitura de L274 | Registrar no histórico que o exemplo do usuário foi ajustado e por quê. |
| 2 | Não listado: comentário do cabeçalho e linha 3 | rejeitar | Apagou a rastreabilidade: "Estudos A e B: texto do usuário (1.0) com 4 correções revisadas" e o link para `revisao-biblia-1.0.md`. | — | Manter o comentário antigo e acrescentar a revisão nova. |
| 2 | Não listado: L218 (olhar no corte) e colunas de evidência (L296, L511) | aceitar com ajuste | Coerentes com #8/#9; placeholders longos. | — | Encurtar placeholders. |
| 9 | Rechecagem das 5 correções "de memória" | aceitar com ajuste | 4 de 5 páginas confirmadas por mim; ScreenSkills bloqueou. | Columbia, PMC, REW, iZotope | Marcar ScreenSkills como "não conferida por este revisor". |
| 9 | 10 · Laboratório integrado A/B | aceitar com ajuste | Útil (ADR, Foley, composição, intercâmbio, distribuição) e marcado como proposta. Mas as fontes listadas ao fim **não sustentam** as linhas (nenhuma trata de reconformação, alfa pré-multiplicado ou matriz de distribuição). "ADR" sem explicação. Título H1 quebra a hierarquia. | — | Dizer "estas fontes cobrem só Foley, jump cut, RT60, mascaramento e transientes; o resto é proposta de memória"; citar OTIO para intercâmbio; explicar ADR (regravação de diálogo em estúdio); usar H2. |

## Informação apagada ou empobrecida

1. Padrão: a conferência explícita "nenhum 'ideal' universal … tabelas de opções sem frases do tipo 'o correto é'" (item 3 antigo). É a regra central do usuário.
2. Padrão: "passos numerados e executáveis por outra IA" (item 5 antigo).
3. Padrão: a citação do pedido do usuário ("O que seria um estudo com profundidade? …") saiu do topo (continua só no v1).
4. Padrão: "Fecho prático: tabela problema → correção → como conferir; checklist final; lacunas" ficou diluído nos critérios 14 e 15.
5. Bíblia, cabeçalho: "Estudos A e B: texto do usuário (1.0) com 4 correções revisadas" e o link para `revisao-biblia-1.0.md`.
6. Bíblia, Ultimato: "A equipe da Weta ajustou os ângulos dos mundos vistos pelos portais … e clareou o ambiente" — informação confirmada, rebaixada para "pendente".
7. Bíblia, hierarquia visual: "Determine o primeiro, segundo e terceiro pontos de atenção".
8. Bíblia, classificação (L89): as definições curtas de cada rótulo ("observado para o visível, medido para o calculado…").
9. Bíblia, áudio passo 6: "Uma queda de volume da música durante a fala é observável. O uso de um compressor específico é uma hipótese" e "trate camadas isoladas, instrumentos e processos incertos como estimativas".
10. Bíblia, processos: "Ducking … e retorno gradual"; "Limitador … com preservação dos ataques" (o objetivo sumiu da frase).
11. Bíblia, exemplo de movimento: a leitura leiga "começa devagar, ganha velocidade no meio e termina suavemente".

## Regras fixas ou viés introduzidos

- Não achei "ideal" novo. Os valores EBU vêm com escopo ("não transportar para cinema ou redes"). Os itens 18, 31 e o de cor **removem** vieses antigos.
- Viés herdado e mantido: *What If* como caso-base no padrão §5, contra a decisão de 21/12/2026 de separar os casos.
- Leve viés de método: "admita atenção distribuída" pressupõe o contrário do que a fonte mostra para cinema narrativo.
- Exemplos de estilo/público no padrão §2 e na tabela de cor ("Terror… público que busca imersão"; "Fantasia, horror e infância") são ilustrativos e estão marcados assim. Aceitável.
- Afirmação falsa de autorização: "A autorização editorial cobre as correções desta revisão" e "revisão aprovada" em 01-Padrao.md. Nenhuma das duas está registrada em DECISOES.md.

## Clareza

- O padrão v2.0 é completo, mas denso. Tem 15 critérios, 3 dimensões de rótulo e 5 estados de aprovação, sem exemplo trabalhado. Para um leitor que não é engenheiro, falta um estudo-modelo preenchido.
- Na Bíblia, vários trechos novos são telegráficos ou de engenharia: a reconstrução por pontos (fórmulas de velocidade/aceleração, pixels não quadrados, 2·atan(W/2fx)), a seção 4.2 passo 1 (comando descrito em prosa), a classificação em uma linha, o placeholder "[origem, situação, hipótese alternativa, teste e decisão]" e as siglas sem explicação (PTS, LRA, ADR, Log, PQ/HLG).
- Sugestão: cada bloco técnico abre com uma frase leiga ("para que serve") e mostra os comandos literais.

## Recomendação final

**Aplicar com ajustes.** Os pontos que precisam de ajuste antes de aplicar:
1. Rejeitar a mudança do Ultimato (#19) e restaurar o texto antigo, com a citação literal da Art of VFX.
2. Remover as frases de "autorização/aprovação" sem registro e restaurar o cabeçalho de rastreabilidade.
3. Recolocar no padrão a conferência anti-"ideal", "executável por outra IA" e o pedido do usuário. Trocar *What If* fixo por caso-base escolhido por estudo.
4. Devolver os exemplos didáticos apagados (lista acima).
5. Completar a 4.1 com R 128-2023, ±0,3 dB de TP e a ressalva de alvos de plataforma. Corrigir as atribuições de fonte (Hutson et al.; laboratório; 1917 conferido; ScreenSkills/Adobe não conferidos).
6. Pôr o `auditar_midia.py` na calibração antes de tratá-lo como método aceito.
7. A v2.0 do padrão é proposta: precisa da aprovação do usuário registrada em DECISOES.md antes de virar referência.

## Aplicado (21/12/2026, no repositório /home/user/Estudos)

Não rodei `montar_biblia.py`. Não mexi em arquivos de outros revisores. Não fiz commit.

**`producao-visual/referencias/estudos/padrao-de-estudo-v1.md`** (novo): cópia exata do padrão de 7 itens do repositório (HEAD). Diff vazio. Mantém funcionando o link "versão anterior".

**`producao-visual/referencias/estudos/padrao-de-estudo.md`**: parte da v2.0 do GPT, com os ajustes abaixo.
- Título e estado: "PROPOSTA, aguardando aprovação do usuário". A v1 continua em vigor até a decisão dele.
- No topo: a citação do pedido do usuário e a citação dele sobre o propósito da base.
- Nova seção "Regra central: nenhum 'ideal' universal". O critério 5 virou "Aplicação por contexto, sem 'ideal' universal". O "Como conferir" voltou a ser "sem frases do tipo 'o correto é'; cada opção tem quando funciona e quando atrapalha".
- Critério 3: voltou a lista "conferido × de memória (não conferido)".
- Critério 6: voltou "limites do próprio conhecimento".
- Critério 9: "passos numerados, executáveis por outra IA".
- Critério 11: os testes de caso ficam em `casos/`.
- Critérios 14 e 15: "fecho prático (sintoma → correção → como conferir, checklist)" e "lacunas e próximos passos".
- §3: rótulos explicados em frases. Exemplo com número. "Modo curto" com os rótulos da v1.
- §4: LUFS e dBTP explicados.
- §5: o *What If* deixou de ser caso-base fixo. Cada estudo escolhe o seu, e o texto aponta para `casos/what-if/` citando a decisão "Separar em anexos".
- §8: as fontes metodológicas ficaram marcadas "não conferidas pelo revisor Claude".
- §9: "Aprovado" virou "Tecnicamente adequado". Acrescentei: "O parecer técnico não é aprovação. Só o usuário aprova", com registro em DECISOES.md.
- §10: histórico como "proposta". O link para o manifesto inexistente foi trocado por `evidencias/` e `casos/`.
- §11: o checklist ganhou os itens "sem ideal", "executável por outra IA", "conferido × de memória" e "fecho prático".

**`producao-visual/referencias/estudos/biblia-1.1-base.md`**: parte da versão do GPT, com os ajustes abaixo.
- Cabeçalho:
  - Voltou o comentário "Estudos A e B: texto do usuário (1.0) com 4 correções revisadas".
  - Voltou o link para `revisao-biblia-1.0.md`.
  - Acrescentei "PROPOSTA, aguardando aprovação do usuário".
  - Saíram as referências a `REVISOES/` e `LEIA-ME.md`, que não existem no repositório.
- "Como usar esta edição": saiu a frase "A autorização editorial cobre…". Entrou que A e B partem do texto do usuário e que tudo aqui é proposta.
- Ficha técnica (#3): reescrita em frases. PTS, primárias, transferência, matriz, faixa e layout ficaram explicados.
- Teste com espectadores (#4): a fonte passou a ser citada corretamente, Hutson et al. 2017 (PMC5698392), com o achado em uma frase. O desenho do teste ficou marcado "de memória, não conferido".
- L51 (#5): acrescentei "registre a explicação alternativa e o indício que distinguiria".
- Divisão por planos (#7): explicação do fim exclusivo (OTIO) com exemplo de tempo e exemplo da fusão (3 s + 3 s com 1 s de fusão = 5 s). Voltou "Um plano vai de um corte ao próximo".
- Classificação (#8): voltaram as definições curtas da v1. Os três campos entraram como opção.
- Hierarquia visual (#9):
  - Voltou "primeiro, segundo e terceiro pontos", agora como hipótese.
  - "Admita atenção distribuída" foi trocado por "o olhar costuma convergir (Hutson et al., 2017); com focos equivalentes pode se dividir".
  - Também a frase sobre o olhar no corte.
- Exemplo de movimento (#16): voltou a leitura leiga ("começa devagar… termina devagar"), com a ressalva de que cinco amostras não provam suavidade.
- Reconstrução por pontos (#10, #14, #15): reescrita em 4 passos numerados.
  - Explica PTS e VFR e por que "índice ÷ taxa" falha.
  - Fórmulas por extenso.
  - Tabela com nomes explicados. A fórmula do campo de visão ficou marcada "de memória, não conferida no OpenCV".
  - `auditar_midia.py` ficou como "nova e ainda não calibrada (regra 3)".
  - Os links OpenCV/FFprobe ficaram marcados não conferidos.
- Elipse / jump cut (#17): exemplos. Voltou "como afeta urgência ou compreensão". Citei Columbia (conferida).
- Cor (#11): parágrafo explicativo.
  - Siglas explicadas: SDR, HDR, PQ/HLG, Log, LUT, ACES/OCIO.
  - Também waveform, parade, vectorscope e HSV.
  - Acrescentei o exemplo "Rec.2020 não implica HDR".
- Acessibilidade (#20): legenda acessível, audiodescrição e descrição estendida explicadas. W3C e ACES marcados como abertos em 21/12/2026.
- Ultimato (#19), rejeitado: voltou a afirmação de que a Weta ajustou os ângulos e clareou a luz. Entraram as citações literais de Matt Aitken (Art of VFX) e o AnimationXpress. "Na chegada dos aliados" virou "quando os portais se abrem". Fontes marcadas como conferidas.
- 1917: saiu "consulta parcial… pendente". Ficou "aberta e conferida em 21/12/2026".
- Modelos de mapa (L296/L511): placeholders encurtados, com os rótulos simples mais "outra explicação e como testar".
- Áudio, passo 6 (#21): voltaram os exemplos "queda de volume = observável; compressor = hipótese" e "camadas e processos incertos como estimativas". Mascaramento explicado.
- Fundamentos:
  - #04 Foley: explicado.
  - #11 Faixa dinâmica: nota sobre a grandeza usada (LRA × fator de crista).
  - #13 Espaço sonoro: nota sobre a cópia estéreo.
  - #15 RT60: explicado, com fonte REW conferida.
- Ducking e sidechain (#27): voltou "retorno gradual". Os dois conceitos ficaram separados em frases. O exemplo "bombeado" ficou marcado de memória. Ableton citado como conferido.
- Limitador (#28): voltou "buscando preservar os ataques". iZotope conferido. A comparação com volume igual ficou marcada como recomendação de método.
- 4.1 (#23, #26, #29):
  - Abertura dizendo que os números são especificação de destino, não meta de estilo.
  - Glossário de LUFS, LU, dBFS e dBTP. "1 LU = 1 dB" foi conferido na Tech 3341.
  - Tabela reescrita, com M/S e LRA explicados e a Tech 3341 conferida (0,4 s e 3 s).
  - Valores da **R 128-2023** em lista, todos conferidos no PDF, incluindo o novo **±0,3 dB** de tolerância do pico real.
  - S1 conferida.
  - Ressalva de que cada plataforma tem sua especificação (não conferido).
  - Tech 3342 e FFmpeg marcados como não conferidos.
- 4.2 (#24, #29, #30):
  - Passo 1 com os dois comandos literais e explicação do índice relativo × global, dos campos vazios no início e de `best_effort`.
  - Ferramenta marcada **ainda não calibrada**, com o resultado do meu teste sintético.
  - Passo 2: LFE, central e Atmos explicados.
  - Tabela: Adobe marcada não conferida. Mascaramento com a fonte PMC conferida. −40 dB / 0,5 s marcado "limiar do projeto, não norma".
- Trilha (#31): mantido o contraponto, com o texto antigo do sintoma recuperado.
- Herói 00:24–00:26 (#32): ajuste mantido, com nota registrando a versão 1.0 do usuário, o motivo da mudança e "proposta, aguardando aprovação".
- Laboratório (09-Geral #10):
  - Rebaixado de H1 para H2 e marcado PROPOSTA "de memória, não conferida".
  - ADR, luz prática, pré-multiplicação, reconformação e matriz explicados.
  - OTIO citado no intercâmbio.
  - O parágrafo de fontes passou a dizer que elas não sustentam as linhas da tabela. ScreenSkills marcada como bloqueada (403), não conferida.

**`ferramentas/auditar_midia.py`** (novo): cópia exata da versão do GPT. Compila e funcionou no teste sintético. **Ainda não está calibrada**: falta incluí-la em `ferramentas/teste_calibracao.py`. Esse arquivo não é meu e fica pendente.

Pendências que não são minhas:
- Rodar `montar_biblia.py` para remontar a Bíblia.
- Registrar em `docs/DECISOES.md` que tudo isto aguarda a aprovação do usuário.
- Calibrar o `auditar_midia.py`.
