---
projeto: "BRICKMASTER RAIZ"
repositorio: "carlos-andrade/BRICKMASTER_GERAL"
modulo: "VOLATILIDADE / RV-60K / DIRECIONAL"
id_documento: "BM-VOL-DIR-60K-V2.1-EMA25-001"
indicador: "BM_VOL_DIRECIONAL_60K_002"
versao: "2.1.0"
status: "EXPERIMENTAL"
estado: "IMPLEMENTACAO NTSL CRIADA; COMPILACAO PROFIT PENDENTE"
data_criacao: "2026-11-15"
objetivo: "Adicionar EMA(25) ao impulso direcional, com reinicio por data civil"
dependencias: "NTSL 4.4; grafico de 60K trades; Close; Date; CurrentBar"
commit_referencia: "0f41731ff00491af0be9f9f048662853148208dd"
sha256_documento: "263f7189d9fcf53a60e4b955ad262711c9a021818fcd997321f1f2b9d8c72f55"
sha256_codigo_ntsl: "fd28a10e130b6b3dd68dfd83d51bd9d92eb4fa0f5e79864bdbe4a8a17459d477"
sha256_testes_sinteticos: "bc60d9012adc50f0d92d5456ebca7aeb14638cc69dd22230f19ea1e6529943b7"
---

# BM_VOL_DIRECIONAL_60K — V2.1 EMA(25) com reset diário

## 1. Escopo

Esta revisão preserva o indicador direcional V2.0 e acrescenta uma terceira saída gráfica: a EMA de 25 períodos aplicada à série `impulsoNormalizado`. O histograma original continua no Plot 1; a linha zero continua no Plot 2; a EMA(25) é apresentada no Plot 3.

A alteração não gera sinais, alertas, entradas, saídas ou ordens. O alvo permanece exclusivamente o gráfico de 60K trades, conforme o contrato original.

## 2. Fórmula e reset

O fator de suavização é:

\[
\alpha = \frac{2}{25+1} = \frac{1}{13}
\]

Dentro da mesma data civil:

\[
EMA_t = \alpha D_t + (1-\alpha)EMA_{t-1}
\]

Na primeira barra de uma nova data civil:

\[
EMA_t = D_t
\]

`D_t` representa o impulso direcional normalizado já calculado pelo indicador. Como o retorno entre sessões é excluído no código herdado, o impulso da primeira barra do dia é zero e a EMA diária inicia em zero. A barra seguinte passa a atualizar a média normalmente.

O reset é feito pela mudança de `Date`, não por um horário fixo. A série não transporta o valor da EMA do dia anterior.

## 3. Preservação e limites

- V2.0 permanece intacta e preservada.
- V2.1 é uma implementação isolada, experimental.
- O reset diário aqui especificado aplica-se à EMA(25) do impulso direcional.
- A variância EWMA original (período 20) foi preservada sem alteração. A auditoria anterior identificou que a inserção de retorno zero na fronteira de data pode contaminar essa variância; esse problema permanece aberto e não deve ser confundido com o reset da EMA(25).
- A compilação do novo fonte NTSL no Profit ainda não foi executada nesta entrega.
- Os testes Python cobrem a recorrência e o reset diário da EMA; não comprovam compilação NTSL, paridade Profit ou comportamento de mercado.

## 4. Testes sintéticos

Foram preparados seis testes para:
1. fator alpha de 2/26;
2. inicialização na primeira barra de cada sessão;
3. ausência de carry-over entre sessões;
4. recorrência exponencial dentro do dia;
5. invariância para série constante;
6. rejeição de vetores com comprimentos diferentes.

Resultado da execução local: **6 testes aprovados**. Trata-se de validação sintética da regra EMA, não de validação no Profit.

Comando:

```bash
python -m unittest -v test_bm_vol_direcional_60k_ema25_daily_reset.py
```

## 5. Próxima validação obrigatória

1. Importar o fonte V2.1 no Profit e compilar.
2. Aplicar em gráfico de 60K trades.
3. Confirmar três plots: histograma direcional, linha zero e EMA(25).
4. Exportar valores de `Date`, impulso direcional e EMA para ao menos duas sessões consecutivas.
5. Confirmar que a primeira barra de cada nova data reinicia a EMA e que a segunda barra usa exclusivamente a EMA do mesmo dia.
6. Auditar separadamente a contaminação da variância EWMA herdada da V2.0 antes de qualquer promoção.

## 6. Governança

- Branch: `feature/bm-vol-direcional-60k-v2-1-ema25-daily-reset`
- Commit de referência/base: `0f41731ff00491af0be9f9f048662853148208dd`
- Fonte NTSL SHA-256: `fd28a10e130b6b3dd68dfd83d51bd9d92eb4fa0f5e79864bdbe4a8a17459d477`
- Testes sintéticos SHA-256: `bc60d9012adc50f0d92d5456ebca7aeb14638cc69dd22230f19ea1e6529943b7`
- Estado: **EXPERIMENTAL — NÃO PROMOVER PARA PRODUÇÃO**.
