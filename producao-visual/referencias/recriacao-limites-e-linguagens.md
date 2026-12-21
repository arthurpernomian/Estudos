# Recriação: limites, linguagens e gargalos

_PROPOSTA de 21/12/2026, ainda não aprovada pelo usuário. Responde à pergunta:_
> "Ao recriar esses elementos existe algum limite. Qual a linguagem de programação obtem o melhor resultado? As kinguagens tem usos específicos? Você tem algum gargalo para conseguir replicar essas informações? Como resolver?"

Os fatos sobre o ambiente foram verificados nesta sessão (21/12/2026). As fontes estão no fim. O que vem de memória está marcado como "não conferido". São um retrato datado: o ambiente muda entre sessões e entre a nuvem e o computador local, então confira programas, recursos e licenças antes de executar.

---

## 1. Limites da recriação: o que o vídeo final não entrega

| o que se perde | por quê | como contornar |
|---|---|---|
| **Material bruto** (filmagem, atores, locação, objetos) | o vídeo só traz o resultado, não o que foi gravado | filmar de novo, usar banco de imagens ou gerar com IA (ver §3) |
| **Qualidade original** | a plataforma recomprime; detalhe, gradiente e cor se perdem | recriar na melhor qualidade possível e comparar no mesmo formato final |
| **Faixas de áudio separadas** (voz, música, efeitos) | podem faltar no mix final. Inventarie antes os fluxos, canais e stems disponíveis | separação de fontes por IA (ex.: Demucs). Fica imperfeita, com "vazamento" entre faixas |
| **Parâmetros exatos dos efeitos** (curvas de animação, keyframes, LUT, plugin) | ficam no arquivo do projeto, que não é publicado | medir quadro a quadro: rastrear um objeto e ajustar a curva de aceleração; comparar a cor com o original até a diferença ficar mínima |
| **Fonte tipográfica exata** | só aparece renderizada | identificar (ex.: WhatTheFont) ou usar uma parecida do Google Fonts; conferir a licença |
| **Atuação, carisma, timing humano** | não é parâmetro técnico | direção da pessoa que grava; a ficha dá a referência (ritmo de fala, pausas, gestos) |
| **Música** | tem direito autoral | trilha parecida em BPM, tonalidade, instrumentação e estrutura (biblioteca livre ou música gerada) |
| **Pessoas reais e marcas** | imagem, voz e marca são protegidas | recriar a **técnica**, nunca a identidade: não clonar rosto ou voz de pessoa real sem autorização, não imitar marca |

**Limite de princípio:** recriar serve para aprender e aplicar a técnica (estrutura, ritmo, linguagem visual e sonora) em conteúdo próprio. Copiar o conteúdo, a música ou a identidade de alguém é outra coisa e tem limite legal.

## 2. Linguagens: cada uma tem seu uso

Não existe "a melhor linguagem". Na prática, vídeo é feito por **várias camadas de ferramentas**, e cada linguagem domina uma delas. O melhor resultado vem de combiná-las.

| linguagem / formato | para que serve na recriação | ponto forte | ponto fraco |
|---|---|---|---|
| **Python** | análise (OpenCV, librosa, Whisper), automação, chamadas a APIs de IA, MoviePy, OpenTimelineIO | o maior ecossistema de análise e IA; é o "maestro" da linha de produção | ruim para animação de texto e grafismos refinados |
| **FFmpeg (linguagem de filtros)** | montagem final: cortes com precisão de quadro, concatenação, sobreposição, texto simples, LUT de cor, transições (`xfade`), mixagem e normalização de áudio (`loudnorm`), exportação | precisão de tempo e codificação; roda em qualquer lugar | sintaxe difícil; não é editor visual; animação complexa fica trabalhosa |
| **TypeScript/JavaScript + React (Remotion)** ou **Motion Canvas** | motion graphics: legendas animadas palavra a palavra, tipografia cinética, gráficos, templates repetíveis, tudo sincronizado por código | é o melhor caminho por código para o "visual de rede social" (texto que entra na batida, destaques, barras) | precisa de Node e navegador para renderizar (os dois existem aqui) |
| **GLSL (shaders)** | efeitos e transições por pixel: glitch, distorção, brilho, grading criativo | controle total e rápido na placa de vídeo | especializado; aqui não há placa de vídeo, então renderiza devagar |
| **Python no Blender (bpy)** | 3D, movimentos de câmera virtuais, composição, objetos e cenários | 3D completo e gratuito | Blender 4.5.18 instalado em `/opt/blender-4.5.18-linux-x64/` (verificado em 21/12/2026, na verificação das etapas 7–9; registros anteriores diziam "não instalado"). Renderizar sem placa de vídeo é lento: medir o tempo por quadro em cada ambiente |
| **JavaScript do After Effects (expressões e ExtendScript)**, **UXP do Premiere**, **Python/Lua do DaVinci Resolve** | automatizar o editor profissional que a pessoa já usa | o resultado fica num programa de edição de verdade, ajustável à mão | só funciona no computador com o programa instalado |
| **OpenTimelineIO / EDL / XML** (formatos, não linguagens) | levar a lista de cortes extraída para uma timeline editável no Premiere, Resolve ou Final Cut | liga a análise (Python) à edição humana | não carrega efeitos complexos |
| **C++** | só para criar ferramentas ou plugins novos (OpenFX) | desempenho | desnecessário para recriar |

**Recomendação (proposta):**
1. **Python** para analisar, orquestrar e comparar (já é o que as ferramentas do repositório usam).
2. **FFmpeg** para cortar, montar, cuidar do áudio e exportar.
3. **Remotion (TypeScript)** quando o vídeo tiver muito texto animado e grafismos.
4. **Exportar a timeline (OpenTimelineIO)** quando a pessoa for finalizar num editor profissional.

**Alternativas consideradas:**
- **MoviePy sozinho:** é mais simples, mas tem menos precisão e desempenho que o FFmpeg direto.
- **Motion Canvas no lugar do Remotion:** é bom para animações explicativas, mas tem ecossistema menor para vídeo de rede social.
- **Editor gráfico (CapCut, Premiere):** é o melhor para o ajuste fino feito à mão, mas eu não opero esses programas daqui (ver §3).

## 3. Meus gargalos, e como resolver cada um

| gargalo | consequência | solução |
|---|---|---|
| **Não assisto nem escuto em tempo real.** Vejo quadros como imagens e o som como dados (transcrição, curvas, espectrograma) | movimento sutil, "sensação" de timing, timbre e mixagem eu deduzo por medição, não percebo | (a) mais quadros nos momentos-chave (tiras quadro a quadro de transições e animações); (b) medições de movimento e som; (c) **você confere o que é de ouvido e de olho** (itens "semi" da ficha); (d) comparação numérica entre original e recriação (abaixo) |
| **Não tenho o material bruto** | preciso de imagem e som para montar | sua filmagem; banco de imagens; geração por IA com os serviços já conectados (ElevenLabs: voz, música, imagem e vídeo; ImagineArt e OpenArt: imagem e vídeo; OpenAI). **Gastam créditos**, e eu sempre peço antes. Vídeo gerado ainda falha em consistência de personagem, texto dentro da imagem, física e duração (clipes curtos) |
| **Sem placa de vídeo neste ambiente** (verificado em 21/12/2026: 4 CPUs, 15 GB de RAM, sem `nvidia-smi`; conferir de novo em outro ambiente) | modelos pesados ficam lentos: Whisper grande, separação de áudio, upscale, Blender | modelos menores; trechos curtos; rodar o pesado no seu computador (conexão remota) ou em serviço na nuvem |
| **Não opero editores gráficos daqui** (Premiere, After Effects, CapCut) | o acabamento manual fica com você | eu entrego tudo pronto por código (FFmpeg/Remotion) **ou** uma timeline (OpenTimelineIO/XML) para você abrir no editor; também existe a opção de controlar o seu computador remotamente |
| **Download de plataformas bloqueado** (verificado: o YouTube pediu login para provar que não é robô) | não consigo baixar por link | você envia o arquivo; ou o download roda no seu computador |
| **Fontes tipográficas:** só 119 instaladas aqui | a tipografia pode ficar diferente | instalar a fonte identificada (Google Fonts) ou você enviar o arquivo da fonte |
| **Memória entre sessões e limite de contexto** | vídeos longos geram dados demais; as sessões esquecem | o repositório guarda tudo (fichas, decisões, estado); analisar por blocos |
| **Gosto e intenção** são subjetivos | "parecido" em números pode não "parecer" na tela | sua aprovação vira referência fixa (regra do `CLAUDE.md`) |

## 4. Como saber se a recriação ficou boa

É o mesmo princípio da calibração: **comparar com o gabarito**, que aqui é o próprio original. Ferramenta construída em 21/12/2026: `ferramentas/comparar.py ORIGINAL RECRIACAO SAIDA`, calibrada com uma cópia recodificada e uma variante com diferenças conhecidas (resultado registrado em `ferramentas/calibracao-resultado.md`).

Antes de comparar, defina o tipo de tarefa, porque muda o que conta como "ficou bom": numa **restauração ou cópia fiel**, a meta é ficar o mais perto possível do original; numa **criação própria no estilo de uma referência**, declare antes quais atributos devem ser transferidos (ritmo, paleta, tipo de corte) e quais podem mudar. O comparador dá um diagnóstico parcial: ele não substitui olhar e ouvir.

1. **Rodar o `extrair.py` nos dois vídeos.**
2. **Comparar os números:**
   - **ritmo:** diferença nos tempos de corte e na duração de cada plano;
   - **som:** BPM, loudness e curva de energia;
   - **cor:** distância de cor (ΔE2000) entre a cor dominante principal de cada par de planos. Comparar paletas inteiras de duas imagens é outro procedimento, feito pelo `verificar_imagem.py`;
   - **imagem:** curvas de brilho e saturação;
   - **texto:** se o texto lido por OCR nos quadros amostrados é parecido. O instante em que o texto entra e sai não é medido assim: conferir à parte, quadro a quadro;
   - **fala:** palavras por minuto.
3. **Medir a semelhança visual de cada plano** (SSIM, índice de semelhança estrutural; o FFmpeg daqui tem o filtro `ssim`). Só faz sentido entre quadros que mostram a mesma coisa, alinhados e do mesmo tamanho: o filtro recusa tamanhos diferentes (testado em 21/12/2026: 80×48 contra 60×48 dá erro). Se a recriação tem outro formato (por exemplo, 16:9 contra 9:16), prepare antes cópias alinhadas e anote como alinhou. SSIM mede estrutura de imagem, não estilo.
4. **Gerar um vídeo lado a lado** (original | recriação), para você julgar de olho e de ouvido.
5. **Juntar tudo num relatório** de onde a recriação se afasta do original, em ordem de importância (começando pelos elementos da "assinatura", ENC.12).

## Fontes

Verificado nesta sessão (21/12/2026): ausência de GPU (`nvidia-smi` inexistente), 4 CPUs e 15 GB de RAM, Node 22 instalado, Blender ausente na primeira checagem e Blender 4.5.18 presente em `/opt` na verificação das etapas 7–9, filtros do FFmpeg disponíveis (`ssim`, `psnr`, `xfade`, `lut3d`, `loudnorm`, `drawtext`, `zoompan`; `libvmaf` ausente), 119 fontes instaladas, download do YouTube bloqueado pela checagem de robô.

Isso é um retrato datado. Em outro ambiente, conferir com `ffmpeg -version`, `ffmpeg -filters`, `nproc`, `free -g` e o gerenciador de pacotes. A falta de `nvidia-smi` indica que não há placa NVIDIA visível, mas não exclui outros tipos de aceleração.

Referências (de memória, **não conferidas** nesta sessão, salvo indicação):
- FFmpeg Filters Documentation. ffmpeg.org/ffmpeg-filters.html (a página foi aberta em 21/12/2026, mas o texto veio cortado; as opções de `ssim`, `silencedetect`, `cropdetect` e `ebur128` foram conferidas com `ffmpeg -h filter=…`)
- Remotion, documentação oficial. remotion.dev/docs
- Motion Canvas, documentação oficial. motioncanvas.io
- Blender Python API. docs.blender.org/api
- OpenTimelineIO (Academy Software Foundation). opentimelineio.readthedocs.io
- Adobe After Effects Scripting Guide; DaVinci Resolve Scripting README (vem com o programa).
- Wang, Z., Bovik, A. C., Sheikh, H. R., Simoncelli, E. P. (2004). *Image Quality Assessment: From Error Visibility to Structural Similarity*. IEEE Transactions on Image Processing 13(4). (SSIM.)
- Li, Z. et al. (2016). *Toward a Practical Perceptual Video Quality Metric* (VMAF). Netflix Technology Blog.
- Défossez, A. (2021). *Hybrid Spectrogram and Waveform Source Separation*. ISMIR Workshop on Music Source Separation. (Demucs.)
- CIE (2004). *Colorimetry*, CIE 15:2004, e Sharma, G. et al. (2005), *The CIEDE2000 Color-Difference Formula*. Color Research & Application 30(1). (ΔE.)

## Interpretação do relatório

_PROPOSTA de 21/12/2026, aguardando aprovação do usuário._

**Como o comparador acha o plano correspondente.** Para cada plano do original, ele pega o instante do meio do plano e procura o plano da recriação que está nesse mesmo instante. Isso funciona quando a recriação segue a mesma ordem e duração. Se a recriação tem um plano a mais no começo, tudo depois fica deslocado e o comparador passa a comparar planos errados (ou o mesmo plano duas vezes). Por isso, antes de ler os números, confira se os pares mostram a mesma ação. Se a recriação foi remontada, faça à mão uma lista de marcos ("o soco", "a virada") e compare trecho a trecho.

**Atraso dos cortes: média com sinal e erro absoluto.** Registre os cortes a mais, os que faltaram, o atraso médio com sinal (positivo = recriação atrasada) e o erro absoluto médio (o tamanho do erro, sem sinal). Os dois são necessários: se um corte está 0,1 s adiantado e outro 0,1 s atrasado, a média com sinal dá zero, como se estivesse perfeito, mas o erro absoluto médio mostra 0,1 s.

**A nota geral.** Ela junta só os itens que puderam ser medidos, com tolerâncias e pesos escolhidos pelo projeto (não são normas). Diga quantos itens entraram antes de comparar notas de duas recriações. Mantenha separados: requisitos de entrega, fidelidade aos atributos escolhidos, técnica, estilo e efeito no público. Uma nota alta não pode esconder uma falha de sincronia ou de acessibilidade.

**Tolerância de loudness.** A EBU R 128-2023 pede −23,0 LUFS e só admite ±1,0 LU quando atingir o alvo não é viável na prática, como em programas ao vivo; para erro de medição admite ±0,2 LU (aberta e conferida em 21/12/2026). A tolerância que o comparador usa entre original e recriação é escolha do projeto, não regra da norma. Ver [FFmpeg, filtros](https://ffmpeg.org/ffmpeg-filters.html) e [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf).
