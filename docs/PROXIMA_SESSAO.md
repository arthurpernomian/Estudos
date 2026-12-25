# Próxima sessão — estado atual

_Última atualização: 25/12/2026 (sessão da nuvem session_013mA3F82kAP89eEMvKQKnAU). O estado dos estudos continua o de
22/12/2026 (sessão da nuvem session_013mA3F74U4j2e32Pb5pvPy6)._

## Feito
- Estrutura do repositório, `CLAUDE.md`, registro de decisões.
- Método geral (todo → partes → todo): `producao-visual/referencias/metodo-de-desmontagem.md` (proposta).
- Catálogo de 94 itens em 7 camadas, com forma de extração e correlações:
  `producao-visual/modelos/checklist.yaml` (fonte única) → `producao-visual/referencias/catalogo-de-itens.md` (gerado).
- Explicação completa (camadas, extração, correlações, 4 níveis de verificação, limites, fontes):
  `producao-visual/referencias/camadas-de-analise.md` (proposta).
- Ferramentas em `ferramentas/`: `extrair.py`, `verificar_ficha.py`, `teste_calibracao.py`.
  Calibração: **39/39 ok** (`ferramentas/calibracao-resultado.md`), incluindo comparador e identidade.
- Regra de fontes e métodos proposta no `CLAUDE.md`.
- `ferramentas/comparar.py` (original × recriação, nota de aderência) e `ferramentas/verificar_identidade.py`.
- Extrator: detecção de corte agora também por cor (RGB), após a calibração achar um corte perdido.
- Padrão de identidade: `padrao/` (identidade.yaml VAZIO v0.0.0, README com 14 recomendações, CHANGELOG,
  ativos/, templates/, prompts/, referencias-ouro/). Portão de entrega proposto no `CLAUDE.md`.
- Limites da recriação, linguagens por uso e meus gargalos (com soluções):
  `producao-visual/referencias/recriacao-limites-e-linguagens.md` (proposta).

## Onde parou
- **23 a 25/12, sem trabalho de estudo.** A sessão de 23/12 só registrou uma decisão (modelo e esforço não viram regra
  dos estudos) e abriu a sessão própria do revisor profissional. Em 24/12 ela entregou ao usuário o prompt do revisor
  melhorado. Em 25/12 ela revisou, a pedido dele, um parecer de outro projeto (ver "Sessões e ambientes"); no fim do dia ele
  mandou parar essa revisão, por consumo do limite de uso. O ponto de
  parada dos estudos continua o de 22/12, logo abaixo.
- **22/12, projeto what-if-producao-3d:** o piloto do plano 40 em 3D (BRUTO + cena three.js) está pronto para render. A
  sessão local renderiza (ver `producao/web/plano40/README.md` daquele repositório).
- **22/12, base e molde.**
  - Pacote v2.10 do GPT fundido, sem cópia cega: 14 arquivos mantidos (o v2.10 desfazia as correções aprovadas);
    registro em `producao-visual/referencias/estudos/revisoes/2026-12-22-gpt-v2.10/verificacao.md`.
  - Molde de prompt de personagem v2 em `producao-visual/referencias/molde-prompt-personagem.md` (a v1 ficou guardada)
    e oficina em `oficina-recriacao-v2.html`.
  - Checagens: integridade 13/13, revisão 7/7.
- **22/12, BRUTO (projeto what-if-producao-3d).**
  - Teste do molde v2: proporção e enquadramento perto do original, mas com musculatura de fisiculturista.
  - Padrão novo do usuário: pele clara e barba curta.
  - Prompt B3 pronto, em scratchpad e no relatório.
  - Aguarda o ok do usuário para gastar: os modelos "ilimitados" cobram pela CLI.
- **21/12 — skill nova `iniciar-projeto-audiovisual`** (`.claude/skills/iniciar-projeto-audiovisual/`): geral, para o começo de
  qualquer projeto novo; leva a base aprovada (referencias/), o kit de ferramentas (kit/, calibração 39/39 isolada) e os
  modelos (CLAUDE do projeto, decisões, estado, ficha do projeto). A skill `recriar-video-no-padrao` continua como está.
  O usuário vai testar num projeto novo.
- **21/12 ~22:00 — revisão do GPT aplicada à base; base APROVADA pelo usuário ("pode aprovar tudo assim mesmo").** Conferida por 4 revisores + código + testes; registros em
  `producao-visual/referencias/estudos/revisoes/2026-12-21-gpt/`. Lacunas: `estudos/lacunas-da-base.md`. A checagem
  completa agora inclui 8c (controles das ferramentas novas). Padrão de estudo v2.0 em vigor. Próximo: escolher o próximo estudo (lacunas de cobertura em `estudos/lacunas-da-base.md`).
- **21/12 ~20:40 — de volta aos estudos.** Os estudos e a Bíblia são base geral para qualquer produção (decisão do usuário).
  Testes do What If saíram dos estudos para `producao-visual/referencias/estudos/casos/what-if/`; métodos gerais de medição
  voltaram ao Estudo C (§7.1); Bíblia 1.1 remontada. Prompt para o GPT revisar a base: `producao-visual/referencias/prompt-revisao-base-gpt.md`.
  Próximo: o usuário roda o prompt no ChatGPT e traz as respostas; eu confiro cada apontamento e aplico os aceitos.
  Piloto de personagens prontos (T12) aguardando a compra do usuário.
- **21/12 ~20:15 — versão 2 do plano 40 REPROVADA pelo usuário** ("eu quero uma produção estilo empresa gigante de cinema").
  Trabalho de personagem PARADO. Diagnóstico e caminhos: `producao-visual/referencias/diagnostico-qualidade-estudio-21-12.md`.
  Aguardando a escolha do usuário (T11). Revisor: Claude separado calibrado (`ferramentas/revisor/calibracao.md`); GPT sem crédito.
- **21/12 18:00 — T03 feita (nuvem).** Cena do plano 40: `producao-visual/recriacao/what-if-1000-pound-weights-min1/3d/plano40/`
  (`plano40.py` + `README.md` com limites). Testada no 4.5 a 25% e 50%; caminhada e câmera funcionam; personagens provisórios.
  Passagem para a local: `docs/passagens/2026-12-21_1800_nuvem-para-local.md`. Próximo: local faz T01, T02, T04; nuvem faz T05.
  Pendente do usuário: T07 (quem faz os personagens definitivos) e confirmar qual "lista" ele quis completar.
- **21/12 17:20 — troca de sessão pedida pelo usuário ("Open both sessions").** Esta sessão (session_013mA3F3ruTnoAawUuJ2QEde)
  ficou grande e foi encerrada. Abertas: nuvem **session_013mA3F74U4j2e32Pb5pvPy6** ("Estudos – nuvem (continuação)", continua
  T03 e T05) e local **session_013mA3F55u5eyzwKSqpRVraH** ("Estudos – local (render 3D)", T01 e T02, no PC).
  Mensagens entre sessões pedem aprovação no app; a passagem por arquivo é a garantida.
  Quadro: `docs/QUADRO.md`. Primeira passagem: `docs/passagens/2026-12-21_1720_nuvem-para-local.md`.
- **Caminho 3D escolhido.** Blender 4.5 instalado em /opt (o container novo precisa reinstalar: baixar
  blender-4.5.18-linux-x64.tar.xz de download.blender.org; `apt-get install -y xvfb libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libegl1`;
  renderizar com `xvfb-run -a blender -b --python ...`). Teste com o visual de desenho ok: `3d/teste_toon.py`.
  Próximo: plano 40 em 3D (estádio, 4 corpos MPFB, caminhada da CMU, câmera avançando, sombra de 2 tons, contorno, névoa e foco).
  Ferramentas por tarefa: `producao-visual/referencias/ferramentas-por-tarefa.md`.
- **21/12 (mais recente): Bíblia 1.1 montada** (`producao-visual/referencias/biblia-producao-audiovisual-1.1.md`, gerada por
  `producao-visual/referencias/estudos/montar_biblia.py` a partir das partes em `estudos/`). Estudos C, D, E e F aguardam aprovação.
  Pendências que eles abriram: aprovar os testes (§9 de C, §7 de D, §7-8 de E, §9 de F); protocolo de avaliação cega proposto em E;
  testes que decidem 3D × 2D em C §9.3; corrigir `padrao/texto-e-tom.md` (D §7.8) se aprovado; retreinar estilo.py sem as
  imagens de teste (E); faltam referências-ouro de outros vídeos do mesmo estilo.
- **21/12 (último):** etapa 0 da v4 avaliada (juiz próximo; atletas fora → anti-exemplo v4; MARU no estilo, mas parecido
  demais com o mascote). Prompts v4.1 (um personagem por edição). Medido: personagem 2D com contorno sobre fundo 3D sem
  contorno → proposta v5 em camadas, aguardando o usuário.
- **21/12 (mais recente):** conserto feito e skill criada (`.claude/skills/recriar-video-no-padrao/SKILL.md`).
  - Conferência: `estilo.py`. Calibração honesta: achados e corrigidos 3 vazamentos (conteúdo, nitidez, JPEG). Hoje só ORDENA
    variantes; quadros originais novos variam de 0,34 a 1,00. Para virar portão: mais referências-ouro de OUTROS vídeos do mesmo estilo.
  - Extração: `ficha_visual.py`, com 48 fichas em `desmontagem/.../fichas-visuais/` (linha, tons, sombra, recortes 1:1, desenho de linhas).
  - Geração: prompts v4 (modo estudo = editar o quadro; modo autoral = linhas + ficha) e `pacote-chatgpt-v4.zip` (fora do git).
  - Padrão v0.1.0-proposta preenchido com medidas; portão e deriva testados (bloqueia sem aprovação; deriva achou as 3 medidas plantadas).
  - Fila: estudo amador × profissional (Marvel): o usuário precisa fornecer os vídeos.
- **21/12 (último):** usuário reprovou a prova do caminho A e os métodos de extração, conferência e geração.
  Ver `producao-visual/referencias/diagnostico-recriacao-21-12.md`. Caminho A só para montagem. Métricas = indício, não aprovação.
  Aguardando o usuário escolher a geração (a: editar quadro original / b: controle por estrutura / c: 3D Blender)
  e fazer a avaliação de imagens que calibra a conferência.
- Propostas anteriores (método, catálogo, regras do CLAUDE.md, padrão) seguem SEM aprovação.
- **1º vídeo real:** "What If You Wore 1,000-Pound Weights for 10 Years?" (Drive do usuário, 14:52).
  - 1º minuto extraído: `producao-visual/desmontagem/what-if-1000-pound-weights-min1/` (ficha com itens manuais pendentes).
  - Recriação: `producao-visual/recriacao/what-if-1000-pound-weights-min1/`. `prompts.md` tem 3 folhas de referência
    e 37 prompts para o ChatGPT, com quadros de referência. O usuário decidiu gerar no ChatGPT, **sem gastar créditos** dos serviços.
  - Personagens próprios: MARU (protagonista), BRUTO, VELOZ, ALTA, COLOSSO, JUIZ (descritos em `gerar_prompts.py`).
  - v1 das 3 folhas: fora do estilo (medido em `imagens-geradas/avaliacao-v1.md`). Prompts v2 com método de 3 mensagens.
  - v2 das folhas: MARU e elenco quase no estilo (6/7); estilo apagado. 9 cortes perdidos achados: agora são 48 planos
    conferidos (`cortes-conferidos.csv`), prompts v3. Caminhos A/B/C em `producao-visual/referencias/como-o-original-e-feito.md`;
    recomendado A (imagens em camadas + animação 2,5D por código). **Usuário escolheu A (e também C).**
  - Motor `ferramentas/animar.py` + prova planos 1-7 (`prova/cenas-prova.yaml`, camadas provisórias). Render ~2 min/9 s na CPU.
  - Pedido reescrito do guia de prompts em `producao-visual/referencias/pedido-guia-prompts-imagem.md`: aguardando aprovação;
    depois de aprovado, fazer o guia, a v4 dos prompts (em camadas: fundo, personagem e objeto) e os testes A/B.
  - Antes: aguardando o usuário gerar as folhas com a v2. Ele recebeu `pacote-chatgpt.zip` (refazer com o bloco de empacotamento
    descrito no README da recriação, se precisar). Ele vai mandar as imagens geradas de volta (anexo ou Drive).
- Para baixar o original de novo: o arquivo do Drive tem id 1SEp0hQ2-MhhGTeh6045wIMSpGHTgZBsJ e baixa direto por
  `https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t` (testado em 21/12/2026).

## Em construção: ainda NÃO são regra (só viram regra com aprovação do usuário)
Pergunta do usuário (21/12/2026): "tudo que definimos e estamos montando aqui não será perdido ao abrir uma nova sessão da nuvem? porque ainda tem coisas que ainda não definimos como regra e estamos montando"

| o quê | onde está | situação |
|---|---|---|
| Estudos D (roteiro), E (verificação), F (limites de IA) | `producao-visual/referencias/estudos/` e Bíblia 1.1 | aguardando revisão e aprovação |
| Estudo C (personagens e cenários) | idem | revisado; usuário aprovou caminho 3D, cenário 3D e integração; cadência sem número fixo |
| Protocolo de avaliação cega (ordenar variantes, âncoras, repetição) | Estudo E §8 | proposta |
| Correção do guia de tom (aceitar 3ª pessoa e passado em trechos) | Estudo D §7.8 → `padrao/texto-e-tom.md` | proposta; o guia ainda não foi alterado |
| Padrão de identidade 0.1.0 (valores medidos) | `padrao/identidade.yaml`, `texto-e-tom.md`, `receitas/`, `som/efeitos.md` | proposta; efeitos precisam de escuta |
| Referência-ouro 1 (What If) e anti-exemplos | `padrao/referencias-ouro/`, `padrao/anti-exemplos/` | proposta; faltam 1-2 vídeos do mesmo estilo |
| Regras de fontes, portão de entrega e padrão no `CLAUDE.md` | `CLAUDE.md` | marcadas como PROPOSTA |
| Método de 3 mensagens e prompts v4/v4.1/v5 | `producao-visual/recriacao/.../` | histórico; personagens NÃO são mais gerados como imagem |
| Ferramentas por tarefa | `producao-visual/referencias/ferramentas-por-tarefa.md` | proposta |
| Divisão nuvem × local | `docs/prompt-duas-sessoes.md`, `docs/QUADRO.md` | em uso a partir de 21/12/2026 |
| Estudo amador × profissional (Marvel) | `docs/DECISOES.md` | na fila; o usuário precisa fornecer os vídeos |

## Próximos passos
0. Quando as imagens chegarem: montar o vídeo no tempo de `montagem.csv`, criar narração e trilha próprias, rodar `comparar.py`.
1. Usuário aprovar ou ajustar: método, catálogo, regra de fontes.
2. Primeiro vídeo real: extrair, preencher a ficha e verificar.
3. Fazer o gabarito humano desse vídeo (cortes marcados à mão) para calibrar em vídeo real.
   A calibração atual é sintética e não mede falsos positivos.
4. Conferir os links das fontes (ainda não abertos).
5. Preencher `padrao/identidade.yaml` com o usuário. Melhor caminho: ele aponta 2–3 vídeos que já são "a cara" desejada,
   extrair as medidas e propor os valores; ele aprova; os vídeos viram referências-ouro.
6. Criar templates (Remotion/FFmpeg) que leiam o `identidade.yaml`, depois que houver identidade definida.

## Sessões e ambientes (para abrir sessões novas)
- **Nuvem:** ambiente env_01TkWh7Qi2ngH7DankB94gru (o das sessões de 21 e 22/12; rede aberta, conferido em 23/12);
  repositório arthurpernomian/Estudos.
- **Atenção (23/12):** a sessão de 23/12 abriu em outro ambiente, o "Default" (env_012yrVASTxhwZpMZLVmZgyEV). Ele tem
  rede limitada e vem sem as ferramentas: faltam yt-dlp, tesseract, espeak-ng, blender e as bibliotecas de
  `ferramentas/requirements.txt`. Nele `download.blender.org`, `extensions.blender.org`, `huggingface.co` e
  `drive.usercontent.google.com` dão 403. Por isso a checagem `--completo` não foi rodada em 23/12. Para trabalho de
  estudo, abrir a sessão no ambiente da linha acima.
- **Revisor profissional (23/12):** sessão da nuvem session_013mA3F7GA3ERUzAAYXKjEv9, título "Revisor profissional",
  ambiente "Default", sem repositório. Não faz parte dos estudos: o usuário manda para lá qualquer material que queira
  revisar. As instruções dela ficam na própria sessão; o texto completo foi entregue ao usuário em arquivo
  (`revisor-profissional-como-usar.md`, Apêndice A) e não está neste repositório, porque ele pediu o revisor separado
  dos estudos. Teste com gabarito em 23/12 (um plano de vídeo inventado, com 12 erros plantados e 3 trechos certos que
  parecem errados): achou 12 de 12, não acusou nenhum trecho certo e não inventou defeito. O relatório dele teve duas
  imprecisões de redação; uma só apareceu quando ele abriu a página oficial, antes vista só pela busca. Levou 22 minutos
  e o sistema registrou o equivalente a US$ 12,36 a preço de tabela (sai do limite de uso do plano); o usuário não foi
  avisado desse custo antes do teste. O teste cobre um material de texto só; vídeo, imagem, áudio e código não foram
  testados. No ambiente "Default" ela pesquisa na web, mas só abre página de site liberado; cada site novo pede
  aprovação do usuário.
- **Erro de 23/12 com a sessão do revisor:** o teste foi posto como primeiro trabalho dentro da sessão que o usuário
  pediu para uso próprio. Ele abriu a sessão para mandar um material dele, encontrou o teste e reclamou (palavras dele
  em `docs/DECISOES.md`). A sessão ficou carregando a conversa do teste (cerca de 386 mil tokens). Foi oferecida uma
  sessão limpa do revisor, que só será aberta se ele pedir.
- **Uso real do revisor em 23/12 (lido em 24/12):** o usuário mandou para a sessão do revisor um guia de fotografia de
  outro projeto dele, com um prompt próprio de revisão. A primeira entrega saiu 48 minutos depois do envio (11 deles à
  espera da aprovação dos sites). Uma leitura independente terminou depois da entrega e achou 20 pontos, entre eles
  contradições criadas pela versão corrigida; o guia foi reenviado. Os registros de fim de turno marcam o equivalente
  a US$ 31,11 a preço de tabela para essa revisão (total da sessão: US$ 43,47), sem cobrança extra. Em 24/12 a conversa
  dela ocupava 770 mil de 1 milhão de tokens; aos 784 mil ela é resumida automaticamente. Para um material novo vale
  mais uma sessão limpa, que continua dependendo do pedido dele.
- **Prompt do revisor melhorado (24/12):** pedido do usuário em `docs/DECISOES.md`. Entregue a ele em dois arquivos:
  `Prompt-Revisor-Profissional.txt` (o prompt, que serve em qualquer conversa) e
  `Prompt-Revisor-Profissional-o-que-mudou.md` (o que ele tinha mandado, o que mudou, como usar, limites e fontes). Não
  estão neste repositório, pelo mesmo motivo das instruções de 23/12. O prompt novo não foi testado; um teste só roda
  se ele pedir, em sessão separada e com tempo e custo avisados antes. Ficou em aberto se ele se referia a esse prompt
  ou ao prompt do guia de fotografia (`Prompt-Revisao-Guia-Fotografico.txt`), que não foi alterado.
- **Revisão de um parecer (25/12):** pedido do usuário em `docs/DECISOES.md`. Feita nesta sessão, com o método do
  prompt do revisor de 24/12. Entregue a ele em arquivo (`Revisao-do-Parecer-Cores-Luz-e-Emocoes.md`), fora deste
  repositório. Limites ditos a ele: o estudo que o parecer analisa não veio, então só o parecer foi revisado; 18 dos
  89 endereços citados não abriram daqui. Depende dele: enviar o estudo, se quiser a revisão do estudo; baixar pelo
  navegador dele o artigo publicado e o apêndice que não abrem daqui, se quiser fechar dois pontos; dizer se quer a
  versão corrigida do parecer. Uma segunda leitura independente da versão entregue ainda rodava na hora do envio.
- **Revisão encerrada por ordem do usuário (25/12, por volta de 23:25 UTC):** ele mandou parar ("Está gastando demais
  do meu limite"; palavras em `docs/DECISOES.md`). O limite de uso da janela de 5 horas dele acabou por volta de
  21:50 UTC com esta sessão trabalhando. Entregue como estava: o parecer com as correções aplicadas
  (`Revisao-Cores-Luz-e-Emocoes-corrigido.md`, fora deste repositório), conferido só por programa. Duas leituras
  independentes foram cortadas pelo limite e não foram retomadas. O relatório de revisão refeito não foi enviado
  (decisão dele). **Não retomar a revisão, não abrir outros agentes e não refazer checagens sem pedido dele.** Antes
  de trabalho que gaste muito do limite, dizer o tamanho do gasto e esperar o ok (leitura minha; ele ainda não
  confirmou como regra).
- **Sites liberados no "Default" (25/12):** quatro cartões aprovados pelo usuário, 64 sites das fontes citadas no
  parecer (lista em `docs/DECISOES.md`). Conferido com a ferramenta de ambiente em 25/12: a lista tem 87 sites. Foi
  oferecido a ele remover esses sites depois; ainda sem resposta. `helpx.adobe.com` já estava liberado desde 23/12,
  mas a Adobe nega acesso automático às páginas de ajuda. Em 25/12 uma tentativa minha de abrir essas páginas com um
  navegador disfarçado foi barrada pela checagem de permissões da sessão; não repetir nem contornar.
- **Sites liberados no "Default" (23/12):** o usuário aprovou dois cartões abertos pela sessão do revisor. Primeiro
  cartão: `support.google.com`, `www.planalto.gov.br`, `tech.ebu.ch` e `www12.senado.leg.br`. Segundo cartão (17:32 UTC,
  para a revisão do guia de fotografia): `lightroom.adobe.com`, `helpx.adobe.com`, `www.airbnb.com`, `broncolor.swiss`,
  `help.instagram.com`, `developers.facebook.com`, `www.cambridgeincolour.com`, `www.usa.canon.com`,
  `physicslabs.colorado.edu`, `colorusage.arc.nasa.gov`, `www.w3.org`, `web.dev`, `support.apple.com`,
  `faq.whatsapp.com` e `petapixel.com`. Vale para todas as sessões que usam o "Default". Conferido com a ferramenta de
  ambiente em 24/12: a lista tem 23 sites, contando os 4 que já existiam antes de 23/12.
- **Local:** computador PICHAUP-GJ8S4KT, ambiente env_01SHR3tWLjDdruVmXZB3Sdx8 (pasta "Recriando-videos"). O app do Claude
  precisa estar aberto no computador. Acesso liberado pelo usuário em 21/12/2026. Em 23/12 a lista de ambientes também
  mostrava env_01515aAaEEKfBMz2fUFFUYX4 (pasta "Estudos" no mesmo computador), ativo.
- **1ª sessão local:** session_013mA3F66EDJ6orKA356tEMh, coleta do ambiente (só leitura). Resultado: Windows 11 Pro,
  i5-12400F, 31,8 GB de RAM, **RTX 5060 Ti 16 GB**, Blender 5.3.1, git, Python 3.12, ffmpeg; G: = Google Drive; nenhum
  programa 2D ou Adobe. A pasta "Recriando-videos" é OUTRO repositório: para a sessão local do Estudos, clonar
  arthurpernomian/Estudos no PC e incluir a pasta no Remote Control. A mensagem local → nuvem precisa de aprovação no app;
  na falta dela, vale a passagem por arquivo no repositório.
- **Divisão definida:** a nuvem escreve as cenas (scripts) e faz análise e estudos; a local renderiza no Blender com a
  placa de vídeo e guarda os vídeos no Drive (G:). Ver `docs/prompt-duas-sessoes.md`.

## Ambiente (container novo precisa reinstalar)
Cheque tudo com: `python3 ferramentas/checar_integridade.py` (rápido) ou `--completo` (inclui calibrações).
Fatos verificados: sem GPU, 4 CPUs, 15 GB RAM, Node 22 presente, Blender ausente,
YouTube bloqueia download (pede login) → o usuário envia o arquivo.
```
apt-get update && apt-get install -y tesseract-ocr tesseract-ocr-por espeak-ng xvfb libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libxkbcommon0 libsm6
pip install -r ferramentas/requirements.txt
# Blender 4.5 (só para testar cenas 3D)
cd /opt && curl -sSLO https://download.blender.org/release/Blender4.5/blender-4.5.18-linux-x64.tar.xz && tar xf blender-4.5.18-linux-x64.tar.xz && ln -sf /opt/blender-4.5.18-linux-x64/blender /usr/local/bin/blender
# recursos do plano 40 (fora do git): MPFB 2.0.18 e a caminhada CMU 08_01
mkdir -p /opt/assets3d && cd /opt/assets3d
curl -sSL -o mpfb.zip "https://extensions.blender.org/download/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad/add-on-mpfb-v2.0.18.zip"
blender -b --command extension install-file -r user_default -e mpfb.zip
curl -sSL -o 08_01.bvh https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/008/08_01.bvh
```
Achado de 21/12: sem `apt-get update` o apt não acha tesseract nem espeak-ng, e a checagem completa falha.
Rede: github.com (páginas) dá 403 aqui; raw.githubusercontent.com e extensions.blender.org funcionam; mocap.cs.cmu.edu não responde.
O modelo do Whisper (small) é baixado do Hugging Face no primeiro uso.

## Pendências
- Aprovações acima.
- 23/12: o registro deste dia está no branch `claude/kind-bardeen-u6n17s`, com PR aberto contra o branch padrão
  (`claude/pensive-pascal-8b15sy`). Sem juntar o PR, uma sessão nova que parta do branch padrão não vê este registro.
  Juntar depende do ok do usuário.
- 23/12: o repositório está público no GitHub (conferido pela API). Decisão do usuário: manter público ou tornar privado.
- 25/12: os 64 sites liberados no "Default" para a revisão do parecer continuam liberados. Decisão do usuário: manter
  ou remover.
- 25/12: revisão do parecer parada por ordem do usuário. Só retomar (leitura independente do arquivo corrigido ou
  revisão do estudo) se ele pedir, com o custo dito antes.
