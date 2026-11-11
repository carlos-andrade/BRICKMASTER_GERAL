---
projeto: BRICKMASTER RAIZ
modulo: VOLATILIDADE
id: BM-VOL-DIR-60K-V3-SYNTH-001
tipo: RELATORIO_TESTES_SINTETICOS
versao: 1.0.0
estado: EXPERIMENTAL — NAO EVIDENCIA DE MERCADO
data: 2026-11-11
commit_referencia: cbc42f4949250f2aea2e588bfe5904b9b2f573c7
sha256_codigo_referencia: 7a34c5dc96ae77efe68fc760560144ad6fb5d33d1d13beb4de0932455dce27ce
sha256_testes: db93ebe880b5ef4f5baf569d75bf2546d3aeb5c44f45dd2fed879da562fd6590
sha256_documento: 247b7af4ea856a16e1c99cbae0eeccbf8a64bef11fc9116f903a69348ed996b1
---

# Resultados iniciais — V3.0 (séries sintéticas)

## Escopo

Este relatório avalia o comportamento algébrico da referência independente V3.0 em cinco sequências artificiais de retornos. Não usa dados reais de WIN, WDO, B3 ou Profit. Não é backtest, calibração, evidência de vantagem estatística ou validação operacional.

Parâmetros desta experiência: MAD=10, RMS=10, EWMA=10, ER=10, RMS curto=5 e RMS longo=20. Todos são parâmetros ilustrativos e não foram otimizados.

## Resultados na última barra de cada cenário

| Cenário | Retorno atual (%) | MAD | EWMA | RMS | Consenso | ER | D = Z × ER | VR curto/longo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Direcional estável | +0,10 | 0,00000 | 0,10000 | 0,10000 | 0,10000 | 1,00 | +1,00000 | 1,00000 |
| Alternância sem deslocamento | -0,10 | 0,14826 | 0,10000 | 0,10000 | 0,10000 | 0,00 | 0,00000 | 1,00000 |
| Choque positivo seguido de normalização | +0,05 | 0,00000 | 0,31912 | 0,31977 | 0,31912 | 1,00 | +0,15668 | 1,96387 |
| Choque negativo seguido de normalização | -0,05 | 0,00000 | 0,31912 | 0,31977 | 0,31912 | 1,00 | -0,15668 | 1,96387 |
| Expansão alternada | -0,20 | 0,29652 | 0,19783 | 0,20000 | 0,20000 | 0,00 | 0,00000 | 1,02537 |

Valores calculados em Python com as funções e parâmetros acima; arredondamento a cinco casas decimais.

## Leitura técnica

1. **Direção estável:** ER=1 e o escore preserva a direção. Neste exemplo, MAD=0 porque todos os retornos da janela são iguais; o consenso ainda é positivo porque EWMA e RMS concordam.
2. **Alternância:** a volatilidade permanece positiva, mas ER=0 elimina o componente direcional D. Isto demonstra a separação entre magnitude e eficiência.
3. **Choques:** EWMA e RMS continuam elevados após o choque, enquanto MAD pode ficar em zero quando a janela posterior contém retornos idênticos. O consenso mediano segue os dois estimadores positivos. A razão curto/longo identifica expansão residual.
4. **Assimetria:** os cenários de choque positivo e negativo apresentam semivariâncias opostas, como esperado.
5. **Limite importante:** ER=1 não significa tendência sustentável nem prevê continuação. Apenas descreve a eficiência do caminho observado na janela.

## Achados e decisões

- A volatilidade e a direção devem continuar como dimensões separadas.
- ER é candidato para atenuar o escore direcional, mas o resultado D não é sinal de entrada.
- MAD pode degenerar em zero em janelas com retornos repetidos/discretos. Não substituir zero artificialmente. Investigar um estimador robusto alternativo (por exemplo, quantil de retornos absolutos) antes de congelar o consenso.
- VolRatio deve permanecer diagnóstico separado até definição e validação de thresholds.
- Não foram escolhidos limites de regime, pesos ou parâmetros ótimos.
- Nenhum código NTSL V3 foi escrito ou compilado nesta etapa.

## Limitações

As sequências são artificiais, pequenas e determinísticas. Não representam distribuição real de negócios, custos, slippage, microestrutura, leilões, gaps, mudanças de contrato ou sazonalidade intradiária. Não permitem concluir que o modelo melhora decisões ou resultados financeiros.

## Próxima etapa

Reconciliar a referência com exportação real do Profit no gráfico de 60K trades: timestamp, sessão/data, Close, retorno V2.0 e valores exportados. Em seguida, comparar os estimadores em janelas cronológicas reais e documentar os casos em que MAD=0 ou o consenso fica indisponível.

## Integridade

- Referência Python: \`bm_vol_direcional_60k_v3_reference.py\`
- SHA-256 da referência: \`7a34c5dc96ae77efe68fc760560144ad6fb5d33d1d13beb4de0932455dce27ce\`
- Testes: \`test_bm_vol_direcional_60k_v3_reference.py\`
- SHA-256 dos testes: \`db93ebe880b5ef4f5baf569d75bf2546d3aeb5c44f45dd2fed879da562fd6590\`
- SHA-256 canónico deste documento: \`247b7af4ea856a16e1c99cbae0eeccbf8a64bef11fc9116f903a69348ed996b1\` (campo normalizado como \`HASH\`).
- Commit de referência: \`cbc42f4949250f2aea2e588bfe5904b9b2f573c7\`
- Estado: EXPERIMENTAL — SOMENTE TESTES SINTÉTICOS.
