# Evidências dos testes em casos reais

_Índice gerado em 21/12/2026. Os resultados estão nos anexos de caso (`../casos/`); aqui ficam os arquivos que os sustentam. Vídeos ficam fora do git (regra do projeto)._

## C

- `C/C00_resumo_para_revisao.jpg`
- `C/C01_plano03_em_dois_quadro_a_quadro.jpg`
- `C/C02_plano03_rotacao_corpo_e_anilha.jpg`
- `C/C03_plano02_sombra_do_rosto_quadro_a_quadro.jpg`
- `C/C04_plano40_caminhada.jpg`
- `C/C05_plano47_juiz_bandeira.jpg`
- `C/C06_plano39_troca_de_foco_e_nevoa.jpg`
- `C/C07_mesmo_predio_planos_4_20_27_36.jpg`
- `C/C08_linha_e_nevoa_por_distancia_plano39_40.jpg`
- `C/C09_sombra_de_contato_planos_41_39.jpg`
- `C/C10_halo_claro_contorno_plano04.jpg`
- `C/C11_plano40_pernas_quadro_a_quadro.jpg`
- `C/C12_plano11_giz_em_dois.jpg`

## D

- `D/LEIAME.md`
- `D/analise_texto.py`
- `D/metricas_min1.json`
- `D/metricas_video_inteiro.json`
- `D/por_minuto_video_inteiro.json`
- `D/transcricao_video_inteiro_auto.txt`

## E

- `E/estilo_pontuar_v4.md`
- `E/estilo_stdout.txt`
- `E/medir_v4.py`
- `E/metricas_v4.csv`

## F

- `F/medir_preservacao_edicao-resultado.txt`
- `F/medir_preservacao_edicao.py`

## Conferência do pacote 2.10 do GPT (recebido em 22/12/2026)

_Texto do GPT, mantido com duas correções (marcadas em negrito na tabela): o script `D/analise_texto.py` e o modelo `padrao/estilo-modelo.npz` existem no repositório. Os links para `validacao/` e `RESULTADOS.html` apontam para a pasta do pacote, que fica fora do git por regra do projeto; o guia de execução está em `../revisoes/2026-12-22-gpt-v2.10/validacao/README.md`. Verificação da fusão: `../revisoes/2026-12-22-gpt-v2.10/verificacao.md`._

Os quatro anexos e o CSV de marcações foram fornecidos pelo usuário e estão preservados na [pasta do caso](../casos/what-if/CONFERENCIA.md). O [vídeo de origem](https://drive.google.com/file/d/1SEp0hQ2-MhhGTeh6045wIMSpGHTgZBsJ/view?usp=drive_link) foi consultado diretamente. Seu arquivo tem 301.898.568 bytes. A [assinatura do vídeo e dos pixels do primeiro minuto](../../../../validacao/what-if/tempo/conferencia.json) permite conferir a edição. A obra completa e os pesos dos modelos são externos ao ZIP.

| Estudo | Material incorporado | O que permanece sem repetição exata |
|---|---|---|
| [C](../casos/what-if/estudo-C.md) | Fonte conferida, marcações de 47 cortes, 48 imagens com índice, 1.752 pares internos aos planos e 50 pares na região do giz | Código de rastreio por personagem, máscaras, controles de pose e trajetórias da medição histórica de paralaxe |
| [D](../casos/what-if/estudo-D.md) | Transcrição local do minuto, medidas agregadas do vídeo integral, pausas e cruzamento com cortes | Nova execução do script histórico `D/analise_texto.py` (o script e os JSONs **estão** nesta pasta; o GPT não os reexecutou), dados originais de sílabas e confirmação humana das palavras |
| [E](../casos/what-if/estudo-E.md) | Pares de arquivo do juiz, elenco e Maru, medidas estruturais, cor, CLIP e controles de recompressão | Arquivo de caixas individuais dos atletas, pontuação com o modelo treinado (o arquivo **existe** no repositório em `padrao/estilo-modelo.npz`; o pacote do GPT não o trazia) e fichas individuais das avaliações anteriores |
| [F](../casos/what-if/estudo-F.md) | Medição externa à região editada nas três imagens da v4 e linha de base de reamostragem | Máscaras originais e registros completos de geração de todas as rodadas, inclusive variantes sem imagem identificada |

### Origem dos quadros

Os pacotes pacote-chatgpt-v4.zip e pacote-chatgpt.zip continham 48 e 39 JPEGs respectivamente. O [inventário](../../../../validacao/referencias/inventario.csv) identifica os 53 arquivos distintos por SHA-256, sem juntar imagens apenas porque os nomes coincidem. O quadro 31 da v4 é idêntico ao 24 da seleção inicial. A numeração com 48 planos é coerente com os anexos. O teste antigo de cinco controles não registrou o hash do quadro 31. Por isso, as duas versões foram testadas separadamente.

A pasta de referências originais sob producao-visual/recriacao/ guarda a seleção histórica v4. Para consultar o caso por tempo, prefira a [nova seleção indexada](../../../../validacao/what-if/quadros/indice.csv). As imagens fornecidas e os quadros extraídos integram o estudo privado.

### Origem das imagens editadas

As três imagens de 1672 × 941 foram recuperadas do acervo do projeto. Foram identificadas pelo conteúdo, pelas dimensões e pela comparação com os planos indicados nos anexos. O novo manifesto de integridade contém as assinaturas de cada arquivo. Não foi presumida equivalência exata com versões intermediárias não registradas.

| Arquivo disponível | Nome no pacote | Referência histórica |
|---|---|---|
| Juiz com bandeira vermelha no estádio.png | [juiz.png](../../../../validacao/what-if/edicoes/juiz.png) | Plano 47 |
| Quatro atletas na pista ao entardecer.png | [elenco.png](../../../../validacao/what-if/edicoes/elenco.png) | Plano 40 |
| Maru com braçadeiras de 1000 LB.png | [maru.png](../../../../validacao/what-if/edicoes/maru.png) | Plano 4 |

Os materiais sonoros S01 e S02 da base geral não integram esta calibração. A escuta desses exemplos continua pendente. A calibração técnica não substitui o padrão de identidade da produção nem a avaliação humana.
