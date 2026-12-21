# Catálogo de itens da desmontagem

_Gerado de `producao-visual/modelos/checklist.yaml` por `ferramentas/verificar_ficha.py --catalogo`. Não edite à mão: edite o YAML e gere de novo._

Legenda: **🤖 auto** = o script mede e preenche · **🤖+👁 semi** = o script dá os dados, uma pessoa confere e interpreta · **👁 manual** = olho e ouvido.

## 0. Contexto e dados técnicos

| id | item | o que observar | como extrair |
|---|---|---|---|
| CTX.01 | Origem | Link, autor/canal, data de publicação, plataforma. | 👁 manual |
| CTX.02 | Gênero e objetivo | Anúncio, tutorial, videoclipe, vlog, documentário, trend... O que o vídeo quer que o público faça ou sinta. | 👁 manual |
| CTX.03 | Público presumido | Para quem foi feito (idade, nicho, nível de conhecimento). | 👁 manual |
| CTX.04 | Duração total | Em segundos. | 🤖 auto — ffprobe |
| CTX.05 | Resolução e proporção | Largura x altura e proporção (9:16, 16:9, 1:1, 4:5). | 🤖 auto — ffprobe |
| CTX.06 | Taxa de quadros | fps; se é variável (VFR, típico de celular). | 🤖 auto — ffprobe |
| CTX.07 | Codec, bitrate e container | Indica qualidade e quantas vezes foi recomprimido. | 🤖 auto — ffprobe |
| CTX.08 | Formato do áudio | Canais (mono/estéreo), taxa de amostragem, codec. | 🤖 auto — ffprobe |
| CTX.09 | Metadados e faixas extras | Legendas embutidas, capítulos, software/aparelho de origem, data de criação. | 🤖 auto — ffprobe |
| CTX.10 | Área útil da imagem | Tarjas pretas (letterbox/pillarbox) e a área realmente usada. | 🤖 auto — ffmpeg cropdetect |
| CTX.11 | Zonas seguras da plataforma | Onde a interface (botões, legenda do post) cobre a imagem e se o vídeo respeita isso. | 👁 manual |
| CTX.12 | Intenção em uma frase | Resultado da 1ª passada: o que o vídeo faz com quem assiste. | 👁 manual |
| CTX.13 | Emoção dominante | O que se sente ao fim (curiosidade, riso, desejo, urgência, calma...). | 👁 manual |

## 1. Conteúdo e narrativa

| id | item | o que observar | como extrair |
|---|---|---|---|
| CON.01 | Transcrição com tempos | Tudo o que é falado, com início/fim de cada frase e palavra. | 🤖+👁 semi — faster-whisper (conferir nomes, gírias e termos técnicos) |
| CON.02 | Mensagem central | A tese ou ideia que sobra se tudo o mais for removido. | 👁 manual |
| CON.03 | Estrutura em blocos | Blocos com tempo de início/fim e função: gancho, contexto, desenvolvimento, virada, clímax, fechamento, CTA. | 👁 manual |
| CON.04 | Gancho (0-3 s) | O que promete, que pergunta abre, que tensão cria. Por que alguém não arrasta. | 👁 manual |
| CON.05 | Curva de tensão | Onde sobe, onde descansa, onde resolve. Loops abertos e quando fecham. | 👁 manual |
| CON.06 | Ponto de vista e narrador | 1ª ou 3ª pessoa, voz off, fala para a câmera, entrevista, diálogo, sem fala. | 👁 manual |
| CON.07 | Pessoas e papéis | Quem aparece e que função tem (especialista, cliente, personagem, figurante). | 👁 manual |
| CON.08 | Argumentos e provas | Fatos, dados, demonstrações, depoimentos, antes/depois; em que ordem aparecem. | 👁 manual |
| CON.09 | Linguagem e tom | Formal/informal, vocabulário, bordões, perguntas retóricas, repetições, gatilhos. | 👁 manual |
| CON.10 | Densidade de fala | Palavras por minuto e % do tempo com fala. | 🤖+👁 semi — a partir da transcrição |
| CON.11 | Chamada para ação | Qual é, em que momento, por qual canal (fala, texto, gesto). | 👁 manual |
| CON.12 | Texto na tela (conteúdo) | Tudo o que está escrito; se repete a fala, resume ou acrescenta. | 🤖+👁 semi — OCR tesseract nos quadros-chave (conferir) |
| CON.13 | Referências e intertexto | Memes, trends, citações, paródias, referências culturais. | 👁 manual |
| CON.14 | Surpresa e humor | Reviravoltas, quebra de expectativa, piadas, onde ficam. | 👁 manual |
| CON.15 | Final e loop | Como termina; se o fim emenda no começo para gerar replay. | 👁 manual |
| CON.16 | Subtexto | O que é mostrado e não dito; valores, status, identidade transmitidos. | 👁 manual |

## 2. Áudio

| id | item | o que observar | como extrair |
|---|---|---|---|
| AUD.01 | Inventário de fontes sonoras | Voz, música, efeitos, ambiente, foley, silêncio; quando cada um entra e sai. | 👁 manual |
| AUD.02 | Voz: quem e como soa | Timbre, grave/agudo, idade aparente, sotaque, energia; voz real, dublada ou sintética. | 👁 manual |
| AUD.03 | Voz: ritmo e entonação | Velocidade, pausas, ênfases, subidas e descidas de tom. | 🤖+👁 semi — transcrição + detecção de silêncio |
| AUD.04 | Voz: captação e tratamento | Lapela, microfone de estúdio, câmera, eco de sala; compressão, EQ, de-esser, reverb. | 👁 manual |
| AUD.05 | Música: identidade | Gênero, instrumentos, clima; nome da faixa se for conhecida (Shazam). | 👁 manual |
| AUD.06 | Música: BPM e batidas | Andamento e posição das batidas. | 🤖+👁 semi — librosa beat_track (conferir; erra o dobro/metade) |
| AUD.07 | Música: estrutura e energia | Intro, crescimento, drop, refrão, quebra; curva de energia. | 🤖+👁 semi — curva RMS + ouvido |
| AUD.08 | Música: tonalidade | Tom e modo (maior/menor). | 🤖+👁 semi — librosa chroma + perfil Krumhansl (estimativa) |
| AUD.09 | Música: origem e licença | Biblioteca, áudio em alta da plataforma, trilha original, licenciada. | 👁 manual |
| AUD.10 | Efeitos sonoros | Lista com tempo: whoosh, riser, impacto, pop, clique, notificação, risada... | 🤖+👁 semi — onsets librosa como candidatos + ouvido |
| AUD.11 | Ambiente e foley | Som de fundo, room tone, ruídos de ação (passos, objetos). | 👁 manual |
| AUD.12 | Silêncios | Onde o som some e por quanto tempo. | 🤖 auto — ffmpeg silencedetect |
| AUD.13 | Loudness | Volume integrado (LUFS), faixa dinâmica (LRA), pico real (dBTP). | 🤖 auto — ffmpeg ebur128 |
| AUD.14 | Mixagem voz x música | Quem domina; se a música abaixa quando a voz entra (ducking). | 🤖+👁 semi — curva RMS + ouvido |
| AUD.15 | Espacialização | Mono/estéreo real, abertura, panorâmica. | 🤖 auto — correlação entre canais |
| AUD.16 | Espectro | Graves, médios, agudos; som cheio, fino, abafado, brilhante. | 🤖+👁 semi — espectrograma + ouvido |
| AUD.17 | Clima sonoro x emoção | Como o som sustenta (ou contradiz) a emoção pretendida. | 👁 manual |

## 3. Visual (imagem)

| id | item | o que observar | como extrair |
|---|---|---|---|
| VIS.01 | Tamanho dos planos | Por plano: grande geral, geral, médio, americano, close, primeiríssimo, detalhe. | 👁 manual — quadros-chave |
| VIS.02 | Ângulo de câmera | Altura do olho, plongée, contra-plongée, zenital, holandês, POV. | 👁 manual — quadros-chave |
| VIS.03 | Composição | Terços, centro, simetria, linhas, espaço negativo, onde o sujeito fica no quadro vertical, profundidade. | 👁 manual — quadros-chave |
| VIS.04 | Movimento de câmera | Fixa, pan, tilt, travelling, dolly, handheld, gimbal, drone, zoom; quanto se mexe. | 🤖+👁 semi — fluxo óptico por plano + olho |
| VIS.05 | Movimento no quadro | Como o sujeito e os objetos se movem; direção do movimento entre planos. | 👁 manual |
| VIS.06 | Lente e profundidade de campo | Grande-angular/tele, distorção, fundo desfocado, bokeh. | 👁 manual — quadros-chave |
| VIS.07 | Foco | Troca de foco (rack focus), foco perdido proposital, desfoque de transição. | 👁 manual |
| VIS.08 | Iluminação | Clave alta/baixa, direção e dureza da luz, contraluz, luzes práticas no cenário, luz natural. | 👁 manual — quadros-chave |
| VIS.09 | Exposição e contraste | Brilho médio e contraste por plano e ao longo do vídeo. | 🤖 auto — OpenCV |
| VIS.10 | Paleta de cores | Cores dominantes por plano e do vídeo inteiro. | 🤖 auto — k-means sobre os quadros-chave |
| VIS.11 | Tratamento de cor | Quente/frio, saturação, look (filme, teal & orange, dessaturado), consistência entre planos. | 🤖+👁 semi — saturação/matiz medidos + olho |
| VIS.12 | Textura da imagem | Grão, nitidez, ruído, compressão; cara de celular, câmera ou cinema. | 👁 manual |
| VIS.13 | Velocidade | Câmera lenta, acelerado, timelapse, speed ramp, reverso. | 👁 manual |
| VIS.14 | Direção de arte | Locação/cenário, objetos, figurino, maquiagem, cores dos objetos em cena. | 👁 manual |
| VIS.15 | Pessoas em cena | Expressão, gestos, olhar para a câmera, postura, atuação natural ou encenada. | 👁 manual |
| VIS.16 | Tipografia e texto animado | Fonte, peso, tamanho, cor, contorno/sombra, caixa de fundo, posição, animação de entrada/saída. | 🤖+👁 semi — OCR mostra onde há texto; estilo é manual |
| VIS.17 | Legendas | Estilo (frase, palavra a palavra, karaokê), destaque de palavra, posição. | 👁 manual |
| VIS.18 | Grafismos | Ícones, setas, emojis, stickers, molduras, barras de progresso, telas de interface. | 👁 manual |
| VIS.19 | Efeitos visuais | Zoom digital (punch-in), tremor, glitch, chroma key, máscaras, tracking, composições, partículas. | 👁 manual |
| VIS.20 | Marca | Logo, cores de marca, assinatura visual recorrente. | 👁 manual |

## 4. Montagem (edição)

| id | item | o que observar | como extrair |
|---|---|---|---|
| MON.01 | Lista de cortes | Tempo de cada corte. | 🤖+👁 semi — detecção de cena ffmpeg (conferir na folha de contato: falsos e perdidos) |
| MON.02 | Estatística dos planos | Número de planos; duração média, mediana, mínima e máxima. | 🤖+👁 semi — derivado de MON.01 |
| MON.03 | Curva de ritmo | Duração dos planos ao longo do tempo: onde acelera e onde respira. | 🤖+👁 semi — gráfico da linha do tempo |
| MON.04 | Tipos de corte | Seco, jump cut, match cut, corte na ação, J-cut/L-cut, inserto, contraplano. | 👁 manual |
| MON.05 | Transições | Fusão, fade para preto/branco, whip pan, zoom, wipe, máscara, glitch. | 🤖+👁 semi — blackdetect acha fades para preto; o resto é olho |
| MON.06 | Continuidade | Eixo, direção de olhar e de movimento, raccord de luz e objetos; quebras propositais. | 👁 manual |
| MON.07 | Organização do tempo | Linear, flashback, montagem paralela, sequência de montagem (montage), tempo real. | 👁 manual |
| MON.08 | Planos repetidos | Reaproveitamento do mesmo plano ou de planos quase iguais. | 🤖+👁 semi — hash perceptual dos quadros-chave |
| MON.09 | Congelamentos | Freeze frame, imagem estática, foto. | 🤖+👁 semi — ffmpeg freezedetect |
| MON.10 | A-roll x B-roll | Proporção entre a imagem principal (quem fala) e as imagens de cobertura. | 👁 manual |
| MON.11 | Primeiro corte | Quanto tempo até o primeiro corte. | 🤖+👁 semi — derivado de MON.01 |
| MON.12 | Fechamento da edição | Corte seco, fade, tela final, loop. | 👁 manual |
| MON.13 | Ferramenta e estilo provável | Template de app, editor profissional, motion design; o que denuncia isso. | 👁 manual |

## 5. Encaixe (correlações entre camadas)

| id | item | o que observar | como extrair |
|---|---|---|---|
| ENC.01 | Corte x batida | Quantos cortes caem na batida, comparado ao acaso. _(cruza: MON.01, AUD.06)_ | 🤖+👁 semi — cálculo automático |
| ENC.02 | Corte x fala | Corta no fim da frase, na pausa, no meio da palavra (jump cut)? _(cruza: MON.01, CON.01, AUD.12)_ | 🤖+👁 semi — cálculo automático |
| ENC.03 | Texto x fala | O texto aparece junto com a palavra? Antes? Repete ou complementa? _(cruza: VIS.16, CON.01, CON.12)_ | 👁 manual |
| ENC.04 | Efeito sonoro x evento visual | Whoosh na transição, pop no texto, impacto no corte. _(cruza: AUD.10, MON.05, VIS.18)_ | 👁 manual |
| ENC.05 | Energia sonora x ritmo de corte | Nos trechos mais intensos os planos ficam mais curtos? _(cruza: AUD.07, MON.03)_ | 🤖+👁 semi — correlação automática |
| ENC.06 | Cor e luz x narrativa | A cor ou a luz muda nas viradas da história? _(cruza: VIS.10, VIS.11, CON.03)_ | 👁 manual |
| ENC.07 | Música x estrutura | Drop, entrada ou corte da música coincidem com as viradas? _(cruza: AUD.07, CON.03)_ | 👁 manual |
| ENC.08 | Movimento x ritmo | Movimentos de câmera ou do sujeito acompanham o andamento? _(cruza: VIS.04, AUD.06)_ | 👁 manual |
| ENC.09 | Imagem x fala | A imagem é redundante (mostra o que é dito), complementar ou contraditória? _(cruza: CON.01, VIS.01)_ | 👁 manual |
| ENC.10 | Anatomia do gancho | O que som, imagem, texto e fala fazem juntos nos primeiros 3 s. _(cruza: CON.04, AUD.01, VIS.16)_ | 👁 manual |
| ENC.11 | Silêncio x imagem | O que a imagem faz quando o som some (pausa dramática, respiro). _(cruza: AUD.12)_ | 👁 manual |
| ENC.12 | Assinatura | Os 3 a 5 elementos que carregam o efeito do vídeo; prioridade da recriação. _(cruza: CTX.12, CON.03, AUD.01, VIS.01, MON.03)_ | 👁 manual |

## 6. Verificação final

| id | item | o que observar | como extrair |
|---|---|---|---|
| VER.01 | Conferência das detecções | Cortes, batidas e OCR conferidos na folha de contato e no ouvido; erros anotados. _(cruza: MON.01, AUD.06, CON.12)_ | 👁 manual |
| VER.02 | Segunda passada com a ficha | Rever o vídeo inteiro lendo a ficha; anotar o que faltou ou está errado. | 👁 manual |
| VER.03 | Teste de reconstrução | Só com a ficha, dá para descrever o vídeo plano a plano sem assistir? Se não, falta informação. | 👁 manual |

Total: 94 itens — 12 automáticos, 23 semiautomáticos, 59 manuais.
