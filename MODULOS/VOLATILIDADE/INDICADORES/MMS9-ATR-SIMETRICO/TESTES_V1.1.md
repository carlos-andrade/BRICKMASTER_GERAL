<!--
PROJETO: BRICKMASTER RAIZ
REPOSITORIO: carlos-andrade/BRICKMASTER_GERAL
VERSAO: 1.1.0
ESTADO: EXPERIMENTAL
SHA-256-CORPO: f48d47291926524a301f7efcfeb36c9df9356a8ae3f12768bd7625bf9c4d18a6
COMMIT-REFERENCIA: a97fdf1ed7dda4c6dfbdbf67c9a3d02b47ca1258
-->

# Plano de testes V1.1 — ATR de Wilder

**Estado:** PLANEADO — NENHUM TESTE EXECUTADO  
**Commit de referência:** a97fdf1ed7dda4c6dfbdbf67c9a3d02b47ca1258

| ID | Teste | Resultado esperado | Estado |
|---|---|---|---|
| T01 | Compilar V1.1 no Profit | Sem erros de compilação | PENDENTE |
| T02 | Verificar três plots | Centro, superior e inferior visíveis | PENDENTE |
| T03 | Comparar SMA(9) | Coincidência com média simples do fechamento | PENDENTE |
| T04 | Comparar ATR(9) Welles | Distância de cada banda igual a AvgTrueRange(9,2) | PENDENTE |
| T05 | Simetria | Superior-centro = centro-inferior | PENDENTE |
| T06 | Largura | Superior-inferior = 2 × ATR | PENDENTE |
| T07 | Aquecimento do histórico | Sem assumir valores válidos antes da inicialização | PENDENTE |
| T08 | WIN 60K | Séries coerentes | PENDENTE |
| T09 | WDO 60K | Séries coerentes | PENDENTE |
| T10 | Barra aberta vs. fechada | Variação intrabar documentada | PENDENTE |
| T11 | Comparação V1.0/V1.1 | Diferença de suavização identificada e quantificada | PENDENTE |

Nenhum teste pode ser marcado PASS sem evidência anexada. Não declarar backtest, rentabilidade ou validação operacional com base apenas na compilação.
