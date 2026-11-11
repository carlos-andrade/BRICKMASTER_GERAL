---
repositorio: carlos-andrade/BRICKMASTER_GERAL
tipo_documento: RELATORIO_TESTES_SINTETICOS
fase: F2 — PESQUISA E REFERENCIA
id_documento: BM-VOL-DIR-60K-V3-SYNTH-001
titulo: "Resultados iniciais — V3.0 (séries sintéticas)"
status: EXPERIMENTAL
data_criacao: 2026-11-11
data_atualizacao: 2026-11-11
origem: Pesquisa quantitativa do indicador BM_VOL_DIRECIONAL_60K V3.0
autoridade_documental: BRICKMASTER_GERAL
cadeia_autoridade: ESPECIFICACAO -> REFERENCIA INDEPENDENTE -> TESTES -> EVIDENCIA PROFIT
rastreabilidade: commit Git e SHA-256 registados no cabeçalho
escopo: Resultados de cinco cenários artificiais para o motor multidimensional V3.0
objetivo: Verificar comportamento algébrico e separar volatilidade, direção e eficiência
dependencias: Python 3; biblioteca padrão; dados Close e sessão para reconciliação posterior
projeto: BRICKMASTER RAIZ
modulo: VOLATILIDADE
id: BM-VOL-DIR-60K-V3-SYNTH-001
tipo: RELATORIO_TESTES_SINTETICOS
versao: 1.0.0
estado: EXPERIMENTAL — NAO EVIDENCIA DE MERCADO
data: 2026-11-11
commit_referencia: 6ac1de03b8fd88079ad25f650ec58bf48d9bb2b3
sha256_codigo_referencia: a8e564e861f23dc5de59462be57dd8063a95927323f83f316614ba2ce2e03c36
sha256_testes: caa4f4f44fd4c389d640018c4094ace018f825f33bdec90cded07ea20ee1f7c5
sha256_documento: a0f4af843578feaa8a08534e8e3809eb05050082cca9a3e500ef109bce2b5ddc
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

## Correção metodológica posterior

A auditoria identificou que a versão anterior filtrava valores ausentes e podia completar janelas com observações não contíguas; a EWMA também carregava estado através de fronteiras. A correção em revisão exige janelas contíguas, mesma sessão e reinicialização após ausências. Os números sintéticos desta tabela não são prova de que a implementação corrigida passou nos testes; dependem da execução CI.

## Limitações

As sequências são artificiais, pequenas e determinísticas. Não representam distribuição real de negócios, custos, slippage, microestrutura, leilões, gaps, mudanças de contrato ou sazonalidade intradiária. Não permitem concluir que o modelo melhora decisões ou resultados financeiros.

## Próxima etapa

Reconciliar a referência com exportação real do Profit no gráfico de 60K trades: timestamp, sessão/data, Close, retorno V2.0 e valores exportados. Em seguida, comparar os estimadores em janelas cronológicas reais e documentar os casos em que MAD=0 ou o consenso fica indisponível.

## Integridade

- Referência Python: \`bm_vol_direcional_60k_v3_reference.py\`
- SHA-256 da referência: `a8e564e861f23dc5de59462be57dd8063a95927323f83f316614ba2ce2e03c36`
- Testes: \`test_bm_vol_direcional_60k_v3_reference.py\`
- SHA-256 dos testes: `82572efc8531dc57bf7815e293ca281f4a32f834d86b97efad7adfc2bbaf6444`
- SHA-256 canónico deste documento: consultar o campo sha256_documento; o campo foi normalizado como HASH no cálculo.
- Commit de referência: \`cbc42f4949250f2aea2e588bfe5904b9b2f573c7\`
- Estado: EXPERIMENTAL — SOMENTE TESTES SINTÉTICOS.

## Contexto Histórico

A V3.0 pretende complementar a EWMA com MAD, RMS, eficiência direcional, razão de volatilidade e semivariâncias.

## Estado

EXPERIMENTAL — resultados exclusivamente sintéticos; não são evidência de mercado.

## Evidências

Cinco cenários artificiais previamente calculados. A suíte foi ampliada para 21 testes para cobrir lacunas e fronteiras; execução CI da correção pendente. Não foram usados dados B3 ou Profit.

## Validação

Foram avaliadas sequências direcionais, alternadas e com choques positivos/negativos. Os resultados são reproduzíveis com o código de referência.

## Resultado

ER reduz o escore direcional em caminhos alternados; MAD pode degenerar em zero quando retornos se repetem; volatilidade e direção permanecem dimensões distintas.

## Próxima Ação

Obter exportação real de 60K trades e estudar a estabilidade dos estimadores em séries cronológicas antes de fixar parâmetros.
