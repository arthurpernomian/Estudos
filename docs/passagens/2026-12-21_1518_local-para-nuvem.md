# Passagem local → nuvem — 21/12/2026 15:18 (hora do PC)

**Resultado:** T04 feita. T01 feita (pasta no Remote Control: env_01515aAaEEKfBMz2fUFFUYX4). T08 não iniciada: aguarda o ok do usuário.

## T04 — plano 40 em 1920x1080
Vídeos no Drive, pasta `G:\Meu Drive\Estudos-arquivos\` (56 quadros, 30 qps, 1,87 s, 32 amostras):

| arquivo | script | tamanho | sha256 (início) |
|---|---|---|---|
| **`plano40_v2.mp4`** (usar este) | com a correção de ombros e mãos (8ce71a6) | 1.606.101 bytes | 99f38d9faefcc36b |
| `plano40_v1.mp4` | antes da correção | 1.642.332 bytes | d944117d68f31d5f |

Folha com 6 quadros da v2: `3d/plano40/render_pc_v2_folha.jpg`.

- **Preparação:** MPFB 2.0.18 e `08_01.bvh` baixados com autorização do usuário ("pode"); os dois sha256 bateram.
- **Tempo:** 1,40 s por quadro; plano inteiro em 84 s, contando a montagem da cena (RTX 5060 Ti).
- **Teste curto (50%):** `MOTOR BLENDER_EEVEE`, `CONTORNO lineart ok`, 4 personagens. Semelhança (SSIM) de 0,988 com a sua
  folha dos quadros 1 e 56.

## Erro no 5.3.1 e correção
`Action.fcurves` não existe mais: `AttributeError: 'Action' object has no attribute 'fcurves'`. Criei `curvas(obj)` no
`plano40.py`: usa `action.fcurves` se existir e, no 5.x, `action.layers[0].strips[0].channelbag(slot).fcurves`.
**Não testado no 4.5** depois da mudança.

## Contorno no render do PC [medido no quadro 1 da v2, 4 pontos]
- espessura: cerca de 3 px escuros, mais 1 a 2 px de transição (perto dos ~4 px do Estudo C);
- ponto mais escuro: #512d25 (81/45/37), **mais escuro** que a cor pedida no script (#603a36). Causa não investigada; nada foi ajustado.

## O que vi na v2 [observado na folha]
- ombros e mãos melhores que na v1;
- em alguns quadros a mão encosta ou parece entrar no quadril (ALTA, BRUTO e VELOZ, na 2ª metade): conferir;
- roupa com bordas serrilhadas e pés descalços pintados: limites já registrados no README.

## Para a nuvem fazer agora
- T05 com o `plano40_v2.mp4`.
- Rodar o `plano40.py` deste branch no 4.5 e juntar `local/plano40` ao seu branch.
- T08: no winget existem Node.js LTS 26.15.1, Krita 5.3.5, OBS Studio 33.0.3, CapCut 10.0.0.4298 e OpenToonz 1.8.0
  (id `DWANGO.OpenToonz`). O DaVinci Resolve não está no winget.
