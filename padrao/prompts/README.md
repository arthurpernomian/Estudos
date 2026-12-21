# Registro de prompts de IA

**Registro central: `registro.csv`** (uma linha por geração: data, ativo, serviço, modelo, versão, seed, arquivo do prompt,
referências, resultado, aprovado, observação). O ChatGPT não expõe versão nem seed: registre a data e o texto exato do prompt,
que é o que dá para reproduzir. Abaixo, o formato detalhado opcional por ativo.

Um arquivo por ativo gerado: `AAAA-MM-DD_<ativo>.yaml`, com:
```yaml
ativo: "personagem-principal-frente"
servico: "..."            # ex.: ElevenLabs, ImagineArt, OpenArt
modelo: "..."             # nome E versão exatos
prompt: "..."
prompt_negativo: "..."
seed: 12345
referencias: ["../ativos/..."]   # imagens de referência ou ficha de personagem
parametros: {}            # proporção, duração, guidance...
voice_id: null            # se for voz
resultado: "../ativos/..."
aprovado_pelo_usuario: false
