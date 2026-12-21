# Ferramentas por tarefa — 21/12/2026

Pedido do usuário:
> "Vamos usar todas essas ferramentas. identifique qual é a melhor e para qual tarefa. Não tenho conta em algumas delas, então, se precisar, vamos criar"

**Princípio:** não existe "a melhor" ferramenta no geral. Existe a melhor para uma tarefa, num estilo, com o equipamento
e o orçamento disponíveis (ver Estudo C, §5.12). Usar todas ao mesmo tempo não melhora o resultado: cada uma entra
quando a tarefa pede. Abaixo, para cada tarefa do nosso caminho (3D com sombreamento de desenho), a ferramenta
indicada, as alternativas e onde cada uma roda.

**Onde roda:**
- **aqui** = ambiente da nuvem deste projeto (Linux, sem placa de vídeo, sem tela); eu opero. Em 21/12/2026: 4 CPUs, 15 GB de RAM, Blender 4.5.18 em `/opt/blender-4.5.18-linux-x64/`. O ambiente pode mudar entre sessões: confirme instalação e recursos antes de um trabalho longo.
- **no seu computador** = programa com janela (Windows ou macOS); você opera, ou eu opero se você conectar o computador à sessão.
- **web** = site; exige a sua conta e o seu login.

## Caminho escolhido: 3D com sombreamento de desenho (decisão de 21/12/2026)

| tarefa | indicada para este projeto | por quê | alternativas | onde roda | conta e custo |
|---|---|---|---|---|---|
| Cenário 3D: estádio, prédio, campo, câmera, luz | **Blender** | modela, anima câmera e renderiza com sombra recortada, contorno e névoa; **testado aqui** (`producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/teste_toon.png`, com o script `teste_toon.py` e a versão `teste_toon_pc.png` na mesma pasta) | Cinema 4D (Sketch & Toon); Unreal ou Unity (exigem placa de vídeo) | aqui | gratuito, sem conta |
| Sombreamento de desenho (2 tons, borda dura) | **Blender EEVEE** (nó Shader to RGB + rampa constante) | calibrado no teste de 21/12/2026 (mesma pasta do teste acima): lado do sol × lado da sombra × sombra projetada | shaders de toon em Unreal/Unity | aqui | gratuito |
| Contorno dos personagens | **Blender Line Art** | linha gerada pela geometria, com cor e espessura controláveis (cuidado: espessura em metros) | casco invertido (inverted hull); contorno na pós-produção | aqui | gratuito |
| Corpo humano base com esqueleto | **MPFB** (MakeHuman para o Blender) | gera corpos por parâmetros (altura, massa, proporção) com opções de esqueleto. Conferir licença de cada ativo | modelos prontos da Quaternius (CC0); modelagem por artista; Character Creator (pago, Windows) | aqui (extensão do Blender) | gratuito |
| Esqueleto e pesos (rig) | **Rigify / esqueleto do MPFB** | já integrado ao Blender | Mixamo (rig automático) | aqui | gratuito |
| Movimento do corpo (caminhar, gestos) | **Captura de movimento da CMU** (arquivos BVH) | caminhadas e gestos capturados, sujeitos à conferência de termos e formato; aplicados ao esqueleto | **Mixamo** (biblioteca grande e fácil); animação à mão no Blender (artista) | aqui | gratuito; Mixamo exige conta Adobe gratuita |
| Rosto e expressões | **chaves de forma (shape keys) no Blender** | expressões simples, controláveis por código | artista; captura facial | aqui | gratuito |
| Integração: sombra de contato, névoa, foco, cor final | **Blender** (compositor e passes) + `ferramentas/compor.py` | o teste já tem névoa pela distância e desfoque de câmera | After Effects; DaVinci Resolve Fusion | aqui | gratuito |
| Grafismos e desenho de giz animado | **Blender Grease Pencil** ou código (`animar.py`) | linhas que se desenham, no tempo certo | **After Effects** (o mais comum para isso) | aqui / no seu computador | AE pago (Adobe) |
| Montagem, cortes, chicotes, quadros de impacto | **FFmpeg + `animar.py`** (só montagem) | corte no quadro exato dos tempos medidos | DaVinci Resolve (gratuito), Premiere (pago) | aqui / no seu computador | — |

## Ferramentas 2D: quando entram

O caminho atual é 3D. Estas ficam para projetos com estilo 2D ou para elementos 2D dentro do 3D.

| ferramenta | para que é a melhor | onde roda | conta e custo (não conferido) |
|---|---|---|---|
| **Toon Boom Harmony** | animação 2D profissional de TV e cinema: quadro a quadro, bonecos articulados, deformadores, cenas com profundidade 2,5D | no seu computador | pago (assinatura) |
| **Moho** | bonecos 2D com ossos; costuma ser citado como mais barato e mais rápido de aprender que o Toon Boom (de memória, não conferido: compare preço e curva de aprendizado para a sua equipe) | no seu computador | pago (compra) |
| **Adobe After Effects** (+ Duik) | grafismos, textos animados, composição, bonecos simples (Puppet) | no seu computador | pago (Adobe) |
| **Spine** | bonecos 2D para jogos e animação leve, exportados para tocar em tempo real | no seu computador | pago (compra) |
| **Live2D** | dar movimento a uma ilustração parada (rostos, VTuber) | no seu computador | tem versão gratuita limitada |
| **Rive** | animações interativas para app e web | web / no seu computador | tem plano gratuito |
| **OpenToonz / Krita** | quadro a quadro gratuito | no seu computador | gratuito |

## Contas: o que precisa agora

- **Agora: nenhuma.** O caminho 3D usa ferramentas gratuitas que rodam aqui (Blender, FFmpeg, Python). Ressalva: só cenas de teste foram renderizadas; o projeto inteiro ainda não rodou de ponta a ponta. Antes de depender disso, renderize uma cena curta completa e confira importação, motor de render, dependências, licenças dos ativos e o arquivo final.
- **Opcional: conta Adobe gratuita para o Mixamo**, se os movimentos da CMU não bastarem. Você entra no site,
  escolhe as animações e me manda os arquivos (FBX).
- **Pagas (Toon Boom, Moho, Spine, After Effects):** só se um projeto 2D pedir. Eu não crio contas no seu nome
  (exigem o seu e-mail, a aceitação dos termos e, às vezes, pagamento). Posso te guiar quando for a hora.

_Preços e licenças não foram conferidos nesta sessão; confira no site de cada uma antes de assinar._

## Escolha por ensaio

_PROPOSTA de 21/12/2026, aguardando aprovação do usuário._

Para decidir entre dois caminhos (por exemplo, 3D no Blender contra 2D no Toon Boom), produza **o mesmo plano de teste** nos dois. Anote em cada um:

- quanto custou preparar (modelos, esqueletos, cenários);
- quanto tempo levou cada rodada de revisão;
- em que formatos dá para trocar arquivos com outros programas;
- quais ativos têm licença conferida;
- os defeitos e falhas que apareceram.

Simule também duas mudanças tardias, que é onde os caminhos mais diferem: corrigir uma pose depois de tudo pronto e mudar a luz. Numa série, o custo de preparação se divide pelos planos que de fato reaproveitam o mesmo material, então conte só esses.

As escolhas da tabela acima (estádio, personagens) valem para aquele projeto. Em outros tipos de produção, o teste compara coisas diferentes: numa entrevista, montagem e som; numa ilustração parada, controle do desenho e custo de revisão; numa cena de ação com câmera livre, 3D contra camadas 2D com profundidade (multiplano) contra filmagem real, olhando a paralaxe e o contato com o chão.
