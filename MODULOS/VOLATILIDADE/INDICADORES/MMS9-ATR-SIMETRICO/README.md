<!--
PROJETO: BRICKMASTER RAIZ
REPOSITORIO: carlos-andrade/BRICKMASTER_GERAL
TIPO_DOCUMENTO: MODULO_INDICADOR_NTSL
ID_DOCUMENTO: BM-VOL-MMS9-README-md
TITULO: MMS9 ATR Simetrico — README.md
VERSAO: 0.1.0
ESTADO: EXPERIMENTAL
DATA: 2026-11-08
SHA-256 (CORPO CANONICO, SEM ESTE CABECALHO): 71e067b06d7cbc9a299891c612ef0a9ea646dacd06691383b011d9e7ed5c1ab7
COMMIT DE REFERENCIA (BASE DEVELOP): 93e9a17843c4a13b23ba6f7040a2327775b57912
-->

# MMS 9 com Bandas Simétricas por ATR

**ID:** BM-VOL-MMS9-ATR-001  
**Versão:** 1.1.0 (com V1.0 preservada)  
**Estado:** EXPERIMENTAL — NÃO COMPILADO NO PROFIT  
**Gráfico-alvo inicial:** 60K trades  
**Escopo:** indicador visual isolado; sem ordens e sem integração com o Giroscópio.

## Objetivo

Plotar uma média móvel simples de 9 períodos e duas bandas equidistantes, cuja distância em relação à média é o ATR de 9 períodos multiplicado por 1,0.

## Configuração aprovada

| Parâmetro | Valor |
|---|---:|
| Média central | SMA 9 |
| Fonte da média | Fechamento (`tvClose = 0`) |
| Tipo da média | Aritmética (`kaArithmetic = 0`) |
| Volatilidade | `AvgTrueRange` |
| Período do ATR | 9 |
| Tipo de média do ATR | Aritmética (`0`) |
| Multiplicador | 1,0 |
| Bandas | Simétricas |

## Variantes NTSL

- **V1.0:** `AvgTrueRange(9, 0)` — média aritmética do True Range, preservada como baseline.
- **V1.1:** `AvgTrueRange(9, 2)` — suavização de Welles Wilder, variante ATR clássica adotada para validação principal.

A V1.1 é a versão candidata para validação. Nenhuma das variantes está compilada ou validada no Profit.

## Artefactos

- Código NTSL V1.1: [`NTSL/MMS9_ATR_SIMETRICO_V1.1.src`](NTSL/MMS9_ATR_SIMETRICO_V1.1.src)
- Código NTSL V1.0: [`NTSL/MMS9_ATR_SIMETRICO_V1.0.src`](NTSL/MMS9_ATR_SIMETRICO_V1.0.src)
- Especificação V1.1: [`ESPECIFICACAO_V1.1.md`](ESPECIFICACAO_V1.1.md)
- Plano de testes V1.1: [`TESTES_V1.1.md`](TESTES_V1.1.md)
- Especificação: [`ESPECIFICACAO.md`](ESPECIFICACAO.md)
- Plano de testes: [`TESTES.md`](TESTES.md)
- Histórico: [`CHANGELOG.md`](CHANGELOG.md)

**SHA-256 do código NTSL:** `c35ac1a614f048fb48f162fb818b8ad9be439b182e638d371c285270cedaa297`

## Estado real

O código-fonte foi preparado com funções documentadas no Manual NTSL 4.4. Ainda não há evidência de compilação no Profit, inspeção visual, replay, backtest ou validação de comportamento em gráfico 60K. Portanto, permanece experimental.

## Limitações relevantes

1. ATR mede amplitude média de True Range; não é desvio-padrão nem volatilidade estatística normalizada.
2. Em gráfico 60K trades, cada período representa uma barra de 60.000 negócios, não uma unidade fixa de tempo.
3. O indicador é dependente do ativo e da granularidade. Aplicar separadamente em WIN e WDO.
4. A banda não representa probabilidade, suporte/resistência garantidos, stop ou recomendação de entrada.
5. Dados insuficientes ou inválidos no início do histórico podem impedir o cálculo confiável; a plataforma deve ser observada para confirmar o comportamento de aquecimento.

## Próxima ação

Importar o `.src` no Editor de Estratégias do Profit, compilar sem alterar a lógica e recolher evidência visual em gráfico 60K de WIN. Repetir em WDO. Só depois abrir a etapa de validação numérica/replay.
