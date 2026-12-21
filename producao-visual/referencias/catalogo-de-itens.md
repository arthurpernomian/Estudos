# Catálogo de itens da desmontagem

_Este catálogo é a lista de MEDIÇÃO da Bíblia de produção audiovisual: cada item aponta para o fundamento que mede (coluna Bíblia). Não é um documento paralelo; o critério de análise está na Bíblia._

_Gerado de `producao-visual/modelos/checklist.yaml` por `ferramentas/verificar_ficha.py --catalogo`. Não edite à mão: edite o YAML e gere de novo._

Legenda: **🤖 auto** = o script mede e preenche · **🤖+👁 semi** = o script dá os dados, uma pessoa confere e interpreta · **👁 manual** = olho e ouvido.

## 0. Contexto e dados técnicos

| id | item | o que observar | como extrair | Bíblia |
|---|---|---|---|---|
| CTX.01 | Origem | Link, autor/canal, data de publicação, plataforma. | 👁 manual | §5 acervo; §2 referências |
| CTX.02 | Gênero e objetivo | Anúncio, tutorial, videoclipe, vlog, documentário, trend... O que o vídeo quer que o público faça ou sinta. | 👁 manual | §2 gênero e tom; §2 objetivo |
| CTX.03 | Público presumido | Para quem foi feito (idade, nicho, nível de conhecimento). | 👁 manual | §2 público |
| CTX.04 | Duração total | Em segundos. | 🤖 auto — ffprobe | A30; B20 |
| CTX.05 | Resolução e proporção | Largura x altura e proporção (9:16, 16:9, 1:1, 4:5). | 🤖 auto — ffprobe | A30 |
| CTX.06 | Taxa de quadros | fps; se é variável (VFR, típico de celular). | 🤖 auto — ffprobe | A24; A30 |
| CTX.07 | Codec, bitrate e container | Indica qualidade e quantas vezes foi recomprimido. | 🤖 auto — ffprobe | A30 |
| CTX.08 | Formato do áudio | Canais (mono/estéreo), taxa de amostragem, codec. | 🤖 auto — ffprobe | B13; B20 |
| CTX.09 | Metadados e faixas extras | Legendas embutidas, capítulos, software/aparelho de origem, data de criação. | 🤖 auto — ffprobe | A30 |
| CTX.10 | Área útil da imagem | Tarjas pretas (letterbox/pillarbox) e a área realmente usada. | 🤖 auto — ffmpeg cropdetect | A30 |
| CTX.11 | Zonas seguras da plataforma | Onde a interface (botões, legenda do post) cobre a imagem e se o vídeo respeita isso. | 👁 manual | §2 formato e plataforma; A29 |
| CTX.12 | Intenção em uma frase | Resultado da 1ª passada: o que o vídeo faz com quem assiste. | 👁 manual | A01; §2 objetivo |
| CTX.13 | Emoção dominante | O que se sente ao fim (curiosidade, riso, desejo, urgência, calma...). | 👁 manual | §2 objetivo e intenção emocional |

## 1. Conteúdo e narrativa

| id | item | o que observar | como extrair | Bíblia |
|---|---|---|---|---|
| CON.01 | Transcrição com tempos | Tudo o que é falado, com início/fim de cada frase e palavra. | 🤖+👁 semi — faster-whisper (conferir nomes, gírias e termos técnicos) | D |
| CON.02 | Mensagem central | A tese ou ideia que sobra se tudo o mais for removido. | 👁 manual | D |
| CON.03 | Estrutura em blocos | Blocos com tempo de início/fim e função: gancho, contexto, desenvolvimento, virada, clímax, fechamento, CTA. | 👁 manual | D; §2 curva de cada cena |
| CON.04 | Gancho (0-3 s) | O que promete, que pergunta abre, que tensão cria. Por que alguém não arrasta. | 👁 manual | D; A03 |
| CON.05 | Curva de tensão | Onde sobe, onde descansa, onde resolve. Loops abertos e quando fecham. | 👁 manual | D; A03 |
| CON.06 | Ponto de vista e narrador | 1ª ou 3ª pessoa, voz off, fala para a câmera, entrevista, diálogo, sem fala. | 👁 manual | D; A02 |
| CON.07 | Pessoas e papéis | Quem aparece e que função tem (especialista, cliente, personagem, figurante). | 👁 manual | A04; A05 |
| CON.08 | Argumentos e provas | Fatos, dados, demonstrações, depoimentos, antes/depois; em que ordem aparecem. | 👁 manual | D |
| CON.09 | Linguagem e tom | Formal/informal, vocabulário, bordões, perguntas retóricas, repetições, gatilhos. | 👁 manual | D |
| CON.10 | Densidade de fala | Palavras por minuto e % do tempo com fala. | 🤖+👁 semi — a partir da transcrição | D; B03 |
| CON.11 | Chamada para ação | Qual é, em que momento, por qual canal (fala, texto, gesto). | 👁 manual | D |
| CON.12 | Texto na tela (conteúdo) | Tudo o que está escrito; se repete a fala, resume ou acrescenta. | 🤖+👁 semi — OCR tesseract nos quadros-chave (conferir) | A29; D |
| CON.13 | Referências e intertexto | Memes, trends, citações, paródias, referências culturais. | 👁 manual | D |
| CON.14 | Surpresa e humor | Reviravoltas, quebra de expectativa, piadas, onde ficam. | 👁 manual | D |
| CON.15 | Final e loop | Como termina; se o fim emenda no começo para gerar replay. | 👁 manual | D |
| CON.16 | Subtexto | O que é mostrado e não dito; valores, status, identidade transmitidos. | 👁 manual | D; A19 |

## 2. Áudio

| id | item | o que observar | como extrair | Bíblia |
|---|---|---|---|---|
| AUD.01 | Inventário de fontes sonoras | Voz, música, efeitos, ambiente, foley, silêncio; quando cada um entra e sai. | 👁 manual | B08; B19 |
| AUD.02 | Voz: quem e como soa | Timbre, grave/agudo, idade aparente, sotaque, energia; voz real, dublada ou sintética. | 👁 manual | B03 |
| AUD.03 | Voz: ritmo e entonação | Velocidade, pausas, ênfases, subidas e descidas de tom. | 🤖+👁 semi — transcrição + detecção de silêncio | B03; B02 |
| AUD.04 | Voz: captação e tratamento | Lapela, microfone de estúdio, câmera, eco de sala; compressão, EQ, de-esser, reverb. | 👁 manual | B02; B15; §4 processos |
| AUD.05 | Música: identidade | Gênero, instrumentos, clima; nome da faixa se for conhecida (Shazam). | 👁 manual | B09 |
| AUD.06 | Música: BPM e batidas | Andamento e posição das batidas. | 🤖+👁 semi — librosa beat_track (conferir; erra o dobro/metade) | B09 |
| AUD.07 | Música: estrutura e energia | Intro, crescimento, drop, refrão, quebra; curva de energia. | 🤖+👁 semi — curva RMS + ouvido | B09; B11 |
| AUD.08 | Música: tonalidade | Tom e modo (maior/menor). | 🤖+👁 semi — librosa chroma + perfil Krumhansl (estimativa) | B09 |
| AUD.09 | Música: origem e licença | Biblioteca, áudio em alta da plataforma, trilha original, licenciada. | 👁 manual | B09; F |
| AUD.10 | Efeitos sonoros | Lista com tempo: whoosh, riser, impacto, pop, clique, notificação, risada... | 🤖+👁 semi — onsets librosa como candidatos + ouvido | B07; vocabulário de 18 efeitos |
| AUD.11 | Ambiente e foley | Som de fundo, room tone, ruídos de ação (passos, objetos). | 👁 manual | B04; B05; B06 |
| AUD.12 | Silêncios | Onde o som some e por quanto tempo. | 🤖 auto — ffmpeg silencedetect | B12 |
| AUD.13 | Loudness | Volume integrado (LUFS), faixa dinâmica (LRA), pico real (dBTP). | 🤖 auto — ffmpeg ebur128 | B20; B11 |
| AUD.14 | Mixagem voz x música | Quem domina; se a música abaixa quando a voz entra (ducking). | 🤖+👁 semi — curva RMS + ouvido | B19; §4 ducking |
| AUD.15 | Espacialização | Mono/estéreo real, abertura, panorâmica. | 🤖 auto — correlação entre canais | B13 |
| AUD.16 | Espectro | Graves, médios, agudos; som cheio, fino, abafado, brilhante. | 🤖+👁 semi — espectrograma + ouvido | B17 |
| AUD.17 | Clima sonoro x emoção | Como o som sustenta (ou contradiz) a emoção pretendida. | 👁 manual | B01; B09 |

## 3. Visual (imagem)

| id | item | o que observar | como extrair | Bíblia |
|---|---|---|---|---|
| VIS.01 | Tamanho dos planos | Por plano: grande geral, geral, médio, americano, close, primeiríssimo, detalhe. | 👁 manual — quadros-chave | A09 |
| VIS.02 | Ângulo de câmera | Altura do olho, plongée, contra-plongée, zenital, holandês, POV. | 👁 manual — quadros-chave | A10 |
| VIS.03 | Composição | Terços, centro, simetria, linhas, espaço negativo, onde o sujeito fica no quadro vertical, profundidade. | 👁 manual — quadros-chave | A08; A07 |
| VIS.04 | Movimento de câmera | Fixa, pan, tilt, travelling, dolly, handheld, gimbal, drone, zoom; quanto se mexe. | 🤖+👁 semi — fluxo óptico por plano + olho | A14 |
| VIS.05 | Movimento no quadro | Como o sujeito e os objetos se movem; direção do movimento entre planos. | 👁 manual | A04; A22 |
| VIS.06 | Lente e profundidade de campo | Grande-angular/tele, distorção, fundo desfocado, bokeh. | 👁 manual — quadros-chave | A11; A13 |
| VIS.07 | Foco | Troca de foco (rack focus), foco perdido proposital, desfoque de transição. | 👁 manual | A13 |
| VIS.08 | Iluminação | Clave alta/baixa, direção e dureza da luz, contraluz, luzes práticas no cenário, luz natural. | 👁 manual — quadros-chave | A16; A17 |
| VIS.09 | Exposição e contraste | Brilho médio e contraste por plano e ao longo do vídeo. | 🤖 auto — OpenCV | A17 |
| VIS.10 | Paleta de cores | Cores dominantes por plano e do vídeo inteiro. | 🤖 auto — k-means sobre os quadros-chave | A18 |
| VIS.11 | Tratamento de cor | Quente/frio, saturação, look (filme, teal & orange, dessaturado), consistência entre planos. | 🤖+👁 semi — saturação/matiz medidos + olho | A28; A18 |
| VIS.12 | Textura da imagem | Grão, nitidez, ruído, compressão; cara de celular, câmera ou cinema. | 👁 manual | A21; A28; C |
| VIS.13 | Velocidade | Câmera lenta, acelerado, timelapse, speed ramp, reverso. | 👁 manual | A24 |
| VIS.14 | Direção de arte | Locação/cenário, objetos, figurino, maquiagem, cores dos objetos em cena. | 👁 manual | A19 |
| VIS.15 | Pessoas em cena | Expressão, gestos, olhar para a câmera, postura, atuação natural ou encenada. | 👁 manual | A05; A20 |
| VIS.16 | Tipografia e texto animado | Fonte, peso, tamanho, cor, contorno/sombra, caixa de fundo, posição, animação de entrada/saída. | 🤖+👁 semi — OCR mostra onde há texto; estilo é manual | A29 |
| VIS.17 | Legendas | Estilo (frase, palavra a palavra, karaokê), destaque de palavra, posição. | 👁 manual | A29; D |
| VIS.18 | Grafismos | Ícones, setas, emojis, stickers, molduras, barras de progresso, telas de interface. | 👁 manual | A29 |
| VIS.19 | Efeitos visuais | Zoom digital (punch-in), tremor, glitch, chroma key, máscaras, tracking, composições, partículas. | 👁 manual | A27; C |
| VIS.20 | Marca | Logo, cores de marca, assinatura visual recorrente. | 👁 manual | E |

## 4. Montagem (edição)

| id | item | o que observar | como extrair | Bíblia |
|---|---|---|---|---|
| MON.01 | Lista de cortes | Tempo de cada corte. | 🤖+👁 semi — detecção de cena ffmpeg (conferir na folha de contato: falsos e perdidos) | A25 |
| MON.02 | Estatística dos planos | Número de planos; duração média, mediana, mínima e máxima. | 🤖+👁 semi — derivado de MON.01 | A25 |
| MON.03 | Curva de ritmo | Duração dos planos ao longo do tempo: onde acelera e onde respira. | 🤖+👁 semi — gráfico da linha do tempo | A25 |
| MON.04 | Tipos de corte | Seco, jump cut, match cut, corte na ação, J-cut/L-cut, inserto, contraplano. | 👁 manual | A25; §3 montagem |
| MON.05 | Transições | Fusão, fade para preto/branco, whip pan, zoom, wipe, máscara, glitch. | 🤖+👁 semi — blackdetect acha fades para preto; o resto é olho | A26; §3 montagem |
| MON.06 | Continuidade | Eixo, direção de olhar e de movimento, raccord de luz e objetos; quebras propositais. | 👁 manual | A26; A15 |
| MON.07 | Organização do tempo | Linear, flashback, montagem paralela, sequência de montagem (montage), tempo real. | 👁 manual | A26; D |
| MON.08 | Planos repetidos | Reaproveitamento do mesmo plano ou de planos quase iguais. | 🤖+👁 semi — hash perceptual dos quadros-chave | A25 |
| MON.09 | Congelamentos | Freeze frame, imagem estática, foto. | 🤖+👁 semi — ffmpeg freezedetect | A24 |
| MON.10 | A-roll x B-roll | Proporção entre a imagem principal (quem fala) e as imagens de cobertura. | 👁 manual | A06 |
| MON.11 | Primeiro corte | Quanto tempo até o primeiro corte. | 🤖+👁 semi — derivado de MON.01 | A25; D |
| MON.12 | Fechamento da edição | Corte seco, fade, tela final, loop. | 👁 manual | A26 |
| MON.13 | Ferramenta e estilo provável | Template de app, editor profissional, motion design; o que denuncia isso. | 👁 manual | C |

## 5. Encaixe (correlações entre camadas)

| id | item | o que observar | como extrair | Bíblia |
|---|---|---|---|---|
| ENC.01 | Corte x batida | Quantos cortes caem na batida, comparado ao acaso. _(cruza: MON.01, AUD.06)_ | 🤖+👁 semi — cálculo automático | A29; B09 |
| ENC.02 | Corte x fala | Corta no fim da frase, na pausa, no meio da palavra (jump cut)? _(cruza: MON.01, CON.01, AUD.12)_ | 🤖+👁 semi — cálculo automático | A25; B02 |
| ENC.03 | Texto x fala | O texto aparece junto com a palavra? Antes? Repete ou complementa? _(cruza: VIS.16, CON.01, CON.12)_ | 👁 manual | A29; D |
| ENC.04 | Efeito sonoro x evento visual | Whoosh na transição, pop no texto, impacto no corte. _(cruza: AUD.10, MON.05, VIS.18)_ | 👁 manual | B07; A29 |
| ENC.05 | Energia sonora x ritmo de corte | Nos trechos mais intensos os planos ficam mais curtos? _(cruza: AUD.07, MON.03)_ | 🤖+👁 semi — correlação automática | B11; A25 |
| ENC.06 | Cor e luz x narrativa | A cor ou a luz muda nas viradas da história? _(cruza: VIS.10, VIS.11, CON.03)_ | 👁 manual | A18 |
| ENC.07 | Música x estrutura | Drop, entrada ou corte da música coincidem com as viradas? _(cruza: AUD.07, CON.03)_ | 👁 manual | B09; B10 |
| ENC.08 | Movimento x ritmo | Movimentos de câmera ou do sujeito acompanham o andamento? _(cruza: VIS.04, AUD.06)_ | 👁 manual | A14; A23 |
| ENC.09 | Imagem x fala | A imagem é redundante (mostra o que é dito), complementar ou contraditória? _(cruza: CON.01, VIS.01)_ | 👁 manual | A29; D |
| ENC.10 | Anatomia do gancho | O que som, imagem, texto e fala fazem juntos nos primeiros 3 s. _(cruza: CON.04, AUD.01, VIS.16)_ | 👁 manual | D; A03 |
| ENC.11 | Silêncio x imagem | O que a imagem faz quando o som some (pausa dramática, respiro). _(cruza: AUD.12)_ | 👁 manual | B12 |
| ENC.12 | Assinatura | Os 3 a 5 elementos que carregam o efeito do vídeo; prioridade da recriação. _(cruza: CTX.12, CON.03, AUD.01, VIS.01, MON.03)_ | 👁 manual | E |

## 6. Verificação final

| id | item | o que observar | como extrair | Bíblia |
|---|---|---|---|---|
| VER.01 | Conferência das detecções | Cortes, batidas e OCR conferidos na folha de contato e no ouvido; erros anotados. _(cruza: MON.01, AUD.06, CON.12)_ | 👁 manual | E |
| VER.02 | Segunda passada com a ficha | Rever o vídeo inteiro lendo a ficha; anotar o que faltou ou está errado. | 👁 manual | E; checklists A §7 e B §7 |
| VER.03 | Teste de reconstrução | Só com a ficha, dá para descrever o vídeo plano a plano sem assistir? Se não, falta informação. | 👁 manual | E |

Total: 94 itens — 12 automáticos, 23 semiautomáticos, 59 manuais.
