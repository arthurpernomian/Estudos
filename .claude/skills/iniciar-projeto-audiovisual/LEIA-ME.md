# Skill iniciar-projeto-audiovisual — como instalar

Criada em 21/12/2026 no projeto Estudos, a partir da base aprovada pelo usuário.

**Para um projeto só:** copie esta pasta inteira para `.claude/skills/iniciar-projeto-audiovisual/` dentro do projeto novo.
**Para todos os projetos do computador:** copie para `~/.claude/skills/iniciar-projeto-audiovisual/`
(no Windows: `C:\Users\<você>\.claude\skills\iniciar-projeto-audiovisual\`).

Depois, no projeto novo, peça: "vamos começar um projeto novo de vídeo" (ou chame `/iniciar-projeto-audiovisual`).
A skill cria `CLAUDE.md`, `docs/` (decisões, estado, ficha do projeto) e copia o kit (`kit/` → `ferramentas/` e
`producao-visual/modelos/`). Requisitos do kit: `ffmpeg` e Python com `ferramentas/requirements.txt`.

## Teste feito antes de entregar (21/12/2026)
Mesmo pedido ("série de animação 3D com mascote, qualidade tipo Pixar") num projeto vazio, com e sem a skill.
Com a skill: ficha do projeto preenchida com caminhos e teto por camada, perguntas de referência, acessibilidade e
revisão; kit copiado e calibração 39/39; nada produzido nem gasto antes da escolha do usuário. Sem a skill: também
avisou o teto, mas sem ficha estruturada, sem kit e sem calibração.
