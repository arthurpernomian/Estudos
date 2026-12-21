# Etapa 7 de 9 · Medicao Catálogo e checklist

21/12/2026 · Revisão editorial aplicada. As linhas indicam a versão de entrada da etapa. O texto novo está nos arquivos indicados e, nos estudos, na Bíblia remontada.

Modelo 2 contém 94 IDs distintos, 5 automáticos, 30 semiautomáticos e 59 manuais. Testes: zero aceito, conferência omitida e ID duplicado detectados, ausência de faixa distinguida. Não se validou semanticamente uma obra real.

A = informação · B = método · C = viés de estilo · D = lacuna · E = inconsistência · F = fonte.

| # | Arquivo e seção | Trecho ou campo | Tipo | Gravidade | Problema | Fonte e consulta | Correção aplicada |
|---|---|---|---|---|---|---|---|
| 1 | checklist CTX.07|quantas vezes foi recomprimido|A|grave|Histórico não dedutível|FFprobe aberto|Limitar ao arquivo atual |
| 2 | checklist AUD.15|Mono/estéreo real|E|grave|Cópia em dois canais|extrair.py aberto|Verificar layout original |
| 3 | checklist AUD.13|faixa dinâmica (LRA)|A|média|Conceitos distintos|EBU aberta|LRA condicionado ao programa |
| 4 | checklist VIS.09|Exposição e contraste|B|grave|Cinza não mede exposição física|Código aberto|Indicador digital e revisão por região |
| 5 | camadas ENC.01|±80 ms|E|média|Tolerância dependente de FPS|Código aberto|Fórmula e controle no mesmo domínio |
| 6 | camadas ENC.02|jump cut proposital|A|grave|Intenção não medida|Código aberto|Separar fala e montagem |
| 7 | verificar_ficha L113|origem|E|grave|Campo automático dispensava revisão|Código aberto|Exigir registro nos semi e detectar duplicatas |
| 8 | anexo|como extrair|D|média|Faltava detalhe do modelo|Gerador aberto|Reconstruir catálogo e anexo pelo YAML |

## Fontes e limites

[FFprobe](https://ffmpeg.org/ffprobe.html) · [EBU S1](https://tech.ebu.ch/docs/r/r128s1.pdf) e código local. Nova seleção de sete campos é uma decisão editorial.

## Arquivos novos ou alterados nesta etapa

- `REVISOES/07-Medicao.md`
- `ferramentas/extrair.py`
- `ferramentas/verificar_ficha.py`
- `producao-visual/modelos/checklist.yaml`
- `producao-visual/modelos/gerar_anexo_biblia.py`
- `producao-visual/referencias/biblia-producao-audiovisual-1.1.md`
- `producao-visual/referencias/camadas-de-analise.md`
- `producao-visual/referencias/catalogo-de-itens.md`
- `producao-visual/referencias/estudos/anexo-medicao.md`
