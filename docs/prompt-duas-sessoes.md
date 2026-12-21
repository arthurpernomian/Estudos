# Prompt melhorado — duas sessões (local e nuvem) no mesmo projeto

_Versão reescrita do pedido do usuário, de 21/12/2026. RASCUNHO: revisar os campos entre [colchetes] antes de usar._

Pedido original:
> "Use duas sessões, uma local e uma na nuvem para esse projeto do estudo, cada uma com suas respectivas funções. Elas precisam conversar entre si, pois sao o mesmo projeto. cada uma vai desenvolver o que faz de melhor. Primeiro defina o tipo de tarefa que cada uma vai desenvolver. preciso que você seja específico e direcione corretamente. É o mesmo projeto, então elas tem que conversar entre si."

---

## O prompt

**Objetivo.** Dividir o projeto Estudos (repositório `arthurpernomian/Estudos`: desmontagem e recriação de vídeos, Bíblia de produção audiovisual 1.1, skill `recriar-video-no-padrao`) entre duas sessões do Claude Code:
- uma **LOCAL**, no meu computador;
- uma na **NUVEM**.

Cada uma faz o que o seu ambiente faz melhor, e as duas trabalham como um só projeto.

**Antes de qualquer trabalho:**
1. Confirme o ambiente de cada sessão e registre num arquivo:
   - sistema operacional e placa de vídeo;
   - programas instalados (Blender, After Effects, Toon Boom, Moho, DaVinci Resolve...);
   - contas logadas (Adobe/Mixamo...);
   - espaço em disco.

   No meu computador: [Windows/macOS], placa de vídeo [sim/não, qual], programas [lista].
2. Com base nisso, **defina a divisão de tarefas por TIPO de tarefa** (não por plano nem por arquivo) e me mostre antes de começar. Ponto de partida a ajustar:

| tipo de tarefa | sessão | por quê |
|---|---|---|
| Programas com janela: After Effects, Toon Boom, Moho, Spine, Live2D, DaVinci; ajustes que dependem de mexer na tela | LOCAL | só existem no meu computador |
| Contas e logins (Mixamo, Adobe, Drive), downloads que exigem login | LOCAL | o login é meu |
| Render pesado em 3D (Blender com placa de vídeo, se houver) | LOCAL, se houver placa de vídeo; senão NUVEM | a placa de vídeo acelera muito |
| Escutar e assistir: avaliação de som e de imagem, aprovação | LOCAL (comigo) | a aprovação é minha; a IA não escuta o áudio |
| Arquivos grandes: vídeos originais, renders finais | LOCAL (guardar) e Drive (trocar) | o git não guarda vídeo |
| Análise automática: extração, cortes, fichas visuais, transcrição, medições, comparações | NUVEM | ferramentas já instaladas e calibradas lá |
| Construção por código: cenas do Blender em script, composição, montagem com FFmpeg | NUVEM | roda sem tela, por horas, sem ocupar meu computador |
| Pesquisa e estudos (Bíblia, fontes, testes), documentação, skill | NUVEM | trabalho longo e paralelo (agentes) |
| Git: commits, push, revisão | as duas, cada uma no seu branch | evita conflito |

**Como elas conversam** (obrigatório, porque é o mesmo projeto):
1. **Uma fonte de verdade: o repositório.** Ao começar, as duas leem `CLAUDE.md`, `docs/PROXIMA_SESSAO.md` e `docs/DECISOES.md`.
2. **Quadro de tarefas compartilhado:** `docs/QUADRO.md`. Uma linha por tarefa: id, tipo, sessão responsável, estado (a fazer / fazendo / bloqueada / feita), arquivos de entrada e de saída, e quem a tarefa desbloqueia. Cada sessão só mexe nas próprias linhas e nas tarefas livres que assumir.
3. **Passagem de bastão:** quando uma sessão termina algo que a outra vai usar, ela:
   - faz commit e push;
   - escreve em `docs/passagens/AAAA-MM-DD_HHMM_<origem>-para-<destino>.md` o que fez, onde estão os arquivos (caminho no repositório ou no Drive), como conferir e o que a outra deve fazer agora;
   - avisa a outra por mensagem entre sessões, se estiver disponível.
4. **Arquivos grandes não vão para o git.** Ficam numa pasta do Drive [nome da pasta], citados na passagem com nome e tamanho.
5. **Branches separados:**
   - local: `local/<tema>`;
   - nuvem: o branch da sessão.

   Junção por pull request, depois da minha aprovação.
6. **Conflito ou dúvida de direção:** nenhuma das duas decide sozinha. Registra em `docs/QUADRO.md` como "bloqueada" e me pergunta.

**Regras do projeto, que valem para as duas:**
- a Bíblia 1.1 e a skill;
- personagens não são gerados como imagem;
- nenhum parâmetro fixado como "ideal";
- fontes primárias citadas;
- toda ferramenta calibrada antes de valer;
- a aprovação final é minha;
- toda decisão minha vai para `docs/DECISOES.md` no mesmo dia, com as minhas palavras.

**Primeira entrega** (antes de executar qualquer tarefa):
1. o registro do ambiente de cada sessão;
2. a tabela final de divisão por tipo de tarefa, com o motivo de cada linha;
3. `docs/QUADRO.md` criado, com as próximas tarefas do projeto (começando pelo plano 40 em 3D) já distribuídas;
4. o modelo de passagem de bastão;
5. um teste de comunicação: uma sessão deixa uma passagem e a outra confirma que leu.

Só depois da minha aprovação as duas começam.

---

## O que mudou em relação ao pedido original
- **Primeiro o ambiente, depois a divisão:** a divisão depende do que cada máquina tem (placa de vídeo, programas, contas), e isso precisa ser confirmado, não suposto.
- **Divisão por tipo de tarefa, com o motivo:** é o que você pediu ("defina o tipo de tarefa"), em forma de tabela que dá para conferir.
- **"Conversar entre si" virou mecanismo concreto:** repositório como fonte única, quadro de tarefas, passagem de bastão por arquivo e mensagem, branches separados e regra para conflito.
- **Arquivos grandes:** fica dito onde ficam (Drive), já que o git não guarda vídeo.
- **As regras do projeto valem para as duas,** para nenhuma sair do padrão.
- **A primeira entrega é o plano, não a execução,** com um teste de comunicação e a sua aprovação antes de começar.
