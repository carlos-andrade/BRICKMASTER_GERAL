---
projeto: "BRICKMASTER RAIZ"
repositorio: "carlos-andrade/BRICKMASTER_GERAL"
tipo_documento: "ESPECIFICACAO_INDICADOR_NTSL"
id_documento: "BM-VOL-DIR-60K-002"
titulo: "BM_VOL_DIRECIONAL_60K V2.0 — Impulso normalizado EWMA"
estado: "EXPERIMENTAL — COMPILACAO PROFIT PENDENTE"
versao: "2.0.0"
data_atualizacao: "2026-11-11"
escopo: "Indicador direcional em histograma para grafico de 60K trades"
dependencias: "NTSL 4.4; Close; Date; CurrentBar; Log; MediaExp; Sqrt"
sha256_codigo: "b58a415044757e8567c5d438d375903a3e901fc6df1172072d94e5f2435df7e1"
commit_codigo: "303405022892eb6a8fac77cbe85f410799165c91"
---

# BM_VOL_DIRECIONAL_60K V2.0

## 1. Objetivo

Evoluir o histograma direcional V1.0 para expressar o retorno atual em unidades da volatilidade EWMA estimada a partir de retornos anteriores. Continua a ser um unico indicador visual: histograma centrado em zero e linha de referencia zero.

## 2. Formula

Retorno logaritmico percentual da barra:

\[
r_t=100\ln(C_t/C_{t-1})
\]

Variancia EWMA estimada com retornos passados:

\[
h_{t-1}=EMA_{20}(r^2)_{t-1}
\]

Impulso direcional normalizado:

\[
Z_t=\frac{r_t}{\sqrt{h_{t-1}}}
\]

O periodo 20 e um parametro inicial experimental, nao um valor otimizado nem validado. A funcao MediaExp(periodo, serie) implementa a media exponencial documentada na NTSL; o deslocamento [1] faz o denominador usar a estimativa da barra anterior, evitando que o retorno atual participe da propria escala.

## 3. Interpretacao

- Z_t positivo: retorno positivo relativamente a volatilidade estimada anteriormente.
- Z_t negativo: retorno negativo relativamente a volatilidade estimada anteriormente.
- |Z_t| maior: movimento maior em unidades da escala EWMA anterior.
- Z_t igual a zero: retorno nulo, primeira barra da data civil, aquecimento insuficiente ou variancia anterior nula.

Z nao e probabilidade, previsao de continuidade, sinal de entrada ou medida direta de volatilidade absoluta. O indicador nao informa por si so se a volatilidade esta em expansao ou compressao.

## 4. Regras operacionais do indicador

- Grafico-alvo: 60K trades.
- Nao usar em graficos de ticks ou Renko.
- Periodo EWMA fixado em 20 barras nesta versao.
- Primeira barra de cada data civil nao calcula retorno entre sessoes.
- A estimativa EWMA usa a serie de retornos quadraticos, incluindo a regra de retorno zero na primeira barra da data.
- O indicador permanece em aquecimento ate CurrentBar() > periodoEWMA + 1.
- Se a variancia anterior for zero ou indisponivel, a saida e zero/cinza. A saida nao distingue visualmente aquecimento, variancia nula e retorno realmente nulo; isso e uma limitacao conhecida da V2.0.
- Sem alertas, ordens, classificacao automatica de regime ou integracao com o Giroscopio.

## 5. Diferenca para V1.0 e RV-60K

- V1.0: retorno logaritmico direcional percentual por barra.
- V2.0: retorno direcional dividido pelo desvio-padrao EWMA anterior.
- RV-60K: volatilidade realizada acumulada, sempre nao negativa.

Os tres conceitos nao devem ser tratados como equivalentes. O codigo V1.0 e o RV-60K original permanecem preservados.

## 6. Referencia NTSL

Manual NTSL 4.4:
- Secao 2.2 e 2.3: declaracao e execucao sequencial por candle; variaveis de serie e indexacao historica.
- Secao 19.4: CurrentBar().
- Secao 19.28: SetPlotType(), tipo 1 histograma e tipo 0 linha.
- Secao 19.29: SetPlotWidth().
- Secao 19.26: SetPlotColor().
- Secao 25.9: MediaExp(periodo, serie).
- Secao Log(): logaritmo natural.
- Secao Sqrt(): raiz quadrada.

## 7. Validacao obrigatoria

- [x] Fonte V2.0 criada em branch isolada.
- [x] Formula e limites documentados.
- [x] SHA-256 calculado para o ficheiro fonte.
- [ ] Compilar no Profit com Manual NTSL 4.4.
- [ ] Confirmar que a indexacao MediaExp(...)[1] e aceite pelo compilador instalado.
- [ ] Confirmar histograma positivo/negativo e linha zero.
- [ ] Testar aquecimento inicial e variancia anterior zero.
- [ ] Testar transicao de data civil e ausencia de retorno overnight.
- [ ] Comparar calculos exportados do Profit com referencia independente.
- [ ] Rever periodo 20 em estudo cronologico; nao otimizar com amostra de teste.

Nenhuma compilacao, backtest ou validacao de mercado e declarada nesta entrega.

## 8. Integridade

- SHA-256 do codigo: `b58a415044757e8567c5d438d375903a3e901fc6df1172072d94e5f2435df7e1`
- Commit do codigo: `303405022892eb6a8fac77cbe85f410799165c91`.
- Commit-base da branch: `aa5d1e7a23d557420562405074bfde869459763d`
- Estado: EXPERIMENTAL.

## 9. Proxima acao

Importar e compilar no Profit. Se houver erro em MediaExp(...)[1], corrigir com base na sintaxe efetivamente aceite pelo compilador e registar a alteracao e novo SHA-256. Depois validar visualmente no grafico de 60K trades antes de qualquer integracao.
