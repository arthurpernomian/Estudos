# Plano 40 em 3D — cena por código (T03) — PROPOSTA, aguarda o usuário

_Sessão da nuvem, 21/12/2026._ Original: plano 40 do What If (51,70–53,57 s, 56 quadros a 30 qps): 4 atletas caminhando
para a câmera no estádio. Referência: `../../v5/plano40/referencia_plano40.png`; caminhada: Estudo C, `C04` e `C11`.

## O que o script faz (`plano40.py`)
| parte | como | base |
|---|---|---|
| sombra de 2 tons, borda dura | material: difuso → Shader to RGB → rampa constante (corte 0,45) → emissão | `3d/teste_toon.py` (calibrado) |
| névoa pela distância | dentro do material (distância à câmera), 0 até 4 m, 0,6 a 44 m | teste_toon; sem compositor |
| contorno só nos personagens | Line Art na coleção PERSONAGENS, 0,0096 m, cor #603a36; se falhar, casco invertido | Estudo C §9.3, §9.5 (linha avermelhada nos planos 37–48) |
| cenário sem contorno | gramado, linhas, muro, arquibancada, prédio de tijolos, árvores, traves de rúgbi, postes, torcida simples | Estudo C §9.4; referência |
| céu | degradê: amarelo no horizonte, cinza-azulado no alto | referência |
| corpos | MPFB 2.0.18 (corpo-base + esqueleto "game_engine"), macros por personagem | designs de `gerar_prompts.py` |
| figurino, cabelo, rosto | modelados por código em `../personagens.py`: cada peça é uma malha própria (blusa, short, calça, tênis, cinto, faixa, gola, cabelo, coque, barba, sobrancelhas, olhos), tirada de uma região do corpo e afastada da pele; herda o esqueleto | decisão do usuário "Modelar por codigo" (21/12) |
| caminhada | CMU sujeito 08, **tomada 04** (BVH, 120 qps): ~90 passos/min, 1,1 m/s, base 13 cm; escolhida por medida entre 41 caminhadas da CMU para chegar perto do original (~92 passos/min, base larga); 1 pose por quadro | medição de 21/12 (abaixo); Estudo C §9.2 |
| redirecionamento | cada osso aponta na direção do osso da captura; a bacia copia o giro; um pé sempre no chão | — |
| câmera | lente 50 mm, 1,15 m de altura, 6,5 m dos atletas, recua para os atletas crescerem ×1,2 na tela | estimado da referência e de C04 |
| foco | f/1,4 com foco nos atletas (fundo desfocado) | nitidez medida 1379 × 242 |

## Compatibilidade 4.5 × 5.3
- Motor: usa `BLENDER_EEVEE_NEXT` (4.x) ou `BLENDER_EEVEE` (5.x), o que existir.
- Não usa o compositor (a API mudou no 5.0): a névoa está nos materiais.
- Lê o BVH sozinho (não depende do importador do Blender).
- **Testado só no 4.5.18** (nuvem). No 5.3.1 falta testar: Line Art (se falhar, cai no casco invertido e avisa) e o MPFB.

## Teste na nuvem (Blender 4.5.18, CPU, sem placa de vídeo)
- 25% (480x270), 8 amostras: plano inteiro em 321 s (≈5,5 s por quadro). Folha: `teste_25pct_folha.jpg`.
- 50% (960x540): ≈8 s por quadro. Quadros 1 e 56: `teste_50pct_quadros_1_e_56.jpg`.
- Vídeo de prévia e `.blend` de teste ficaram fora do git (scratchpad da sessão).

## Achados no teste
- **Corrigido:** na conversão BVH da CMU, `Neck`, `LeftShoulder` e `LeftFingerBase` têm deslocamento zero em relação ao pai.
  A direção entre juntas no mesmo ponto é nula e dobrava o tronco para a frente. Agora: `Spine1→Neck1` e `Hand→HandIndex1`,
  e o script para com erro se aparecer direção nula.
- A caminhada 08_01 na escala dos corpos anda ≈3,7 m em 1,87 s (≈2 m/s, passo rápido). Para os atletas crescerem ×1,2,
  a câmera recua 2,6 m.

## Limites conhecidos (não esconder do usuário)
- **Personagens, 1ª versão modelada por código (21/12, 18:50; PROPOSTA):** roupa, cabelo, barba, olhos e sobrancelhas são peças
  reais com borda alisada (`teste_personagens_v1.jpg`). Ainda falta: cabelo curto parece touca (VELOZ) e o flat-top parece um
  gorro (COLOSSO); trança da barba do BRUTO e giz nas mãos; listras da jaqueta do VELOZ; detalhes do rosto (boca e nariz vêm
  só da forma do corpo). A aparência final é aprovação do usuário; nada aqui é "o ideal".
- Achados ao modelar: a "meia-calça" auxiliar do MPFB (`helper-tights`) cobre o corpo inteiro, braços incluídos; por isso
  as peças são filtradas pelo osso dominante. O Line Art desenhava linhas onde roupa e pele se cruzam (manchas): desligado.
  As mãos entravam na barriga (o ator da captura é mais estreito): cada personagem tem uma abertura mínima de braço (`abrir`).
- **Corrigido (21/12, 18:20):** ombros erguidos e mãos abertas para fora. Clavícula e mão agora ficam na pose de repouso do MPFB
  (`teste_ombros_maos_antes_depois.jpg`; a imagem da esquerda é anterior ao ajuste da câmera). O giro dos ossos e os dedos
  continuam sem vir da captura.
- A torcida é feita de cilindros e esferas: serve só como mancha desfocada.
- A linha de contorno é fina a 25%; conferir a espessura em 1080p (Estudo C: ~4 px com o personagem a ~900 px de altura).
- Medidas de câmera (distância, altura, lente, crescimento ×1,2) são estimativas; conferir lado a lado com o original (T05).

## Como rodar
```
blender -b --python plano40.py -- --bvh 08_01.bvh --saida render/ --escala 100 --amostras 32
```
Opções: `--quadros 1,28,56` (só esses), `--blend cena.blend` (salva a cena), `--contorno lineart|casco|nenhum`.
Requisitos: extensão MPFB (extensions.blender.org, `mpfb`, versão usada 2.0.18, sha256 c075b3e9…a2dad) e
`08_01.bvh` (github.com/una-dinosauria/cmu-mocap, `data/008/08_01.bvh`, sha256 4e6cc1e0…e6e98).
Licença da captura: o READMEFIRST da conversão diz que CMU e B. Hahne liberam o uso (lido em 21/12/2026).
Licença do MPFB e dos recursos do MakeHuman: CC0 segundo o projeto — **não conferido** nesta sessão.

## Versão 2 (21/12, ~20:00) — depois da reprovação do usuário
Pedido: "o jeito de caminhar dos personagens não está acelerado e não está natural. as roupas estão parecendo tinta no corpo.
cabelos simples que parecem um bloco único" (+ cabelos, rostos, detalhes, aproximar da referência).

| problema | causa achada | correção |
|---|---|---|
| andar rápido | a 08_01 anda a 1,7 m/s; o original dá ~92 passos/min (pé no ar nos quadros 4–12, 24–31, 43–50) | troca para 08_04 (medida: ~90 passos/min, 1,1 m/s) |
| pés cruzando | ator da captura estreito; corpos largos | `abrir_pernas` por personagem (base na largura do quadril) |
| cabeça olhando o chão | pescoço/cabeça copiados da captura | pescoço e cabeça na pose de repouso |
| roupa como tinta | tecido a 4–7 mm da pele, seguindo cada músculo | `folga` 14–22 mm, `alisar` 12 passadas, boca da perna larga, friso (debrum) nas bordas |
| cabelo em bloco | casca única | mechas modeladas (cones curvos), por estilo: curto para trás, reto aparado, coque com mechas enroladas; barba em mechas com trança |
| olhos e detalhes borrados | linha grossa (9,6 mm) também nos detalhes | detalhes só tapam a linha grossa e ganham contorno fino próprio (2,2 mm) |
| olhos pequenos e fechados | olho realista do MPFB | olhos de desenho por código: branco, íris, pupila, brilho, pálpebra marcada |

Ainda falta (visto nos retratos): sobrancelha da ALTA com triângulo; lábios grandes e escuros na ALTA; dobras de roupa
desenhadas; giz nas mãos do BRUTO; listras da jaqueta do VELOZ. **Revisão pelo GPT ainda não feita** (conta sem créditos).
Retrato para conferência: `--retrato NOME`. Enquadramento corrigido: câmera a 8 m (era 6,5). Imagens: `v2_lado_a_lado_quadro30.jpg`, `v2_retratos.jpg`, `medida_passos_original.jpg`.
