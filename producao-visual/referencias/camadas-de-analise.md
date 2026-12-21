# Camadas de análise: o que extrair, como extrair, o que cruzar e como verificar

_PROPOSTA de 21/12/2026, ainda não aprovada pelo usuário. Responde ao pedido:_
> "Em cada uma dessas camadas, busque todas as informações disponiveis que tem em cada uma delas. Além do que você citou, o que mais teria dentro dessas categorias? Veja também como conseguir extrair essas informacoes da producao audiovisual. Tem informacoes que são correlacionadas e precisam ser analisadas juntas? Como você conseguiria garantir que as informações foram extraidas com exito? precisa de uma verificação que garanta o check-list delas."

Arquivos relacionados:
- **Lista completa de itens (94):** [`catalogo-de-itens.md`](catalogo-de-itens.md), gerado de [`../modelos/checklist.yaml`](../modelos/checklist.yaml), que é a fonte única.
- **Ferramentas:** [`../../ferramentas/README.md`](../../ferramentas/README.md).

---

## 1. As camadas (eram 3, agora são 7)

| camada | o que cobre | por que é separada |
|---|---|---|
| 0. Contexto e técnico | origem, gênero, público, duração, resolução, fps, codec, áudio, tarjas, zonas seguras, intenção, emoção | sem isso não se sabe *para que* o vídeo foi feito nem com que limites |
| 1. Conteúdo | transcrição, tese, estrutura em blocos, gancho, curva de tensão, narrador, argumentos, tom, densidade de fala, CTA, texto na tela, referências, humor, loop, subtexto | o "o quê" |
| 2. Áudio | fontes sonoras, voz (timbre, ritmo, captação), música (BPM, estrutura, tom, licença), efeitos, ambiente, silêncios, loudness, mixagem, estéreo, espectro | costuma ditar o ritmo do corte |
| 3. Visual | tamanho de plano, ângulo, composição, movimento, lente, foco, luz, exposição, paleta, tratamento de cor, textura, velocidade, direção de arte, pessoas, tipografia, legendas, grafismos, VFX, marca | o "como se vê" |
| 4. Montagem | lista de cortes, estatística e curva de ritmo, tipos de corte, transições, continuidade, tempo, repetições, congelamentos, A/B-roll, primeiro corte, fechamento | é uma camada própria, não parte do visual |
| 5. Encaixe | 12 cruzamentos entre camadas (abaixo) | é onde as recriações falham |
| 6. Verificação | conferência das detecções, segunda passada, teste de reconstrução | garante que a ficha está certa, não só cheia |

Cada item tem um tipo de extração:
- **🤖 auto** (12 itens): medição determinística. O script mede e marca como feito.
- **🤖+👁 semi** (23): o script entrega dados, e uma pessoa confere e interpreta. Detecção estatística sempre erra um pouco.
- **👁 manual** (59): só olho e ouvido. Mesmo assim, o script ajuda com quadros-chave, folha de contato e linha do tempo.

## 2. Como extrair

O script `ferramentas/extrair.py` faz tudo localmente. Nenhum dado sai da máquina.

| o que | técnica | ferramenta |
|---|---|---|
| dados técnicos | leitura do container | ffprobe |
| cortes | diferença entre quadros consecutivos (*scene score*), com limiar | ffmpeg `select=gt(scene,…)` |
| cortes fracos | mesma medida abaixo do limiar, listada para conferência | idem |
| tarjas, telas pretas, congelamentos | `cropdetect`, `blackdetect`, `freezedetect` | ffmpeg |
| brilho, contraste, saturação, matiz | estatística de pixels a 5 quadros/s | OpenCV |
| movimento | fluxo óptico de Farnebäck (magnitude média) | OpenCV |
| paleta | k-means nas cores dos quadros-chave | scikit-learn |
| planos repetidos | comparação de miniaturas 16×16 coloridas | numpy |
| texto na tela | OCR na imagem normal e na invertida; fica a leitura de maior confiança | Tesseract |
| loudness | EBU R128 / ITU-R BS.1770 | ffmpeg `ebur128` |
| silêncios | trechos abaixo de -40 dB por ≥0,5 s | ffmpeg `silencedetect` |
| BPM e batidas | rastreamento por programação dinâmica | librosa `beat_track` |
| tonalidade | cromagrama comparado aos perfis de Krumhansl-Kessler | librosa |
| ataques sonoros (candidatos a efeitos) | detecção de onsets | librosa |
| estéreo | correlação entre canais, razão lado/meio | numpy |
| espectro | energia por faixa, centroide, espectrograma | librosa, ffmpeg |
| fala | transcrição com tempo por palavra | faster-whisper (modelo Whisper, local) |

O script gera:
- **`linha-do-tempo.png`**: todas as camadas alinhadas no mesmo eixo de tempo (planos coloridos pela cor dominante, duração dos planos, som com batidas e silêncios, brilho e saturação, movimento, fala), com os cortes cruzando tudo. É a principal ferramenta para ver correlações.
- **`folha-de-contato.jpg`**: um quadro por plano, com número e tempo. Serve para conferir os cortes e para os itens visuais manuais.

## 3. Informações que precisam ser analisadas juntas

Algumas perguntas só fazem sentido cruzando camadas. A ficha só aceita um cruzamento como feito quando os itens de que ele depende já estão resolvidos.

| id | cruzamento | por que importa | como |
|---|---|---|---|
| ENC.01 | corte × batida | edição "na música" é uma das assinaturas mais copiadas | automático: % de cortes até ±80 ms de uma batida, **comparado com o acaso** |
| ENC.02 | corte × fala | cortar na pausa é invisível; cortar no meio da palavra é jump cut proposital | automático: cada corte é classificado como no silêncio, entre palavras, no meio da palavra ou fora da fala |
| ENC.03 | texto × fala | texto que antecipa, repete ou contradiz a fala muda a leitura | manual, com transcrição e OCR |
| ENC.04 | efeito sonoro × evento visual | whoosh na transição, pop no texto: dá "acabamento" | automático (% de cortes com ataque sonoro) + ouvido |
| ENC.05 | energia sonora × ritmo de corte | trechos intensos têm planos mais curtos? | automático: correlação de Spearman |
| ENC.06 | cor/luz × narrativa | mudança de cor nas viradas da história | manual, com a linha do tempo |
| ENC.07 | música × estrutura | drop ou corte da música coincidindo com a virada | manual |
| ENC.08 | movimento × ritmo | câmera ou sujeito acompanhando o andamento | manual, com a linha do tempo |
| ENC.09 | imagem × fala | redundante, complementar ou contraditória | manual |
| ENC.10 | anatomia do gancho | o que som, imagem, texto e fala fazem juntos nos 3 primeiros segundos | manual |
| ENC.11 | silêncio × imagem | pausa dramática, respiro | manual |
| ENC.12 | assinatura | os 3 a 5 elementos que carregam o efeito: a prioridade da recriação | síntese final |

**Cuidado com coincidência.** Num vídeo com batida rápida, muitos cortes caem "na batida" por acaso. Por isso o ENC.01 mostra também a porcentagem esperada pelo acaso. Só conta como "edição na batida" quando fica bem acima dela: ≥50% dos cortes e ≥2× o acaso.

## 4. Como garantir que a extração deu certo: 4 níveis de verificação

1. **A ferramenta está calibrada?** `ferramentas/teste_calibracao.py` gera um vídeo com respostas conhecidas (cortes, batidas, silêncio, texto, fala, plano repetido, movimento, fade). Depois roda o extrator e compara com o gabarito. Também planta 8 tipos de erro numa ficha para ver se o verificador pega todos. **Resultado de 21/12/2026: 27/27 checagens passaram, em duas rodadas seguidas; com o comparador e o verificador de identidade, 39/39** ([`../../ferramentas/calibracao-resultado.md`](../../ferramentas/calibracao-resultado.md)).
2. **A extração deste vídeo está íntegra?** O próprio extrator confere:
   - se todos os arquivos existem;
   - se os planos cobrem o vídeo sem buraco;
   - se as durações de áudio e vídeo batem;
   - se o BPM e a taxa de cortes são plausíveis;
   - se a transcrição foi gerada.

   O resultado sai no `relatorio.md`. Se alguma checagem falhar, o script termina com erro.
3. **A ficha está completa e com prova?** `ferramentas/verificar_ficha.py` só aprova quando:
   - todos os 94 itens estão resolvidos;
   - todo "feito" tem valor e **evidência verificável**: tempos dentro da duração do vídeo ou arquivos que existem;
   - todo item semiautomático tem **conferência humana** anotada;
   - todo "não se aplica" tem justificativa;
   - nenhuma correlação foi marcada antes dos itens de que depende;
   - os arquivos da extração não foram apagados nem alterados (hash SHA-256).
4. **A ficha está certa, e não só cheia?** Os três itens de verificação humana:
   - **VER.01**: conferir as detecções na folha de contato e no ouvido.
   - **VER.02**: segunda passada no vídeo lendo a ficha.
   - **VER.03**: teste de reconstrução. Só com a ficha, dá para descrever o vídeo plano a plano? A prova final é a recriação comparada lado a lado com o original.

## 5. Limites conhecidos (registrados na calibração)

| problema achado | o que foi feito | o que ainda falta |
|---|---|---|
| Corte entre dois planos de cor parecida teve pontuação 0,27 (limiar 0,30) e passou despercebido | o extrator lista "cortes fracos" (0,15 a 0,30) para conferência em MON.01 | calibrar o limiar num vídeo real anotado à mão |
| Corte entre laranja e verde de **brilho parecido** não foi detectado: a detecção de cena do FFmpeg mede só a luminância (pontuação 0,23) | segunda medida, em RGB (`--limiar-cor 0.5`): os cortes passaram a pontuar 0,85 a 1,0, e o maior valor fora de corte foi 0,047 | o limiar de cor não foi calibrado em vídeo real (risco de falso positivo com flash ou movimento rápido) |
| **1º vídeo real (21/12/2026):** OCR devolveu só ruído em quadros ilustrados (texturas e grama viram "letras"); o texto real ("1000 LB", "41", placar) não foi lido | nenhum ainda; itens CON.12/VIS.16 dependem de conferência humana | filtrar por dicionário e confiança, ou usar um modelo de visão para ler texto em cena |
| **1º vídeo real:** com limiar 0,3 o extrator achou 38 cortes e **perdeu 9** (chicotes borrados, cortes entre planos de cor parecida). Gabarito humano: 47 cortes. Limiar 0,3 → acerto 100%, cobertura 81%. Limiar 0,15 + cor 0,3 → 53 detectados, acerto 89% (6 falsos: fusão, pose, fumaça), cobertura 100% | padrão mudado para 0,15 / 0,3 (calibração sintética continua 39/39); `--cortes-conferidos` usa o gabarito humano na divisão em planos | o gabarito só conferiu candidatos com pontuação ≥0,15: cortes abaixo disso, se houver, não foram verificados |
| Fusões e transições graduais não viram corte | o fade para preto é achado pelo `blackdetect` | fusões continuam sendo conferência visual (MON.05) |
| OCR leu "PAUAVRA" no lugar de "PALAVRA" (texto branco sobre amarelo) e cortou letras de texto que encostava na borda | lê a imagem normal e a invertida e fica com a leitura de maior confiança; só amplia quadros pequenos | fontes estilizadas e texto animado continuam frágeis; OCR é sempre "semi" |
| Transcrição de voz sintética curta detectou o idioma errado | opção `--idioma pt` | conferir nomes próprios e gírias |
| Comparação de planos por dHash achou "iguais" todos os planos de cor chapada | trocado por miniatura colorida 16×16 | – |
| BPM estimado em 117,5 para 120 real (resolução do estimador); pode errar o dobro ou a metade | tolerância de 5% e aviso na ficha | conferir no ouvido |
| Movimento por fluxo óptico mistura câmera e sujeito e não diz o tipo (pan, travelling...) | é "semi": o número aponta onde olhar | – |
| Silêncio a -40 dB/0,5 s ignora pausas curtas de fala | pausas curtas saem da transcrição (AUD.03) | – |
| A calibração é sintética: não mede falsos positivos em vídeo real (flashes, movimento rápido) | – | **próximo passo:** gabarito humano de 1 vídeo real |

## 6. Fontes

**Normas e documentação oficial:**
- EBU R 128, *Loudness normalisation and permitted maximum level of audio signals*. European Broadcasting Union. https://tech.ebu.ch/publications/r128
- ITU-R BS.1770, *Algorithms to measure audio programme loudness and true-peak audio level*. https://www.itu.int/rec/R-REC-BS.1770
- FFmpeg Filters Documentation (`select`/scene, `blackdetect`, `freezedetect`, `cropdetect`, `silencedetect`, `ebur128`). https://ffmpeg.org/ffmpeg-filters.html
- Documentação do librosa (`beat_track`, `onset_detect`, `chroma_cqt`). https://librosa.org/doc/

**Artigos dos métodos usados:**
- Farnebäck, G. (2003). *Two-Frame Motion Estimation Based on Polynomial Expansion*. SCIA. (Fluxo óptico.)
- Ellis, D. P. W. (2007). *Beat Tracking by Dynamic Programming*. Journal of New Music Research 36(1). (BPM.)
- Krumhansl, C. L. (1990). *Cognitive Foundations of Musical Pitch*. Oxford University Press. (Perfis de tonalidade.)
- McFee, B. et al. (2015). *librosa: Audio and Music Signal Analysis in Python*. Proc. SciPy.
- Radford, A. et al. (2023). *Robust Speech Recognition via Large-Scale Weak Supervision*. ICML. (Whisper.)
- Smith, R. (2007). *An Overview of the Tesseract OCR Engine*. ICDAR.
- Cutting, J. E., DeLong, J. E., Nothelfer, C. E. (2010). *Attention and the Evolution of Hollywood Film*. Psychological Science 21(3). (Duração de planos e ritmo.)

**Livros de referência para as categorias:**
- Bordwell, D., Thompson, K. *Film Art: An Introduction*. McGraw-Hill. (Mise-en-scène, fotografia, montagem, som.)
- Mascelli, J. V. (1965). *The Five C's of Cinematography*. (Planos, ângulos, continuidade, composição.)
- Block, B. *The Visual Story*. Focal Press. (Espaço, linha, forma, tom, cor, movimento, ritmo; contraste e afinidade.)
- Murch, W. *In the Blink of an Eye*. Silman-James. (Critérios de corte: emoção, história, ritmo...)
- Chion, M. (1994). *Audio-Vision: Sound on Screen*. Columbia University Press. (Relação som-imagem, "síncrese": base da camada de encaixe.)
- Salt, B. *Film Style and Technology: History and Analysis*. (Estatística de duração de planos.)

_As referências vêm do meu conhecimento. Os links das normas e da documentação são os endereços oficiais conhecidos e não foram abertos nesta sessão. Pela regra proposta no `CLAUDE.md`, devem ser conferidos quando um item depender deles._
