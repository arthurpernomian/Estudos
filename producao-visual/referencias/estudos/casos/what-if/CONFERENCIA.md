# What If · Conferência dos estudos C a F

**21 de dezembro de 2026 · Pacote 2.10**  

> **Nota do repositório (22/12/2026).** Texto do GPT copiado sem alteração do pacote 2.10. Os links para `RESULTADOS.html` e
> `validacao/` apontam para a pasta do pacote, que fica **fora do git** (regra do projeto: mídia e dados em massa não entram); o
> guia de execução está em `../../revisoes/2026-12-22-gpt-v2.10/validacao/README.md`. `cortes-conferidos.csv` é idêntico ao
> arquivo do usuário em `producao-visual/desmontagem/what-if-1000-pound-weights-min1/`. Os números deste relatório foram conferidos
> contra os CSV do pacote, **não** reexecutados aqui (o vídeo original não está neste ambiente). Na §4, "pesos que não acompanharam
> os anexos": o modelo do projeto existe no repositório em `padrao/estilo-modelo.npz`; o GPT não o recebeu. Registro completo:
> `../../revisoes/2026-12-22-gpt-v2.10/verificacao.md`.

[Vídeo fornecido](https://drive.google.com/file/d/1SEp0hQ2-MhhGTeh6045wIMSpGHTgZBsJ/view?usp=drive_link) · [Cortes conferidos](cortes-conferidos.csv) · [Resultados](../../../../../RESULTADOS.html) · [Procedimento](../../../../../validacao/README.md)

O vídeo *What If You Wore 1,000-Pound Weights for 10 Years?* tem 891,855 s no contêiner, 26.754 quadros a 30 qps em 1920 × 1080 e áudio AAC estéreo a 44,1 kHz. O primeiro minuto recebeu análise visual e sonora. A análise de fala abrangeu também o vídeo completo.

Os quatro anexos desta pasta são os arquivos enviados, preservados sem alteração. Este documento atualiza a leitura das medidas quando há divergência. As anotações de aprovação ou pendência nos anexos registram o contexto anterior.

## 1. O detector encontrou os cortes assinalados?

| Configuração | Candidatos | Aceitos | Falsos positivos | Cortes marcados perdidos | Precisão | Cobertura |
|---|---:|---:|---:|---:|---:|---:|
| Luminância acima de 0,30 | 38 | 38 | 0 | 9 | 100% | 80,85% |
| Luminância acima de 0,15 ou RGB acima de 0,30 | 53 | 47 | 6 | 0 | 88,68% | 100% |

O extrator calcula as detecções antes de aplicar o CSV à divisão de planos. A conferência comparou instantes ao milissegundo. Os 53 candidatos coincidem com as 53 linhas do CSV. As seis rejeições correspondem a uma fusão, um segundo quadro do mesmo chicote, uma mudança de pose, um movimento de câmera e duas aparições de fumaça. [Comparação linha a linha](../../../../../validacao/what-if/medidas/cortes.csv).

**Limite do resultado.** Há 47 cortes aceitos e 48 planos. O cadastro cobre candidatos selecionados. A cobertura de 100% vale para os cortes marcados. Cortes que os dois detectores tenham omitido só podem ser descartados com uma revisão independente da sequência completa. No anexo E, §7.1, corrija o denominador de 48 para 47 cortes.

## 2. Estudo C · Em que plano está cada quadro?

O [anexo C](estudo-C.md) cita uma cópia anterior do primeiro minuto. Nesta rodada extraímos os 1.800 quadros diretamente do vídeo fornecido e comparamos as assinaturas do fluxo de pixels YUV 4:2:0 decodificado. A assinatura do recorte coincide com a dos primeiros 60 s da fonte. O arquivo de 9,3 Mbit/s citado no anexo não foi fornecido separadamente.

Para conferir a numeração antiga, comparamos cada JPEG v4 com todos os 1.800 quadros em miniaturas RGB de 64 × 36. A menor diferença absoluta média ocorreu dentro do plano esperado em 43 das 48 imagens. Nas outras cinco, o melhor candidato foi exatamente o primeiro quadro do plano seguinte. Essa busca indica correspondência visual, sem provar a identidade do arquivo original.

| Plano | Índices válidos, a partir de zero | Melhor correspondência antiga | Índice selecionado agora |
|---|---|---:|---:|
| 5 | 192–193 | 194 | 193 |
| 6 | 194 | 195 | 194 |
| 21 | 690–691 | 692 | 691 |
| 22 | 692 | 693 | 692 |
| 43 | 1639 | 1640 | 1639 |

O extrator 1.3 escolhe o tempo de apresentação mais próximo do meio entre os quadros do plano. Ele admite 0,5 ms para o arredondamento das marcações e exclui o limite final. Todos os 48 índices foram conferidos. Nos planos 6, 12, 22 e 43, a amostragem regular a 5 Hz não fornece quadro. O programa usa a própria imagem selecionada para medir cor e brilho. O movimento entre quadros fica sem medida quando falta um par.

### Cadência e repetição

Sete planos duram de um a três quadros. Os outros 41 têm **mais de três**. O texto inicial do anexo incluía o plano de três quadros nos dois grupos. Nas imagens em escala de cinza de 960 × 540, consideramos um par quase igual quando menos de 0,3% dos pixels mudam mais de dez níveis. Encontramos quatro pares no plano 11, oito no 25 e nove no 38. Os outros 38 planos longos não apresentaram pares abaixo desse limite. O anexo anterior registrava três no plano 11.

Na área do desenho de giz, colunas 593 a 870 e linhas 122 a 380, comparamos os 50 pares consecutivos entre os quadros 420 e 470. A mudança média por pixel foi de 17,21 níveis nos pares cujo primeiro índice é ímpar e 0,94 nos pares iniciados em índice par. O anexo registrava 3,39 e 0,80. A alternância está presente. As amplitudes históricas não se repetiram. É preciso conferir o recorte, a versão intermediária e a operação original antes de atribuir a diferença a uma causa.

[Correspondências por plano](../../../../../validacao/what-if/tempo/planos.csv) · [Pares medidos](../../../../../validacao/what-if/tempo/pares.csv) · [Giz](../../../../../validacao/what-if/tempo/giz.csv) · [Índices corrigidos](../../../../../validacao/what-if/quadros/indice.csv)

## 3. Estudo D · Quanto da fala coincide com os cortes?

Repetimos a transcrição em inglês com o modelo Whisper small em CPU. O [anexo D](estudo-D.md) e a nova análise usam execuções distintas. A divisão em frases do transcritor pode mudar. Nenhuma transcrição recebeu revisão humana palavra por palavra nesta rodada.

| Medida | Registro anterior | Nova medição |
|---|---:|---:|
| Palavras no primeiro minuto isolado, separadas por espaços | 157 | 157 |
| Segmentos automáticos no recorte | 17 | 18 |
| Palavras por minuto sobre a união dos segmentos | 212 | 209,6 |
| Palavras por minuto sobre a união dos intervalos de palavras | 225 | 223,0 |
| Pausas internas maiores que 0,3 s e maiores que 1 s | 18 e 3 | 18 e 3 |
| Maior pausa interna | 3,9 s | 3,88 s |
| Palavras por minuto na obra completa | 173 | 170,3 |

O texto do recorte inclui 157 palavras pela separação por espaços. A saída de tempos possui 159 entradas. Na execução integral, 158 entradas começam antes dos 60 segundos. Para a obra inteira contamos 2.532 palavras por espaços e 2.536 entradas com tempo. Duas entradas de duração nula são contadas como inícios, sem acrescentar duração de fala. As janelas de [por_minuto.csv](../../../../../validacao/what-if/medidas/por_minuto.csv) contam entradas pelo início, inclusive na última janela de 51,855 s.

### Sensibilidade à margem de tempo

O anexo D compara 15 de 47 cortes com cerca de 70% de tempo de fala. Nesta rodada há 15 cortes com margem interna de 30 ms. O tempo elegível para a mesma margem é 54,53%. A referência uniforme é a duração da união dos intervalos depois de retirar a margem de cada extremidade, dividida por 60 s. Palavras que ficam sem duração após a retirada deixam de contar.

| Margem em cada ponta | Cortes no interior | Proporção observada | Tempo elegível |
|---|---:|---:|---:|
| 0 ms | 16/47 | 34,04% | 70,40% |
| 30 ms | 15/47 | 31,91% | 54,53% |
| 50 ms | 11/47 | 23,40% | 44,37% |
| 100 ms | 4/47 | 8,51% | 23,40% |

Os cortes coincidem menos com o interior das palavras do que indicaria uma escolha uniforme no tempo. A comparação é descritiva. O ritmo dos blocos, as rajadas de montagem e o erro de marcação automática permanecem possíveis explicações. Para avaliar se o corte antecipa uma frase, marque a primeira sílaba audível e compare a distância ao corte mais próximo na mesma unidade de análise. Dividir por frases e dividir por cortes responde a perguntas diferentes.

## 4. Estudo E · O que a semelhança do quadro esconde?

O [anexo E](estudo-E.md) identifica o juiz no plano 47 e o elenco no 40. Os arquivos disponíveis têm 1672 × 941 pixels e correspondem visualmente às situações descritas. Não há assinatura dos PNGs históricos para confirmar identidade byte a byte. Usamos as referências v4 arquivadas para manter a comparação anterior. A região da cabeça usa a caixa estimada no anexo.

| Par e região | SSIM em cinza | PSNR RGB em dB | ΔE2000 médio | Cosseno CLIP |
|---|---:|---:|---:|---:|
| Juiz, quadro completo | 0,963 | 26,47 | 2,87 | 0,905 |
| Juiz, caixa do personagem | 0,928 | 22,11 | 3,93 | 0,903 |
| Juiz, caixa estimada da cabeça | 0,669 | 13,75 | 10,71 | 0,782 |
| Elenco, quadro completo | 0,794 | 15,38 | 9,64 | 0,822 |
| Maru, quadro completo | 0,827 | 16,80 | 9,28 | 0,867 |

A nota do quadro inteiro do juiz se aproxima da âncora de recompressão JPEG 35, cujo SSIM foi 0,979. A cabeça apresenta diferença muito maior. Examine a área editada antes de recomendar correções. Os resultados de CLIP são cossenos entre vetores. A pontuação do classificador treinado do projeto exige seus próprios pesos, que não acompanharam os anexos. [Pares e controles](../../../../../validacao/what-if/edicoes/similaridade.csv).

## 5. Estudo F · O fundo ficou intacto?

Seguimos as áreas do [anexo F, §9.3](estudo-F.md), usando Lanczos para voltar à resolução da referência. A linha de base amplia o original, passa por JPEG 85 e retorna ao tamanho de origem. Medimos os módulos das diferenças sobre os três canais, na escala de 0 a 255.

| Área medida | Média histórica | Média atual | Percentil 95 | Controle atual |
|---|---:|---:|---:|---:|
| Juiz, primeiras 700 colunas | 3,8 | 3,93 | 11 | 0,86 |
| Maru, primeiras 650 colunas | 8,1 | 8,12 | 20 | 0,87 |
| Elenco, primeiras 200 linhas do céu | 4,6 | 4,64 | 7 | 0,31 |

Nas três regiões, a diferença supera o controle. O vermelho médio do Maru subiu 7,11 níveis e o verde subiu 9,45. Uma pequena mudança de geometria também afeta o resultado. Os valores descrevem os arquivos medidos. Não determinam a operação interna do modelo nem a percepção do espectador. [Resultados por canal](../../../../../validacao/what-if/edicoes/preservacao.csv).

## 6. Limites

A rodada não reconstruiu os arquivos de rastreamento por personagem, as caixas individuais do elenco, os controles de pose, as trajetórias de paralaxe, o contador histórico de sílabas nem o treinamento do classificador de estilo. O vídeo fornecido permite executar novos testes. A conferência idêntica das execuções antigas depende dos registros indicados no [manifesto](../../evidencias/README.md). Os ajustes são válidos para esta amostra e precisam de controles independentes antes de uso como critérios gerais.
