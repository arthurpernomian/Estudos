# Etapa 9 de 9 · Geral Integração e auditoria final

21/12/2026 · Revisão editorial aplicada. As linhas indicam a versão de entrada da etapa. O texto novo está nos arquivos indicados e, nos estudos, na Bíblia remontada.

Revisão editorial concluída para as nove etapas. Aplicação e validade em obras concretas dependem das evidências indicadas abaixo. A tabela final distingue observações, decisões locais e fontes abertas.

A = informação · B = método · C = viés de estilo · D = lacuna · E = inconsistência · F = fonte.

| # | Arquivo e seção | Trecho ou campo | Tipo | Gravidade | Problema | Fonte e consulta | Correção aplicada |
|---|---|---|---|---|---|---|---|
| 1 | Padrão §3 e C/D/F|Rótulos de evidência|E|média|Listas antigas misturavam dimensões|Partes abertas|Unificar origem, situação e decisão |
| 2 | E H14|deve ganhar|B|média|Diagnóstico precipitado|E aberto, proposta|Investigar empates, tela e interpretação |
| 3 | Checklist VIS.04|Movimento de câmera|D|grave|A12 sem vínculo direto|Teste local|Mapear paralaxe por profundidade |
| 4 | Checklist AUD.15|Espacialização|D|média|B14 ausente|Teste local|Registrar perspectiva e distância |
| 5 | Checklist ENC.04|Efeito sonoro|D|média|B16 ausente|Teste local|Marcar eventos atravessando cortes |
| 6 | Checklist AUD.14|Mixagem voz x música|D|média|B18 ausente|Teste local|Identificar automação e retorno |
| 7 | extrair.py CON.10|soma dos segmentos|E|grave|Tempo duplicado ou com pausas|Código e teste locais|Unir palavras e excluir intervalos inválidos |
| 8 | comparar.py som|faixa dinâmica LRA|B|grave|Aplicação cega a vídeos curtos|EBU S1 aberta|Habilitar apenas por perfil justificado |
| 9 | Métodos §3|Blender não está instalado|F|média|Registro de ambiente antigo|Executável localizado|Checar destino por projeto |
| 10 | Base A/B|entrega|D|média|Faltava transferência entre departamentos|Propostas editoriais|Laboratório integrado e ensaio de reconformação |

## Fontes e limites

### Conferência final de fontes

| Etapa | Fontes abertas e evidência direta | Pontos limitados ou de memória |
|---|---|---|
| 1 | W3C, NIST e National Academies registrados no padrão §8 | BT.500 consultada na página de identificação. Os 15 critérios são construção editorial |
| 2 | EBU R128, S1, Tech 3341/3342, ACES, W3C, OpenCV, FFmpeg, OpenTimelineIO, Adobe, Ableton e pesquisa de atenção. Links no texto | ITU BS.1770-5 consultada na identificação. 1917 por trecho indexado. Ângulos e clareamento de Ultimato seguem sem confirmação integral. S01 e S02 sem escuta |
| 3 | Modelo de câmera e homografia OpenCV, cálculo de projeção | Limiares históricos de cadência e erro de traço não recalibrados |
| 4 | Netflix PT-BR, faster-whisper, W3C, cálculo de CPS e união de intervalos | A fórmula citada para português e os guias de outros idiomas não foram integralmente reconferidos. Dados anteriores de fala continuam históricos |
| 5 | SciPy, scikit-learn, scikit-image, revisão do código e binomial exata | Sem amostra humana adicional. Normas formais de avaliação não foram integralmente verificadas |
| 6 | OpenAI, Google e Diffusers em trechos identificados no Estudo F | Sem teste comercial. Versões, preços, datas de retirada e parâmetros dos demais fornecedores precisam de consulta por produto |
| 7–8 | FFmpeg, FFprobe, EBU, catálogo e scripts locais | As tolerâncias de ferramentas são escolhas do projeto. Ausência de validação perceptiva ampla |
| 9 | Código, inventário, testes locais e fontes adicionais do laboratório | Rotinas propostas para direção, ADR, iluminação, VFX e coordenação são recomendações de trabalho, sem validação de estúdio nesta revisão |

**Rechecagem das cinco correções inicialmente de memória da etapa 2.** Foram abertos [Columbia, jump cut](https://filmglossary.ccnmtl.columbia.edu/term/jump-cut/), [ScreenSkills, Foley](https://www.screenskills.com/job-profiles/browse/post-production/sound-studios/foley-artist-post-production/), [revisão sobre mascaramento](https://pmc.ncbi.nlm.nih.gov/articles/PMC7985001/), [Room EQ Wizard, RT60](https://www.roomeqwizard.com/help/help/html/graph_rt60.html) e [Ozone, transientes](https://downloads.izotope.com/docs/ozone9/en/maximizer/index.html). Sustentam os conceitos indicados. As alternativas de produção e a distinção editorial entre salto e elipse são aplicações da revisão. Esses textos não comprovam a cadeia usada num filme específico.

**Parâmetros e estilo.** O método admite cronologia não linear, obras sem voz, câmera livre, animação por poses, ruído expressivo e contraponto. 80 ms, 1,5 quadro, −40 dB, 0,5 s e tolerâncias de comparação são opções da implementação. Os valores EBU e Netflix têm escopo próprio. Os casos de herói, Kromo e estádio ilustram escolhas locais. A nota agregada não libera a entrega.

### Dez lacunas prioritárias ainda abertas

| Prioridade | O que falta demonstrar | Por que importa | Evidência para encerrar |
|---|---|---|---|
| 1 | Recuperar What If, S01/S02 e os anexos C–F | Sem a edição correta não há repetição independente | Material identificado, faixas, tempos, saídas e verificação por segunda pessoa |
| 2 | Validar em gêneros independentes | Um caso não representa animação, live action, documentário e vídeo vertical | Conjunto reservado com erros e cobertura por família |
| 3 | Recalibrar o extrator completo, incluindo VFR | O utilitário preserva PTS, mas o indicador visual principal ainda usa índice/FPS | Gabarito de movimento, cortes e sincronismo por quadro |
| 4 | Verificar toda a cadeia SDR/HDR | Médias digitais não demonstram equivalência de exibição | Padrões conhecidos e medições de cada saída em tela adequada |
| 5 | Validar áudio por faixa, layout e redução | Uma cópia estéreo pode esconder erros no original | Sessões com pistas isoladas, layouts conhecidos, voz, ADR e exportações |
| 6 | Ensaiar câmera, iluminação e composição com projetos de origem | Várias configurações geram aparência semelhante | Cena com parâmetros conhecidos, pontos reservados e comparação de hipóteses |
| 7 | Validar movimento e identidade ao longo do tempo | Quadros isolados não revelam oscilações ou deriva | Sequências de teste com vistas, deformações e cadências mistas |
| 8 | Testar compreensão e acessibilidade com usuários | Legibilidade presumida não comprova acesso | Respostas independentes por idioma, condição de acesso e tela |
| 9 | Testar intercâmbio e entrega real | Programas podem reinterpretar tempo, cor, áudio e efeitos | Exportação e reimportação documentadas e cópia processada pela plataforma |
| 10 | Atualizar ferramentas de IA com casos repetíveis | Disponibilidade, aderência e custo variam | Registro por versão e interface com falhas, repetições, custo e tempo |

### Validação executada na versão 2.9

> **Atualização de 21/12/2026.** A [rodada do pacote 2.10](10-Calibracao.md) resolveu as dependências, repetiu a calibração audiovisual e visual e conferiu os tempos em um arquivo de cadência variável. Os anexos C a F, o vídeo do caso What If e as marcações foram recuperados depois desta etapa. As limitações registradas abaixo descrevem o ambiente anterior.

Python 3.12.16 e FFmpeg 7.1.6. Os sete grupos de ferramentas/testar_revisao.py foram executados com controles locais. Incluem sintaxe, cobertura dos 50 fundamentos, referências e dependências dos 94 IDs, aprovação incompleta, cálculo binomial, sobreposições, curva de áudio em arquivo de 39 quadros, PTS irregulares, seleção de faixa, SSIM e geração da ficha. Em arquivo com duas faixas, o índice relativo 1 selecionou o fluxo global 2. A sequência preservou 0,4 → 0,6 s. Verificar existência de um vínculo não mede profundidade pedagógica.

Não foram executados os ensaios completos históricos 39/39 ou 5/5. OpenCV e librosa estavam indisponíveis e a tentativa de instalação não encontrou distribuição acessível de OpenCV. Tampouco estavam disponíveis a referência original dos testes, o padrão de identidade de produção e os anexos citados. Não se criou aprovação humana nem se substituíram as medições originais por dados sintéticos.

## Arquivos novos ou alterados nesta etapa

- `LEIA-ME.md`
- `REVISOES/01-Padrao.md`
- `REVISOES/09-Geral.md`
- `ferramentas/README.md`
- `ferramentas/comparar.py`
- `ferramentas/extrair.py`
- `ferramentas/testar_revisao.py`
- `producao-visual/modelos/checklist.yaml`
- `producao-visual/referencias/biblia-producao-audiovisual-1.1.md`
- `producao-visual/referencias/catalogo-de-itens.md`
- `producao-visual/referencias/estudos/anexo-medicao.md`
- `producao-visual/referencias/estudos/biblia-1.1-base.md`
- `producao-visual/referencias/estudos/estudo-C-producao-personagens-cenarios.md`
- `producao-visual/referencias/estudos/estudo-D-roteiro-texto.md`
- `producao-visual/referencias/estudos/estudo-E-verificacao-identidade.md`
- `producao-visual/referencias/estudos/estudo-F-limites-ferramentas-ia.md`
- `producao-visual/referencias/estudos/montar_biblia.py`
- `producao-visual/referencias/recriacao-limites-e-linguagens.md`

- `REVISOES/02-AB.md` (trechos ampliados na edição final)
