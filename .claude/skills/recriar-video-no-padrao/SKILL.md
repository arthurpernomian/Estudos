---
name: recriar-video-no-padrao
description: Desmontar um vídeo de referência e recriá-lo (ou produzir um vídeo novo) dentro de um padrão de identidade versionado — extração por plano com cortes conferidos, ficha visual (linha, sombra, tons), prompts de imagem a partir da estrutura do quadro, conferência de estilo, comparação com a referência-ouro, portão de entrega com aprovação humana e revisão de deriva. Use quando o pedido for desmontar, analisar, recriar ou produzir vídeo "no padrão", gerar prompts de imagem a partir de uma referência, ou conferir se um vídeo/imagem está na identidade.
---

# Recriar vídeo no padrão

Estado: PROPOSTA (21/12/2026), construída depois de o usuário reprovar a 1ª tentativa. Leia antes de tudo:
`docs/PROXIMA_SESSAO.md`, `docs/DECISOES.md`, `padrao/identidade.yaml`, `padrao/README.md` e
`producao-visual/referencias/diagnostico-recriacao-21-12.md` (o que deu errado e por quê).

## Regras que não se negociam
0. **Personagens NÃO são gerados como imagem** (decisão do usuário, 21/12/2026). No original eles são animados, não
   imagens soltas. Imagem gerada só para cenário e referência. Personagem = modelo desenhado ou montado uma vez
   (boneco 2D articulado ou 3D com sombreamento de desenho) e animado. Base de critérios:
   `producao-visual/referencias/biblia-producao-audiovisual-1.1.md` (estudos A e B do usuário + C, D, E, F + anexo de medição; edite as partes em `producao-visual/referencias/estudos/` e rode `montar_biblia.py`).
1. **Quem aprova é o usuário.** Nenhuma métrica substitui o olho dele. Métrica que discorda dele está errada:
   registre como limite e não a use como aprovação.
2. **Toda ferramenta é calibrada antes de valer:**
   - contra respostas conhecidas (`ferramentas/teste_calibracao.py`, `ferramentas/teste_verificar_imagem.py`);
   - contra o julgamento do usuário (positivos e anti-exemplos).
   Procure **vazamentos**: o modelo pode estar aprendendo conteúdo, nitidez ou compressão em vez de estilo.
   Teste com o mesmo conteúdo em outro estilo, e com a mesma imagem salva de outro jeito.
3. **Corte detectado não é corte conferido.** Confira os candidatos fracos a olho (quadro antes e depois) e grave
   em `cortes-conferidos.csv`. No 1º vídeo real, o limiar padrão perdeu 9 de 47 cortes.
4. **Estudo × autoral:**
   - **modo estudo:** edita o quadro original; o resultado contém a arte de terceiros e **não pode ser publicado**;
   - **modo autoral:** gera do zero, com personagens, cenário e texto próprios.
   Nunca imitar marca, rosto ou voz reais.
5. **Fontes primárias e citadas** (regra do `CLAUDE.md`). O que vem de memória é marcado como "não conferido".
6. **Sem gastar créditos** de serviços de geração sem pedir. O usuário gera as imagens no ChatGPT.
7. **O padrão tem versão.** Só muda com aprovação: subir a versão, registrar em `padrao/CHANGELOG.md` e em
   `docs/DECISOES.md` (com as palavras do usuário).

## Fluxo
| passo | o que fazer | ferramenta |
|---|---|---|
| 1. Obter o vídeo | o usuário fornece o arquivo (o YouTube bloqueia o download aqui); o vídeo não vai para o git | link direto do Drive (ver `docs/PROXIMA_SESSAO.md`) |
| 2. Extrair | metadados, cortes, quadros-chave, áudio, transcrição, correlações | `python3 ferramentas/extrair.py VIDEO SAIDA --idioma en` |
| 3. Conferir cortes | ver os candidatos fracos lado a lado (antes/depois), gravar `cortes-conferidos.csv` e extrair de novo com ele | `extrair.py ... --cortes-conferidos SAIDA/cortes-conferidos.csv` |
| 4. Ficha visual | linha (cor e espessura), tons, cor de sombra e de luz, recortes 1:1, desenho de linhas por plano; **o usuário confere as folhas** | `python3 ferramentas/ficha_visual.py VIDEO SAIDA/planos.csv SAIDA/fichas-visuais` |
| 5. Ficha de desmontagem | 94 itens, 7 camadas; só fecha com evidência e conferência | `python3 ferramentas/verificar_ficha.py SAIDA/ficha.yaml` |
| 6. Prompts de imagem | por plano: o que o plano mostra (assunto, ação, luz, clima) + as medidas da ficha visual; dois modos (estudo = editar o quadro com a seleção do ChatGPT; autoral = desenho de linhas + ficha de estilo); etapa 0 cria os personagens editando quadros originais | modelo: `producao-visual/recriacao/what-if-1000-pound-weights-min1/gerar_prompts_v4.py` |
| 7. Receber imagens | ordenar variantes pelo estilo e mostrar o quadrante que foge; **o usuário escolhe**; registrar em `padrao/prompts/registro.csv`; reprovadas viram anti-exemplos (`padrao/anti-exemplos/<rodada>__nome.jpg`) e o modelo é retreinado | `python3 ferramentas/estilo.py pontuar --modelo padrao/estilo-modelo.npz IMAGENS` |
| 6b. Camadas (v5) | 1) máscaras dos personagens pelo contorno fechado; 2) placa de fundo sem personagens (edição: remover); 3) cada personagem sozinho em fundo magenta, com o desenho da pose (recorte do mapa de linhas) e um recorte de estilo de OUTROS personagens do mesmo quadro; 4) composição integrada | `ferramentas/mascara_personagem.py`, `ferramentas/compor.py` (calibração em `v5/plano40/calibracao-composicao.md`) |
| 8. Montar | só cortes no tempo, transições, quadros de impacto e efeitos. **Não usar para "animar recortes"**: o usuário reprovou esse resultado | `python3 ferramentas/animar.py CENAS.yaml SAIDA.mp4` |
| 9. Comparar | contra o original ou a referência-ouro; vídeo lado a lado para o usuário | `python3 ferramentas/comparar.py ORIGINAL NOVO SAIDA` |
| 10. Portão | regras numéricas + estilo (informativo) + `aprovacao.yaml` preenchido pelo usuário | `python3 ferramentas/portao.py VIDEO SAIDA` |
| 11. Deriva | a cada ~4 entregas, ou por mês | `python3 ferramentas/revisar_deriva.py` |

## Regras de edição de imagem (aprendidas na etapa 0 da v4, 21/12/2026)
- **Um personagem por edição, com seleção pequena.** Na edição de 4 atletas de uma vez, o modelo redesenhou os corpos
  no estilo dele. No juiz, que é uma troca pequena, o estilo ficou.
- **Não anexar imagens em outro estilo como "referência de design".** A imagem passa o estilo junto. Descreva o design
  em palavras, ou use só referências que já estejam no estilo-alvo.
- **Ancorar o estilo no que ficou intacto na mesma imagem:** "draw them exactly like the untouched people in this
  image", com as regras de simplificação do original (rosto, anatomia, sombra).
- **Palavras de tamanho puxam anatomia:** "huge, muscular, enormous" geraram fisiculturistas detalhados. Use
  "grande, com formas simples, sem definição muscular".
- **Edição em cadeia:** cada passo edita o resultado do anterior, e os personagens originais restantes servem de âncora.
- **Desenho próprio não é recolorir o original:** o MARU editado no plano 4 ficou no estilo certo, mas é o mascote
  original recolorido. Serve no modo estudo; no autoral, o desenho tem que se afastar.

## Camadas (medido no original)
Personagens = aparência 2D com contorno e nítidos (provavelmente 3D com cel shading, Estudo C) (4–5x mais contorno, 4–58x mais nitidez que o fundo); cenário = 3D sem contorno,
com névoa e desfoque. Produzir em camadas: (1) placa de fundo sem personagens; (2) personagem a partir de um modelo de
personagem único, na pose do plano; (3) composição por código, ajustando o contraste de nitidez e contorno, a névoa e o
brilho de borda medidos no original. A composição só junta e integra as camadas: não anima recortes.

## Padrão de identidade (`padrao/`)
| item | arquivo |
|---|---|
| números (formato, cor, desenho, ritmo, som) | `identidade.yaml` |
| identidade sonora (volume, faixa de BPM, vinheta, voz) | `identidade.yaml` → `som` |
| conjunto fechado de efeitos sonoros | `som/efeitos.md` |
| guia de texto e tom | `texto-e-tom.md` |
| receitas de estrutura por tipo de vídeo | `receitas/` |
| referências-ouro | `referencias-ouro/` (quadros) e `referencias_ouro` no YAML (extração) |
| anti-exemplos | `anti-exemplos/` (com o motivo de cada um) |
| registro de prompts | `prompts/registro.csv` |
| entregas aprovadas | `entregas.csv` (escrito pelo portão; lido pela deriva) |
| modelo de estilo | `estilo-modelo.npz` (retreinar a cada nova referência-ouro ou anti-exemplo) |
| histórico | `CHANGELOG.md` |

## Limites conhecidos (não esconder do usuário)
- **`estilo.py` só ordena.** Quadros originais novos tiram de 0,34 a 1,00, então não serve como aprovação.
  Para virar aprovação, precisa de quadros de **outros vídeos do mesmo estilo** como referência-ouro.
- **`verificar_imagem.py` (médias globais) não acompanha o olho do usuário:** só serve para diagnóstico.
- **OCR** não lê texto em quadros ilustrados.
- **Efeitos sonoros e voz** precisam ser conferidos de ouvido: eu não escuto o áudio.
- **Sem placa de vídeo:** render e modelos rodam devagar na CPU.
- **Gerar só a partir de texto** não reproduz um estilo de estúdio. Sempre partir da estrutura do quadro
  (edição ou desenho de linhas) e das medidas da ficha visual.

## Ao terminar
Atualize `docs/PROXIMA_SESSAO.md`, registre as decisões, faça commit e push.
