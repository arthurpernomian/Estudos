# Como consultar e repetir a calibração

**Para ler, basta extrair o ZIP e abrir [RESULTADOS.html](../RESULTADOS.html).** A página usa arquivos locais. Para conferir as medidas da obra, veja o [relatório de What If](../producao-visual/referencias/estudos/casos/what-if/CONFERENCIA.md). Os comandos são para quem for repetir ou adaptar os testes.

## 1. Instalação

O ambiente usado foi Linux x86-64, Python 3.13.5 e FFmpeg 7.1.6. No Windows, os comandos pressupõem uma distribuição Debian compatível no WSL. A execução nativa do Windows não foi testada. Use uma pasta de trabalho com o pacote extraído. Rode os comandos na pasta que contém LEIA-ME.md. O ambiente Python fica fora dela.

```bash
sudo apt-get install ffmpeg espeak-ng tesseract-ocr tesseract-ocr-por tesseract-ocr-eng fonts-dejavu-core python3.13 python3.13-venv
python3.13 -m venv ../ambiente-estudos
source ../ambiente-estudos/bin/activate
python -m pip install -r ferramentas/requirements-calibracao.txt
python ferramentas/verificar_pacote.py
python ferramentas/calibrar_pacote.py --lote
```

O último comando cria uma pasta nova, confere o inventário de imagens, executa os sete grupos de revisão, o ensaio temporal, as 39 verificações do vídeo de controle e os cinco testes de cada versão do plano 31. A opção `--lote` acrescenta a medição descritiva dos 53 JPEGs arquivados. A saída do lote registra as divergências mesmo quando o programa termina com sucesso.

O [registro do ambiente](ambiente.json) guarda as versões e assinaturas do [Whisper small](https://huggingface.co/Systran/faster-whisper-small/tree/536b0662742c02347bc0e980a01041f333bce120). A primeira execução pode baixar os pesos. Com o modelo já disponível, use `--offline`. Para indicar uma cópia local, defina `WHISPER_MODEL` com o caminho absoluto da pasta que contém model.bin, tokenizer.json, vocabulary.txt e config.json. A pasta dos pesos fica fora do ZIP.

## 2. Caso real

Use o [MP4 fornecido](https://drive.google.com/file/d/1SEp0hQ2-MhhGTeh6045wIMSpGHTgZBsJ/view?usp=drive_link). Salve-o como `whatif.mp4` na pasta acima da raiz do pacote. O SHA-256 da fonte é `4ac47f4b1ddb0d62d7f4b97a13aee3c571d30e9114c3567635187646c8edf76c`. Os cálculos completos requerem espaço para o recorte sem perda dos pixels decodificados, que ocupa cerca de 832 MB, além dos ambientes e resultados.

```bash
set -e
VIDEO="$(realpath ../whatif.mp4)"
CASO="producao-visual/referencias/estudos/casos/what-if"
SAIDA="$(mktemp -d ../caso-XXXXXX)"
MINUTO="$SAIDA/min1.mp4"
ffmpeg -nostdin -v error -threads 4 -i "$VIDEO" -t 60 -map 0:v:0 -map 0:a:0 -c:v libx264 -crf 0 -preset ultrafast -pix_fmt yuv420p -threads:v 4 -video_track_timescale 30000 -c:a alac -map_metadata -1 "$MINUTO"
python ferramentas/extrair.py "$MINUTO" "$SAIDA/extracao" --idioma en --cortes-conferidos "$CASO/cortes-conferidos.csv"
python ferramentas/conferir_planos.py "$VIDEO" "$MINUTO" "$SAIDA/tempo"
python ferramentas/transcrever_referencia.py "$VIDEO" "$SAIDA/inteiro.json"
python ferramentas/conferir_roteiro.py "$VIDEO" "$MINUTO" "$SAIDA/extracao" "$SAIDA/inteiro.json" "$SAIDA/medidas"
OMP_NUM_THREADS=1 python ferramentas/testar_planos_conferidos.py "$VIDEO" "$SAIDA/medidas/quadros_chave.csv" "$SAIDA/quadros"
```

O arquivo `inteiro.json` é intermediário. O pacote inclui os resultados por minuto e a transcrição do primeiro minuto. Os controles de saturação, brilho, gradiente e contorno medem se houve alerta na dimensão prevista. O recorte leve deve ser aceito. Cada seleção tem sua própria tabela.

| Pergunta | Evidência |
|---|---|
| Qual quadro usar agora? | [Índice dos 48 planos](what-if/quadros/indice.csv) e [folha de contato](what-if/extracao/folha-de-contato.jpg) |
| Quais decisões divergiram? | [12 casos da seleção conferida](what-if/quadros/divergencias.csv) e [13 casos do arquivo anterior](divergencias.csv) |
| Que alterações o detector encontrou? | [Cortes e rótulos](what-if/medidas/cortes.csv), [medições de tempo](what-if/medidas/resultados.json) e [linha do tempo](what-if/extracao/linha-do-tempo.png) |
| O que houve no ensaio sintético? | [Relatório](../ferramentas/calibracao-resultado.md), [cópia](comp-igual/comparacao.md) e [alterações deliberadas](comp-diferente/comparacao.md) |

## 3. Medidas de imagem dos anexos E e F

Para a conferência de CLIP, usamos um ambiente isolado de CPU, com [dependências próprias](../ferramentas/requirements-estilo.txt). A lista fixa os pacotes para Linux x86-64 e CPython 3.13. O arquivo [open_clip_model.safetensors](https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K/blob/1a25a446712ba5ee05982a381eed697ef9b435cf/open_clip_model.safetensors) tem SHA-256 `ac4f8c4b88af6d963118cbf40ad93176d092abbedfcb752601ae1866352656e6`. Coloque-o acima da pasta do pacote para usar o comando abaixo. A opção `--sem-clip` substitui `--pesos` quando a comparação desejada é apenas estrutural e de cor.

```bash
python3.13 -m venv ../ambiente-estilo
../ambiente-estilo/bin/python -m pip install -r ferramentas/requirements-estilo.txt
../ambiente-estilo/bin/python ferramentas/conferir_edicoes.py ../comparacao-v4 --pesos ../open_clip_model.safetensors
```

Em E, o redimensionamento usa INTER_AREA. A semelhança estrutural usa tons de cinza, janela gaussiana de 11 × 11, desvio 1,5, K1 de 0,01, K2 de 0,03 e covariância populacional. A distância de cor é a média de ΔE2000 por pixel. O cosseno é calculado nos vetores da imagem inteira ou do recorte, conforme a linha. Em F, a interpolação Lanczos e as caixas estão descritas na tabela de preservação. Os comandos medem arquivos existentes, sem enviar as imagens a serviços externos.

## Registros

Os caminhos internos dos resultados representam a execução original. Para distribuição, abreviamos os caminhos temporários dos registros do teste sintético e atualizamos o hash do campo de metadados na ficha correspondente. Na extração real, `filme/min1.mp4` e `upload/cortes-conferidos.csv` são os nomes usados durante a execução. O recorte pode ser refeito com o comando acima, e o CSV original está na pasta do caso. As duas fichas mantêm os itens de revisão humana pendentes.
