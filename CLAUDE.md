# Estudos — instruções do projeto

**Comece sempre por aqui:** leia `docs/PROXIMA_SESSAO.md` (estado atual) e
`docs/DECISOES.md` (o que o usuário decidiu, com data e as palavras dele)
antes de qualquer trabalho.

## Foco
Estudos sobre **desmontagem de vídeos**, **recriação deles** e
**arquivos sobre produção visual** (decisão de 21/12/2026).

## Estrutura
- `producao-visual/desmontagem/` — análises de vídeos existentes (cortes, planos,
  ritmo, cor, áudio, texto na tela), uma pasta por vídeo.
- `producao-visual/recriacao/` — tentativas de recriar o que foi desmontado
  (roteiro, storyboard, prompts, resultado, comparação com o original).
- `producao-visual/referencias/` — material de estudo: técnicas, glossário, guias.
- `docs/` — estado da sessão e registro de decisões.

## Regras
- Toda decisão do usuário vai para `docs/DECISOES.md` no mesmo dia, com data e as palavras dele.
- O que o usuário aprovar (estilo, formato, receitas, tom) vira referência fixa; não mudar sem pedido.
- Vídeos baixados e arquivos grandes (mp4, mov, wav, frames em massa) **não** vão para o git;
  guarde só as análises, notas e frames-chave escolhidos.
- Ao encerrar ou quando a sessão ficar grande: atualizar `docs/PROXIMA_SESSAO.md`, commit e push.

## Ferramentas disponíveis no ambiente (verificado em 21/12/2026)
`ffmpeg`, `ffprobe`, `yt-dlp`, `python3`.
