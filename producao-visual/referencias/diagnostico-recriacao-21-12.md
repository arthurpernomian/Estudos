# Diagnóstico: por que a recriação ficou diferente (21/12/2026)

_Avaliação do usuário depois da prova do caminho A:_
> "Ficou muito diferente. Não use o caminho A ou use ele minimamente. O seu método de extração e conferencia estão ruins e a geração de imagens também não está acompanhando"

## 1. Extração: medi o que é fácil, não o que define o estilo
- A extração mede **estatísticas globais** de cada quadro: brilho, saturação, paleta, densidade de bordas, gradiente.
  Duas imagens com a mesma média de cor podem ter visuais completamente diferentes.
- O que **define** o visual do original **não foi extraído**:
  - forma dos personagens: silhueta, proporção, desenho do rosto;
  - qualidade da linha: espessura, cor, onde engrossa;
  - como a sombra é recortada;
  - desenho da luz: de onde vem, o que ilumina;
  - linguagem de forma do cenário;
  - composição exata de cada plano;
  - como as camadas se integram.
- O "DNA do estilo" foi escrito por mim a partir de poucos recortes, **sem a sua validação**.

## 2. Conferência: a métrica não concorda com o seu olho
- O `verificar_imagem.py` deu 6 de 7 medidas "ok" para imagens que, para você, estão fora do estilo.
  **Uma métrica que discorda de quem decide está errada, e não pode servir de aprovação.**
- A calibração só provou que a ferramenta detecta as alterações que **eu** introduzi
  (saturar, clarear, achatar). Ela não provou que mede "parecer com o original".
- O comparador de vídeo também compara números globais. Nada nele mede se um personagem ou cenário
  "é do mesmo desenho".
- **Decisão:** a partir de agora, as métricas são só **indícios**. A aprovação é sua, até existir uma métrica
  validada contra as suas avaliações.

## 3. Geração: texto não transmite um estilo de estúdio
- O ChatGPT gera cada imagem do zero. A referência anexada funciona como sugestão, e o modelo volta ao
  estilo padrão dele.
- Personagens e cenário saíram de imagens separadas, sem geometria compartilhada. No original, tudo vem do
  mesmo modelo 3D e do mesmo desenho de personagem.
- O caminho A (animar recortes) não tem animação de corpo, e o resultado parece um "recorte animado".

## 4. Caminho A: uso mínimo
Daqui em diante, o caminho A fica só para montar o vídeo: cortes no tempo certo, transições, quadros de
impacto e efeitos de composição. Não é mais o meio de produzir a imagem.

## O que muda (proposta, aguardando o usuário)
1. **A conferência passa a ser calibrada pelo seu olho.**
   - Você avalia um conjunto pequeno de imagens (originais, v1, v2, prova), marcando "parece" ou "não parece" e o motivo.
   - Só uso como critério uma medida que concorde com essas avaliações.
   - Candidatas a testar: semelhança de estilo por rede neural (embeddings de imagem, distância de estilo por
     matriz de Gram) e comparação de contorno e de estrutura com o quadro original.
2. **A extração vira ficha visual por plano, com evidência ampliada.**
   - Recortes em resolução cheia de cada atributo: linha, sombra, rosto, mão, luz, textura.
   - Você confirma ou corrige a ficha antes de qualquer geração.
3. **A geração deixa de partir do texto e passa a partir da estrutura da imagem.** Opções, da mais fiel para a mais autoral:
   - **a. Editar o quadro original** (trocar só o personagem). É a mais fiel, porque o estilo vem dos próprios pixels.
     A imagem final contém a arte do canal: só serve para estudo privado, nunca para publicar.
   - **b. Gerar controlado pela estrutura do original:** contornos, profundidade e pose extraídos do quadro, com
     uma imagem de estilo. Precisa de um modelo com esse controle (serviços pagos, ou rodar aqui sem placa de
     vídeo, devagar).
   - **c. Caminho C de verdade:** cenário em 3D (Blender) com shader de desenho, o que dá consistência entre
     planos; personagens desenhados por artista ou gerados por (a)/(b) sobre o render 3D.
