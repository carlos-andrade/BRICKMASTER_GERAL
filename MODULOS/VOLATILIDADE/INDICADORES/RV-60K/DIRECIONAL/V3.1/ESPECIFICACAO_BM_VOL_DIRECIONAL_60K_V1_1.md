# BM_VOL_DIRECIONAL_60K — Especificação V1.1

## Identificação
- Projeto: BRICKMASTER RAIZ
- Módulo: Volatilidade / Indicadores / RV-60K / Direcional
- Versão: V1.1
- Estado: ESPECIFICAÇÃO APROVADA; IMPLEMENTAÇÃO NÃO VALIDADA
- Base histórica: V1.0 preservada na branch `feature/bm-vol-direcional-60k-ntsl-v1`
- Manual de referência: Manual NTSL 4.4 — 03-08-2026
- Commit de referência: `7584fe8f704445e9921df58bf3054b7da3267348` (referência histórica informada; confirmar HEAD antes da implementação)

## 1. Regra soberana de início diário
O indicador inicia a amostra na abertura do primeiro candle registrado para cada nova data do gráfico.

- A primeira barra da nova data é identificada pela mudança de `Date()` em relação à barra anterior.
- O preço inicial de referência é `Open` dessa primeira barra.
- A primeira variação intrabar diária, quando a barra estiver fechada, é calculada entre `Open` e `Close` do primeiro candle.
- Para candles seguintes, o retorno é calculado entre o fechamento do candle anterior e o fechamento do candle corrente.
- Nenhuma barra da data anterior participa das métricas do novo dia.
- A regra não depende de horário fixo, relógio do computador, horário de carregamento do Profit ou momento de inserção do indicador.

### Limitação de histórico
Para provar que uma barra é a primeira do dia, o processamento precisa ter acesso à barra imediatamente anterior e detectar a mudança de `Date()`. Se o histórico carregado começar no meio do dia, sem qualquer barra anterior que permita identificar a transição de data, o indicador não pode presumir que a primeira barra carregada seja a abertura. A sessão deve ser marcada como incompleta/indisponível, sem fabricar uma abertura.

## 2. Recálculo histórico e determinismo
O Manual NTSL 4.4 descreve execução sequencial candle a candle, reprocessamento de candles passados e múltiplas execuções do último/penúltimo candle. Também documenta que variáveis globais podem conservar valores entre execuções, enquanto séries indexadas têm comportamento próprio por candle.

Consequências:
- Não usar acumulação global irreversível sem chave de barra e proteção contra reprocessamento.
- Preferir séries indexadas e recorrências determinísticas, reconstruídas candle a candle.
- Não usar `LastBarOnChart()` para suprimir a reconstrução histórica.
- A lógica deve produzir o mesmo valor para uma barra independentemente do número de vezes que ela seja reprocessada.
- O indicador não pode usar valor de fechamento de candle ainda em formação para publicar métrica como fechada. O alinhamento da série/plot precisa ser validado no Profit.

## 3. Métricas V1.1
- Retorno logarítmico percentual.
- MAD robusto.
- RMS curto.
- RMS longo.
- EWMA de volatilidade com semente documentada.
- Drift.
- Efficiency Ratio (ER).
- Pressão direcional = Drift / MAD anterior.
- Pressão efetiva = Pressão direcional × ER.
- Razão de volatilidade (VR) = RMS curto / RMS longo.
- EMA(25) da métrica selecionada, plot secundário, mesma escala e reset diário.

## 4. Convenções matemáticas
- Retorno: (r_t = 100\ln(P_t/P_{t-1})), com o primeiro retorno do dia usando (P_{t-1}=Open) da primeira barra diária e (P_t=Close) dessa barra.
- MAD: (1.4826\times median(|r_i-median(r)|)).
- RMS: raiz da média dos retornos ao quadrado na janela.
- EWMA: semente pela média dos primeiros (P) retornos quadráticos válidos; depois (q_t=\alpha r_t^2+(1-\alpha)q_{t-1}), (alpha=2/(P+1)), EWMA (=\sqrt{q_t}).
- Drift: média aritmética dos retornos na janela configurada.
- ER: (|\sum r_i|/\sum |r_i|); se denominador zero, ER=0.
- Pressão: Drift / MAD anterior; indisponível quando MAD anterior não for positivo.
- Pressão efetiva: Pressão × ER.
- VR: RMS curto / RMS longo; indisponível quando RMS longo não for positivo.
- EMA(25): (alpha=2/26); semente no primeiro valor válido da métrica selecionada no dia.

## 5. Regras de integridade
- Uma métrica por gráfico via parâmetro `Modo`.
- EMA(25) é sempre o segundo plot quando a métrica selecionada estiver disponível.
- Janelas limitadas a 20 observações nesta versão, salvo revisão formal.
- Dados inválidos quebram continuidade e reiniciam warm-up; nunca inserir retorno zero sintético.
- Sem lookahead; sem uso de candle em formação em métricas declaradas fechadas.
- Sem ordens, sinais operacionais, gestão de risco ou integração com o Giroscópio.
- Gráfico-alvo: 60K trades. A NTSL pode não conseguir impor o tipo de gráfico; isso deve permanecer como requisito operacional.

## 6. Parâmetros de sessão
Não há horário fixo configurado nesta versão. A fronteira diária é exclusivamente a mudança de data observada na série do gráfico. Produtos com sessões noturnas ou datas de negociação diferentes exigirão contrato de sessão específico antes de serem suportados.

## 7. Critérios de aceitação
1. O primeiro candle de cada data inicia a amostra.
2. O preço inicial diário é o `Open` desse primeiro candle.
3. A métrica não herda retornos do dia anterior.
4. Inserir o indicador após a abertura reconstrói o histórico disponível desde o primeiro candle diário.
5. Histórico sem evidência da primeira barra diária não é tratado como sessão completa.
6. Reprocessar candle não duplica observações nem altera resultado final.
7. A barra em formação não é apresentada como fechada.
8. EMA(25) reinicia no primeiro valor válido de cada dia.
9. A V1.0 permanece intacta.
10. Compilação e validação visual no Profit são obrigatórias antes de qualquer promoção.

## 8. Evidências e limitações
- O Manual NTSL 4.4 sustenta a execução sequencial e o reprocessamento histórico.
- O manual documenta séries e variáveis globais, mas não constitui evidência de compilação desta implementação.
- Nenhuma compilação Profit, replay, backtest ou validação visual foi executada nesta etapa.
- A implementação NTSL deverá ser revisada para garantir sintaxe, indexação, alinhamento de barras fechadas e idempotência antes de ser considerada candidata a validação.

## 9. Governança
- Branch: `feature/bm-vol-direcional-60k-v1-1`
- SHA-256 canônico: `150f18eede84ee8c44d2b601b232993ec94ecfac2519282a86d6bf291d4bf729`
- Commit de referência: `BASE_FEATURE_V1_0`
