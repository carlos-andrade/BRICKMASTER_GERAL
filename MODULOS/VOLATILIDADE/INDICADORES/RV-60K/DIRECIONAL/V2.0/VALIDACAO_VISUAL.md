---
sha256_documento: 654b31c069c2329cf5074f76e6cca975c06fa28ead9ade1bac654c5b54684e6b
dependencias: NTSL 4.4; Profit; gráfico 60K trades; exportação de dados para reconciliação
objetivo: Preservar a especificação e o histórico de validação do indicador
escopo: Indicador direcional BM_VOL_DIRECIONAL_60K em gráfico de 60K trades
rastreabilidade: Commit de referencia e SHA-256 registados no cabeçalho
cadeia_autoridade: ESPECIFICACAO -> CODIGO -> TESTES -> EVIDENCIA
autoridade_documental: BRICKMASTER_GERAL
origem: Historico tecnico e evidencias do indicador BM_VOL_DIRECIONAL_60K
data_atualizacao: 2026-11-11
data_criacao: 2026-11-11
status: EXPERIMENTAL
fase: F2 — DOCUMENTACAO E VALIDACAO
projeto: "BRICKMASTER RAIZ"
repositorio: "carlos-andrade/BRICKMASTER_GERAL"
tipo_documento: "EVIDENCIA_VALIDACAO_VISUAL"
id_documento: "BM-VOL-DIR-60K-V2-VAL-001"
titulo: "Evidencia de compilacao e plotagem — BM_VOL_DIRECIONAL_60K V2.0"
estado: "COMPILACAO E PLOTAGEM VISUAL CONFIRMADAS PELO UTILIZADOR; VALIDACAO QUANTITATIVA PENDENTE"
versao: "1.0.0"
data: "2026-11-11"
commit_codigo: "303405022892eb6a8fac77cbe85f410799165c91"
sha256_codigo: "b58a415044757e8567c5d438d375903a3e901fc6df1172072d94e5f2435df7e1"
sha256_evidencia_visual: "a8765d89f608241b3fe069468defcf57b2dcaa5a16508a9bafe1d236c665b47b"
---

# Evidencia de compilacao e plotagem — V2.0

## 1. Evidencia recebida

O utilizador confirmou expressamente que a V2.0 compilou no Profit e forneceu uma captura do indicador aplicado no grafico.

A captura apresenta:
- Identificacao BM_VOL_DIRECIONAL_60K no painel.
- Valor corrente mostrado na legenda: 0,90.
- Linha de referencia em zero.
- Barras plotadas acima e abaixo de zero.
- Barras positivas e negativas visualmente diferenciadas.
- Indicador RV-60K e Volatilidade Implicita visiveis em paineis/legendas adjacentes.

## 2. Conclusao permitida

**Compilacao e plotagem visual: CONFIRMADAS PELO UTILIZADOR, com evidencia de captura.**

A captura demonstra que o Profit aceitou o codigo e desenhou uma serie oscilando em torno de zero. A evidencia nao demonstra, isoladamente, a exatidao numerica da EWMA nem a ausencia de vies temporal.

## 3. Observacao visual pendente

O codigo-fonte V2.0 atribui verde a valores positivos, vermelho a valores negativos e cinza a zero. Na captura aparecem tambem barras laranja, amarelas e claras. A origem destas cores nao esta explicada pelo codigo-fonte consultado e deve ser conferida na configuracao do Profit, nos demais indicadores ativos ou no mapeamento de cores do grafico. Nao alterar a paleta do codigo sem identificar a origem.

## 4. Validacao ainda pendente

- Comparar amostra de retornos e valores Z com calculo independente.
- Confirmar a serie EWMA deslocada uma barra e o aquecimento inicial.
- Testar transicao de data civil e a primeira barra de cada sessao.
- Confirmar comportamento com variancia EWMA zero.
- Verificar se o valor 0,90 exibido corresponde ao calculo esperado na barra selecionada.
- Avaliar o periodo 20 apenas em amostra cronologica de desenvolvimento; nao otimizar sobre a amostra final.

## 5. Integridade

- SHA-256 do codigo-fonte: `b58a415044757e8567c5d438d375903a3e901fc6df1172072d94e5f2435df7e1`
- Commit do codigo-fonte: `303405022892eb6a8fac77cbe85f410799165c91`
- SHA-256 da captura recebida: `a8765d89f608241b3fe069468defcf57b2dcaa5a16508a9bafe1d236c665b47b`
- Branch de desenvolvimento: `feature/volatilidade-direcional-v2`
- PR: [#46](https://github.com/carlos-andrade/BRICKMASTER_GERAL/pull/46)

## 6. Estado

A V2.0 permanece EXPERIMENTAL. A compilacao e a visualizacao foram confirmadas pelo utilizador. A validacao quantitativa independente continua pendente. Nenhuma aprovacao para producao ou conclusao sobre rentabilidade e implicada.

## Contexto Histórico

Registo da evidência visual fornecida pelo utilizador para a V2.0 aplicada no gráfico 60K trades.

## Estado

Compilação e plotagem visual confirmadas pelo utilizador; validação quantitativa pendente.

## Evidências

Captura fornecida pelo utilizador, com histograma acima e abaixo de zero e linha de referência zero. O código NTSL e o hash da captura estão identificados no corpo deste documento.

## Validação

A captura comprova a compilação e apresentação visual observadas. Não comprova exatidão numérica da EWMA, ausência de viés temporal ou rentabilidade.

## Resultado

A V2.0 compilou e plotou conforme evidência visual. A paleta externa do utilizador não será modificada nesta etapa.

## Próxima Ação

Reconciliar valores do indicador com uma exportação de Close/saída do Profit, testar fronteira de data e preservar a V2.0 como baseline experimental.
