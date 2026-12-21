# Resultado da calibração

_Rodado em 21/12/2026 sobre o vídeo sintético gerado por `teste_calibracao.py`._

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
| correlação corte x batida = 100% (cortes foram postos na batida) | ✅ | {'tolerancia_s': 0.08, 'cortes_na_batida_pct': 100.0, 'esperado_pelo_acaso_pct': 31.4, 'vezes_acima_do_acaso': 3.18, 'le |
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
