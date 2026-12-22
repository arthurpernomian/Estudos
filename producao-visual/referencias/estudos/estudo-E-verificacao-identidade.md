# Estudo E · Verificação e identidade

**Edição 0.2 · 21/12/2026 · Como saber se uma análise ou uma produção está certa, e como uma série mantém a mesma cara ao longo do tempo**

> **Estado:** aprovado pelo usuário em 21/12/2026. A edição 0.2 incorpora a revisão externa do GPT de 21/12/2026, conferida item a item
> (registro em `revisoes/2026-12-21-gpt/`). O teste no caso real (anexo `casos/what-if/estudo-E.md`) é análise de caso e fica fora desta aprovação.
> Este estudo complementa a *Bíblia de produção audiovisual 1.0* e não a substitui. Ele aprofunda três pontos que a Bíblia já cita:
> a linha "Fundamentar a análise" (observado, medido, inferido, proposto), o fundamento visual 30 ("Consistência temporal e entrega")
> e o fundamento sonoro 20 ("Finalização e controle de qualidade"). O catálogo de 94 itens (`producao-visual/modelos/checklist.yaml`)
> deve ser fundido aos estudos, e não virar um documento paralelo. Os itens de verificação e identidade já estão **ligados** a este estudo
> na tabela do `anexo-medicao.md` (ligação, não fusão do conteúdo); aqui entram só esses itens.

**Pedido do usuário que orienta este estudo (21/12/2026):**
> "Você não pode fixar parametros, porque cada tipo de vídeo e público tem suas preferencias. [...] Eu quero que você consiga a maior variedade de parâmetros, porque ao analisar um vídeo referencia voce vai saber o que ele usa. O que é bom em um estilo, não necessariamente é bom em outro."

Por isso nenhuma tabela deste estudo diz "o método certo". Cada método traz **o que mede, quando vale, quando engana, custo e onde serve**. A escolha depende da pergunta, do vídeo e de quem decide.

**Rótulos de evidência** (os mesmos da Bíblia): **observado** (visível ou audível), **medido** (calculado, com método indicado), **inferido** (hipótese explicada), **indeterminado** (sem evidência suficiente), **proposto** (decisão criativa ou de método, pendente de aprovação).

---

## 1. Escopo

### O que este estudo cobre
1. **Verificação de análise:** como saber se uma desmontagem (cortes, planos, cores, loudness, texto, ritmo, estilo) descreve a referência corretamente.
2. **Verificação de produção:** como saber se um vídeo, uma imagem ou um som produzidos ficaram "como deveriam", seja fiel a uma referência, seja dentro de um padrão próprio.
3. **Avaliação humana:** protocolos, tamanho de amostra, concordância entre avaliadores, testes cegos, âncoras.
4. **Métricas objetivas:** o que cada uma mede, com o que se correlaciona e onde falha.
5. **Calibração e validade:** testes de resposta conhecida, perturbação, invariância, vazamento, atalhos, confusão entre conteúdo e estilo.
6. **Sistemas de identidade:** model sheets, bíblias de série, guias de marca, tokens, identidade sonora, versionamento, controle de mudança, referências-ouro, anti-exemplos, portões, monitoramento de deriva, revisões periódicas.

### Fora do escopo, e por quê
| Fica de fora | Por quê | Onde está |
|---|---|---|
| Como **fazer** imagem, som, personagens e cenários | Este estudo só confere; quem produz são os outros estudos | Bíblia (estudos A e B); estudo de personagens e cenários |
| Métricas de **desempenho de público** (retenção, CTR, curtidas) como prova de qualidade | Medem distribuição e assunto tanto quanto qualidade; dependem do algoritmo da plataforma. Aparecem aqui só como um tipo de validação externa (V12) | Estudo de roteiro/plataforma, quando existir |
| Direitos autorais, licenças, uso de marca de terceiros | Tema jurídico, não de verificação técnica | Registro de ativos em `padrao/ativos/` |
| Detecção de deepfake e autenticidade forense | Outro problema (provar origem, não qualidade) | — |
| Estatística além do necessário para decidir | Mantém o estudo utilizável; as fontes da seção 13 aprofundam | Seção 13 |

### Para que tipo de vídeo e público vale
Para qualquer produção que precise de **uma decisão repetível** sobre "está bom" ou "está no padrão": recriação de referência, série com identidade própria, vídeo único de marca, documentário. Muda **qual** método serve (seção 5), não a lógica.

---

## 2. Conceitos de base

| Conceito | O que significa aqui | Exemplo no projeto |
|---|---|---|
| **Verificação** | "Fizemos certo o que dissemos que faríamos?" Confere contra uma especificação | O vídeo tem −14 LUFS como pede `identidade.yaml` |
| **Validação** | "A especificação é a certa?" Confere contra quem decide ou contra o público | O usuário acha que −14 LUFS e o desenho estão "na cara" do original |
| **Fidelidade** | Quanto o resultado reproduz **estes** pixels ou **esta** onda sonora — ou outro atributo combinado antes de comparar (por exemplo, o tempo exato dos cortes ou a forma de uma silhueta) | SSIM entre a edição e o quadro original (com as imagens alinhadas; o SSIM só mede parte da estrutura) |
| **Qualidade** | Ausência de defeitos percebidos (ruído, borrão, cintilação, distorção) | VMAF de uma exportação comprimida |
| **Estilo** | O conjunto de escolhas que se repete com conteúdos diferentes (linha, sombra, proporção, paleta, ritmo) | Dois planos diferentes do mesmo vídeo têm o mesmo estilo e pixels diferentes |
| **Identidade** | Estilo + voz + estrutura + regras que fazem uma série ser reconhecida ao longo do tempo | O padrão em `padrao/identidade.yaml` |
| **Deriva** | Mudança lenta, ao longo de uma série, que nenhuma conferência isolada vê; compara-se com a referência ou com a faixa de variação que a série permite de propósito | Cortes ficando 5% mais longos a cada episódio. Antes de chamar de erro, ver se o formato mudou de propósito |
| **Medida válida** | Medida que concorda com quem decide, **em casos que ela não viu**, e pelo motivo certo | Ainda não temos nenhuma para estilo (ver anexo de caso) |

**A confusão mais comum:** fidelidade, qualidade e estilo são perguntas diferentes. Uma métrica de fidelidade (SSIM) não responde a uma pergunta de estilo. O teste em caso real (anexo `casos/what-if/estudo-E.md`) mostra isso com números.

---

## 3. Fundamentos de avaliação humana (H01–H16)

Avaliação humana é a referência contra a qual as métricas são calibradas. Ela também erra: cansa, se acostuma, é influenciada pela ordem, pelo nome do arquivo e pela expectativa.

### A. Protocolos

| Nº | Protocolo | O que mede | Quando vale | Quando engana | Custo | Onde serve |
|---|---|---|---|---|---|---|
| H01 | **ACR / nota absoluta (MOS)**: cada item recebe nota 1–5 sozinho (ITU-T P.910; ITU-R BT.500) | Qualidade geral percebida | Muitos itens, diferenças grandes, avaliadores numerosos | Escala usada de forma diferente por cada pessoa; efeito de contexto (a mesma imagem ganha nota menor depois de uma muito boa); diferenças pequenas somem | Baixo por item, alto para ter avaliadores suficientes | Qualidade técnica, testes de plataforma |
| H02 | **DCR / DSIS (degradação com referência)**: mostra a referência e depois o item; nota a degradação (P.910; BT.500) | Quanto o item se afasta da referência | Fidelidade a uma referência conhecida | Mede "distância da referência", não "bom"; uma recriação autoral boa e diferente leva nota baixa | Médio | Recriação fiel, compressão |
| H03 | **Comparação pareada (PC / 2AFC)**: "qual dos dois está mais X?" (P.910) | Preferência relativa | Diferenças pequenas; uma pessoa só decide; avaliadores sem treino | Muitas combinações (n·(n−1)/2); viés de lado (esquerda/direita); não diz se algum dos dois está bom | Médio a alto | **Escolher entre variantes**, calibrar métrica de estilo |
| H04 | **Ordenação (ranking)** de 3–8 variantes | Ordem de preferência | Escolher a melhor variante de um plano | Não diz a distância entre posições; empate forçado | Baixo | Rodadas de geração |
| H05 | **ABX / duplo-cego**: A, B e X (que é A ou B); "X é igual a qual?" | Se existe diferença **perceptível** | Provar que uma mudança se ouve ou se vê (ex.: dois codecs, duas mixagens) | Não diz qual é melhor; cansa rápido | Baixo | Áudio, compressão, "o usuário percebe a troca de voz?" |
| H06 | **ITU-R BS.1116** (pequenas degradações de áudio): referência conhecida + dois estímulos, um deles a referência escondida; duplo-cego (BS.1116-3, 2015) | Defeitos sutis de áudio | Ouvintes treinados, sala controlada, diferenças pequenas | Caro; exige ouvintes especialistas; fora disso o resultado não vale | Alto | Mixagem, codec de voz |
| H07 | **MUSHRA** (ITU-R BS.1534-3, 2015): várias versões ao mesmo tempo, com **referência escondida** e **âncoras** de baixa qualidade, escala 0–100 | Qualidade intermediária de áudio | Comparar várias versões de uma vez | Âncoras mal escolhidas puxam a escala; o resultado depende delas | Médio | Comparar vozes sintéticas, mixagens; **o formato inspira o protocolo da seção 8** |
| H08 | **Likert por atributo** (ex.: linha 1–5, sombra 1–5, proporção 1–5) | Onde está o problema | Diagnóstico | Atributos se contaminam (efeito halo: uma face ruim derruba todas as notas) | Baixo | Fichas de revisão |
| H09 | **Revisão especialista com checklist** (QC) | Conformidade com regras explícitas | Regras objetivas (legenda dentro da zona segura, logo no lugar) | Só acha o que está na lista | Baixo | Portão de entrega |
| H10 | **Leitura em voz alta / pensar alto (think-aloud)** | Por que a pessoa reage | Descobrir critérios não escritos do decisor | Difícil de quantificar | Médio | **Extrair do usuário o que é "estilo"** |
| H11 | **Teste com público** (exibição, perguntas de compreensão, "o que você lembra?") | Se a intenção chegou | Roteiro, clareza, ritmo, humor | Amostra pequena engana; público errado engana | Médio a alto | Validação final de série |
| H12 | **A/B em plataforma** (duas miniaturas, dois ganchos) | Comportamento real | Muito tráfego; uma variável por vez | Mistura assunto, horário, algoritmo; não diz *por quê* | Baixo em dinheiro, alto em tempo | Embalagem (título, miniatura), não estilo |

### B. Garantias de que a avaliação humana é confiável

| Nº | Recurso | O que garante | Como usar | Limite |
|---|---|---|---|---|
| H13 | **Teste cego** | Nome de arquivo, versão e autor não influenciam | Renomear com código aleatório; sortear lado e ordem | O avaliador às vezes reconhece a imagem pelo conteúdo |
| H14 | **Referência escondida e âncoras** (inspirado em BS.1534) | Mostra se a rodada é confiável: o avaliador reconhece a cópia exata e o defeito conhecido? Também fixa as pontas da escala | Misturar, sem aviso, o original (espera-se que fique entre os mais parecidos) e um anti-exemplo conhecido (espera-se que fique entre os menos parecidos) | Se o original perde, a causa pode ser cansaço, pergunta mal feita, empate, interpretação diferente da pergunta ou tela ruim: investigar antes de descartar. O original e o anti-exemplo **não entram** na nota de acerto das ferramentas; servem só de controle |
| H15 | **Repetição escondida** (teste-reteste) | Mede a coerência da própria pessoa: ela dá a mesma resposta ao ver o mesmo item de novo? | Repetir parte dos itens sem avisar, em outra ordem; ponto de partida **proposto, a validar**: 10–15% dos pares. Anotar quantas repetições houve de fato | Com uma pessoa só, é a única medida de confiabilidade possível. Ela pode lembrar da resposta anterior, aprender com a prática ou estar cansada. Não mede se outras pessoas concordam (isso é H16) |
| H16 | **Concordância entre avaliadores** | Se "estilo" é compartilhado ou pessoal | **Cohen κ** (2 avaliadores, categorias); **Fleiss κ** (vários avaliadores, categorias); **α de Krippendorff** (qualquer número, dados faltantes, escalas nominal a razão); **ICC** (notas contínuas); **τ de Kendall / ρ de Spearman** (ordens) | κ depende da proporção de cada categoria (o "paradoxo do kappa"); faixas como "0,61–0,80 = substancial" (Landis & Koch 1977) são convenção, não lei — *não conferido* |

### C. Tamanho de amostra (orientações, não leis)
- BT.500 e P.910 trazem números mínimos de observadores para testes formais (da ordem de 15 em BT.500 — *não conferido nesta sessão*). Antes de usar um desses números, conferir a versão e o método exatos da norma. Para um único decisor, o que importa é **quantos itens** e **quantas rodadas** ele avalia, não quantas pessoas; e o resultado descreve **a preferência dele**, não o gosto de um público.
- Com **2 itens**, qualquer métrica que os ordene concorda com o usuário por acaso em 50% dos casos. Para separar "acerto" de "sorte" em comparações pareadas, são necessárias dezenas de pares. Exemplo **medido** (cauda binomial, p = 0,5): em 30 pares independentes, acertar 21 ou mais por puro acaso tem probabilidade 0,0214 (cerca de 2%), se a pergunta for só "acerta mais que o acaso?" e tiver sido escolhida antes de ver os dados. Se a pergunta for "acerta diferente do acaso, para mais ou para menos?", a probabilidade dobra (0,0428). Conferido com `scipy.stats.binomtest(21, 30, 0.5)` em 21/12/2026.
- **Cuidado com pares que não são independentes:** a conta acima vale para pares independentes. Pares tirados da mesma ordenação não são. Ordenar 5 versões de um plano gera 10 pares, mas é **uma** resposta, não dez provas separadas. Contar planos, não pares (ver 8.4).
- **Rodadas separadas** (treino × teste) valem mais que muitos itens da mesma rodada: itens da mesma rodada compartilham o mesmo erro.

---

## 4. Fundamentos de medição objetiva (M01–M30)

Para cada métrica: **o que mede**, **com o que se correlaciona**, **onde falha**, **quando usar**. "Referência completa" = compara com um original pixel a pixel; "sem referência" = julga sozinho; "por distribuição" = compara conjuntos.

### A. Imagem e vídeo — fidelidade e qualidade

| Nº | Métrica | Tipo | Mede | Correlaciona com | Falha conhecida (com exemplo) | Quando usar | Quando não usar |
|---|---|---|---|---|---|---|---|
| M01 | **PSNR** | ref. completa | Erro médio quadrático, em dB | Qualidade de codec em um mesmo conteúdo | Um deslocamento de 1 px derruba o valor sem mudar nada para o olho; borrão e ruído com o mesmo PSNR parecem muito diferentes | Regressão técnica (o render mudou?) | Qualquer pergunta de estilo |
| M02 | **SSIM** (Wang et al. 2004) | ref. completa | Semelhança local de luminância, contraste e estrutura (no artigo original, janela gaussiana 11×11 com σ 1,5; outras bibliotecas podem usar outra janela por padrão — conferir a usada) | Percepção de degradação **do mesmo conteúdo** melhor que PSNR | Sensível a deslocamento, rotação e troca de textura; dá nota baixa a dois quadros do **mesmo estilo** com conteúdo diferente (medido num caso real: 0,56–0,60; anexo `casos/what-if/estudo-E.md`) | Edição localizada, compressão, "mexeu onde não devia?" | Comparar estilos; comparar recriação autoral com original |
| M03 | **MS-SSIM** | ref. completa | SSIM em várias escalas | Melhor que SSIM em resoluções e distâncias de exibição variadas | Mesmas limitações de conteúdo | Exportações em telas diferentes | Estilo |
| M04 | **VMAF** (Netflix) | ref. completa, vídeo | Fusão aprendida de medidas elementares, treinada em notas humanas de streaming | Qualidade de compressão/escalonamento em streaming | Fora do domínio de treino perde validade; operações de realce (nitidez, contraste) inflam a nota — por isso existe o modo "NEG" (repositório Netflix/vmaf); modelos diferentes para TV, celular e 4K (*detalhes não conferidos*) | Controle de qualidade de exportação | Animação estilizada x outro estilo; vídeo gerado sem original |
| M05 | **LPIPS** (Zhang et al. 2018) | ref. completa, aprendida | Distância entre ativações de rede profunda | Julgamentos humanos de semelhança perceptual de recortes, bem melhor que PSNR/SSIM no conjunto dos autores | Ainda mede "estes pixels": troca de pose ou de enquadramento afasta muito; depende da rede escolhida (AlexNet, VGG) | Comparar variantes do **mesmo** plano com a mesma composição | Imagens de composição diferente |
| M06 | **DISTS** (Ding et al. 2020) | ref. completa, aprendida | Estrutura + **textura** (tolera reamostrar a textura) | Juízo humano em casos com textura trocada | Ainda depende de composição parecida; pouco usado em animação | Comparar fundos e materiais refeitos | Estilo entre cenas diferentes |
| M07 | **Matriz de Gram / perda de estilo** (Gatys et al. 2016 — *não conferido*) | estatística de textura | Correlação entre canais de uma rede | "Textura" e pincelada, independente da posição | Mistura cor e textura; confunde conteúdo repetitivo com estilo | Comparar estilo entre cenas diferentes, como **indício** | Aprovar |
| M08 | **FID** (Heusel et al. 2017) | distribuição | Distância de Fréchet entre estatísticas de vetores Inception de dois **conjuntos** | Qualidade e diversidade de geradores | Precisa de milhares de imagens; viesado com amostras pequenas; sensível a redimensionamento e compressão; a rede foi treinada em fotos (ImageNet) e pode ignorar o que define um estilo desenhado (*críticas de 2023–2024 não conferidas*) | Comparar dois geradores em grande volume | 10 imagens de um projeto |
| M09 | **KID** (Bińkowski et al. 2018) | distribuição | Discrepância de média máxima (MMD) com núcleo polinomial | Igual ao FID | Menos viés em amostra pequena que o FID (*vantagem não conferida na página; vem do artigo, de memória*) | Conjuntos de dezenas a centenas | Item único |
| M10 | **Cosseno de embeddings CLIP / DINO** | ref. completa ou conjunto | Semelhança "semântica" entre imagens | Assunto, objetos, composição geral | Mistura **conteúdo** com estilo: no caso real do anexo, recortes de atletas reprovados tiveram cosseno maior que a cabeça aprovada | Agrupar, buscar referências parecidas | Aprovar estilo |
| M11 | **CLIPScore** (Hessel et al. 2021) | sem referência, texto–imagem | Se a imagem corresponde ao texto | Adequação de legenda/prompt | Não vê estilo fino; favorece o que é fácil de nomear | Conferir se o prompt foi obedecido (objeto, cor, ação) | Fidelidade de desenho |
| M12 | **Sonda linear treinada** (ex.: `ferramentas/estilo.py`: CLIP + regressão logística com positivos e negativos) | aprendida | "Parece com os positivos e não com os negativos" | Com o que estiver nos exemplos — inclusive atalhos | Aprende conteúdo, nitidez e JPEG em vez de estilo (3 vazamentos achados no projeto); avaliar em imagens do treino infla a nota (caso real no anexo) | Ordenar variantes de um plano; apontar quadrante suspeito | Portão de aprovação, enquanto não for validada em rodada nova |
| M13 | **Identidade de rosto/personagem** (embeddings de reconhecimento facial; para desenho, embeddings treinados no próprio elenco) | ref. por personagem | "É o mesmo personagem?" | Identidade de pessoas reais em foto | Em desenho e estilização, redes de rosto real falham; risco de privacidade com pessoas reais | Continuidade de personagem entre planos | Estilo |
| M14 | **ΔE2000** (CIEDE2000; Sharma et al. 2005 — *não conferido*) | cor | Diferença de cor perceptual em Lab | Diferença de cor percebida em amostras planas | Média por pixel mistura composição com cor; em imagens com conteúdo diferente o valor explode (medido num caso real: 18–26 entre planos vizinhos do mesmo estilo; anexo `casos/what-if/estudo-E.md`) | Paleta, correção de cor, objeto recorrente | Comparar quadros diferentes pixel a pixel |
| M15 | **Paleta dominante e tempo na paleta** (k-médias + ΔE para a paleta da série) | cor | Se as cores ficam dentro da paleta | Identidade de cor | A mesma paleta com outra distribuição muda a cara; k-médias varia com a semente | Identidade de série | Distinguir desenho |
| M16 | **Linha e sombra medidas** (espessura, cor de contorno, número de tons, borda da sombra — `ficha_visual.py`) | atributos de estilo | Propriedades do desenho | O que o desenhista controla | Medidas globais aprovaram imagens reprovadas (`verificar_imagem.py`, 6/7 "ok"); dependem da resolução | Ficha visual, prompt com medidas | Aprovar sozinhas |
| M17 | **Medidas temporais** (cintilação, estabilidade de identidade quadro a quadro, fluxo óptico) | vídeo | Saltos e tremores | Defeitos de vídeo gerado | Movimento intencional (chicote, tremor) vira "defeito" | Vídeo gerado por IA | Estilos com tremor proposital |
| M18 | **Segmentação de planos** (precisão e revocação dos cortes) | análise | Se o extrator achou os cortes | Montagem | Fusões, chicotes e quadros de impacto confundem; exemplo medido no anexo de caso | Validar a desmontagem | Sem gabarito humano |
| M19 | **Estatística de duração de plano** (média, mediana, coeficiente de variação, distribuição — tradição de Barry Salt e Cinemetrics, *não conferido*) | ritmo | Ritmo de montagem | Época, gênero, estilo de montagem | A média engana com distribuição assimétrica (poucos planos longos); depende da detecção de cortes | Identidade de ritmo, deriva | Sozinha como "bom ritmo" |
| M20 | **OCR: CER/WER** | texto | Erro de leitura de texto na tela | Fidelidade de texto | Fontes estilizadas, texto em perspectiva | Conferir texto em cena e legendas | Tipografia (o *desenho* da letra) |

### B. Áudio e fala

| Nº | Métrica | Mede | Correlaciona com | Falha conhecida | Quando usar | Quando não usar |
|---|---|---|---|---|---|---|
| M21 | **Loudness integrado** (ITU-R BS.1770-5, 2023; EBU R 128 v5.0, 2023) em LUFS/LKFS | Intensidade percebida média do programa (ponderação K, portas) | Sensação de "volume" entre programas | Não diz se a voz está clara; programa com picos raros e longos silêncios engana | Entrega e identidade sonora | Avaliar mixagem |
| M22 | **LRA** (faixa de loudness, EBU Tech 3342 — *não conferido*) | Variação de loudness ao longo do programa | Sensação de dinâmica | Silêncios e porta mudam o resultado | Identidade de dinâmica | Comparar trechos curtos |
| M23 | **Pico real (true peak, dBTP)** (BS.1770) | Pico entre amostras | Risco de distorção após conversão | Não mede distorção já existente | Entrega | Qualidade |
| M24 | **WER de ASR** | Erro de transcrição automática | Inteligibilidade, de forma indireta | O ASR erra por sotaque e vocabulário, não só por mixagem | Conferir texto da narração, inteligibilidade grosseira | Qualidade de voz |
| M25 | **Inteligibilidade objetiva** (STOI e afins — *não conferido*) | Quanto a fala sobrevive ao ruído/música | Compreensão de palavras | Precisa da fala limpa como referência | Ducking, música sobre voz | Sem stem de voz |
| M26 | **Qualidade de áudio perceptual** (PEAQ, ITU-R BS.1387; POLQA, ITU-T P.863; ViSQOL — *não conferidos*) | Degradação de codec | Notas de testes formais | Fora do domínio (música, efeitos estilizados) perde sentido | Codec, transmissão | Estética |
| M27 | **Semelhança de voz** (embeddings de locutor) | "É a mesma voz?" | Identidade vocal | Engana com mesma voz em emoção muito diferente; voz sintética nova pode imitar | Voz fixa da série | Interpretação |
| M28 | **BPM, tonalidade, onsets** | Pulso e harmonia | Identidade musical | Música sem pulso fixo; voz por cima atrapalha | Identidade de trilha | Mixagem |
| M29 | **Sincronia corte × batida** (com acaso como base — `extrair.py` já calcula "esperado pelo acaso") | Se a montagem segue a música | Estilo de montagem musical | Sem base de acaso, qualquer coincidência parece intenção | Videoclipe, shorts musicais | Narrativa sem relação com a música |
| M30 | **Fala por minuto** | Densidade de narração | Ritmo verbal | Pausas dramáticas e música mudam a leitura | Identidade de narração | Qualidade |

---

## 5. Calibração e validade (C01–C14): como saber se uma medida mede o que diz

| Nº | Teste | Pergunta | Como fazer | O que ele **não** prova | Exemplo no projeto |
|---|---|---|---|---|---|
| C01 | **Resposta conhecida** | A ferramenta acha o que eu plantei? | Material sintético com cortes, cores, silêncio, texto conhecidos | Que funciona em material real | `teste_calibracao.py`: 39/39 em vídeo sintético |
| C02 | **Perturbação (sensibilidade)** | A medida muda quando o atributo muda? | Estragar o atributo de propósito (saturar, engrossar linha) | Que mede o que o decisor vê; só prova que reage ao que **eu** estraguei | `teste_verificar_imagem.py`; `compor.py` |
| C03 | **Invariância** | A medida **não** muda quando só a técnica muda? | Recodificar, redimensionar, recortar 1 px | — | Achou 2 vazamentos do `estilo.py` (nitidez do redimensionamento: 0,19→0,99; JPEG: 0,18→0,89) |
| C04 | **Rodada separada (held-out)** | Funciona em material que não viu? | Treinar sem uma rodada inteira, testar nela | Que funciona em outro vídeo | `estilo.py`: AUC 0,93–0,97 por rodada fora do treino |
| C05 | **Vazamento (leakage)** | O teste usou algo do treino? | Conferir se itens de teste (ou seus pixels) estão no treino | — | Seção 7: as 4 imagens do teste v4 estavam, direta ou quase inteiramente, no treino |
| C06 | **Atalho (shortcut learning)** — Geirhos et al. 2020 | A medida acerta pela razão certa? | Teste fora da distribuição: mesmo estilo, outro conteúdo; outro estilo, mesmo conteúdo | — | `estilo.py` v1 reconhecia o **conteúdo** do vídeo (dava 1,00 a quadros originais em lápis) |
| C07 | **Confusão conteúdo × estilo** | A diferença vem do estilo ou do que está desenhado? | Pares com o mesmo conteúdo e estilos diferentes, e o contrário | — | Seção 7: área alterada explica a ordem das métricas |
| C08 | **Calibração contra o decisor** | A medida concorda com quem aprova? | Correlação de postos (Spearman, Kendall), acerto em pares, AUC — sempre em rodada nova | Que concorda com o público | Proposta da seção 8 |
| C09 | **Escolha de limiar** | Qual valor separa "passa" de "volta"? | Curva ROC na rodada de teste; custo de cada erro | Que o limiar vale em outro vídeo | Nenhum limiar do `estilo.py` separa todo original de todo erro |
| C10 | **Âncoras de escala** | O que é "idêntico", "mesmo estilo" e "outro estilo" para esta medida? | Medir original × ele mesmo recodificado; original × outro plano do mesmo estilo; original × anti-exemplo | — | Seção 7: sem âncoras, 0,79 de SSIM parecia "razoável" |
| C11 | **Gabarito humano em material real** | A detecção automática acerta em vídeo real? | Marcar à mão (cortes, texto) e comparar | — | O CSV contém 47 cortes aceitos e seis rejeições em 53 candidatos. O vídeo e a lista foram conferidos nesta rodada. O conjunto depende dos candidatos propostos pelo detector. |
| C12 | **Recalibração por mudança** | Mudou código, versão de biblioteca ou modelo? | Rodar de novo C01–C04 | — | Regra 3 da proposta de fontes e métodos (`CLAUDE.md`) |
| C13 | **Lei de Goodhart** (Strathern 1997, *não conferido*) | O processo passou a otimizar a medida e não a qualidade? | Variar as medidas; manter o olho humano no fim | — | Risco real: gerar até o `estilo.py` dar 1,00 |
| C14 | **Rotulagem da evidência** | Cada afirmação diz de onde veio? | Observado, medido, inferido, indeterminado, proposto | — | `verificar_ficha.py` cobra evidência e conferência |

**Regra prática:** uma medida só vira **portão** depois de passar por C03 (invariância), C04/C05 (rodada nova e sem vazamento), C06/C07 (pela razão certa) e C08 (concorda com o decisor em material novo). Antes disso, ela é **triagem** ou **indício**.

---

### 5.1. Sensibilidade nos 53 quadros de arquivo

**Rodada de 21/12/2026, pacote 2.10 do GPT (recebido e conferido contra os dados do pacote em 22/12/2026).** A calibração audiovisual passou nas 39 checagens do vídeo sintético e suas variantes. Nos testes de imagem, as duas versões do plano 31 responderam como esperado nos cinco controles. Para verificar se o resultado se mantinha, reaplicamos os cinco controles aos 53 arquivos distintos disponíveis. Os dois planos 31 pertencem a esse conjunto. Uma mesma cena pode aparecer várias vezes, por isso a contagem descreve este material e não estima acurácia em outros vídeos.

| Alteração aplicada | O que deveria ocorrer | Resultado observado |
|---|---|---|
| Recorte central de 92% em cada dimensão e JPEG 70 | Aceitar a variação leve | 51 de 53 aceitos. Os planos 22 e 23 da v4 saíram da faixa de sombreamento |
| Saturação multiplicada por 1,6 | Alertar em saturação | 53 de 53 |
| Acréscimo de 45 níveis por canal, limitado ao teto digital | Alertar em brilho | 48 de 53 |
| Suavização e redução dos níveis de cor | Alertar em sombreamento suave | 48 de 53 |
| Contornos escurecidos e engrossados | Alertar em contorno escuro | 52 de 53 |

**Separe a decisão da causa.** As quatro alterações fortes geraram alertas em todos os 212 ensaios. Em 11, só outras medidas saíram da faixa. Com os recortes leves, houve 263 decisões gerais esperadas em 265 controles. Exigir também a medida prevista reduz o total para 252. Para registrar uma alteração forte como acerto específico, a medida-alvo deve falhar. Uma segunda medida pode falhar junto.

**Exemplo de leitura.** No plano 22, o acréscimo de 45 níveis levou o brilho médio de 201,3 para 229,7. O aumento observado ficou em 14% e a tolerância local é de 20%. O verificador sinalizou saturação e contorno escuro. Se o artista alterar apenas o contorno por causa desse alerta, poderá afastar a reprodução da referência. Examine a exposição junto com a saturação, o recorte e as áreas que atingiram o teto. Use os alertas para orientar a inspeção. Mantenha o limite até validar uma mudança em cenas independentes.

Os cinco controles passam por JPEG de qualidade 70. A variação de recorte também altera a escala. O ensaio mede a resposta ao conjunto dessas mudanças, sem isolar o efeito de cada uma. A tabela completa está em `validacao/lote.csv` (pacote 2.10, fora do git). O programa `ferramentas/testar_lote_imagem.py` repete a rodada quando a pasta `validacao/` do pacote está presente. Os resultados de avaliação humana do estudo anterior continuam separados.

---

### 5.2. Conferência com os tempos originais

O vídeo fornecido permitiu extrair um quadro de cada um dos 48 planos do primeiro minuto. Aplique os mesmos cinco controles e registre tanto a decisão como a medida que a motivou. A decisão geral coincidiu em 238 dos 240 casos. A resposta específica coincidiu em 228. A ferramenta rejeitou as 192 alterações fortes e também dois recortes leves, dos planos 5 e 23. Em três clareamentos e sete reduções de gradiente, houve alerta por outra medida.

As seleções antiga e nova usam a mesma obra e compartilham cenas. Não some os dois resultados como amostras independentes. Use a nova seleção para conferir os planos e o inventário antigo para reproduzir o diagnóstico de arquivo. Relatórios em `validacao/what-if/quadros/` (pacote 2.10, fora do git).

---

## 6. Sistemas de identidade (I01–I20)

Identidade é o que permite reconhecer a série sem ver o logo. Ela vive em três lugares: **documentos** (o que se diz), **ativos e ferramentas** (o que se reusa) e **conferências** (o que se cobra). Nenhum sistema abaixo é obrigatório: uma série de shorts de uma pessoa não precisa do controle de mudança de um estúdio.

### A. Documentos de referência

| Nº | Sistema | O que fixa | Força | Fraqueza | Onde serve |
|---|---|---|---|---|---|
| I01 | **Model sheet / turnaround** (frente, ¾, perfil, costas) | Proporções e volumes de um personagem | Base de toda animação de personagem; evita "cada desenhista um rosto" | Só cobre poses desenhadas; não cobre luz | Animação 2D/3D, personagens recorrentes |
| I02 | **Folha de expressões e de poses** | Faixa de atuação | Mantém a personalidade | Mesma |  Séries com atuação |
| I03 | **Modelo de cor** (cores de pele, roupa, sombra e luz por condição) | Cor de cada personagem em cada luz | Evita cor que muda com o clima | Muitas variações a manter | Séries com várias luzes (sol, chuva, fim de tarde) |
| I04 | **Guia de estilo / art bible** | Linha, sombra, materiais, linguagem de forma do cenário, câmera | Une personagem e cenário | Texto vago se não tiver exemplos visuais e medidas | Qualquer série visual |
| I05 | **Bíblia de série** (personagens, mundo, regras, tom, estrutura) | O que pode e o que não pode acontecer | Continuidade narrativa | Desatualiza | Séries de ficção, formatos recorrentes |
| I06 | **Guia de marca** (logo, cores, fontes, usos proibidos) | Assinatura visual | Simples de cobrar | Pode engessar | Canais de marca |
| I07 | **Tokens de design** (cor, fonte, tamanho, espaçamento, curva de animação em formato que a máquina lê — formato do W3C Design Tokens Community Group, *não conferido*) | Valores exatos | Um número não muda de sentido entre sessões | Só cobre o que é numérico | `identidade.yaml` |
| I08 | **Identidade sonora** (assinatura sonora/mnemônico, voz fixa, conjunto fechado de efeitos, perfil de música, loudness) | O "som" da série | Reconhecimento com tela desligada | Fadiga se repetir demais | Toda série; o áudio costuma ser esquecido |
| I09 | **Guia de texto e tom** | Vocabulário, pessoa do discurso, tamanho de frase, humor | Roteiro com cara própria | Difícil de medir | Narração, legendas (`padrao/texto-e-tom.md`) |
| I10 | **Receitas de estrutura** | Gancho, blocos, viradas, final | Formato reconhecível | Formula demais | Séries de formato fixo (`padrao/receitas/`) |

### B. Ativos que carregam a identidade

| Nº | Sistema | O que fixa | Força | Fraqueza | Onde serve |
|---|---|---|---|---|---|
| I11 | **Geometria e rigs compartilhados** (o mesmo modelo 3D, o mesmo rig 2D, o mesmo cenário) | Forma, proporção e luz | **A forma mais forte de identidade**: o estilo vem do próprio ativo, não de uma descrição | Custo inicial alto | Animação de série |
| I12 | **Templates de montagem e de grafismo** que leem os tokens | Tipografia, posições, transições | Impossível errar a fonte | Exige programar | Motion design, legendas |
| I13 | **Biblioteca fechada de ativos com hash** (fontes, LUT, sons, músicas) | O arquivo exato | Evita "versão parecida" | Precisa de disciplina | Toda série |
| I14 | **Registro de geração por IA** (serviço, modelo, versão, seed, prompt, referências, resultado, aprovado) | Reprodutibilidade | Permite refazer e entender a deriva do modelo | Serviços fechados não expõem versão nem seed (o caso do ChatGPT em `padrao/prompts/registro.csv`) | Qualquer uso de IA |
| I15 | **Referências por IA** (imagem de referência de personagem, LoRA, adaptadores de estilo) | Aparência do personagem | Rápido | Cada geração é nova: o modelo volta ao estilo dele (`diagnostico-recriacao-21-12.md`); anexar uma referência de outro estilo transfere o estilo errado (v4, atletas) | Protótipos; não substitui I11 |

### C. Controle e conferência

| Nº | Sistema | O que faz | Força | Fraqueza | Onde serve |
|---|---|---|---|---|---|
| I16 | **Versionamento** (Semantic Versioning 2.0.0: MAIOR.MENOR.CORREÇÃO) | Diz se uma mudança quebra a compatibilidade | Mudança consciente em vez de silenciosa | Em identidade, "quebrar" é julgamento: o projeto adaptou (MAIOR = nova identidade; MENOR = regra nova; CORREÇÃO = erro de digitação) | `padrao/CHANGELOG.md` |
| I17 | **Controle de mudança** (quem pode mudar, registro com data e palavras de quem aprovou) | Impede deriva por decisão informal | Rastreável | Lento se tudo exigir aprovação | `docs/DECISOES.md` |
| I18 | **Referências-ouro e anti-exemplos** | Definem o centro e a borda | Exemplos valem mais que adjetivos | Com **uma** referência só, ensinam "este vídeo", não "este estilo" | Toda série |
| I19 | **Portão de entrega** (lista + medidas + aprovação humana registrada) | Nada sai sem conferência | Não depende de memória | Se as medidas não forem válidas, o portão aprova errado; por isso o `portao.py` exige a aprovação humana | Toda entrega |
| I20 | **Monitoramento de deriva** — cartas de controle | Pega mudança lenta | Vê a série, não o episódio | Precisa de muitas entregas | Séries com muitos episódios |

**Cartas de controle (I20), em detalhe.** Vêm do controle estatístico de processo (Shewhart; Montgomery, *Introduction to Statistical Quality Control* — *não conferido nesta sessão*; NIST/SEMATECH e-Handbook — conferido).
- **Shewhart (X̄ com limites de ±3σ):** acusa saltos grandes num ponto. Simples. Vê mal derivas pequenas.
- **CUSUM (soma acumulada dos desvios):** segundo o NIST, mais eficiente que Shewhart para desvios pequenos da média (2σ ou menos). Bom para "a narração está ficando mais rápida".
- **EWMA (média móvel com peso exponencial):** meio-termo; suaviza ruído (*não conferido*).
- **Regras de sequência** (ex.: vários pontos seguidos do mesmo lado da média — regras da Western Electric, *não conferido*).
- **Tendência por correlação de postos** (o que o `revisar_deriva.py` faz). Ele avisa quando duas coisas acontecem juntas: a medida anda quase sempre no mesmo sentido ao longo das entregas (correlação de Spearman, |ρ| ≥ 0,8) **e** a diferença entre a primeira e a última entrega passa de 10% do valor da primeira (no loudness, passa de 1 LU). Funciona com poucas entregas, mas os números de corte são **propostos, não validados**. Dois limites do código: (1) se o valor da primeira entrega for zero, a variação percentual vira 0 e o aviso nunca dispara — nesse caso, comparar nas unidades da própria medida; (2) como só olha as pontas, não vê uma medida que muda e volta ao ponto de partida — olhar a série inteira.
- **Limite comum a todas:** só vigiam o que é medido. Deriva de desenho (o rosto ficando mais "anime") não aparece em loudness nem em brilho médio. Para isso: **revisão periódica humana** lado a lado com as referências-ouro (I18), a cada N episódios.

---

## 7. Teste em caso real
O método deste estudo é testado em vídeos reais, cada um num anexo de caso em `casos/<video>/estudo-E.md`.
Casos feitos: What If, 1º minuto (`casos/what-if/estudo-E.md`; medições em `evidencias/E/`). O caso tem só 2 veredictos do usuário
sobre imagens paradas: serve de exemplo do método, não para generalizar.

**Conferência do pacote 2.10 do GPT (recebido em 22/12/2026; texto do GPT, números conferidos contra os dados do pacote em `revisoes/2026-12-22-gpt-v2.10/verificacao.md`).** No quadro do juiz, a semelhança estrutural (SSIM) foi 0,963 na imagem inteira e 0,669 na caixa estimada da cabeça. No elenco, o valor global foi 0,794. O fundo compartilhado pode elevar substancialmente a nota do quadro. Para decisões sobre o desenho, examine também regiões definidas antes da comparação. Na tabela histórica do anexo E, §7.1, leia “9 de 47 cortes perdidos” onde consta “9 de 48”. Há 48 planos. Os julgamentos citados continuam históricos. Ver `casos/what-if/CONFERENCIA.md`.

## 8. Protocolo de avaliação humana para calibrar as ferramentas

Desenhado para **um decisor** (o usuário), pouco tempo por sessão e as ferramentas atuais. Inspirado em comparação pareada (P.910), referência escondida e âncoras (BS.1534/MUSHRA) e teste-reteste (H15).

### 8.1 Material de cada rodada
Para cada plano testado (começar com 6–10 planos):
- **K variantes** do personagem ou da região (3 a 5), **todas alterando a mesma área** do quadro (controla C07);
- **referência escondida:** o quadro original, sem aviso (deve ficar entre os mais parecidos; é controle da rodada e fica fora da nota das ferramentas);
- **âncora baixa:** uma imagem com defeito conhecido de estilo (ex.: anti-exemplo v1 recortado na mesma área);
- **âncora média:** uma imagem que o usuário já julgou "próxima" (hoje: o juiz v4), para fixar o meio da escala.

### 8.2 Tarefas (cegas)
1. **Ordenação por plano** (H04): o original aparece em cima, identificado; abaixo, as variantes + a referência escondida + as âncoras, em ordem sorteada, com nomes em código. Pergunta: "Ordene do mais para o menos parecido **no desenho** com o original" (não "a melhor imagem").
2. **Motivo em uma palavra** para a última e a primeira colocadas, escolhendo entre: linha, sombra, proporção, rosto, cor, luz, integração, outro (H08/H10). Isso transforma o gosto do usuário em critérios escritos.
3. **Repetição escondida** de 10–15% dos planos na mesma sessão ou na seguinte (H15).

Tempo estimado: 10–15 min por rodada de 8 planos (**proposto**, não medido).

### 8.3 Controles de qualidade da avaliação
- Se a referência escondida não ficar entre as duas primeiras em ≥ 90% dos planos, revisar a pergunta ou o cansaço antes de usar a rodada (**proposto, a validar**). Anotar como contagem, não só porcentagem, e contar os empates: com 8 planos, 7 de 8 = 87,5%, então "≥ 90%" exige 8 de 8. Investigar o motivo de cada falha antes de descartar a rodada.
- Se a âncora baixa não ficar entre as duas últimas, o mesmo.
- Coerência teste-reteste: comparar as duas ordenações do mesmo plano com o **τ-b de Kendall** (medida de concordância entre duas ordens, de −1 a 1, na variante "b", que lida com empates). Informar quantas ordenações repetidas foram usadas. Se todas as posições empatarem, o valor fica indefinido: anotar assim.

### 8.4 Como as ferramentas são calibradas contra a avaliação
- Para cada ferramenta (sonda `estilo.py`, LPIPS/DISTS na região, medidas da `ficha_visual.py`, Gram): calcular a **concordância em pares** com as ordenações do usuário e o τ de Kendall, **só em rodadas que não entraram em nenhum treino**.
- A ferramenta só passa de "indício" para "triagem" se acertar bem acima do acaso em pelo menos **duas rodadas novas** e de **planos diferentes**. O corte é decisão do usuário e deve ser escolhido **antes** de ver os resultados. Ponto de partida **proposto, a validar**: ≥ 80% dos pares, com ≥ 30 pares por rodada — mas contando também os **planos**, porque pares do mesmo plano não são provas independentes (5 versões geram 10 pares por plano; 8 planos dão 80 pares, mas continuam sendo 8 planos).
- Relatar o acerto de cada plano, a média entre os planos, quantos planos ficaram sem resposta clara, e cada rodada separadamente. Métodos que reamostram planos inteiros para medir a incerteza ("bootstrap por grupo") só fazem sentido com muitos planos; com poucos, dizer que a incerteza é grande.
- Nunca vira "aprovação". A aprovação final continua humana no `portao.py`.
- Tudo registrado: `evidencias/E/avaliacoes/rodada_NN.csv` (plano, código, posição, motivo, data) e resultado por ferramenta.

### 8.5 Variações do protocolo para outros projetos
| Situação | Troca |
|---|---|
| Vários avaliadores (equipe, público) | Mesmo protocolo; concordância por α de Krippendorff; separar "estilo compartilhado" de "gosto pessoal" |
| Áudio (voz, mixagem) | ABX para "dá para ouvir a diferença?"; MUSHRA para comparar versões |
| Vídeo em movimento | Avaliar clipes de 2–5 s, não quadros; incluir cintilação e peso do movimento |
| Pergunta de público ("funciona?") | Teste com público (H11) e A/B (H12), não comparação com original |

---

## 9. Como executar

### 9.1 Ao verificar uma análise (desmontagem de referência)
1. **Escreva a pergunta de cada item** (ex.: "onde estão os cortes?", "qual o loudness?", "como é a linha?"). Itens sem pergunta clara não são verificáveis.
2. **Classifique cada item:** medível com resposta única (duração, loudness, cortes), medível com ambiguidade (cor dominante, BPM), ou de julgamento (estilo, tom, intenção).
3. **Para os medíveis:** use ferramenta calibrada (C01–C04). Se a ferramenta for nova ou mudou, calibre antes (C12).
4. **Faça um gabarito humano parcial** (C11): marque à mão uma amostra (ex.: cortes de 20 s) e compare com a detecção; registre precisão e revocação.
5. **Para os de julgamento:** registre o trecho exato que sustenta a leitura (Bíblia, passo 4 da análise) e rotule "inferido".
6. **Separe** observado, medido, inferido, indeterminado e proposto em cada linha da ficha.
7. **Peça a conferência do decisor** nos itens que vão orientar a criação (ficha visual antes de qualquer geração — `diagnostico-recriacao-21-12.md`).
8. **Registre limites:** onde o método falhou e o que foi feito.

### 9.2 Ao verificar uma produção
1. **Defina o alvo:** fidelidade a um original, conformidade com um padrão próprio, ou efeito no público? Cada alvo pede métodos diferentes (tabela 9.3).
2. **Leia o padrão** (`padrao/identidade.yaml`) e as referências-ouro e anti-exemplos.
3. **Rode as regras numéricas** que são válidas para aquele alvo (loudness, proporção, paleta, duração de plano).
4. **Rode as medidas de triagem** (estilo, temporal) só para **ordenar** variantes e achar o pior trecho.
5. **Monte a comparação lado a lado** com a referência-ouro, no tamanho e na tela do público.
6. **Avaliação humana cega** quando houver variantes (seção 8).
7. **Registre a decisão** (aprovado, com o nome e a data) e o motivo; se reprovado, vire anti-exemplo com o motivo.
8. **Atualize o registro de geração** (I14) e as entregas para a revisão de deriva (I20).
9. **A cada N entregas**, revisão de deriva automática + revisão humana lado a lado.

### 9.3 Escolha do método pelo tipo de pergunta, vídeo e público
| Pergunta | Métodos que servem | Métodos que enganam |
|---|---|---|
| "A edição mexeu só onde devia?" (modo estudo) | SSIM/PSNR por região, mapa de diferença | Qualquer nota de estilo |
| "Está no estilo da referência?" (recriação) | Decisor humano cego com âncoras; depois, medida calibrada contra ele | SSIM, ΔE pixel a pixel, CLIP cru, medidas globais |
| "É o mesmo personagem em todos os planos?" | Model sheet + revisão lado a lado; embedding de identidade treinado no elenco | Rede de rosto real em desenho |
| "A exportação perdeu qualidade?" | VMAF, SSIM, PSNR, pico real | Comparar com outra versão de montagem |
| "O som está no padrão da série?" | LUFS, LRA, pico real, BPM, voz fixa por embedding + escuta | Loudness como prova de boa mixagem |
| "O público entende/assiste?" | Teste com público, retenção, A/B | Notas técnicas |
| "A série está mudando sem querer?" | Cartas de controle (CUSUM para desvios pequenos), revisão periódica humana | Conferência episódio a episódio isolada |

**Por tipo de produção (o que pesa mais, não regra):**
| Tipo | Pesa mais | Pesa menos |
|---|---|---|
| Animação estilizada de canal com narração | Desenho, linha, sombra, ritmo de narração, voz | Métricas de fidelidade fotográfica |
| Documentário | Exatidão de fatos, clareza da voz, distinção registro × reconstituição | Consistência de estilo gráfico |
| Shorts musicais | Sincronia com a batida, legibilidade no celular | Paleta fixa |
| Marca/publicidade | Guia de marca, tokens, legibilidade de logo e texto | Variedade de estilo |
| Série de ficção | Model sheets, bíblia, continuidade | Estatísticas globais de imagem |

---

## 10. Visões divergentes e limites

### Divergências
| Tema | Posição A | Posição B | Como o estudo trata |
|---|---|---|---|
| **Métrica ou olho?** | Métricas aprendidas (LPIPS, DISTS, VMAF) já se aproximam do juízo humano | Correlacionam com o juízo **no conjunto de treino**; fora dele falham (Geirhos 2020) | Métrica só depois de calibrada no caso (seção 5) |
| **Loudness alvo** | EBU R 128 recomenda −23 LUFS para radiodifusão (conferido) | Plataformas de streaming normalizam perto de −14 LUFS (*prática corrente; números por plataforma não conferidos*) | O alvo é do destino, não universal |
| **FID como padrão** | Medida de referência de geradores desde 2017 | Viesado em amostra pequena; rede de fotos (*críticas recentes não conferidas*) | Só em grandes volumes; nunca por imagem |
| **Kappa e suas faixas** | Faixas de Landis & Koch (1977) | Arbitrárias e dependentes da prevalência | Relatar o valor e a tabela de concordância, não o rótulo |
| **Nota absoluta (MOS) ou comparação?** | MOS é rápido e comparável entre testes | Comparação detecta diferenças menores e cansa menos o decisor | Para um decisor e variantes próximas: comparação/ordenação |
| **Identidade rígida ou viva?** | Guia rígido protege a marca | Rigidez cansa o público e impede evolução | Versionamento: mudança permitida, desde que consciente (I16–I17) |
| **Referência por IA basta?** | Referência de personagem/LoRA mantém a aparência | A geração volta ao estilo do modelo; só geometria compartilhada segura (I11) | Projeto já decidiu: não gerar personagens como imagem (21/12) |
| **"Ritmo bom" por duração de plano** | Médias de duração caíram ao longo das décadas e definem estilo (*Salt, Cutting — não conferido*) | A média esconde a distribuição; ritmo é percebido pela ação, não só pelo corte | Relatar distribuição, não só média |

### Limites do próprio conhecimento
- **O que o vídeo pronto não revela:** a ferramenta usada, o modelo 3D, a ordem de produção, se a sombra foi pintada ou calculada. Tudo isso é **inferido**.
- **O que as métricas não veem:** intenção, humor, se a pausa "funciona", se o personagem tem personalidade.
- **Um decisor só:** o padrão aprendido é o gosto do usuário — o que é exatamente o objetivo aqui, mas não generaliza para o público sem teste (H11).
- **Uma referência-ouro só:** qualquer coisa treinada nela aprende o vídeo, não o estilo.
- **Serviços fechados de IA:** sem versão e sem seed, a reprodutibilidade é parcial; uma atualização silenciosa do serviço muda o resultado.
- **Este estudo:** várias fontes vêm de memória e estão marcadas "não conferido" (seção 13).

---

## 11. Do problema visível à correção

| Problema visível | Correção a testar | Como conferir |
|---|---|---|
| A ferramenta aprova o que o usuário reprova | Rebaixar a ferramenta a "indício"; calibrar contra o usuário (seção 8) | Concordância em pares em rodada nova |
| A nota muda quando só o formato do arquivo muda | Normalizar entrada; incluir variantes técnicas como positivos | Teste de invariância (C03): mesma imagem em PNG/JPG/redimensionada |
| A nota é ótima em tudo que veio do vídeo de referência, inclusive em lápis ou pintura | O modelo aprendeu conteúdo: negativos sintéticos com o mesmo conteúdo e outro estilo; referências de outros vídeos do mesmo estilo | Teste de atalho (C06) |
| A métrica concorda com o usuário, mas só em 2 ou 3 casos | Não concluir; juntar ≥ 30 pares de rodadas diferentes | Cauda binomial / τ de Kendall |
| SSIM alto numa edição "ruim" ou baixo numa "boa" | Medir só na região alterada; trocar pela pergunta certa (fidelidade × estilo) | Âncoras: original × outro plano do mesmo estilo |
| O teste usou imagens que estavam no treino | Separar rodadas; registrar o que entrou no treino | Lista de arquivos do treino × lista do teste |
| Episódios aprovados um a um, mas a série "não parece mais a mesma" | Revisão de deriva (CUSUM/tendência) + revisão humana lado a lado a cada N episódios | Carta de controle e referência-ouro |
| O personagem muda entre planos | Model sheet + ativo compartilhado (rig/modelo); não regenerar o personagem por imagem | Último quadro de um plano × primeiro do seguinte |
| A identidade "existe", mas só em texto | Traduzir em tokens, templates e ativos (I07, I12, I13) | Render a partir do padrão; o verificador cobra |
| Ninguém lembra por que uma regra existe | Toda mudança com data, versão e palavras de quem aprovou (I16, I17) | `CHANGELOG.md` + `DECISOES.md` |
| A geração não é reproduzível | Registro completo (I14); preferir ferramentas que expõem versão e seed | Refazer uma geração e comparar |
| O avaliador escolhe sempre o lado esquerdo ou fica cansado | Sortear lados; referência escondida e âncoras; sessões curtas | Taxa de acerto na referência escondida |

---

## 12. Modelo de entrega para outra IA

### Para verificar uma análise ou produção
```
Alvo: [fidelidade a original | padrão próprio | efeito no público]
Padrão: padrao/identidade.yaml v[versão] · referências-ouro: [...] · anti-exemplos: [...]
Decisor: [nome/papel] · aprovação registrada em: [arquivo]
```
| Item | Pergunta | Método (código H/M/C/I) | Validade do método neste caso (calibrado? onde?) | Resultado | Rótulo | Âncoras usadas | Decisão / pendência |
|---|---|---|---|---|---|---|---|
| [ex.: estilo de um plano] | [o desenho novo está no estilo?] | [H04 + M12 como triagem] | [M12 não validada em rodada nova] | [...] | [medido / inferido] | [original escondido, anti-exemplo v1] | [vai ao usuário] |

### Para manter a identidade de uma série
| Camada | Onde está | Versão | Quem aprova | Como é conferida | Última revisão de deriva |
|---|---|---|---|---|---|
| Desenho (model sheets, guia) | | | | | |
| Cor e tokens | | | | | |
| Som e voz | | | | | |
| Texto e tom | | | | | |
| Estrutura | | | | | |
| Ativos e rigs | | | | | |
| Registro de geração | | | | | |

---

## 13. Fontes

### Conferidas nesta sessão (acesso em 21/12/2026)
| Fonte | O que foi conferido |
|---|---|
| ITU-R BT.500-15 (05/2023), *Methodologies for the subjective assessment of the quality of television images* — https://www.itu.int/rec/R-REC-BT.500 | Versão, data e título |
| ITU-T P.910 (07/2026), *Subjective video quality assessment methods for multimedia applications* — https://www.itu.int/rec/T-REC-P.910 | Versão, data e título |
| ITU-R BS.1116-3 (02/2015), *Methods for the subjective assessment of small impairments in audio systems* — https://www.itu.int/rec/R-REC-BS.1116 | Versão, data e título |
| ITU-R BS.1534-3 (10/2015), *Method for the subjective assessment of intermediate quality level of audio systems* (MUSHRA) — https://www.itu.int/rec/R-REC-BS.1534 | Versão, data e título |
| ITU-R BS.1770-5 (11/2023), *Algorithms to measure audio programme loudness and true-peak audio level* — https://www.itu.int/rec/R-REC-BS.1770 | Versão, data e título |
| EBU R 128 v5.0 (21/11/2023) — https://tech.ebu.ch/publications/r128 | Alvo de −23 LUFS; versão e data |
| Wang, Bovik, Sheikh, Simoncelli, "Image quality assessment: From error visibility to structural similarity", *IEEE TIP* 13(4):600–612, 2004 — https://ece.uwaterloo.ca/~z70wang/research/ssim/ | Referência completa (parâmetros 11×11/σ 1,5/K1/K2 vêm do artigo, **de memória**; a implementação foi conferida contra o ffmpeg) |
| Zhang, Isola, Efros, Shechtman, Wang, "The Unreasonable Effectiveness of Deep Features as a Perceptual Metric", CVPR 2018 — https://arxiv.org/abs/1801.03924 | Autores, ano, afirmação central (LPIPS > PSNR/SSIM no conjunto deles) |
| Ding, Ma, Wang, Simoncelli, "Image Quality Assessment: Unifying Structure and Texture Similarity" (DISTS), 2020/TPAMI 2021 — https://arxiv.org/abs/2004.07728 | Tolerância a reamostragem de textura |
| Heusel et al., "GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium" (FID), NIPS 2017 — https://arxiv.org/abs/1706.08500 | Autores, ano, introdução do FID |
| Bińkowski, Sutherland, Arbel, Gretton, "Demystifying MMD GANs" (KID), ICLR 2018 — https://arxiv.org/abs/1801.01401 | Autores, ano, proposta do KID (vantagem de viés **não** está na página: de memória) |
| Hessel et al., "CLIPScore: A Reference-free Evaluation Metric for Image Captioning", EMNLP 2021 — https://arxiv.org/abs/2104.08718 | Definição e "sem referência" |
| Geirhos et al., "Shortcut Learning in Deep Neural Networks", *Nature Machine Intelligence*, 2020 — https://arxiv.org/abs/2004.07780 | Definição de atalho |
| Netflix VMAF — https://github.com/Netflix/vmaf | O que é; modo NEG por causa de realces; métricas incluídas na libvmaf (o post do blog de 2016 deu 403: **não conferido**) |
| NIST/SEMATECH e-Handbook of Statistical Methods, CUSUM — https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc323.htm | CUSUM mais eficiente que Shewhart para desvios ≤ 2σ |
| Semantic Versioning 2.0.0 — https://semver.org/ | Regras MAIOR/MENOR/CORREÇÃO |
| Arquivos do projeto (lidos nesta sessão) | `biblia-producao-audiovisual-1.0.md`, `diagnostico-recriacao-21-12.md`, `ferramentas/*.py` (docstrings), `calibracao-resultado.md`, `calibracao-composicao.md`, `padrao/*`, `docs/DECISOES.md` |

### Não conferidas (de memória; conferir antes de citar como base)
- Montgomery, D. C., *Introduction to Statistical Quality Control* (Wiley, várias edições) — cartas de Shewhart, CUSUM, EWMA.
- Regras da Western Electric (1956) para cartas de controle.
- Page, E. S. (1954), "Continuous inspection schemes", *Biometrika* — origem do CUSUM.
- Cohen (1960) κ; Fleiss (1971) κ; Krippendorff, *Content Analysis* (α; limiares 0,667/0,800); Landis & Koch (1977) faixas de κ; Shrout & Fleiss (1979) ICC.
- Sharma, Wu, Dalal (2005), implementação de CIEDE2000.
- Gatys, Ecker, Bethge (2016), transferência de estilo e matriz de Gram.
- Wang, Simoncelli, Bovik (2003), MS-SSIM.
- Li et al. (2016), post do blog Netflix sobre VMAF.
- Críticas ao FID (ex.: Kynkäänniemi et al. 2023; Jayasumana et al. 2024, CMMD).
- EBU Tech 3341/3342 (medição e LRA); ITU-R BS.1387 (PEAQ); ITU-T P.863 (POLQA); ViSQOL; STOI.
- Normalização de loudness das plataformas (YouTube, Spotify etc.) perto de −14 LUFS.
- Barry Salt, *Film Style and Technology*; Cutting, DeLong & Nothelfer (2010); Cinemetrics (Tsivian).
- Strathern (1997) sobre a lei de Goodhart.
- W3C Design Tokens Community Group, formato de tokens.
- Prática de model sheets em estúdios (ex.: Richard Williams, *The Animator's Survival Kit*).
- Mínimo de observadores em BT.500 (~15) e regras de exclusão de ouvintes em MUSHRA.

---

## 14. Checklist final

- [ ] A pergunta de cada verificação está escrita (fidelidade, qualidade, estilo, identidade ou efeito no público)?
- [ ] O método escolhido serve para essa pergunta (tabela 9.3)?
- [ ] Cada ferramenta usada passou por invariância, rodada nova sem vazamento e calibração contra o decisor? Se não, está rotulada "indício"?
- [ ] Há âncoras (original, outro plano do mesmo estilo, anti-exemplo) para interpretar os números?
- [ ] As imagens de teste **não** estão no treino de nenhum modelo usado?
- [ ] A avaliação humana foi cega, com lados e ordem sorteados?
- [ ] Há repetição escondida para medir a coerência do decisor?
- [ ] Cada afirmação tem rótulo (observado, medido, inferido, indeterminado, proposto)?
- [ ] A aprovação está registrada com nome, data e palavras?
- [ ] O que foi reprovado virou anti-exemplo com motivo?
- [ ] O registro de geração (serviço, modelo, versão, seed, prompt, referências) está completo?
- [ ] A versão do padrão foi conferida e qualquer mudança subiu a versão?
- [ ] A entrega entrou em `padrao/entregas.csv` para a revisão de deriva?
- [ ] Há revisão humana periódica lado a lado com as referências-ouro marcada?

---

## 15. Lacunas abertas e próximos passos

1. **Aprovação do usuário** para o teste do anexo de caso (interpretação) e a seção 8 (protocolo).
2. **Primeira rodada do protocolo** (seção 8) com 6–10 planos, variantes que alteram a mesma área, âncoras e repetição.
3. **Retreinar o `estilo.py` sem as imagens de teste** e testar só em rodadas novas; acrescentar referências-ouro de **outros vídeos do mesmo estilo**.
4. **Testar LPIPS e DISTS por região** contra a rodada 1 (não estão instalados; exige `pip install lpips` ou equivalente).
5. **Gabarito humano de cortes** de um trecho real para medir precisão e revocação do `extrair.py` em vídeo real (C11).
6. **Model sheets reais** dos personagens próprios, já que a decisão de 21/12 é não gerar personagens como imagem: a identidade de personagem passa a depender de I01–I03 e I11.
7. **Conferir as fontes "não conferido"** (Montgomery, κ/α, CIEDE2000, normalização das plataformas).
8. **Fundir** os itens de verificação do catálogo de 94 itens a este estudo, sem documento paralelo. A ligação já existe no `anexo-medicao.md`; falta trazer o conteúdo. Ao alterar o catálogo, conferir essas ligações.

---

## 16. Autoavaliação histórica — padrão de sete itens (`padrao-de-estudo-v1.md`)

> Esta autoavaliação usa o padrão antigo de sete itens. O padrão novo (`padrao-de-estudo.md`, critério v2.0) foi aprovado em 21/12/2026; a avaliação por ele está pendente.

| # | Item | Situação | Observação |
|---|---|---|---|
| 1 | Escopo declarado | **cumprido** | Seção 1, com "fora do escopo" e motivo |
| 2 | Fontes primárias citadas e datadas | **parcial** | 16 fontes conferidas com data; várias clássicas (Montgomery, κ/α, CIEDE2000) ficaram "não conferido" |
| 3 | Taxonomia completa sem "ideal" | **cumprido** | 16 protocolos humanos, 30 métricas, 14 testes de validade, 20 sistemas de identidade, cada um com quando vale e quando engana |
| 4 | Visões divergentes e limites | **cumprido** | Seção 10 |
| 5 | Método passo a passo | **cumprido** | Seção 9 (análise, produção, escolha do método) |
| 6 | Teste num caso real | **parcial** | Feito com evidência rotulada e refazível (7.2), mas com só 2 veredictos e imagens paradas, sem intervalos de tempo; marcado "aguardando aprovação do usuário" |
| 7 | Fecho prático | **cumprido** | Seções 11, 14 e 15 |

## 17. Como testar a avaliação antes de liberar uma entrega

Origem: revisão externa do GPT (21/12/2026), conferida e reescrita. É uma adaptação para este projeto; **não** segue à risca as normas formais de teste de áudio ou vídeo e não afirma estar de acordo com elas.

| Pergunta | Quando serve e para quem | O que separar ou guardar | Como testar | Como conferir |
|---|---|---|---|---|
| A edição mexeu só onde devia? | Edições localizadas (trocar um personagem, apagar um objeto); quem faz composição | Deixar as duas imagens com o mesmo tamanho, a mesma cor e a mesma transparência (canal alfa). Dividir o quadro em três áreas: a intocada, a faixa de transição e a editada | Rodar a conferência numa cópia intacta (deve dar zero mudança) e numa alteração conhecida feita de propósito fora da máscara (deve ser apanhada) | Informar, por área, quanto mudou e qual foi a maior diferença. Um SSIM do quadro inteiro pode esconder um defeito pequeno e localizado |
| O estilo continua reconhecível? | Séries com personagens; direção de arte | Comparar vistas e tamanhos equivalentes, incluindo planos que a ferramenta nunca viu | Fazer variantes que mudam uma coisa só (só a linha, só a cor, só a silhueta). Esconder os nomes dos arquivos e sortear a ordem | Dar o resultado por atributo (linha, cor, silhueta). Deixar o original e o anti-exemplo fora da nota da ferramenta (ver H14) |
| As pessoas concordam? | Equipe que classifica em categorias (ex.: "no estilo" / "fora") | Guardar a resposta de cada pessoa e a tabela de contagens | Duas pessoas classificam os mesmos itens sem conversar | Informar a porcentagem de acordo simples, quantos itens caíram em cada categoria e o κ de Cohen (H16) quando der para calcular. Para ordenações, usar o τ-b de Kendall |
| O resultado vale para outros episódios ou obras? | Quem quer usar a ferramenta além do caso testado | Agrupar os itens pela origem (episódio, obra) antes de ajustar qualquer coisa | Separar grupos inteiros para o teste, sem deixar no treino versões "irmãs" do mesmo plano | Dar o resultado de cada grupo e as falhas. A preferência de uma pessoa não vira gosto universal |

**Exemplo de contagem:** cinco versões de um plano geram dez comparações em pares. Oito planos geram 80 pares, mas continuam sendo **oito** planos (ver seção 3.C).

**Ao usar SSIM, anotar:** qual programa calculou, em que tamanho de imagem, faixa de valores, como as imagens foram alinhadas, a janela, os canais de cor e a máscara. O `comparar.py` deste projeto usa o filtro SSIM do FFmpeg em tons de cinza, com as imagens redimensionadas para 360×640. Os números de outra biblioteca não valem aqui sem um teste mostrando que dão o mesmo resultado.

**O portão (`portao.py`):** só libera com as regras numéricas aprovadas e com a declaração humana explícita (cada item da conferência marcado `true`, nome e data). O resultado de estilo é só informativo. O arquivo de aprovação não prova **quem** o preencheu. Quando a entrega mudar, refazer a conferência, de preferência numa pasta nova para cada versão.

Fontes: [SciPy binomtest](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html) (aberta e conferida em 21/12/2026, inclusive o cálculo). [SciPy kendalltau](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kendalltau.html), [scikit-learn cohen_kappa_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html) e [scikit-image metrics](https://scikit-image.org/docs/stable/api/skimage.metrics.html): citadas pela revisão do GPT; *não conferido* por mim.
