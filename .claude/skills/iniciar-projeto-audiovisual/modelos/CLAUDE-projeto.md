# <Nome do projeto> — instruções do projeto

**Comece sempre por aqui:** leia `docs/PROXIMA_SESSAO.md` (estado atual) e `docs/DECISOES.md` (decisões do usuário,
com data e as palavras dele) antes de qualquer trabalho. Ficha do projeto: `docs/ficha-do-projeto.md`.

## Regras (vindas da skill iniciar-projeto-audiovisual)
1. **Teto antes:** antes de começar um caminho, dizer por escrito até onde ele chega em relação ao nível pedido. Se já
   se sabe que não chega, dizer e parar para o usuário decidir. Nunca entregar como avanço o que está abaixo do pedido.
2. **Comparar com a referência e com o nível pedido**, nunca com a versão anterior.
3. **Quem aprova é o usuário.** Métricas ordenam e medem; não aprovam.
4. **Fontes primárias e citadas.** O que vem de memória é marcado "de memória, não conferido".
5. **Nenhum método vale sem calibração** (`python3 ferramentas/teste_calibracao.py`: 39/39). Mudou o código ou o
   ambiente: calibrar de novo.
6. **Toda decisão do usuário vai para `docs/DECISOES.md`** no mesmo dia, com data e as palavras dele.
7. **Nada é gasto sem pedir** (créditos, compras, contas).
8. **Arquivos grandes fora do git** (vídeo, áudio, quadros em massa).
9. **Ao encerrar ou quando a sessão ficar grande:** atualizar `docs/PROXIMA_SESSAO.md`, commit e push.

## Estrutura
- `docs/` — ficha do projeto, decisões e estado.
- `referencias/` — análises das referências (uma pasta por vídeo).
- `producao/` — roteiro, storyboard, ativos, cenas, renders (só o que é leve vai para o git).
- `ferramentas/` e `producao-visual/modelos/` — kit de medição e verificação.
