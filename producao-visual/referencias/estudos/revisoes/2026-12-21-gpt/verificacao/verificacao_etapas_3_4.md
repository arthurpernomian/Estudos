# Verificação independente — etapas 3 (Estudo C) e 4 (Estudo D) da revisão do GPT

21/12/2026 · Revisor: Claude (subagente). Comparação por `diff` entre
`/home/user/Estudos/producao-visual/referencias/estudos/estudo-{C,D}*.md` (ANTERIOR) e
`.../Estudos-v2.9-etapa-09-Geral/producao-visual/referencias/estudos/estudo-{C,D}*.md` (GPT), mais
`ferramentas/ritmo_texto.py` e os relatórios `REVISOES/03-C.md`, `04-D.md`, `09-Geral.md`.

Fontes abertas nesta verificação:
- **OpenCV, tutorial de homografia** — o site docs.opencv.org devolveu bloqueio (Cloudflare/403). Abri o **mesmo texto no
  código-fonte oficial**: `raw.githubusercontent.com/opencv/opencv/4.x/doc/tutorials/features2d/homography/homography.markdown`.
  Trechos: "a rotating camera around its axis of projection, equivalent to consider that the points are on a plane at
  infinity" (l. 74) e "The homography transformation applies only for planar structure. But in the case of a rotating camera
  (pure rotation around the camera axis of projection, no translation), an arbitrary world can be considered" (l. 532).
- **Netflix, Portuguese (Brazil) Timed Text Style Guide** (aberto): legendas interlinguais 17 car./s adulto, 13 infantil;
  SDH 20 adulto, 17 infantil; 42 car./linha; máx. 2 linhas. **O guia PT-BR não diz se espaços e pontuação contam.**
- **Repositório local** (aberto): `casos/what-if/estudo-C.md` e `estudo-D.md` existem; `evidencias/C/` (13 imagens) e
  `evidencias/D/analise_texto.py` + JSONs existem; `docs/DECISOES.md` l. 89: Bíblia 1.1 "aguardando aprovação do usuário".
- **Cálculos e testes executados** (abaixo, na tabela).

Não abri: OpenCV calib3d (mesmo bloqueio; o conteúdo usado — projeção x = fX/Z — conferi por cálculo), faster-whisper, W3C.

## Tabela

| etapa | item | veredito | motivo curto | fonte que você abriu | ajuste necessário |
|---|---|---|---|---|---|
| 3 C | 1 · §5.1 "volume perfeito em qualquer ângulo" | aceitar | Problema real: produções em cel shading ajustam o modelo por plano/ângulo; "perfeito" era absoluto. Texto novo correto. | não abri (o exemplo Guilty Gear Xrd ajustar modelo por ângulo é **de memória, não conferido**) | nenhum |
| 3 C | (fora do relatório) §5.3 contorno por pós-processo "espessura constante" → "pode manter… se raio fixo em espaço de tela" | aceitar | Correção condicional correta (depende do filtro). | não abri | nenhum |
| 3 C | 2 · §6 "IA: não mantém identidade; falhou no caso real" | aceitar com ajuste | Generalizar de um caso era excessivo, mas o fato do caso (falha real na recriação) foi **apagado**, e a nova coluna "Liberar uso recorrente conforme vistas validadas" vira recomendação de uso sem base. Também sumiu o vínculo com o Estudo F. | repositório (Estudo F, L02 "Perda de identidade entre gerações") | "Acelera estudos de variação. No caso What If a IA perdeu identidade entre planos (anexo de caso; Estudo F, L02). Não generalizar: testar por vista e por cena antes de qualquer uso com continuidade." |
| 3 C | 3 · §6 "precisão ±1 px" | aceitar com ajuste | Real: ±1 px não tem calibração registrada (o anexo também só afirma). Texto novo é correto, mas "hipótese de teste, sem validação disponível" é vago. | repositório (`casos/what-if/estudo-C.md` l. 82 repete ±1 px sem método) | Dizer: "±1 px é estimativa não calibrada; calibrar com traços sintéticos de largura conhecida (§15)". Atualizar também o anexo de caso. |
| 3 C | 4 · §7.1 "pose nova: resíduo alto" | aceitar com ajuste | Confundidores (luz, textura, compressão, erro de registro) são reais. Mas o GPT **apagou o princípio do método** ("pose repetida só deslocada → resíduo baixo; pose nova → resíduo alto"); sem ele o leitor não entende o que o método mede. | repositório | Repor a frase do princípio e acrescentar os confundidores logo depois, como limites. |
| 3 C | (fora do relatório) limiar r ≥ 1,8 "proposto" → "exploratório desta calibração histórica" | aceitar com ajuste | Bom marcar que não tem validação externa. "Histórica" sugere que a calibração se perdeu; ela está no repositório. | repositório | Trocar "histórica" por "local (clipes sintéticos, anexo de caso)". |
| 3 C | 5 · §7.1 homografia "explica qualquer movimento de imagem plana" → "plano **ou** rotação pura" | aceitar com ajuste | **Problema real e correção certa**: a fonte oficial diz que homografia vale para cena plana e para câmera em rotação pura sobre o centro óptico, com mundo arbitrário. Logo, "resíduo baixo = fundo plano" estava errado: pode ser câmera 3D só girando. Falta: **zoom** (mudança de distância focal) também é homografia (H = K₂ R K₁⁻¹, mesma fonte, l. 535) — e zoom é justamente o caso "foto com zoom" do texto. "Leitura progressiva do sensor" (rolling shutter) pouco se aplica a animação renderizada. "Pontos reservados" não é explicado. | OpenCV homography.markdown (GitHub oficial) | Escrever: "Resíduo baixo em toda a imagem = fundo plano **ou** câmera que só gira/faz zoom sem se deslocar; só translação da câmera revela profundidade." Explicar "pontos reservados" (pontos não usados no ajuste, para conferir). |
| 3 C | 6 · §7.1 "modelo 3D mantém as razões em perspectiva" | aceitar com ajuste | **Problema real.** Cálculo conferido: f=1000, segmentos de 1 unidade a Z=5 e 10 → 200 e 100 px; avançando 1 unidade → 250 e 111,1 px; razão 2 → 2,25. Projeção perspectiva altera razões (e o escorço muda proporções do próprio corpo). Correção certa, mas "teste reprojeção de pontos anatômicos com uma câmera candidata" é jargão; e o exemplo usa dois objetos em profundidades diferentes, não proporções de um personagem. | cálculo próprio; OpenCV homography.markdown (modelo pinhole) | Explicar em palavras: "num 3D, as proporções mudam com o ângulo e a distância, mas mudam de forma **coerente com uma câmera**; num desenho podem mudar sem coerência. Teste: escolher 5–6 pontos (topo da cabeça, queixo, ombros…) e ver se uma única câmera explica as duas vistas." O anexo de caso (l. 9.3, item 1) repete o erro: corrigir lá também. |
| 3 C | (fora do relatório) teste 3 "giros lentos" | aceitar com ajuste | Ressalva correta, mas o teste ficou sem orientação positiva (o que procurar). | não abri | Manter o sinal original como **indício** ("troca de desenho em ângulos-chave favorece 2D") + a ressalva. |
| 3 C | 7 · "sombra deslizando indica sombra calculada" | aceitar | Hipóteses concorrentes é o tratamento certo. | não abri | nenhum |
| 3 C | (fora do relatório) teste 5 créditos/vagas | aceitar | Melhora: vaga ≠ técnica do plano. | não abri | nenhum |
| 3 C | 8 · §9 "anexo ausente" | **rejeitar** | **Falso.** `casos/what-if/estudo-C.md` (171 linhas) e `evidencias/C/` (13 imagens) existem; o GPT não recebeu o anexo. Só a mídia (mp4) não está no git, por regra do projeto. O texto novo apaga o vínculo ao caso. | repositório | Manter "Casos feitos: What If, 1º minuto (`casos/what-if/estudo-C.md`); mídia fora do git por regra". |
| 3 C | (fora do relatório) cabeçalho: tirou "PROPOSTA: aguardando aprovação"; virou "Pacote 2.9" | **rejeitar** | Muda o status sem decisão do usuário (DECISOES.md l. 89: Bíblia 1.1 aguardando aprovação). Fere a regra de identidade. | repositório | Repor o status de proposta. |
| 3 C | (fora do relatório) bloco de rótulos → esquema "v2.0" (origem/situação/decisão) | aceitar com ajuste | Pode ser útil, mas depende da etapa 1 (Padrão) ser aprovada; o corpo do estudo continua usando os rótulos antigos (observado, medido, inferido, não conferido), cujas definições foram **apagadas**. | repositório | Manter as definições antigas até a migração completa, ou converter o corpo inteiro. |
| 3 C | (fora do relatório) §14 → `padrao-de-estudo-v1.md` | aceitar com ajuste | O arquivo só existe no pacote do GPT; no repositório é `padrao-de-estudo.md`. | repositório | Só aplicar junto com a renomeação, se aprovada. |
| 3 C | (fora do relatório) §15 novo (ensaio por camada, r2/r3, controle geométrico) | aceitar com ajuste | Conteúdo útil: calibrar largura de linha com traços conhecidos; máscara <80 pega cabelo/perde linha clara; r2/r3 sem atravessar cortes, piso de ruído, nº de pares por fase. Mas a tabela liga técnicas a públicos de forma estreita ("recorte = série infantil", "desenho livre = comédia"). Jargão: "piso de ruído", "origem", "denominador nulo". | OpenCV homography.markdown; cálculo | Marcar públicos como exemplos, não exclusivos; explicar termos em uma frase cada. |
| 4 D | 1 · §2 "script reprodutível ausente" | **rejeitar** | **Falso.** `evidencias/D/analise_texto.py` existe, com `metricas_min1.json`, `metricas_video_inteiro.json`, transcrição e LEIAME. | repositório | Repor o caminho do script. `ritmo_texto.py` pode ficar como **complemento** (união de intervalos), não como substituto. |
| 4 D | 2 · §2 linha de base de cortes sorteados | aceitar com ajuste | Real: sorteio uniforme ignora o ritmo de corte; deslocamento circular dentro do bloco preserva os intervalos entre cortes (técnica padrão de teste por permutação em séries temporais — **de memória, não conferido**). Texto é jargão ("deslocamento circular", "emendas artificiais"). | não abri | Explicar: "girar todos os cortes do bloco juntos por um atraso aleatório, mantendo a distância entre eles". Manter a linha de base antiga como segunda comparação (o anexo usa 70% ao acaso vs 32% medido). |
| 4 D | 3 · §4.7 fração de fala = "soma" | aceitar com ajuste | Real só com falas sobrepostas (vários falantes). No caso (narrador único, segmentos sem sobreposição) soma = união. Correção certa; código conferido: janela [0,4) com [0,2) e [1,3) → 0,75. Porém o GPT **apagou** a orientação de estilo "narração densa ≈ 1; documentário observacional: baixa". | teste executado em `ritmo_texto.py` | Repor a linha de interpretação. |
| 4 D | (fora do relatório) sílabas por segundo | aceitar com ajuste | Ressalva correta (taxa silábica também varia entre línguas), mas **apagou** a razão de usar sílabas (palavras têm tamanhos diferentes por língua; ppm não compara português e inglês). | não abri | Repor a razão + ressalva "melhor que ppm, ainda não equivalente". |
| 4 D | 4 · pausas >0,3 e >1 s aninhadas | aceitar | Esclarecimento correto e simples. O script original já conta separado. | repositório (`analise_texto.py` l. 58) | nenhum |
| 4 D | 5 · "8–10 anos" | aceitar com ajuste | Já estava marcado **inferido**; não era regra. Apagar a idade perde uma hipótese útil. | não abri | "Pode soar infantilizado a partir de certa idade (hipótese: ~8–10 anos, inferido, não conferido); testar com o público." |
| 4 D | 6 · §4.14 ">200 ppm não cabe em 17 car./s" | aceitar com ajuste | Real como regra geral; cálculo do GPT confere: 210 ppm = 3,5 palavras/s; ×4 = 14 car./s; ×6 = 21. Porém **no caso** a afirmação vale: calculei ~5,07 car./palavra (com espaço) na transcrição automática do vídeo → 212 ppm ≈ 17,9 car./s > 17 (aproximado; transcrição não conferida). O GPT apagou o vínculo ao caso. Fonte Netflix conferida (17/13/20/17). O guia PT-BR **não** define se espaço conta — o texto e o `cps()` assumem que conta. | Netflix PT-BR (aberta); cálculo local | Manter a fórmula (car./s = ppm/60 × car. por palavra) + o exemplo do caso; marcar a contagem de espaços como convenção a confirmar no guia do destino. Citar os 4 limites Netflix por modalidade e idade. |
| 4 D | (fora do relatório) expansão de texto PT vs EN | aceitar com ajuste | Instrução útil, mas apagou a hipótese (já marcada "não conferida"). | não abri | Manter hipótese marcada + instrução de cronometrar. |
| 4 D | 7 · "mais rápido = mais retenção" | aceitar | Real: retenção exige dados de audiência. | não abri | nenhum |
| 4 D | (fora do relatório) §11.7 "Integração concluída na Bíblia 1.1" + cabeçalho sem "aguardando aprovação" | **rejeitar** | A integração era decisão do usuário; DECISOES.md diz que a 1.1 aguarda aprovação. | repositório | Repor o texto original do item 7 e o status. |
| 4 D | (fora do relatório) §13 novo + `ritmo_texto.py` | aceitar com ajuste | Código conferido: conta palavra pelo início na janela, recorta e une intervalos, `ppm_ativo=None` sem fala, `cps('abc',1)=3`. Limites não ditos: pausas só **entre** blocos (silêncio antes da 1ª e depois da última palavra não conta); intervalos que só se tocam são unidos; quebra de linha é removida sem contar nada. Não passou por `teste_calibracao.py` (regra 3 do projeto). Frase "Em “2026” registre um elemento gráfico…" confusa. | testes executados | Documentar esses limites; acrescentar casos ao `teste_calibracao.py`; reescrever o exemplo do numeral ("‘2026’ escrito = 1 item; falado ‘two thousand twenty-six’ = 4 palavras"). |
| 9 Geral | linha 45 "Recuperar What If… e os anexos C–F" | rejeitar em parte | Anexos C–F existem; só a mídia está fora do git. | repositório | Reduzir a pendência à mídia (min1.mp4) e à conferência humana. |

## Informação apagada

1. Vínculos aos anexos de caso (C §9, D §2 script, D §9) — substituídos por "ausente", o que é falso.
2. Princípio do resíduo com compensação de movimento (C §7.1).
3. Fato "a IA falhou no caso real" e ligação ao Estudo F (C §6).
4. Orientação positiva do teste de giro lento (C §7.1, teste 3).
5. Definições dos rótulos de evidência, ainda usados no corpo (C e D, cabeçalho).
6. D §4.7: interpretação "narração densa ≈ 1; observacional baixa"; razão de usar sílabas/s.
7. D: hipótese de idade (já marcada inferida); hipótese de expansão PT/EN (já marcada não conferida); exemplo do caso para CPS.
8. Status "proposta, aguardando aprovação" (C e D).

## Regras fixas ou viés introduzidos

- Nenhum "ideal" novo nos parâmetros; a maioria das mudanças **reduz** afirmações fixas (bom).
- Mas há **decisões que só o usuário pode tomar**, apresentadas como feitas: "Integração concluída na Bíblia 1.1", "Pacote 2.9", "Evidência na v2.0", `padrao-de-estudo-v1.md`.
- C §6: "Liberar uso recorrente [de IA] conforme vistas validadas" troca a posição do estudo por uma recomendação de uso.
- C §15: pares técnica–público estreitos (recorte → infantil; desenho livre → comédia; multiplano → ilustração) — tratar como exemplos.

## Clareza (leitor não engenheiro)

Melhor que antes: cálculo de CPS, aninhamento de pausas, ressalvas de créditos/vagas. Pior: "reprojeção com câmera candidata",
"pontos reservados", "leitura progressiva do sensor", "deslocamento circular dentro do bloco", "emendas artificiais",
"piso de ruído", "denominador nulo", "Evidência na v2.0", exemplo do numeral "2026". Frases curtas demais sem explicar o porquê
(estilo telegráfico) em §15 de C e §13 de D. Cada termo precisa de uma frase de explicação ou exemplo.

## Recomendação final

Aceitar o **núcleo técnico** (homografia = plano **ou** rotação pura/zoom; perspectiva altera razões; união de intervalos;
CPS depende de caracteres por palavra; retenção exige dados; ±1 px não calibrado; §15 e §13 como complementos), **com os
ajustes da tabela**. Rejeitar: "anexo/script ausente" (C-8, D-1, Geral-45), as mudanças de status/integração sem aprovação e
a remoção das definições de rótulos. Repor as informações apagadas listadas acima. Corrigir também os anexos de caso
(`casos/what-if/estudo-C.md`: razões em perspectiva e ±1 px), que o GPT não viu. Antes de usar `ritmo_texto.py`, incluí-lo
em `ferramentas/teste_calibracao.py`.

## Aplicado (21/12/2026, a pedido do coordenador)

Partiu-se da versão do GPT de cada estudo. Cópias das versões anteriores do repositório:
`/tmp/claude-0/s/530008427132/scratchpad/bak/`. Não rodei `montar_biblia.py`, não fiz commit e não mexi em arquivos
de outros revisores.

**`producao-visual/referencias/estudos/estudo-C-producao-personagens-cenarios.md`**
- Cabeçalho: voltou a "Versão 0.2 (proposta) · aguardando aprovação do usuário". Saíram "Pacote 2.9" e "Bíblia 1.1".
- Rótulos antigos repostos com as definições. O esquema v2.0 entrou como "proposta em avaliação (não aprovada)".
- §5: mantidos os ajustes aceitos do GPT ("volume aparentemente estável", contorno por pós-processo condicional).
- §6, IA: reposta a falha no caso What If, com vínculo ao Estudo F (L02) e a ressalva de que um caso não generaliza. Saiu o "liberar uso recorrente".
- §6, limites: "±1 px" passou a "estimativa não calibrada", com o caminho de calibração (§15). Voltou "ajuda a distinguir".
- §7.1, resíduo: princípio reposto (pose repetida dá resíduo baixo, pose nova dá alto) e confundidores apresentados como limites. Limiar marcado como "calibração local", em vez de "histórica".
- §7.1, homografia: vale para três casos (plano, rotação pura, zoom), com a citação do OpenCV conferida e "pontos de conferência" explicados. Saiu "leitura progressiva do sensor".
- §7.1, teste 1: reescrito. A perspectiva muda razões; o que o 3D mantém é a coerência com uma câmera. "Câmera candidata" foi explicada.
- §7.1, teste 3: orientação do giro lento reposta como indício, com as exceções.
- §9: voltou o vínculo a `casos/what-if/estudo-C.md` e `evidencias/C/`. A mídia está fora do git por regra.
- §14: nota esclarece que o padrão v2.0 também é proposta.
- §15: reescrito em frases completas.
  - A tabela virou "tendências (não regras)", com uma coluna de exceções. Saíram recorte→infantil, desenho livre→comédia e as outras ligações estreitas.
  - "Piso de ruído" e as fases de r2/r3 foram explicados.
  - O controle geométrico foi explicado.
  - Fontes marcadas: OpenCV homografia conferida pelo GitHub oficial; calib3d não conferido.

**`producao-visual/referencias/estudos/casos/what-if/estudo-C.md`**
- Linha de contorno: "precisão estimada ±1 px, **não calibrada**".
- §9.3, item 1: o erro "3D mantém as razões exatas em perspectiva" foi corrigido com nota de correção datada.
- §9.4: a homografia também vale para rotação e zoom. As leituras de paralaxe continuam válidas e o plano 36 fica mais aberto.

**`producao-visual/referencias/estudos/estudo-D-roteiro-texto.md`**
- Cabeçalho: voltou "Proposta · Aguardando aprovação do usuário".
- Rótulos antigos repostos. O esquema v2.0 entrou como proposta não aprovada.
- §2, passo 6: voltou o script reprodutível `evidencias/D/analise_texto.py` (com os JSONs). `ritmo_texto.py` entrou como complemento ainda não calibrado.
- §2, passo 9: as duas linhas de base (sorteio e deslocamento circular), com exemplo numérico e a ressalva de correlação, não causa.
- §4.7: reposto por que usar sílabas/s, com ressalva e faixas "não conferido". Reposto "narração densa ≈ 1; observacional baixa" e explicado o que é a união de intervalos. Pausas aninhadas explicadas.
- §4.8: hipótese de 8–10 anos reposta como "inferido, não conferido", sem corte fixo.
- §4.14: fórmula car./s = ppm/60 × car./palavra, com o exemplo 14/21. Acrescentado o caso What If (cerca de 5,1 car./palavra, 212 ppm, cerca de 18 car./s, acima de 17; aproximado, transcrição não conferida). Avisado que o guia Netflix PT-BR não diz se espaço conta.
- §4.15, expansão PT/EN: hipótese reposta, marcada "não conferida", junto com a instrução de cronometrar.
- §9: voltou o vínculo a `casos/what-if/estudo-D.md` e `evidencias/D/`.
- §11.3: o script do caso primeiro, `ritmo_texto.py` só depois de calibrado.
- §11.7: "Integração concluída" foi revertido para "decidir com o usuário".
- §12: nota de que o padrão v2.0 também é proposta.
- §13: reescrito em frases completas.
  - Exemplo do numeral corrigido: "dois mil e vinte e seis" tem seis palavras.
  - Tabela com tendências e os limites Netflix 17/13 e 20/17.
  - `ritmo_texto.py` declarado AINDA NÃO CALIBRADO, com as funções, os limites (silêncio nas bordas, palavras encostadas) e as conferências feitas.
  - faster-whisper e W3C marcados "não conferidos".

**`ferramentas/ritmo_texto.py`**: copiado sem alteração da versão do GPT, conferido com `diff`. Pendência: incluí-lo em
`ferramentas/teste_calibracao.py` (arquivo de outro dono; não mexi).
