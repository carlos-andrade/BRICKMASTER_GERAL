---
repositorio: carlos-andrade/BRICKMASTER_GERAL
tipo_documento: REFERENCIA_MATEMATICA_INDEPENDENTE
fase: F2 — PESQUISA E REFERENCIA
id_documento: BM-VOL-DIR-60K-V3-REFERENCE-001
titulo: "Referência matemática independente — V3.0"
status: EXPERIMENTAL
data_criacao: 2026-11-11
data_atualizacao: 2026-11-11
origem: Pesquisa quantitativa do indicador BM_VOL_DIRECIONAL_60K V3.0
autoridade_documental: BRICKMASTER_GERAL
cadeia_autoridade: ESPECIFICACAO -> REFERENCIA INDEPENDENTE -> TESTES -> EVIDENCIA PROFIT
rastreabilidade: commit Git e SHA-256 registados no cabeçalho
escopo: Implementação Python independente das fórmulas candidatas V3.0
objetivo: Testar propriedades matemáticas e preparar reconciliação com exportações do Profit
dependencias: Python 3; biblioteca padrão; dados Close e sessão para reconciliação posterior
projeto: BRICKMASTER RAIZ
modulo: VOLATILIDADE
id: BM-VOL-DIR-60K-V3-REFERENCE-001
tipo: REFERENCIA_MATEMATICA_INDEPENDENTE
versao: 1.0.0
estado: EXPERIMENTAL — REFERENCIA SINTETICA
data: 2026-11-11
commit_referencia: e8d9b4164ea7d1eeb794ca03cf355978cc11a29c
sha256_codigo: a8e564e861f23dc5de59462be57dd8063a95927323f83f316614ba2ce2e03c36
sha256_testes: caa4f4f44fd4c389d640018c4094ace018f825f33bdec90cded07ea20ee1f7c5
sha256_documento: a8c1e5e310f5f2612079542c9c22e01691a79412f1f5d93478c8a1546435ad2b
---

# Referência matemática independente — BM_VOL_DIRECIONAL_60K V3.0

## Finalidade

Implementação Python independente das fórmulas candidatas da V3.0 para permitir testes determinísticos e futura reconciliação com exportações do Profit. Não é código NTSL, não reproduz a seed proprietária da \`MediaExp\` e não certifica desempenho em mercado real.

## Componentes

- Retorno logarítmico percentual, com \`None\` em fronteira de sessão ou preço inválido.
- Escala MAD: \`1.4826 * median(abs(r - median(r)))\`.
- Escala RMS: \`sqrt(mean(r²))\`.
- EWMA: \`alpha=2/(period+1)\`; seed explicitamente definida como média dos primeiros \`period\` retornos quadráticos válidos.
- Consenso: mediana de MAD, EWMA e RMS, exigindo os três estimadores presentes. Zero é estimativa válida; consenso zero não permite divisão.
- ER: \`abs(sum(r))/sum(abs(r))\`, usando janela retrospectiva e incluindo a barra corrente já observada, limitada à sessão corrente.
- Escore direcional: \`(retorno_corrente / escala_consenso_anterior) * ER\`.
- Razão de volatilidade: RMS curto / RMS longo, ambos estritamente anteriores.
- Semivariâncias positivas e negativas: média de quadrados positivos/negativos na janela retrospectiva, limitada à sessão corrente.

## Convenções e limitações

1. As funções usam apenas biblioteca padrão do Python.
2. A EWMA reinicia estado e seed após mudança de sessão e após retorno ausente/não finito; a escala é publicada antes de incorporar o retorno da barra corrente.
3. MAD/RMS exigem uma janela contígua exata de N observações anteriores, todas válidas e da mesma sessão. Não saltam lacunas nem atravessam fronteiras.
4. ER e semivariâncias exigem uma janela contígua exata de N retornos até à barra corrente, sem saltar lacunas e sem atravessar sessões.
5. A referência pressupõe barras fechadas. Para barra em formação, o resultado é provisório e não está implementado aqui.
6. MAD pode ser zero em séries discretas/constantes; zero não é convertido artificialmente em valor positivo.
7. Se faltar qualquer um dos três estimadores do consenso, o consenso é \`None\`.
8. Não existem dados reais de 60K trades nesta entrega. Os testes são sintéticos.
9. O período 20 e as janelas são parâmetros de pesquisa, não parâmetros otimizados.
10. A escala de retorno é percentual por barra; não comparar diretamente com ATR em pontos ou volatilidade temporal.

## Execução

\`\`\`bash
python -m unittest discover -v -s . -p 'test_bm_vol_direcional_60k_v3_reference.py'
\`\`\`

## Resultado de teste registado

21 testes unitários sintéticos estão definidos. A PR #49 foi integrada em develop, mas os registos consultados não demonstram CI verde; não declarar aprovação de execução. Os testes verificam propriedades matemáticas e tratamento de entradas, não a compilação NTSL, paridade com Profit ou rentabilidade.

## Próxima etapa

Obter exportação do Profit contendo pelo menos timestamp, data/sessão, Close e saída V2.0 para o mesmo gráfico 60K. Sem essa amostra, não é possível reconciliar a seed da EWMA, a série real de retornos, a distribuição dos estimadores nem definir tolerância numérica de paridade.

## Integridade

- Código: \`bm_vol_direcional_60k_v3_reference.py\`
- SHA-256 código: `a8e564e861f23dc5de59462be57dd8063a95927323f83f316614ba2ce2e03c36`
- Testes: \`test_bm_vol_direcional_60k_v3_reference.py\`
- SHA-256 testes: `82572efc8531dc57bf7815e293ca281f4a32f834d86b97efad7adfc2bbaf6444`
- SHA-256 deste documento: consultar o campo sha256_documento; o campo foi normalizado como HASH no cálculo.
- Commit de referência anterior: \`07afef5a50b13e797e777a6ce3bdc5481c7060cf\`
- Estado: EXPERIMENTAL — NÃO INTEGRADO NO PROFIT.

## Contexto Histórico

A referência independente foi criada para avaliar MAD, EWMA, RMS, ER, semivariâncias e expansão/compressão antes de uma implementação NTSL.

## Estado

EXPERIMENTAL — referência sintética; não é código Profit nem implementação de produção.

## Evidências

A suíte contém 21 testes sintéticos. O merge da PR #49 não substitui a evidência de execução CI PASS. Os hashes do código e dos testes estão no cabeçalho.

## Validação

Os testes verificam fórmulas, sinal, escala, dados inválidos, fronteiras de sessão e consistência do escore. Não validam paridade com Profit.

## Resultado

A referência é reproduzível com biblioteca padrão do Python e mantém dados inválidos/fronteiras como ausência, sem zero sintético.

## Próxima Ação

Executar a referência sobre exportação real do gráfico 60K e reconciliar valores com a V2.0 no Profit.


## Reconciliação pós-PR #49 — 2026-11-11

A correção de janelas contíguas e reset da EWMA foi integrada em `develop` pelo commit `e8d9b4164ea7d1eeb794ca03cf355978cc11a29c`. O código continua a ser referência Python experimental. A integração não comprova CI verde, paridade com Profit, compilação NTSL V3.0, dados reais de 60K nem rentabilidade.

Commit de referência: `e8d9b4164ea7d1eeb794ca03cf355978cc11a29c`.
