# Padrão de identidade das produções

_PROPOSTA de 21/12/2026, ainda não aprovada pelo usuário. Responde ao pedido:_
> "eu preciso desenvolver um padrão para que mesmo mudando de sessão e passando tempo a produção não saia do padrão e continue com a mesma identidade. Além de bibliotecas visuais o que você recomenda"

## A ideia central

Identidade que fica só descrita em texto se desgasta: cada sessão, cada pessoa e cada ferramenta interpreta de um jeito. Para não sair do padrão, ele precisa estar em três formas ao mesmo tempo:

1. **Escrito de forma que a máquina leia** (`identidade.yaml`): cores, fontes, ritmo e loudness como números, não como adjetivos.
2. **Embutido nas ferramentas de produção** (`templates/`, `ativos/`): o vídeo é renderizado *a partir* do padrão, e não "inspirado" nele.
3. **Conferido automaticamente em toda entrega** (`ferramentas/verificar_identidade.py` + `ferramentas/comparar.py` contra as referências-ouro): desvio vira ❌, não opinião.

## Recomendações além da biblioteca visual

| # | o quê | onde fica | por que segura a identidade |
|---|---|---|---|
| 1 | **Fichas técnicas da identidade** ("design tokens"): cores em hex com tolerância ΔE, fontes com tamanho relativo ao quadro, zonas seguras, curvas de animação, ritmo, loudness | `identidade.yaml` | um número não muda de sentido entre sessões; um adjetivo muda |
| 2 | **Identidade sonora**: loudness alvo, faixa de BPM, vinheta, biblioteca **fechada** de efeitos, perfil de música, voz fixa (`voice_id` e modelo, se for sintética) | `identidade.yaml` → `som`, `ativos/sons/`, `ativos/musicas/` | som é metade da identidade e costuma ser esquecido |
| 3 | **Guia de texto e tom**: voz da marca, palavras a usar e a evitar, estrutura de frase, CTA padrão | `identidade.yaml` → `texto_e_tom` | roteiro e legenda também têm "cara" |
| 4 | **Receitas de estrutura** por tipo de vídeo (gancho, blocos, CTA, duração) | `identidade.yaml` → `estrutura` | o formato reconhecível vem da estrutura repetida |
| 5 | **Templates em código** (componentes Remotion, comandos FFmpeg, LUT de cor) que **leem** o `identidade.yaml` | `templates/`, `ativos/luts/` | é impossível errar a fonte ou a cor se o template a puxa do padrão |
| 6 | **Ativos versionados com hash**: fontes, logo, LUT, sons, músicas licenciadas | `ativos/` | evita a "versão parecida" do arquivo; a licença fica registrada junto |
| 7 | **Referências-ouro**: 2 ou 3 vídeos aprovados por você que definem o padrão na prática | `referencias-ouro/` | todo vídeo novo é comparado com elas (`comparar.py`), com nota de aderência |
| 8 | **Registro de prompts de IA**: modelo e versão, prompt, seed, imagens de referência, ficha de personagem, `voice_id` | `prompts/` | modelos de IA mudam de versão e "derivam"; sem registro não dá para reproduzir |
| 9 | **Anti-referências**: exemplos do que *não* é a identidade | `referencias-ouro/anti/` | define a borda, não só o centro |
| 10 | **Versionamento e aprovação**: o padrão tem versão (1.0.0, 1.1.0...), `CHANGELOG.md`, e só muda com sua aprovação registrada em `docs/DECISOES.md` | `CHANGELOG.md` | mudança consciente em vez de deriva silenciosa |
| 11 | **Portão de entrega**: nenhum vídeo é entregue sem passar no `verificar_identidade.py` e na conferência manual | regra no `CLAUDE.md` | a checagem não depende de alguém lembrar |
| 12 | **Revisão de deriva periódica**: a cada N vídeos, comparar os últimos com as referências-ouro e ver a tendência (ex.: os cortes vão ficando mais lentos) | relatório em `referencias-ouro/` | pega a deriva lenta, que nenhuma checagem individual vê |
| 13 | **Ferramentas com versões fixas** (`ferramentas/requirements.txt`) e **calibração** antes de usar | `ferramentas/` | atualização de biblioteca também muda o resultado |
| 14 | **Nomes e pastas padronizados** (`AAAA-MM-DD_tipo_titulo`) | convenção neste README | acha-se tudo depois de meses |

## Como usar no dia a dia

```bash
# vídeo novo: está dentro do padrão?
python3 ferramentas/verificar_identidade.py video.mp4 saida/ --idioma pt
# compará-lo com uma referência-ouro específica
python3 ferramentas/comparar.py padrao/referencias-ouro/<ref> video.mp4 saida/comparacao
```

O verificador sai com:
- **código 0** quando tudo está dentro do padrão;
- **código 1** quando alguma regra falha;
- **código 2** quando o padrão ainda não tem regras.

## Estado atual

`identidade.yaml` está **vazio (v0.0.0)**: a identidade é sua para definir. Caminhos para preencher:
- **(a)** você descreve a identidade e eu traduzo em números;
- **(b)** você aponta 2 ou 3 vídeos que já são "a cara" que quer, eu extraio as medidas deles e proponho os valores (a melhor opção: o padrão nasce de exemplos reais);
- **(c)** uma combinação das duas.

As ferramentas foram calibradas com padrões de teste (39/39 checagens em `ferramentas/calibracao-resultado.md`). Com o padrão real, elas passam a cobrar as regras assim que os valores forem preenchidos.
