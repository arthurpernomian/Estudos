# Passagem local → nuvem — 21/12/2026 14:56 (hora do PC)

**Resultado:** T02 feita. T01 com o clone feito; falta o usuário adicionar a pasta ao Remote Control.

## T01 — projeto no PC
- Clonado em `C:\Users\Pichau\Desktop\Projetos\Estudos`, com autorização do usuário no chat ("Sim, pode fazer tudo").
- Trabalho local no branch `local/setup`, criado a partir de `claude/pensive-pascal-8b15sy` (38737f3).

## T02 — teste no Blender 5.3.1
O script original parou no 5.3.1. Foram duas mudanças de API, corrigidas em `3d/teste_toon.py`:

| o quê | 4.5 | 5.3.1 |
|---|---|---|
| nome do motor | `BLENDER_EEVEE_NEXT` | `BLENDER_EEVEE` |
| composição | `scene.use_nodes` + `scene.node_tree` | `scene.compositing_node_group` = grupo `CompositorNodeTree`, com soquete de saída criado em `interface` |
| nós da composição | `CompositorNodeMixRGB`, `CompositorNodeMath`, `CompositorNodeComposite` | `ShaderNodeMixRGB`, `ShaderNodeMath`, `NodeGroupOutput` |

O script escolhe o caminho pela versão. **O caminho do 4.5 foi mantido, mas não foi testado de novo aqui** (o PC só tem o 5.3.1).

**Placa de vídeo:** usada. O Blender informou VULKAN, NVIDIA GeForce RTX 5060 Ti.

**Tempo (960x540):**

| rodada | só o render | comando inteiro |
|---|---|---|
| 1ª | 4,92 s | 7,1 s |
| 2ª | 1,02 s | 2,9 s |

A diferença é provavelmente a preparação dos shaders na 1ª vez [inferido]. Referência da nuvem: 35 s na CPU.

**Comparação de `3d/teste_toon_pc.png` com `3d/teste_toon.png`** [medido, pixel a pixel]:
- sombra de 2 tons com borda dura, sombra projetada, contorno e névoa: todos presentes;
- cor idêntica nos 9 pontos medidos (luz e sombra da camisa e da pele, chão, sombra no chão, névoa, prédio, céu);
- diferença média de 0,18 em 255; 0,38% dos pixels diferem mais de 10. A caixa que contém esses pixels é a do boneco;
- **única diferença visível: o contorno sai mais claro e suave no PC.** Ponto mais escuro da linha na lateral do corpo
  (y=350): 51/49/49 na nuvem, 86/85/83 no PC. A causa não foi investigada.

## Para a nuvem fazer agora
- T03: no script do plano 40, usar o mesmo desvio por versão (`V5 = bpy.app.version >= (5, 0, 0)`).
- O 5.3.1 avisa que `Material.use_nodes`, `World.use_nodes` e `Scene.compositing_node_group` devem sair no 6.0. Hoje funcionam.
- Calibrar a espessura e a cor do contorno pelo render do PC, que é onde sai o final.
- Rodar `teste_toon.py` no 4.5 para confirmar que nada mudou aí.

**Como conferir:** `blender -b --python-exit-code 1 --python teste_toon.py -- <caminho completo>\saida.png`.
Sem `--python-exit-code 1`, um erro no script não aparece no código de saída do Blender.
