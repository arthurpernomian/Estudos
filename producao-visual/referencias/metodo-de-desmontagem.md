# Método de desmontagem — PROPOSTA (ainda não aprovada pelo usuário)

_Criado em 21/12/2026 em resposta à pergunta do usuário:_
> "Se você fosse recriar alguma produção audiovisual, qual o jeito mais eficiente de olhar a produção? Dividindo em partes ou como um todo? Audio, conteudo, visual?"

## Ideia central
Todo → partes → todo. Primeiro como público, depois separando as camadas, e por fim
remontando para ver como as camadas se encaixam. No encaixe (sincronia) estava a principal falha
observada no caso What If; não há dado geral de que seja assim na maioria das recriações. Ao examinar o
encaixe, olhe três tipos de relação: no tempo (o som cai junto, antes ou depois da imagem?), de causa
(o que provoca o quê?) e de expressão (o que a combinação faz sentir?). Um som fora de sincronia pode
ser escolha deliberada, não erro.

## Passadas
1. **Inteiro, sem pausar, como público.** Anotar a sensação e a intenção em uma frase.
   Essa frase é o critério de sucesso provisório da recriação. Registre-a como hipótese sua (outra
   pessoa pode sentir diferente) e confronte-a com o objetivo do projeto.
2. **Esqueleto (estrutura).** Dividir em blocos com minutagem (gancho, desenvolvimento,
   virada, fechamento). Qual a função de cada bloco?
3. **Camadas separadas**, na ordem que fizer sentido para o material. Uma sequência possível é a seguinte.
   - **Conteúdo**: o que é dito/mostrado, a ordem dos argumentos, o roteiro.
   - **Áudio**: voz, música, efeitos, silêncio. Ouvir *sem imagem*. Costuma ditar o ritmo do corte.
   - **Visual**: enquadramento, movimento de câmera, luz/cor, direção de arte, texto/grafismos.
     Assistir *sem som*.
   - **Montagem**: lista de cortes, duração média dos planos, tipos de transição, ritmo.
4. **Encaixe.** Onde as camadas se tocam: corte na batida, texto na palavra, efeito sonoro
   no movimento, troca de cor na virada.

## Apoio técnico (ffmpeg)
- Detecção de mudanças → candidatos a cortes. Confirmar fusões, flashes e omissões por inspeção contínua antes de calcular durações.
- Folha de contato (grade de quadros) → visão do vídeo inteiro numa imagem.
- Forma de onda → candidatos a ataques e pausas. Confirmar por escuta, alinhamento e análise espectral. Não atribuir a fonte pela amplitude.

## Prioridade na recriação
Achar os poucos elementos que carregam o efeito e recriar esses primeiro; o resto é acabamento.
Em vídeo curto vertical, costumam ser ritmo + gancho + um recurso visual marcante (exemplo do projeto,
não regra: num documentário pode ser o argumento; num clipe, a relação com a música).

Para escolher a ordem, pergunte: se este elemento sair errado, a intenção se perde? Teste versões
mudando uma coisa por vez (por exemplo, a mesma cena com e sem o efeito sonoro) e anote o custo de
cada mudança e os efeitos que você não esperava.

## Da hipótese à decisão

1. **Identificar o material.** Anote qual versão do vídeo foi analisada (há cortes diferentes para
   cada plataforma), o trecho, a área útil da imagem, o idioma, a faixa de áudio, a tela em que você
   assistiu e de onde veio o arquivo. Marque o que precisa ficar igual na recriação e o que pode mudar.
2. **Anotar os tempos sem ambiguidade.** Cada trecho vai de um início a um fim; o instante do início
   pertence ao trecho e o do fim já pertence ao trecho seguinte. Exemplo: o plano 1 vai de 0,0 a 2,5 s
   e o plano 2 começa em 2,5 s; o instante 2,5 s é do plano 2, e nenhum quadro é contado duas vezes.
   Para cada relação som-imagem, anote Δt = tempo do som − tempo da imagem. Δt negativo quer dizer
   que o som veio antes (antecipação). Exemplo: impacto sonoro em 10,40 s e golpe visível em 10,48 s
   dá Δt = −0,08 s. Se o Δt cresce aos poucos ao longo do vídeo, provavelmente é atraso técnico
   (dessincronia da cópia), não escolha.
3. **Testar com controle.** Faça um teste curto com duas versões: uma intacta (o controle) e uma com
   uma única mudança conhecida. Decida antes como vai medir. Não use a mesma obra para ajustar o método
   e para testá-lo, senão o teste fica viciado.
4. **Revisar e entregar.** Revise cada dimensão (tempo, som, imagem, texto) separadamente. Entregue o
   mapa de tempos, as decisões, os arquivos, as versões, os erros e o que ficou pendente. Se não houver
   acesso à mídia, entregue um plano com a identificação do que falta.

Métodos de desmontagem por eixo (opções, não regras; PROPOSTA de 21/12/2026):

| Método | Quando funciona e para quem | Extração | Reprodução | Verificação |
|---|---|---|---|---|
| Por ação | Cenas guiadas por um gesto de personagem (animação, ação, comédia física) | Marcar a preparação do gesto, o contato e a consequência | Animar as poses principais e sincronizar o som com o contato | Medir o Δt e ver se o gesto se lê bem na velocidade normal |
| Por som | Clipes e narrativas guiadas por voz ou música | Marcar motivos musicais, frases e pausas | Montar frase a frase e testar cortes fora da batida | Separar o que cai na batida, no contratempo e o que coincide por acaso |
| Por continuidade espacial | Plano longo, dança, instalação | Acompanhar onde cada coisa está no espaço, mesmo sem cortes | Ensaiar o percurso da câmera e o momento de cada revelação | Comparar a posição de pontos de referência e o que esconde o quê |
| Por argumento | Aulas e documentários | Ligar cada afirmação à imagem ou som que a sustenta | Manter o contexto e marcar o que é só ilustração | Pedir a alguém que resuma o argumento depois de assistir, sem dar a resposta |
