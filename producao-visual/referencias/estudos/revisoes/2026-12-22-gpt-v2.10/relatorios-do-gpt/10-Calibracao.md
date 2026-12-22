# Calibração após as nove revisões

**Pacote 2.10 · 21 de dezembro de 2026**  
[Resultados visuais](../RESULTADOS.html) · [Caso What If](../producao-visual/referencias/estudos/casos/what-if/CONFERENCIA.md) · [Como repetir](../validacao/README.md)

## O que foi resolvido

O ambiente com Python 3.13.5 executou OpenCV 5.1, librosa 1.1, FFmpeg 7.1.6, Tesseract 5.5, eSpeak NG 1.52 e faster-whisper 1.2.1. O ensaio de similaridade também usou PyTorch 2.16 para CPU e OpenCLIP 4.3. Os registros abaixo substituem a pendência de execução da etapa 9. O pacote preserva os nove relatórios de revisão.

| Ensaio | Resultado | Interpretação |
|---|---:|---|
| [Revisão estrutural](../validacao/revisao.txt) | 7/7 grupos | Inclui vínculos e dependências dos 94 itens |
| [Controle audiovisual](../ferramentas/calibracao-resultado.md) | 39/39 | Resultado dentro das tolerâncias nos dados com gabarito |
| [Tempo variável](../validacao/tempo/tempos.csv) | 35/35 quadros e 18/18 amostras | Intervalo de 0,4 a 1,0 s preservado, corte em 2,0 s e plano de um quadro selecionado corretamente |
| [Plano 31 inicial](../validacao/imagem-inicial.txt) e [v4](../validacao/imagem-v4.txt) | 5/5 em cada | Duas imagens de conteúdo distinto com a mesma numeração |
| [Arquivo anterior](../validacao/lote.csv) | 252/265 | 53 imagens distintas com cinco controles por imagem |
| [Seleção com tempo conferido](../validacao/what-if/quadros/controle_48.csv) | 228/240 | 48 imagens, uma por plano. Houve 12 divergências |
| [Detecção de cortes](../validacao/what-if/medidas/cortes.csv) | 47/47 aceitos recuperados | Seis candidatos adicionais rejeitados, precisão de 88,68% |
| [Posição dos quadros](../validacao/what-if/medidas/quadros_chave.csv) | 48/48 | Cada quadro pertence ao intervalo do respectivo plano |

## O que o vídeo de controle demonstrou

O extrator localizou os seis cortes sem marcar cortes extras. Mediu 117,5 BPM para um sinal de 120 BPM, identificou o silêncio entre 16,022 e 17,508 s e estimou o início da fala em 8,85 s para uma entrada em 9,2 s. O transcritor distinguiu as palavras-alvo. A leitura de texto identificou TESTE e PALAVRA, com pontuação extra nesta última.

A cópia recodificada ficou em 95/100, com SSIM mínimo de 0,989315. Houve avisos de cor dominante e leitura de texto no padrão visual móvel do segundo plano. O teste exige nota mínima de 95 e ausência de reprovações. Os alertas ficam registrados. O comparador localizou o corte movido de 6,0 para 6,5 s, a cor alterada no terceiro plano e o desvio de −5,8 LU após a redução de 6 dB. O teste de identidade utilizou dois padrões de controle criados para o ensaio. Nenhuma produção recebeu aprovação humana automática.

## Correções aplicadas

| Onde | Falha ou risco | Alteração e alcance |
|---|---|---|
| extrair.py, leitura de texto | Uma instalação com idiomas e sem o arquivo de configuração TSV devolvia texto vazio | A ferramenta solicita a tabela diretamente e valida o cabeçalho. Ruído visual ainda pode gerar palavras espúrias |
| extrair.py, amostras e quadros | Dividir índice por taxa média deslocava amostras. Uma busca pelo tempo central podia avançar para o plano vizinho | Decodificação por tempo de apresentação e seleção dentro dos limites do plano. São registrados índice, instante e intervalo |
| teste_calibracao.py | Uma métrica ausente interrompia o ensaio. Uma pasta já usada podia reaproveitar dados | Ausência conta como falha. A rotina recusa saídas anteriores e aceita caminhos relativos |
| verificar_imagem.py | Um valor diferente de uma referência igual a zero aparecia como desvio de 0% | O relatório sinaliza diferença relativa indefinida e exige conferência da diferença absoluta |
| Estudos C a F | Divergências entre contagem de planos, cortes e palavras | Os anexos foram preservados. O relatório do caso apresenta as medidas novas e os pontos que permanecem históricos |
| Ferramentas e distribuição | Dependências sem versões reproduzíveis e imagens externas ausentes | Dois ambientes registrados, inventário de fontes, testes de repetição e relatórios locais |

Os limites numéricos de aprovação do teste de 39 itens e do teste visual de cinco controles foram mantidos. Os valores de SSIM são específicos do método indicado em cada comparação. A série de 53 imagens e a de 48 compartilham origem e não devem ser somadas. O desempenho desta obra não sustenta uma garantia para outras produções.
