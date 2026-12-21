# Passagem nuvem → local — 21/12/2026 17:20

**Contexto:** projeto Estudos (desmontagem e recriação de vídeo). Caminho escolhido: 3D no Blender com sombreamento de
desenho. A nuvem não tem placa de vídeo; o PC tem uma RTX 5060 Ti com 16 GB e o Blender 5.3.1.

**O que fiz:**
- Bíblia 1.1 (`producao-visual/referencias/biblia-producao-audiovisual-1.1.md`);
- skill `recriar-video-no-padrao`;
- teste do visual de desenho no Blender 4.5: `producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/teste_toon.py`
  (resultado de referência: `3d/teste_toon.png`, 35 s na CPU a 960x540).

**Para a local fazer agora:** T01 e T02 do `docs/QUADRO.md`.
- T01: clonar o repositório numa pasta "Estudos" ao lado de "Recriando-videos". Pedir ao usuário que adicione a pasta ao
  Remote Control do app.
- T02: rodar no PowerShell, dentro da pasta Estudos:
  `blender -b --python producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/teste_toon.py -- teste_toon_pc.png`.
  Anotar o tempo e se a imagem bate com `3d/teste_toon.png`.

**Atenção:**
- No Blender, a espessura da linha (Line Art radius) é em metros. Com 3, a tela inteira fica preta.
- O motor no 4.5 se chama `BLENDER_EEVEE_NEXT`; no 5.x pode ter mudado de nome. Se der erro, ajuste e registre.

**Como conferir:** a imagem do PC deve mostrar:
- sombra de 2 tons com borda dura;
- sombra projetada no chão;
- contorno escuro;
- névoa perto do horizonte.

**Responder com:** passagem `docs/passagens/AAAA-MM-DD_HHMM_local-para-nuvem.md` + commit num branch `local/setup` + push
(e mensagem para a sessão da nuvem, se a aprovação do app permitir).
