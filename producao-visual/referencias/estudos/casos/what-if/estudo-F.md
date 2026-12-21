# Caso What If — teste do Estudo F

_Anexo de caso. Origem: seção 9 de `../../estudo-F-limites-ferramentas-ia.md` (separado em 21/12/2026 por decisão do usuário: "Separar em anexos"). Os estudos são base geral para qualquer produção; os testes em vídeos reais ficam aqui._

## Teste no caso real: What If, 1º minuto — **aguardando aprovação do usuário**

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

## Dados do caso que estavam no corpo geral do estudo
- Uma imagem × camadas: no What If as camadas (personagem e cenário) são diferentes (medido).
- Matriz por tipo de vídeo: "Animação 2D com contorno sobre cenário 3D (What If)"; decisão do usuário: não gerar personagem como imagem.
- Geração de imagem: no original do What If o cenário vem de um modelo 3D único (inferido).
