# Plano de validação — BM_VOL_DIRECIONAL_60K V1.1

## Estado
- Classificação: EXPERIMENTAL
- Fonte: `../NTSL/BM_VOL_DIRECIONAL_60K_V1_1.src`
- Branch: `feature/bm-vol-direcional-60k-v1-1`
- Compilação Profit: NÃO EXECUTADA
- Validação visual: NÃO EXECUTADA
- Backtest/replay: NÃO EXECUTADO

## Regra temporal
O código avalia a barra fechada [1] a partir da barra corrente e reconhece a mudança de data por `Date[1] <> Date[2]`. O valor calculado é publicado na barra seguinte, com atraso visual de uma barra, para não consumir o fechamento ainda em formação.

**Limitação a verificar:** a detecção de mudança de data identifica a primeira barra disponível daquela data na série. Se o histórico intradiário tiver sido truncado e começar no meio do pregão, mas ainda contiver barras da data anterior, a NTSL não consegue inferir apenas por Date() que faltam barras anteriores do mesmo dia. A completude do histórico desde a abertura precisa ser garantida pelo carregamento do gráfico ou por um critério adicional de abertura validado no Profit. Não declarar essa condição como resolvida sem teste.

## Matriz mínima de validação no Profit

| ID | Cenário | Resultado esperado |
|---|---|---|
| V11-01 | Histórico contém pregão anterior e primeiro candle do dia atual | Sessão reconhecida; retorno inicial usa Open/Close do primeiro candle |
| V11-02 | Indicador inserido após a abertura, com histórico completo | Reconstrução desde o primeiro candle do dia |
| V11-03 | Mudança de data | Estado e warm-up reiniciados |
| V11-04 | Histórico começa no meio do dia, sem barra anterior da data | Sessão indisponível até próxima transição comprovada |
| V11-05 | Histórico começa no meio do dia, mas inclui dia anterior | Verificar risco de falso início na primeira barra disponível; bloquear aprovação até solução |
| V11-06 | Candle atual ainda em formação | Plot representa apenas a barra fechada anterior |
| V11-07 | Reprocessamento de candle anterior | Resultado final determinístico, sem duplicação |
| V11-08 | Retorno inválido/preço não positivo | Quebra de continuidade e novo warm-up |
| V11-09 | Cada modo 1–10 | Métrica e disponibilidade conforme janela |
| V11-10 | EMA(25) | Semente no primeiro valor válido; reset diário |
| V11-11 | WIN 60K trades | Validar primeiro candle e horário efetivo de abertura |
| V11-12 | WDO 60K trades | Validar primeiro candle e horário efetivo de abertura |
| V11-13 | Ação B3 60K trades | Validar primeiro candle e horário efetivo de abertura |

## Verificações de compilação
- Sintaxe NTSL 4.4, tipos e declarações.
- Indexação dinâmica de séries `RetornoFechado[i]`.
- Indexação histórica de séries booleanas e inteiras.
- Disponibilidade e semântica de `NoPlot(1)` e `NoPlot(2)`.
- Recorrência de `EWMAQ` e `EMA25` durante reprocessamento.
- Ausência de erro de divisão por zero e de logaritmo inválido.
- Alinhamento visual do atraso de uma barra.

## Critérios de promoção
- Não promover para develop/principal antes de resolver V11-05.
- Exigir compilação real no Profit.
- Exigir evidência visual nos três grupos de mercado.
- Preservar screenshots/saídas e registrar data, versão Profit, ativo, período e parâmetros.
- Nenhum teste é considerado PASS sem evidência anexada.

## Governança
- SHA-256 canônico: `be708e4370e3e6817344a4e6bcf25d66556f9dbba52ab28be0e7b9ac13a9c464`
- Commit de referência: `3ba51ea907c67b424c3e5868d64f97a41c48e362`
