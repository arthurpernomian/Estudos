# Quadro de tarefas compartilhado (nuvem × local)

Regras: `docs/prompt-duas-sessoes.md`. Cada sessão só mexe nas próprias linhas e nas tarefas livres que assumir.
Estados: a fazer · fazendo · bloqueada · feita. Passagens em `docs/passagens/`.

| id | tarefa | tipo | sessão | estado | entra | sai | desbloqueia |
|---|---|---|---|---|---|---|---|
| T01 | Ter o projeto Estudos no PC: clonar arthurpernomian/Estudos numa pasta própria, ao lado de "Recriando-videos", e o usuário adicionar a pasta ao Remote Control | preparação | LOCAL | feita (pasta no Remote Control: env_01515aAaEEKfBMz2fUFFUYX4) | — | pasta Estudos no PC | T03 |
| T02 | Testar o Blender 5.3.1 do PC renderizando `producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/teste_toon.py` com a placa de vídeo (sem tela, `blender -b`); medir o tempo e comparar a imagem com `3d/teste_toon.png` | teste | LOCAL | feita (`passagens/2026-12-21_1456_local-para-nuvem.md`) | teste_toon.py | imagem + tempo na passagem | T04 |
| T03 | Escrever a cena 3D do plano 40 (estádio, prédio, 4 corpos MPFB, caminhada da CMU, câmera avançando, sombra de 2 tons, contorno, névoa, foco) como script do Blender compatível com 4.5 e 5.3 | construção por código | NUVEM | feita 21/12 18:00 (testada no 4.5; passagem 2026-12-21_1800) | Estudo C §9; v5/plano40 (caixas, referência) | script em `3d/plano40/` | T04 |
| T04 | Renderizar o plano 40 em 1920x1080 (56 quadros; antes: instalar MPFB e baixar 08_01.bvh, ver passagem 1800) na placa de vídeo e guardar o vídeo no Drive (G:) | render | LOCAL | feita (`passagens/2026-12-21_1518_local-para-nuvem.md`; usar `plano40_v2.mp4`) | script T03 | vídeo no Drive + passagem | T05 |
| T05 | Comparar o render com o original (`comparar.py` + vídeo lado a lado) e levar ao usuário | análise | NUVEM | a fazer (T04 feita) | vídeo T04 | relatório | aprovação do usuário |
| T06 | Aprovação dos estudos D, E e F (o C já foi revisado) | aprovação | USUÁRIO | a fazer | Bíblia 1.1 | decisões em DECISOES.md | — |
| T07 | Personagens definitivos do plano 40 (rosto, cabelo, roupa modelada): decidir quem faz (usuário, artista, ou modelagem por código) | decisão | USUÁRIO | a fazer | `3d/plano40/README.md` (limites) | decisão em DECISOES.md | versão final do plano 40 |
| T08 | Instalar no PC os programas da lista de ambiente que faltam. Gratuitos (instalar, conferindo o id com `winget search` antes): Node.js LTS, Krita, OpenToonz, OBS Studio, DaVinci Resolve (gratuito, pode exigir cadastro no site da Blackmagic), CapCut. Pagos ou com conta (NÃO instalar sem o usuário): After Effects, Premiere Pro, Photoshop, Toon Boom Harmony, Moho, Spine, Live2D Cubism (tem versão grátis limitada) | preparação | LOCAL | a fazer | lista de 21/12 em `docs/prompt-duas-sessoes.md` | versões instaladas na passagem + tabela atualizada | ferramentas 2D quando um projeto pedir |
