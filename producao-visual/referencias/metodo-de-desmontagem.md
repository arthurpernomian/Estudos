# Método de desmontagem — PROPOSTA (ainda não aprovada pelo usuário)

_Criado em 21/12/2026 em resposta à pergunta do usuário:_
> "Se você fosse recriar alguma produção audiovisual, qual o jeito mais eficiente de olhar a produção? Dividindo em partes ou como um todo? Audio, conteudo, visual?"

## Ideia central
Todo → partes → todo. Primeiro como público, depois separando as camadas, e por fim
remontando para ver como as camadas se encaixam. É no encaixe (sincronia) que a maioria
das recriações falha.

## Passadas
1. **Inteiro, sem pausar, como público.** Anotar a sensação e a intenção em uma frase.
   Esse é o critério de sucesso da recriação.
2. **Esqueleto (estrutura).** Dividir em blocos com minutagem (gancho, desenvolvimento,
   virada, fechamento). Qual a função de cada bloco?
3. **Camadas separadas**, nesta ordem:
   - **Conteúdo**: o que é dito/mostrado, a ordem dos argumentos, o roteiro.
   - **Áudio**: voz, música, efeitos, silêncio. Ouvir *sem imagem*. Costuma ditar o ritmo do corte.
   - **Visual**: enquadramento, movimento de câmera, luz/cor, direção de arte, texto/grafismos.
     Assistir *sem som*.
   - **Montagem**: lista de cortes, duração média dos planos, tipos de transição, ritmo.
4. **Encaixe.** Onde as camadas se tocam: corte na batida, texto na palavra, efeito sonoro
   no movimento, troca de cor na virada.

## Apoio técnico (ffmpeg)
- Detecção de cortes → lista de planos e duração média.
- Folha de contato (grade de quadros) → visão do vídeo inteiro numa imagem.
- Áudio separado + forma de onda → onde estão as batidas, a voz e os silêncios.

## Prioridade na recriação
Achar os poucos elementos que carregam o efeito (normalmente ritmo + gancho + um recurso
visual marcante) e recriar esses primeiro; o resto é acabamento.
