---
projeto: "BRICKMASTER RAIZ"
repositorio: "carlos-andrade/BRICKMASTER_GERAL"
modulo: "VOLATILIDADE / NTSL"
id_documento: "BM-VOL-NTSL-INDEX-001"
versao: "1.0.0"
estado: "CENTRALIZACAO EM FEATURE; REVISAO PENDENTE"
data_atualizacao: "2026-12-04"
manual_referencia: "Manual NTSL 4.4 — 03-08-2026"
branch: "feature/centralizar-volatilidade-ntsl-develop"
---

# Volatilidade — índice dos fontes NTSL

Esta pasta reúne fontes NTSL de volatilidade destinados ao gráfico de **60K trades**. A centralização preserva versões e proveniência; não representa aprovação para produção.

## Inventário

| Arquivo | Escopo | Estado |
|---|---|---|
| [RV_60K_V1.0.src](RV_60K_V1.0.src) | Volatilidade realizada intradiária acumulada | Validação funcional documentada; revisão documental pendente |
| [BM_VOL_DIRECIONAL_60K_V1_0.src](BM_VOL_DIRECIONAL_60K_V1_0.src) | Retorno, MAD, RMS curto/longo, Drift, ER, pressão e VR | EXPERIMENTAL |
| [BM_VOL_DIRECIONAL_60K_V1_1.src](BM_VOL_DIRECIONAL_60K_V1_1.src) | Métricas expandidas, EWMA e EMA(25), cálculo de barra fechada | EXPERIMENTAL — V11-05 bloqueador |
| [BM_VOL_DIRECIONAL_60K_V2_1.src](BM_VOL_DIRECIONAL_60K_V2_1.src) | Impulso direcional normalizado por EWMA e EMA(25) diária | EXPERIMENTAL — auditoria EWMA pendente |

## Proveniência, SHA-256 e commits

Os SHA-256 abaixo são os valores canônicos declarados nos fontes/documentos de origem. Não foram recalculados nesta centralização. Os commits de cópia identificam a gravação dos arquivos nesta branch.

### RV_60K_V1.0
- SHA-256 declarado: `adc09d82d80a5d052bd4a483748c78cb9f61d0c95770ca9e94753f92ce054688`
- Commit de referência declarado: `74c506da5569eb4cd9de93cf7c51732e03c12d76`
- Preservado sem alteração nesta feature.

### BM_VOL_DIRECIONAL_60K V1.0
- SHA-256 declarado: `b5601057b2d23c2c91d1c1ef4c8346d21524896d01d0c62936116f29d492f99a`
- Commit de origem: `aa55c559e004fbed2881f583753ae18ea8d3e901`
- Commit de cópia: `70bc77db21ce5658fd49120dee28ca8f7de725fd`

### BM_VOL_DIRECIONAL_60K V1.1
- SHA-256 declarado: `9470bb0d89ee1789cc5667fcf55341956802fea41a50bc46c42c6023a48f28fa`
- Commit de origem da fonte: `e975917ca0505e3aa1ed47c9a71ced500b3ce61d`
- Commit de cópia: `0a24c8242186b0d3e22029418a8fa4de169d47cf`

### BM_VOL_DIRECIONAL_60K V2.1
- SHA-256 declarado na documentação de origem: `fd28a10e130b6b3dd68dfd83d51bd9d92eb4fa0f5e79864bdbe4a8a17459d477`
- Commit de origem: `6b2b026f16efaac44c89b60765700c61d87b03ac`
- Commit de cópia: `39bb014fa59ca0e09c50b59cf4745e5f1c1db756`

## Bloqueios e limites conhecidos

1. **V1.0:** não há comprovação de compilação Profit no registo da PR de origem. Exigir compilação e reconciliação antes de promoção.
2. **V1.1:** V11-05 continua bloqueador: a mudança de data não prova que o histórico carregado contém a abertura real do pregão. Compilação, replay e validação visual no Profit não foram executados.
3. **V2.1:** a origem registra seis testes sintéticos da recorrência EMA, mas não comprova compilação Profit. A variância EWMA herdada mantém pendência de contaminação na fronteira diária, identificada em auditoria anterior.
4. **RV_60K V1.0:** a documentação de origem registra validação funcional com evidências Profit; a revisão documental global permanecia pendente.

## Regras de promoção

- Alvo operacional de gráfico: 60K trades; não substituir por Renko ou gráfico de ticks.
- Os fontes são indicadores descritivos: não enviam ordens.
- Não fundir versões nem apagar históricos.
- Fluxo: feature → develop → validação → principal.
- Nenhuma versão passa a produção sem compilação Profit, replay/reconciliação e revisão documental aplicáveis.

## Commit de referência desta organização

Branch: `feature/centralizar-volatilidade-ntsl-develop`

Commit deste índice: registrado pelo GitHub após a gravação deste arquivo.
