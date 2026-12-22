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

## Fontes e métodos — PROPOSTA (21/12/2026), aguardando aprovação do usuário
Pedido do usuário: "Eu preciso garantir que você use as melhores fontes de pesquisas e use os melhores métodos sempre, como garantir isso?"
1. **Fontes primárias primeiro:** normas (ex.: EBU R128, ITU-R BS.1770), documentação oficial das
   ferramentas, artigos acadêmicos, livros de referência da área. Blogs, vídeos e fóruns só como
   pista, nunca como base.
2. **Toda afirmação técnica cita a fonte.** O que veio de memória e não foi conferido é marcado assim.
   Links não abertos na sessão são marcados como "não conferido".
3. **Nenhum método é aceito sem calibração:** antes de usar um método ou ferramenta nova, testar contra
   respostas conhecidas (`ferramentas/teste_calibracao.py`). Mudou o código ou o ambiente: calibrar de novo.
4. **Registrar onde cada método falha** (seção "Limites conhecidos" de
   `producao-visual/referencias/camadas-de-analise.md`), com o que foi feito e o que falta.
5. **Detecção automática nunca é verdade final:** itens "semi" exigem conferência humana anotada na ficha.
6. Ao escolher entre métodos, dizer quais alternativas existem e por que uma foi escolhida.

## Padrão de identidade — PROPOSTA (21/12/2026), aguardando aprovação do usuário
- A identidade das produções está em `padrao/identidade.yaml` (versionado, ver `padrao/README.md`).
  **Ler antes de produzir qualquer coisa.** Só o usuário altera; cada mudança sobe a versão e entra em
  `padrao/CHANGELOG.md` e `docs/DECISOES.md`.
- **Portão de entrega:** nenhum vídeo é entregue sem `ferramentas/verificar_identidade.py` aprovado
  (código 0) e a conferência manual marcada. Recriações passam também por `ferramentas/comparar.py`.
- Ativos só de `padrao/ativos/`; prompts de IA registrados em `padrao/prompts/` (modelo, versão, seed, referências).

## Troca de sessão e integridade (regra do usuário, 21/12/2026)
Pedido: "Sempre que eu pedir para continuar o projeto em outra sessão, voce que vai abrir ela para mim. eu preciso garantir também a integridade do projeto. mesmo mudando de sessão eu preciso que as informaçoes fiquem salvas e que o projeto não perca qualidade com o tempo. Isso vale para a sessão local e na nuvem."
1. **Quem abre a sessão nova sou eu** (ferramenta create_session), quando o usuário pedir para continuar em outra sessão:
   - **nuvem:** no ambiente da nuvem deste projeto;
   - **local:** no ambiente ligado ao computador dele (PICHAUP-GJ8S4KT, pasta "Recriando-videos" ou a pasta que ele indicar).
2. **Antes de abrir:**
   - atualizar `docs/PROXIMA_SESSAO.md` (feito, onde parou, próximos passos, pendências, ambiente) e `docs/DECISOES.md`;
   - rodar `python3 ferramentas/checar_integridade.py --completo`; tem que dar OK;
   - commit e push;
   - só depois abrir a sessão.
3. **O pedido da sessão nova é curto e aponta para os arquivos:** "Leia CLAUDE.md, docs/PROXIMA_SESSAO.md e docs/DECISOES.md;
   rode python3 ferramentas/checar_integridade.py; continue de <ponto exato>". A sessão nova começa por essa checagem e
   não confia só no resumo.
4. **Qualidade com o tempo:**
   - calibrações rodam de novo a cada troca de sessão (`--completo`);
   - o padrão só muda com versão e aprovação;
   - a revisão de deriva (`ferramentas/revisar_deriva.py`) roda a cada ~4 entregas;
   - a Bíblia e o catálogo são gerados das partes e conferidos pela checagem.
5. **Duas sessões ao mesmo tempo (local e nuvem):** seguem `docs/prompt-duas-sessoes.md`. O repositório é a fonte única,
   há um quadro de tarefas e passagens por escrito, e cada sessão trabalha no seu branch.

## Regra fixa: avisar antes quando um caminho não chega ao nível pedido (usuário, 21/12/2026)
Palavras do usuário: "Nunca mais faça isso! SE VOCÊ SABE QUE ESTÁ ERRADA, PORQUE ESTÁ ME ENTREGANDO DESSE JEITO?"
1. Antes de começar um caminho, dizer por escrito o **teto de qualidade** dele em relação ao que o usuário pediu.
   Se eu já sei que não chega, digo isso **antes** e paro para ele decidir; não começo.
2. Nunca entregar como avanço algo que eu sei que está abaixo do pedido. Cada entrega é comparada com o **original e com o
   nível pedido**, nunca com a versão anterior.
3. Pesquisa só conta com fonte aberta e citada. O que vem de memória é marcado "de memória, não conferido".

## Regra fixa: entregar em arquivo (usuário, 22/12/2026)
Palavras do usuário: "mande em forma de arquivo sempre. Já falei que não quero texto solto".
Prompts, moldes, relatórios e qualquer texto para o usuário usar vão como arquivo enviado (SendUserFile), não colados no chat.
