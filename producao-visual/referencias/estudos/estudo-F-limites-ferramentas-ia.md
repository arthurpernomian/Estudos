<!-- Estudo F da série de estudos por divisão da skill. Criado em 21/12/2026. PROPOSTA: aguardando aprovação do usuário. -->
# Estudo F · Limites das ferramentas de IA na produção de vídeo
**Versão 0.1 (proposta) · 21/12/2026 · complementa a Bíblia de produção audiovisual 1.0 sem repeti-la**

Use este estudo antes de escolher uma ferramenta de IA para uma etapa do vídeo, quando um resultado gerado
"sai errado", e quando uma ferramenta de análise (OCR, transcrição, detecção de corte, modelo de visão)
devolve um número em que você pretende confiar. Ele não diz qual ferramenta é a melhor. Diz o que cada classe
de ferramenta consegue, onde costuma falhar, como reconhecer a falha, como contorná-la e como conferir.

**Rótulos de evidência** (os mesmos da Bíblia): **observado** (visível ou audível no material), **medido**
(calculado, com o método indicado), **inferido** (hipótese explicada), **indeterminado** (faltam dados),
**proposto** (decisão ou recomendação ainda não testada). Afirmações sobre ferramentas trazem a **data em que
foram conferidas**; as que vieram de memória estão marcadas **"não conferido"**.

> **Aviso de validade.** Modelos de IA mudam de versão, de nome e de limite em semanas. Durante este próprio
> estudo, a página da Google sobre o Veo 3.1 informava que a versão de pré-visualização foi desligada em
> 22/10/2026 (conferido em 21/12/2026). Todo parâmetro abaixo é um retrato datado. Antes de usar, confira na
> documentação oficial (ver §14, "Como reconferir").

---

## 1. Escopo

### O que o estudo cobre
| Classe de ferramenta | Exemplos (sem preferência) | Uso no vídeo |
|---|---|---|
| C01 Geração de imagem por texto | imagem do ChatGPT / GPT Image, Imagen, FLUX, Midjourney, Ideogram, Stable Diffusion | quadros-chave, cenários, fundos, conceitos |
| C02 Edição de imagem (seleção, máscara, inpainting, outpainting) | edição com seleção do ChatGPT, endpoint de edição da OpenAI, preenchimento generativo, ferramentas de inpainting | trocar ou remover um elemento, ampliar quadro |
| C03 Imagem para vídeo e texto para vídeo | Veo / Gemini Omni, Runway, Kling, Luma Ray, Sora, Hailuo, Pika | planos animados, transições, ação |
| C04 Consistência de personagem e de ativos | referências múltiplas, "elementos"/"references", LoRA, IP-Adapter, ficha de personagem | manter a mesma figura entre planos |
| C05 Ampliação (upscale) e interpolação de quadros | Real-ESRGAN, Topaz, RIFE, FILM, ToonCrafter | resolução final, câmera lenta, suavizar cadência |
| C06 Voz sintética e clonagem de voz (TTS) | ElevenLabs, OpenAI TTS, Azure, vozes locais | narração, diálogo |
| C07 Música e efeitos sonoros gerados | Eleven Music / SFX, Suno, Udio, MusicGen, AudioGen | trilha, ambiência, impactos |
| C08 Transcrição de fala (ASR) | Whisper, serviços de nuvem | roteiro da referência, legendas, tempo das falas |
| C09 Leitura de texto na imagem (OCR) | Tesseract, OCR de nuvem, modelos de visão | texto na tela, placares, títulos |
| C10 Recorte e remoção de fundo, segmentação | rembg, SAM / SAM 2, ferramentas de "remove background" | separar personagem e cenário, máscaras |
| C11 Transferência de estilo | "no estilo desta imagem", Gram/AdaIN, filtros de estilo, vídeo-para-vídeo | dar a linguagem visual de uma referência |
| C12 Modelos de visão usados como juiz | GPT/Gemini/Claude avaliando imagens, CLIP/embeddings, métricas automáticas | conferir estilo, ler um quadro, dar nota |

Também entra a **detecção automática de corte** (algoritmo, não IA generativa), porque ela falhou no caso real e
alimenta as mesmas decisões.

### Fora do escopo, e por quê
| Fora | Motivo | Onde fica |
|---|---|---|
| Como dirigir imagem e som (composição, luz, mixagem) | já está na Bíblia (30 fundamentos visuais, 20 sonoros) | Bíblia, estudos A e B |
| Como construir, rigar, animar e compor personagens e cenários | é o estudo de produção de personagens e cenários | estudo próprio da divisão |
| Roteiro, texto e tom | estudo próprio | estudo de roteiro e texto |
| Conferência de identidade (portão, deriva) | estudo próprio; aqui só o limite do juiz automático | estudo de verificação e identidade |
| Preços, planos e créditos de cada serviço | mudam rápido demais e o usuário decidiu não gastar créditos | consultar na hora, com o usuário |
| Questões jurídicas completas (direitos autorais, uso de voz) | exigem fonte jurídica; aqui só o sinal técnico (memorização, semelhança) | registrar como pendência |
| Treinar ou ajustar modelos (fine-tuning, LoRA próprio) | não há placa de vídeo no ambiente; citado só como opção | — |

### Para que vídeos vale
Para qualquer vídeo em que alguma etapa use IA: animação 2D, 3D, mista (como o What If), explicativo com
grafismo, documentário com reconstituição, vídeo com atores e efeitos, vídeo curto vertical. Em cada classe, a
§5 diz em que estilos a ferramenta costuma servir e em quais costuma atrapalhar.

---

## 2. Relação com a Bíblia (para não duplicar)

| Fundamento da Bíblia | O que este estudo acrescenta |
|---|---|
| Visual 20 Figurino e identidade · 30 Consistência temporal | por que a IA perde identidade entre gerações e como contornar (L01, L02, C04) |
| Visual 22 Peso e mecânica corporal · 23 Movimentos secundários | por que vídeo gerado escorrega pés, funde membros e perde peso (L06, C03) |
| Visual 24 Cadência e manipulação do tempo | o que a interpolação inventa entre quadros (C05) |
| Visual 27 Efeitos visuais e composição digital | bordas de recorte, sombra de contato, luz que não integra (C10, L09) |
| Visual 29 Texto e grafismo | texto gerado ilegível ou trocado; OCR que não lê o texto da tela (L05, C09) |
| Áudio: voz, música, efeitos | prosódia, pronúncia, números, artefatos de voz sintética, repetição musical (C06, C07) |
| Instrução para a IA (§4 da Bíblia) | quando a "IA que analisa" erra: transcrição, OCR, juiz (C08, C09, C12) |
| "Limites de inferência técnica" (estudo A) | o mesmo princípio aplicado às ferramentas: descreva o efeito, não confie no número sem calibração |

---

## 3. O que permanece com qualquer ferramenta

| Critério permanente | O que pode variar | Como conferir |
|---|---|---|
| A ferramenta é uma etapa, não o processo | quais etapas usam IA e quais são feitas à mão, em 3D ou por código | desenhe o processo e marque o que cada ferramenta entrega e recebe |
| O modelo tem um "jeito padrão" e volta para ele | a força desse puxão em cada modelo e estilo | gere sem referência; o que aparecer é o padrão; compare com o resultado "com referência" |
| Texto descreve mal um estilo de desenho; estrutura e pixels descrevem bem | quanta estrutura cada ferramenta aceita (referência, máscara, contorno, pose, profundidade, quadro inicial e final) | troque um adjetivo por uma medida ou uma imagem e veja se o resultado muda na direção certa |
| Cada geração é independente, salvo o que você amarra | o que dá para amarrar: semente, referência, ficha, último quadro, ativo 3D | gere duas vezes o mesmo pedido; o que muda entre elas não está sob controle |
| Toda leitura automática erra em algum tipo de material | onde e quanto cada ferramenta erra | calibre num trecho com resposta conhecida antes de confiar (regra de fontes do projeto) |
| O juiz automático não substitui o olho de quem decide | qual métrica concorda com o usuário, e em que faixa | compare as notas da métrica com as avaliações do usuário no mesmo conjunto |
| Tudo é datado | versão, nome, limite, preço | registre modelo, versão, data, semente e referências em `padrao/prompts/registro.csv` |

---

## 4. Taxonomia transversal de limites

Os limites abaixo aparecem em várias classes de ferramenta. Cada falha real deve ser classificada em um ou mais
deles. A coluna "causa" separa o que costuma vir **da instrução** (corrigível no pedido) do que costuma vir **do
modelo** (exige mudar de ferramenta, de fluxo ou de etapa). Muitas falhas têm as duas causas.

| Nº | Limite | Sintoma típico | Causa mais comum | Como verificar |
|---|---|---|---|---|
| L01 | **Deriva para o estilo padrão do modelo** | o resultado "parece IA": anime limpo, saturado, olho grande, vetor chapado, brilho de lente, pele lisa | modelo (preferência aprendida) + instrução com adjetivos genéricos ("cartoon", "cel-shaded") | gere sem referência e compare; meça saturação, detalhe, contorno contra o quadro original do mesmo plano |
| L02 | **Perda de identidade entre gerações** | o mesmo personagem muda rosto, proporção, roupa, número de dedos, cor entre imagens ou planos | modelo (cada geração começa do zero) + instrução sem ficha ou referência estável | lado a lado de todas as aparições; lista de traços fixos da ficha conferida item a item |
| L03 | **Referência tratada como sugestão** | a imagem anexada influencia pouco, ou influencia o que não devia | modelo (peso da referência não é controlável em muitos serviços) + instrução que não diz o que manter e o que ignorar | peça ao modelo para descrever a referência antes de gerar; compare item a item |
| L04 | **Contaminação pela referência** | a referência transfere estilo, rosto ou anatomia que não se queria; ou o resultado copia a referência quase igual | instrução (referência em outro estilo anexada; papel da referência não declarado) + modelo | gere com e sem a referência; veja o que muda |
| L05 | **Texto na imagem** | letras trocadas, palavras inventadas, rótulos pequenos ilegíveis, números errados | modelo (texto pequeno e longo continua frágil; a OpenAI ainda lista isso como limitação, conferido 21/12/2026) | leia cada texto ampliado; compare com o roteiro |
| L06 | **Anatomia e física** | mãos com dedos a mais, membros fundidos, pés que deslizam, objetos que atravessam, peso falso | modelo (sobretudo em vídeo e em poses complexas); piora em multidões e mãos pequenas | avance quadro a quadro nos contatos (Bíblia, visual 22) |
| L07 | **Composição e posição precisas** | o elemento não fica onde foi pedido; escala errada; quantidades erradas ("4 atletas" vira 3 ou 5) | modelo (a OpenAI lista "composition control" como limitação, conferido 21/12/2026) | sobreponha o resultado ao esboço ou ao quadro original |
| L08 | **Edição que não preserva** | a área fora da seleção também muda (cor, nitidez, detalhes); a resolução muda | modelo (em vários serviços a máscara é só guia e a imagem inteira é refeita; na OpenAI "masking is entirely prompt-based", conferido 21/12/2026) | diferença de pixels fora da seleção contra uma linha de base de reamostragem (ver §9.3) |
| L09 | **Integração de camadas** | personagem "colado" no fundo: luz, sombra de contato, borda, desfoque e cor da linha diferentes | fluxo (camadas feitas em separado sem ajuste) + modelo (gera cada camada com sua própria luz) | Bíblia, visual 27: pés, cabelo, mãos, bordas em movimento |
| L10 | **Coerência temporal** | cintilação, textura que "ferve", objetos que aparecem e somem, rosto que muda no meio do plano | modelo (vídeo gerado e interpolação) | assista em velocidade normal e depois quadro a quadro; compare início e fim do plano |
| L11 | **Movimento sem intenção** | câmera que flutua, ação genérica, personagem que "posa" em vez de agir | modelo (movimento médio aprendido) + instrução sem tempo nem gatilho | compare com a ficha de plano da Bíblia (ação no tempo, câmera, último quadro) |
| L12 | **Controle não linear por texto** | pedir "menos saturado" leva a apagado demais; pedir "simples" apaga detalhes necessários | modelo + instrução com palavra forte | mude uma coisa por vez; meça antes e depois |
| L13 | **Palavra que puxa um arquétipo** | "huge", "giant", "strongman" viram fisiculturista de quadrinho; "old judge" vira caricatura | modelo (associação aprendida) + instrução | troque a palavra por medida (proporção, número de linhas por membro) e compare |
| L14 | **Memorização e semelhança com obra existente** | o resultado lembra um personagem conhecido ou a própria referência | modelo (modelos de difusão podem reproduzir imagens de treino: Carlini et al., 2023, conferido) + instrução que descreve um arquétipo famoso | busca reversa de imagem; comparação com o personagem suspeito; revisão humana |
| L15 | **Reprodutibilidade** | não dá para gerar de novo o mesmo resultado; versão do modelo desconhecida | serviço (semente não exposta, versão não informada: registrado no `registro.csv` deste projeto) | tente regenerar com o mesmo pedido; registre o que o serviço expõe |
| L16 | **Formato e resolução** | proporção diferente da pedida, resolução trocada, duração fixa, corte nas bordas | serviço (tamanhos e durações permitidos são listas fechadas) | `ffprobe`/leitura do arquivo; compare com o pedido |
| L17 | **Leitura automática errada** | OCR lê textura como letra, transcrição troca idioma ou inventa frase, detector de corte perde chicote | ferramenta (feita para outro tipo de material) + parâmetro fixo | gabarito humano num trecho; taxa de acerto e de cobertura |
| L18 | **Juiz que discorda de quem decide** | a métrica aprova e o usuário reprova; o modelo dá nota alta a si mesmo | métrica mede outra coisa (média de cor, não desenho); vieses de juiz por modelo (posição, extensão, preferência pelo próprio texto) | correlação das notas com a avaliação do usuário no mesmo conjunto |
| L19 | **Categoria errada de ferramenta** | pede-se a uma ferramenta algo que ela não produz (personagem animado a partir de imagem parada; atuação a partir de recorte) | escolha de método | pergunte: o que o original usou para essa camada? a ferramenta entrega esse tipo de coisa? |
| L20 | **Políticas e bloqueios** | pedido recusado, rosto real bloqueado, marca removida, voz de pessoa real negada | serviço (regras de uso) | leia a mensagem de recusa; registre; não tente contornar regra de segurança |

---

## 5. Por classe de ferramenta: capacidades, parâmetros, falhas e contornos

Cada tabela traz a **faixa de opções** que existe, não um valor ideal. "Serve" e "atrapalha" são tendências,
não regras: confira no seu caso.

### C01 · Geração de imagem por texto

**Parâmetros que existem (faixa conhecida em 21/12/2026):**
| Parâmetro | Faixa | Fonte e estado |
|---|---|---|
| Tamanho e proporção | OpenAI: recomendados 1024×1024, 1536×1024, 1024×1536; modelos mais novos aceitam tamanho livre com lados múltiplos de 16, proporção entre 1:3 e 3:1, lado até 3840 px; acima de 2560×1440 é "experimental" na 2.5 | documentação OpenAI, conferido 21/12/2026 |
| Qualidade | OpenAI: low, medium, high, auto; nos modelos mais novos também xhigh e max | idem |
| Fundo transparente | transparent / opaque / auto (exige PNG ou WebP) | idem |
| Formato de saída | PNG, JPEG, WebP (com compressão 0–100), SVG e GIF em modelos com acesso | idem |
| Imagens de entrada | várias (exemplo oficial com 4); na edição a primeira é a editada e as outras são referências | idem |
| Semente (seed) | exposta em modelos abertos (Stable Diffusion, FLUX local) e em alguns serviços; **não exposta** no ChatGPT | registro.csv do projeto (observado); demais serviços: não conferido |
| Prompt negativo, peso da referência, escala de orientação (CFG) | existem em modelos abertos e em alguns serviços; ausentes no ChatGPT | não conferido por serviço |
| Controle por estrutura (contorno, profundidade, pose: ControlNet, T2I-Adapter) | modelos abertos e alguns serviços | Zhang et al., 2023 (ControlNet), não conferido nesta sessão |
| Nomes dos modelos | a página da OpenAI cita "gpt-image-2.5" e "gpt-image-2.6" (variantes "sunburst" e "flare") e gpt-image-2 | conferido 21/12/2026; muda com frequência |

**Limitações declaradas pela própria OpenAI (conferido 21/12/2026):** latência de até 2 minutos em pedidos
complexos; texto ainda com dificuldade de "precise text placement and clarity"; consistência de personagens e
marcas recorrentes "may occasionally struggle"; "composition control" em layouts estruturados.

| Falha típica | Limite | Contorno no pedido | Contorno no fluxo | Contorno na pós / código | Como conferir |
|---|---|---|---|---|---|
| Estilo "de IA" (L01) | L01, L12 | descrever o estilo por medidas (tons por superfície, borda da sombra, cor e espessura da linha, proporção cabeça/corpo); vetar por nome os vícios do modelo | fazer o modelo descrever a referência antes de gerar; partir da estrutura do original (edição, contorno) em vez de texto | correção de cor e de contraste medida contra o quadro do mesmo plano | medida + olho do usuário |
| Personagem muda entre imagens | L02 | repetir a ficha completa, não um resumo | uma ficha aprovada como referência; gerar no mesmo chat; uma figura por imagem | — | lado a lado com a ficha |
| Texto errado | L05 | texto curto, entre aspas, fonte e posição descritas | gerar sem texto e pôr o texto depois | **compor o texto por código ou editor** (é exato) | leitura ampliada |
| Proporção ou quantidade errada | L07 | números e posições explícitos | gerar elemento por elemento | composição por código | sobrepor ao esboço |
| Lembra obra conhecida | L14 | não descrever arquétipos famosos; desenhar silhueta própria | busca reversa antes de aprovar | — | revisão humana |

| Serve bem (tendência) | Atrapalha (tendência) |
|---|---|
| concept art, cenários parados, fundos de explicativo, ilustração única, miniaturas, pranchas de estilo para aprovação | estilo de estúdio específico a ser repetido em dezenas de planos; personagens que precisam animar; texto longo na tela; layouts com posições exatas; séries que exigem o mesmo cenário de vários ângulos (no original do What If o cenário vem de um modelo 3D único, inferido) |

### C02 · Edição de imagem (seleção, máscara, inpainting, outpainting)

| Parâmetro ou modo | Faixa | Fonte |
|---|---|---|
| Edição por seleção na interface (pincel) | ChatGPT: o usuário pinta a área e descreve a mudança | observado no projeto (v4) |
| Máscara por API | OpenAI: a máscara "é guia"; "masking is entirely prompt-based"; com várias imagens a máscara vale para a primeira | documentação OpenAI, conferido 21/12/2026 |
| Inpainting com máscara exata | modelos abertos (difusão com máscara rígida) preservam os pixels de fora por construção | não conferido nesta sessão |
| Outpainting (ampliar o quadro) | maioria dos serviços | não conferido |
| Força da edição / quanto preservar | alguns serviços expõem; ChatGPT não | não conferido |

| Falha típica | Limite | Contorno | Como conferir |
|---|---|---|---|
| A área fora da seleção mudou de cor ou de nitidez | L08 | colar de volta, por código, os pixels originais de fora da máscara (com borda suavizada) | diferença fora da máscara contra linha de base (§9.3) |
| Resolução de saída diferente da entrada | L16 | redimensionar de volta e conferir proporção | leitura do tamanho do arquivo |
| O sujeito editado copia a referência anexada (estilo, anatomia) | L04 | anexar só referências no estilo desejado; um sujeito por edição; dizer o papel de cada anexo | gerar com e sem o anexo |
| O sujeito editado fica parecido demais com o original | L04, L14 | mudar silhueta e proporção, não só cor e cabelo | sobrepor contornos do original e do editado |
| Várias figuras numa edição ficam todas erradas | L07, L13 | uma figura por edição; âncora nas figuras intactas | lado a lado com o original |

| Serve bem | Atrapalha |
|---|---|
| estudo privado de "como ficaria X no quadro original" (o estilo vem dos pixels); remover objetos; consertar detalhe local; ampliar fundo | publicação, quando o quadro base é obra de terceiros; edições grandes com muitas figuras; quando é preciso preservar exatamente os pixels e o serviço não garante |

### C03 · Imagem para vídeo e texto para vídeo

| Parâmetro | Faixa conhecida | Fonte e estado |
|---|---|---|
| Duração por geração | Runway Gen-4: 5 ou 10 s (artigo de ajuda marcado como de geração antiga); Gemini Omni Flash: 3 a 15 s com áudio nativo; Luma Ray: exemplos de 5 s | Runway: fonte secundária, conferido 21/12/2026; Google: página oficial conferida 21/12/2026; Luma: documentação, conferido 21/12/2026 |
| Modelos | Veo 3.1 (pré-visualização desligada em 22/10/2026 na API Gemini; versões GA na plataforma empresarial); Gemini Omni Flash; Runway Gen-4 / Gen-4 Turbo / Gen-4.5; Luma Ray 2 e Ray 3.2; Kling (versões numeradas) | Google conferido; Runway e Luma conferidos parcialmente; Kling **não conferido** (página da API não abriu) |
| Quadro inicial e final | Luma Ray 2: `keyframes` com `frame0` e `frame1`; Ray 3.2: até 16 quadros-chave em imagem para vídeo (fonte de terceiros, fal.ai) | Ray 2 conferido na documentação Luma; Ray 3.2 fonte secundária |
| Referência de personagem | Runway Gen-4: consistência "com uma única imagem de referência" (material de lançamento) | fonte secundária, 2025 |
| Resolução | Luma: 540p, 720p, 1080p, 4k aparecem em fontes diferentes, com divergência | conferido com divergência |
| Proporção | 16:9, 9:16, 1:1 são comuns; listas maiores (21:9, 4:3) em alguns serviços | **não conferido** em fonte oficial |
| Controle de câmera, prompt negativo, CFG, semente, extensão de plano, multi-turnos | variam por serviço; Gemini Omni permite refinar e estender em vários turnos | parcialmente conferido (Google); demais não conferido |
| Áudio junto com o vídeo | Gemini Omni Flash e Veo 3.x geram áudio nativo | conferido (Google) |

| Falha típica | Limite | Contorno no pedido | Contorno no fluxo | Contorno na pós | Como conferir |
|---|---|---|---|---|---|
| Rosto ou roupa muda no meio do plano | L02, L10 | ficha curta e estável; menos mudança pedida por plano | quadro inicial e final aprovados; planos curtos; reaproveitar o último quadro válido como início do próximo | cortar antes da deriva; trocar o trecho por um quadro parado com movimento de câmera por código | comparar primeiro e último quadro |
| Pés deslizam, membros fundem | L06 | ação simples, uma por plano | trocar o plano por enquadramento que esconda o contato; usar animação feita (2D/3D) para ações de corpo | máscara e correção local | quadro a quadro nos contatos |
| Câmera flutua sem motivo | L11 | dizer início, parada e gatilho da câmera (ficha de plano da Bíblia) | movimento de câmera por código sobre camadas | estabilizar ou trocar por câmera fixa | comparar com versão imóvel |
| Estilo 2D vira 3D liso ou "anime padrão" | L01 | descrever linha, tons e cadência (2D costuma ter poses mantidas por 2 quadros; vídeo gerado tende ao movimento contínuo) | testar a classe antes em 1 plano | — | olho do usuário + medidas de linha |
| Texto na tela se deforma | L05, L10 | não pedir texto | texto por código depois | — | leitura quadro a quadro |
| Duração não bate com a montagem | L16 | — | planejar planos dentro das durações permitidas | corte e reamostragem | tempo do plano × montagem.csv |

| Serve bem | Atrapalha |
|---|---|
| planos de ambiente e atmosfera, movimentos de câmera sobre cenário, ações simples e curtas, B-roll, transições, vídeos curtos que aceitam variação | personagem recorrente com identidade estrita em muitos planos; animação 2D de estúdio com linha e cadência próprias; ação de corpo com contato (luta, levantamento de peso); diálogo com sincronia labial exata; vídeos que serão comparados quadro a quadro com um original |

### C04 · Consistência de personagem e de ativos

| Opção | Como funciona | Serve | Atrapalha | Estado |
|---|---|---|---|---|
| Ficha de texto repetida | mesma descrição em todo pedido | qualquer ferramenta | não garante rosto nem proporção | observado no projeto |
| Ficha de imagem (frente, perfil, costas, expressões) | anexada como referência | serviços com referência | transfere também o estilo da ficha (L04) | observado (v4) |
| Referência nativa do serviço ("references", "elements") | o serviço mantém o sujeito entre gerações | vídeos curtos, estilos próximos do padrão do modelo | estilo de estúdio fora do padrão do modelo | material do Runway (secundário) |
| LoRA / ajuste fino em imagens do personagem | modelo treinado no personagem | séries longas com modelo aberto | exige placa de vídeo e dezenas de imagens aprovadas | não conferido |
| IP-Adapter / referência de identidade | condiciona pela imagem | modelos abertos | mistura estilo e identidade | não conferido |
| **Ativo construído** (modelo 3D, boneco rigado 2D) | a consistência vem da geometria | animação de estúdio; muitos planos e ângulos; personagem que anima | custo de construção (estudo de produção de personagens) | inferido do original (§9) |

### C05 · Ampliação (upscale) e interpolação de quadros

| Ferramenta e opção | Faixa | Fonte |
|---|---|---|
| Real-ESRGAN | modelos ×4 (geral, anime `x4plus_anime_6B`, vídeo de anime `animevideov3`) e ×2; o executável ncnn aceita ×2, ×3, ×4 e "pode introduzir inconsistência de blocos" por processar em ladrilhos | repositório oficial, conferido 21/12/2026 |
| RIFE e outros por fluxo óptico | rápidos; falham com movimento grande e oclusão | levantamento AceVFI 2025 (arXiv 2506.01061), conferido 21/12/2026 |
| Interpolação para desenho animado (AnimeInterp, ToonCrafter) | feitos porque o desenho tem pouca textura, movimento não linear e cadência baixa | ToonCrafter (arXiv 2405.17933), conferido 21/12/2026 |

| Falha típica | Limite | Contorno | Como conferir |
|---|---|---|---|
| Linha engrossa, textura inventada, pele "de plástico" | L01 | modelo específico para o tipo de imagem (anime × foto); ampliar menos; comparar com ×2 | recorte 1:1 lado a lado |
| Interpolação faz o desenho "derreter" entre poses | L10 | **não interpolar animação 2D feita em 2s ou 3s** quando a cadência é parte do estilo; interpolar só câmera | quadro a quadro; contar poses distintas por segundo |
| Personagem pisca/some em quadros alternados | L10 | trocar de modelo ou desligar | quadro a quadro |
| Blocos ou costuras na imagem ampliada | L16 | ladrilhos maiores, sobreposição, versão PyTorch | olhar as junções |

| Serve bem | Atrapalha |
|---|---|
| filmagem real com pouca resolução; câmera lenta em ação contínua; render 3D suave | animação 2D com cadência intencional; pixel art; texto pequeno; ruído e grão que fazem parte do estilo |

### C06 · Voz sintética e clonagem de voz

| Parâmetro | Faixa (ElevenLabs, conferido 21/12/2026) |
|---|---|
| Modelos | `eleven_v4` (até 100.000 caracteres, 90+ idiomas, diálogo com vários falantes), `eleven_v4_turbo` (~100 ms), `eleven_v3` (5.000 caracteres, 70+ idiomas), `eleven_multilingual_v2` (10.000, 29 idiomas, "mais estável em textos longos"), `eleven_flash_v2_5` (40.000, 32 idiomas, ~100 ms), `eleven_flash_v2` (só inglês) |
| Normalização de números | Flash v2.5 **não** normaliza números, datas e moedas por padrão (`apply_text_normalization` = "on") |
| Marcas de interpretação (audio tags) | v4 turbo e v3 conversacional |
| Clonagem instantânea × profissional | existe nos serviços; requisitos **não conferidos** nesta sessão |
| Outros parâmetros comuns | estabilidade, semelhança, estilo, velocidade, dicionário de pronúncia (não conferido) |

| Falha típica | Limite | Contorno | Como conferir |
|---|---|---|---|
| Número lido errado ("1,000 LB" vira "um vírgula zero zero zero") | L17 | normalização ligada ou número escrito por extenso | ouvir cada número; transcrição de volta |
| Pronúncia de nome próprio ou termo técnico errada | L17 | dicionário de pronúncia, grafia fonética | escuta |
| Entonação plana ou ênfase no lugar errado | L11 | pontuação, frases curtas, marcas de interpretação, gerar por frase | comparar com a referência (Bíblia, áudio) |
| Voz muda de timbre entre trechos | L02 | mesma voz e configuração; gerar blocos maiores; modelo de texto longo | escuta lado a lado |
| Respiração, cliques, chiado | L10 | regenerar o trecho; limpeza na pós | espectrograma e escuta |
| Clonagem de voz de pessoa real sem consentimento | L20 | não fazer | — |

| Serve bem | Atrapalha |
|---|---|
| narração explicativa, protótipos, versões em vários idiomas, vozes de personagem estilizado | atuação dramática com nuance longa; humor que depende de tempo de fala exato; vozes de pessoas reais sem autorização |

### C07 · Música e efeitos sonoros gerados

| Parâmetro | Faixa | Fonte |
|---|---|---|
| Modelos ElevenLabs | Eleven Music v2.5 e v2 (v1 removido em 31/01/2027); SFX v3 com laço (loop) (v2 removido em 01/03/2027) | conferido 21/12/2026; durações máximas **não informadas** na página |
| Outros | Suno, Udio, MusicGen (Copet et al., 2023), AudioGen | não conferido nesta sessão |
| Controles comuns | duração, gênero, andamento, instrumentos, letra ou instrumental, laço, influência do texto | variam; não conferido por serviço |

| Falha típica | Limite | Contorno | Como conferir |
|---|---|---|---|
| A trilha não acompanha as viradas da cena | L11 | gerar por bloco de cena e montar; ou gerar base e editar | marcar viradas (Bíblia, áudio) e ver se a música muda junto |
| Andamento não bate com os cortes | L16 | pedir BPM; esticar sem mudar tom; cortar nos tempos | medir BPM (com a ressalva: o estimador pode errar o dobro ou a metade, `camadas-de-analise.md`) |
| Efeito genérico (todo impacto igual) | L01 | gerar variações e escolher; camadas (ataque, corpo, cauda) | escuta lado a lado |
| Semelhança com música existente | L14 | não citar artistas; conferir | escuta + busca |

### C08 · Transcrição de fala (ASR)

| Ponto | O que a fonte diz | Fonte |
|---|---|---|
| Janela | `transcribe()` percorre o áudio em "a sliding 30-second window" | README do Whisper, conferido 21/12/2026 |
| Tamanhos | seis tamanhos (tiny 39 M a large 1550 M) + turbo (809 M); turbo não serve para tradução | idem |
| Desempenho por idioma | "varies widely depending on the language" | idem |
| Erros que o próprio artigo admite | "getting stuck in repeat loops, not transcribing the first or last few words of an audio segment, or complete hallucination" | Radford et al., arXiv 2212.04356, seção de trabalhos futuros, conferido 21/12/2026 |
| Identificação de idioma | a do Whisper "is not competitive" com o estado da arte no teste Fleurs (tabela 5 do artigo) | idem |
| Alucinação medida | 1,4% dos segmentos com trecho inventado (API, 2023); 38% desses com conteúdo nocivo; mais frequente com pausas longas | Koenecke et al., "Careless Whisper", FAccT 2024, conferido 21/12/2026 (resumo) |

| Falha típica | Limite | Contorno | Como conferir |
|---|---|---|---|
| Idioma errado em fala curta ou sintética | L17 | fixar o idioma (`--idioma pt` no projeto) | conferir as primeiras frases |
| Frase inventada em silêncio ou música | L17 | cortar silêncios (detecção de atividade de voz); rodar duas vezes e comparar (a alucinação muda entre execuções, segundo Koenecke) | escuta dos trechos sem voz |
| Primeiras ou últimas palavras somem | L17 | margem antes e depois do trecho | escuta das bordas |
| Nomes próprios e números errados | L17 | lista de termos no prompt inicial; revisão | revisão humana |
| Tempo de palavra impreciso | L17 | alinhamento forçado depois | conferir na forma de onda |

### C09 · Leitura de texto na imagem (OCR)

| Ponto | O que a fonte diz | Fonte |
|---|---|---|
| Resolução | Tesseract "works best on images which have a DPI of at least 300 dpi" | documentação Tesseract, conferido 21/12/2026 |
| Binarização | Otsu por padrão, ruim com fundo de luz irregular; Adaptive Otsu e Sauvola desde a 5.0 | idem |
| Segmentação | padrão supõe página inteira (psm 3); para regiões pequenas: 7 (linha), 8 (palavra), 10 (caractere), 11 (texto esparso) | idem |
| Bordas | texto muito recortado precisa de ~10 px de margem; bordas escuras viram caracteres falsos | idem |
| Texto em cena (placas, placares, títulos sobre ilustração) | a documentação não trata; o Tesseract foi feito para página impressa | inferido da documentação |

| Falha típica | Limite | Contorno | Como conferir |
|---|---|---|---|
| Textura (grama, multidão) vira "letras" | L17 | recortar só a região do texto; psm 7/8; filtro por dicionário e confiança; modelo de visão para texto em cena | gabarito humano |
| Letra trocada em texto claro sobre fundo claro | L17 | ler normal e invertida (já feito no projeto); ampliar | conferência humana |
| Texto animado ou que encosta na borda | L17 | escolher o quadro em que o texto está parado; margem | conferência humana |

### C10 · Recorte, remoção de fundo e segmentação

| Ferramenta | Faixa e limite | Fonte |
|---|---|---|
| SAM (Kirillov et al., 2023) | segmenta por clique ou caixa; bordas grosseiras e estruturas finas perdidas (HQ-SAM, arXiv 2306.01567); confunde estruturas ramificadas e objetos de textura parecida com o fundo (arXiv 2412.04243) | follow-ups conferidos 21/12/2026; artigo original não aberto nesta sessão |
| SAM 2 (vídeo) | propaga máscara no tempo | não conferido |
| rembg e similares | remoção automática de fundo | não conferido |
| Máscara por contorno ou cor (código) | exata quando o personagem tem contorno fechado ou fundo de cor única (magenta) | usado no projeto (v5, `compor.py` calibrado) |

| Falha típica | Limite | Contorno | Como conferir |
|---|---|---|---|
| Halo de cor do fundo na borda | L09 | erodir 1–2 px, descontaminar cor, fundo de cor única na geração | recorte sobre fundo preto e branco |
| Cabelo, dedos, bandeira cortados | L09 | modelo de alta qualidade de borda; correção manual | ampliar bordas |
| Sombra de contato perdida | L09 | recriar sombra na composição | olhar os pés |
| Máscara treme entre quadros | L10 | propagação temporal; suavizar no tempo | quadro a quadro |

### C11 · Transferência de estilo

| Opção | O que transfere | Limite | Estado |
|---|---|---|---|
| "No estilo desta imagem" (pedido com referência) | tendência geral de cor e traço | L01, L03, L04: o modelo mistura com seu padrão | observado no projeto |
| Gram / AdaIN (Gatys et al., 2016; Huang e Belongie, 2017) | textura e estatística de cor | não transfere desenho de forma (proporção, silhueta) | não conferido nesta sessão |
| Vídeo para vídeo com estilo | estilo sobre movimento existente | cintilação (L10); rosto muda | não conferido |
| Shader de desenho em 3D (toon) | linha e tons por regra, consistente | precisa da cena 3D | inferido (caminho C) |

**Distinção que o caso real ensinou:** estilo de superfície (cor, tons, linha) é transferível; **desenho de forma**
(proporção, silhueta, simplificação do rosto) não costuma vir junto. Ver §9.

### C12 · Modelos de visão e métricas como juiz

| Opção | O que mede | Limite | Fonte |
|---|---|---|---|
| Métricas globais (brilho, saturação, contraste, bordas, paleta ΔE) | estatística de cor e textura | duas imagens com médias iguais podem ter desenhos diferentes | `diagnostico-recriacao-21-12.md` (medido no projeto) |
| Embeddings (CLIP e outros), distância de Gram | semelhança geral ou de textura | não garante concordância com o usuário; precisa calibrar | proposta do projeto; não conferido |
| Modelo de linguagem com visão dando nota | leitura descritiva, lista de diferenças | vieses de juiz: posição, extensão, preferência por textos do próprio modelo; excesso de confiança na linguagem | Zheng et al. 2023 (citado em arXiv 2406.07791, conferido); MLLM-as-a-Judge (arXiv 2402.04788, conferido) |
| Autoavaliação do próprio gerador | nota do modelo sobre a própria imagem | não confiável sozinha | `metodo-geracao-com-referencia.md` (observado) |

| Falha típica | Contorno | Como conferir |
|---|---|---|
| Métrica aprova o que o usuário reprova | métrica só ordena variantes; aprovação humana; calibrar contra as avaliações do usuário | concordância métrica × usuário num conjunto rotulado |
| Juiz prefere a primeira imagem mostrada | trocar a ordem e repetir; usar pares cegos | comparar resultados nas duas ordens |
| Juiz descreve o que "deveria" estar na imagem | pedir evidência por região (onde, que pixel, que recorte) | conferir a região citada |

---

## 6. Matriz por tipo de vídeo (tendências, nunca regra)

| Tipo de vídeo e público | Onde a IA costuma ajudar | Onde costuma atrapalhar | O que conferir primeiro |
|---|---|---|---|
| Animação 2D com contorno sobre cenário 3D (What If) | pranchas de estilo para aprovação, fundos de estudo, B-roll de atmosfera, voz provisória, transcrição da referência | personagens animados (o original os anima; decisão do usuário: não gerar personagem como imagem), cadência 2D, texto na tela | linha, tons e forma do personagem contra o quadro do mesmo plano |
| 3D estilizado (infantil) | conceitos, texturas, variações de cenário | identidade do personagem entre planos, contato com o chão | ficha de continuidade |
| Vídeo explicativo com grafismo | ícones, fundos, ilustrações únicas, narração | números e textos (sempre por código), gráficos com dados | cada número contra a fonte |
| Documentário | limpeza de áudio, transcrição, legendas, ampliação de arquivo | reconstituição que pode ser confundida com registro (identificar, como pede a Bíblia), "melhorar" rosto em arquivo histórico | separar registro, explicação e ilustração |
| Vídeo curto vertical (redes) | variações rápidas, B-roll, voz, música de fundo | identidade da marca entre vídeos; texto pequeno | leitura no celular |
| Vídeo com atores | limpeza, recorte, ampliação, efeitos locais | rostos e mãos gerados; sincronia labial | quadro a quadro nos rostos |
| Música e clipe | visualizações abstratas, transições | sincronia com batida (planejar), semelhança com obras | BPM e escuta |

---

## 7. Visões divergentes e limites do conhecimento

| Tema | Posição A | Posição B | Como decidir no projeto |
|---|---|---|---|
| Texto × estrutura | prompts mais detalhados resolvem quase tudo | estilo de estúdio só vem de estrutura (pixels, contorno, 3D, ativos) | o caso real apoia B para personagens (§9); A ainda serve para cenário e conceito; testar por camada |
| Uma imagem × camadas | gerar a cena inteira dá integração natural de luz | gerar camadas separadas dá controle, mas exige integração | depende de como o original foi feito; no What If as camadas são diferentes (medido) |
| Vídeo gerado × animação feita | modelos de vídeo já substituem animação simples | animação de estúdio exige rig, poses e cadência controladas | testar 1 plano com aprovação de custo; personagens: decisão do usuário (não gerar) |
| Métrica × olho | uma métrica bem escolhida pode aprovar sozinha | só o olho de quem decide aprova; métrica ordena | regra do projeto: métrica é indício até concordar com o usuário |
| Juiz por modelo de visão | modelos grandes já avaliam estilo bem | vieses documentados (posição, linguagem) e discordância com humanos | usar para listar diferenças com evidência, não para aprovar |
| Abrir × fechar | modelos abertos dão semente, máscara exata e controle de estrutura | serviços fechados dão qualidade alta e menos trabalho | depende de hardware (aqui: sem placa de vídeo) e de créditos (usuário: não gastar) |
| "Melhor modelo" | rankings públicos apontam um vencedor | o melhor depende do estilo, do tipo de plano e da data | nunca fixar; testar no plano real |

**O que este estudo não consegue saber:**
- Como cada serviço fechado funciona por dentro (peso da referência, se refaz a imagem inteira, versão exata).
  Só dá para inferir pelo resultado (§9.3) ou pela documentação.
- Se o vídeo de referência usou IA em alguma etapa: o quadro pronto não revela (indeterminado,
  `como-o-original-e-feito.md`).
- Os limites de amanhã: as tabelas da §5 são retrato de 21/12/2026.
- A taxa de erro de cada ferramenta **neste tipo de material** sem um gabarito humano; onde não houve gabarito,
  a taxa é indeterminada.

---

## 8. Método passo a passo

### 8.1 Ao analisar uma referência (descobrir que tipo de ferramenta cada camada pede)
1. **Separe as camadas** do vídeo de referência: cenário, personagens, objetos, texto, efeitos, voz, música,
   efeitos sonoros. Use a desmontagem por plano (Bíblia, estudo A, §1).
2. **Para cada camada, descreva como ela se comporta no tempo:** muda de ângulo com geometria idêntica (3D)?
   anima com poses mantidas (2D)? tem paralaxe? texto exato? Registre o plano e o tempo.
3. **Meça o que diferencia as camadas** (contorno, nitidez, tons), como foi feito em `como-o-original-e-feito.md`.
4. **Escreva, para cada camada, que tipo de ferramenta produz esse tipo de coisa** (imagem parada, vídeo gerado,
   ativo 3D, animação 2D, código). Marque como inferido.
5. **Liste os limites da §4 que cada escolha traria** e como cada um seria percebido nesse vídeo.
6. **Para as ferramentas de análise** (OCR, transcrição, detecção de corte), registre a calibração usada e a taxa
   de acerto no trecho conferido. Sem gabarito: "indeterminado".

### 8.2 Ao criar (escolher e usar a ferramenta)
1. **Defina a camada e o que ela precisa entregar** (imagem parada, plano animado, voz, texto exato).
2. **Confira a categoria** (L19): a classe de ferramenta entrega esse tipo de coisa? Se o original anima o
   personagem, uma imagem parada não entrega (decisão do usuário, 21/12/2026).
3. **Confira a documentação do dia** (§14): tamanhos, durações, referências aceitas, semente, máscara.
   Registre a data.
4. **Faça uma prova pequena**: 1 plano ou 1 imagem, sem gastar créditos sem aprovação do usuário.
5. **Classifique cada falha** na taxonomia (§4): sintoma → limite → causa (instrução ou modelo) → contorno.
6. **Corrija uma coisa por vez** (L12) e registre cada rodada em `padrao/prompts/registro.csv`
   (modelo, versão, semente, referências, resultado, aprovação).
7. **Confira com o usuário** antes de escalar. A métrica só ordena.
8. **Preencha o "Modelo de entrega"** (§11) para a próxima IA ou sessão.

---

## 9. Teste no caso real: What If, 1º minuto — **aguardando aprovação do usuário**

**Material:** imagens geradas pelo usuário no ChatGPT (v1, v2, v4) em
`producao-visual/recriacao/what-if-1000-pound-weights-min1/imagens-geradas/` e `padrao/anti-exemplos/`; prova do
caminho A (`padrao/anti-exemplos/prova__*`); registro em `padrao/prompts/registro.csv`; avaliações em
`avaliacao-v1.md` e `avaliacao-v2.md`; quadros originais em `referencias-originais/plano_NN.jpg` (1280×720).
**Método:** olhei cada imagem (descrição = observado), reaproveitei as medidas já registradas (medido) e fiz
uma medida nova de preservação das edições (§9.3). A avaliação final de cada imagem é do usuário e está citada.

### 9.1 Classificação das falhas de geração

| # | Rodada e imagem | Sintoma (observado / medido) | Limite | Causa: instrução × modelo (inferido) | Contorno tentado | Resultado |
|---|---|---|---|---|---|---|
| 1 | v1 `estilo_v1` × plano 15 | cenário de anime limpo, céu azul saturado, brilho de sol e reflexo de lente no canto superior direito, multidão detalhada (observado); detalhe +116%, contraste +31% (medido, `avaliacao-v1.md`) | L01, L03 | instrução: estilo descrito por adjetivos, referência só anexada; modelo: padrão "anime de paisagem" forte | v2: modelo descreve a referência antes; DNA do estilo por medidas; vetos por nome | v2 apagado demais (linha 4) |
| 2 | v1 `ficha_maru_v1` × plano 4 | vetor chapado, cabelo espetado de anime, olhos grandes, sem sombra de dois tons, fundo cinza liso (observado); saturação −77%, sombreamento −52% (medido) | L01, L13 | instrução: ficha sobre fundo cinza liso (sem a luz do filme) e "cartoon"; modelo: padrão de ficha de personagem | v2: ficha no cenário, vetos | v2 mais próxima (linha 5) |
| 3 | v1 `ficha_elenco_v1` × plano 31 | proporções infantis (cabeça e olhos grandes); a figura grande de agasalho vermelho lembrava um personagem conhecido de animação (registrado em `DECISOES.md`); MARU igual à ficha v1 (observado) | L01, L13, L14 | instrução: arquétipos ("gigante", punhos grandes) sem silhueta própria; modelo: associação aprendida | COLOSSO redesenhado | v2 sem a semelhança (observado) |
| 4 | v2 `estilo_v2` × plano 15 | apagado, céu pálido, sem o contraste do original (observado); saturação −38% (medido) | L12 | instrução: vetos e "muted" fortes demais; modelo: resposta não linear | nenhum depois (o usuário escolheu outro caminho) | reprovado ("correção exagerada") |
| 5 | v2 `ficha_maru_v2` × plano 4 | cabeça redonda e topete, mais perto do desenho original; rótulos "1000 LB" dos pesos pequenos e quase ilegíveis; boneco "colado" sobre o cenário (observado); 6/7 medidas ok (medido) | L04, L05, L09 | instrução: referência do mascote original anexada; modelo: texto pequeno frágil; fluxo: sem integração de luz | usado como design na v4 | "perto, mas o rosto e o volume são de outro desenho" (usuário) |
| 6 | v2 `ficha_elenco_v2` × plano 31 | humanos de quadrinho com músculos definidos, rosto detalhado (observado); 6/7 medidas ok, bordas +61% (medido) | L01, L13, **L18** | modelo: padrão "quadrinho"; instrução: "strongman", "giant"; **juiz: a métrica quase aprovou o que o usuário reprovou** | métrica deixou de aprovar (decisão 21/12) | reprovado |
| 7 | prova caminho A, `prova__*` | figura recortada parada sobre o cenário, sem movimento de corpo, sem sombra de contato; brilho de sol estourado (observado) | **L19**, L09 | método: imagem parada + animação 2,5D por código não produz animação de corpo (não é limite do gerador) | caminho A só para montagem | "muito diferente" (usuário) |
| 8 | v4 `juiz_ref_v4` × plano 47 (edição com seleção) | cabeça redesenhada (boné branco, bigode, olhos fechados); placar "REACTION 0.110", bandeira, estádio mantidos (observado); fora da seleção: diferença média 3,8 contra linha de base 0,9 (medido, §9.3); saída 1672×941 para entrada 1280×720 (observado) | L08 (leve), L16 | modelo: refaz a imagem inteira e muda a resolução | — | "acertou ou está bem próximo" (usuário) |
| 9 | v4 `elenco_ref_v4` × plano 40 | os 4 atletas redesenhados com anatomia de fisiculturista, rostos detalhados de quadrinho, roupas e cores da ficha v2 (observado); cenário e figurantes mantidos (diferença 4,6 no céu, medido) | L04, L07, L13 | **instrução (maior parte):** 4 figuras numa edição, ficha v2 anexada (em outro estilo), "huge/enormous"; modelo: edição grande | v4.1: uma figura por edição, sem anexo em outro estilo, âncora nas figuras intactas | v4.1 não chegou a ser rodada (indeterminado); o processo passou à v5 |
| 10 | v4 `maru_ref_v4` × plano 4 | estilo de linha e sombra bate; cabeça redonda, pose, enquadramento e meia-luz amarela iguais ao mascote original, só cor e cabelo trocados (observado); fora da seleção: diferença 8,1 e deriva global de cor (+7 no vermelho, +10 no verde em 0–255) (medido) | L04, L14 (cópia da referência), L08 | modelo: a edição preserva a estrutura do original; instrução: pedido de "estilo" sobre o próprio personagem | marcado "só modo estudo" | pendente (registro.csv) |
| 11 | v5 camadas, plano 40 (pacote em `v5/plano40/`) | resultado "saiu errado" (usuário); **as imagens geradas não estão no repositório** (indeterminado) | L19 (inferido), L09 | método: personagem gerado como imagem parada, para um original em que ele é animado | **decisão do usuário: não gerar personagens como imagem** | encerrado; segue para o estudo de produção de personagens |

**Padrão que aparece nas 11 linhas (inferido):**
- O **cenário** ficou próximo do original sempre que partiu dos pixels do original (edição v4: diferenças de 3,8 a
  8,1 fora da seleção) e ficou longe quando partiu de texto (v1, v2).
- Os **personagens** falharam em todas as rodadas por texto e em parte das edições. As causas se dividem:
  instrução (adjetivos, arquétipos, fundo cinza, anexo em outro estilo, 4 figuras por edição) e modelo
  (padrão de estilo, texto pequeno, edição grande). A causa de fundo é de categoria (L19): no original, o
  personagem é animado (inferido em `como-o-original-e-feito.md`; decisão do usuário em 21/12/2026).
- O **juiz automático** discordou do usuário (linha 6): 6/7 medidas ok numa imagem reprovada.
- A **reprodutibilidade** é nula no serviço usado: versão "não informada" e semente "não exposta" em todas as 9
  linhas do `registro.csv` (observado).

### 9.2 Limites das ferramentas de análise no mesmo vídeo

| # | Ferramenta | Sintoma (observado / medido) | Limite | Causa (inferido, com fonte) | Contorno feito | Resultado |
|---|---|---|---|---|---|---|
| 12 | OCR (Tesseract) | quadros ilustrados devolveram só ruído; "1000 LB", "41" e o placar não foram lidos; "PAUAVRA" em vez de "PALAVRA" em texto branco sobre amarelo (`camadas-de-analise.md`) | L17 | ferramenta feita para página impressa (300 dpi, Otsu, psm de página inteira: documentação, conferido) aplicada a texto em cena | leitura normal e invertida, ampliação | itens de texto ficam "semi", com conferência humana |
| 13 | Transcrição (Whisper) | idioma errado em voz sintética curta | L17 | a detecção de idioma do Whisper não é competitiva (artigo, tabela 5) e trecho curto dá pouca evidência (inferido) | `--idioma pt` | resolvido no teste; nomes e gírias ainda exigem conferência |
| 14 | Detecção de corte (FFmpeg, limiar fixo) | com limiar 0,3: 38 cortes achados, **9 perdidos** de 47 do gabarito humano (cobertura 81%); com 0,15 + cor 0,3: cobertura 100%, acerto 89% (6 falsos: fusão, pose, fumaça) (medido) | L17 | chicotes borrados e planos de cor parecida; a medida padrão só vê luminância | segunda medida em RGB; gabarito humano | padrão mudado; cortes abaixo de 0,15 não verificados (indeterminado) |
| 15 | Métrica de estilo (`verificar_imagem.py`) e autoavaliação do ChatGPT | 6/7 "ok" em imagens reprovadas; notas do modelo sobre si mesmo não confiáveis | L18 | métrica mede médias globais, não desenho (`diagnostico-recriacao-21-12.md`) | métrica só ordena; aprovação do usuário | em vigor |

### 9.3 Medida nova: a edição com seleção preserva o resto da imagem?

**Pergunta:** quando o usuário seleciona só o personagem no ChatGPT, os pixels de fora ficam iguais?
**Método (reproduzível):** `python3 producao-visual/referencias/estudos/evidencias/F/medir_preservacao_edicao.py`
(a partir da raiz). A imagem gerada é reduzida ao tamanho do original (LANCZOS) e comparada numa caixa sem o
personagem editado. **Linha de base:** o próprio original ampliado para 1672×941, salvo em JPEG 85 e reduzido de
volta, para saber quanto a reamostragem sozinha muda. Resultado completo em
`evidencias/F/medir_preservacao_edicao-resultado.txt`.

| Imagem | Caixa sem personagem | Diferença média (0–255) | p95 | Linha de base | Cor média original → gerada |
|---|---|---|---|---|---|
| `juiz_ref_v4` | x 0–700 | 3,8 | 10,0 | 0,9 (p95 3,0) | quase igual |
| `maru_ref_v4` | x 0–650 | 8,1 | 19,0 | 0,9 (p95 3,0) | R 119,9 → 127,1; G 149,9 → 159,5 |
| `elenco_ref_v4` | faixa do céu, y 0–200 | 4,6 | 7,0 | — | quase igual |

**Leitura (inferido):** a área de fora **não é preservada pixel a pixel**: a diferença fica 4 a 9 vezes acima da
linha de base. Isso é coerente com a documentação da OpenAI ("masking is entirely prompt-based", conferido
21/12/2026). A mudança é pequena para o olho, mas no MARU houve uma deriva de cor global visível em medida.
Todas as saídas vieram em 1672×941, não no tamanho de entrada (observado).
**Contorno proposto:** reduzir a saída ao tamanho original e colar de volta, por código, os pixels originais de
fora da máscara, com borda suavizada.
**Limite da medida:** as caixas foram escolhidas à mão. Uma parte da diferença pode vir de pequenas
deformações geométricas, e não de cor. A medida não diz se o usuário perceberia a diferença.

---

## 10. Do problema visível à correção

| Sinal | Limite provável | Correção a testar | Como conferir |
|---|---|---|---|
| A imagem "parece IA" (anime limpo, saturado, brilho de lente) | L01 | trocar adjetivos por medidas; vetar vícios por nome; partir dos pixels ou do contorno do original | medidas contra o quadro do mesmo plano + olho do usuário |
| A correção de estilo passou do ponto | L12 | voltar à versão anterior e mudar uma medida por vez, com valor numérico | medir antes e depois |
| O personagem muda de uma imagem para outra | L02 | ficha aprovada, uma figura por imagem, mesmo chat; para animação, ativo construído | lado a lado com a ficha |
| A referência anexada "vazou" estilo ou anatomia | L04 | anexar só imagens no estilo desejado; dizer o papel de cada anexo | gerar com e sem o anexo |
| O resultado copia o original ou lembra personagem famoso | L04, L14 | mudar silhueta e proporção; não descrever arquétipos; busca reversa | sobreposição de contornos; revisão humana |
| Palavras na imagem saem erradas | L05 | gerar sem texto e compor o texto por código | leitura ampliada |
| Elementos fora de lugar ou em número errado | L07 | gerar por elemento e compor por código | sobrepor ao esboço |
| Fora da seleção a imagem mudou | L08 | colar de volta os pixels originais fora da máscara | diferença contra a linha de base (§9.3) |
| Personagem "colado" no fundo | L09 | igualar luz, cor de linha, desfoque, sombra de contato (`compor.py`) | Bíblia, visual 27 |
| Rosto ou textura "ferve" no vídeo | L10 | planos mais curtos; quadro inicial e final; trocar o plano por câmera sobre imagem | quadro a quadro |
| Câmera ou ação sem motivo | L11 | ficha de plano com gatilho, início e parada | comparar com versão imóvel |
| Interpolação "derrete" o desenho | L10 | não interpolar animação 2D; interpolar só câmera | contar poses por segundo |
| Voz lê número ou nome errado | L17 | normalização ligada, grafia por extenso, dicionário de pronúncia | transcrever a voz gerada e comparar com o roteiro |
| Transcrição em idioma errado ou com frase inventada | L17 | fixar idioma; cortar silêncios; rodar duas vezes | escuta dos trechos sem voz e das bordas |
| OCR devolve lixo em quadro ilustrado | L17 | recortar a região; psm 7/8; dicionário; modelo de visão para texto em cena | gabarito humano |
| Detector de corte perde chicote ou corte de cor parecida | L17 | medida por cor; limiar mais baixo + conferência | gabarito humano: acerto e cobertura |
| Métrica aprova o que o usuário reprova | L18 | métrica só ordena; calibrar contra avaliações do usuário | concordância no conjunto rotulado |
| Não dá para refazer um resultado aprovado | L15 | guardar o arquivo aprovado como ativo; registrar tudo o que o serviço expõe | `registro.csv` completo |
| A ferramenta não entrega o tipo de coisa que o original usa | L19 | trocar de etapa (3D, rig 2D, código) | pergunta do passo 8.2.2 |

---

## 11. Modelo de entrega para outra IA

### Para escolher uma ferramenta para uma camada
- **Camada e função** — [cenário / personagem / objeto / texto / efeito / voz / música / sonoplastia; plano e tempo].
- **Como o original faz essa camada** — [observado / medido / inferido, com plano].
- **Classe de ferramenta candidata** — [C01–C12, ou "não é IA": 3D, rig 2D, código].
- **Documentação conferida** — [serviço, modelo, versão, link, data de acesso; tamanhos, durações, referências, semente, máscara].
- **Limites esperados** — [L01–L20 e como apareceriam neste vídeo].
- **Prova mínima** — [1 plano ou 1 imagem; custo; aprovação de custo do usuário, se houver].
- **Critério de aprovação** — [quem aprova; que medida serve só para ordenar].

### Para registrar uma falha
| Rodada e arquivo | Sintoma (observado/medido) | Limite (L..) | Causa: instrução × modelo × método | Contorno tentado | Resultado e quem avaliou |
|---|---|---|---|---|---|
| [v?, caminho] | [o que se vê, onde, número] | [L..] | [explicação + rótulo] | [no pedido / fluxo / pós] | [palavras do usuário, data] |

### Para usar uma ferramenta de análise
- **Ferramenta, versão, parâmetros** — [ex.: limiar, idioma, psm].
- **Calibração** — [trecho com gabarito, acerto, cobertura, data].
- **Itens que ficam "semi"** — [o que exige conferência humana e por quê].

---

## 12. Checklist final

Estados: "verificado", "a corrigir", "não aplicável", "não verificável".

- [ ] A classe de ferramenta entrega o tipo de coisa que o original usa nessa camada (L19)?
- [ ] A documentação do serviço foi conferida na data do uso, com link e data registrados?
- [ ] Modelo, versão, semente (ou "não exposta"), referências e resultado estão no `registro.csv`?
- [ ] O estilo foi descrito por medidas e por estrutura, não só por adjetivos?
- [ ] Cada referência anexada tem papel declarado e está no estilo desejado?
- [ ] Há uma figura por geração ou edição quando a identidade importa?
- [ ] Textos e números da tela são compostos por código, ou foram lidos um a um?
- [ ] Nas edições, a área de fora foi conferida (ou colada de volta) e a resolução foi restaurada?
- [ ] As camadas compostas têm a mesma luz, a mesma cor de linha, o mesmo desfoque e sombra de contato?
- [ ] No vídeo gerado, contatos, rostos e texturas foram vistos quadro a quadro?
- [ ] Interpolação e ampliação respeitam a cadência e a textura do estilo?
- [ ] Voz: números, nomes e ênfases foram ouvidos e transcritos de volta?
- [ ] Transcrição: idioma fixado, silêncios e bordas conferidos?
- [ ] OCR e detecção de corte: há gabarito humano e taxa de acerto e de cobertura registradas?
- [ ] Nenhuma métrica ou juiz automático foi usado como aprovação final?
- [ ] Houve busca por semelhança com obras existentes antes de aprovar um design?
- [ ] O custo em créditos foi aprovado pelo usuário antes de qualquer geração paga?

---

## 13. Lacunas abertas e próximos passos

| Lacuna | Por que importa | Próximo passo (proposto) |
|---|---|---|
| Documentação de Kling não abriu; Runway e parte da Luma só por fonte secundária | parâmetros de vídeo gerado incompletos | reconferir nas páginas oficiais quando o usuário for usar uma delas |
| Resultado da v5 não está no repositório | a linha 11 da §9.1 está indeterminada | pedir ao usuário as imagens da v5, se ainda existirem, e salvar em `anti-exemplos` |
| Prompts v4.1 (uma figura por edição) não foram testados | não se sabe quanto da falha da linha 9 era instrução | testar só se o usuário quiser estudar edição; personagens não serão gerados como imagem |
| Nenhuma métrica concorda com o usuário ainda | sem isso, toda conferência é manual | rodada de avaliação "parece / não parece" proposta em `diagnostico-recriacao-21-12.md` |
| Juiz por modelo de visão não foi calibrado no projeto | usar sem calibrar repete a falha da linha 15 | testar com pares cegos e ordem trocada contra as avaliações do usuário |
| Classes C05, C07, C10, C11 não foram testadas neste vídeo | as tabelas vêm de fontes, não de teste próprio | testar quando a etapa correspondente chegar (sem créditos, com ferramentas locais) |
| Durações e limites de música e efeitos gerados não estão na página consultada | planejamento de trilha | conferir na referência da API quando for usar |
| Aspectos jurídicos (voz, semelhança, uso de quadro de terceiros) | risco ao publicar | fonte jurídica própria; fora deste estudo |

---

## 14. Fontes

### Como reconferir (todas as tabelas da §5 são datadas)
1. Abrir a página oficial do serviço (documentação da API ou central de ajuda), não blogs.
2. Procurar a seção de limites ("limitations", "known issues") e a de parâmetros.
3. Anotar data de acesso, nome exato do modelo e o que mudou. Atualizar esta tabela com a nova data.

### Conferidas nesta sessão (21/12/2026)
| Fonte | O que foi usado |
|---|---|
| OpenAI, guia de geração de imagem. https://developers.openai.com/api/docs/guides/image-generation (redirecionado de platform.openai.com) | tamanhos, qualidade, transparência, formatos, máscara "prompt-based", várias imagens de entrada, limitações declaradas (texto, consistência, composição, latência), nomes de modelos |
| Google, documentação de vídeo do Gemini. https://aistudio.google.com/docs/video (redirecionado de ai.google.dev) | Veo 3.1 preview desligado em 22/10/2026; Gemini Omni Flash 3–15 s com áudio nativo |
| ElevenLabs, visão geral de modelos. https://elevenlabs.io/docs/overview/models | modelos de voz, limites de caracteres, idiomas, normalização de números; Music v2.5; SFX v3 e datas de remoção |
| Luma, geração de vídeo. https://docs.lumalabs.ai/docs/python-video-generation | `keyframes` `frame0`/`frame1` (Ray 2) |
| Whisper, README. https://github.com/openai/whisper | janela de 30 s, tamanhos, variação por idioma |
| Radford, A. et al. (2022). *Robust Speech Recognition via Large-Scale Weak Supervision*. arXiv 2212.04356 (PDF lido) | laços de repetição, palavras perdidas nas bordas, alucinação completa; identificação de idioma não competitiva |
| Koenecke, A. et al. (2024). *Careless Whisper: Speech-to-Text Hallucination Harms*. ACM FAccT. arXiv 2402.08021 (resumo pela busca) | 1,4% de segmentos com alucinação; ligação com pausas longas; variação entre execuções |
| Tesseract, *Improving the quality of the output*. https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html | 300 dpi, Otsu/Sauvola, modos psm, bordas |
| Real-ESRGAN, repositório. https://github.com/xinntao/Real-ESRGAN | modelos ×2/×4, anime e vídeo de anime, inconsistência de blocos no ncnn |
| Carlini, N. et al. (2023). *Extracting Training Data from Diffusion Models*. arXiv 2301.13188 | memorização em modelos de difusão |
| Ke, L. et al. (2023). *Segment Anything in High Quality* (HQ-SAM). arXiv 2306.01567 (pela busca) | bordas grosseiras e estruturas finas no SAM |
| *Quantifying the Limits of Segmentation Foundation Models*. arXiv 2412.04243 (pela busca) | confusão de textura, estruturas ramificadas |
| AceVFI (2025), levantamento de interpolação de quadros. arXiv 2506.01061 (pela busca) | RIFE falha com movimento grande e oclusão |
| Xing, J. et al. (2024). *ToonCrafter: Generative Cartoon Interpolation*. arXiv 2405.17933 (pela busca) | desenho animado: pouca textura, movimento não linear |
| *Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge*. arXiv 2406.07791 (pela busca) | viés de posição; cita Zheng et al. (verbosidade) |
| Chen, D. et al. (2024). *MLLM-as-a-Judge*. arXiv 2402.04788 (pela busca) | avaliação de juízes multimodais contra anotação humana |
| Material de lançamento do Runway Gen-4 (runwayml.com/research/introducing-runway-gen-4) e artigo de ajuda (pela busca) | consistência com uma imagem de referência; 5/10 s (marcado como geração antiga) |

"Pela busca" = conferido pelo resumo da busca, sem leitura completa do documento.

### Não conferidas nesta sessão (vieram de memória ou não abriram)
- Documentação da API do Kling (página não carregou o conteúdo).
- Kirillov, A. et al. (2023). *Segment Anything* (artigo original não aberto); SAM 2; rembg.
- Zheng, L. et al. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena* (citado só por terceiros).
- Zhang, L. et al. (2023). *Adding Conditional Control to Text-to-Image Diffusion Models* (ControlNet).
- Gatys, L. et al. (2016). *Image Style Transfer Using Convolutional Neural Networks*; Huang, X., Belongie, S. (2017). AdaIN.
- Copet, J. et al. (2023). *Simple and Controllable Music Generation* (MusicGen).
- Proporções de vídeo por serviço (16:9, 9:16, 1:1, 21:9, 4:3): fontes de terceiros divergentes.
- Requisitos de clonagem de voz instantânea × profissional.
- Comportamento de semente, prompt negativo e CFG em cada serviço fechado.
- Pesquisas específicas sobre mãos e anatomia em modelos de difusão.

### Evidências do projeto usadas
`producao-visual/referencias/diagnostico-recriacao-21-12.md`, `metodo-geracao-com-referencia.md`,
`como-o-original-e-feito.md`, `camadas-de-analise.md` (§5 Limites conhecidos), `padrao/anti-exemplos/README.md`
e imagens, `padrao/prompts/registro.csv`, `imagens-geradas/avaliacao-v1.md` e `avaliacao-v2.md`,
`docs/DECISOES.md`, e a medida nova em `producao-visual/referencias/estudos/evidencias/F/`.

---

## 15. Autoavaliação contra o padrão de estudo (`padrao-de-estudo.md`)

| # | Item | Estado | Onde / o que falta |
|---|---|---|---|
| 1 | Escopo declarado | cumprido | §1, com "fora do escopo" e motivo |
| 2 | Fontes primárias citadas e datadas | parcial | §14 separa conferido × não conferido; Kling não abriu; parte das fontes de vídeo e de segmentação só pelo resumo da busca |
| 3 | Taxonomia completa, sem "ideal" | cumprido | §4 (20 limites) e §5 (12 classes, faixas, serve/atrapalha); completude limitada à data |
| 4 | Visões divergentes e limites | cumprido | §7 |
| 5 | Método de análise e criação passo a passo | cumprido | §8 |
| 6 | Teste num caso real | parcial | §9: 15 casos classificados e 1 medida nova reproduzível; v5 sem imagens no repositório; v4.1 não testada; **aguardando aprovação do usuário** |
| 7 | Fecho prático | cumprido | §10 (problema → correção → conferir), §12 checklist, §13 lacunas |
