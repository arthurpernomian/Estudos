# Estudo integral D · Roteiro, texto e narração

**Versão de 21/12/2026 (revisada no mesmo dia) · Aprovado pelo usuário em 21/12/2026.** Complementa a *Bíblia de produção audiovisual 1.0*
(`producao-visual/referencias/biblia-producao-audiovisual-1.0.md`), que cobre imagem (Estudo A) e som (Estudo B)
mas não cobre o que se diz, em que ordem e com que palavras. Este estudo não substitui nada da Bíblia: ele se liga a
ela nos pontos de contato (Bíblia, fundamentos visuais 01–03 e 29; fundamentos de áudio 02, 03 e 12).

**Regra central do estudo (pedido do usuário, 21/12/2026):** nenhum parâmetro é "o ideal". Cada recurso aparece como
**opção**, com o que é, como reconhecer numa referência, o efeito, onde funciona e onde atrapalha. "O que é bom em um
estilo, não necessariamente é bom em outro." Números (palavras por minuto, caracteres por segundo, tamanho de frase)
aparecem como **faixas observadas ou recomendadas por uma fonte para um contexto**, nunca como regra universal.

**Rótulos de evidência** (os mesmos da Bíblia, usados em todo este estudo): **observado** (lido/ouvido na referência),
**medido** (calculado, com método), **inferido** (hipótese explicada), **indeterminado** (falta dado), **proposto**
(decisão criativa). Nas fontes: **conferido** (aberto na sessão, com data) e **não conferido** (vem de memória ou de fonte
secundária).

*Esquema do padrão v2.0 (aprovado em 21/12/2026):* um esquema mais detalhado, que separa a **origem** da informação (observada,
medida, documentada, declarada, inferida ou simulada), a sua **situação** (confirmada, parcial, não confirmada,
indeterminada ou contraditória) e a **decisão** tomada com ela (reproduzir, aproximar, adaptar ou propor). Enquanto o
usuário não aprovar, valem os rótulos acima.

---

## 1. Escopo

### O que o estudo cobre
- **Estrutura**: a ordem macro dos acontecimentos e das ideias (atos, viradas, blocos, listas, argumentos).
- **Gancho, retenção e laços abertos**: como o texto prende e mantém a atenção.
- **Narrador e ponto de vista**: quem fala, a quem, de onde, em que pessoa e tempo verbal.
- **Ordem da informação**: o que o público sabe antes, junto ou depois do personagem; mistério, suspense, surpresa, ironia dramática.
- **Ritmo verbal mensurável**: palavras por minuto, tamanho das frases, pausas, densidade de números e fatos.
- **Nível de linguagem e público**: vocabulário, índices de legibilidade, idade.
- **Retórica, humor, arco emocional, finais e chamadas para ação (CTA)**.
- **Texto na tela**: títulos, cartelas, números em cena, legendas (velocidade de leitura) e o casamento texto ↔ corte.
- **Localização e dublagem**: o que muda quando o texto troca de língua.
- **Formatos de roteiro**: como entregar o texto para outra pessoa ou IA produzir.

### Fora do escopo (e por quê)
| Fica de fora | Por quê | Onde está |
|---|---|---|
| Interpretação vocal, timbre, mixagem da voz, loudness | Já coberto pela Bíblia, Estudo B (fundamentos 02, 03, 19, 20) | Bíblia, Estudo B |
| Composição, câmera, montagem como imagem | Bíblia, Estudo A | Bíblia, Estudo A |
| Checagem de fatos, direitos, identidade da marca | É a divisão "verificação e identidade" (estudo próprio) | estudo de verificação e identidade |
| Limites das ferramentas de IA (TTS, transcrição, geração) | Estudo próprio de limites de IA; aqui só aparecem os limites da transcrição usada no teste | estudo de limites de IA |
| Construção de personagens e cenários (rig, animação, composição) | Estudo próprio de personagens e cenários | estudo de personagens e cenários |
| Algoritmos de plataformas e métricas de canal (CTR, retenção real) | Não temos dados de painel; as plataformas não publicam regras estáveis | — (lacuna, seção 10) |
| Direito autoral de roteiros e formatos | Jurídico; fora do foco "produção visual" | — |

### Para que vídeos vale
Qualquer vídeo com texto: narrado, documental, explicativo, ficção com diálogo, publicidade, vídeo curto vertical,
animação infantil, vídeo sem palavras (onde o "texto" é a ordem das informações e as cartelas). Os testes em vídeos
reais ficam nos anexos de caso (`casos/`); os parâmetros em português são citados quando existe fonte.

---

## 2. Como executar a tarefa

### Ao analisar um vídeo de referência
1. **Delimite o material.** Duração examinada, idioma, se há narração, diálogo, texto na tela, legendas. Se não houver
   transcrição, gere uma com marcação de tempo por palavra (ex.: faster-whisper) e **declare que é automática** (erros
   em números e nomes são comuns; confira os números ouvindo).
2. **Leia o texto sem imagem.** Transcrição pura, de uma vez. Anote: de quem é a voz, para quem fala, em que pessoa e
   tempo verbal, e qual pergunta fica na cabeça ao fim de cada bloco (é o "critério permanente" nº 1 da Bíblia).
3. **Marque os blocos e viradas com tempo.** Cada bloco = uma função (gancho, premissa, complicação, virada, resposta,
   chamada). Registre entrada → saída. Use a taxonomia da seção 4.1 para **nomear a estrutura dominante** e as
   secundárias (é comum misturar).
4. **Classifique o gancho** (4.2): tipo, onde termina (em segundos), o que promete.
5. **Mapeie o conhecimento do público** (4.5): para cada virada, o público sabe antes, junto ou depois do personagem?
   Liste os **laços abertos** (4.6): onde abre, onde fecha (ou se fica aberto), e o intervalo entre os dois.
6. **Meça o ritmo verbal** (4.7): palavras totais, palavras por minuto (sobre a janela e sobre o tempo com fala),
   frases (média, mediana, mínimo, máximo, quantas com ≤ 4 palavras), pausas > 0,3 s e > 1 s, números por minuto.
   Script reprodutível: `producao-visual/referencias/estudos/evidencias/D/analise_texto.py` (com os resultados em
   `evidencias/D/metricas_min1.json` e `metricas_video_inteiro.json`). Complemento: `ferramentas/ritmo_texto.py` (§13),
   que une falas sobrepostas e calcula caracteres por segundo; é ferramenta nova, **ainda não calibrada** (regra 3 do
   projeto) e não substitui o script.
7. **Meça o nível de linguagem** (4.8): índice de legibilidade **da língua do texto** (Flesch inglês para inglês; Flesch
   adaptado por Martins et al. para português). Trate o índice como sinal, não como veredito (ver seção 5).
8. **Inventarie retórica, humor e números** (4.9, 4.10): cada número com unidade, cada comparação, cada lista de três,
   cada contraste, cada retomada (callback).
9. **Cruze texto e corte** (4.17): com os tempos dos planos (ex.: `planos.csv`), meça quantos cortes caem dentro de
   palavras ou em pausas, e se o corte vem antes, junto ou depois do início da frase. Compare com uma **linha de base**
   (o que se esperaria por acaso) para não confundir padrão com coincidência. Há duas formas, e vale registrar as duas:
   (a) **cortes sorteados** ao acaso na janela (forma usada no anexo de caso; simples, mas ignora que os cortes têm um
   ritmo próprio); (b) **deslocamento circular dentro do bloco**: mantém todos os cortes do bloco com as mesmas
   distâncias entre si e desloca o conjunto inteiro por um atraso sorteado; o que passa do fim do bloco volta pelo
   começo. Exemplo: cortes em 2, 5 e 6 s num bloco de 10 s, deslocados 7 s, viram 9, 2 e 3 s. Assim o acaso preserva o
   ritmo de corte e só muda o alinhamento com a fala. Registre a semente do sorteio e o número de repetições; não use
   como corte as emendas que só existem porque os blocos foram colados na análise. Mesmo um alinhamento acima do acaso
   não prova que o editor cortou pensando na frase (correlação, não causa).
10. **Texto na tela e legendas** (4.13, 4.14): o que aparece escrito, quanto tempo fica, se repete ou complementa a fala;
    calcule caracteres por segundo quando houver legenda.
11. **Arco emocional e final** (4.11, 4.12): desenhe o sobe-e-desce da sorte do protagonista ou da tensão do argumento;
    como termina; se há chamada para ação e de que tipo.
12. **Rotule cada achado** (observado, medido, inferido, indeterminado) com intervalo de tempo. Diga o que **pode ser
    transferido** para outra obra e o que é próprio daquele público e formato.
13. **Se houver mais de uma referência**, monte uma tabela "recurso × referência" e resolva conflitos (ex.: uma usa
    2ª pessoa, outra 3ª) antes de combinar.

### Ao criar um roteiro
1. **Preencha o perfil** da Bíblia (seção 2): público, idade, idioma, plataforma, duração, tom, limites de intensidade.
   Sem perfil, toda escolha da seção 4 fica arbitrária.
2. **Escreva a frase-pergunta**: o que o público deve se perguntar no fim do primeiro bloco e o que deve saber/sentir no fim.
3. **Escolha a estrutura** (4.1) **pela promessa do formato**, não por hábito. Anote a alternativa descartada e por quê.
4. **Escolha narrador, pessoa e tempo verbal** (4.3, 4.4) e mantenha-os, ou planeje a quebra (uma quebra sem motivo é
   o defeito mais fácil de ver).
5. **Desenhe a ordem das revelações** (4.5): para cada informação, decida se o público sabe antes (suspense), junto
   (descoberta) ou depois (surpresa). Abra laços (4.6) e registre onde cada um fecha.
6. **Escreva o gancho por último** ou reescreva-o no fim: ele precisa prometer o que o vídeo realmente entrega.
7. **Fixe as faixas de ritmo** a partir das referências medidas (não de uma tabela genérica): palavras por minuto,
   frase mediana, proporção de frases-soco, densidade de números.
8. **Escreva em formato de duas colunas** (imagem | texto/som) ou com tempos (4.16), para que imagem e texto já nasçam
   juntos. Marque onde o corte cai em relação à frase.
9. **Leia em voz alta com cronômetro.** A duração real substitui a estimativa. Se a voz for sintética, gere uma prévia
   e meça.
10. **Revise com a tabela da seção 6** e o checklist da seção 9. Para legendas, confira caracteres por segundo da norma
    escolhida para o público (4.14).
11. **Para versões em outra língua**, aplique 4.15 antes de gravar: expansão do texto, números, trocadilhos, sincronia.

---

## 3. Os 24 fundamentos de roteiro e texto

Avalie todos. Registre "não se aplica" quando o vídeo dispensa o recurso (ex.: vídeo sem palavras) e "indeterminado"
quando falta evidência.

### A. Estrutura e promessa
| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| D01 | Premissa e pergunta dramática | Qual é a pergunta que o vídeo inteiro responde? Em que segundo ela fica clara? |
| D02 | Estrutura dominante | Qual modelo da seção 4.1 organiza o todo? Quais aparecem dentro dos blocos? |
| D03 | Blocos e viradas | Onde muda a situação, o objetivo ou a informação? Cada bloco termina em quê? |
| D04 | Gancho | Tipo, duração, o que promete, se a promessa é cumprida e quando. |
| D05 | Laços abertos e pagamento | Que perguntas ficam abertas, por quanto tempo, e onde fecham. Plantar → pagar (setup/payoff). |
| D06 | Final e chamada | Como termina (fechado, aberto, gancho para o próximo); se pede algo ao público, o quê e como. |

### B. Voz e ponto de vista
| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| D07 | Narrador | Quem fala: apresentador, voz em off, personagem, ninguém. Tem rosto? Tem opinião? |
| D08 | Pessoa gramatical e destinatário | 1ª, 2ª ou 3ª pessoa; fala com o espectador, com outro personagem ou consigo? |
| D09 | Tempo verbal | Presente, passado, futuro, condicional; quando muda e por quê. |
| D10 | Distância e confiabilidade | Narrador sabe tudo, sabe pouco, mente, se corrige? |
| D11 | Tom e registro | Formal, coloquial, irônico, solene, infantil; gírias; humor. |

### C. Informação e revelação
| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| D12 | Ordem da informação | Cronológica, invertida, em espiral, pergunta → resposta. |
| D13 | Conhecimento relativo | Público sabe mais, igual ou menos que o personagem em cada virada (suspense, descoberta, surpresa). |
| D14 | Densidade de informação | Fatos e números por minuto; quantas ideias novas por frase. |
| D15 | Concretude | Números com unidade, comparações tangíveis, exemplos, nomes próprios. |
| D16 | Redundância e reforço | O que a fala repete da imagem, o que a imagem acrescenta, o que o texto na tela repete. |

### D. Ritmo e linguagem
| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| D17 | Velocidade da fala | Palavras por minuto (janela e só fala), sílabas por segundo, variação entre blocos. |
| D18 | Tamanho e variação das frases | Média, mediana, extremos, frases-soco, períodos longos. |
| D19 | Pausas e silêncio verbal | Onde o texto para, por quanto tempo, o que a imagem ou o som fazem nesse espaço. |
| D20 | Nível de linguagem | Vocabulário, termos técnicos e sua tradução, índice de legibilidade, idade-alvo. |
| D21 | Retórica e humor | Listas de três, contraste, retomadas, analogias, perguntas, tipos de piada. |

### E. Texto em cena e entrega
| Nº | Fundamento | O que extrair ou decidir |
|---|---|---|
| D22 | Texto ↔ corte | Onde o corte cai em relação à palavra e à frase; quem anuncia a virada (palavra ou imagem). |
| D23 | Texto na tela e legendas | Títulos, cartelas, números em cena, legendas: tempo de leitura, posição, função. |
| D24 | Versões e localização | O texto sobrevive à tradução, à dublagem, ao som desligado, à versão curta? |

---

## 4. Taxonomia de opções (biblioteca)

Formato de todas as tabelas: **Opção · Como reconhecer na referência · Efeito · Onde costuma funcionar · Onde costuma
atrapalhar**. "Costuma" é deliberado: são tendências relatadas por autores e práticas, não leis.

### 4.1 Estruturas macro

| Opção | Como reconhecer | Efeito | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|---|
| **Três atos** (apresentação → confronto → resolução; Aristóteles, Field) | Uma virada perto de ¼ e outra perto de ¾ da duração; objetivo claro no 1º ato | Sensação de história completa e previsível | Ficção, curtas narrativos, publicidade de 60 s+ | Listas, explicativos sem protagonista; vídeos de 15 s (não cabe) |
| **Pirâmide de Freytag** (exposição, ação crescente, clímax, ação decrescente, desfecho) | Clímax no meio ou depois do meio, com queda longa | Tragédia, peso, consequência | Drama, documentário histórico | Plataformas de retenção rápida: a queda longa perde público |
| **Batidas de Save the Cat** (Snyder: 15 batidas, de "imagem de abertura" a "imagem final") | Catalisador cedo, "diversão e jogos" no meio, "tudo está perdido" antes do fim | Ritmo de cinema comercial, marcos previsíveis | Longas e séries de gênero; roteiros de vídeo longo com protagonista | Fórmula visível; documentários e ensaios ficam artificiais |
| **Jornada do herói** (Campbell; versão de 12 etapas de Vogler) | Chamado, recusa, mentor, travessia, provação, retorno com o "elixir" | Mítico, épico, transformação do protagonista | Aventura, fantasia, marca que conta "origem" | Conteúdo curto ou informativo; soa grandioso demais para assunto pequeno |
| **Espinha de história** (Story Spine, Kenn Adams: "Era uma vez… Todo dia… Até que um dia… Por causa disso ×3… Até que finalmente… Desde então…") | Rotina → quebra → cadeia de consequências → resolução → nova rotina | Causalidade clara; cada passo puxa o seguinte | Infantil, animação curta, roteiros de improviso, "e se" | Argumentos sem personagem; quando as consequências não se encadeiam |
| **Kishōtenketsu** (introdução, desenvolvimento, reviravolta, conciliação) | Sem conflito central; a terceira parte introduz algo inesperado que recontextualiza | Surpresa contemplativa, humor suave | Tirinhas, curtas poéticos, vídeos de observação | Público que espera antagonista e conflito; publicidade direta |
| **In medias res / abertura fria** (começar no meio ou no futuro e voltar) | Marcador "X semanas antes", "48 horas antes"; cena intensa antes do título | Gancho imediato; o público assiste para entender como se chegou ali | Vídeos longos de YouTube, séries, true crime | Se a cena de abertura não for paga, sensação de engano |
| **Problema → agitação → solução** (PAS, publicidade) | Dor nomeada, dor ampliada, produto/ideia como saída | Urgência, persuasão | Anúncios, vídeos de produto, chamadas de serviço | Conteúdo editorial ou infantil: soa manipulador |
| **AIDA** (atenção, interesse, desejo, ação) | Gancho → informação → benefício → pedido explícito | Conversão | Publicidade, vendas | Narrativa e documentário |
| **Sequência motivada de Monroe** (atenção, necessidade, satisfação, visualização, ação) | Discurso que pede ao público para imaginar o futuro com a solução | Persuasão argumentativa | Palestras, vídeos de causa | Entretenimento puro |
| **Lista / contagem** ("10 maiores…") | Numeração falada ou na tela; blocos de duração semelhante | Fácil de escanear e de pular; previsibilidade boa | Curiosidades, rankings, vídeos curtos em série | História com causalidade; o público pula para o nº 1 |
| **Pergunta → resposta (explicativo)** | Pergunta no início, sub-perguntas, resposta final, às vezes "mas e…?" | Curiosidade guiada | Ciência, educação, "como funciona" | Público que já sabe a resposta; perguntas retóricas em série cansam |
| **Ensaio em vídeo** (tese → evidências → objeções → síntese) | Narrador com opinião em 1ª pessoa; citações; "mas há um problema" | Reflexão, autoridade pessoal | Crítica, análise cultural | Público infantil; vídeo curto |
| **Modos documentais de Nichols** (poético, expositivo, observacional, participativo, reflexivo, performático) | Expositivo = voz que explica; observacional = sem narração, câmera observa; participativo = cineasta interage; reflexivo = mostra a construção do filme; performático = experiência subjetiva; poético = ritmo e associação | Cada modo define a relação com a verdade e com o público | Documentário e não ficção; os modos se misturam | Usar "expositivo" quando o material pede observação: a narração atropela o registro |
| **Narrativa "e se" / hipotética** | Premissa contrafactual dita no início, consequências encadeadas | Imaginação + ciência; pede regras internas consistentes | Divulgação científica, ficção especulativa | Quando a regra é quebrada sem explicação |
| **Estrutura em anel / circular** | Última cena repete ou responde à primeira | Fechamento, sensação de completude | Curtas, institucionais, ensaios | Séries que precisam de gancho para o próximo episódio |
| **Loop** (fim encaixa no início, para repetição contínua) | A última frase completa a primeira; corte final idêntico ao inicial | Reassistir sem perceber; aumenta tempo de exibição | Vídeos curtos verticais | Vídeo longo; plataformas sem repetição automática |
| **Estruturas de comédia** (preparação → punchline; regra de três; escalada; "callback") | Piada com virada na última palavra; exagero crescente | Riso, alívio | Esquetes, vídeos curtos, apresentadores | Temas sensíveis; público de outra cultura (piadas não se traduzem) |
| **Antes → depois / transformação** | Estado inicial mostrado, processo, estado final comparável | Prova visual, satisfação | Tutoriais, reformas, fitness | Quando o "depois" não é verificável |
| **Fatia de vida / sem trama** | Nenhuma pergunta dramática; atmosfera | Contemplação | Vídeos poéticos, ASMR, vlogs | Plataformas de retenção agressiva |
| **Mosaico / múltiplas linhas** | Personagens ou fios alternados com cartelas | Panorama, comparação | Documentário coral, séries | Vídeos curtos; público jovem sem tempo de memorizar nomes |

### 4.2 Ganchos (abertura)

| Opção | Como reconhecer | Efeito | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|---|
| Imagem/afirmação impossível | Algo que contraria o senso comum nos primeiros segundos | Choque, "como assim?" | "E se", ciência, ficção | Se não for explicado depois |
| Pergunta direta ao público | "Você já…?", "O que aconteceria se…?" | Convida a pensar | Explicativos, educação | Perguntas cuja resposta é "não" ou óbvia |
| Número/estatística surpreendente | Número com unidade na 1ª frase | Concretude, autoridade | Dados, ciência, notícias | Público infantil pequeno (números sem régua) |
| Abertura fria (cena do meio/fim) | Marcador de tempo depois ("três semanas antes") | Promessa de clímax | Narrativa longa | Vídeo curto (não há tempo de voltar) |
| Conflito/ameaça | Antagonista ou risco já no começo | Tensão | Ação, true crime | Conteúdo calmo, infantil para pequenos |
| Promessa de valor ("ao fim você vai saber…") | Benefício explícito | Contrato claro com o público | Tutoriais, educação | Narrativa (quebra a imersão) |
| Afirmação polêmica / contrária | "Tudo que te ensinaram sobre X está errado" | Atrito, comentário | Opinião, ensaio | Marcas institucionais; risco de "isca" |
| Personagem em ação, sem fala | Imagem forte, texto só depois | Imersão | Cinema, vídeo sem palavras, público multilíngue | Som desligado sem legenda; explicativos |
| Resultado primeiro | Mostra o fim (o bolo pronto, a obra acabada) | Desejo de ver o processo | Tutoriais, transformações | Mistério (estraga a surpresa) |
| Lista de três com detalhe final absurdo | Dois itens "normais" e um terceiro que quebra | Riso ou estranheza | Comédia, "e se" | Tom solene |
| Citação/frase de personagem | Fala em 1ª pessoa antes do contexto | Empatia, mistério | Drama, documentário | Se o público não sabe quem fala por tempo demais |
| Contradição visual-verbal | Fala diz uma coisa, imagem mostra outra | Ironia | Comédia, sátira | Público infantil pequeno |
| Gancho sonoro/musical | Som ou música reconhecível antes de qualquer palavra | Identidade, clima | Séries, marcas | Plataformas onde o som começa desligado |
| Texto na tela como gancho | Frase escrita grande nos 1–2 s | Funciona sem som | Vídeo vertical, redes | Telas pequenas com texto longo |

**Duração do gancho** é medida na referência, não fixada: anote o segundo em que a promessa fica clara e o segundo em
que o primeiro bloco termina. Vídeos curtos verticais tendem a resolver a promessa em poucos segundos; vídeos longos
podem usar abertura fria de 30–90 s (tendência relatada por praticantes; **não conferido** em fonte primária — as
plataformas não publicam esses limites).

### 4.3 Narrador e ponto de vista

| Opção | Como reconhecer | Efeito | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|---|
| 1ª pessoa (narrador-protagonista) | "Eu", "meu" | Intimidade, subjetividade | Vlog, ensaio, depoimento, diário | Quando se quer autoridade neutra |
| 1ª pessoa do plural | "Nós", "vamos" | Cumplicidade, professor-aluno | Educação, institucional | Pode soar paternalista |
| **2ª pessoa (o espectador é o protagonista)** | "Você", "seu", ações atribuídas ao público | Imersão, imaginação, "e se fosse com você" | Hipotéticos, jogos, instruções, meditação guiada | Drama com personagem definido; público que rejeita ser "colocado" na história; idades pequenas |
| 3ª pessoa limitada | "Ele/ela" e só o que o personagem sabe | Identificação com um personagem | Ficção, documentário de personagem | Explicações que precisam de visão geral |
| 3ª pessoa onisciente | Narrador sabe o que todos pensam e o futuro | Panorama, ironia dramática | Histórias com muitos personagens, fábulas | Mistério (o narrador "deveria" contar) |
| Narrador não confiável | Contradições entre fala e imagem, ou revelação de que mentiu | Reviravolta, desconfiança | Thriller, comédia, ensaio reflexivo | Conteúdo informativo (o público perde a confiança no canal) |
| Apresentador em cena | Rosto falando para a lente | Personalidade, confiança | Educação, opinião, redes | Animação de personagem; produções sem talento disponível |
| Voz em off sem rosto | Narração sobre imagens | Autoridade, economia de produção | Documentário, explicativos, "e se" | Quando o público quer conexão pessoal |
| Diálogo entre personagens | Duas ou mais vozes, sem narrador | Cena, drama, naturalidade | Ficção, animação | Informação densa (diálogo expositivo soa falso) |
| Entrevista / depoimentos | Vozes de pessoas reais, cartelas de nome | Credibilidade, pluralidade | Documentário | Ritmo lento; edição pode distorcer o sentido |
| Texto na tela como narrador | Sem voz; frases escritas conduzem | Funciona sem som | Redes, vídeos mudos, públicos multilíngues | Crianças que ainda não leem; texto longo |
| Sem palavras | Só imagem, música e efeitos | Universal, poético | Animação curta, clipes, público internacional | Assuntos abstratos ou técnicos |
| Narrador híbrido | Narrador + falas curtas de personagem | Variedade de vozes | Narrativa longa | Mudança de voz sem marca pode confundir |

### 4.4 Tempo verbal

| Opção | Como reconhecer | Efeito | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|---|
| Presente narrativo | "Você corre", "ele abre a porta", mesmo para o passado | Imediatismo, "está acontecendo agora" | Ação, hipotéticos, vídeos rápidos | Relatos históricos que pedem distância |
| Passado | "Ele correu", "aconteceu em 1912" | Distância, reflexão, autoridade de quem já sabe o fim | Documentário histórico, contação de histórias | Quando se quer urgência |
| Futuro / condicional | "Você vai…", "se isso acontecesse, você…" | Especulação, instrução | "E se", previsões, tutoriais | Narrativa longa (cansa, soa hipotético demais) |
| Imperativo | "Pegue", "olhe" | Instrução, chamada | Tutorial, CTA, meditação | Narrativa |
| Mistura planejada | Passado para contexto, presente para a cena | Marca camadas de tempo | Documentário com reconstituição | Mistura acidental (erro mais comum em textos gerados) |
| Frase nominal (sem verbo) | "Pull ups, zero.", "Five wagons." | Ritmo de manchete, placar, inventário; deixa a imagem fazer o verbo | Montagem rápida, listas, ganchos | Texto explicativo longo (vira telegrama) |
| Presente atemporal ("gnômico") | "A água ferve a 100 °C" | Fato geral, autoridade | Ciência, explicativos | Ficção |

### 4.5 Ordem da informação e revelação

| Opção | Como reconhecer | Efeito | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|---|
| **Suspense** (público sabe mais que o personagem; a "bomba debaixo da mesa" de Hitchcock) | O narrador ou a imagem mostra o perigo que o personagem ignora | Tensão prolongada: o público antecipa | Thriller, "e se", comédia de situação | Se a informação não tiver consequência |
| **Surpresa** (público sabe menos) | Revelação súbita sem pista prévia | Choque curto | Piadas, viradas pontuais | Usada em série vira truque; Hitchcock: troca minutos de suspense por segundos de surpresa |
| **Mistério** (público e personagem sabem pouco) | Perguntas explícitas, pistas plantadas | Curiosidade, participação | Investigação, true crime, ciência | Público que quer resposta rápida |
| **Ironia dramática** | Frase do tipo "ninguém aqui sabe disso" | Cumplicidade com o público | Comédia, drama, hipotéticos | Quando o segredo é revelado cedo demais |
| Descoberta junto com o personagem | Câmera e narrador limitados ao personagem | Identificação | Aventura, terror | Explicativos (o público quer o mapa) |
| Cronológica | Ordem dos acontecimentos | Clareza | Biografias, tutoriais | Quando o início é a parte menos interessante |
| Invertida / começo pelo fim | Resultado primeiro, causas depois | Pergunta "como?" em vez de "o quê?" | True crime, transformações | Mistério de desfecho |
| Pirâmide invertida (jornalismo) | O mais importante na 1ª frase | Eficiência; quem sair cedo já entendeu | Notícias, vídeos curtos informativos | Narrativa com clímax |
| Revelação em camadas / escalada | Cada bloco aumenta a escala do número ou do risco | Crescendo | "E se", listas, ciência | Se a escalada não tiver teto, perde impacto |
| Plantar e pagar (setup/payoff, "arma de Tchékhov") | Detalhe mencionado cedo que volta decisivo | Satisfação, sensação de construção | Qualquer narrativa | Plantar sem pagar = promessa quebrada |

### 4.6 Laços abertos e retenção

| Opção | Como reconhecer | Efeito | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|---|
| Pergunta aberta explícita | "Mas por que…?" sem resposta imediata | Lacuna de informação (curiosidade, Loewenstein 1994) | Explicativos | Muitas perguntas ao mesmo tempo |
| Pergunta implícita | Informação incompleta ("isto é para o meu mestre" — quem é?) | Curiosidade sem quebrar a imersão | Narrativa | Se o público nem percebe a lacuna |
| Promessa adiada ("daqui a pouco você vai ver…") | Referência a algo futuro do vídeo | Retém até o ponto prometido | YouTube longo | Usada demais, vira enrolação |
| Cliffhanger de bloco | Bloco termina numa ameaça ou virada não resolvida | Puxa para o próximo bloco | Séries, vídeos longos | Final do vídeo sem resolução (frustração) |
| Contador/marcador de progresso | "Nº 7 de 10", "faltam 3 dias" | Sensação de avanço | Listas, desafios | Narrativas sem estrutura numerada |
| Escalada de aposta | Cada bloco com número/risco maior | Sobe a tensão | "E se", desafios | Sem teto, banaliza |
| Laços em cascata | Fecha um laço abrindo outro | Fluxo contínuo | Vídeo longo narrativo | Público cansa se nada fecha |
| Retomada (callback) | Frase/objeto do início reaparece | Recompensa de atenção | Comédia, finais | Se o público não lembra o original |
| Contraste de estado | "Antes riam de você" → "agora ninguém ri" | Arco visível | Transformações | — |
| Ruptura de padrão | Muda pessoa, ritmo, música ou formato por um momento | Reacende atenção | Vídeos longos | Quebra sem motivo parece erro |

### 4.7 Ritmo verbal — parâmetros e faixas (descrever, não prescrever)

| Parâmetro | Como medir | Faixas encontradas em fontes ou medições (contexto!) |
|---|---|---|
| Palavras por minuto (janela) | palavras ÷ duração da janela × 60 | Conversa telefônica em inglês (corpus Switchboard): ~196 ppm em média, variando por método e falante (Yuan, Liberman & Cieri 2006) — **conferido via resumo da busca**. Narração de audiolivro em inglês: ~150–160 ppm — **não conferido**. Valores medidos em casos: ver `casos/`. |
| Palavras por minuto (só fala) | palavras ÷ tempo com fala × 60 | Depende de como se mede a pausa: o mesmo corpus dá números diferentes com e sem pausas (Yuan et al.). |
| Sílabas por segundo | sílabas ÷ segundos com fala | Mais comparável entre línguas que palavras por minuto, porque o tamanho médio das palavras muda de língua para língua (o português tem palavras mais longas que o inglês: o mesmo conteúdo dá menos ppm). Mesmo assim, as línguas não ficam equivalentes: a taxa de sílabas também varia por língua (faixas por língua: **não conferido**). Declarar como as sílabas foram contadas, o idioma e as reduções da fala ("pra", "tá"); conferir ouvindo. |
| Fração do tempo com fala | tempo em que alguém está falando ÷ duração da janela (quando duas pessoas falam ao mesmo tempo, esse trecho conta uma vez só: "união dos intervalos") | Narração densa: próxima de 1; documentário observacional: baixa. Com um só narrador, união e soma dão o mesmo; com diálogo sobreposto, a soma passaria do real. Registrar também por falante. |
| Tamanho de frase (palavras) | média, mediana, mínimo, máximo | Textos acadêmicos têm frases muito mais longas; textos infantis, mais curtas (tendência geral; faixas **não conferidas**). |
| Frases-soco (≤ 4 palavras) | contagem e posição | Costumam fechar ou abrir blocos (ver casos). |
| Pausas | intervalos entre palavras > 0,3 s e > 1 s | Limiares exploratórios. As contagens são aninhadas: uma pausa de 1,2 s entra nas duas, então não some as colunas. Contar e localizar; comparar com a estrutura dos blocos. |
| Densidade de números | números e quantificadores por minuto | Alta em explicativos baseados em dados; baixa em narrativa emocional (tendência). |

**Regra de uso:** derive as faixas do projeto **das referências escolhidas pelo usuário**, medidas com o mesmo método.
Uma faixa só vale para comparar textos na mesma língua, com a mesma forma de medir pausas.

### 4.8 Nível de linguagem, público e idade

| Opção / medida | Como reconhecer ou medir | Efeito | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|---|
| Vocabulário cotidiano | Palavras frequentes, curtas, concretas | Acessível, rápido | Público amplo, infantil, vídeos curtos | Público especialista (soa raso) |
| Jargão com tradução imediata | Termo técnico + explicação na mesma frase | Ensina sem perder | Divulgação científica | Repetir tradução de termo já conhecido |
| Jargão sem tradução | Termos técnicos soltos | Sinaliza pertença ao grupo | Nichos especialistas | Público geral |
| Registro infantil | Repetição, onomatopeias, frases curtas, perguntas | Participação | Pré-escolar | Pode soar infantilizado para crianças mais velhas (hipótese: a partir de ~8–10 anos, **inferido, não conferido**). Testar compreensão e aceitação com o público; não usar a idade como corte fixo. |
| Gíria e meme | Expressões do momento | Proximidade, atualidade | Redes, público jovem | Envelhece rápido; tradução difícil |
| **Flesch Reading Ease (inglês)** | 206,835 − 1,015 × (palavras/frase) − 84,6 × (sílabas/palavra) | Quanto maior, mais fácil | Comparar textos em inglês | Não mede coerência nem conhecimento prévio |
| **Flesch–Kincaid (série escolar, inglês)** | 0,39 × (palavras/frase) + 11,8 × (sílabas/palavra) − 15,59 | Série escolar dos EUA | Comparar textos em inglês | Não transferível para o português |
| **Flesch adaptado ao português (Martins et al., 1996)** | 248,835 − 1,015 × (palavras/frase) − 84,6 × (sílabas/palavra) — fórmula **conferida** em NILC-Metrix (Leal et al.) | Mesma leitura: maior = mais fácil | Textos em português do Brasil | Faixas de interpretação (ex.: 75–100 "muito fácil") **não conferidas**; outras adaptações existem (ex.: 227 − 1,04 × … − 72 × …, Antunes & Lopes) |
| Métricas de coesão (NILC-Metrix, Coh-Metrix) | Dezenas de métricas: conectivos, ambiguidade, frequência de palavras | Medida mais rica que Flesch | Pesquisa, ajuste fino | Exige ferramenta e texto escrito |

**Limite importante (fonte conferida: NILC-Metrix):** fórmulas como Flesch medem superfície (tamanho de palavra e
frase), não explicam por que um texto é difícil e não devem ser usadas como guia prescritivo. Para texto **falado**,
a velocidade, as pausas e o apoio da imagem mudam muito a compreensão.

### 4.9 Retórica

| Opção | Como reconhecer | Efeito | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|---|
| Regra de três (tricolon) | Três itens em sequência, o 3º mais forte ou absurdo | Completude, ritmo, punchline | Ganchos, discursos, comédia | Usada em toda frase vira tique |
| Contraste / antítese | Grandeza × humilhação; antes × depois | Clareza por oposição | Narrativa, persuasão | Contraste falso ou forçado |
| Número com unidade | "1.000 libras", "11 segundos" | Concretude, credibilidade | Ciência, esportes, dados | Números demais sem régua cansam |
| Comparação tangível (régua) | "o peso de um carro de família" | Torna o número sentível | Público geral, infantil | Régua culturalmente distante (carro americano × carro brasileiro) |
| Analogia / metáfora | "como um martelo numa bigorna" | Explica o abstrato | Explicativos, poético | Analogia imprecisa ensina errado |
| Pergunta retórica | Pergunta sem esperar resposta | Envolve | Ensaios, aulas | Em série, soa enrolação |
| Anáfora / repetição | Mesma abertura em frases seguidas | Ritmo, ênfase | Discursos, finais | Texto informativo denso |
| Retomada (callback) | Retorno de frase do início | Fechamento | Finais, comédia | Retomada sem preparo |
| Frase-soco curta | 2–4 palavras após frases longas | Ênfase, pausa | Narração rápida | Muitas seguidas = staccato cansativo |
| Hipérbole | Exagero declarado | Humor, energia | Comédia, redes | Divulgação científica (pode passar como fato) |
| Especificidade (nomes, lugares, detalhes) | "412 alunos", "a melhor academia de esportes do planeta" | Realidade, mundo construído | Ficção, documentário | Detalhe irrelevante pesa |
| Mostrar × dizer | Texto nomeia emoção ("ele estava triste") × imagem mostra | Dizer economiza; mostrar envolve | Dizer: explicativos; mostrar: ficção | Dizer o que a imagem já mostra (redundância) |
| Prova social / autoridade | "Cientistas descobriram…", citações | Credibilidade | Educação, publicidade | Autoridade vaga sem fonte |
| Chiasmo, aliteração, rima | Jogo sonoro | Memorável | Slogans, títulos | Tradução (quase sempre se perde) |

### 4.10 Humor

| Tipo | Como reconhecer | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|
| Incongruência / absurdo | Elemento que não pertence ("e o seu pescoço") | "E se", animação | Tom solene |
| Ironia / contradição fala × imagem | Narrador diz "tudo sob controle" sobre o caos | Comédia, sátira | Crianças pequenas |
| Exagero (hipérbole) | Escala impossível | Redes, animação | Divulgação científica sem aviso |
| Subestimação (understatement) | Reação mínima a algo enorme ("a barra entorta antes dos seus braços") | Humor seco, britânico | Público que não percebe o tom |
| Autodepreciação | Narrador ri de si | Vlogs, apresentadores | Marcas institucionais |
| Trocadilho / jogo de palavras | Duplo sentido | Títulos, infantil | Tradução, dublagem |
| Pastelão (físico) | Queda, pancada | Animação, infantil | Texto narrado (é visual) |
| Callback / piada recorrente | Volta da mesma piada | Séries, vídeos longos | Vídeo único curto |
| Quebra de expectativa (anticlímax) | Preparação grandiosa, final banal | Esquetes | Clímax real |
| Humor de observação | "Já reparou que…" | Stand-up, vlog | Ficção |
| Meta-humor | O vídeo comenta a si mesmo | Público fiel | Público novo |
| Humor sombrio | Morte, dor, com leveza | Adultos | Infantil; temas reais sensíveis |

### 4.11 Arcos emocionais

Reagan et al. (2016), analisando 1.327 obras de ficção do Projeto Gutenberg por análise de sentimento em janelas
deslizantes, encontraram seis formas básicas (**conferido**): *Rags to riches* (subida), *Riches to rags*/tragédia
(queda), *Man in a hole* (queda → subida), *Icarus* (subida → queda), *Cinderella* (subida → queda → subida) e
*Oedipus* (queda → subida → queda). Por downloads, os mais bem-sucedidos foram *Icarus*, *Oedipus* e dois
*Man in a hole* em sequência (**conferido**); os autores alertam que downloads são um indicador grosseiro de sucesso.
Para vídeo: **não há estudo equivalente conferido** — use as formas como vocabulário, não como meta.

| Arco | Como reconhecer no vídeo | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|
| Subida | Começa mal, termina bem, sem recaída | Inspiracional, infantil | Drama que precisa de tensão |
| Queda | Começa bem, termina mal | Alerta, tragédia, documentário de crise | Entretenimento leve |
| Buraco (queda → subida) | Humilhação, depois vitória | Esportes, superação, "e se" | Se a vitória não é conquistada |
| Ícaro (subida → queda) | Ascensão e castigo | Cautela, true crime | Infantil |
| Cinderela | Subida, queda, subida maior | Narrativa longa | Vídeo curto (não cabe) |
| Édipo | Queda, falsa esperança, queda | Drama adulto | Público que espera final feliz |
| Plano / sem arco | Emoção estável | Tutoriais, ASMR | Narrativa |

### 4.12 Finais e chamadas para ação

| Opção | Como reconhecer | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|
| Final fechado | Todos os laços resolvidos | Filmes, vídeos únicos | Séries que dependem de retorno |
| Final aberto | Pergunta principal fica para o público | Arte, ensaio | Explicativos (frustra) |
| Gancho para o próximo episódio | Nova ameaça no fim | Séries | Vídeo isolado |
| Retomada do início (anel) | Última frase ecoa a primeira | Ensaios, curtas | — |
| Moral explícita | "E a lição é…" | Fábulas, infantil | Público adulto (paternalismo) |
| Revelação final (twist) | Informação que muda tudo | Thriller, comédia | Se não houver pistas plantadas |
| CTA explícito ("inscreva-se", "compre") | Pedido verbal ou na tela | Publicidade, canais | No meio da emoção (quebra) |
| CTA integrado à narrativa | Pedido feito pelo personagem/no mundo da história | Marcas narrativas | Pode soar disfarçado (exigências de identificação publicitária) |
| Sem CTA | Corte para créditos | Arte, documentário | Canais que dependem de conversão |
| Pergunta para comentários | "E você, o que faria?" | Redes | Conteúdo sério |

### 4.13 Títulos e texto na tela

| Opção | Como reconhecer | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|
| Título-pergunta | "E se…?", "Por que…?" | Explicativos, hipotéticos | Quando a resposta é decepcionante |
| Título-número | "10 coisas…", "1.000 libras" | Listas, dados | Narrativas sutis |
| Título-afirmação forte | "Isto mudou tudo" | Opinião, notícias | Sem entrega = isca |
| Cartela de tempo/lugar | "Três semanas antes", "Tóquio, 1964" | Narrativa não linear | Excesso de cartelas |
| Número em cena (diegético) | Placar, etiqueta "1000 LB" no objeto | Integra dado e mundo | Língua estrangeira (precisa ser localizado) |
| Legenda queimada estilo redes | Palavra a palavra, destaque colorido | Vertical, som desligado | Cinema, documentário calmo |
| Cartela de nome (lower third) | Nome e função de quem fala | Documentário, entrevista | Ficção |
| Texto que repete a fala | Mesmas palavras escritas | Reforço, acessibilidade, som desligado | Excesso divide a atenção (efeito de redundância — Mayer, **não conferido**) |
| Texto que complementa a fala | Escrito traz o número, fala traz a emoção | Explicativos | Se competir com a fala no mesmo instante |
| Sem texto | Nada escrito | Cinema, público multilíngue com dublagem | Redes com som desligado |

### 4.14 Legendas — velocidade de leitura e formato (parâmetros por norma, não universais)

| Fonte | Velocidade máxima | Linhas e caracteres | Estado |
|---|---|---|---|
| Netflix, guia de inglês (EUA) | adulto 20 caracteres/s; infantil 17 car./s | 42 car./linha; até 2 linhas | **conferido** |
| Netflix, guia de português do Brasil — legenda de tradução | adulto 17 car./s; infantil 13 car./s | 42 car./linha; até 2 linhas | **conferido** |
| Netflix, guia de português do Brasil — legenda para surdos (SDH) | adulto 20 car./s; infantil 17 car./s | idem | **conferido** |
| BBC / Ofcom | ~160–180 palavras/min (citado como alvo ou como teto, conforme a fonte) | — | **não conferido na fonte primária** (só em fontes secundárias; o site da BBC não abriu nesta sessão) |

Leitura: a mesma plataforma usa velocidades diferentes por **idioma, tipo de legenda e idade do público**. Se a narração cabe ou não na legenda depende de quantos caracteres cada palavra tem, não só das palavras por minuto.
A conta é: caracteres por segundo = (palavras por minuto ÷ 60) × caracteres por palavra (contando o espaço).
Exemplo: 210 palavras/min = 3,5 palavras/s; com palavras de 4 caracteres em média, dá 14 car./s (cabe em 17); com 6,
dá 21 car./s (não cabe). No caso What If (anexo `casos/what-if/estudo-D.md`), a narração tem 212 palavras/min na fala
e cerca de 5,1 caracteres por palavra com o espaço (medido aproximado na transcrição automática do vídeo, não conferida
palavra a palavra), o que dá cerca de 18 car./s: acima dos 17 da legenda de tradução, então ali a legenda precisaria
**condensar** (inferido). Calcule em cada legenda (evento) antes de condensar. O guia PT-BR da Netflix **não diz** se
espaços e pontuação contam como caracteres (conferido em 21/12/2026); confirme a regra de contagem no guia do destino.

### 4.15 Localização e dublagem

| Restrição / opção | O que observar | Onde pesa mais |
|---|---|---|
| Expansão de texto | O português costuma ocupar mais sílabas que o inglês para o mesmo conteúdo (hipótese; proporção **não conferida**). A expansão real depende da tradução e da interpretação: cronometre as duas versões do mesmo trecho | Narração cronometrada; legendas |
| Sincronia labial (dublagem) | Abertura de boca em vogais e bilabiais (p, b, m) em close; duração da fala na tela (isocronia) | Personagens em close; animação tem mais margem |
| Voz em off (voice-over) | Sem boca na tela: só a duração precisa caber | Documentário, "e se" com narrador sem rosto |
| Unidades e números | libras → quilos; milhas → km; quando a régua muda, a frase muda ("um carro de família" pesa diferente) | Ciência, esportes |
| Trocadilhos, rimas, aliteração | Quase sempre se perdem; exigem recriação | Comédia, títulos |
| Referências culturais | Celebridades, esportes, escola local | Humor, comparação tangível |
| Texto em cena | Placas, números, títulos precisam de versão ou legenda | Animação com texto diegético |
| Tratamento (você/tu/o senhor) | Registro do "you" | Português (variações regionais), espanhol |

### 4.16 Formatos de roteiro

| Formato | Como é | Onde costuma funcionar | Limite |
|---|---|---|---|
| Duas colunas (imagem / som-texto, "AV script") | Esquerda: o que se vê; direita: narração, som | Documentário, publicidade, explicativos, vídeos com IA | Pouco espaço para ação detalhada |
| Roteiro de cinema (master scene) | Cabeçalho de cena, ação, personagem, fala | Ficção com diálogo | Narração densa fica pesada |
| Roteiro com tempos (tabela) | Tempo · imagem · texto · som · texto na tela | Vídeos curtos, produção com IA | Engessa a montagem |
| Storyboard com texto | Quadros desenhados + fala sob cada quadro | Animação | Caro de refazer |
| Animatic | Storyboard montado com voz-guia e tempo | Animação, previsualização | Exige voz-guia |
| Escaleta / beat sheet | Lista de batidas, sem texto final | Planejamento | Não prevê duração |
| Roteiro de apresentador (tópicos) | Tópicos + frases-chave, fala livre | Vlogs, ao vivo | Duração imprevisível |
| Roteiro de transcrição (documentário) | Montagem do texto a partir de entrevistas reais (paper edit) | Documentário | Depende do material bruto |

### 4.17 Relação texto ↔ imagem ↔ corte

| Opção | Como reconhecer | Efeito | Onde costuma funcionar | Onde costuma atrapalhar |
|---|---|---|---|---|
| Corte antes da frase (imagem anuncia) | Corte 0,1–0,5 s antes da 1ª palavra | Imagem prepara, palavra confirma | Narração rápida, ação | Se a imagem revela o que a frase guardava |
| Corte junto da palavra-chave | Corte cai na palavra decisiva | Ênfase sincronizada | Publicidade, comédia | Previsível se sempre igual |
| Corte depois da frase (palavra anuncia) | A frase termina e só então muda a imagem | Tempo para absorver | Documentário calmo | Ritmo rápido |
| Corte no meio da palavra | Corte enquanto a palavra soa | Continuidade sonora; esconde o corte | Montagem acelerada, sequências de impacto | Pode dar sensação de picotado |
| Som em L / J (L-cut, J-cut) | A fala do plano A continua sobre B (L) ou a de B começa sobre A (J) | Fluidez | Diálogos, entrevistas | — |
| Imagem ilustra a palavra (literal) | "carro" → imagem de carro | Clareza | Infantil, explicativos | Redundância; vira "slideshow" |
| Imagem complementa | Fala dá número; imagem dá escala/emoção | Informação dobrada | Explicativos de qualidade | Se competir no mesmo instante |
| Contraponto | Imagem contradiz a fala | Ironia, crítica | Comédia, ensaio | Público pequeno |
| Ancoragem e revezamento (Barthes) | Texto fixa o sentido da imagem (ancoragem) ou leva a história adiante (revezamento) | Controle do sentido | Publicidade, quadrinhos | — (**não conferido**) |

Murch (*In the Blink of an Eye*) propõe uma hierarquia para decidir o corte em que emoção e história pesam mais que
continuidade espacial (**não conferido** nesta sessão; percentuais citados de memória: emoção 51%, história 23%, ritmo 10%,
olhar 7%, plano 2D 5%, espaço 3D 4%). Use como lembrete de prioridade, não como fórmula.

---

## 5. Visões divergentes e limites

### Onde autores e práticas discordam
| Tema | Posição A | Posição B | Como este estudo trata |
|---|---|---|---|
| Fórmulas de estrutura | Snyder, Vogler: batidas e etapas ajudam a não errar o ritmo | McKee (*Story*): o roteiro deve partir de princípios, não de fórmulas (**não conferido**); críticos dizem que fórmulas homogenizam | Fórmula = vocabulário para **reconhecer**; não é molde obrigatório |
| Conflito é obrigatório? | Tradição ocidental (três atos, McKee): sem conflito não há história | Kishōtenketsu, fatia de vida, poético: contraste e recontextualização bastam | Registrar qual a referência usa |
| Suspense × surpresa | Hitchcock: informe o público sempre que possível (suspense > surpresa) | Thriller e comédia vivem de surpresa bem plantada; Bordwell observa que a parábola deixa ambíguo o desfecho | Ambas são opções; ver 4.5 |
| "Mostre, não diga" | Regra clássica de ficção | Narração expositiva (Nichols, modo expositivo) diz por definição, e funciona | Depende do modo e do público |
| Velocidade da fala | Ritmo acelerado pode sugerir energia. Retenção exige dados de audiência | Pausas podem favorecer compreensão, público infantil, segunda língua | Medir a referência; testar com o público |
| Índices de legibilidade | Úteis para comparar | NILC-Metrix: medem superfície, não devem ser usados como guia prescritivo | Usar só para comparar versões do mesmo texto |
| Legendas: palavras por min. × caracteres por seg. | BBC/Ofcom em palavras por minuto | Netflix em caracteres por segundo | Usar a unidade da plataforma de destino |
| Arcos emocionais "de sucesso" | Reagan et al.: alguns arcos têm mais downloads | Os próprios autores: download é indicador grosseiro; corpus é ficção literária em inglês, não vídeo | Vocabulário, não meta |
| Retenção em plataformas | Praticantes recomendam ganchos de poucos segundos | Plataformas não publicam regras fixas; variam por formato e público | Marcar como tendência, nunca como norma |

### Limites do que a análise consegue saber
- **A transcrição automática erra.** Números, nomes e pontuação (que define "frase") podem estar errados; tempos por
  palavra têm erro da ordem de décimos de segundo (**inferido** a partir do comportamento do Whisper; não calibrado
  aqui contra marcação manual). Toda conclusão sobre alinhamento corte ↔ palavra abaixo de ~0,2 s é **indeterminada**.
- **Intenção não é observável.** Que o roteirista "quis" criar suspense é sempre **inferido**.
- **Sem dados de retenção** (painel do canal) não se pode afirmar que um gancho funcionou; só que ele existe.
- **O texto falado não é texto escrito.** Índices de legibilidade foram feitos para leitura; na fala, entonação,
  pausa e imagem mudam a dificuldade.
- **Inglês ≠ português.** Palavras por minuto, Flesch e tamanho de frase não se transferem diretamente.
- **Um vídeo só não faz padrão.** O que vale para um canal pode ser estilo daquele canal, não da categoria.

---

## 6. Do problema visível à correção

| Sinal no roteiro ou no vídeo | Ajuste a testar | Como conferir |
|---|---|---|
| O público não sabe do que o vídeo trata após o primeiro bloco | Trazer a premissa/pergunta para mais cedo; cortar contexto anterior | Pare no fim do 1º bloco e peça para alguém dizer a pergunta do vídeo |
| O gancho promete algo que o vídeo não entrega | Reescrever o gancho a partir do clímax real | Liste promessas do gancho e marque onde cada uma é paga |
| A narração muda de pessoa ou tempo verbal sem motivo | Uniformizar ou marcar a mudança (cartela, música, outra voz) | Busca automática por pronomes e verbos por bloco |
| Laço aberto nunca fechado | Pagar ou remover o plantio | Tabela laço → abre em → fecha em |
| Números sem régua ("1.000 libras") que o público não sente | Adicionar comparação tangível da cultura do público | Pergunte "isso é muito ou pouco?" a alguém do público-alvo |
| Narração densa demais para o público | Reduzir palavras por minuto, cortar fatos, criar pausas sobre imagens de respiro | Medir ppm e fração de tempo com fala; teste de compreensão |
| Frases todas do mesmo tamanho | Alternar períodos e frases-soco nas viradas | Lista de tamanhos de frase; desvio-padrão |
| Frases-soco em excesso (staccato) | Agrupar em períodos | Proporção de frases ≤ 4 palavras |
| A fala descreve o que a imagem já mostra | Trocar por informação complementar (número, causa, consequência) | Assista sem som e depois só ouça: o que cada um acrescenta? |
| Corte cai no meio da palavra decisiva e a "engole" | Mover o corte para a pausa antes ou para depois da palavra | Medir corte × tempo da palavra; ouvir 3× |
| Legenda some antes de ser lida | Condensar texto até a velocidade da norma do destino | Calcular caracteres/s por evento |
| Texto na tela compete com a fala | Mostrar o texto na pausa, ou só o número, não a frase | Teste de leitura em tela de celular |
| Piada não funciona na versão traduzida | Recriar a piada com equivalente cultural | Leitura por falante nativo |
| CTA quebra a emoção do clímax | Mover para depois da resolução ou integrar ao mundo da história | Comparar duas versões |
| Final sem pagamento do início | Retomada (callback) do gancho | Ler primeira e última frase juntas |
| Texto gerado por IA "genérico" (adjetivos sem número, "incrível", "surpreendente") | Trocar adjetivos por dados, nomes e ações concretas | Contar adjetivos de intensidade sem número |

---

## 7. Teste em caso real
O método deste estudo é testado em vídeos reais, cada um num anexo de caso em `casos/<video>/estudo-D.md`.
Casos feitos: What If, 1º minuto (`casos/what-if/estudo-D.md`), com script e resultados em `evidencias/D/` (`analise_texto.py`, `metricas_min1.json`, `metricas_video_inteiro.json`, transcrição automática). O vídeo fica fora do git por regra do projeto; para repetir as medições é preciso baixá-lo de novo.

**Conferência do pacote 2.10 do GPT (recebido em 22/12/2026; texto do GPT, números conferidos contra os dados do pacote em `revisoes/2026-12-22-gpt-v2.10/verificacao.md`).** O anexo e a mídia foram recuperados. A nova transcrição do recorte tem 157 palavras pela separação por espaços e 159 entradas com tempo. As entradas do transcritor podem subdividir uma palavra escrita. A mesma janela na transcrição do filme inteiro contém 158 entradas iniciadas antes de 60 s. Registre o tipo de contagem, a janela, o idioma e se o modelo processou o trecho separado ou a obra completa.

Em 47 cortes conferidos, 16 caem estritamente no interior de um intervalo de palavra. Excluir 30 ms de cada extremidade reduz esse total a 15. Com 50 ms o total é 11, com 100 ms é quatro. Uma margem maior também elimina palavras curtas do conjunto elegível. Para comparar com uma distribuição de cortes ao acaso, aplique a mesma margem à duração ocupada e aos cortes. A posição em relação à fala permanece sujeita à escuta e à confirmação dos tempos. Detalhes em `casos/what-if/CONFERENCIA.md`.

## 8. Modelo de entrega para outra IA

### Para análise de referência (texto)
Entregue, nesta ordem:
1. Ficha: título, duração analisada, idioma, fonte da transcrição (automática? modelo?), narrador, pessoa, tempo verbal.
2. Mapa de blocos:

| Bloco e intervalo | Função | Estrutura (4.1) | Conhecimento do público (4.5) | Laços abre/fecha (4.6) | Recursos retóricos (4.9) | Evidência |
|---|---|---|---|---|---|---|
| [ID, entrada → saída] | [gancho, premissa, virada…] | [nome] | [sabe antes/junto/depois] | [abre L1 / fecha L1] | [lista de três, número + régua…] | [observado/medido/inferido] |

3. Métricas (com método): ppm janela, ppm fala, frases (média/mediana/mín/máx), frases-soco, pausas, números/min,
   legibilidade (índice da língua certa), cortes dentro de palavra × linha de base, defasagem corte → frase.
4. O que transferir e o que não transferir (por quê).

### Para criação de roteiro
| Tempo | Imagem (o que se vê) | Texto falado | Texto na tela | Som | Função do bloco | Corte em relação à frase |
|---|---|---|---|---|---|---|
| [entrada → saída] | [ação, plano] | [frase exata] | [texto exato, duração] | [música/efeito/pausa] | [gancho, virada…] | [antes/junto/depois, em s] |

Junto, entregue: perfil do público (Bíblia, seção 2), estrutura escolhida e alternativa descartada, pessoa/tempo,
lista de laços com onde fecham, faixas de ritmo derivadas das referências, e as versões necessárias (legenda,
outra língua, som desligado).

---

## 9. Checklist final

- [ ] O perfil (público, idade, idioma, plataforma, duração, tom) está preenchido antes das escolhas de texto.
- [ ] A pergunta do vídeo fica clara no primeiro bloco (anotar o segundo).
- [ ] Estrutura dominante nomeada; alternativa considerada registrada.
- [ ] Gancho classificado; toda promessa do gancho é paga (com tempo).
- [ ] Pessoa e tempo verbal consistentes, ou mudança marcada e motivada.
- [ ] Para cada virada: o público sabe antes, junto ou depois? Está de acordo com o efeito pretendido?
- [ ] Todo laço aberto tem fechamento (ou é deliberadamente deixado para o próximo episódio).
- [ ] Ritmo medido (ppm janela e fala, frases, pausas) e comparado às referências **do projeto**, mesma língua e método.
- [ ] Números têm unidade e, quando grandes, régua tangível da cultura do público.
- [ ] Fala e imagem se complementam (teste sem som / só som).
- [ ] Posição dos cortes em relação às frases decidida (e conferida contra a linha de base, se for análise).
- [ ] Texto na tela legível no tamanho de tela do público; legendas dentro da velocidade da norma de destino.
- [ ] Versões de outra língua revisadas por falante (unidades, piadas, texto em cena, duração).
- [ ] Final e CTA coerentes com o tom; o clímax não é interrompido.
- [ ] Cada achado de análise tem rótulo e intervalo de tempo.

---

## 10. Lacunas abertas e próximos passos

1. **Calibrar os tempos por palavra** da transcrição contra uma marcação manual (10–20 palavras) para saber o erro real;
   até lá, alinhamentos abaixo de ~0,2 s ficam indeterminados.
2. **Conferir fontes primárias** marcadas "não conferido": BBC Subtitle Guidelines (site bloqueado nesta sessão),
   faixas do Flesch para português, Murch, McKee, Snyder, Vogler, Mayer, Barthes, Loewenstein.
3. **Medir mais referências** (ao menos 3 de gêneros diferentes) com `evidencias/D/analise_texto.py` (e `ferramentas/ritmo_texto.py` como complemento, depois de calibrado) e conferência linguística para obter faixas por contexto em vez de
   uma única medição.
4. **Faixas em português**: medir narrações brasileiras de referência (ppm, sílabas/s, frases) — hoje só há o inglês.
5. **Ler o texto na tela** com conferência humana (o OCR falhou nos quadros ilustrados — `camadas-de-analise.md`).
6. **Dados de retenção**: se o usuário tiver acesso a painéis, cruzar ganchos e laços com quedas de audiência.
7. **Integrar à Bíblia**: decidir com o usuário se este estudo vira "Estudo integral D" dentro da Bíblia (a 1.1 também
   aguarda aprovação) e se `padrao/texto-e-tom.md` (estilo de uma referência) passa a citar estas opções.

---

## 11. Fontes

Data de acesso de todas as fontes conferidas: **21/12/2026**.

### Conferidas nesta sessão
| Fonte | O que foi conferido |
|---|---|
| Netflix Partner Help Center, *English (USA) Timed Text Style Guide* — https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977 | 20 car./s adulto, 17 infantil; 42 car./linha; 2 linhas |
| Netflix Partner Help Center, *Brazilian Portuguese Timed Text Style Guide* — https://partnerhelp.netflixstudios.com/hc/en-us/articles/215600497 | 17 car./s adulto e 13 infantil (tradução); 20/17 (SDH); 42 car.; 2 linhas |
| Reagan, A. J.; Mitchell, L.; Kiley, D.; Danforth, C. M.; Dodds, P. S. (2016). *The emotional arcs of stories are dominated by six basic shapes*. EPJ Data Science 5:31. arXiv:1606.07772 (PDF em cdanfort.w3.uvm.edu) | 1.327 livros; seis arcos e nomes; arcos com mais downloads; ressalva sobre downloads |
| Leal, S. E. et al. *NILC-Metrix: assessing the complexity of written and spoken language in Brazilian Portuguese*. arXiv:2201.03445 | Fórmula do Flesch adaptado (248,835 − 1,015 × … − 84,6 × …); referência a Martins et al. (1996); crítica ao uso prescritivo de fórmulas |
| Yuan, J.; Liberman, M.; Cieri, C. (2006). *Towards an integrated understanding of speaking rate in conversation*. Interspeech — LDC (ldc.upenn.edu) e Language Log | ~196 ppm médio em Switchboard; números variam com o método de tratar pausas (**conferido via resumo de busca, PDF não lido por inteiro**) |
| NPR (23/06/2026), entrevista com Kenn Adams sobre a *Story Spine* | Frases da espinha; origem no improviso; ligação com a Pixar via Rebecca Stockley (relato de Adams) |
| Bordwell, D. *Hitchcock, Lessing, and the bomb under the table* (blog, 2013) e reproduções do trecho de *Hitchcock/Truffaut* | Parábola da bomba; ressalva de Bordwell sobre ambiguidade; números exatos (15 s / 15 min ou 5 min) variam por versão — **texto do livro não conferido** |
| Wikipedia, *Documentary mode* (fonte secundária sobre Nichols) | Os seis modos e o fato de se misturarem — **livro de Nichols não conferido** |

### Não conferidas (vêm de memória ou de fonte secundária)
- Field, S. *Screenplay* (paradigma de três atos). McKee, R. *Story* (1997). Snyder, B. *Save the Cat!* (2005, 15 batidas).
  Campbell, J. *O herói de mil faces* (1949); Vogler, C. *A jornada do escritor* (12 etapas). Freytag, G. (1863).
- Nichols, B. *Introduction to Documentary* (2001; edições posteriores).
- Truffaut, F. *Hitchcock/Truffaut* (1966/67), trecho da bomba — texto exato.
- Murch, W. *In the Blink of an Eye* (2ª ed. 2001) — "regra dos seis" e percentuais.
- Loewenstein, G. (1994). *The psychology of curiosity: a review and reinterpretation*. Psychological Bulletin 116(1).
- Mayer, R. E. *Multimedia Learning* — princípios de redundância, coerência e sinalização.
- Barthes, R. (1964). *Rhétorique de l'image* — ancoragem e revezamento.
- Kishōtenketsu (origem na poesia chinesa clássica e uso na narrativa japonesa).
- Sequência motivada de Monroe (1935); AIDA; PAS (prática publicitária).
- BBC Subtitle Guidelines / Ofcom — 160–180 palavras/min (só fontes secundárias: Clevercast, BBC R&D espelhado, IBC).
- Faixas de interpretação do Flesch em português (75–100 muito fácil etc.); Martins, T. B. F.; Ghiraldelo, C. M.;
  Nunes, M. G. V.; Oliveira Jr., O. N. (1996). *Readability formulas applied to textbooks in Brazilian Portuguese* —
  texto original.
- ~150–160 ppm para audiolivros em inglês; expansão de texto inglês → português.
- Chaume, F. — tipos de sincronia na dublagem (isocronia, sincronia labial, cinésica).
- World Athletics, regra de largada falsa (tempo de reação < 0,100 s) — usada só como contexto no teste.

---

## 12. Autoavaliação histórica — padrão de sete itens (`padrao-de-estudo-v1.md`)

> Avaliação pelo padrão v2.0 pendente (padrão aprovado em 21/12/2026; esta autoavaliação ainda usa o de sete itens).

| # | Item do padrão | Situação | Onde / o que falta |
|---|---|---|---|
| 1 | Escopo declarado | cumprido | Seção 1, com tabela "fora do escopo" e motivo |
| 2 | Fontes primárias citadas e datadas | parcial | Seção 11 separa conferido × não conferido, com data de acesso. Faltam primárias de livros (McKee, Field, Snyder, Nichols, Murch, Truffaut) e da BBC (site bloqueado); Yuan et al. só via resumo |
| 3 | Taxonomia completa, sem "ideal" | cumprido (com ressalva) | Seção 4: 17 tabelas com reconhecer / efeito / funciona / atrapalha. Ressalva: "completa" é meta; humor, localização e formatos podem crescer com mais referências |
| 4 | Visões divergentes e limites | cumprido | Seção 5 (9 divergências + limites da análise) |
| 5 | Método passo a passo | cumprido | Seção 2 (13 passos de análise, 11 de criação) + script reprodutível |
| 6 | Teste em caso real | cumprido, aguardando aprovação | Seção 7: 1º minuto com planos conferidos + vídeo inteiro por transcrição automática; rótulos e tempos; ressalva: erro de tempo por palavra não calibrado |
| 7 | Fecho prático | cumprido | Seção 6 (problema → correção → conferir), seção 9 (checklist), seção 10 (lacunas) |


## 13. Do texto ao tempo verificável (proposto)

**Preparar a transcrição.** Declare o idioma, quantos falantes há e qual unidade será contada (palavras, sílabas ou
caracteres). Revise à mão nomes, numerais, palavras compostas e hesitações ("é…", "hã"), porque a transcrição automática
erra justamente aí. Guarde separados o **texto escrito** e o **que foi de fato falado**: o numeral "2026" é um item
escrito, mas falado vira "dois mil e vinte e seis" (seis palavras) ou, em inglês, "twenty twenty-six" (duas ou três,
conforme a grafia). Conte o que foi falado para medir ritmo, e o escrito para medir legenda.

**Contar numa janela de tempo.** Numa janela que começa em *a* e termina antes de *b*, conte as palavras que **começam**
dentro dela (uma palavra que começou antes de *a* não entra, mesmo que termine dentro). Para o tempo com fala, corte
primeiro cada intervalo de palavra nos limites da janela e só depois junte os que se sobrepõem. A duração das palavras
alinhadas é uma aproximação do tempo em que há voz: respirações e sons prolongados precisam ser conferidos ouvindo. Se
não há fala nenhuma na janela, a taxa "palavras por minuto de fala" não existe (não é zero).

**Alternativas de texto e como verificá-las.** As colunas de público são tendências, não regras.

| Alternativa | Onde costuma funcionar (tendência) | Como extrair | Como reproduzir | Como verificar |
|---|---|---|---|---|
| Narração expositiva | público que precisa entender dados (divulgação, explicativos) | identificar frase, dado, unidade e a primeira imagem que mostra o dado | o roteiro distribui a informação; a edição ajusta as pausas ao gráfico | pedir a alguém que explique o dado sem pistas |
| Diálogo sobreposto | comédia ou conflito, quando a disputa pela fala faz parte da cena | anotar os intervalos de cada falante e o tempo total com fala (sobreposição conta uma vez) | gravar cada voz em pista separada e marcar qual fala conduz | comparar o que se ouve, a transcrição e a legenda de cada falante |
| Narrativa sem fala | ensaio visual, gag física, contemplação | marcar mudanças de situação, ritmo e o que o público precisa deduzir | montar pela ação, pelo som ou por contraste | pedir a alguém que reconte a ordem dos fatos ou a leitura pretendida, sem exigir um gancho |
| Legenda traduzida ou para surdos (SDH) | outros idiomas e necessidades de acesso | calcular caracteres por segundo em cada legenda, marcar quebras de linha, sons e falantes | ajustar duração, divisão ou texto mantendo o sentido | rever em velocidade normal e sem som; usar o guia certo para cada modalidade (Netflix PT-BR: tradução 17 car./s adulto e 13 infantil; SDH 20 adulto e 17 infantil) |

**Ferramenta complementar `ferramentas/ritmo_texto.py` — AINDA NÃO CALIBRADA.** Pela regra 3 do projeto, não deve ser
usada como medida até passar por `ferramentas/teste_calibracao.py` com respostas conhecidas. Ela **complementa** o script
do caso (`evidencias/D/analise_texto.py`) e não o substitui. Funções:
- `medir(inicio, fim, intervalos)`: recebe um par (início, fim) em segundos para cada palavra revisada e devolve número
  de palavras, palavras por minuto na janela, fração do tempo com fala (sobreposições contadas uma vez), palavras por
  minuto de fala e as pausas entre trechos de fala (quantas passam de 0,3 s e de 1 s). Conferências feitas em 21/12/2026
  (ainda não incluídas na calibração oficial): palavras em [0,2) e [1,3) numa janela de 4 s cobrem 75% do tempo; sem
  fala, a taxa de fala volta vazia. Limites: o silêncio antes da primeira palavra e depois da última **não** conta como
  pausa; palavras que só se encostam são juntadas num mesmo trecho.
- `cps(texto, duração)`: caracteres por segundo de uma legenda. Conta letras, espaços e pontuação, remove as quebras de
  linha (sem contá-las) e supõe texto sem marcação (sem tags de itálico, por exemplo). Exemplo: "abc" em 1 s = 3 car./s.
  Essa é uma convenção local: o guia PT-BR da Netflix não diz se espaço conta; ajuste se o destino contar diferente.

Outros cuidados: quando a hora exata de um corte ou de uma palavra é incerta, refaça a contagem "corte dentro de palavra"
deslocando os limites pelo erro medido do alinhamento e veja se o resultado muda. Não use o índice Flesch calculado sobre
transcrição automática como medida de compreensão da fala. Registre como a pontuação e as sílabas foram contadas.

Fontes: [guia PT-BR da Netflix](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215600497-Portuguese-Brazil-Timed-Text-Style-Guide)
(**conferido** em 21/12/2026: 17/13 e 20/17 car./s, 42 car./linha, até 2 linhas; não diz se espaço conta);
[tempos por palavra no faster-whisper](https://github.com/SYSTRAN/faster-whisper) e
[W3C, legendas](https://www.w3.org/WAI/media/av/captions/): **não conferidos** nesta verificação. As alternativas da
tabela e os controles são **propostos** em 21/12/2026.
