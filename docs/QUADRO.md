# Quadro de tarefas compartilhado (nuvem × local)

Regras: `docs/prompt-duas-sessoes.md`. Cada sessão só mexe nas próprias linhas e nas tarefas livres que assumir.
Estados: a fazer · fazendo · bloqueada · feita. Passagens em `docs/passagens/`.

| id | tarefa | tipo | sessão | estado | entra | sai | desbloqueia |
|---|---|---|---|---|---|---|---|
| T01 | Ter o projeto Estudos no PC: clonar arthurpernomian/Estudos numa pasta própria, ao lado de "Recriando-videos", e o usuário adicionar a pasta ao Remote Control | preparação | LOCAL | fazendo (clone feito; falta o usuário adicionar a pasta ao Remote Control) | — | pasta Estudos no PC | T03 |
| T02 | Testar o Blender 5.3.1 do PC renderizando `producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/teste_toon.py` com a placa de vídeo (sem tela, `blender -b`); medir o tempo e comparar a imagem com `3d/teste_toon.png` | teste | LOCAL | feita (`passagens/2026-12-21_1456_local-para-nuvem.md`) | teste_toon.py | imagem + tempo na passagem | T04 |
| T03 | Escrever a cena 3D do plano 40 (estádio, prédio, 4 corpos MPFB, caminhada da CMU, câmera avançando, sombra de 2 tons, contorno, névoa, foco) como script do Blender compatível com 4.5 e 5.3 | construção por código | NUVEM | a fazer | Estudo C §9; v5/plano40 (caixas, referência) | script em `3d/plano40/` | T04 |
| T04 | Renderizar o plano 40 em 1920x1080 (58 quadros) na placa de vídeo e guardar o vídeo no Drive (G:) | render | LOCAL | bloqueada (T03) | script T03 | vídeo no Drive + passagem | T05 |
| T05 | Comparar o render com o original (`comparar.py` + vídeo lado a lado) e levar ao usuário | análise | NUVEM | bloqueada (T04) | vídeo T04 | relatório | aprovação do usuário |
| T06 | Aprovação dos estudos D, E e F (o C já foi revisado) | aprovação | USUÁRIO | a fazer | Bíblia 1.1 | decisões em DECISOES.md | — |
