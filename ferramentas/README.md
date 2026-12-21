# Ferramentas de desmontagem

PROPOSTA de 21/12/2026. A explicação completa do método está em
[`producao-visual/referencias/camadas-de-analise.md`](../producao-visual/referencias/camadas-de-analise.md).

## Instalar
```bash
apt-get install -y ffmpeg tesseract-ocr tesseract-ocr-por espeak-ng
pip install -r ferramentas/requirements.txt
```

## Usar
```bash
# 1. calibrar (sempre que mudar o ambiente ou o código): tem que dar 27/27
python3 ferramentas/teste_calibracao.py

# 2. extrair um vídeo (o vídeo em si fica fora do git)
python3 ferramentas/extrair.py video.mp4 producao-visual/desmontagem/<nome-do-video> --idioma pt

# 3. preencher producao-visual/desmontagem/<nome-do-video>/ficha.yaml

# 4. verificar a ficha: só aprova com 100% resolvido, evidência e conferência
python3 ferramentas/verificar_ficha.py producao-visual/desmontagem/<nome-do-video>/ficha.yaml --salvar
```

Opções do extrator:
- `--limiar 0.3`: sensibilidade da detecção de cortes (menor = mais cortes).
- `--sem-transcricao`: pula a transcrição.
- `--modelo-whisper small`: o modelo de transcrição (tiny, base, small, medium, large-v3).

## Arquivos
| arquivo | função |
|---|---|
| `extrair.py` | extração automática + verificação da própria extração + ficha pré-preenchida |
| `verificar_ficha.py` | checklist: completude, evidência, conferência, dependências, integridade; `--catalogo` gera o catálogo legível |
| `teste_calibracao.py` | vídeo sintético com gabarito + erros plantados na ficha |
| `calibracao-resultado.md` | último resultado da calibração |
