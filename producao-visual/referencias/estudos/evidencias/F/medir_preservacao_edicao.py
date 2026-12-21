"""Mede quanto a edição com seleção (ChatGPT, v4) mudou a área FORA do personagem.
Uso: python3 medir_preservacao_edicao.py  (rodar a partir da raiz do repositório /home/user/Estudos)
Compara gerada (redimensionada ao tamanho do original, LANCZOS) × quadro original, numa caixa sem personagem.
Limite: o redimensionamento e o JPEG do original já produzem alguma diferença; valores baixos = preservado."""
from PIL import Image
import numpy as np
R = 'producao-visual/recriacao/what-if-1000-pound-weights-min1/'
casos = [  # gerada, original, caixa (x0,y0,x1,y1) sem o personagem editado, em pixels do original 1280x720
    ('imagens-geradas/juiz_ref_v4.png', 'referencias-originais/plano_47.jpg', (0, 0, 700, 720)),
    ('imagens-geradas/maru_ref_v4.png', 'referencias-originais/plano_04.jpg', (0, 0, 650, 720)),
    ('imagens-geradas/elenco_ref_v4.png', 'referencias-originais/plano_40.jpg', (0, 0, 1280, 200)),
]
print('gerada | tamanho gerada | tamanho original | dif. média (0-255) | p95 | fração de pixels com dif.>30 | RGB médio orig → gerada')
for g, o, (x0, y0, x1, y1) in casos:
    G = Image.open(R + g).convert('RGB'); O = Image.open(R + o).convert('RGB')
    Gr = np.asarray(G.resize(O.size, Image.LANCZOS)).astype(float)[y0:y1, x0:x1]
    Or = np.asarray(O).astype(float)[y0:y1, x0:x1]
    d = np.abs(Gr - Or)
    print(f'{g.split("/")[-1]} | {G.size} | {O.size} | {d.mean():.1f} | {np.percentile(d,95):.1f} | '
          f'{(d.max(axis=2)>30).mean():.3f} | {Or.reshape(-1,3).mean(0).round(1)} → {Gr.reshape(-1,3).mean(0).round(1)}')
