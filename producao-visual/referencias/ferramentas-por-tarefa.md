# Ferramentas por tarefa — 21/12/2026

Pedido do usuário:
> "Vamos usar todas essas ferramentas. identifique qual é a melhor e para qual tarefa. Não tenho conta em algumas delas, então, se precisar, vamos criar"

**Princípio:** não existe "a melhor" ferramenta no geral. Existe a melhor para uma tarefa, num estilo, com o equipamento
e o orçamento disponíveis (ver Estudo C, §5.12). Usar todas ao mesmo tempo não melhora o resultado: cada uma entra
quando a tarefa pede. Abaixo, para cada tarefa do nosso caminho (3D com sombreamento de desenho), a ferramenta
indicada, as alternativas e onde cada uma roda.

**Onde roda:**
- **aqui** = neste ambiente (Linux na nuvem, sem placa de vídeo, sem tela); eu opero.
- **no seu computador** = programa com janela (Windows ou macOS); você opera, ou eu opero se você conectar o computador à sessão.
- **web** = site; exige a sua conta e o seu login.

## Caminho escolhido: 3D com sombreamento de desenho (decisão de 21/12/2026)

| tarefa | indicada para este projeto | por quê | alternativas | onde roda | conta e custo |
|---|---|---|---|---|---|
| Cenário 3D: estádio, prédio, campo, câmera, luz | **Blender** | modela, anima câmera e renderiza com sombra recortada, contorno e névoa; **testado aqui** (`3d/teste_toon.png`) | Cinema 4D (Sketch & Toon); Unreal ou Unity (exigem placa de vídeo) | aqui | gratuito, sem conta |
| Sombreamento de desenho (2 tons, borda dura) | **Blender EEVEE** (nó Shader to RGB + rampa constante) | calibrado no teste: lado do sol × lado da sombra × sombra projetada | shaders de toon em Unreal/Unity | aqui | gratuito |
| Contorno dos personagens | **Blender Line Art** | linha gerada pela geometria, com cor e espessura controláveis (cuidado: espessura em metros) | casco invertido (inverted hull); contorno na pós-produção | aqui | gratuito |
| Corpo humano base com esqueleto | **MPFB** (MakeHuman para o Blender) | gera corpos por parâmetros (altura, massa, proporção) já com esqueleto; os recursos são de uso livre (CC0, a conferir) | modelos prontos da Quaternius (CC0); modelagem por artista; Character Creator (pago, Windows) | aqui (extensão do Blender) | gratuito |
| Esqueleto e pesos (rig) | **Rigify / esqueleto do MPFB** | já integrado ao Blender | Mixamo (rig automático) | aqui | gratuito |
| Movimento do corpo (caminhar, gestos) | **Captura de movimento da CMU** (arquivos BVH) | caminhadas e gestos reais, de uso livre; aplicados ao esqueleto | **Mixamo** (biblioteca grande e fácil); animação à mão no Blender (artista) | aqui | gratuito; Mixamo exige conta Adobe gratuita |
| Rosto e expressões | **chaves de forma (shape keys) no Blender** | expressões simples, controláveis por código | artista; captura facial | aqui | gratuito |
| Integração: sombra de contato, névoa, foco, cor final | **Blender** (compositor e passes) + `ferramentas/compor.py` | o teste já tem névoa pela distância e desfoque de câmera | After Effects; DaVinci Resolve Fusion | aqui | gratuito |
| Grafismos e desenho de giz animado | **Blender Grease Pencil** ou código (`animar.py`) | linhas que se desenham, no tempo certo | **After Effects** (o mais comum para isso) | aqui / no seu computador | AE pago (Adobe) |
| Montagem, cortes, chicotes, quadros de impacto | **FFmpeg + `animar.py`** (só montagem) | corte no quadro exato dos tempos medidos | DaVinci Resolve (gratuito), Premiere (pago) | aqui / no seu computador | — |

## Ferramentas 2D: quando entram

O caminho atual é 3D. Estas ficam para projetos com estilo 2D ou para elementos 2D dentro do 3D.

| ferramenta | para que é a melhor | onde roda | conta e custo (não conferido) |
|---|---|---|---|
| **Toon Boom Harmony** | animação 2D profissional de TV e cinema: quadro a quadro, bonecos articulados, deformadores, cenas com profundidade 2,5D | no seu computador | pago (assinatura) |
| **Moho** | bonecos 2D com ossos, mais barato e rápido de aprender | no seu computador | pago (compra) |
| **Adobe After Effects** (+ Duik) | grafismos, textos animados, composição, bonecos simples (Puppet) | no seu computador | pago (Adobe) |
| **Spine** | bonecos 2D para jogos e animação leve, exportados para tocar em tempo real | no seu computador | pago (compra) |
| **Live2D** | dar movimento a uma ilustração parada (rostos, VTuber) | no seu computador | tem versão gratuita limitada |
| **Rive** | animações interativas para app e web | web / no seu computador | tem plano gratuito |
| **OpenToonz / Krita** | quadro a quadro gratuito | no seu computador | gratuito |

## Contas: o que precisa agora

- **Agora: nenhuma.** O caminho 3D roda inteiro com ferramentas gratuitas, aqui.
- **Opcional: conta Adobe gratuita para o Mixamo**, se os movimentos da CMU não bastarem. Você entra no site,
  escolhe as animações e me manda os arquivos (FBX).
- **Pagas (Toon Boom, Moho, Spine, After Effects):** só se um projeto 2D pedir. Eu não crio contas no seu nome
  (exigem o seu e-mail, a aceitação dos termos e, às vezes, pagamento). Posso te guiar quando for a hora.

_Preços e licenças não foram conferidos nesta sessão; confira no site de cada uma antes de assinar._
