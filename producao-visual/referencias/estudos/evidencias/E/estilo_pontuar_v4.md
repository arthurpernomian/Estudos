# Estilo — 21/12/2026

Modelo: `padrao/estilo-modelo.npz` · {'clip': ('ViT-B-32', 'laion2b_s34b_b79k'), 'data': '2026-12-21', 'positivos': 108, 'anti_exemplos': 12, 'sinteticos': 240, 'grupos': ['filtro:aerografo', 'filtro:chapado', 'filtro:cinza', 'filtro:contorno_preto', 'filtro:foto', 'filtro:lapis', 'filtro:pintura', 'filtro:saturado', 'prova', 'v1', 'v2', 'v4'], 'validacao': [{'grupo_testado': np.str_('filtro:aerografo'), 'auc': 0.65, 'neg_max': 1.0, 'pos_p5': 0.529}, {'grupo_testado': np.str_('filtro:chapado'), 'auc': 0.947, 'neg_max': 0.994, 'pos_p5': 0.615}, {'grupo_testado': np.str_('filtro:cinza'), 'auc': 0.867, 'neg_max': 1.0, 'pos_p5': 0.556}, {'grupo_testado': np.str_('filtro:contorno_preto'), 'auc': 0.993, 'neg_max': 0.87, 'pos_p5': 0.594}, {'grupo_testado': np.str_('filtro:foto'), 'auc': 0.828, 'neg_max': 1.0, 'pos_p5': 0.47}, {'grupo_testado': np.str_('filtro:lapis'), 'auc': 1.0, 'neg_max': 0.002, 'pos_p5': 0.59}, {'grupo_testado': np.str_('filtro:pintura'), 'auc': 0.946, 'neg_max': 0.999, 'pos_p5': 0.673}, {'grupo_testado': np.str_('filtro:saturado'), 'auc': 0.684, 'neg_max': 1.0, 'pos_p5': 0.904}, {'grupo_testado': np.str_('prova'), 'auc': 0.935, 'neg_max': 0.983, 'pos_p5': 0.673}, {'grupo_testado': np.str_('v1'), 'auc': 0.985, 'neg_max': 0.508, 'pos_p5': 0.593}, {'grupo_testado': np.str_('v2'), 'auc': 0.997, 'neg_max': 0.111, 'pos_p5': 0.573}, {'grupo_testado': np.str_('v4'), 'auc': 0.931, 'neg_max': 0.615, 'pos_p5': 0.559}], 'faixas': (0.9, 0.5)}

| imagem | nota | resultado | sup. esq. | sup. dir. | inf. esq. | inf. dir. |
|---|---|---|---|---|---|---|
| juiz_ref_v4.png | 1.00 | mais perto | 0.98 | 1.00 | 0.75 | 0.91 |
| plano_47.jpg | 1.00 | mais perto | 1.00 | 1.00 | 0.93 | 0.97 |
| elenco_ref_v4.png | 0.06 | longe | 0.12 | 0.00 | 0.01 | 0.69 |
| plano_40.jpg | 0.93 | mais perto | 0.23 | 0.99 | 0.65 | 0.96 |
| maru_ref_v4.png | 0.65 | intermediário | 0.10 | 1.00 | 0.99 | 0.00 |
| plano_04.jpg | 0.92 | mais perto | 0.86 | 1.00 | 1.00 | 0.00 |
| plano_46.jpg | 0.96 | mais perto | 1.00 | 0.93 | 0.73 | 0.76 |
| plano_39.jpg | 1.00 | mais perto | 1.00 | 0.59 | 1.00 | 1.00 |

Use para ORDENAR variantes do mesmo plano; quadrantes com nota baixa mostram onde o estilo foge.
NÃO é aprovação: quadros originais novos variam de 0,34 a 1,00 nesta versão (ver docstring).
_Limite: o modelo aprende com as referências-ouro e os anti-exemplos que existem hoje. Sua avaliação continua decidindo._
