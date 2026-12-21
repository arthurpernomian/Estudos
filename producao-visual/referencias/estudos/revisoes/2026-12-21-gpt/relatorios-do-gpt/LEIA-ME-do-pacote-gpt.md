# Estudos de produção audiovisual · pacote 2.9

**21/12/2026 · Etapas 1 a 9 reunidas.** Esta edição contém a base cumulativa. Os ZIPs anteriores servem para recuperar cada marco de revisão.

## Onde começar

- [Bíblia reunida](producao-visual/referencias/biblia-producao-audiovisual-1.1.md) para leitura. O identificador 1.1 foi mantido para preservar o montador e os caminhos existentes. A versão do pacote é 2.9.
- [Padrão de estudo](producao-visual/referencias/estudos/padrao-de-estudo.md) para avaliar pesquisas e registrar pareceres.
- [Catálogo](producao-visual/referencias/catalogo-de-itens.md) para escolher medições. Os 94 itens são perguntas ou procedimentos. Alguns exigem interpretação.
- [Método](producao-visual/referencias/metodo-de-desmontagem.md) para analisar uma referência e planejar uma reprodução.
- [Fontes e prioridades](REVISOES/09-Geral.md) para entender os limites. Os relatórios 01 a 09 em REVISOES/ explicam as alterações. A etapa 1 é um resumo retrospectivo.
- [Manifesto](producao-visual/referencias/estudos/evidencias/README.md) para recuperar materiais de caso.
- [Ferramentas](ferramentas/README.md) para repetir controles. Os scripts opcionais do projeto original podem depender de arquivos externos.

## Roteiro de uso

1. Identifique a edição, o público, o destino, os atributos invariáveis e as diferenças permitidas.
2. Faça uma passagem integral e marque um trecho representativo e um trecho difícil.
3. Use o catálogo e os Estudos A–F. Para cada resultado, indique trecho, origem, unidade, limitação e modo de testar.
4. Reproduza o menor trecho que permita testar a hipótese. Compare com uma versão de controle e com um caso reservado.
5. Registre separadamente fidelidade, técnica, estilo, efeito no público e conformidade. Guarde resultados negativos e decisões.
6. Para modificar a Bíblia edite as partes em estudos/. Para alterar medições edite o YAML. Execute, da raiz, os comandos abaixo.

```bash
python3 ferramentas/verificar_ficha.py --catalogo producao-visual/referencias/catalogo-de-itens.md
python3 producao-visual/modelos/gerar_anexo_biblia.py
python3 producao-visual/referencias/estudos/montar_biblia.py
python3 ferramentas/testar_revisao.py
```

**Alcance.** O pacote reúne uma revisão editorial e técnica, com controles locais. Não é uma certificação de fidelidade de todo gênero audiovisual. Os registros de aprovação nos modelos são para uso posterior. Os casos históricos não foram reaprovados. Os resultados antigos de calibração são mantidos como histórico.
