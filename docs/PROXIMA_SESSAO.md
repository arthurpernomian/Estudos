# Próxima sessão — estado atual

_Última atualização: 21/12/2026_

## Feito
- Estrutura do repositório, `CLAUDE.md`, registro de decisões.
- Método geral (todo → partes → todo): `producao-visual/referencias/metodo-de-desmontagem.md` (proposta).
- Catálogo de 94 itens em 7 camadas, com forma de extração e correlações:
  `producao-visual/modelos/checklist.yaml` (fonte única) → `producao-visual/referencias/catalogo-de-itens.md` (gerado).
- Explicação completa (camadas, extração, correlações, 4 níveis de verificação, limites, fontes):
  `producao-visual/referencias/camadas-de-analise.md` (proposta).
- Ferramentas em `ferramentas/`: `extrair.py`, `verificar_ficha.py`, `teste_calibracao.py`.
  Calibração: **27/27 ok** em 2 rodadas (`ferramentas/calibracao-resultado.md`).
- Regra de fontes e métodos proposta no `CLAUDE.md`.
- Limites da recriação, linguagens por uso e meus gargalos (com soluções):
  `producao-visual/referencias/recriacao-limites-e-linguagens.md` (proposta).

## Onde parou
- Tudo acima está como PROPOSTA; o usuário ainda não aprovou nada.
- Nenhum vídeo real analisado ainda.

## Próximos passos
1. Usuário aprovar ou ajustar: método, catálogo, regra de fontes.
2. Primeiro vídeo real: extrair, preencher a ficha e verificar.
3. Fazer o gabarito humano desse vídeo (cortes marcados à mão) para calibrar em vídeo real.
   A calibração atual é sintética e não mede falsos positivos.
4. Conferir os links das fontes (ainda não abertos).
5. Construir `ferramentas/comparar.py` (original × recriação: cortes, BPM, loudness, ΔE de cor, SSIM, vídeo lado a lado), se aprovado.

## Ambiente (container novo precisa reinstalar)
Fatos verificados: sem GPU, 4 CPUs, 15 GB RAM, Node 22 presente, Blender ausente,
YouTube bloqueia download (pede login) → o usuário envia o arquivo.
```
apt-get install -y tesseract-ocr tesseract-ocr-por espeak-ng
pip install -r ferramentas/requirements.txt
```
O modelo do Whisper (small) é baixado do Hugging Face no primeiro uso.

## Pendências
- Aprovações acima.
