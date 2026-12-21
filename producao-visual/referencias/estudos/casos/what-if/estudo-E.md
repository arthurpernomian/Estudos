# Caso What If — teste do Estudo E

_Anexo de caso. Origem: seção 7 de `../../estudo-E-verificacao-identidade.md` (separado em 21/12/2026 por decisão do usuário: "Separar em anexos"). Os estudos são base geral para qualquer produção; os testes em vídeos reais ficam aqui._

## Teste no caso real — What If (1º minuto), v4 — **aguardando aprovação do usuário**

### 7.1 Ferramentas construídas, como foram calibradas e se concordam com o usuário

| Ferramenta | Função | Calibração feita | Tipo (seção 5) | O que errou ou não cobre | Concorda com os veredictos do usuário? |
|---|---|---|---|---|---|
| `extrair.py` | Desmontagem: cortes, cor, áudio, OCR, ASR | 39/39 em vídeo sintético (`calibracao-resultado.md`) | C01 | No vídeo real perdeu 9 de 48 cortes (achados à mão, depois corrigido com detecção por cor). Sem gabarito real, não mede falsos positivos | Não se aplica (análise, não estilo). Revocação real ≈ 81% (**medido** a partir do registro) |
| `verificar_ficha.py` | Cobra evidência e conferência na ficha | 8 erros plantados, todos achados | C01, C14 | Confere a forma da ficha, não se a análise está certa | Não se aplica |
| `verificar_imagem.py` | 7 medidas globais de estilo | Perturbações plantadas (saturar, clarear, achatar, engrossar) | C02 | Deu 6/7 "ok" a imagens reprovadas (v2) | **Não** (observado em `avaliacao-v2.md` e no diagnóstico) |
| `comparar.py` | Original × recriação em números globais | Cópia recodificada e variante com diferenças conhecidas | C01, C02 | Nada mede "é do mesmo desenho" | Não testado contra veredicto; não serve para estilo (**inferido**) |
| `verificar_identidade.py` | Regras numéricas do padrão | Padrões de teste | C01 | Só cobre o que é número | Não se aplica |
| `estilo.py` | Sonda CLIP: ordena por estilo | 3 vazamentos achados (C03, C06); AUC 0,93–0,97 por rodada fora do treino (C04) | C03, C04, C06 | Originais novos de 0,34 a 1,00; nenhum limiar separa; teste v4 contaminado (7.3) | Ordena v4 como o usuário, **mas sem valor de prova** (7.3) |
| `ficha_visual.py` | Mede linha, tons, sombra; mostra recortes | Nenhuma calibração formal registrada | — | Serve para o olho conferir | Indeterminado |
| `compor.py` | Integra camadas | Autodestruição controlada do próprio plano 40 (`calibracao-composicao.md`); 4 erros meus achados | C02 | Recuperou medidas, não o veredicto: a v5 "saiu errado" | **Não** (a v5 foi reprovada) |
| `animar.py` (caminho A) | Animação 2,5D | — | — | Prova reprovada: "muito diferente" | **Não** |
| `portao.py` | Portão: regras + estilo informativo + aprovação humana | Bloqueia sem aprovação (testado) | I19 | Depende das medidas acima | Correto por desenho: a decisão é do usuário |
| `revisar_deriva.py` | Tendência entre entregas | Achou as 3 derivas plantadas | C01 | Ainda não há entregas reais | Não testável ainda |

**Veredictos do usuário usados como gabarito (palavras dele em `docs/DECISOES.md`):** v1 fora; v2 fora (MARU "mais próximo até agora"); prova do caminho A "muito diferente"; v4 juiz "acertou ou está bem próximo"; v4 atletas "o estilo deles ficou diferente"; v5 "saiu errado".

### 7.2 Teste medido: edições v4 × quadros originais

**Pergunta:** as métricas ordenam as duas edições v4 como o usuário (juiz = próximo; atletas = fora)? E por qual motivo?

**Dados:** `imagens-geradas/juiz_ref_v4.png` × `referencias-originais/plano_47.jpg`; `imagens-geradas/elenco_ref_v4.png` × `referencias-originais/plano_40.jpg` (pasta `producao-visual/recriacao/what-if-1000-pound-weights-min1/`).

**Método (refazível):** `python3 producao-visual/referencias/estudos/evidencias/E/medir_v4.py` na raiz do repositório → `evidencias/E/metricas_v4.csv`.
- Gerada (1672×941) reduzida para 1280×720 (INTER_AREA), o tamanho do original.
- SSIM implementado conforme Wang et al. 2004 (janela gaussiana 11×11, σ 1,5, K1 0,01, K2 0,03) na luminância. **Conferido** contra o filtro `ssim` do ffmpeg: 0,9659 × 0,9641 (juiz) e 0,7948 × 0,7948 (atletas).
- PSNR; ΔE2000 médio por pixel; cosseno CLIP ViT-B-32 (o mesmo modelo do `estilo.py`).
- Regiões: quadro inteiro; juiz pela caixa oficial (x 0,55–0,98, y 0,25–0,95); **cabeça do juiz** pela minha estimativa visual (x 0,58–0,74, y 0,27–0,47 — **inferido**, é a parte que o modelo redesenhou); atletas pelas caixas de `v5/plano40/caixas.json`.
- **Âncoras (C10):** original × ele mesmo em JPEG qualidade 35 (só técnica); original × plano vizinho do mesmo vídeo (mesmo estilo, outro conteúdo).
- Sonda: `python3 ferramentas/estilo.py pontuar --modelo padrao/estilo-modelo.npz ...` → `evidencias/E/estilo_pontuar_v4.md`.

**Resultados (medido, 21/12/2026):**

| Caso | Região | SSIM | PSNR (dB) | ΔE2000 médio | Cosseno CLIP |
|---|---|---|---|---|---|
| juiz v4 × plano 47 (usuário: **próximo**) | quadro | 0,964 | 26,6 | 2,8 | 0,919 |
|  | juiz (caixa oficial) | 0,928 | 22,1 | 3,8 | 0,899 |
|  | só a cabeça (estimada) | **0,670** | 13,7 | **10,6** | **0,809** |
| atletas v4 × plano 40 (usuário: **fora**) | quadro | 0,795 | 15,4 | 9,6 | 0,827 |
|  | 4 atletas (união) | 0,626 | 12,7 | 15,6 | 0,784 |
|  | ALTA | 0,451 | 12,4 | 19,3 | 0,770 |
|  | BRUTO | 0,539 | 13,6 | 17,3 | 0,824 |
|  | COLOSSO | 0,417 | 9,5 | 28,2 | 0,835 |
|  | VELOZ | 0,630 | 15,6 | **10,2** | **0,860** |
| âncora: plano 47 × ele mesmo em JPEG 35 | quadro | 0,978 | 36,2 | 1,6 | 0,946 |
| âncora: plano 40 × ele mesmo em JPEG 35 | quadro | 0,973 | 35,8 | 1,7 | 0,958 |
| âncora: plano 46 × plano 47 (**mesmo estilo**, outro plano) | quadro | **0,560** | 11,1 | **25,8** | **0,657** |
| âncora: plano 39 × plano 40 (**mesmo estilo**, outro plano) | quadro | **0,600** | 13,0 | **18,6** | **0,721** |

| Imagem (sonda `estilo.py`) | Nota | Estava no treino? |
|---|---|---|
| juiz_ref_v4 | 1,00 | Não, mas ≈ 96% dos pixels são os do plano 47, que está no treino como positivo (**inferido** pela área alterada) |
| plano_47 (original) | 1,00 | **Sim** (positivo `min1_plano_47.jpg`) |
| elenco_ref_v4 | 0,06 | **Sim** (anti-exemplo `v4__elenco_ref_v4.jpg`) |
| plano_40 (original) | 0,93 (quadrante sup. esq. 0,23) | **Sim** (positivo) |
| maru_ref_v4 | 0,65 | Não |
| plano_04 (original) | 0,92 (quadrante inf. dir. **0,00**) | **Sim** (positivo) |

### 7.3 O que os números dizem

1. **No quadro inteiro, todas as métricas concordam com o usuário** (juiz mais perto que atletas em SSIM, PSNR, ΔE e CLIP) — **medido**.
2. **Mas concordam pelo motivo errado** — **inferido, com evidência medida:** a edição do juiz trocou uma área pequena (só a cabeça, ~3% do quadro pela caixa estimada); a dos atletas trocou cerca de metade do quadro (união das caixas ≈ 52%). O SSIM do juiz no quadro (0,964) está quase no nível da âncora de pura compressão (0,978). As métricas de referência completa medem **quanto do original ficou intocado**, não se o desenho novo está no estilo.
3. **As âncoras provam isso** — **medido:** dois planos **originais** do mesmo vídeo, com estilo idêntico, têm SSIM 0,56–0,60, ΔE 18,6–25,8 e CLIP 0,66–0,72 — **piores** que a edição reprovada dos atletas (0,795 / 9,6 / 0,827). Se essas métricas fossem de estilo, diriam que o próprio original está "mais fora do estilo" que o anti-exemplo.
4. **Olhando só a parte redesenhada, a concordância quase some** — **medido:** cabeça aprovada × atletas reprovados:
   - SSIM: cabeça 0,670 × melhor atleta 0,630. Ainda ordena certo, por 0,04, com uma caixa que eu estimei (sensível à caixa — **inferido**).
   - ΔE2000: VELOZ (reprovado) 10,2 fica **melhor** que a cabeça aprovada (10,6).
   - CLIP: VELOZ 0,860, COLOSSO 0,835 e BRUTO 0,824 ficam **acima** da cabeça aprovada (0,809). O CLIP ordena **errado** 3 de 4 comparações.
   - Atenção: as comparações não são justas (cabeça × corpo inteiro; o corpo do juiz foi mantido). É exatamente a confusão C07: não dá para separar estilo de conteúdo e de área com estas imagens.
5. **A sonda `estilo.py` acerta a ordem, mas o teste não prova nada** — **medido (contaminação) / inferido (consequência):** três das quatro imagens estavam no treino (dois positivos e o próprio anti-exemplo reprovado); a quarta (juiz v4) é quase toda pixels de um positivo. A nota 0,06 dos atletas é a sonda **lembrando** do treino (C05). Além disso, quadros originais têm quadrantes com nota 0,23 e 0,00: o mapa por quadrante também não é confiável.
6. **Amostra:** são **2 veredictos**. Qualquer métrica que ordene dois itens concorda por acaso em 50% das vezes. Este teste **não pode** validar nenhuma métrica; ele só pode **refutar** — e refuta o uso de SSIM, PSNR, ΔE e CLIP de referência completa como medida de estilo (item 3).

**Implicações (proposto):**
- Métricas de referência completa (SSIM, PSNR, ΔE pixel a pixel, LPIPS) servem para a pergunta "a edição mexeu só onde devia?" — útil no modo estudo (editar o quadro original). Não servem para "o desenho novo está no estilo?".
- Para estilo, a única referência válida hoje é o usuário. Uma medida automática só pode ser promovida depois de calibrada contra ele em **rodadas novas**, com **variantes que alteram a mesma área** (para tirar a confusão de área e conteúdo) e com **âncoras** (original, outro plano original, anti-exemplo).
- Retreinar a sonda **sem** as imagens do teste, ou testar só em imagens novas. Mais referências-ouro de **outros vídeos do mesmo estilo** continuam sendo o passo que falta (já registrado no `estilo.py`).

---

## Dados do caso que estavam no corpo geral do estudo
- M18 (segmentação de planos): no What If o extrator perdeu 9 de 48 cortes (medido a partir do registro: revocação ≈ 81%).
- I03 (modelo de cor): o What If muda de sol para chuva e fim de tarde.
- I18 (referências-ouro): com uma referência só, ensinam "este vídeo", não "este estilo" (`padrao/referencias-ouro/what-if-1000lb/README.md`).
- M29 (corte × batida): o What If não tem relação clara entre corte e música.
- I11 (geometria compartilhada): é como o original do What If parece ser feito (inferido em `como-o-original-e-feito.md`).
- Loudness: o What If mediu −14,1 LUFS.
