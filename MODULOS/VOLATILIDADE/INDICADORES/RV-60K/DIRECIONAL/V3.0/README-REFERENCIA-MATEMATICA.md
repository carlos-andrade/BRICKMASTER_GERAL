---
projeto: BRICKMASTER RAIZ
modulo: VOLATILIDADE
id: BM-VOL-DIR-60K-V3-REFERENCE-001
tipo: REFERENCIA_MATEMATICA_INDEPENDENTE
versao: 1.0.0
estado: EXPERIMENTAL — REFERENCIA SINTETICA
data: 2026-11-11
commit_referencia: 07afef5a50b13e797e777a6ce3bdc5481c7060cf
sha256_codigo: 28a0c66d74cf45d7149563b8837ca30e00367598fb4b8e7e304339713df4cba4
sha256_testes: bb40c4d3ea45660c58da950ef91f86d9619b697bf52cb1bc8bd3eeca2b0b13af
sha256_documento: 098d5e7539bbe526a6fdefb56436a8263fb2f15be8944b748c991972e54e3442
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
2. A EWMA ignora \`None\` sem atualizar o estado; a escala é publicada antes de incorporar o retorno da barra corrente.
3. MAD/RMS recolhem as últimas N observações válidas anteriores. Esta política atravessa sessões apenas com retornos intrassessão válidos.
4. ER e semivariâncias são calculadas com observações válidas até à barra corrente, limitadas à sessão corrente.
5. A referência pressupõe barras fechadas. Para barra em formação, o resultado é provisório e não está implementado aqui.
6. MAD pode ser zero em séries discretas/constantes; zero não é convertido artificialmente em valor positivo.
7. Se faltar qualquer um dos três estimadores do consenso, o consenso é \`None\`.
8. Não existem dados reais de 60K trades nesta entrega. Os testes são sintéticos.
9. O período 20 e as janelas são parâmetros de pesquisa, não parâmetros otimizados.
10. A escala de retorno é percentual por barra; não comparar diretamente com ATR em pontos ou volatilidade temporal.

## Execução

\`\`\`bash
python -m unittest -v test_bm_vol_direcional_60k_v3_reference.py
\`\`\`

## Resultado de teste registado

16 testes unitários sintéticos executados localmente; 16 aprovados. Os testes verificam propriedades matemáticas e tratamento de entradas, não a compilação NTSL, paridade com Profit ou rentabilidade.

## Próxima etapa

Obter exportação do Profit contendo pelo menos timestamp, data/sessão, Close e saída V2.0 para o mesmo gráfico 60K. Sem essa amostra, não é possível reconciliar a seed da EWMA, a série real de retornos, a distribuição dos estimadores nem definir tolerância numérica de paridade.

## Integridade

- Código: \`bm_vol_direcional_60k_v3_reference.py\`
- SHA-256 código: \`28a0c66d74cf45d7149563b8837ca30e00367598fb4b8e7e304339713df4cba4\`
- Testes: \`test_bm_vol_direcional_60k_v3_reference.py\`
- SHA-256 testes: \`bb40c4d3ea45660c58da950ef91f86d9619b697bf52cb1bc8bd3eeca2b0b13af\`
- SHA-256 deste documento: consultar o campo sha256_documento no cabeçalho; o campo foi normalizado como HASH no cálculo.
- Commit de referência anterior: \`07afef5a50b13e797e777a6ce3bdc5481c7060cf\`
- Estado: EXPERIMENTAL — NÃO INTEGRADO NO PROFIT.
