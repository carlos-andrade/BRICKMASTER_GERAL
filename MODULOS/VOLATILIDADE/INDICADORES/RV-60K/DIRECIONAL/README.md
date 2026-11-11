---
sha256_documento: cf87ce3f8a4c71785a8a455c90f27514bb473813d70ae4cbeccdbb803436dfa0
objetivo: Preservar a especificação e o histórico de validação do indicador
rastreabilidade: Commit de referencia e SHA-256 registados no cabeçalho
cadeia_autoridade: ESPECIFICACAO -> CODIGO -> TESTES -> EVIDENCIA
autoridade_documental: BRICKMASTER_GERAL
origem: Historico tecnico e evidencias do indicador BM_VOL_DIRECIONAL_60K
data_criacao: 2026-11-11
status: EXPERIMENTAL
projeto: "BRICKMASTER RAIZ"
repositorio: "carlos-andrade/BRICKMASTER_GERAL"
tipo_documento: "ESPECIFICACAO_INDICADOR_DIRECIONAL"
id_documento: "BM-VOL-DIR-60K-001"
titulo: "Retorno Logaritmico Direcional — 60K trades"
estado: "EXPERIMENTAL — COMPILACAO PROFIT PENDENTE"
versao: "1.0.0"
data_atualizacao: "2026-11-11"
fase: "Implementacao isolada"
escopo: "Histograma direcional complementar ao RV-60K"
dependencias: "NTSL 4.4; Close; Date; grafico 60K trades"
sha256_codigo: "25a9134ccfb8cfe29b8c8cb89e3417fedd681bff59a8e5dbd629c78a6a1157bf"
commit_codigo: "ca073e42f2af9193900a37d4caade80e293446a7"
---

# Retorno Logaritmico Direcional — 60K trades

## 1. Objetivo

Atender ao requisito visual de representar movimentos de alta acima da linha zero e movimentos de baixa abaixo da linha zero, em histograma, sem alterar nem corromper o indicador RV-60K original.

## 2. Distincao quantitativa obrigatoria

Este indicador calcula **retorno logaritmico direcional por barra**. Ele nao e a volatilidade realizada acumulada RV-60K. O RV-60K original permanece preservado como medida nao negativa:

\[
RV_t = 100\sqrt{\sum_i \ln(C_i/C_{i-1})^2}
\]

A nova serie direcional e:

\[
D_t = 100\ln(C_t/C_{t-1})
\]

- D_t > 0: barra com fechamento superior ao fechamento anterior.
- D_t < 0: barra com fechamento inferior ao fechamento anterior.
- D_t = 0: primeira barra da data civil, preco invalido ou variacao nula.

A magnitude expressa o retorno logaritmico percentual aproximado da barra. Nao deve ser interpretada como RV, previsao ou intensidade de risco calibrada.

## 3. Apresentacao

- Plot 1: histograma (SetPlotType 1), centrado em zero.
- Verde: valor positivo.
- Vermelho: valor negativo.
- Cinza: valor zero.
- Plot 2: linha horizontal de referencia em zero.
- Grafico-alvo: 60K trades; nao usar em ticks nem Renko.

## 4. Regra temporal

A primeira barra de cada nova data civil produz zero, preservando a politica de reset confirmada para o conjunto RV-60K. Barras seguintes com Close e Close[1] positivos calculam o retorno logaritmico.

## 5. Contrato e limites

Entrada: Date, Close e Close[1] validos e sequencia de barras do grafico de 60K trades.

Saida: serie direcional D_t em pontos percentuais logaritmicos por barra.

Dados ausentes ou precos nao positivos nao sao convertidos em movimento; a saida dessa barra e zero nesta versao experimental. Consumidores que necessitem distinguir zero real de dado invalido devem usar um contrato de qualidade separado antes da integracao com o Giroscopio.

Nao envia ordens, nao define thresholds, nao toma decisao operacional e nao substitui o modulo de risco soberano.

## 6. Validacao

- [x] Codigo fonte criado em branch feature.
- [x] SHA-256 do codigo calculado localmente e registado.
- [x] Uso de SetPlotType(1, 1) para histograma confirmado no Manual NTSL 4.4, secao 19.28.
- [x] Uso de SetPlotColor confirmado no Manual NTSL 4.4, secao 19.26.
- [ ] Compilacao no Profit.
- [ ] Inspecao visual de barras positivas e negativas em grafico 60K trades.
- [ ] Teste de transicao de data civil.
- [ ] Testes com preco ausente/invalido e igualdade entre fechamentos.
- [ ] Revisao e integracao em develop.

Nenhuma compilacao ou teste de mercado foi declarado como executado nesta entrega.

## 7. Integridade

- SHA-256 do codigo: `25a9134ccfb8cfe29b8c8cb89e3417fedd681bff59a8e5dbd629c78a6a1157bf`
- Commit do codigo: `ca073e42f2af9193900a37d4caade80e293446a7`
- Commit-base da branch: `aa5d1e7a23d557420562405074bfde869459763d`
- Estado: experimental; aguardando compilacao e evidencia visual no Profit.

## 8. Proxima acao

Compilar no Profit com o Manual NTSL 4.4 e aplicar no grafico de 60K trades. Confirmar que altas ficam acima de zero, baixas abaixo de zero e que a linha zero permanece visivel. Registar captura e resultado antes de promover a maturidade.

## Contexto Histórico

A V1.0 representa o retorno logarítmico direcional por barra em histograma centrado em zero. A V2.0 evolui para impulso direcional normalizado pela escala EWMA anterior. O RV-60K original permanece separado como volatilidade realizada acumulada.

## Estado

V1.0: EXPERIMENTAL; V2.0: referência evolutiva em pasta própria. A compilação V2.0 foi confirmada pelo utilizador; a validação quantitativa candle a candle permanece pendente.

## Evidências

O código-fonte V1.0, V2.0, auditoria matemática e evidência visual estão preservados em seus ficheiros e commits próprios.

## Validação

A V2.0 compilou e foi plotada no Profit conforme confirmação do utilizador e captura registada em V2.0/VALIDACAO_VISUAL.md. A paridade numérica e o tratamento de fronteira de sessão continuam pendentes.

## Resultado

O indicador direcional não substitui RV-60K, não é previsão, não é sinal de entrada e não envia ordens.

## Próxima Ação

Manter a V1.0 preservada; usar V2.0 como baseline experimental e desenvolver V2.1/V3.0 em diretórios isolados, com reconciliação por exportação do Profit.
