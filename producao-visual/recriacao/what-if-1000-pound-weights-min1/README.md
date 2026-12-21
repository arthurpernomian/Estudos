# Recriação — "What If You Wore 1,000-Pound Weights for 10 Years?" (1º minuto, 0:00–1:00)

_Iniciada em 21/12/2026. Original: arquivo do Google Drive do usuário (14:52, 1920x1080, 30 fps). O vídeo não vai para o git._

| arquivo | o que é |
|---|---|
| `prompts.md` | **v2**: método de 3 mensagens (analisar, gerar, autoavaliar), DNA do estilo, o que manter, mudar e nunca fazer; um bloco por plano |
| `imagens-geradas/avaliacao-v1.md` | medição das 3 imagens v1 do usuário: todas fora do estilo (fichas chapadas; estádio com contraste e detalhe demais) |
| `referencias-originais/` | quadro-chave de cada plano do original (1280 px), para anexar como guia de enquadramento |
| `imagens-geradas/` | onde salvar o que o ChatGPT gerar (`estilo.png`, `ficha_maru.png`, `ficha_elenco.png`, `plano_NN.png`) |
| `montagem.csv` | tempo exato de cada plano + nota de edição (movimento, transição): roteiro da montagem |
| `gerar_prompts.py` | gera `prompts.md` e `montagem.csv` a partir da desmontagem; ajustes de prompt se fazem aqui |

A desmontagem completa está em `producao-visual/desmontagem/what-if-1000-pound-weights-min1/`
(39 planos, média 1,54 s, -14,5 LUFS, transcrição).

**Princípio:** recriar a técnica com personagens, cenário e roteiro próprios. O mascote, a arte e o texto
pertencem ao canal original. Os quadros originais ficam aqui só como material de estudo.

**Decisão do usuário:** gerar as imagens no ChatGPT, sem gastar créditos dos serviços conectados.

## Próximos passos
1. Usuário gera as imagens (primeiro as 3 folhas, depois os planos).
2. Montar o vídeo com FFmpeg no tempo do `montagem.csv` (movimentos e transições da coluna *edição*).
3. Narração e trilha próprias (roteiro novo, a definir com o usuário).
4. `ferramentas/comparar.py` original × recriação.

## Pacote para o ChatGPT
O ChatGPT não acessa os arquivos do repositório. Por isso o usuário recebe `pacote-chatgpt.zip` (fora do git):
`referencias/plano_NN.jpg`, `prompts/<id>.txt` (1ª linha: o que anexar) e `LEIA-ME.txt`. Os prompts .txt
são extraídos dos blocos de código do `prompts.md`.
