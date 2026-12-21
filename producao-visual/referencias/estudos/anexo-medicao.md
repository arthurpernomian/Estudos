# Anexo · Como medir cada fundamento

_Gerado de `producao-visual/modelos/checklist.yaml` por `producao-visual/modelos/gerar_anexo_biblia.py`. O catálogo de 94 itens foi fundido na Bíblia: o que observar e por quê está nos estudos; aqui fica COMO extrair cada fundamento e com qual ferramenta. Um item pode medir mais de um fundamento._

Legenda: 🤖 automático · 🤖+👁 automático + conferência · 👁 manual.

## Estudo A · Direção visual

| fundamento | itens de medição | como extrair | ferramenta |
|---|---|---|---|
| A01 | CTX.12 Intenção em uma frase | 👁 manual | — |
| A02 | CON.06 Ponto de vista e narrador | 👁 manual | — |
| A03 | CON.04 Gancho (0-3 s) | 👁 manual | — |
| A03 | CON.05 Curva de tensão | 👁 manual | — |
| A03 | ENC.10 Anatomia do gancho | 👁 manual | — |
| A04 | CON.07 Pessoas e papéis | 👁 manual | — |
| A04 | VIS.05 Movimento no quadro | 👁 manual | — |
| A05 | CON.07 Pessoas e papéis | 👁 manual | — |
| A05 | VIS.15 Pessoas em cena | 👁 manual | — |
| A06 | MON.10 A-roll x B-roll | 👁 manual | — |
| A07 | VIS.03 Composição | 👁 manual | quadros-chave |
| A08 | VIS.03 Composição | 👁 manual | quadros-chave |
| A09 | VIS.01 Tamanho dos planos | 👁 manual | quadros-chave |
| A10 | VIS.02 Ângulo de câmera | 👁 manual | quadros-chave |
| A11 | VIS.06 Lente e profundidade de campo | 👁 manual | quadros-chave |
| A13 | VIS.06 Lente e profundidade de campo | 👁 manual | quadros-chave |
| A13 | VIS.07 Foco | 👁 manual | — |
| A14 | VIS.04 Movimento de câmera | 🤖+👁 automático + conferência | fluxo óptico por plano + olho |
| A14 | ENC.08 Movimento x ritmo | 👁 manual | — |
| A15 | MON.06 Continuidade | 👁 manual | — |
| A16 | VIS.08 Iluminação | 👁 manual | quadros-chave |
| A17 | VIS.08 Iluminação | 👁 manual | quadros-chave |
| A17 | VIS.09 Exposição e contraste | 🤖 automático | OpenCV |
| A18 | VIS.10 Paleta de cores | 🤖 automático | k-means sobre os quadros-chave |
| A18 | VIS.11 Tratamento de cor | 🤖+👁 automático + conferência | saturação/matiz medidos + olho |
| A18 | ENC.06 Cor e luz x narrativa | 👁 manual | — |
| A19 | CON.16 Subtexto | 👁 manual | — |
| A19 | VIS.14 Direção de arte | 👁 manual | — |
| A20 | VIS.15 Pessoas em cena | 👁 manual | — |
| A21 | VIS.12 Textura da imagem | 👁 manual | — |
| A22 | VIS.05 Movimento no quadro | 👁 manual | — |
| A23 | ENC.08 Movimento x ritmo | 👁 manual | — |
| A24 | CTX.06 Taxa de quadros | 🤖 automático | ffprobe |
| A24 | VIS.13 Velocidade | 👁 manual | — |
| A24 | MON.09 Congelamentos | 🤖+👁 automático + conferência | ffmpeg freezedetect |
| A25 | MON.01 Lista de cortes | 🤖+👁 automático + conferência | detecção de cena ffmpeg (conferir na folha de contato: falsos e perdidos) |
| A25 | MON.02 Estatística dos planos | 🤖+👁 automático + conferência | derivado de MON.01 |
| A25 | MON.03 Curva de ritmo | 🤖+👁 automático + conferência | gráfico da linha do tempo |
| A25 | MON.04 Tipos de corte | 👁 manual | — |
| A25 | MON.08 Planos repetidos | 🤖+👁 automático + conferência | hash perceptual dos quadros-chave |
| A25 | MON.11 Primeiro corte | 🤖+👁 automático + conferência | derivado de MON.01 |
| A25 | ENC.02 Corte x fala | 🤖+👁 automático + conferência | cálculo automático |
| A25 | ENC.05 Energia sonora x ritmo de corte | 🤖+👁 automático + conferência | correlação automática |
| A26 | MON.05 Transições | 🤖+👁 automático + conferência | blackdetect acha fades para preto; o resto é olho |
| A26 | MON.06 Continuidade | 👁 manual | — |
| A26 | MON.07 Organização do tempo | 👁 manual | — |
| A26 | MON.12 Fechamento da edição | 👁 manual | — |
| A27 | VIS.19 Efeitos visuais | 👁 manual | — |
| A28 | VIS.11 Tratamento de cor | 🤖+👁 automático + conferência | saturação/matiz medidos + olho |
| A28 | VIS.12 Textura da imagem | 👁 manual | — |
| A29 | CTX.11 Zonas seguras da plataforma | 👁 manual | — |
| A29 | CON.12 Texto na tela (conteúdo) | 🤖+👁 automático + conferência | OCR tesseract nos quadros-chave (conferir) |
| A29 | VIS.16 Tipografia e texto animado | 🤖+👁 automático + conferência | OCR mostra onde há texto; estilo é manual |
| A29 | VIS.17 Legendas | 👁 manual | — |
| A29 | VIS.18 Grafismos | 👁 manual | — |
| A29 | ENC.01 Corte x batida | 🤖+👁 automático + conferência | cálculo automático |
| A29 | ENC.03 Texto x fala | 👁 manual | — |
| A29 | ENC.04 Efeito sonoro x evento visual | 👁 manual | — |
| A29 | ENC.09 Imagem x fala | 👁 manual | — |
| A30 | CTX.04 Duração total | 🤖 automático | ffprobe |
| A30 | CTX.05 Resolução e proporção | 🤖 automático | ffprobe |
| A30 | CTX.06 Taxa de quadros | 🤖 automático | ffprobe |
| A30 | CTX.07 Codec, bitrate e container | 🤖 automático | ffprobe |
| A30 | CTX.09 Metadados e faixas extras | 🤖 automático | ffprobe |
| A30 | CTX.10 Área útil da imagem | 🤖 automático | ffmpeg cropdetect |
## Estudo B · Direção de áudio

| fundamento | itens de medição | como extrair | ferramenta |
|---|---|---|---|
| B01 | AUD.17 Clima sonoro x emoção | 👁 manual | — |
| B02 | AUD.03 Voz: ritmo e entonação | 🤖+👁 automático + conferência | transcrição + detecção de silêncio |
| B02 | AUD.04 Voz: captação e tratamento | 👁 manual | — |
| B02 | ENC.02 Corte x fala | 🤖+👁 automático + conferência | cálculo automático |
| B03 | CON.10 Densidade de fala | 🤖+👁 automático + conferência | a partir da transcrição |
| B03 | AUD.02 Voz: quem e como soa | 👁 manual | — |
| B03 | AUD.03 Voz: ritmo e entonação | 🤖+👁 automático + conferência | transcrição + detecção de silêncio |
| B04 | AUD.11 Ambiente e foley | 👁 manual | — |
| B05 | AUD.11 Ambiente e foley | 👁 manual | — |
| B06 | AUD.11 Ambiente e foley | 👁 manual | — |
| B07 | AUD.10 Efeitos sonoros | 🤖+👁 automático + conferência | onsets librosa como candidatos + ouvido |
| B07 | ENC.04 Efeito sonoro x evento visual | 👁 manual | — |
| B08 | AUD.01 Inventário de fontes sonoras | 👁 manual | — |
| B09 | AUD.05 Música: identidade | 👁 manual | — |
| B09 | AUD.06 Música: BPM e batidas | 🤖+👁 automático + conferência | librosa beat_track (conferir; erra o dobro/metade) |
| B09 | AUD.07 Música: estrutura e energia | 🤖+👁 automático + conferência | curva RMS + ouvido |
| B09 | AUD.08 Música: tonalidade | 🤖+👁 automático + conferência | librosa chroma + perfil Krumhansl (estimativa) |
| B09 | AUD.09 Música: origem e licença | 👁 manual | — |
| B09 | AUD.17 Clima sonoro x emoção | 👁 manual | — |
| B09 | ENC.01 Corte x batida | 🤖+👁 automático + conferência | cálculo automático |
| B09 | ENC.07 Música x estrutura | 👁 manual | — |
| B10 | ENC.07 Música x estrutura | 👁 manual | — |
| B11 | AUD.07 Música: estrutura e energia | 🤖+👁 automático + conferência | curva RMS + ouvido |
| B11 | AUD.13 Loudness | 🤖 automático | ffmpeg ebur128 |
| B11 | ENC.05 Energia sonora x ritmo de corte | 🤖+👁 automático + conferência | correlação automática |
| B12 | AUD.12 Silêncios | 🤖 automático | ffmpeg silencedetect |
| B12 | ENC.11 Silêncio x imagem | 👁 manual | — |
| B13 | CTX.08 Formato do áudio | 🤖 automático | ffprobe |
| B13 | AUD.15 Espacialização | 🤖 automático | correlação entre canais |
| B15 | AUD.04 Voz: captação e tratamento | 👁 manual | — |
| B17 | AUD.16 Espectro | 🤖+👁 automático + conferência | espectrograma + ouvido |
| B19 | AUD.01 Inventário de fontes sonoras | 👁 manual | — |
| B19 | AUD.14 Mixagem voz x música | 🤖+👁 automático + conferência | curva RMS + ouvido |
| B20 | CTX.04 Duração total | 🤖 automático | ffprobe |
| B20 | CTX.08 Formato do áudio | 🤖 automático | ffprobe |
| B20 | AUD.13 Loudness | 🤖 automático | ffmpeg ebur128 |
## Novos estudos

| fundamento | itens de medição | como extrair | ferramenta |
|---|---|---|---|
| Estudo C · Produção de personagens e cenários | VIS.12 Textura da imagem | 👁 manual | — |
| Estudo C · Produção de personagens e cenários | VIS.19 Efeitos visuais | 👁 manual | — |
| Estudo C · Produção de personagens e cenários | MON.13 Ferramenta e estilo provável | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.01 Transcrição com tempos | 🤖+👁 automático + conferência | faster-whisper (conferir nomes, gírias e termos técnicos) |
| Estudo D · Roteiro e texto | CON.02 Mensagem central | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.03 Estrutura em blocos | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.04 Gancho (0-3 s) | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.05 Curva de tensão | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.06 Ponto de vista e narrador | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.08 Argumentos e provas | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.09 Linguagem e tom | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.10 Densidade de fala | 🤖+👁 automático + conferência | a partir da transcrição |
| Estudo D · Roteiro e texto | CON.11 Chamada para ação | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.12 Texto na tela (conteúdo) | 🤖+👁 automático + conferência | OCR tesseract nos quadros-chave (conferir) |
| Estudo D · Roteiro e texto | CON.13 Referências e intertexto | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.14 Surpresa e humor | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.15 Final e loop | 👁 manual | — |
| Estudo D · Roteiro e texto | CON.16 Subtexto | 👁 manual | — |
| Estudo D · Roteiro e texto | VIS.17 Legendas | 👁 manual | — |
| Estudo D · Roteiro e texto | MON.07 Organização do tempo | 👁 manual | — |
| Estudo D · Roteiro e texto | MON.11 Primeiro corte | 🤖+👁 automático + conferência | derivado de MON.01 |
| Estudo D · Roteiro e texto | ENC.03 Texto x fala | 👁 manual | — |
| Estudo D · Roteiro e texto | ENC.09 Imagem x fala | 👁 manual | — |
| Estudo D · Roteiro e texto | ENC.10 Anatomia do gancho | 👁 manual | — |
| Estudo E · Verificação e identidade | VIS.20 Marca | 👁 manual | — |
| Estudo E · Verificação e identidade | ENC.12 Assinatura | 👁 manual | — |
| Estudo E · Verificação e identidade | VER.01 Conferência das detecções | 👁 manual | — |
| Estudo E · Verificação e identidade | VER.02 Segunda passada com a ficha | 👁 manual | — |
| Estudo E · Verificação e identidade | VER.03 Teste de reconstrução | 👁 manual | — |
| Estudo F · Limites das ferramentas de IA | AUD.09 Música: origem e licença | 👁 manual | — |
## Seções gerais da Bíblia

| fundamento | itens de medição | como extrair | ferramenta |
|---|---|---|---|
| checklists A §7 e B §7 | VER.02 Segunda passada com a ficha | 👁 manual | — |
| vocabulário de 18 efeitos | AUD.10 Efeitos sonoros | 🤖+👁 automático + conferência | onsets librosa como candidatos + ouvido |
| §2 curva de cada cena | CON.03 Estrutura em blocos | 👁 manual | — |
| §2 formato e plataforma | CTX.11 Zonas seguras da plataforma | 👁 manual | — |
| §2 gênero e tom | CTX.02 Gênero e objetivo | 👁 manual | — |
| §2 objetivo | CTX.02 Gênero e objetivo | 👁 manual | — |
| §2 objetivo | CTX.12 Intenção em uma frase | 👁 manual | — |
| §2 objetivo e intenção emocional | CTX.13 Emoção dominante | 👁 manual | — |
| §2 público | CTX.03 Público presumido | 👁 manual | — |
| §2 referências | CTX.01 Origem | 👁 manual | — |
| §3 montagem | MON.04 Tipos de corte | 👁 manual | — |
| §3 montagem | MON.05 Transições | 🤖+👁 automático + conferência | blackdetect acha fades para preto; o resto é olho |
| §4 ducking | AUD.14 Mixagem voz x música | 🤖+👁 automático + conferência | curva RMS + ouvido |
| §4 processos | AUD.04 Voz: captação e tratamento | 👁 manual | — |
| §5 acervo | CTX.01 Origem | 👁 manual | — |

Itens sem ferramenta são de olho e ouvido. Ferramentas: `ferramentas/README.md`. Limites de cada medição: Estudo E.
