---
name: iniciar-projeto-audiovisual
description: Use quando começar qualquer projeto novo de vídeo ou produção audiovisual (animação 2D ou 3D, live action, comercial, explicativo, videoclipe, série, documentário, vídeo vertical, recriação de uma referência) — antes de roteirizar, gerar imagem, modelar, filmar ou montar. Também quando o pedido for "começar um projeto", "montar a estrutura", "analisar uma referência para recriar" ou "planejar a produção".
---

# Iniciar projeto audiovisual

Base aprovada pelo usuário em 21/12/2026 (Bíblia de produção audiovisual 1.1, Estudos A–F, catálogo de 94 itens,
métodos, padrão de estudo v2.0). Serve para **qualquer** estilo: nada aqui é "o ideal"; cada opção vale para um
estilo, um público e um destino.

**Princípio:** o projeto começa definido, com o teto de qualidade dito antes, as referências medidas e a verificação
planejada. Nada é produzido antes da ficha do projeto e da decisão do usuário sobre o caminho.

## Regras do projeto (copiar para o `CLAUDE.md` do projeto novo: `modelos/CLAUDE-projeto.md`)
1. **Teto antes.** Antes de começar um caminho, diga por escrito até onde ele chega em relação ao nível pedido. Se já
   sabe que não chega, diga e pare para o usuário decidir. Nunca entregue como avanço o que está abaixo do pedido.
2. **Compare com a referência e com o nível pedido**, nunca com a versão anterior ("ficou melhor" não é entrega).
3. **Quem aprova é o usuário.** Métrica nenhuma aprova; ela ordena, aponta e mede.
4. **Fontes primárias e citadas.** O que vem de memória é marcado "de memória, não conferido".
5. **Nenhum método vale sem calibração** contra respostas conhecidas (kit: `teste_calibracao.py`, 39/39).
6. **Toda decisão do usuário vai para `docs/DECISOES.md`** no mesmo dia, com a data e as palavras dele.
7. **Nada é gasto sem pedir** (créditos de geração, compras, contas).
8. **Arquivos grandes fora do git** (vídeo, áudio, quadros em massa); guarde análises e quadros-chave.

## Roteiro de início (nesta ordem)
| passo | o que fazer | onde |
|---|---|---|
| 1. Estrutura | criar `docs/DECISOES.md`, `docs/PROXIMA_SESSAO.md`, `CLAUDE.md` do projeto e copiar o kit (`kit/` → raiz do projeto) | `modelos/` |
| 2. Ficha do projeto | perguntar e registrar: objetivo, público, destino e formato, duração, estilo, referências, nível de qualidade pedido, recursos (pessoas, programas, placa de vídeo, orçamento, contas), prazo, direitos e marcas, acessibilidade | `modelos/ficha-do-projeto.md` |
| 3. Teto e caminhos | para cada camada (roteiro, imagem, personagem, cenário, som, montagem), listar os caminhos possíveis, o que é código, programa e artista, e o **teto de cada um**; o usuário escolhe | Estudo C §5–7, Estudo F §5–6, `recriacao-limites-e-linguagens.md`, `ferramentas-por-tarefa.md` |
| 4. Ambiente | conferir `ffmpeg`, Python com `kit/ferramentas/requirements.txt`; rodar `python3 ferramentas/teste_calibracao.py` (tem que dar 39/39) | kit |
| 5. Referências | se houver referência: extrair (`ferramentas/extrair.py VIDEO SAIDA`), **conferir os cortes a olho** (`cortes-conferidos.csv`), preencher a ficha de 94 itens e verificar (`ferramentas/verificar_ficha.py SAIDA/ficha.yaml`) | `metodo-de-desmontagem.md`, `catalogo-de-itens.md`, `camadas-de-analise.md` |
| 6. Como foi feito | hipótese principal e concorrentes por camada, com evidência e confiança | Bíblia (A, B), Estudo C §7.1 (cadência, paralaxe, 3D × 2D), Estudo D |
| 7. Plano de verificação | o que será medido, contra o quê, e quem aprova; protocolo de avaliação humana | Estudo E §8–9, §17 |
| 8. Registrar e parar | ficha, caminho escolhido e decisões em `docs/`; commit; só então produzir | — |

## Onde está cada assunto (leia só a parte necessária)
| pergunta | arquivo em `referencias/` |
|---|---|
| o que vale em qualquer produção; o que cada produção define | `biblia-1.1-base.md` §1–2 (início) |
| imagem: 30 fundamentos, decompor uma tomada, do problema à correção | `biblia-1.1-base.md`, Estudo A (§2–4) |
| som: 20 fundamentos, mixagem, loudness | `biblia-1.1-base.md`, Estudo B (§2–4) |
| personagens e cenários: construir, articular, animar, compor | `estudo-C-producao-personagens-cenarios.md` |
| roteiro, texto, narração, legenda | `estudo-D-roteiro-texto.md` |
| verificação, calibração, identidade de série | `estudo-E-verificacao-identidade.md` |
| limites e contornos de ferramentas de IA | `estudo-F-limites-ferramentas-ia.md` |
| o que medir e com qual ferramenta (94 itens) | `catalogo-de-itens.md`, `anexo-medicao.md`, `camadas-de-analise.md` |
| método de desmontagem; limites da recriação | `metodo-de-desmontagem.md`, `recriacao-limites-e-linguagens.md` |
| gerar imagem a partir de uma referência | `metodo-geracao-com-referencia.md` |
| ferramenta indicada por tarefa | `ferramentas-por-tarefa.md` |
| o que a base ainda não cobre (avisar o usuário) | `lacunas-da-base.md` |
| fazer um estudo novo com qualidade | `padrao-de-estudo.md` (v2.0, em vigor) |

As referências citam caminhos do projeto de origem (`casos/what-if/`, `evidencias/`): são exemplos de caso, não fazem
parte desta skill.

## Kit de ferramentas (`kit/`, copiar para a raiz do projeto novo)
| ferramenta | para quê |
|---|---|
| `ferramentas/extrair.py` | metadados, cortes, quadros-chave, áudio, transcrição, ficha de 94 itens |
| `ferramentas/verificar_ficha.py` | confere a ficha (evidência, conferência, duplicidade); `--catalogo` gera o catálogo |
| `ferramentas/comparar.py` | original × recriação (ritmo, cor, som, SSIM); nota parcial, não aprova |
| `ferramentas/verificar_identidade.py` | confere um vídeo contra um padrão de identidade (`identidade.yaml`) quando o projeto tiver um |
| `ferramentas/auditar_midia.py` | inventário de faixas, tempos reais de cada quadro (PTS) e curvas de loudness |
| `ferramentas/ritmo_texto.py` | palavras por minuto, cobertura de fala, pausas, caracteres por segundo |
| `ferramentas/teste_calibracao.py` | calibração com respostas conhecidas (39/39) |
| `producao-visual/modelos/checklist.yaml` | os 94 itens (o `extrair.py` e o `verificar_ficha.py` leem daqui) |

## Erros comuns (e o que fazer)
| erro | correção |
|---|---|
| começar a produzir antes da ficha e da escolha do caminho | voltar ao passo 2; registrar a decisão |
| prometer "nível de estúdio" com um caminho que não chega lá | dizer o teto no passo 3, antes de começar |
| tratar corte detectado como corte conferido | conferir os candidatos fracos a olho |
| usar uma métrica como aprovação | métrica ordena e mede; o usuário aprova (Estudo E) |
| gerar personagem recorrente como imagens soltas, plano a plano | personagem é construído uma vez e animado (Estudo C); imagem gerada serve a cenário e referência |
| fixar um parâmetro como "o certo" | dar as opções, com o estilo e o público de cada uma |
| citar de memória como se fosse fonte | marcar "de memória, não conferido" |

## Ao terminar o início
Atualize `docs/PROXIMA_SESSAO.md` (feito, onde parou, próximos passos, pendências), registre as decisões, faça commit
e push. A produção começa na sessão seguinte, a partir desses arquivos.
