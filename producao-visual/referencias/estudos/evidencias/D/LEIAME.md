# Evidências do Estudo D (roteiro e texto) — 21/12/2026

| Arquivo | O que é | Como refazer |
|---|---|---|
| `analise_texto.py` | Métricas de texto (ppm, frases, pausas, sílabas, Flesch, números, pronomes) e alinhamento corte × palavra com linha de base aleatória (1000 sorteios, semente 1) | `python3 -I analise_texto.py <transcricao.json> [planos.csv] <t_ini> <t_fim>` |
| `metricas_min1.json` | Saída para o 1º minuto (transcrição e planos conferidos de `desmontagem/what-if-1000-pound-weights-min1/`) | `... transcricao.json planos.csv 0 60` |
| `metricas_video_inteiro.json` | Saída para o vídeo inteiro (transcrição automática nova, sem planos) | `... <transcricao do video inteiro> 0 892` |
| `por_minuto_video_inteiro.json` | Palavras, you/your, números, mediana de frase e frases ≤ 4 palavras por minuto | script inline descrito no estudo, seção 7 |
| `transcricao_video_inteiro_auto.txt` | Texto com tempos (só segmentos) do vídeo inteiro: faster-whisper "small", CPU, int8, `language="en"`, áudio decodificado com librosa a 16 kHz. **Não conferida palavra a palavra.** O JSON com tempos por palavra ficou no scratchpad (não versionado) | ver estudo, seção 7 |

## Calibração do contador de sílabas (heurística de grupos vogais, inglês)
50 palavras do 1º minuto contadas à mão: 42 corretas (84%). Erros: heaviest 3→2, being 2→1, barely 2→3,
earlier 3→2, stadium 3→2, carrying 3→2, rule 1→2, everything 3→4. Erro líquido ≈ −2 sílabas em 50 palavras (≈ −2%),
o que muda o Flesch em ~2–3 pontos. Números escritos em algarismos usam uma tabela de sílabas faladas só para os números
do 1º minuto; no vídeo inteiro, os demais números são estimados (o Flesch do vídeo inteiro é menos confiável).
