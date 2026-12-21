# Anti-exemplos: o que NÃO é a identidade

Cada arquivo é `<rodada>__<nome>.jpg`. Todos foram reprovados pelo usuário em 21/12/2026. São usados como negativos no
treino de `ferramentas/estilo.py`.

| arquivo | por que não é a identidade |
|---|---|
| `v1__estilo_v1` | cenário de anime limpo, saturado e detalhado demais; sem névoa nem formas grandes |
| `v1__ficha_maru_v1` | vetor chapado, olhos de anime, sem sombra de dois tons, contorno preto uniforme |
| `v1__ficha_elenco_v1` | proporções de desenho infantil (cabeça e olhos grandes), caricatura, quase sem sombra |
| `v2__estilo_v2` | correção exagerada: apagado, sem o contraste do original |
| `v2__ficha_maru_v2` | perto, mas o rosto e o volume são de outro desenho; boneco "colado" no fundo |
| `v2__ficha_elenco_v2` | humanos de quadrinho genérico, linha e sombra diferentes do original |
| `v4__elenco_ref_v4` | edição do plano 40 com os 4 atletas de uma vez e a ficha v2 anexada: o modelo redesenhou os corpos no estilo da ficha (anatomia de fisiculturista, rostos detalhados de quadrinho); o cenário ficou original |
| `prova__*` | recortes parados animados por código: parece recorte, sem animação de corpo nem integração de luz |

Para incluir um anti-exemplo novo: salve aqui com o prefixo da rodada, anote o motivo nesta tabela e retreine
(`python3 ferramentas/estilo.py treinar ...`).
