# Roteiro do piloto para a sessão LOCAL (Character Creator 5) — 21/12/2026

Leia antes: `ficha-BRUTO.md` (mesma pasta) e `producao-visual/referencias/caminho2-personagens-prontos.md`.
O usuário compra e faz login; a local opera no PC. Nada é comprado sem o usuário.

1. **Conferir na loja oficial (reallusion.com) e registrar na passagem:** preço do CC5 (perpétua e assinatura), se o teste
   grátis permite exportar para o Blender, e o preço dos pacotes "Classical Cartoon Motion" do ActorCore. As fontes da
   nuvem discordam (US$ 299 × US$ 498). Mostrar ao usuário e esperar a decisão de compra.
2. Instalar o CC5 e o **CC Auto Setup for Blender** (gratuito) no Blender 5.3.1.
3. Montar o BRUTO pela ficha: base masculina, proporções da tabela, cabeça raspada, barba curta grossa com trança, regata
   verde-oliva com friso, short largo com friso, cinto largo com fivela redonda, meias e tênis brancos, giz nas mãos.
   Salvar o projeto do CC (.ccProject) no Drive. Tirar 3 capturas (frente, perfil, rosto) para a nuvem conferir.
4. Escolher 2-3 caminhadas pesadas/confiantes feitas à mão (ActorCore). Critério: ~90 passos/min, base larga, peso.
   Aplicar ao BRUTO, gravar 4 s.
5. Exportar para o Blender (Auto Setup / Data Link ou FBX), salvar `BRUTO_piloto.blend` com: coleção **BRUTO**
   (corpo, roupas, cabelo/barba, esqueleto) e a ação de caminhada. Guardar no Drive (`G:\Meu Drive\Estudos-arquivos\`)
   e informar nome, tamanho e sha256.
6. Rodar: `blender -b --python-exit-code 1 --python producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/plano40/plano40.py -- --bvh 08_04.bvh --externo BRUTO=<caminho>/BRUTO_piloto.blend --saida piloto --escala 100 --quadros 1,30,56`
7. Passagem `docs/passagens/AAAA-MM-DD_HHMM_local-para-nuvem.md` com tudo acima, num branch `local/piloto`.

## Já testado na nuvem (21/12)
`--externo` funciona com um personagem substituto (o BRUTO atual com materiais "de loja"), com caminhada que anda e com
caminhada no lugar (aí usa 1,1 m/s, ajustável por `--externo_vel`). Requisitos do arquivo: coleção com o nome do personagem,
um esqueleto com a ação de caminhada, materiais Principled BSDF (os que não forem são avisados no log com "AVISO").
Risco: o Auto Setup do CC pode criar materiais em grupos de nós; se aparecer "AVISO", registrar na passagem.
