# Resultado da calibração

_Rodado em 22/12/2026 neste repositório, depois da fusão do pacote 2.10 do GPT: extrator 1.3 (`extrair.py`, PTS), `teste_calibracao.py` do pacote 2.10 e `comparar.py` do repositório (o que redimensiona no SSIM). Vídeo sintético (extrator, verificador de ficha), cópia recodificada e variante com diferenças conhecidas (comparador), padrões de teste (identidade). Resultado: 39/39. A rodada do GPT (outro ambiente) também deu 39/39; ver `producao-visual/referencias/estudos/revisoes/2026-12-22-gpt-v2.10/verificacao.md`._

| checagem | ok | detalhe |
|---|---|---|
| extrator terminou com todas as checagens internas ok | ✅ | código 0 |
| duração | ✅ | 20.00s |
| resolução e proporção | ✅ | 9:16 |
| cortes: todos achados (recall) | ✅ | 6/6 |
| cortes: nenhum falso (precisão) | ✅ | falsos: [] |
| BPM ~120 (±5%) | ✅ | 117.5 |
| silêncio 16,0–17,5 s achado (±0,15 s) | ✅ | [(16.022, 17.508)] |
| fade para preto no fim | ✅ | [{'inicio': 19.8667, 'fim': 19.9667, 'duracao': 0.1}] |
| OCR leu 'TESTE' no plano 1 | ✅ | TESTE GANCHO |
| OCR leu 'PALAVRA' no plano 5 | ✅ | PALAVRA! |
| transcrição contém 'teste' e 'transcrição' | ✅ | olá, esse é um teste de transcrição automática. |
| fala começa perto de 9,2 s (±0,6 s) | ✅ | 8.85 |
| candidatos fracos são listados para conferência | ✅ | [] |
| plano 6 reconhecido como repetição do 3 | ✅ | [[3, 6]] |
| movimento: planos 2 e 4 mais agitados que 3 e 5 | ✅ | 2=1.62 4=0.72 3=0.000 5=0.000 |
| cor dominante do plano 1 é vermelha | ✅ | #cf2020 |
| correlação corte x batida = 100% (cortes foram postos na batida) | ✅ | {'controle': '5000 instantes uniformes na duração total, semente 0; comparação descritiva', 'tolerancia_s': 0.08, 'cortes_na_batida_pct': 100.0, 'esperado_pelo_acaso_pct': 31.1, 'vezes_acima_do_acaso': 3.21, 'leitura': 'coincidência elevada neste controle uniforme, conferir por bloco'} |
| verificador reprova a ficha recém-gerada (há itens manuais pendentes) | ✅ |  |
| verificador aprova ficha completa e correta | ✅ |  |
| verificador pega erro plantado: tempo fora do vídeo | ✅ | passa da duração |
| verificador pega erro plantado: semi sem conferência | ✅ | sem 'conferencia' |
| verificador pega erro plantado: feito sem evidência | ✅ | sem 'evidencia' |
| verificador pega erro plantado: arquivo de evidência inexistente | ✅ | não existe |
| verificador pega erro plantado: n/a sem justificativa | ✅ | sem 'justificativa' |
| verificador pega erro plantado: correlação com dependência pendente | ✅ | depende de AUD.06 |
| verificador pega erro plantado: item removido | ✅ | ausente na ficha |
| verificador pega erro plantado: arquivo da extração adulterado | ✅ | foi alterado |
| comparador: cópia recodificada não tem nenhum ❌ | ✅ | [] |
| comparador: cópia recodificada tem aderência ≥ 95 | ✅ | 98 |
| comparador: SSIM da cópia ≥ 0,95 em todos os planos | ✅ | mín 0.988088 |
| comparador acha o corte movido (6,0 sem par e 6,5 a mais) | ✅ | 6.00 / 6.50 |
| comparador acha a cor trocada só no plano 3 (ΔE alto no 3, baixo nos outros) | ✅ | plano 3 ΔE 57.0, outros máx 0.0 |
| comparador mede o áudio 6 dB mais baixo (−6 ± 0,5 LU) | ✅ | -5.8 |
| comparador não acusa o que não mudou (BPM e texto ✅) | ✅ | BPM ✅ texto ✅ |
| comparador gera o vídeo lado a lado | ✅ |  |
| identidade: vídeo dentro do padrão é aprovado | ✅ | Padrão: `padrao-cumpre.yaml` vteste · **DENTRO DO PADRÃO ✅** — 9/9 regras ok |
| identidade: comparação com referência-ouro idêntica dá aderência 100 | ✅ |  |
| identidade: campos não definidos são listados | ✅ |  |
| identidade: violações reprovam (proporção, loudness, cor fora da paleta) | ✅ | 3 falhas |
