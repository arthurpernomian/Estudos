# Método: gerar imagens no estilo de uma referência (ChatGPT e similares)

_PROPOSTA de 21/12/2026. Nasceu do 1º teste real: com prompts de texto e a referência só "anexada", as fichas de
personagem saíram fora do estilo (chapadas, olhos grandes, proporções infantis) e só o cenário ficou próximo._

## Por que a v1 falhou
- **A referência foi anexada, mas não foi lida.** O modelo usa a imagem como sugestão vaga. Ele precisa ser obrigado a
  descrevê-la antes de desenhar.
- **O estilo foi descrito com adjetivos** ("cel-shaded", "bold outlines"). Cada modelo interpreta do seu jeito, e
  "cartoon" puxa para o desenho infantil genérico.
- **As fichas foram feitas sobre fundo cinza liso:** sem a luz do filme, nascem chapadas e contaminam todas as imagens seguintes.
- **Não havia o que proibir:** chibi, olho grande e vetor chapado são o "padrão" do modelo e precisam ser vetados por nome.

## O método (por imagem, no mesmo chat)
1. **Analisar:** anexar a referência e pedir uma descrição em 9 pontos (câmera, corte, posição, luz, cor, linha,
   sombreamento, proporções, textura), sem gerar. O modelo "olha" antes de desenhar, e você confere se ele entendeu.
2. **Gerar:** o prompt traz:
   - **DNA do estilo:** como o original é desenhado, observado e medido;
   - **o que manter** da referência (8 itens);
   - **o que mudar** (personagens e cenário próprios);
   - os tópicos do plano;
   - **o que nunca fazer** (lista nominal dos vícios do modelo).
3. **Autoavaliar e corrigir:** o modelo dá nota de 1 a 5 em 12 pontos, comparando com a referência, e gera uma versão corrigida.
4. **Medir:** `ferramentas/verificar_imagem.py GERADA REFERENCIA` compara brilho, saturação, contraste, sombreamento suave,
   detalhe, contorno escuro e paleta (ΔE2000). Fora da tolerância, a ferramenta diz o que pedir na correção.
5. **Conferir de olho:** enquadramento e conteúdo, lado a lado (a ferramenta mede estilo, não composição).

## Como escrever o DNA do estilo
Observar recortes ampliados do original e escrever **regras verificáveis**, não adjetivos:
- quantos tons por superfície;
- se a borda da sombra é dura ou suave;
- cor e espessura da linha (em px a 1080p);
- proporção cabeça/corpo;
- tamanho do olho;
- nível de saturação em %;
- cor da sombra;
- névoa e grão.

Medir o que dá para medir (`verificar_imagem.py` nos próprios quadros originais) e colocar os números no texto.

## Calibração
`ferramentas/teste_verificar_imagem.py`: um quadro original levemente recortado e recomprimido **passa**; saturado,
clareado, achatado e com contorno grosso **reprovam** na medida certa (5/5 em 21/12/2026).

## Limites
- A ferramenta compara com **um** quadro de referência. Dois planos diferentes do próprio original já podem "reprovar"
  entre si, porque o conteúdo muda as medidas. Por isso compare sempre com o quadro do **mesmo** plano.
- Fichas de personagem não têm quadro equivalente no original: a medida serve de indício, e o julgamento é de olho.
- As notas que o ChatGPT dá a si mesmo (mensagem 3) não são confiáveis sozinhas: a medição e o seu olho decidem.
