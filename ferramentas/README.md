# Ferramentas de desmontagem

De 21/12/2026, aprovado pelo usuário em 21/12/2026. A explicação completa do método está em
[`producao-visual/referencias/camadas-de-analise.md`](../producao-visual/referencias/camadas-de-analise.md).

## Instalar
```bash
apt-get install -y ffmpeg tesseract-ocr tesseract-ocr-por espeak-ng
pip install -r ferramentas/requirements.txt
```

**Pacote 2.10 do GPT (recebido em 22/12/2026).** O guia de execução do GPT
([`revisoes/2026-12-22-gpt-v2.10/validacao/README.md`](../producao-visual/referencias/estudos/revisoes/2026-12-22-gpt-v2.10/validacao/README.md))
descreve o ambiente Python 3.13, os programas de sistema e a execução com o modelo Whisper local. `requirements-calibracao.txt`
fixa o ambiente da rodada do GPT; `requirements-estilo.txt`, o da conferência com CLIP. **Antes de instalar esses dois arquivos,
leia o aviso no topo deles** (há nomes de pacote não conferidos). A pasta `validacao/` do pacote fica fora do git.

## Usar
```bash
# 1. calibrar (sempre que mudar o ambiente ou o código): tem que dar 39/39 (conferido de novo em 22/12/2026 com o extrator 1.3)
python3 ferramentas/teste_calibracao.py
# alternativa do pacote 2.10 (só com a pasta validacao/ do pacote presente na raiz): python3 ferramentas/calibrar_pacote.py --lote

# 2. extrair um vídeo (o vídeo em si fica fora do git)
python3 ferramentas/extrair.py video.mp4 producao-visual/desmontagem/<nome-do-video> --idioma pt

# 3. preencher producao-visual/desmontagem/<nome-do-video>/ficha.yaml

# 4. verificar a ficha: conferência estrutural de preenchimento e referências. A validade requer revisão de conteúdo
python3 ferramentas/verificar_ficha.py producao-visual/desmontagem/<nome-do-video>/ficha.yaml --salvar

# 5. comparar a recriação com o original (aceita vídeos ou pastas já extraídas)
python3 ferramentas/comparar.py original.mp4 recriacao.mp4 producao-visual/recriacao/<nome>/comparacao --idioma pt

# 6. conferir se um vídeo está dentro do padrão de identidade (padrao/identidade.yaml)
python3 ferramentas/verificar_identidade.py video.mp4 saida/ --idioma pt
```

Opções do extrator:
- `--limiar 0.15` e `--limiar-cor 0.3` controlam a detecção de cortes. No primeiro minuto de What If, 47 de 53 candidatos foram aceitos (6 falsos, cerca de 11%); nenhum corte da lista conferida ficou de fora. O arquivo de conferência cobre os candidatos dessa operação. Reveja os limiares em material novo.
- `--cortes-conferidos arquivo.csv`: usa a lista de cortes conferida por pessoa (colunas `tempo`, `conferido`) para dividir os planos.
- `--sem-transcricao`: pula a transcrição.
- `--modelo-whisper small`: o modelo de transcrição (tiny, base, small, medium, large-v3).

## Conferência de um caso real

A versão 1.3 do extrator (pacote 2.10, 22/12/2026) usa os tempos de apresentação (PTS) e seleciona quadros-chave dentro dos limites dos planos. O [guia de execução do GPT](../producao-visual/referencias/estudos/revisoes/2026-12-22-gpt-v2.10/validacao/README.md) inclui os comandos de `conferir_planos.py`, `transcrever_referencia.py`, `conferir_roteiro.py`, `conferir_edicoes.py` e `testar_planos_conferidos.py`. Os dados informados em `--cortes-conferidos` definem a divisão dos planos. A detecção automática permanece em `visual.json`. Essas ferramentas de conferência (`conferir_*.py`, `testar_lote_imagem.py`, `testar_planos_conferidos.py`, `transcrever_referencia.py`, `verificar_pacote.py`) leem arquivos da pasta `validacao/` do pacote, que fica fora do git: no repositório elas servem de registro do método, não rodam sozinhas.

## Arquivos
| arquivo | função |
|---|---|
| `extrair.py` | extração automática + verificação da própria extração + ficha pré-preenchida |
| `verificar_ficha.py` | checklist: completude, evidência, conferência, dependências, integridade; `--catalogo` gera o catálogo legível |
| `comparar.py` | original × recriação: ritmo, som, cor (ΔE2000), SSIM, texto, fala, encaixe; nota de aderência, pares de planos, curvas, vídeo lado a lado |
| `verificar_identidade.py` | vídeo novo × `padrao/identidade.yaml` + referências-ouro |
| `mascara_personagem.py` | recorta personagens desenhados pelo contorno fechado (o cenário 3D quase não tem linha) |
| `compor.py` | junta placa de fundo + personagens e integra com medidas do original (desfoque do fundo, cor da linha, luz e croma, sombra de contato); relatório contra a referência |
| `estilo.py` | estilo aprendido (CLIP + exemplos): **ordena** variantes e aponta o quadrante que foge; calibrado contra vazamentos; NÃO aprova sozinho |
| `ficha_visual.py` | por plano: cor e espessura da linha, nº de tons, cor de sombra e de luz, recortes 1:1 e desenho de linhas |
| `portao.py` | portão de entrega: regras do padrão + estilo (informativo) + aprovação humana registrada; registra a entrega |
| `revisar_deriva.py` | tendência das últimas entregas contra a referência-ouro: pega a deriva lenta |
| `animar.py` | (uso mínimo: montagem) animação 2,5D por código a partir de um YAML de cenas: camadas com paralaxe, câmera (zoom, pan, tremor), linhas de velocidade, borrão/chicote, quadro de impacto, clarão, névoa, brilho, reflexo de lente, grão, fusão |
| `verificar_imagem.py` | **NÃO VALIDADA contra o olho do usuário (deu ok para imagens que ele reprovou): use só como indício.** Imagem gerada × quadro de referência: estilo medido (brilho, saturação, contraste, sombreamento, detalhe, contorno, paleta) e o que pedir para corrigir |
| `calibrar_pacote.py` | Cria uma pasta nova e executa a revisão, o teste temporal e as calibrações. A opção `--lote` inclui a série descritiva de 265 controles. |
| `testar_tempo.py` | Valida tempos de apresentação, lacuna na sequência e corte conhecido com cadência variável. |
| `testar_lote_imagem.py` | Verifica 87 entradas, compara 53 imagens distintas e grava uma linha por controle. |
| `teste_verificar_imagem.py` | calibração do `verificar_imagem.py` com alterações conhecidas de um quadro original (5/5) |
| `teste_calibracao.py` | vídeo sintético com gabarito, erros plantados na ficha, variante com diferenças conhecidas, padrões de teste |
| `calibracao-resultado.md` | último resultado da calibração |

## Mudanças da revisão de 21/12/2026 (GPT, conferida) — aprovado pelo usuário em 21/12/2026

A partir da raiz, execute `python ferramentas/testar_revisao.py` para os controles locais de Python, YAML e FFmpeg. Requer NumPy e PyYAML, FFmpeg/FFprobe com ebur128 e FFV1. Não executa a calibração completa nem baixa modelos. A calibração completa (39/39 e 5/5) continua sendo feita por `checar_integridade.py --completo`. As versões de requirements.txt foram preservadas como registro do ambiente de origem, sem confirmação integral de instalação.
`calibracao-resultado.md` guarda a última rodada feita neste repositório; a rodada do GPT para o pacote 2.10 está registrada em
`producao-visual/referencias/estudos/revisoes/2026-12-22-gpt-v2.10/verificacao.md`.

- **Ferramentas novas, ainda não calibradas pela regra 3 do projeto:** `auditar_midia.py` e `ritmo_texto.py`.
- `python ferramentas/auditar_midia.py VIDEO --audio 0 > auditoria.json` usa a primeira faixa de áudio. Sem --audio lista fluxos e tempos. Pode gerar relatório grande.
- `ritmo_texto.py` é uma biblioteca local. A ficha usa a união dos intervalos de palavras disponíveis. A ferramenta não identifica falantes.
- `comparar.py` deixa LRA fora da pontuação por padrão. Se a aplicação justificar, use um YAML com `avaliar_lra: true` no argumento --tolerancias. A nota cobre apenas medidas disponíveis. Não compare notas com conjuntos ou pesos diferentes.
- Para portao.py, usar nova pasta por versão e fornecer padrao/identidade.yaml do projeto.  Um diagnóstico de estilo indisponível deve constar como tal.
- `checar_integridade.py` roda no repositório completo; `testar_revisao.py` roda também num pacote só com os arquivos base.
