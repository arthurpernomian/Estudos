# Briefing do revisor — plano 40 (versão 1, 21/12/2026)

## O projeto
Recriamos o estilo de um vídeo de animação do YouTube ("What If You Wore 1,000-Pound Weights for 10 Years?").
O plano 40 (51,70–53,57 s, 56 quadros a 30 por segundo) mostra **4 atletas caminhando lado a lado em direção à câmera**
num estádio, com torcedores dos lados. Nossos personagens são **próprios** (outros rostos, cores e figurinos), mas o
**estilo, a qualidade e o movimento** devem chegar ao nível do original. Design diferente não é erro; qualidade e estilo
diferentes são.

## Como o original é feito (medido ou observado no Estudo C do projeto)
- Personagens provavelmente **3D com sombreamento de desenho**: sombra em 2 tons com borda dura e contorno escuro.
- **Cadência:** o plano 40 está "em uns" (uma pose nova a cada quadro, ~30 poses/s); joelhos e bermuda mudam a cada quadro.
- **Linha de contorno:** escura, pouco saturada; neste trecho de pôr do sol, avermelhada (~#603a36). Espessura ~2 px com o
  personagem a ~364 px de altura e ~4 px a ~900 px. Há linhas internas (dobras de roupa, músculos, rugas do rosto).
- **Cenário sem contorno forte**, desfocado atrás dos atletas (nitidez personagem 1379 × fundo 242), com névoa clara ao longe.
- **Sombra de contato** e sombra projetada no chão; grama na frente dos pés; poeira/grama levantada nos passos.
- **Recorte de luz:** filetes claros nas bordas de braços e pernas.

## A caminhada no original (medida em 21/12, personagem forte de regata azul)
- Pé esquerdo (da tela) no ar nos quadros 4–12; pé direito nos quadros 24–31; esquerdo de novo nos quadros 43–50.
- **Um passo a cada ~20 quadros (~0,65 s), ~92 passos por minuto:** andar lento, pesado, confiante; longo tempo com os dois
  pés no chão.
- **Base larga:** pés na largura do quadril, nunca cruzam a linha do meio.
- Braços pendem afastados do tronco (mãos grandes), balanço pequeno.
- Os atletas crescem na tela ao longo do plano (aproximam-se da câmera).

## O estilo dos personagens no original (observar nas imagens)
- **Roupas com volume:** tecido afastado do corpo, barras e debruns (ex.: bermuda larga com friso branco, regata com
  acabamento), dobras desenhadas por linha, cinto com fivela. Nada de "tinta no corpo".
- **Cabelos com mechas:** volume, silhueta recortada, linhas internas de mecha; nunca um bloco liso.
- **Rostos desenhados:** olhos com pálpebra e íris, sobrancelhas marcadas, nariz e boca com linha, barba com volume e borda
  irregular, expressão.
- **Proporções de cartum:** mãos e pés grandes, ombros largos nos fortes, cabeças com formas simples.

## Como o nosso render é feito (para a correção ser concreta)
Blender, cena por código (`plano40.py` + `personagens.py`). Corpos do MPFB (MakeHuman), caminhada de captura de movimento
da CMU (arquivo BVH) redirecionada para o esqueleto, peças de roupa/cabelo como malhas sobre o corpo.
**Parâmetros que eu posso mudar:**
- `caminhada`: qual captura da CMU usar (ritmo e estilo do andar), trecho inicial, velocidade de reprodução;
- `abrir` (braços) e `abrir_pernas`: abertura mínima para fora (evita mão na barriga e pés cruzando);
- `folga` e `alisar` de cada peça de roupa: quanto o tecido se afasta do corpo e quanto esconde os músculos;
- `barra`, `debrum`, `boca_da_perna`: acabamentos e alargamento das barras;
- `mechas`: número, comprimento, espessura e direção das mechas de cabelo; estilo (curto, coque, reto);
- `rosto`: cílios/pálpebra, linha da boca, sobrancelha (espessura, altura), íris (tamanho, cor);
- `linha`: espessura (metros), cor, linhas internas (dobras) ligadas ou não;
- `macro`: proporções do corpo (altura, massa, músculo, proporção), por personagem;
- `camera`: distância, altura, lente, recuo; `foco`.
Fora da lista (vira tarefa à parte): modelar à mão, simulação de tecido, desenhar por cima.

## Nossos personagens (designs do projeto; cores e figurinos NÃO são erro)
- **ALTA:** mulher muito alta e magra, coque alto preto, pele marrom escura, regata verde-azulada com faixa laranja, short.
- **BRUTO:** homem forte de formas simples, cabeça raspada, barba preta curta e grossa com uma trança, pele morena,
  regata verde-oliva, cinto de couro marrom, giz nas mãos, sorriso convencido.
- **COLOSSO:** o mais alto e pesado, silhueta simples, cabelo preto reto no alto (flat-top), rosto calmo e sério,
  regata cinza-ardósia, calça de moletom grafite.
- **VELOZ:** jovem magro e atlético, cabelo curto platinado, jaqueta roxa e branca, sorriso confiante.
