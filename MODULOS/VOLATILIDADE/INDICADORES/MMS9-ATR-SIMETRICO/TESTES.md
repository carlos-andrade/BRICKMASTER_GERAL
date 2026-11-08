<!--
PROJETO: BRICKMASTER RAIZ
REPOSITORIO: carlos-andrade/BRICKMASTER_GERAL
TIPO_DOCUMENTO: MODULO_INDICADOR_NTSL
ID_DOCUMENTO: BM-VOL-MMS9-TESTES-md
TITULO: MMS9 ATR Simetrico — TESTES.md
VERSAO: 0.1.0
ESTADO: EXPERIMENTAL
DATA: 2026-11-08
SHA-256 (CORPO CANONICO, SEM ESTE CABECALHO): 125c83f4f2be5f15290afcf0d8aed796a06894ccc21837bd0122c692caa7abc3
COMMIT DE REFERENCIA (BASE DEVELOP): 93e9a17843c4a13b23ba6f7040a2327775b57912
-->

# Plano de Testes — MMS 9 ATR Simétrico

**ID:** BM-VOL-MMS9-ATR-TEST-001  
**Versão:** 0.1.0  
**Estado:** PLANEADO — NENHUM TESTE EXECUTADO

## Matriz de testes

| ID | Cenário | Procedimento | Resultado esperado | Estado |
|---|---|---|---|---|
| T01 | Compilação | Importar `.src` no Profit com NTSL 4.4 | Compilação sem erros | PENDENTE |
| T02 | Quantidade de linhas | Aplicar no gráfico | Três plots visíveis | PENDENTE |
| T03 | SMA central | Comparar com SMA(9) nativa do fechamento | Valores coincidentes | PENDENTE |
| T04 | ATR | Comparar com AvgTrueRange(9, aritmética) | Distância coincide com ATR | PENDENTE |
| T05 | Simetria | Calcular U-M e M-L por barra | Diferença entre distâncias = 0, dentro da precisão | PENDENTE |
| T06 | Largura | Calcular U-L | Largura = 2 × ATR | PENDENTE |
| T07 | Aquecimento | Inspecionar primeiras barras disponíveis | Sem interpretação de valores não inicializados | PENDENTE |
| T08 | WIN 60K | Aplicar no WIN | Séries coerentes e sem erro visual | PENDENTE |
| T09 | WDO 60K | Aplicar no WDO | Séries coerentes e sem erro visual | PENDENTE |
| T10 | Barra em formação | Observar atualização intrabar e fechamento | Documentar variação até fechamento | PENDENTE |
| T11 | Dados insuficientes | Carregar histórico curto | Plataforma não deve ser interpretada como dado válido antes do aquecimento | PENDENTE |

## Evidências obrigatórias

- Captura do Editor NTSL com código e resultado de compilação.
- Captura do gráfico 60K trades com três plots.
- Exportação de valores de Close, SMA, ATR e bandas para uma amostra.
- Cálculo independente das invariantes de simetria e largura.
- Registo de ativo, sessão, versão Profit, data/hora e quantidade de barras.

## Regra de aprovação

Não marcar PASS sem artefacto verificável. Não declarar backtest, rentabilidade ou eficácia operacional com base em inspeção visual. A aprovação deste indicador é apenas funcional e numérica; integração e uso decisório exigem gates próprios.
