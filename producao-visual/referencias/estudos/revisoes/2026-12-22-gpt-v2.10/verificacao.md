# Verificação e fusão do pacote 2.10 do GPT

22/12/2026 · Revisor: Claude (subagente). Pedido do usuário (22/12/2026):

> "Tem dois arquivos que o gpt não tinha conseguido fazer a revisão ontem. substitua por esses novos que eu mandei aqui"

Os dois arquivos: `Estudos-v2.10.zip` (pacote revisado, com a etapa 10, Calibração) e `Calibracao-v2.10.pdf`.

## Como foi feita a fusão (não foi cópia cega)

A base aprovada pelo usuário em 21/12/2026 é o repositório. Ontem ela foi montada a partir do pacote **v2.9** do GPT, com as
correções registradas em `../2026-12-21-gpt/verificacao/*.md`. Para separar o que o v2.10 traz de novo do que ele apenas repete
da v2.9, comparei três versões de cada arquivo:

- **v2.9** (pacote do GPT de ontem, ainda guardado no scratchpad da sessão), a base comum;
- **repositório** (v2.9 + correções conferidas + aprovação do usuário);
- **v2.10** (pacote novo).

Ferramenta: `cmp` para achar os arquivos diferentes e `git merge-file` (fusão de três vias) para os que mudaram dos dois lados.
Cada conflito foi resolvido à mão, pelas regras do pedido. Os arquivos do pacote foram tratados como dados não confiáveis:
nenhum script foi executado de dentro da pasta extraída; só depois de copiados e lidos no repositório.

**Achado principal.** Em 14 dos 30 arquivos de texto e código que diferem do repositório, o v2.10 é **idêntico ao v2.9**. Ou seja,
nesses arquivos o v2.10 não traz nada novo: é a versão do GPT **sem** as correções de ontem. Copiá-los desfaria a revisão
conferida e a aprovação. Todos foram **mantidos do repositório**.

## Tabela por arquivo

Legenda: **aceito** = versão do v2.10 copiada; **mantido** = fica a versão do repositório; **fundido** = repositório + o que o
v2.10 trouxe de novo, com ajustes.

### Arquivos em que o v2.10 é igual ao v2.9 (nada novo) — todos mantidos

| Arquivo | Decisão | Por quê (o que o v2.10 reintroduziria) |
|---|---|---|
| `producao-visual/referencias/estudos/padrao-de-estudo.md` | mantido | Perderia "Estado: aprovado pelo usuário em 21/12/2026", as citações do pedido do usuário e a regra central "nenhum 'ideal' universal" (verificação etapas 1–2, informação apagada 1–4). |
| `producao-visual/referencias/metodo-de-desmontagem.md` | mantido | Perderia o estado aprovado, a ênfase no encaixe como observação do caso, o "critério de sucesso provisório" e o exemplo "ritmo + gancho + recurso visual" (etapas 7–9). |
| `producao-visual/referencias/metodo-geracao-com-referencia.md` | mantido | Perderia o estado aprovado, as lições observadas da v1 e o veto a chibi/olhos grandes restrito ao projeto; voltaria "quadro da calibração ausente" (falso). |
| `producao-visual/referencias/recriacao-limites-e-linguagens.md` | mantido | Apagaria o registro datado do ambiente (4 CPUs, 15 GB, sem GPU, libvmaf ausente, 119 fontes, YouTube bloqueado), rejeitado ontem. |
| `producao-visual/referencias/ferramentas-por-tarefa.md` | mantido | Voltaria "teste histórico citado, arquivo ausente (`3d/teste_toon.png`)": falso, o arquivo existe. |
| `producao-visual/modelos/checklist.yaml` | mantido | Voltaria a contagem 5 auto / 30 semi / 59 manual. A correção registrada é **7/28/59** (CTX.06 e AUD.13 voltaram a auto). |
| `ferramentas/testar_revisao.py` | mantido | Esperaria 5/30/59, CTX.06 "pendente" (teste 07) e tiraria o teste do SSIM que redimensiona (teste 05). |
| `ferramentas/comparar.py` | mantido | Tiraria o redimensionamento do SSIM quando a proporção é a mesma (correção registrada). |
| `ferramentas/checar_integridade.py` | mantido | Tiraria a checagem 8c (controles da revisão, com `auditar_midia.py` e `ritmo_texto.py`). |
| `ferramentas/portao.py` | mantido | Tiraria "(ordena; não aprova)" e o aviso de data AAAA-MM-DD no modelo de aprovação (verificação E-7, E-8). |
| `ferramentas/verificar_ficha.py` | mantido | Apagaria a frase de abertura do catálogo ("Este catálogo é a lista de MEDIÇÃO da Bíblia…"), rejeitada ontem. |
| `producao-visual/referencias/estudos/montar_biblia.py` | mantido | Trocaria "Status: aprovado pelo usuário em 21/12/2026" por texto sem estado e apontaria para `REVISOES/` (não existe no repositório). |
| `producao-visual/referencias/catalogo-de-itens.md` | mantido (gerado) | Gerado a partir do checklist e de `verificar_ficha.py`; refeito pela checagem. |
| `producao-visual/referencias/estudos/anexo-medicao.md` | mantido (regenerado) | Gerado por `gerar_anexo_biblia.py` a partir do checklist do repositório. |

### Arquivos em que só o v2.10 mudou (o repositório estava igual ao v2.9) — aceitos

| Arquivo | Decisão | Por quê |
|---|---|---|
| `ferramentas/extrair.py` (1.1 → 1.3) | aceito | Melhoria real: tempo de cada amostra pelo PTS (antes "índice ÷ taxa", o problema que a própria Bíblia já apontava), quadro-chave escolhido **dentro** do plano, OCR pedindo TSV direto. Nenhuma correção de ontem é desfeita. Recalibrado aqui: **39/39**. |
| `ferramentas/teste_calibracao.py` | aceito | Falha explícita quando falta uma métrica ou o extrator/comparador quebra; recusa pasta já usada (antes apagava com `rmtree`). Compatível com `checar_integridade.py`, que passa uma pasta nova. |
| `ferramentas/teste_verificar_imagem.py` | aceito | Separa as cinco variantes numa função reaproveitável; recusa imagem ilegível; usa pasta temporária que se apaga. Mesmo critério 5/5. |
| `ferramentas/verificar_imagem.py` | aceito | Corrige um erro real: referência 0 com variante ≠ 0 aparecia como desvio de 0 %; agora sinaliza "indefinida". |
| `ferramentas/requirements.txt` | aceito | Acrescenta `av==19.1.0` (PyAV), exigido pelo extrator 1.3. Já instalado neste ambiente (19.1.0). |
| `ferramentas/calibracao-resultado.md` | substituído pela rodada daqui | Em vez de copiar o resultado do GPT (outro ambiente, com links para `validacao/` fora do git), gravei o resultado da rodada feita aqui em 22/12/2026 (39/39). |

### Arquivos que mudaram dos dois lados — fundidos

| Arquivo | Decisão | O que entrou do v2.10 | O que ficou do repositório / foi rejeitado |
|---|---|---|---|
| `estudos/biblia-1.1-base.md` | fundido | Uma nota curta sobre a nova calibração; no passo 2 da reconstrução por pontos, o registro de PTS/intervalo no `visual.json` e o exemplo dos 6 px em 0,6 s × 0,2 s; a frase "o extrator atual ainda usa índice ÷ taxa" virou histórico (1.1 → 1.3). | Cabeçalho com "aprovado pelo usuário em 21/12/2026" e o parágrafo "Como usar esta edição". **Rejeitado de novo:** "A autorização editorial cobre as correções desta revisão" e as remissões a `LEIA-ME.md`/`REVISOES/` na raiz (falsas no repositório; rejeitadas ontem, etapa 2). Mantida a estrutura em 4 passos (o v2.10 trazia o parágrafo único antigo). |
| `estudos/estudo-C-producao-personagens-cenarios.md` | fundido | §9: a conferência do caso (7 planos de 1 a 3 quadros; recorte de 41 planos com **mais de** três quadros; seleção de quadros que invadia o plano seguinte nos planos 5, 6, 21, 22 e 43; regra de escolher o quadro do meio dentro do intervalo; limite da inferência). Critério 6: "repetição parcial". | Cabeçalho aprovado; vínculo ao anexo e a `evidencias/C/`. O "cumprido" do critério 6 ficou, com a repetição parcial do 2.10 ao lado. |
| `estudos/estudo-D-roteiro-texto.md` | fundido | §7: contagens da nova transcrição (157 palavras; 159 e 158 entradas) e a sensibilidade dos cortes dentro de palavras à margem (16/15/11/4 de 47). | Cabeçalho aprovado; vínculo ao script `evidencias/D/analise_texto.py`. |
| `estudos/estudo-E-verificacao-identidade.md` | fundido | C11: "47 cortes aceitos e seis rejeições em 53 candidatos" (antes "lista de 48 cortes", **erro nosso**: 48 é o número de planos). Novas §5.1 (53 quadros de arquivo) e §5.2 (48 quadros com tempos conferidos). §7: SSIM do juiz 0,963 no quadro × 0,669 na cabeça; correção "9 de 47 cortes" no anexo. | Cabeçalho "Edição 0.2" e linha "Estado: aprovado"; vínculo ao anexo e a `evidencias/E/`. Marquei que `validacao/` fica fora do git. |
| `estudos/estudo-F-limites-ferramentas-ia.md` | fundido | §9: medição fora da área editada nas três imagens v4 (3,93 / 4,64 / 8,12 níveis; vermelho +7,11 e verde +9,45 no Maru) contra o controle de reamostragem. | Cabeçalho aprovado; vínculo ao anexo; imagens v5 ausentes (já registrado). |
| `estudos/evidencias/README.md` | fundido | Seção nova com o quadro "material incorporado × o que não foi repetido", a origem dos quadros e das imagens editadas. | Índice dos arquivos de evidência mantido. **Corrigidos dois "ausentes" falsos:** o script `D/analise_texto.py` está na pasta (o GPT só não o reexecutou) e o modelo treinado existe em `padrao/estilo-modelo.npz`. |
| `referencias/camadas-de-analise.md` | fundido | Tabela do extrator 1.3 (PyAV, PTS, quadro-chave no meio do plano, movimento em pixels entre amostras); parágrafo da conferência 2.10. | Estado aprovado; o registro "27/27 em duas rodadas seguidas; 39/39" (o v2.10 o trocava por um link para `validacao/`, fora do git); título da seção 4. |
| `ferramentas/README.md` | fundido | Parte sobre o pacote 2.10 e as ferramentas novas; número real do detector (47 de 53). | Comandos de instalação (`apt-get`, `pip`) que o v2.10 apagava; placeholders `<nome-do-video>`; seção "Mudanças da revisão de 21/12/2026 — aprovado pelo usuário"; calibração por `teste_calibracao.py` (39/39). |
| `referencias/biblia-producao-audiovisual-1.1.md` | regenerado | Gerado por `montar_biblia.py` a partir das partes fundidas. | — |

### Arquivos novos copiados

| Arquivo | Observação |
|---|---|
| `ferramentas/calibrar_pacote.py`, `conferir_edicoes.py`, `conferir_planos.py`, `conferir_roteiro.py`, `testar_lote_imagem.py`, `testar_planos_conferidos.py`, `testar_tempo.py`, `transcrever_referencia.py`, `verificar_pacote.py` | Lidos antes de copiar: sem acesso à rede além do download do Whisper/CLIP (com revisão e SHA-256 fixos), sem `shell=True`, sem apagar arquivos. Leem a pasta `validacao/` do pacote, que fica fora do git: no repositório são registro do método e **não rodam sozinhos**. Não foram executados. |
| `ferramentas/requirements-calibracao.txt`, `requirements-estilo.txt` | Copiados com um **aviso no topo**: não instalados nem conferidos aqui; `httpx2` e `httpcore2` têm nome diferente dos pacotes usuais (este ambiente já os tem, 2.13.1, como dependência; origem não conferida); o `torch` vem de `download-r2.pytorch.org` (não conferido). |
| `estudos/casos/what-if/CONFERENCIA.md` | Relatório do GPT sobre os anexos C–F, com uma nota de cabeçalho (links fora do git; números conferidos contra os CSV, não reexecutados; o modelo de estilo existe em `padrao/`). |
| `estudos/casos/what-if/cortes-conferidos.csv` | **Idêntico** (mesmo MD5) ao arquivo do usuário em `producao-visual/desmontagem/what-if-1000-pound-weights-min1/`. 47 "sim" e 6 "não". |
| `revisoes/2026-12-22-gpt-v2.10/relatorios-do-gpt/01…10-*.md` | Relatórios do GPT, sem alteração. |
| `revisoes/2026-12-22-gpt-v2.10/relatorios-do-gpt/LEIA-ME-do-pacote-gpt.md` | `LEIA-ME.md` do pacote, sem alteração. |
| `revisoes/2026-12-22-gpt-v2.10/validacao/README.md` | Guia de execução do GPT, como referência. O resto de `validacao/` (21 MB, com 4 MP4) **não** entra no git. |

**Não entraram no git:** `Calibracao-v2.10.pdf`, todos os `.mp4`, `RESULTADOS.html`, `SHA256SUMS.txt`, a pasta `validacao/`
(menos o README). Iguais ao repositório e por isso sem mudança: `auditar_midia.py`, `ritmo_texto.py`, `animar.py`, `compor.py`,
`estilo.py`, `ficha_visual.py`, `mascara_personagem.py`, `revisar_deriva.py`, `revisor_gpt.py`, `verificar_identidade.py`,
`gerar_anexo_biblia.py`, a Bíblia 1.0, `padrao-de-estudo-v1.md`, `revisao-biblia-1.0.md`, o prompt de revisão, os quatro anexos
de caso e os 48 quadros de `referencias-originais/`.

## Erros do v2.10 rejeitados

1. **Reversão das correções de ontem** nos 14 arquivos em que o v2.10 = v2.9 (tabela acima): estado aprovado e citações do
   usuário, regra "nenhum ideal", 7/28/59, teste 07, SSIM que redimensiona, frase do catálogo, ambiente datado, `teste_toon.png`
   "ausente", lições da v1, checagem 8c, avisos do portão.
2. **"A autorização editorial cobre as correções desta revisão"** (Bíblia, parágrafo novo do v2.10). Não há registro disso;
   já tinha sido rejeitado ontem. A aprovação que vale é a do usuário em `docs/DECISOES.md`.
3. **Remissões a `LEIA-ME.md` e `REVISOES/` "na raiz"** e o link de `montar_biblia.py` para `REVISOES/`: não existem no
   repositório (os relatórios ficam em `revisoes/…/relatorios-do-gpt/`).
4. **"Script histórico analise_texto.py" e "modelo treinado estilo-modelo.npz" como material que falta** (evidências e
   CONFERENCIA §4): os dois existem no repositório. Mantidos como "não reexecutado pelo GPT", não como ausentes.
5. **Apagar a instalação (`apt-get`/`pip`) do `ferramentas/README.md`** e o registro "27/27 em duas rodadas" de
   `camadas-de-analise.md`: informação útil apagada sem motivo; reposta.

## Etapa 10 (Calibração): o que mudou e o que foi conferido

**O que mudou.** O GPT recebeu o vídeo original e os anexos e refez as medidas do caso What If. As mudanças de método:
extrator 1.3 (tempo pelo PTS, quadro-chave dentro do plano, OCR por TSV direto), testes que falham quando falta uma métrica,
verificador de imagem com referência zero tratada, ferramentas de conferência e ambientes fixados. As mudanças de conteúdo:
os números novos nas §9/§7 dos Estudos C–F, as §5.1–5.2 do Estudo E e o relatório `CONFERENCIA.md`.

**Conferido aqui (22/12/2026):**

| Afirmação (relatório 10 e PDF) | Como conferi | Resultado |
|---|---|---|
| Calibração audiovisual 39/39 | Rodei `teste_calibracao.py` do 2.10 com o extrator 1.3, numa pasta nova | **39/39** aqui (aderência da cópia 98, SSIM mín. 0,988; o GPT teve 95 e 0,989 noutro ambiente) |
| Calibração do verificador de imagem 5/5 (plano 31) | `checar_integridade.py --completo`, item 8b | ver "Checagens" abaixo |
| 47 cortes aceitos, 6 rejeitados, 53 candidatos | Contei o CSV | 47 "sim", 6 "não", 53 linhas. Precisão 47/53 = 88,68 %; só brilho 38/47 = 80,85 % (aritmética confere) |
| 48 planos, 7 com 1 a 3 quadros; 41 com **mais de** três | Calculei as durações a 30 qps a partir do CSV | 7 planos (5, 6, 12, 13, 21, 22, 43). O anexo C dizia "41 planos com 3 quadros ou mais": o GPT está certo, o plano de 3 quadros estava nos dois grupos |
| Anexo E "9 de 48 cortes" deve ser "9 de 47" | 48 planos = 47 cortes; o CSV tem 47 | Confere. 38/47 = 80,85 % ≈ "revocação ≈ 81 %" do anexo |
| 228/240 respostas específicas e 238/240 decisões gerais (48 quadros) | Contei `validacao/what-if/quadros/controle_48.csv` | 228 e 238. Desvios: 2 recortes leves (planos 5 e 23), 3 clareamentos, 7 achatamentos = 12; bate com o PDF ("dez" fortes por outra medida + 2 leves) |
| 252/265 e 263/265 (53 imagens de arquivo) | Contei `validacao/lote.csv` | 252 e 263; leves 51/53, saturação 53, brilho 48, achatada 48, contorno 52; 11 fortes só por outra medida (5+5+1) |
| Plano 22: brilho 201,3 → 229,7, +14 %, tolerância 20 % | Linha do `lote.csv` | Confere |
| Cortes dentro de palavras 16/15/11/4 de 47 com margem 0/30/50/100 ms; tempo elegível 70,40/54,53/44,37/23,40 % | `validacao/what-if/medidas/margens.csv` e aritmética | Confere com o CSV do pacote |
| 2.532 palavras em 14 min 52 s = 170,3 por minuto | Aritmética (891,855 s) | 2.532 ÷ 14,864 min = 170,3. Confere |

**Não conferido (depende do vídeo original ou de execução que não fiz):** a detecção dos 53 candidatos pelo extrator no vídeo
real; a transcrição Whisper (157 palavras, 209,6/223,0 ppm); os SSIM/PSNR/ΔE/CLIP do Estudo E (0,963 × 0,669 etc.); as diferenças
fora da área editada do Estudo F (3,93 / 4,64 / 8,12); o ensaio de cadência variável (35/35, 18/18); as ferramentas novas de
conferência. O vídeo original não está neste ambiente. Esses números ficam como **medidos pelo GPT, conferidos só contra os
próprios CSV do pacote**.

**O PDF `Calibracao-v2.10.pdf`** (2 páginas, aberto com a ferramenta Read). Afirma: 39/39 testes com gabarito; 47/47 cortes
reencontrados; 48/48 quadros no plano correto; tabela de detecção (38/38, 100 %, 80,85 %; 53/47, 88,68 %, 100 %); plano 5 contém
os quadros 192–193 e o 194 já é do plano 6; 228/240 controles, 192 alterações fortes rejeitadas, dez por outra medida, dois recortes
leves rejeitados; SSIM 0,963 × 0,669 no juiz; 157 palavras no minuto, 2.532 no vídeo (170,3/min); tabela das margens 0/30/50 ms.
Tudo isso é coerente com o relatório 10, com o `CONFERENCIA.md` e com os CSV do pacote (tabela acima). O PDF não traz informação
que não esteja nos arquivos de texto. Ele **não** entra no git.

## Avisos para o usuário

- Os links de `CONFERENCIA.md` e de partes dos Estudos E e das evidências apontam para `validacao/` e `RESULTADOS.html`, que ficam
  fora do git. Para abri-los, é preciso o ZIP do pacote.
- As ferramentas novas de conferência só rodam com a pasta `validacao/` do pacote presente.
- Antes de instalar `requirements-calibracao.txt` ou `requirements-estilo.txt`, conferir os nomes `httpx2`/`httpcore2` e o link do `torch`.
- `auditar_midia.py` continua marcado como não calibrado pela regra 3 nos textos (situação de ontem, não mexida aqui).
- O texto dos anexos de caso (`casos/what-if/estudo-*.md`) não foi alterado; as correções do 2.10 sobre eles (9 de 47; "mais de
  três quadros") ficaram registradas nos Estudos e no `CONFERENCIA.md`.

## Checagens (rodadas da raiz do repositório, 22/12/2026)

| Comando | Resultado |
|---|---|
| `python3 producao-visual/modelos/gerar_anexo_biblia.py` | OK: 94 itens; `anexo-medicao.md` sem mudança (checklist do repositório, 7/28/59) |
| `python3 producao-visual/referencias/estudos/montar_biblia.py` | OK: Bíblia 1.1 remontada (3308 linhas); as 8 marcas "aprovado pelo usuário em 21/12/2026" continuam lá |
| `python3 ferramentas/testar_revisao.py` | OK: 7/7 grupos (01 a 07), com o extrator 1.3 |
| `python3 ferramentas/checar_integridade.py --completo` (antes do commit) | 12/13: só falhou "2a. nada sem commit", como esperado antes do commit. 8a calibração 39/39; 8b verificador de imagem 5/5; 8c controles da revisão 7/7. Aviso (não bloqueia): `PROXIMA_SESSAO.md` não mudou nos últimos 5 commits |

A checagem 2a só passa com tudo commitado; por isso ela é rodada de novo logo depois do commit e do push desta fusão.
