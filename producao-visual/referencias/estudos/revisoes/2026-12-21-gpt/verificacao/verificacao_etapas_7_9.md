# Verificação independente da revisão do GPT — etapas 7, 8 e 9

21/12/2026 · Revisor: Claude (sessão de verificação). Comparação feita com `diff` entre o repositório `/home/user/Estudos/` (ANTERIOR)
e `/tmp/claude-0/s/530008427132/scratchpad/gpt/Estudos-v2.9-etapa-09-Geral/` (GPT). O código Python das ferramentas não foi revisado
(só o texto e o YAML). Os arquivos do GPT foram lidos como dados.

## Fontes abertas nesta verificação

| Fonte | O que confirmou |
|---|---|
| EBU R 128-2023 (tech.ebu.ch/docs/r/r128.pdf, texto extraído com pdftotext) | (a) Alvo −23,0 LUFS; **±1,0 LU só quando atingir o alvo não é viável na prática (ex.: programas ao vivo)**; ±0,2 LU para erro de medição. (b) Nota 2: "For programmes shorter than 1 minute, the use of the measure Loudness Range is not recommended due to too few data points". (c) LRA, máximo momentâneo e máximo de curto prazo servem às "aesthetic needs of each programme/station depending on the genre(s), the target audience and the distribution platform". |
| EBU R 128 s1 (r128s1.pdf) | "The measure 'Loudness Range' is not useful for short-form content … a maximum and/or minimum value for Loudness Range shall not be specified"; tabela: LRA "(not applicable)". |
| EBU Tech 3342-2023 (tech3342.pdf) | LRA "quantifies the variation in a time-varying loudness measurement"; "should not be confused with other measures like dynamic range or crest factor". Baseado em valores de curto prazo (3 s), percentis e portas. |
| ffprobe.html | A página **não** descreve campos como r_frame_rate/avg_frame_rate nem diz nada sobre histórico de recompressão. A correção de CTX.07 é raciocínio correto, mas a página não a sustenta diretamente. |
| `ffmpeg -h filter=…` (FFmpeg 6.1.1 deste ambiente; a página ffmpeg-filters.html foi cortada antes desses filtros) | silencedetect: padrões n=0,001 (≈ −60 dB) e d=2 s; cropdetect: `limit` = "threshold below which the pixel is considered black" (confirma que cenas escuras confundem); ebur128 tem `peak=true`. |
| Teste local: `ffmpeg … testsrc 80x48 + 60x48 -lavfi ssim` | Falha ("Invalid argument"): o filtro ssim exige dimensões iguais. Confirma 08 #8. |
| Teste local: `python3 ferramentas/teste_verificar_imagem.py` | **5/5 ok hoje**, com o quadro `producao-visual/recriacao/what-if-1000-pound-weights-min1/referencias-originais/plano_31.jpg`, que existe no repositório. |
| Repositório | `/opt/blender-4.5.18-linux-x64/blender` existe; `nproc`=4, 15 GB RAM, sem `nvidia-smi`; `producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/teste_toon.png` existe; `padrao/anti-exemplos/README.md` registra "olhos grandes" como anti-exemplo do projeto. |

## Tabela de vereditos

| etapa | item | veredito | motivo curto | fonte que abri | ajuste necessário |
|---|---|---|---|---|---|
| 07 | 1 CTX.07 "quantas vezes foi recomprimido" | aceitar | Metadados do contêiner não guardam o histórico de recodificação. O texto antigo prometia algo que o ffprobe não mede | ffprobe.html (não trata do assunto) | Citar como raciocínio, não como "FFprobe aberto". Opcional: dizer que artefatos (blocos, banding) são **indício** de recompressão, a avaliar no VIS.12 |
| 07 | 2 AUD.15 mono/estéreo real | aceitar | Correlação da cópia baixada não prova o layout original | código e diff | Nenhum |
| 07 | 3 AUD.13 "faixa dinâmica (LRA)" | aceitar com ajuste | Correto: LRA não é faixa dinâmica (Tech 3342). Mas "LRA quando significativo" é vago | R128-2023 nota 2; R128 s1; Tech 3342 | Escrever a regra com fonte: "LRA não recomendado abaixo de 1 min (R128-2023, nota 2) e não aplicável a peças curtas, como anúncios e promos (R128 s1)". Integrado e pico real são medidas determinísticas (BS.1770): manter **auto** para eles. Ver a seção Regras fixas |
| 07 | 4 VIS.09 exposição | aceitar com ajuste | Valor médio de cinza não é exposição de câmera | não abri (código) | Manter a palavra "exposição" no nome para o leitor achar o item: "Brilho digital e contraste aparente (indício de exposição)" |
| 07 | 5 ENC.01 ±80 ms | aceitar com ajuste | A tolerância em quadros depende do FPS: problema real | não abri (código) | O texto novo é ilegível para não engenheiro: "controle descritivo com 5.000 instantes uniformes, semente 0, estratificar". Reescrever em linguagem simples e **devolver** a frase "por que importa" que foi apagada |
| 07 | 6 ENC.02 jump cut | aceitar com ajuste | Correto: jump cut é descontinuidade dentro do mesmo plano ou sujeito (Bíblia §"Elipse e jump cut"), não "corte no meio da palavra" | Bíblia 1.1 l.215 | A coluna "por que importa" ficou só com uma ressalva. Restaurar o motivo ("cortar na pausa costuma passar despercebido; cortar dentro da palavra cria uma quebra perceptível, que pode ser estilo ou erro") |
| 07 | 7 verificar_ficha (origem/duplicatas) | fora do escopo | É código | — | Revisor de código |
| 07 | 8 anexo com coluna "critério e limites" | aceitar | Une o anexo ao YAML sem perder linhas. Ganhou A12, B14, B16 e B18 | diff | Nenhum |
| 07 | (fora da tabela) reclassificação de 7 itens auto→semi e `versao: 2` | aceitar com ajuste | CTX.10, AUD.15, VIS.09 e VIS.10 merecem semi. CTX.06, AUD.12 e AUD.13 produzem números determinísticos: o "semi" vale só para a interpretação | ffmpeg -h | Ver Regras fixas. Registrar a v2 do modelo em DECISOES/CHANGELOG quando aprovada. A ficha What If (`modelo_versao: 1`) passa a gerar aviso |
| 07 | (fora) AUD.12 "−40 dB por 0,5 s neste perfil" | aceitar com ajuste | Bom: torna explícito o parâmetro | ffmpeg -h silencedetect | Dizer que é escolha do projeto e citar os padrões do FFmpeg (≈ −60 dB, 2 s) como alternativa |
| 07 | (fora) ENC.12 "3 a 5 elementos" removido | aceitar com ajuste | Era um número fixo sem fonte | — | Manter a heurística como exemplo marcado: "em vídeos curtos, costuma ser um punhado (de memória, não conferido)" |
| 07 | (fora) catálogo: frase "Este catálogo é a lista de MEDIÇÃO da Bíblia…" apagada | rejeitar | Informação de orientação apagada sem motivo. A checagem só exige que o bloco gerado esteja contido no arquivo | checar_integridade.py l.68 | Restaurar a frase |
| 08 | 1 "a maioria das recriações falha no encaixe" | aceitar com ajuste | Não há dado de prevalência | não confirmado | Não apagar a ênfase: "o encaixe foi o ponto de falha observado no caso What If; não há dado geral" |
| 08 | 2 forma de onda não identifica a fonte | aceitar | Correto e prudente | não abri | Nenhum |
| 08 | 3 "a referência não foi lida" | aceitar com ajuste | É uma inferência, não uma observação. Mas o GPT apagou as **lições observadas** do caso (cinza liso → fichas chapadas; "cartoon" puxa para o infantil) e inverteu o veto | padrao/anti-exemplos/README.md | Manter o que foi observado no caso, marcado "observado no caso What If v1", e a hipótese ao lado. Manter a regra geral (chibi e olho grande podem ser desejáveis noutros estilos) **e** remeter ao veto do projeto em `padrao/anti-exemplos` |
| 08 | 4 "mede estilo" | aceitar | O script mede descritores parciais | diff | Nenhum |
| 08 | 5 "roda inteiro aqui" | aceitar com ajuste | O 3D local não foi demonstrado de ponta a ponta. Porém o GPT afirmou que `teste_toon.png` está "ausente", o que é **falso** | find no repositório | Corrigir para o caminho completo `producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/teste_toon.png` e citar o Blender 4.5.18 em /opt |
| 08 | 6 OCR e tempo de entrada | aceitar | OCR amostrado não dá o instante | diff | Nenhum |
| 08 | 7 "±1 LU é a tolerância usual de entrega" | aceitar | R128-2023: ±1,0 LU só para quando o alvo não é viável (ao vivo); a tolerância geral é ±0,5 LU. Comparar original com recriação nem é entrega | R128-2023 | No texto, citar o item (h) da R128 |
| 08 | 8 `scale=360:640` | aceitar | Forçava geometria vertical (viés de formato). SSIM exige tamanhos iguais | teste local de ssim | Nenhum (o código fica com o revisor de código) |
| 08 | 9 média assinada do atraso | aceitar | Exemplo −0,1/+0,1 correto e claro | cálculo | Nenhum |
| 08 | (fora) "nesta ordem" → "ordem que fizer sentido" | aceitar | Tira uma regra fixa e mantém a sequência como exemplo | — | Nenhum |
| 08 | (fora) passada 1 "critério de sucesso" → "hipótese individual" | aceitar com ajuste | A ressalva é boa, mas o passo perdeu a função | — | "Critério de sucesso provisório: registrar como hipótese e confrontar com o objetivo" |
| 08 | (fora) prioridade "ritmo + gancho + recurso visual" apagada | aceitar com ajuste | Viés de vídeo curto. O texto novo é bom | — | Manter o trio como **exemplo** para vídeo curto vertical |
| 08 | (fora) "8 itens" e "12 pontos" apagados | aceitar com ajuste | Os números não tinham lista em nenhum arquivo. A perda é pequena | grep no repositório | Se existirem em `padrao/prompts`, apontar para lá |
| 08 | (fora) calibração 5/5 "quadro não acompanha" | aceitar com ajuste | A ressalva de que 5 casos não dão taxa de sucesso está certa. "Quadro ausente" é falso | teste rodado hoje: 5/5 | Citar `plano_31.jpg` e a data de 21/12/2026 |
| 08 | (fora) recriacao §"verificado nesta sessão" (4 CPU, 15 GB, sem GPU, filtros, libvmaf ausente, 119 fontes, YouTube bloqueado) | rejeitar | Fatos datados foram trocados por um conselho genérico. Isso apaga informação | nproc, free, /opt | Manter como "registro de 21/12/2026", atualizar o Blender (4.5.18 em /opt) e somar o conselho de conferir de novo em cada ambiente |
| 08 | (fora) MPFB/CMU "conferir licença" | aceitar | Prudência sobre licença | não abri | Nenhum |
| 08 | (fora) novas tabelas (métodos por ação/som/continuidade/argumento; matriz de variações; escolha por ensaio) | aceitar com ajuste | Boas e alinhadas com "opção + quando funciona". O texto é telegráfico | — | Reescrever as células em frases completas. Explicar "início incluído e fim excluído" com um exemplo |
| 09 | 1 rótulos de evidência em três dimensões | aceitar | O padrão antigo misturava origem e decisão ("observado, medido, inferido, indeterminado, proposto") | padrao-de-estudo.md nas duas versões | Conferir se a versão do GPT é a mesma base aprovada (o arquivo do GPT é bem maior que o do repositório, que tem 16 linhas) |
| 09 | 2 H14 "o original deve ganhar" | aceitar com ajuste | Em MUSHRA (BS.1534), a referência escondida deve receber nota alta, e quem falha é **excluído** (de memória, não conferido). O GPT tirou a função de detectar o avaliador distraído | estudo-E, nas duas versões | Manter a triagem de avaliadores e os controles fora do placar |
| 09 | 3 VIS.04 ↔ A12 | aceitar | A12 (profundidade e paralaxe) não tinha item | Bíblia l.609; grep no YAML | A paralaxe também depende da construção (multiplano, 3D): citar VIS.19 |
| 09 | 4 AUD.15 ↔ B14 | aceitar | B14 (perspectiva sonora) não tinha item | Bíblia l.393 | Nenhum |
| 09 | 5 ENC.04 ↔ B16 | aceitar com ajuste | B16 (transições sonoras) é sobretudo ponte de som entre cenas: J-cut, L-cut | Bíblia l.395 | Ligar também a MON.04 e MON.05 |
| 09 | 6 AUD.14 ↔ B18 | aceitar com ajuste | B18 (automação) inclui posição, filtros e reverberação, não só ganho | Bíblia l.397 | Citar esses parâmetros no detalhe |
| 09 | 7 CON.10 soma dos segmentos | fora do escopo | É código | — | Revisor de código |
| 09 | 8 LRA em vídeos curtos | aceitar | Confirmado: R128-2023 nota 2 e R128 s1 | R128, S1 | Citar a nota 2 (abaixo de 1 min) no YAML e no texto |
| 09 | 9 Blender | aceitar com ajuste | O registro estava velho | /opt/blender-4.5.18 | Registrar a versão e o caminho com data, sem apagar o histórico |
| 09 | 10 transferência entre departamentos | não verificado | Os arquivos (Base A/B) estão fora desta lista | não abri | Verificar na rodada da Bíblia |

## Informação apagada

- **Os 94 itens continuam lá:** os conjuntos de IDs são idênticos (conferido com diff). Contagem: antes 12 auto, 23 semi e 59 manual; agora 5, 30 e 59. O anexo só **ganhou** linhas (A12, B14, B16, B18) e uma coluna.
- Apagados sem substituto equivalente:
  1. a frase de abertura do catálogo;
  2. o registro datado do ambiente em `recriacao-limites-e-linguagens.md`: CPU, RAM, GPU, lista de filtros, libvmaf ausente, 119 fontes, bloqueio do YouTube;
  3. "testado aqui", trocado por "arquivo ausente", o que é falso;
  4. em `camadas-de-analise.md`, o "por que importa" de ENC.01 ("assinatura mais copiada") e de ENC.02;
  5. as lições observadas da v1 em `metodo-geracao-com-referencia.md`;
  6. "garante que a ficha está certa, não só cheia", trocado por uma frase burocrática que diz menos;
  7. "auto = medição determinística", definição útil que sumiu;
  8. exemplos heurísticos (3 a 5 elementos; ritmo + gancho + visual), que deveriam voltar como exemplos marcados.

## Regras fixas ou viés

- **Removidos corretamente:** "±1 LU usual de entrega" (falso pela R128-2023); `scale=360:640` (viés vertical); "nesta ordem"; "a maioria"; veto universal a chibi e olhos grandes. O veto vale para o projeto, não para a base.
- **Novo excesso de cautela:** passar AUD.13 e CTX.06 para semi mistura **medir** e **interpretar**. LUFS integrado e pico real são medidas normativas determinísticas (BS.1770 / R128). Proposta: auto para o número; o script não publica o LRA quando a duração for menor que 60 s; a interpretação vai para o item da Bíblia. Isso mantém a definição "auto = determinística".
- **Parâmetros do projeto que ainda não estão marcados como tais:** −40 dB / 0,5 s, max(80 ms; 1,5 quadro), semente 0 e 5.000 instantes. O relatório 09 diz que são opções da implementação. O YAML deveria dizer o mesmo item a item ("escolha do projeto; alternativa: …").

## Clareza

O texto do GPT é tecnicamente mais cauteloso, mas muitas vezes telegráfico e abstrato para um leitor não engenheiro. Exemplos:

- "Controle descritivo com 5.000 instantes uniformes no vídeo, semente 0";
- "Assinalar início incluído e fim excluído";
- "verifica estrutura e encaminha a validação de conteúdo";
- tabelas com células de três palavras ("Ajustar recuo por frase").

Recomendação: cada ressalva nova vem com uma frase do que fazer, em português corrente, e um exemplo. Os relatórios 07 a 09 também usam a coluna "Fonte e consulta" com "Código aberto" ou "FFprobe aberto" sem dizer o que a fonte afirma. A página do ffprobe não sustenta o item 07-1.

## Lacunas

As "Dez lacunas" são quase todas lacunas de **validação** (provar que os métodos funcionam). Fazem sentido, mas a nº 1 (recuperar What If e S01/S02) é do projeto, não da base geral. Faltam lacunas de **cobertura de conhecimento**.

Faltas que conferi com busca grosseira por palavra na Bíblia 1.1 (0 ocorrências):

- stop motion;
- escolas de montagem (soviética, Eisenstein; continuidade clássica; Nouvelle Vague);
- sistemas de cor e transferência (Rec.709 / BT.709, HDR PQ / HLG);
- audiodescrição;
- intercâmbio EDL / AAF / OpenTimelineIO.

Faltas de memória, não conferidas:

- **Estilos e técnicas de animação**, com taxonomia própria: cel e animação limitada (em 1s, 2s, 3s), recorte digital, stop motion, rotoscopia, motion graphics, 3D toon / NPR.
- **Escolas de montagem e de narrativa:** clássica, soviética, Nouvelle Vague, montagem acelerada de clipe, cinema lento; estruturas narrativas não ocidentais.
- **Sistemas e gestão de cor:** sRGB / Rec.709 / gama 2,4, Rec.2020, PQ / HLG, ACES e LUTs. O ACES aparece na Bíblia, mas falta a cadeia de exibição.
- **Mixagem e formatos:** stems, M&E, 5.1 / 7.1 / Atmos, downmix, alvos de loudness por destino. R128 s2 (streaming) é citada na R128, mas não foi aberta.
- **Acessibilidade:** legenda para surdos (SDH / CC), audiodescrição, Libras, risco de fotossensibilidade (ITU-R BT.1702), contraste de texto.
- **Pipelines de estúdio:** etapas, nomenclatura, versionamento, revisão e aprovação, intercâmbio.
- **Formatos de plataforma:** zonas seguras, especificações de entrega, recodificação pela plataforma.
- **Outros temas:** direitos e licenças (música, imagem, IA), localização e dublagem, gêneros ainda pouco cobertos (publicidade, documentário, videoclipe, cinemática de jogo, ao vivo, 360/VR).

Sugestão: separar a tabela em "lacunas de validação" e "lacunas de cobertura".

## Recomendação final

**Aceitar a maior parte da revisão das etapas 7 a 9, com ajustes, antes de levar ao usuário.** As correções técnicas centrais estão certas e conferidas em fonte primária:

- LRA ≠ faixa dinâmica, e LRA inadequado abaixo de 1 min (R128-2023, S1, Tech 3342);
- ±1 LU não é a tolerância usual;
- SSIM exige o mesmo tamanho, e o 360×640 forçado era viés;
- jump cut estava mal definido;
- os fundamentos A12, B14, B16 e B18 estavam sem item.

**Rejeitar** a troca dos fatos datados do ambiente por texto genérico e a remoção da frase do catálogo. **Corrigir** duas afirmações falsas do GPT, que vêm de ele não ter tido acesso aos arquivos: "teste_toon.png ausente" e "quadro da calibração ausente" (5/5 reproduzido hoje). **Reescrever** os trechos novos em linguagem clara. **Rever** a passagem de AUD.13 e CTX.06 para semi. **Acrescentar** as lacunas de cobertura. Nada disso foi aplicado ao repositório: esta verificação não modificou outros arquivos.

## Aplicado

21/12/2026, a pedido do coordenador. Ponto de partida: a versão do GPT dos arquivos abaixo, com os vereditos desta verificação aplicados no repositório `/home/user/Estudos/`. Tudo continua **PROPOSTA, aguardando aprovação do usuário**. Os geradores e o `montar_biblia.py` não foram rodados, e o código das ferramentas não foi tocado.

**`producao-visual/modelos/checklist.yaml`** (versão do GPT + ajustes)

- Os 94 IDs continuam lá e o YAML carrega sem erro.
- **Contagem final: 7 auto, 28 semi, 59 manual.** O teste `ferramentas/testar_revisao.py` confere 5/30/59 e precisa ser ajustado.
- CTX.06 e AUD.13 voltaram a auto. A interpretação foi para o texto do item. No AUD.13 entraram:
  - a regra do LRA só em peças de 1 min ou mais, citando a R 128-2023 (nota 2) e a R 128 s1;
  - a explicação de que LRA não é faixa dinâmica (Tech 3342).
- Continuam semi: CTX.10, AUD.12, AUD.15, VIS.09 e VIS.10. O motivo de cada um está no texto:
  - CTX.10: o cropdetect trata como preto tudo abaixo de um limiar;
  - AUD.12: os limiares −40 dB / 0,5 s são escolha do projeto; os padrões do FFmpeg são cerca de −60 dB e 2 s;
  - AUD.15: um mono duplicado ou uma redução de 5.1 enganam a correlação;
  - VIS.09 e VIS.10: o motivo está no próprio detalhe do item.
- Informação devolvida:
  - a definição de auto ("medição determinística"), com uma nota de que o número é auto e o significado dele é interpretação humana;
  - exemplos de proporção e tarjas;
  - "por plano e ao longo do vídeo";
  - "mono/estéreo, abertura, panorâmica";
  - "3 a 5" como exemplo marcado.
- VIS.09 passou a se chamar "Brilho digital e contraste aparente (indício de exposição)".
- ENC.02 explica a diferença para jump cut e manda o jump cut para MON.04.
- ENC.04 ganhou B16 e a ligação com MON.04. AUD.14 ganhou os parâmetros da automação. VIS.04 ganhou a nota sobre multiplano e 3D, com remissão a VIS.19.
- O cabeçalho registra o que mudou na versao 2.

**`producao-visual/modelos/gerar_anexo_biblia.py`:** versão do GPT, sem mudança.

**`camadas-de-analise.md`**

- Contagem 7/28/59 e definições de auto e semi devolvidas, com as ressalvas.
- De volta: "garante que a ficha está certa, não só cheia" e "faz tudo localmente", agora com as duas exceções (download do Whisper e revisor externo).
- ENC.01 e ENC.02 recuperaram o "por que importa". O jargão foi explicado com exemplos: 80 ms ou 1,5 quadro, os 5.000 instantes sorteados, a semente 0 e a folga de 30 ms.
- ENC.12 traz "3 a 5" como exemplo. O aviso de coincidência foi reescrito.
- A seção "Como aplicar o modelo 2" foi reescrita com os 5 itens reais, um exemplo de anotação, a explicação de Spearman e uma tabela em frases completas.
- Nova linha em "Limites conhecidos": LRA em peças curtas.
- Nova nota de fontes conferidas: EBU R 128-2023, s1, Tech 3342 e `ffmpeg -h`.

**`metodo-de-desmontagem.md`**

- A ênfase no encaixe voltou, como observação do caso e não como estatística, junto com os três tipos de relação.
- "Critério de sucesso provisório" voltou.
- A prioridade voltou com o exemplo "ritmo + gancho + recurso visual" marcado como exemplo de vídeo curto.
- "Da hipótese à decisão" foi reescrita. "Início incluído e fim excluído" e o Δt agora têm exemplos numéricos.
- A tabela de métodos foi escrita em frases completas e marcada como opções.

**`metodo-geracao-com-referencia.md`**

- As lições observadas da v1 voltaram (referência não lida, adjetivos, fundo cinza, vícios do modelo), separando o que foi observado das hipóteses, cada hipótese com o teste que a confirma ou derruba.
- O veto a chibi e olhos grandes vale **para o projeto**, com remissão a `padrao/anti-exemplos`. Na base geral, esses traços aparecem como estilos legítimos.
- "O que manter" e "o que nunca fazer" voltaram, com os 8 itens e os 12 pontos da v1 citados.
- A calibração voltou a 5/5, reproduzida hoje com `plano_31.jpg`, e com o limite de que não é taxa de acerto.
- A matriz de variações foi reescrita em frases completas.

**`recriacao-limites-e-linguagens.md`**

- Voltaram os fatos datados do ambiente: 4 CPUs, 15 GB, sem GPU, Node 22, filtros, libvmaf ausente, 119 fontes, bloqueio do YouTube. O Blender foi atualizado para 4.5.18 em `/opt`.
- A frase sobre `comparar.py` e a calibração voltou.
- A seção de SSIM foi reescrita com o teste de tamanhos diferentes.
- A seção "Interpretação do relatório" foi reescrita com exemplos.
- Nova nota sobre a tolerância de loudness da R 128-2023 (±1 LU só para ao vivo).

**`ferramentas-por-tarefa.md`**

- "aqui" voltou a ser descrito, com os recursos atuais e o Blender 4.5.18.
- `teste_toon.png` voltou a constar como testado, com o caminho completo: `producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/teste_toon.png`. O arquivo existe.
- Moho: a frase original voltou, marcada como "de memória, não conferido".
- "Agora: nenhuma conta" voltou, com a ressalva de que o projeto ainda não rodou de ponta a ponta.
- "Escolha por ensaio" foi reescrita em frases completas.

**Novo `producao-visual/referencias/estudos/lacunas-da-base.md`**

- Duas listas: **Validação** (V1–V9) e **Cobertura** (C1–C12): animação, escolas de montagem, cor (Rec.709/HDR), mixagem e formatos, acessibilidade, pipelines, plataformas, direitos, dublagem, gêneros, imersivo/interativo e narrativas de outras culturas.
- A recuperação do What If ficou como nota, por ser do projeto.
- Cada lacuna traz o que falta, por que importa e a fonte primária. As fontes estão marcadas "não conferido", salvo a R 128 e a s1.

**Pendências para outras pessoas**

1. A frase de abertura de `catalogo-de-itens.md` não foi reposta, porque o arquivo não estava na minha lista.
2. Como o checklist mudou, `catalogo-de-itens.md`, `estudos/anexo-medicao.md` e a Bíblia 1.1 precisam ser regenerados. Comandos: `verificar_ficha.py --catalogo`, `gerar_anexo_biblia.py` e `montar_biblia.py`. Até lá, `checar_integridade.py` deve acusar diferença.
3. `testar_revisao.py` precisa passar a esperar 7/28/59.
4. `comparar.py` deve deixar de calcular LRA em peças com menos de 1 min, e a nota "±1 LU usual" no código precisa sair. Fica com o revisor de código.
5. A linha ENC.04 em `camadas-de-analise.md` diz "automático + ouvido", mas o YAML marca manual. A inconsistência já existia antes e não foi resolvida.
