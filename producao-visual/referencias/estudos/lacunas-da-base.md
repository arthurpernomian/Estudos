# Lacunas da base de conhecimento

_PROPOSTA de 21/12/2026, aguardando aprovação do usuário. Origem: revisão do GPT (etapa 9, "Dez lacunas
prioritárias") e a verificação independente feita em seguida, que separou as lacunas em dois tipos._

**Para que serve.** A base existe para entender, desmontar, replicar e verificar **qualquer** produção
audiovisual. Este arquivo lista o que ainda falta, em duas listas:

- **Validação:** métodos que já estão na base, mas ainda não foram provados em casos suficientes.
- **Cobertura:** assuntos que a base ainda não trata, ou trata pouco.

Em cada lacuna: o que falta, por que importa e que fonte primária usar. Nenhuma fonte desta página foi aberta
na sessão, salvo as indicadas como "conferida". As demais são **"não conferido"** (vêm de memória e precisam
ser abertas antes de virar texto da base). A ordem das listas não é uma prioridade aprovada.

---

## 1. Validação

> **Nota (lacuna do projeto, não da base):** recuperar o material do caso What If (vídeo de referência, S01/S02
> e os anexos dos estudos C–F) para repetir as medições originais com outra pessoa conferindo. Isso fecha o caso
> do projeto, mas não amplia a base geral. Os anexos de caso estão em `producao-visual/referencias/estudos/casos/what-if/`.

| # | O que falta demonstrar | Por que importa | Evidência e fonte para encerrar |
|---|---|---|---|
| V1 | Testar os métodos em gêneros diferentes: animação 2D e 3D, filmagem real, documentário, vídeo vertical, videoclipe, publicidade | Um único caso (What If) não representa outros gêneros: um limiar que funciona em animação pode falhar em filmagem com câmera na mão | Um conjunto de vídeos separados por gênero, anotados à mão, usado só para teste (não para ajustar o método). Registrar erros por gênero |
| V2 | Calibrar o extrator inteiro, inclusive vídeo com taxa de quadros variável (VFR, comum em celular) | O indicador visual principal ainda calcula o tempo pelo número do quadro dividido pelo FPS; em VFR isso desloca os tempos | Vídeo de teste com cortes, movimentos e sincronia conhecidos quadro a quadro. Fonte: documentação do ffprobe sobre carimbos de tempo (PTS) — não conferido |
| V3 | Verificar a cadeia de cor SDR/HDR | Médias de pixels de uma cópia não dizem como a imagem aparece numa tela calibrada | Barras e padrões conhecidos medidos em cada saída. Fontes: ITU-R BT.709, BT.2020, BT.2100 — não conferido |
| V4 | Validar o áudio por faixa, layout de canais e redução (downmix) | Uma cópia estéreo pode esconder um mono duplicado ou um 5.1 reduzido | Sessões com pistas separadas e layouts conhecidos (voz, ADR, música, efeitos), exportadas em formatos diferentes. Fontes: ITU-R BS.775 (5.1), BS.1770 — não conferido |
| V5 | Testar câmera, iluminação e composição contra projetos de origem | Configurações diferentes de lente e luz podem dar imagens parecidas; sem o projeto de origem não se sabe qual foi usada | Cena com parâmetros conhecidos (por exemplo, feita no Blender), com pontos reservados para teste e comparação de hipóteses |
| V6 | Validar movimento e identidade ao longo do tempo | Quadros isolados não mostram tremulação, deriva de estilo nem personagem que muda de cara entre planos | Sequências de teste com várias vistas, deformações e cadências misturadas (animação em 1s, 2s e 3s) |
| V7 | Testar compreensão e acessibilidade com pessoas reais | Supor que um texto é legível não prova que ele é lido; acessibilidade só se comprova com quem usa | Respostas independentes por idioma, condição de acesso (surdez, baixa visão) e tamanho de tela. Fonte: WCAG 2.2 — não conferido |
| V8 | Testar troca de arquivos e entrega real | Programas e plataformas reinterpretam tempo, cor, áudio e efeitos ao importar ou recomprimir | Exportar e reimportar (OTIO, EDL, XML, AAF) e comparar; subir numa plataforma e baixar a cópia processada |
| V9 | Atualizar as ferramentas de IA com casos repetíveis | Disponibilidade, versões, preço e qualidade das IAs mudam em meses | Registro por versão do modelo e interface: entradas, falhas, repetições, custo e tempo. Fonte: documentação de cada fornecedor, com data de acesso |

---

## 2. Cobertura

Opções para cada assunto, sem "ideal": a base deve descrever cada escola, técnica ou formato com o estilo e o
público em que funciona.

| # | Assunto | O que falta | Por que importa | Fontes primárias sugeridas (todas não conferidas) |
|---|---|---|---|---|
| C1 | **Técnicas e estilos de animação** | Uma taxonomia com como reconhecer cada técnica: animação tradicional quadro a quadro e animação limitada (desenhar em 1s, 2s ou 3s, isto é, um desenho novo a cada 1, 2 ou 3 quadros), recorte digital (cutout, bonecos com ossos), stop motion, rotoscopia, motion graphics, 3D realista e 3D com aparência de desenho (toon/NPR), técnicas mistas | Recriar exige saber *como* foi feito; o mesmo visual pode vir de técnicas com custos muito diferentes | Thomas & Johnston, *The Illusion of Life*; Williams, *The Animator's Survival Kit*; Furniss, *Art in Motion*; documentação do Toon Boom e do Blender (Grease Pencil, Line Art) |
| C2 | **Escolas de montagem** | Continuidade clássica (o corte que não se nota), montagem soviética (choque entre planos, Eisenstein, Kuleshov), Nouvelle Vague (jump cut como estilo), montagem acelerada de videoclipe e publicidade, cinema lento (planos longos); como reconhecer cada uma | O ritmo "certo" depende da escola; sem isso a base pode tratar um estilo como regra | Eisenstein, *A forma do filme* / *O sentido do filme*; Bordwell & Thompson, *Film Art*; Reisz & Millar, *The Technique of Film Editing*; Murch, *In the Blink of an Eye* |
| C3 | **Sistemas e gestão de cor** | Espaços e curvas de exibição: sRGB, Rec.709 (BT.709) com gama 2,4 (BT.1886), Rec.2020, HDR em PQ e HLG (BT.2100); ACES; LUTs; como a cor muda entre câmera, edição, plataforma e tela | Medir cor sem saber o espaço de cor dá números enganosos; HDR mal convertido muda totalmente a aparência | ITU-R BT.709, BT.1886, BT.2020, BT.2100; SMPTE ST 2084 (PQ); documentação do ACES (Academy Software Foundation) |
| C4 | **Mixagem e formatos de áudio** | Stems (grupos de pistas), versão internacional M&E (só música e efeitos, para dublar), 5.1/7.1/Atmos, redução para estéreo, alvos de loudness por destino (TV, streaming, cinema, redes) | A mesma mixagem soa diferente em cada destino; recriar sem saber o destino leva ao volume errado | EBU R 128-2023 e R 128 s1 (conferidas em 21/12/2026), R 128 s2 (streaming; não conferido), ITU-R BS.1770 e BS.775, ATSC A/85, especificações de entrega das plataformas |
| C5 | **Acessibilidade** | Legenda para surdos e ensurdecidos (com sons e falantes identificados), audiodescrição, janela de Libras, risco de crises por luzes piscando (fotossensibilidade), contraste e tamanho de texto | É exigência legal em muitos contextos e amplia o público; efeitos de flash podem causar crises em pessoas fotossensíveis | WCAG 2.2 (W3C); ITU-R BT.1702 (flashes); ABNT NBR 15290 (acessibilidade na TV); Lei Brasileira de Inclusão (Lei 13.146/2015); guias de legenda da Netflix (PT-BR) |
| C6 | **Pipelines de estúdio** | Etapas e departamentos (desenvolvimento, pré-produção, produção, pós), nomes de arquivos, versões, revisão e aprovação, passagem de material entre equipes | Mostra onde cada decisão é tomada e por quem; explica limites que aparecem no vídeo final | VES Handbook of Visual Effects; documentação da OpenTimelineIO e da OpenColorIO (ASWF); Netflix Partner Help Center (especificações de produção) |
| C7 | **Formatos e especificações de plataforma** | Proporções, zonas seguras da interface, codecs, taxas de bits, limites de duração e a recompressão que cada plataforma aplica (YouTube, TikTok, Instagram, streaming, TV, cinema DCP) | O que se vê numa cópia baixada já passou pela plataforma; recriar para outra plataforma exige outro alvo | Central de ajuda de cada plataforma (com data de acesso); SMPTE DCP (ST 429); EBU R 128 s2 |
| C8 | **Direitos e licenças** | Música (sincronização, biblioteca, áudio da plataforma), imagem de pessoas, marcas, fontes tipográficas, ativos 3D, uso de IA e dados de treino | Recriar a técnica é livre; copiar conteúdo protegido não. Cada ativo usado precisa de licença conferida | Lei de Direitos Autorais (Lei 9.610/1998); termos de uso de cada biblioteca e fornecedor de IA; licenças Creative Commons |
| C9 | **Dublagem e localização** | Sincronia labial, adaptação de texto, versão M&E, legendas em outros idiomas, texto na tela traduzido | Muda ritmo, duração das falas e a leitura de humor; parte do público só vê versões localizadas | Guias de estilo de dublagem e legenda da Netflix por idioma; literatura de tradução audiovisual (Díaz Cintas & Remael, *Subtitling: Concepts and Practices*) |
| C10 | **Gêneros pouco cobertos** | Publicidade, documentário, videoclipe, cinemática de jogo, transmissão ao vivo, aulas e cursos | Cada gênero tem convenções próprias de ritmo, som e texto | Nichols, *Introduction to Documentary*; Vernallis, *Experiencing Music Video*; manuais de produção de TV ao vivo |
| C11 | **Vídeo imersivo e interativo** | 360°, realidade virtual, vídeo interativo com escolhas, formatos verticais com sobreposição de interface | A linguagem de enquadramento e de corte muda quando o público escolhe para onde olhar | Documentação de formatos 360 (metadados de projeção) e guias de plataformas de RV |
| C12 | **Narrativas de outras culturas** | Estruturas além do modelo em três atos: kishōtenketsu, narrativa episódica, oral, não linear | Evita julgar como "erro" uma estrutura que segue outra tradição | Literatura de narratologia comparada; Bordwell, *Narration in the Fiction Film* |

---

## Como usar este arquivo

1. Uma lacuna só sai da lista com evidência registrada: fonte aberta e citada (cobertura) ou teste documentado (validação).
2. Ao abrir uma fonte, trocar "não conferido" pela data de acesso e pelo trecho que sustenta o texto.
3. A prioridade entre as lacunas é decisão do usuário.
