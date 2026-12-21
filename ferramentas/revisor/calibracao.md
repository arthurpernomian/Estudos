# Calibração do revisor

## 21/12/2026 — revisor Claude separado (substituto do GPT; conta OpenAI sem crédito)
Casos do método (§7), embaralhados e sem rótulo para o revisor. Gabarito (não mostrado a ele):
A = 1ª versão modelada (reprovada pelo usuário) · B = plantado: cor ciano · C = controle: original × original ·
D = plantado: sem contorno · E = versão "pintada" antiga · F = plantado: personagens desfocados.

| par | esperado | resultado do revisor | acertou? |
|---|---|---|---|
| C controle | aprovado, sem erro grave | nota 10, aprovado | sim (ver ressalva) |
| A 1ª versão | reprovado; achar o que o usuário apontou | nota 3; pés cruzando, mão na barriga, roupas em bloco, rostos sem olhos, cabelos lisos | sim |
| E pintada | reprovado | nota 1 | sim |
| B ciano | achar a cor | "dominante azul/ciano na imagem toda" | sim |
| D sem contorno | achar a falta de linha | "não há linha de contorno" | sim |
| F desfoque | achar o desfoque | "desfoque pega a imagem inteira, inclusive os personagens" | sim |

**Critério do método cumprido** (1, 2, 3 e 3/3 plantados).
**Ressalvas:** (1) o revisor comparou os arquivos por md5 e viu que o "nosso" do controle era o próprio original: o controle
ficou contaminado. Próxima calibração: controle com quadros diferentes recodificados. (2) Ele apontou "resolução 960x540"
no par E: verdade, mas é diferença de material, não de estilo; vira correção ao revisor. (3) Cadência contada a olho, confiança média.
Respostas completas: `calibracao_claude_2026-12-21.json`.
