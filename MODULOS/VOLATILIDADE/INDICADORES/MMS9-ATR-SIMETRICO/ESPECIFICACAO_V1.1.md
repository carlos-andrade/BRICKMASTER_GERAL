<!--
PROJETO: BRICKMASTER RAIZ
REPOSITORIO: carlos-andrade/BRICKMASTER_GERAL
VERSAO: 1.1.0
ESTADO: EXPERIMENTAL
SHA-256-CORPO: 83a0990160e659bdbc52ef0448bd406b08a212a9be177631c676ebb144b9d191
COMMIT-REFERENCIA: a97fdf1ed7dda4c6dfbdbf67c9a3d02b47ca1258
-->

# Especificação V1.1 — MMS 9 com bandas simétricas por ATR de Wilder

**ID:** BM-VOL-MMS9-ATR-SPEC-001  
**Versão:** 1.1.0  
**Estado:** EXPERIMENTAL — NÃO COMPILADO NO PROFIT  
**Commit de referência:** a97fdf1ed7dda4c6dfbdbf67c9a3d02b47ca1258

## Objetivo

Calcular uma média móvel simples de 9 períodos do fechamento e bandas simétricas cuja distância à média central é o ATR(9) suavizado pelo método de Welles Wilder.

## Fórmulas

- Centro: `M_t = SMA(Close, 9, kaArithmetic)`
- Volatilidade: `A_t = AvgTrueRange(9, kaWelles)`
- Superior: `U_t = M_t + A_t × 1,0`
- Inferior: `L_t = M_t − A_t × 1,0`

Invariantes:
- `U_t − M_t = M_t − L_t`
- `U_t − L_t = 2 × A_t`

## Parâmetros NTSL

| Chamada | Parâmetros | Significado |
|---|---|---|
| `SMA(9, 0, 0)` | período 9, fechamento, aritmética | Média central |
| `AvgTrueRange(9, 2)` | período 9, Welles | ATR de Wilder |
| Multiplicador | 1,0 | Distância de cada banda |

O Manual NTSL 4.4 identifica `kaWelles` como tipo 2. A variante anterior V1.0 usou tipo 0 (aritmética) e permanece preservada para comparação; não deve ser confundida com esta versão.

## Saídas

- Plot 1: média central.
- Plot 2: banda superior.
- Plot 3: banda inferior.

## Granularidade

Alvo inicial: gráfico de 60K trades. Nove períodos significam nove barras de 60.000 negócios. WIN e WDO devem ser analisados separadamente. Não extrapolar automaticamente para Renko ou gráficos temporais.

## Limitações e segurança

- ATR mede amplitude baseada no True Range; não é desvio-padrão nem intervalo probabilístico.
- Valores da barra em formação podem variar até o fechamento.
- Não gera ordens, stops ou sinais de entrada.
- Não se integra ao Giroscópio nesta versão.
- Não tratar dados insuficientes como zero ou como confiança neutra.
- O multiplicador 1,0 é uma definição inicial, não resultado de otimização.

## Critérios de aceite

1. Compilação no Profit com NTSL 4.4.
2. Três plots visíveis.
3. SMA central coincidente com SMA(9) do fechamento.
4. Distâncias superior e inferior iguais ao ATR(9) de Welles.
5. Largura total igual a duas vezes o ATR.
6. Verificação independente em WIN e WDO, cada um em gráfico 60K.
7. Evidências de compilação, captura, exportação numérica e metadados de execução.

## Referências

Manual NTSL 4.4 — seção 20.111 (SMA), seção 20.22 (AvgTrueRange), seção 19.19 (Plot).
