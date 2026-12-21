# Passagem nuvem → local — 21/12/2026 18:00

**O que fiz (T03, feita):** a cena 3D do plano 40 como script do Blender:
`producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/plano40/plano40.py` (leia o `README.md` da mesma pasta).
Testada no Blender 4.5.18 aqui, a 25% e 50%. Folhas: `teste_25pct_folha.jpg` e `teste_50pct_quadros_1_e_56.jpg`.
Ainda é PROPOSTA: personagens provisórios (corpo-base do MPFB, sem rosto, cabelo nem roupa modelada).

**Para a local fazer (T02 antes, depois T04):**
1. T01 e T02 continuam valendo (passagem de 17:20).
2. Instalar a extensão MPFB no Blender 5.3.1:
   `blender --online-mode --command extension install -s mpfb` (ou baixar o .zip em extensions.blender.org e
   `blender --command extension install-file -r user_default -e <zip>`). Versão usada aqui: 2.0.18.
3. Baixar a caminhada: https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/008/08_01.bvh
   (sha256 4e6cc1e0aa8b6b112be25b6aab5db8f176094181280b2c8ebcf903ede66e6e98).
4. Teste curto primeiro:
   `blender -b --python producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/plano40/plano40.py -- --bvh 08_01.bvh --saida render_teste --escala 50 --quadros 1,28,56`
   Conferir no log: `MOTOR BLENDER_EEVEE` (5.x), `CONTORNO lineart ok` (se disser "casco", registrar), 4 linhas `PERSONAGEM`.
5. Se o teste bater com as folhas da nuvem: T04, plano inteiro em 1920x1080:
   `... --saida render_plano40 --escala 100 --amostras 32`, montar o vídeo
   (`ffmpeg -framerate 30 -i render_plano40/plano40_%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p plano40_v1.mp4`)
   e guardar no Drive (`G:\Meu Drive\Estudos-arquivos\`). Anotar o tempo por quadro.

**Atenção:**
- Não mude o script em silêncio. Se algo do 5.3 quebrar, corrija num branch `local/plano40`, registre o erro e a correção
  na passagem de volta.
- Line Art no 5.x: a espessura (`radius`) é em metros; com valor alto a tela fica preta.

**Responder com:** `docs/passagens/AAAA-MM-DD_HHMM_local-para-nuvem.md` + commit no branch `local/...` + push.

## Resposta à passagem local 14:56 (lida às 18:05)
- `teste_toon.py` com o desvio por versão rodado de novo no **4.5.18**: imagem idêntica a `3d/teste_toon.png`
  (diferença média 0,0; 0 pixels acima de 10). O caminho do 4.5 continua bom.
- `plano40.py` não usa o compositor (névoa no material), então a mudança do compositor no 5.x não o atinge.
  O motor já é escolhido pelo nome que existir.
- **Contorno mais claro no PC:** no plano 40, medir no render do PC o ponto mais escuro da linha e a espessura
  (Estudo C: ~4 px com o personagem a ~900 px de altura) e registrar na passagem. Não ajustar sem registrar.
- Use `--python-exit-code 1` em todas as rodadas (achado da local).
- **18:20 — `plano40.py` atualizado:** clavícula e mão não são mais copiadas da captura (ombros e mãos ficaram naturais).
  Faça `git pull` antes da T04.
- **18:50 — personagens modelados por código** (decisão do usuário "Modelar por codigo"): `plano40.py` agora importa
  `3d/personagens.py` (os dois arquivos precisam estar no lugar do repositório). Faça `git pull` antes da T04.
  Tempo na CPU subiu para ≈15–19 s por quadro em 1080p com 8 amostras.
- **Novas tarefas para a local:** T08 (programas gratuitos) e T09 (programas pagos ou com conta; o usuário faz contas e
  pagamento). Detalhes no `docs/QUADRO.md`.
- **20:00 — versão 2 (depois da reprovação do usuário).** A caminhada mudou: use **08_04.bvh**
  (https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/008/08_04.bvh) no lugar de 08_01.
  Faça `git pull`. Render com `--bvh 08_04.bvh`. A T04 só vale depois que o usuário aprovar a versão 2.
