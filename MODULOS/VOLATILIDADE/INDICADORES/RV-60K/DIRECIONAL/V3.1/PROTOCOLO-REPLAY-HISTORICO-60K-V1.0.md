---
projeto: "BRICKMASTER RAIZ"
repositorio: "carlos-andrade/BRICKMASTER_GERAL"
tipo_documento: "PROTOCOLO_DE_VALIDACAO_EMPIRICA"
id_documento: "BM-VOL-DIR-60K-REPLAY-001"
titulo: "Protocolo de replay histórico — BM_VOL_DIRECIONAL_60K V3.1"
status: "EXPERIMENTAL — PROTOCOLO PARA EXECUÇÃO"
versao: "1.0.0"
data_criacao: "2026-11-13"
data_atualizacao: "2026-11-13"
rastreabilidade: "Base develop/aa55c559e004fbed2881f583753ae18ea8d3e901; branch feature/volatilidade-v31-replay-60k-protocolo"
commit_referencia: "aa55c559e004fbed2881f583753ae18ea8d3e901"
sha256_canonico: "236bbf31acf6b86358ea88dbf199a6083f5d4bbca91048fa6eeedecc00eceb22"
---

# Protocolo de replay histórico — BM_VOL_DIRECIONAL_60K V3.1

## 1. Objetivo e limite

Definir procedimento reproduzível para avaliar a referência Python V3.1 em histórico real. Mede integridade temporal, comportamento estatístico, estabilidade e sensibilidade. Não procura maximizar lucro, criar sinais, otimizar thresholds ou provar a hipótese de 1%.

**Este documento não afirma que existe histórico 60K disponível, que o replay foi executado ou que algum resultado foi aprovado.** A execução depende de dados compatíveis e licenciados.

## 2. Unidade de observação: gráfico 60K trades

Cada observação é uma **barra fechada do gráfico 60K trades**, tal como exportada pela plataforma de origem. “60K” identifica a configuração de agregação do gráfico; não significa 60 mil segundos, 60 mil ticks, 60 mil linhas CSV ou Renko. Uma linha do dataset representa uma barra, não um negócio individual. A quantidade de negócios por barra, se disponível, é metadado e não deve ser presumida constante.

Não reconstruir barras 60K a partir de prints individuais por aproximação. Se só houver negócios individuais, a regra de construção deve ser especificada e reconciliada com o Profit num projeto separado antes deste replay.

## 3. Escopo e exclusões

Incluído: referência Python isolada; barras fechadas; retornos, MAD, RMS curto/longo, EWMA, Drift, ER, pressão e VR; qualidade, cobertura, estabilidade, sensibilidade e avaliação cronológica OOS.

Excluído: NTSL, equivalência Profit/MediaExp, Giroscópio, outros módulos, VWAP/TWAP, VIX, cumulative delta, fluxo, calendário macro, sinais, ordens, execução, estratégia e promessa de rentabilidade. Nenhum acoplamento nesta fase.

## 4. Contrato do dataset

CSV UTF-8, uma linha por barra 60K fechada, ordenação crescente. Campos obrigatórios:

| Campo | Tipo | Regra |
|---|---|---|
| `instrument` | string | Identificador inequívoco do ativo/contrato |
| `session_id` | string | Sessão de negociação identificada pela fonte |
| `bar_seq` | integer | Sequência única e crescente dentro da sessão |
| `bar_close_ts` | ISO-8601 com fuso | Timestamp de fechamento, sem inferir timezone |
| `close` | decimal | Finito e estritamente positivo |
| `chart_type` | string | Valor literal `60K_TRADES` |
| `source_id` | string | Plataforma, feed e tipo de exportação |

Manifesto obrigatório: mercado/bolsa, instrumento e especificação contratual; fornecedor/feed e versão de exportação; definição documentada do gráfico 60K; timezone/calendário; intervalo, sessões e contagem de barras; ajustes/rolagem/leilões; ficheiro, bytes e SHA-256; extração e limitações.

OHLC, `volume`, `trade_count` e timestamp de abertura são opcionais. Se existirem, preservar e documentar a semântica; não presumir unidade. Não alterar fórmulas V3.1 com base nesses campos sem nova versão.

## 5. Portas de qualidade

`BLOCKED` se: não houver prova de barras fechadas 60K; origem/instrumento/sessão/timezone forem ambíguos; manifesto ou hash faltar; close inválido; chave `(instrument, session_id, bar_seq)` duplicada; timestamp inválido/fora de ordem; sessão não identificável; lacunas inexplicadas; mistura de ativos, feeds ou configurações sem segregação.

Não corrigir silenciosamente, interpolar, forward-fill, apagar outliers ou fabricar retornos. Quarentenar problemas com valor original, regra, motivo e aprovação. RAW imutável.

## 6. Preparação e congelamento

1. Preservar RAW e calcular SHA-256 de cada ficheiro e manifesto.
2. Validar contrato e produzir relatório de qualidade.
3. Criar derivado normalizado ligado ao hash RAW e à versão do transformador.
4. Ordenar por instrumento, sessão e sequência; nunca concatenar sessões.
5. Congelar dataset, código, parâmetros, ambiente e partições antes do replay.
6. Qualquer alteração gera novo ID de dataset/execução; não sobrescrever evidência.

## 7. Cálculo e causalidade

Executar a referência sem mudar a matemática V3.1:
- retorno `100 * ln(C_t/C_(t-1))`;
- MAD sobre janela exata de retornos anteriores;
- RMS curto e longo sobre janelas exatas anteriores;
- EWMA com seed/reset descritos na especificação V3.1;
- Drift e ER com janela incluindo o retorno corrente fechado;
- pressão = Drift / MAD anterior, apenas se MAD > 0;
- pressão efetiva = pressão × ER;
- VR = RMS curto / RMS longo, apenas se denominador > 0.

Nenhuma janela atravessa sessão ou lacuna. `None` é indisponível; zero é válido. Não preencher `None` com zero. Não usar valores futuros.

**Risco conhecido da implementação atual:** `calculate` deriva retornos de closes adjacentes. O adaptador deve provar continuidade e converter cada quebra numa barreira explícita que invalide retorno/janelas afetados. Não reordenar dados silenciosamente para ocultar problemas.

## 8. Separação temporal

Não usar split aleatório. Separar por sessões completas, em ordem cronológica:
- 60% sessões mais antigas: calibração/desenvolvimento;
- 20% seguintes: validação;
- 20% mais recentes: teste final OOS.

Congelar as datas e contagens efetivas antes de ver resultados. Janelas 5/10/20 são candidatos iniciais, não parâmetros otimizados. Seleção de parâmetros, se necessária, ocorre apenas na calibração; validação mede instabilidade. Teste final permanece intocado. Se for usado para alterar decisões, deixa de ser OOS e será necessário reservar período futuro novo.

Aplicar embargo entre partições de pelo menos o maior lookback configurado, em barras 60K completas. Não dividir uma sessão entre partições. Documentar barras removidas.

## 9. Execução por instrumento/partição

1. Validar manifesto, hashes, qualidade e continuidade.
2. Executar versão congelada em batch determinístico.
3. Guardar uma saída por barra, inclusive métricas indisponíveis.
4. Guardar logs, versão Python, dependências, parâmetros e duração.
5. Executar testes de causalidade/invariância.
6. Produzir estatísticas por sessão e partição.
7. Comparar calibração/validação; abrir OOS apenas após congelamento.
8. Repetir a execução e verificar igualdade dos resultados.

A saída inclui chave da barra, ID/hash do dataset, código, parâmetros e todas as métricas. Proibidas colunas ou classificações `BUY`, `SELL`, `LONG`, `SHORT`, `ENTRY`, `EXIT`.

## 10. Avaliação — sem otimização de lucro

Por instrumento, sessão e partição, reportar:
- cobertura de cada métrica e indisponibilidades;
- mediana, média, desvio-padrão, quantis 5/25/75/95 e extremos;
- distribuição de MAD, RMS curto/longo, EWMA, Drift, ER, pressão e VR;
- estabilidade entre sessões e partições;
- sensibilidade a pequenas alterações de janela;
- comportamento em outliers e após gaps;
- reprodutibilidade.

Não afirmar que VR prevê movimentos, Drift antecipa direção ou qualquer métrica é rentável com base em estatística descritiva. Alegação preditiva exige protocolo separado, hipótese pré-registada, alvo, baseline e teste OOS.

## 11. Testes de aceitação

- Replay repetido produz resultados idênticos.
- Saídas são finitas ou indisponíveis.
- `None` permanece indisponível.
- Janelas exatas, contíguas e intrassessão.
- Nenhuma métrica usa barras futuras; alterar barra futura não altera saídas anteriores.
- Mudança de sessão/gap invalida retornos e janelas afetados.
- RMS curto e longo são distintos e expostos.
- VR indisponível quando RMS longo é zero.
- Drift e ER permanecem separados.
- Amostras manuais independentes reconciliam os cálculos.
- Manifesto, hashes e relatório de qualidade existem.

Testes sintéticos não substituem dados reais. Validar Python não certifica Profit/NTSL.

## 12. Gates

| Gate | Critério | Estado inicial |
|---|---|---|
| G0 Dados | RAW, manifesto, origem e hash | BLOCKED — dados não fornecidos |
| G1 Semântica 60K | Prova da construção e fechamento das barras | BLOCKED |
| G2 Qualidade | Sem erros críticos; quarentena documentada | PENDENTE |
| G3 Replay | Execução determinística e causal | PENDENTE |
| G4 Calibração | Distribuições e sensibilidade | PENDENTE |
| G5 Validação | Estabilidade em sessões posteriores | PENDENTE |
| G6 OOS | Teste final intocado e relatório congelado | PENDENTE |
| G7 Profit | Reconciliação independente | FORA DO ESCOPO |

`PASS` exige evidência. `BLOCKED` significa dependência ausente. `FAIL` significa critério testado e não satisfeito. Ausência de execução nunca é `PASS`.

## 13. Artefactos por execução

`dataset-manifest.json`; relatório de qualidade/quarentena; SHA-256 de RAW, manifesto, código e parâmetros; parâmetros congelados; partições/embargo; saída completa; logs/ambiente; relatório estatístico; relatório de causalidade; decisão por gate e limitações. Respeitar direitos/licenças do fornecedor. Não incluir credenciais ou dados pessoais.

## 14. Critério de conclusão e próxima ação

O protocolo só conclui quando G0–G6 forem avaliados com evidências. V3.1 só poderá passar de experimental para validada após revisão independente de dados, código, resultados e limitações. Isso não significa rentabilidade, produção ou integração automática.

Próxima ação: obter export histórico genuíno do Profit de um instrumento/período identificados, com barras fechadas 60K e metadados de sessão. Preservar RAW, calcular hash e preencher o manifesto. Não executar replay antes de G0 e G1 passarem.

---
Histórico preservado: este protocolo não altera V3.0, especificação matemática, referência Python ou testes existentes.
