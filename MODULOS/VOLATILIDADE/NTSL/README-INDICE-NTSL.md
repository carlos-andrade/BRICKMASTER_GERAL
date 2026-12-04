---
projeto: "BRICKMASTER RAIZ"
repositorio: "carlos-andrade/BRICKMASTER_GERAL"
modulo: "VOLATILIDADE / NTSL"
id_documento: "BM-VOL-NTSL-INDEX-001"
versao: "1.0.0"
estado: "CENTRALIZACAO EM BRANCH FEATURE; REVISAO E VALIDACAO PENDENTES"
data_atualizacao: "2026-12-04"
manual_referencia: "Manual NTSL 4.4 — 03-08-2026"
branch: "feature/volatilidade-ntsl-centralizacao"
---

# Volatilidade — fontes NTSL centralizados

Esta pasta concentra os fontes NTSL dos indicadores de volatilidade destinados ao gráfico de **60K trades**. A centralização não significa aprovação técnica, compilação ou promoção para produção.

## Inventário

| Arquivo | Escopo | Estado |
|---|---|---|
| [RV_60K_V1.0.src](RV_60K_V1.0.src) | Volatilidade realizada intradiária acumulada | Validação funcional documentada; revisão do PR pendente |
| [BM_VOL_DIRECIONAL_60K_V1_0.src](BM_VOL_DIRECIONAL_60K_V1_0.src) | Retorno, MAD, RMS curto/longo, Drift, ER, pressão e VR | EXPERIMENTAL |
| [BM_VOL_DIRECIONAL_60K_V1_1.src](BM_VOL_DIRECIONAL_60K_V1_1.src) | Métricas expandidas, EWMA e EMA(25), cálculo deslocado para barra fechada | EXPERIMENTAL — bloqueio V11-05 |
| [BM_VOL_DIRECIONAL_60K_V2_1.src](BM_VOL_DIRECIONAL_60K_V2_1.src) | Impulso direcional normalizado por EWMA e EMA(25) diária | EXPERIMENTAL — auditoria da EWMA pendente |

## Proveniência, integridade e commits de origem

### RV_60K_V1.0
- SHA-256 declarado no fonte: `adc09d82d80a5d052bd4a483748c78cb9f61d0c95770ca9e94753f92ce054688`
- Commit de referência declarado no fonte: `74c506da5569eb4cd9de93cf7c51732e03c12d76`
- Não foi alterado nesta centralização.

### BM_VOL_DIRECIONAL_60K V1.0
- SHA-256 canônico declarado no fonte: `b5601057b2d23c2c91d1c1ef4c8346d21524896d01d0c62936116f29d492f99a`
- Commit de referência de origem: `aa55c559e004fbed2881f583753ae18ea8d3e901`
- Commit de cópia nesta branch: `bdb826da93788f6387165e1ecfc3bb563548e731`

### BM_VOL_DIRECIONAL_60K V1.1
- SHA-256 canônico declarado no fonte: `9470bb0d89ee1789cc5667fcf55341956802fea41a50bc46c42c6023a48f28fa`
- Commit de referência de origem da fonte: `e975917ca0505e3aa1ed47c9a71ced500b3ce61d`
- Commit de cópia nesta branch: `278dd5abe386fc3b50fb161f6757db8c6eaa0377`

### BM_VOL_DIRECIONAL_60K V2.1
- SHA-256 canônico declarado na documentação de origem: `fd28a10e130b6b3dd68dfd83d51bd9d92eb4fa0f5e79864bdbe4a8a17459d477`
- Commit de referência de origem: `6b2b026f16efaac44c89b60765700c61d87b03ac`
- Commit de cópia nesta branch: `2721947593ec3bdacb8b07cf43661e1d721bbef4`

**Nota de integridade:** os SHA-256 acima foram transcritos dos metadados/documentos de origem. Não foram recalculados nesta operação. Os commits de cópia identificam os commits GitHub que gravaram os arquivos na branch de centralização.

## Bloqueios técnicos conhecidos

1. **V1.0:** não há comprovação de compilação Profit no registo da PR de origem. Não promover sem compilação e reconciliação.
2. **V1.1:** o cenário V11-05 permanece bloqueador. Uma transição de data não prova, por si só, que o histórico carregado contém a abertura real do pregão. Compilação Profit, replay e validação visual não foram executados.
3. **V2.1:** a documentação de origem registra seis testes sintéticos da recorrência EMA, mas não comprova compilação Profit. A variância EWMA herdada mantém uma pendência de contaminação na fronteira diária identificada em auditoria anterior.
4. **RV_60K V1.0:** preservado sem alterações; a documentação registra validação funcional com evidências Profit, mas revisão global do PR pendente.

## Regras de uso e promoção

- Gráfico-alvo: 60K trades; não substituir por Renko ou gráfico de ticks.
- Não enviar ordens; estes fontes são indicadores descritivos.
- Não fundir métricas ou versões por conveniência.
- Preservar cada fonte e sua proveniência.
- Fluxo de promoção: feature → develop → validação → principal.
- Não considerar qualquer fonte como produção até satisfazer os gates de compilação, replay, reconciliação e revisão documental aplicáveis.

## Commit de referência desta organização

Branch: `feature/volatilidade-ntsl-centralizacao`

Commit da criação deste índice: será registrado após a gravação deste arquivo.
