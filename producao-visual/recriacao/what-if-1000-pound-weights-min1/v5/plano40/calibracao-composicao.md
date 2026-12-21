# Calibração do `ferramentas/compor.py` (21/12/2026)

Camadas do PRÓPRIO plano 40, estragadas de propósito: personagens com linha preta, croma ×1,5 e L +15; fundo
trocado pelo estádio v2 (nítido demais). Pergunta: a integração traz as medidas de volta para as do original?

| medida | original | sem integração | com integração |
|---|---|---|---|
| nitidez das bordas do fundo (p95 do Laplaciano) | 4 | 17 | **4** |
| contraste de nitidez personagem/fundo | 29x | 10x | **34x** |
| cor da linha nos personagens | #382f33 | #070505 | **#382f33** |
| intensidade de cor dos personagens (croma) | 17,3 | 19,5 | **16,3** |
| luz dos personagens (L) | 112,8 | 107,2 | 115,7 |

Erros meus achados nesta calibração, já corrigidos:
1. A nitidez medida pela variância do Laplaciano era dominada pelo céu liso: trocada pelo percentil 95.
2. A cor média em Lab não via a saturação (os canais a e b se cancelam): trocada por croma e L.
3. `--sem-integracao` caía no padrão "auto": as duas versões eram integradas, e a comparação não existia.
4. A 1ª versão do teste pintava de preto todas as áreas escuras e estragava o conteúdo, não o estilo.

Limite: L passa um pouco do alvo (a troca da cor de linha clareia antes do tingimento). A medida não substitui o seu olho.
