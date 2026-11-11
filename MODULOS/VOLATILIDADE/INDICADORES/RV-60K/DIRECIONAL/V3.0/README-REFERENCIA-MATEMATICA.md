---
projeto: BRICKMASTER RAIZ
modulo: VOLATILIDADE
id: BM-VOL-DIR-60K-V3-REFERENCE-001
tipo: REFERENCIA_MATEMATICA_INDEPENDENTE
versao: 1.0.0
estado: EXPERIMENTAL — REFERENCIA SINTETICA
data: 2026-11-11
commit_referencia: 07afef5a50b13e797e777a6ce3bdc5481c7060cf
sha256_codigo: 7a34c5dc96ae77efe68fc760560144ad6fb5d33d1d13beb4de0932455dce27ce
sha256_testes: db93ebe880b5ef4f5baf569d75bf2546d3aeb5c44f45dd2fed879da562fd6590
sha256_documento: 5b8cb10e5e7d5454a01f56492faa732a43c14ab535191b4e813b7a680bbea29d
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
- SHA-256 código: \`7a34c5dc96ae77efe68fc760560144ad6fb5d33d1d13beb4de0932455dce27ce\`
- Testes: \`test_bm_vol_direcional_60k_v3_reference.py\`
- SHA-256 testes: \`db93ebe880b5ef4f5baf569d75bf2546d3aeb5c44f45dd2fed879da562fd6590\`
- SHA-256 deste documento: \`5b8cb10e5e7d5454a01f56492faa732a43c14ab535191b4e813b7a680bbea29d\`
- Commit de referência anterior: \`07afef5a50b13e797e777a6ce3bdc5481c7060cf\`
- Estado: EXPERIMENTAL — NÃO INTEGRADO NO PROFIT.
