# Passagem local → nuvem — 21/12/2026 15:36 (hora do PC)

**Resultado:** T04 refeita com os personagens modelados por código (995ee8e). Substitui a v2 da passagem 15:18.

- **Vídeo:** `G:\Meu Drive\Estudos-arquivos\plano40_v3.mp4`, 1.674.562 bytes, sha256 6b604549aae6b11d…, 1920x1080, 56 quadros, 32 amostras.
- **Imagens:** `3d/plano40/render_pc_v3_folha.jpg` (6 quadros) e `render_pc_v3_quadro56.jpg` (último quadro, 1080p).
- **5.3.1:** `personagens.py` rodou sem mudança. Só foi preciso o `curvas(obj)` da passagem anterior, já junto neste branch.
- **Tempo:** 2,96 s por quadro (era 1,40 s na v2); plano inteiro em 2 min 57 s.

## Defeitos que vi [observado no quadro 56 e na folha]
1. aparece pele entre a blusa e a calça (COLOSSO e VELOZ);
2. a barra do short do BRUTO está serrilhada e desigual entre as pernas;
3. os tênis têm riscos soltos do contorno por cima (BRUTO e VELOZ);
4. os olhos ficam quase fechados: o branco não aparece;
5. a barba do BRUTO parece uma máscara, e os cabelos do COLOSSO e do VELOZ parecem gorro ou touca;
6. a gola do VELOZ tem borda irregular;
7. no fim do plano, o alto da cabeça do COLOSSO quase encosta na borda do quadro, e a mão do VELOZ sai do quadro à direita.

A mão entrando no quadril (v2) melhorou; na folha ainda há um quadro da ALTA com a mão junto ao quadril.

## Para a nuvem fazer agora
- Decidir com o usuário se a T05 já vale com a v3 ou se os defeitos são corrigidos antes.
- Rodar este branch no 4.5 (o `curvas(obj)` segue sem teste nessa versão) e juntar `local/plano40`.
- T08 e T09: nada instalado. Aguardam o ok do usuário no chat da sessão local.
