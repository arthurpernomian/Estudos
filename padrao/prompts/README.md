# Registro de prompts de IA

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
