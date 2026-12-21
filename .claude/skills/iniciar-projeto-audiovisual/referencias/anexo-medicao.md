# Anexo · Como medir cada fundamento

_Gerado de `producao-visual/modelos/checklist.yaml` por `producao-visual/modelos/gerar_anexo_biblia.py`. O catálogo de 94 itens foi fundido na Bíblia: o que observar e por quê está nos estudos; aqui fica COMO extrair cada fundamento e com qual ferramenta. Um item pode medir mais de um fundamento._

Legenda: 🤖 automático · 🤖+👁 automático + conferência · 👁 manual.

## Estudo A · Direção visual

| fundamento | itens de medição | como extrair | ferramenta | critério e limites |
|---|---|---|---|---|
| A01 | CTX.12 Intenção em uma frase | 👁 manual | — | Resultado da 1ª passada: o que o vídeo faz com quem assiste. |
| A02 | CON.06 Ponto de vista e narrador | 👁 manual | — | 1ª ou 3ª pessoa, voz off, fala para a câmera, entrevista, diálogo, sem fala. |
| A03 | CON.04 Gancho (0-3 s) | 👁 manual | — | O que promete, que pergunta abre, que tensão cria. Por que alguém não arrasta. |
| A03 | CON.05 Curva de tensão | 👁 manual | — | Onde sobe, onde descansa, onde resolve. Loops abertos e quando fecham. |
| A03 | ENC.10 Anatomia do gancho | 👁 manual | — | O que som, imagem, texto e fala fazem juntos nos primeiros 3 s. |
| A04 | CON.07 Pessoas e papéis | 👁 manual | — | Quem aparece e que função tem (especialista, cliente, personagem, figurante). |
| A04 | VIS.05 Movimento no quadro | 👁 manual | — | Como o sujeito e os objetos se movem; direção do movimento entre planos. |
| A05 | CON.07 Pessoas e papéis | 👁 manual | — | Quem aparece e que função tem (especialista, cliente, personagem, figurante). |
| A05 | VIS.15 Pessoas em cena | 👁 manual | — | Expressão, gestos, olhar para a câmera, postura, atuação natural ou encenada. |
| A06 | MON.10 A-roll x B-roll | 👁 manual | — | Proporção entre a imagem principal (quem fala) e as imagens de cobertura. |
| A07 | VIS.03 Composição | 👁 manual | quadros-chave | Terços, centro, simetria, linhas, espaço negativo, onde o sujeito fica no quadro vertical, profundidade. |
| A08 | VIS.03 Composição | 👁 manual | quadros-chave | Terços, centro, simetria, linhas, espaço negativo, onde o sujeito fica no quadro vertical, profundidade. |
| A09 | VIS.01 Tamanho dos planos | 👁 manual | quadros-chave | Por plano: grande geral, geral, médio, americano, close, primeiríssimo, detalhe. |
| A10 | VIS.02 Ângulo de câmera | 👁 manual | quadros-chave | Altura do olho, plongée, contra-plongée, zenital, holandês, POV. |
| A11 | VIS.06 Lente e profundidade de campo | 👁 manual | quadros-chave | Grande-angular/tele, distorção, fundo desfocado, bokeh. |
| A12 | VIS.04 Movimento de câmera | 🤖+👁 automático + conferência | fluxo óptico por plano + olho | Comparar quanto o fundo e o primeiro plano se deslocam (paralaxe) e o que passa a esconder o quê. A paralaxe também pode ser construída (multiplano, 3D; ver VIS.19). Fixa, pan, tilt, travelling, dolly, handheld, gimbal, drone, zoom; quanto se mexe. |
| A13 | VIS.06 Lente e profundidade de campo | 👁 manual | quadros-chave | Grande-angular/tele, distorção, fundo desfocado, bokeh. |
| A13 | VIS.07 Foco | 👁 manual | — | Troca de foco (rack focus), foco perdido proposital, desfoque de transição. |
| A14 | VIS.04 Movimento de câmera | 🤖+👁 automático + conferência | fluxo óptico por plano + olho | Comparar quanto o fundo e o primeiro plano se deslocam (paralaxe) e o que passa a esconder o quê. A paralaxe também pode ser construída (multiplano, 3D; ver VIS.19). Fixa, pan, tilt, travelling, dolly, handheld, gimbal, drone, zoom; quanto se mexe. |
| A14 | ENC.08 Movimento x ritmo | 👁 manual | — | Movimentos de câmera ou do sujeito acompanham o andamento? |
| A15 | MON.06 Continuidade | 👁 manual | — | Eixo, direção de olhar e de movimento, raccord de luz e objetos; quebras propositais. |
| A16 | VIS.08 Iluminação | 👁 manual | quadros-chave | Clave alta/baixa, direção e dureza da luz, contraluz, luzes práticas no cenário, luz natural. |
| A17 | VIS.08 Iluminação | 👁 manual | quadros-chave | Clave alta/baixa, direção e dureza da luz, contraluz, luzes práticas no cenário, luz natural. |
| A17 | VIS.09 Brilho digital e contraste aparente (indício de exposição) | 🤖+👁 automático + conferência | OpenCV | Média e espalhamento dos valores de cinza da cópia, por plano e ao longo do vídeo. Não é a exposição da câmera: a gradação e a conversão de cor mudam esses números. Confirmar o contraste olhando regiões do quadro. |
| A18 | VIS.10 Paleta de cores | 🤖+👁 automático + conferência | k-means sobre os quadros-chave | Cores dominantes por plano e do vídeo inteiro, calculadas em quadros amostrados. Conferir se algum momento importante ficou fora da amostra e se a cor dominante é de uma área relevante. |
| A18 | VIS.11 Tratamento de cor | 🤖+👁 automático + conferência | saturação/matiz medidos + olho | Quente/frio, saturação, look (filme, teal & orange, dessaturado), consistência entre planos. |
| A18 | ENC.06 Cor e luz x narrativa | 👁 manual | — | A cor ou a luz muda nas viradas da história? |
| A19 | CON.16 Subtexto | 👁 manual | — | O que é mostrado e não dito; valores, status, identidade transmitidos. |
| A19 | VIS.14 Direção de arte | 👁 manual | — | Locação/cenário, objetos, figurino, maquiagem, cores dos objetos em cena. |
| A20 | VIS.15 Pessoas em cena | 👁 manual | — | Expressão, gestos, olhar para a câmera, postura, atuação natural ou encenada. |
| A21 | VIS.12 Textura da imagem | 👁 manual | — | Grão, nitidez, ruído, compressão; cara de celular, câmera ou cinema. |
| A22 | VIS.05 Movimento no quadro | 👁 manual | — | Como o sujeito e os objetos se movem; direção do movimento entre planos. |
| A23 | ENC.08 Movimento x ritmo | 👁 manual | — | Movimentos de câmera ou do sujeito acompanham o andamento? |
| A24 | CTX.06 Taxa de quadros | 🤖 automático | ffprobe | Taxa nominal e taxa média lidas pelo ffprobe (números determinísticos). Interpretação: se as duas diferem, o vídeo pode ter taxa variável (VFR, comum em celular); nesse caso conferir os carimbos de tempo de cada quadro (PTS) antes de usar o FPS em outros cálculos. |
| A24 | VIS.13 Velocidade | 👁 manual | — | Câmera lenta, acelerado, timelapse, speed ramp, reverso. |
| A24 | MON.09 Congelamentos | 🤖+👁 automático + conferência | ffmpeg freezedetect | Freeze frame, imagem estática, foto. |
| A25 | MON.01 Lista de cortes | 🤖+👁 automático + conferência | detecção de cena ffmpeg (conferir na folha de contato: falsos e perdidos) | Tempo de cada corte. |
| A25 | MON.02 Estatística dos planos | 🤖+👁 automático + conferência | derivado de MON.01 | Número de planos; duração média, mediana, mínima e máxima. |
| A25 | MON.03 Curva de ritmo | 🤖+👁 automático + conferência | gráfico da linha do tempo | Duração dos planos ao longo do tempo: onde acelera e onde respira. |
| A25 | MON.04 Tipos de corte | 👁 manual | — | Seco, jump cut, match cut, corte na ação, J-cut/L-cut, inserto, contraplano. |
| A25 | MON.08 Planos repetidos | 🤖+👁 automático + conferência | hash perceptual dos quadros-chave | Reaproveitamento do mesmo plano ou de planos quase iguais. |
| A25 | MON.11 Primeiro corte | 🤖+👁 automático + conferência | derivado de MON.01 | Quanto tempo até o primeiro corte. |
| A25 | ENC.02 Corte x fala | 🤖+👁 automático + conferência | cálculo automático | Corta no fim da frase, na pausa, no meio da palavra? Isso descreve a fala; jump cut é outra coisa (salto dentro do mesmo plano ou sujeito; classificar em MON.04). |
| A25 | ENC.05 Energia sonora x ritmo de corte | 🤖+👁 automático + conferência | correlação automática | Nos trechos mais intensos os planos ficam mais curtos? |
| A26 | MON.05 Transições | 🤖+👁 automático + conferência | blackdetect acha fades para preto; o resto é olho | Fusão, fade para preto/branco, whip pan, zoom, wipe, máscara, glitch. |
| A26 | MON.06 Continuidade | 👁 manual | — | Eixo, direção de olhar e de movimento, raccord de luz e objetos; quebras propositais. |
| A26 | MON.07 Organização do tempo | 👁 manual | — | Linear, flashback, montagem paralela, sequência de montagem (montage), tempo real. |
| A26 | MON.12 Fechamento da edição | 👁 manual | — | Corte seco, fade, tela final, loop. |
| A27 | VIS.19 Efeitos visuais | 👁 manual | — | Zoom digital (punch-in), tremor, glitch, chroma key, máscaras, tracking, composições, partículas. |
| A28 | VIS.11 Tratamento de cor | 🤖+👁 automático + conferência | saturação/matiz medidos + olho | Quente/frio, saturação, look (filme, teal & orange, dessaturado), consistência entre planos. |
| A28 | VIS.12 Textura da imagem | 👁 manual | — | Grão, nitidez, ruído, compressão; cara de celular, câmera ou cinema. |
| A29 | CTX.11 Zonas seguras da plataforma | 👁 manual | — | Onde a interface (botões, legenda do post) cobre a imagem e se o vídeo respeita isso. |
| A29 | CON.12 Texto na tela (conteúdo) | 🤖+👁 automático + conferência | OCR tesseract nos quadros-chave (conferir) | Tudo o que está escrito; se repete a fala, resume ou acrescenta. |
| A29 | VIS.16 Tipografia e texto animado | 🤖+👁 automático + conferência | OCR mostra onde há texto; estilo é manual | Fonte, peso, tamanho, cor, contorno/sombra, caixa de fundo, posição, animação de entrada/saída. |
| A29 | VIS.17 Legendas | 👁 manual | — | Estilo (frase, palavra a palavra, karaokê), destaque de palavra, posição. |
| A29 | VIS.18 Grafismos | 👁 manual | — | Ícones, setas, emojis, stickers, molduras, barras de progresso, telas de interface. |
| A29 | ENC.01 Corte x batida | 🤖+👁 automático + conferência | cálculo automático | Quantos cortes caem na batida, comparado ao acaso. |
| A29 | ENC.03 Texto x fala | 👁 manual | — | O texto aparece junto com a palavra? Antes? Repete ou complementa? |
| A29 | ENC.04 Efeito sonoro x evento visual | 👁 manual | — | Whoosh na transição, pop no texto, impacto no corte. Marcar também som que chega antes da imagem, som que continua depois do corte e fusões (B16; pontes J-cut/L-cut também em MON.04). |
| A29 | ENC.09 Imagem x fala | 👁 manual | — | A imagem é redundante (mostra o que é dito), complementar ou contraditória? |
| A30 | CTX.04 Duração total | 🤖 automático | ffprobe | Em segundos. |
| A30 | CTX.05 Resolução e proporção | 🤖 automático | ffprobe | Largura, altura e razão das dimensões codificadas. Verificar separadamente a proporção exibida. |
| A30 | CTX.06 Taxa de quadros | 🤖 automático | ffprobe | Taxa nominal e taxa média lidas pelo ffprobe (números determinísticos). Interpretação: se as duas diferem, o vídeo pode ter taxa variável (VFR, comum em celular); nesse caso conferir os carimbos de tempo de cada quadro (PTS) antes de usar o FPS em outros cálculos. |
| A30 | CTX.07 Codec, bitrate e container | 🤖 automático | ffprobe | Descreve a cópia atual. Não prova qualidade nem quantas vezes o vídeo foi recodificado (os metadados não guardam esse histórico). Artefatos visíveis, como blocos e faixas de cor, são só indício de recompressão; avaliar em VIS.12. |
| A30 | CTX.09 Metadados e faixas extras | 🤖 automático | ffprobe | Legendas embutidas, capítulos, software/aparelho de origem, data de criação. |
| A30 | CTX.10 Área útil da imagem | 🤖+👁 automático + conferência | ffmpeg cropdetect | Tarjas pretas (letterbox/pillarbox) e a área realmente usada. O cropdetect trata como preto tudo abaixo de um limiar, então uma cena escura pode parecer tarja: confirmar em vários planos. |
## Estudo B · Direção de áudio

| fundamento | itens de medição | como extrair | ferramenta | critério e limites |
|---|---|---|---|---|
| B01 | AUD.17 Clima sonoro x emoção | 👁 manual | — | Como o som sustenta (ou contradiz) a emoção pretendida. |
| B02 | AUD.03 Voz: ritmo e entonação | 🤖+👁 automático + conferência | transcrição + detecção de silêncio | Velocidade, pausas, ênfases, subidas e descidas de tom. |
| B02 | AUD.04 Voz: captação e tratamento | 👁 manual | — | Lapela, microfone de estúdio, câmera, eco de sala; compressão, EQ, de-esser, reverb. |
| B02 | ENC.02 Corte x fala | 🤖+👁 automático + conferência | cálculo automático | Corta no fim da frase, na pausa, no meio da palavra? Isso descreve a fala; jump cut é outra coisa (salto dentro do mesmo plano ou sujeito; classificar em MON.04). |
| B03 | CON.10 Densidade de fala | 🤖+👁 automático + conferência | a partir da transcrição | Palavras por minuto e % do tempo com fala. |
| B03 | AUD.02 Voz: quem e como soa | 👁 manual | — | Timbre, grave/agudo, idade aparente, sotaque, energia; voz real, dublada ou sintética. |
| B03 | AUD.03 Voz: ritmo e entonação | 🤖+👁 automático + conferência | transcrição + detecção de silêncio | Velocidade, pausas, ênfases, subidas e descidas de tom. |
| B04 | AUD.11 Ambiente e foley | 👁 manual | — | Som de fundo, room tone, ruídos de ação (passos, objetos). |
| B05 | AUD.11 Ambiente e foley | 👁 manual | — | Som de fundo, room tone, ruídos de ação (passos, objetos). |
| B06 | AUD.11 Ambiente e foley | 👁 manual | — | Som de fundo, room tone, ruídos de ação (passos, objetos). |
| B07 | AUD.10 Efeitos sonoros | 🤖+👁 automático + conferência | onsets librosa como candidatos + ouvido | Lista com tempo: whoosh, riser, impacto, pop, clique, notificação, risada... |
| B07 | ENC.04 Efeito sonoro x evento visual | 👁 manual | — | Whoosh na transição, pop no texto, impacto no corte. Marcar também som que chega antes da imagem, som que continua depois do corte e fusões (B16; pontes J-cut/L-cut também em MON.04). |
| B08 | AUD.01 Inventário de fontes sonoras | 👁 manual | — | Voz, música, efeitos, ambiente, foley, silêncio; quando cada um entra e sai. |
| B09 | AUD.05 Música: identidade | 👁 manual | — | Gênero, instrumentos, clima; nome da faixa se for conhecida (Shazam). |
| B09 | AUD.06 Música: BPM e batidas | 🤖+👁 automático + conferência | librosa beat_track (conferir; erra o dobro/metade) | Andamento e posição das batidas. |
| B09 | AUD.07 Música: estrutura e energia | 🤖+👁 automático + conferência | curva RMS + ouvido | Intro, crescimento, drop, refrão, quebra; curva de energia. |
| B09 | AUD.08 Música: tonalidade | 🤖+👁 automático + conferência | librosa chroma + perfil Krumhansl (estimativa) | Tom e modo (maior/menor). |
| B09 | AUD.09 Música: origem e licença | 👁 manual | — | Biblioteca, áudio em alta da plataforma, trilha original, licenciada. |
| B09 | AUD.17 Clima sonoro x emoção | 👁 manual | — | Como o som sustenta (ou contradiz) a emoção pretendida. |
| B09 | ENC.01 Corte x batida | 🤖+👁 automático + conferência | cálculo automático | Quantos cortes caem na batida, comparado ao acaso. |
| B09 | ENC.07 Música x estrutura | 👁 manual | — | Drop, entrada ou corte da música coincidem com as viradas? |
| B10 | ENC.07 Música x estrutura | 👁 manual | — | Drop, entrada ou corte da música coincidem com as viradas? |
| B11 | AUD.07 Música: estrutura e energia | 🤖+👁 automático + conferência | curva RMS + ouvido | Intro, crescimento, drop, refrão, quebra; curva de energia. |
| B11 | AUD.13 Loudness | 🤖 automático | ffmpeg ebur128 | Volume integrado (LUFS) e pico real (dBTP): medidas determinísticas da ITU-R BS.1770 usadas pela EBU R 128. LRA (Loudness Range, em LU) mede quanto o volume percebido varia; não é faixa dinâmica (EBU Tech 3342). Só registrar LRA em peças de 1 min ou mais: a R 128-2023 (nota 2) não o recomenda abaixo de 1 min e a R 128 s1 diz que não se aplica a anúncios e promos. Anotar a faixa de áudio medida. A interpretação (para que destino, se a variação é estilo) fica para a pessoa; máximos momentâneo (M) e de curto prazo (S) ajudam nessa leitura. |
| B11 | ENC.05 Energia sonora x ritmo de corte | 🤖+👁 automático + conferência | correlação automática | Nos trechos mais intensos os planos ficam mais curtos? |
| B12 | AUD.12 Silêncios | 🤖+👁 automático + conferência | ffmpeg silencedetect | Onde o som some e por quanto tempo. Este projeto usa trechos abaixo de −40 dB por pelo menos 0,5 s (escolha do projeto, não norma; os padrões do próprio FFmpeg são cerca de −60 dB e 2 s). Ouvir antes de concluir se é pausa dramática, respiro ou só música baixa. |
| B12 | ENC.11 Silêncio x imagem | 👁 manual | — | O que a imagem faz quando o som some (pausa dramática, respiro). |
| B13 | CTX.08 Formato do áudio | 🤖 automático | ffprobe | Quantidade de canais da faixa lida, taxa de amostragem, codec. |
| B13 | AUD.15 Espacialização | 🤖+👁 automático + conferência | correlação entre canais | Mono/estéreo, abertura, panorâmica; perspectiva de escuta (perto ou longe, atrás de parede). A correlação entre os canais da cópia baixada é só indício: um mono copiado em dois canais parece estéreo, e a cópia pode ser uma redução de um original 5.1. Confirmar o layout original quando houver acesso. |
| B14 | AUD.15 Espacialização | 🤖+👁 automático + conferência | correlação entre canais | Mono/estéreo, abertura, panorâmica; perspectiva de escuta (perto ou longe, atrás de parede). A correlação entre os canais da cópia baixada é só indício: um mono copiado em dois canais parece estéreo, e a cópia pode ser uma redução de um original 5.1. Confirmar o layout original quando houver acesso. |
| B15 | AUD.04 Voz: captação e tratamento | 👁 manual | — | Lapela, microfone de estúdio, câmera, eco de sala; compressão, EQ, de-esser, reverb. |
| B16 | ENC.04 Efeito sonoro x evento visual | 👁 manual | — | Whoosh na transição, pop no texto, impacto no corte. Marcar também som que chega antes da imagem, som que continua depois do corte e fusões (B16; pontes J-cut/L-cut também em MON.04). |
| B17 | AUD.16 Espectro | 🤖+👁 automático + conferência | espectrograma + ouvido | Graves, médios, agudos; som cheio, fino, abafado, brilhante. |
| B18 | AUD.14 Mixagem voz x música | 🤖+👁 automático + conferência | curva RMS + ouvido | Quem domina; se a música abaixa quando a voz entra (ducking). Anotar a curva de volume e quanto tempo a música leva para voltar. A automação (B18) também pode mexer em posição, filtros e reverberação. |
| B19 | AUD.01 Inventário de fontes sonoras | 👁 manual | — | Voz, música, efeitos, ambiente, foley, silêncio; quando cada um entra e sai. |
| B19 | AUD.14 Mixagem voz x música | 🤖+👁 automático + conferência | curva RMS + ouvido | Quem domina; se a música abaixa quando a voz entra (ducking). Anotar a curva de volume e quanto tempo a música leva para voltar. A automação (B18) também pode mexer em posição, filtros e reverberação. |
| B20 | CTX.04 Duração total | 🤖 automático | ffprobe | Em segundos. |
| B20 | CTX.08 Formato do áudio | 🤖 automático | ffprobe | Quantidade de canais da faixa lida, taxa de amostragem, codec. |
| B20 | AUD.13 Loudness | 🤖 automático | ffmpeg ebur128 | Volume integrado (LUFS) e pico real (dBTP): medidas determinísticas da ITU-R BS.1770 usadas pela EBU R 128. LRA (Loudness Range, em LU) mede quanto o volume percebido varia; não é faixa dinâmica (EBU Tech 3342). Só registrar LRA em peças de 1 min ou mais: a R 128-2023 (nota 2) não o recomenda abaixo de 1 min e a R 128 s1 diz que não se aplica a anúncios e promos. Anotar a faixa de áudio medida. A interpretação (para que destino, se a variação é estilo) fica para a pessoa; máximos momentâneo (M) e de curto prazo (S) ajudam nessa leitura. |
## Novos estudos

| fundamento | itens de medição | como extrair | ferramenta | critério e limites |
|---|---|---|---|---|
| Estudo C · Produção de personagens e cenários | VIS.12 Textura da imagem | 👁 manual | — | Grão, nitidez, ruído, compressão; cara de celular, câmera ou cinema. |
| Estudo C · Produção de personagens e cenários | VIS.19 Efeitos visuais | 👁 manual | — | Zoom digital (punch-in), tremor, glitch, chroma key, máscaras, tracking, composições, partículas. |
| Estudo C · Produção de personagens e cenários | MON.13 Ferramenta e estilo provável | 👁 manual | — | Template de app, editor profissional, motion design; o que denuncia isso. |
| Estudo D · Roteiro e texto | CON.01 Transcrição com tempos | 🤖+👁 automático + conferência | faster-whisper (conferir nomes, gírias e termos técnicos) | Tudo o que é falado, com início/fim de cada frase e palavra. |
| Estudo D · Roteiro e texto | CON.02 Mensagem central | 👁 manual | — | A tese ou ideia que sobra se tudo o mais for removido. |
| Estudo D · Roteiro e texto | CON.03 Estrutura em blocos | 👁 manual | — | Blocos com tempo de início/fim e função: gancho, contexto, desenvolvimento, virada, clímax, fechamento, CTA. |
| Estudo D · Roteiro e texto | CON.04 Gancho (0-3 s) | 👁 manual | — | O que promete, que pergunta abre, que tensão cria. Por que alguém não arrasta. |
| Estudo D · Roteiro e texto | CON.05 Curva de tensão | 👁 manual | — | Onde sobe, onde descansa, onde resolve. Loops abertos e quando fecham. |
| Estudo D · Roteiro e texto | CON.06 Ponto de vista e narrador | 👁 manual | — | 1ª ou 3ª pessoa, voz off, fala para a câmera, entrevista, diálogo, sem fala. |
| Estudo D · Roteiro e texto | CON.08 Argumentos e provas | 👁 manual | — | Fatos, dados, demonstrações, depoimentos, antes/depois; em que ordem aparecem. |
| Estudo D · Roteiro e texto | CON.09 Linguagem e tom | 👁 manual | — | Formal/informal, vocabulário, bordões, perguntas retóricas, repetições, gatilhos. |
| Estudo D · Roteiro e texto | CON.10 Densidade de fala | 🤖+👁 automático + conferência | a partir da transcrição | Palavras por minuto e % do tempo com fala. |
| Estudo D · Roteiro e texto | CON.11 Chamada para ação | 👁 manual | — | Qual é, em que momento, por qual canal (fala, texto, gesto). |
| Estudo D · Roteiro e texto | CON.12 Texto na tela (conteúdo) | 🤖+👁 automático + conferência | OCR tesseract nos quadros-chave (conferir) | Tudo o que está escrito; se repete a fala, resume ou acrescenta. |
| Estudo D · Roteiro e texto | CON.13 Referências e intertexto | 👁 manual | — | Memes, trends, citações, paródias, referências culturais. |
| Estudo D · Roteiro e texto | CON.14 Surpresa e humor | 👁 manual | — | Reviravoltas, quebra de expectativa, piadas, onde ficam. |
| Estudo D · Roteiro e texto | CON.15 Final e loop | 👁 manual | — | Como termina; se o fim emenda no começo para gerar replay. |
| Estudo D · Roteiro e texto | CON.16 Subtexto | 👁 manual | — | O que é mostrado e não dito; valores, status, identidade transmitidos. |
| Estudo D · Roteiro e texto | VIS.17 Legendas | 👁 manual | — | Estilo (frase, palavra a palavra, karaokê), destaque de palavra, posição. |
| Estudo D · Roteiro e texto | MON.07 Organização do tempo | 👁 manual | — | Linear, flashback, montagem paralela, sequência de montagem (montage), tempo real. |
| Estudo D · Roteiro e texto | MON.11 Primeiro corte | 🤖+👁 automático + conferência | derivado de MON.01 | Quanto tempo até o primeiro corte. |
| Estudo D · Roteiro e texto | ENC.03 Texto x fala | 👁 manual | — | O texto aparece junto com a palavra? Antes? Repete ou complementa? |
| Estudo D · Roteiro e texto | ENC.09 Imagem x fala | 👁 manual | — | A imagem é redundante (mostra o que é dito), complementar ou contraditória? |
| Estudo D · Roteiro e texto | ENC.10 Anatomia do gancho | 👁 manual | — | O que som, imagem, texto e fala fazem juntos nos primeiros 3 s. |
| Estudo E · Verificação e identidade | VIS.20 Marca | 👁 manual | — | Logo, cores de marca, assinatura visual recorrente. |
| Estudo E · Verificação e identidade | ENC.12 Assinatura | 👁 manual | — | Os poucos elementos que carregam o efeito do vídeo; prioridade da recriação. Exemplo, não regra: a versão 1 deste checklist sugeria 3 a 5 (heurística do projeto, sem fonte). |
| Estudo E · Verificação e identidade | VER.01 Conferência das detecções | 👁 manual | — | Cortes, batidas e OCR conferidos na folha de contato e no ouvido; erros anotados. |
| Estudo E · Verificação e identidade | VER.02 Segunda passada com a ficha | 👁 manual | — | Rever o vídeo inteiro lendo a ficha; anotar o que faltou ou está errado. |
| Estudo E · Verificação e identidade | VER.03 Teste de reconstrução | 👁 manual | — | Só com a ficha, dá para descrever o vídeo plano a plano sem assistir? Se não, falta informação. |
| Estudo F · Limites das ferramentas de IA | AUD.09 Música: origem e licença | 👁 manual | — | Biblioteca, áudio em alta da plataforma, trilha original, licenciada. |
## Seções gerais da Bíblia

| fundamento | itens de medição | como extrair | ferramenta | critério e limites |
|---|---|---|---|---|
| checklists A §7 e B §7 | VER.02 Segunda passada com a ficha | 👁 manual | — | Rever o vídeo inteiro lendo a ficha; anotar o que faltou ou está errado. |
| vocabulário de 18 efeitos | AUD.10 Efeitos sonoros | 🤖+👁 automático + conferência | onsets librosa como candidatos + ouvido | Lista com tempo: whoosh, riser, impacto, pop, clique, notificação, risada... |
| §2 curva de cada cena | CON.03 Estrutura em blocos | 👁 manual | — | Blocos com tempo de início/fim e função: gancho, contexto, desenvolvimento, virada, clímax, fechamento, CTA. |
| §2 formato e plataforma | CTX.11 Zonas seguras da plataforma | 👁 manual | — | Onde a interface (botões, legenda do post) cobre a imagem e se o vídeo respeita isso. |
| §2 gênero e tom | CTX.02 Gênero e objetivo | 👁 manual | — | Anúncio, tutorial, videoclipe, vlog, documentário, trend... O que o vídeo quer que o público faça ou sinta. |
| §2 objetivo | CTX.02 Gênero e objetivo | 👁 manual | — | Anúncio, tutorial, videoclipe, vlog, documentário, trend... O que o vídeo quer que o público faça ou sinta. |
| §2 objetivo | CTX.12 Intenção em uma frase | 👁 manual | — | Resultado da 1ª passada: o que o vídeo faz com quem assiste. |
| §2 objetivo e intenção emocional | CTX.13 Emoção dominante | 👁 manual | — | O que se sente ao fim (curiosidade, riso, desejo, urgência, calma...). |
| §2 público | CTX.03 Público presumido | 👁 manual | — | Para quem foi feito (idade, nicho, nível de conhecimento). |
| §2 referências | CTX.01 Origem | 👁 manual | — | Link, autor/canal, data de publicação, plataforma. |
| §3 montagem | MON.04 Tipos de corte | 👁 manual | — | Seco, jump cut, match cut, corte na ação, J-cut/L-cut, inserto, contraplano. |
| §3 montagem | MON.05 Transições | 🤖+👁 automático + conferência | blackdetect acha fades para preto; o resto é olho | Fusão, fade para preto/branco, whip pan, zoom, wipe, máscara, glitch. |
| §4 ducking | AUD.14 Mixagem voz x música | 🤖+👁 automático + conferência | curva RMS + ouvido | Quem domina; se a música abaixa quando a voz entra (ducking). Anotar a curva de volume e quanto tempo a música leva para voltar. A automação (B18) também pode mexer em posição, filtros e reverberação. |
| §4 processos | AUD.04 Voz: captação e tratamento | 👁 manual | — | Lapela, microfone de estúdio, câmera, eco de sala; compressão, EQ, de-esser, reverb. |
| §5 acervo | CTX.01 Origem | 👁 manual | — | Link, autor/canal, data de publicação, plataforma. |

Itens sem ferramenta são de olho e ouvido. Ferramentas: `ferramentas/README.md`. Limites de cada medição: Estudo E.
