# Caso What If — teste do Estudo D

_Anexo de caso. Origem: seção 7 de `../../estudo-D-roteiro-texto.md` (separado em 21/12/2026 por decisão do usuário: "Separar em anexos"). Os estudos são base geral para qualquer produção; os testes em vídeos reais ficam aqui._

## Teste no caso real — What If ("1000 pound weights") · **Aguardando aprovação do usuário**

### 7.1 Material e método
| Item | Origem | Estado |
|---|---|---|
| Transcrição do 1º minuto, com tempo por palavra | `producao-visual/desmontagem/what-if-1000-pound-weights-min1/transcricao.json` (17 segmentos) | já existente; automática |
| 48 planos conferidos (47 cortes) | `.../planos.csv` | conferidos em sessão anterior |
| Vídeo inteiro (14:52) | transcrito nesta sessão: faster-whisper "small", CPU, int8, inglês, áudio a 16 kHz via librosa | automático, **não conferido palavra a palavra** — `evidencias/D/transcricao_video_inteiro_auto.txt` |
| Métricas | `evidencias/D/analise_texto.py` → `metricas_min1.json`, `metricas_video_inteiro.json`, `por_minuto_video_inteiro.json` | reprodutível; contador de sílabas calibrado (84% exato, ver `evidencias/D/LEIAME.md`) |

**Conferência cruzada (medido):** as duas transcrições independentes do 1º minuto dão 157 e 158 palavras. Diferem em
detalhes ("leaps his blocks" × "leaves his blocks", 53,8 s; pontuação de "Pull ups, zero" × "Pull ups? Zero"), o que
muda a contagem de frases. A palavra exata nesses pontos fica **indeterminada** até escuta humana.

### 7.2 Mapa de blocos do 1º minuto
| Intervalo | Texto (resumo) | Função | Opção da taxonomia | Rótulo |
|---|---|---|---|---|
| 0,0–6,3 s | "400 pounds of steel, the strongest man…, and your neck." | Gancho | Lista de três com detalhe final absurdo (4.2, 4.9); incongruência (4.10) | observado |
| 10,2–17,2 s | Pulseira de 1.000 libras; a maior barra já levantada "pesava pouco mais" | Premissa em número + régua | Número com unidade + comparação com recorde humano (4.9) | observado |
| 20,3–22,4 s | "You have worn four of them for 10 years." | Escalada de aposta | Revelação em camadas (4.5) | observado |
| 24,4–26,0 s | "This is for my master." | Fala em 1ª pessoa do protagonista; abre laço | Pergunta implícita (4.6): quem é o mestre? | observado (fala); inferido (função) |
| 26,5–29,6 s | "Three weeks earlier, the same stadium is laughing at you." | Volta no tempo | **Abertura fria / in medias res** (4.1): os 26 s iniciais são um salto para o futuro | observado |
| 30,3–49,0 s | 100 m em 41 s; 4.000 libras; barra zero; 412 de 412 | Humilhação medida em números | Contraste grandeza × humilhação; números de fracasso; **ironia dramática**: "Nobody here knows that." (39,96 s) | observado |
| 49,9–59,5 s | Quatro campeões vêm até você; largada 0,11 s; "abaixo de 0,10 é largada falsa" | Ameaça + fato técnico | Fato-regra que **planta** algo para depois (4.5, plantar e pagar) | observado (fala); inferido (função, confirmado em 7.4) |

**Pergunta na cabeça do público ao fim do 1º minuto (inferido):** "por que ele carrega esse peso, quem é o mestre, e o
que os quatro vão fazer com ele?" — três laços abertos ao mesmo tempo.

### 7.3 Métricas do 1º minuto (0–60 s)
| Medida | Valor | Rótulo | Observação |
|---|---|---|---|
| Palavras | 157 | medido | — |
| Palavras por minuto (janela de 60 s) | 157 | medido | — |
| Palavras por minuto só sobre os segmentos com fala | 212 | medido | segmentos somam 74% da janela |
| Palavras por minuto sobre a duração das palavras | 225 | medido | exclui também micropausas |
| Sílabas por segundo de fala (aprox.) | 4,9 | medido | heurística calibrada, erro ~2% |
| Frases | 17 | medido | pontuação do transcritor |
| Palavras por frase: média / mediana / mín. / máx. | 9,2 / 10 / 3 / 17 | medido | — |
| Frases com ≤ 4 palavras | 4 (24%): "You need 41", "Nobody here knows that", "Pull ups, zero", "The hundred meters" | medido | aparecem dentro do bloco de humilhação (30–41 s), observado |
| Pausas > 0,3 s / > 1 s / maior | 18 / 3 / 3,9 s (entre 6,3 e 10,2 s, depois do gancho) | medido | a maior pausa fica logo depois do gancho, dando espaço à imagem do impacto (inferido) |
| Números e quantificadores | 18 em 60 s | medido | todos com unidade ou régua (observado) |
| Pronomes | you 6, your 3, my 1, his 1, I 0, he 0 | medido | 2ª pessoa dominante; 1 fala em 1ª pessoa (24,4 s) |
| Tempo verbal | 3 frases nominais, sem verbo ("400 pounds of steel…", "The hundred meters", "Pull ups, zero"); das 14 com verbo, 12 no presente; passado em "weighed barely more" (fato histórico) e perfeito em "have worn" | observado | inclusive "Three weeks earlier … is laughing" (presente narrativo) |
| Flesch Reading Ease (inglês) | 79,5 (± ~3 pelo erro de sílabas) | medido | faixa "razoavelmente fácil" na escala original de Flesch (escala **não conferida** nesta sessão) |
| Flesch–Kincaid (série escolar EUA) | 4,5 | medido | vocabulário simples; a dificuldade está na densidade de números, não nas palavras (inferido) |

### 7.4 Texto × corte (1º minuto, 47 cortes conferidos)
| Medida | Referência | Linha de base (cortes sorteados) | Rótulo |
|---|---|---|---|
| Cortes que caem **dentro** de uma palavra | 15 de 47 (32%) | 70% | medido |
| Cortes em pausa ou entre palavras | 32 de 47 (68%) | ~30% | medido |
| Inícios de frase com um corte a ≤ 0,5 s | 14 de 17 (15 de 17 a ≤ 0,51 s) | ~27% dos cortes estariam a ≤ 0,5 s de um início de frase por acaso (referência: 34%) | medido |
| Direção: corte antes da 1ª palavra da frase | 12 dos 15 casos próximos; mediana −0,19 s | — | medido; leitura "a imagem anuncia, a palavra confirma" = **inferido** |

**Leitura:** os cortes evitam cair sobre palavras (32% contra 70% esperado ao acaso) e quase toda frase nova começa
logo depois de um corte. Dos 15 cortes dentro de palavras, 9 estão nas rajadas de montagem rápida (20,6–21,6 s;
43,1–43,7 s; 54,4–56,4 s), onde planos de 0,03–0,5 s acompanham a fala sem esperar pausa (medido/observado). **Limite:** o erro
dos tempos por palavra do transcritor não foi calibrado; a defasagem de −0,19 s está na ordem desse erro, então a
**direção** (imagem antes da palavra) é provável mas não certa — **indeterminado** até marcação manual.

### 7.5 O padrão do 1º minuto se mantém no vídeo inteiro? (transcrição automática, 0–14:52)
| Padrão do min. 1 | Vídeo inteiro | Rótulo |
|---|---|---|
| ~157 ppm na janela; ~212 ppm na fala | 173 ppm sobre 892 s (inclui o fim sem fala); 229 ppm sobre segmentos; entre 107 e 200 palavras por minuto de relógio | medido |
| Frases curtas (mediana 10) | Média 8,9, mediana 8, de 1 a 25 palavras; 54 de 285 frases com ≤ 4 palavras (19%) | medido (pontuação automática) |
| 2ª pessoa | "you/your" em todos os minutos, **mas** quase some nos minutos 4–5 (4 e 1 ocorrências), quando a cena é o incêndio na casa do mestre sem o protagonista: o texto passa para **3ª pessoa no presente** ("He walks back into his house", 322,4 s) | medido + observado |
| Presente narrativo | Dominante; o passado aparece em recordações e na história de fundo ("He took you in at 10", 118,2 s; "50 years ago, your master pulled five wagons", 620,4 s) | observado |
| Números concretos | 152 números/quantificadores em ~877 s de fala (~10 por minuto), com picos nos minutos 0, 8–11 (fatos científicos) | medido |
| "Virada pela regra" (fato técnico) | Recorre cerca de uma vez por minuto: largada falsa 57 s; aderência e peso 87 s; colete 193 s; osso cresce com carga 444 s; estalo de dedo 508 s; cérebro lê perigo em 74 ms 651 s; aço da barra 695 s; estrangulamento 726 s; recorde de dardo 784 s; bala 847 s | observado (lista); a veracidade **não foi checada** (escopo do estudo de verificação) |
| Ironia dramática | Repete: "Nobody here knows that" (39,7 s); "you never see them" (232,9 s); "the orange light … was never his lantern" (397,8 s) | observado |

### 7.6 Laços abertos e pagamentos (plantar → pagar)
| Laço / plantio | Abre em | Fecha em | Intervalo | Rótulo |
|---|---|---|---|---|
| Gancho: barra de 400 libras contra o pescoço | 0,0 s | 675–722 s ("400 pounds in both fists… swing it at your neck"; "That neck stopped 400 pounds of steel") | ~11 min | observado |
| "This is for my master" | 24,3 s | 775,1 s (mesma frase, repetida) | ~12,5 min | observado |
| Largada falsa: o velocista reage a sons em ~0,11 s | 57,1 s | 344–353 s (viga estala "exactly like a starting gun") e 667–671 s ("Now you know whose hand it was") | 5–10 min | observado (falas); a ligação causal é dita no texto |
| "Ninguém nunca viu o alto soltar" | 65,8 s | 750,0 s ("For the first time, somebody sees him let go") | ~11 min | observado |
| "Grip is weight" (aderência é peso) | 87,3 s | 601,0 s (puxada dos vagões) | ~8,5 min | observado |
| Caroço de ameixa | 122,3 s | 295,7 s (mestre derruba o gigante), 501 s (técnica do peteleco), 852 s (pega as balas) | 3 pagamentos | observado |
| "Not ready" | 168,0 s | 552,7 s ("I'm ready") | ~6,5 min | observado |
| Recorde de 5 vagões, fundador | 580,6 s | 620,4 s (o fundador era o mestre) | 40 s | observado — revelação-surpresa |

**Achado (inferido):** o vídeo funciona como uma rede de plantios em que quase toda informação do primeiro minuto é paga
no clímax. Isso é uma escolha de estrutura (plantar e pagar + abertura fria), não uma regra do formato "What If".

### 7.7 Estrutura e arco do vídeo inteiro (inferido, a partir da transcrição)
| Marco | Tempo | % de 877 s de fala | Opção da taxonomia |
|---|---|---|---|
| Abertura fria (futuro) | 0–26 s | 0–3% | in medias res |
| Catalisador: ameaça "don't be here" | 77 s | 9% | batida "catalisador" |
| "Not ready" e perda das pulseiras | 168–222 s | 19–25% | recusa / conflito com o mentor |
| Morte do mestre (tudo está perdido) | 364–425 s | 42–48% | ocorre **mais cedo** que os ~75% de Save the Cat |
| Chamada para ação "Subscribe. It weighs nothing." | 459 s | 52% | **CTA integrado ao motivo do peso**, no ponto mais baixo do arco |
| Treino e "I'm ready" | 463–552 s | 53–63% | montagem de treino |
| Final e vingança | 556–877 s | 63–100% | clímax longo, final sem CTA, frase final curta ("He isn't here.") |

Arco emocional (vocabulário de Reagan et al.): começa em baixo (humilhação), sobe pouco (o caroço pego, 134 s), cai
fundo (morte, ~370 s), sobe até o triunfo — próximo de **"Man in a hole"** com uma queda inicial longa (inferido; não
foi feita análise de sentimento).

### 7.8 O que este teste corrige ou acrescenta nos rascunhos existentes (proposto, sem editar os arquivos)
| Rascunho | Diz | O teste mostra | Proposta |
|---|---|---|---|
| `padrao/texto-e-tom.md` | "2ª pessoa e presente em todo o texto" | Cenas sem o protagonista vão para 3ª pessoa; recordações vão para o passado | Trocar "em todo o texto" por "nas cenas do protagonista; 3ª pessoa quando ele não está em cena" |
| `padrao/texto-e-tom.md` | "~160 palavras/min no total, ~210 durante a fala" | Vale no 1º minuto; no vídeo todo, 107–200 por minuto de relógio, 229 na fala | Registrar como faixa, não como valor |
| `padrao/texto-e-tom.md` | "frases acima de ~20 palavras" a evitar | O vídeo tem frases de até 25 palavras | Manter como tendência, não proibição |
| `padrao/receitas/what-if-narrativo.md` | Bloco 5 = "regra técnica como gancho" | Confirmado e recorrente: o fato técnico aparece ~1×/min e é pago depois | Acrescentar "fato técnico ↔ pagamento" como recurso de estrutura |
| — | — | CTA no meio, em forma de piada com o motivo central (459 s) | Acrescentar à receita como opção observada |

### 7.9 Resumo dos achados com rótulo
1. **observado** · 0–26 s — abertura fria; "Three weeks earlier" (26,4 s) inicia o passado da história.
2. **observado** · 0–6,3 s — gancho em lista de três com detalhe final absurdo.
3. **medido** · 0–60 s — 157 ppm na janela, 212 ppm na fala, 74% do tempo com fala.
4. **medido** · 0–60 s — frases: média 9,2, mediana 10, 3–17; 4 de 17 com ≤ 4 palavras.
5. **medido** · 0–60 s — 18 números/quantificadores, todos com unidade ou régua (observado).
6. **medido** · 0–60 s — 32% dos cortes caem dentro de palavras contra 70% ao acaso; 14 de 17 frases começam a ≤ 0,5 s de um corte.
7. **indeterminado** · 0–60 s — se o corte vem antes da palavra (mediana −0,19 s) depende do erro do transcritor.
8. **medido + observado** · 4–6 min — a 2ª pessoa cede lugar à 3ª quando o protagonista sai de cena.
9. **observado** · 0 s → 11–13 min — o gancho e a fala "This is for my master" são pagos literalmente no clímax.
10. **observado** · 459 s — CTA integrado ("Subscribe. It weighs nothing.") no ponto mais baixo do arco.

**Estado: aguardando aprovação do usuário.** Nada deste teste altera `padrao/` sem pedido.

---

## Medidas do caso que estavam na tabela geral (seção 4 do estudo)
| medida | What If, 1º minuto |
|---|---|
| palavras por minuto (janela) | 157 ppm (medido) |
| palavras por minuto (só fala) | 212 ppm (medido) |
| fração do tempo com fala | 0,74 (medido) |
| tamanho de frase | média 9,2, mediana 10, 3–17 palavras (medido) |
| frases-soco (≤ 4 palavras) | 4 de 17, sempre fechando ou abrindo um bloco (medido/observado) |
| pausas | 18 > 0,3 s; 3 > 1 s; maior 3,9 s (medido) |
| densidade de números | 18 em 60 s (medido) |
Leitura: narração a 212 palavras/min não cabe inteira em legenda a 17 car./s; a legenda precisa condensar (inferido).
