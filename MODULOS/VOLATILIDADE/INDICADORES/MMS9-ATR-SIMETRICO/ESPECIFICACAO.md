<!--
PROJETO: BRICKMASTER RAIZ
REPOSITORIO: carlos-andrade/BRICKMASTER_GERAL
TIPO_DOCUMENTO: MODULO_INDICADOR_NTSL
ID_DOCUMENTO: BM-VOL-MMS9-ESPECIFICACAO-md
TITULO: MMS9 ATR Simetrico — ESPECIFICACAO.md
VERSAO: 0.1.0
ESTADO: EXPERIMENTAL
DATA: 2026-11-08
SHA-256 (CORPO CANONICO, SEM ESTE CABECALHO): 2a21ab67bfc9869c661ba71812ba15052dc86efb2dda59e17ac7134d9099239c
COMMIT DE REFERENCIA (BASE DEVELOP): 93e9a17843c4a13b23ba6f7040a2327775b57912
-->

# Especificação — MMS 9 com Bandas Simétricas por ATR

## 1. Identidade

- ID: BM-VOL-MMS9-ATR-SPEC-001
- Versão: 0.1.0
- Estado: EXPERIMENTAL
- Plataforma-alvo: Profit / NTSL 4.4
- Gráfico-alvo inicial do BRICKMASTER: 60K trades
- Base de código: `NTSL/MMS9_ATR_SIMETRICO_V1.0.src`

## 2. Objetivo e não objetivos

Construir três séries visuais: média central, banda superior e banda inferior. A largura das bandas acompanha o ATR e é rigorosamente simétrica em torno da média.

Não faz: gerar ordens, recomendar operações, classificar regime, definir stop, alterar risco soberano, inferir probabilidade ou prometer desempenho.

## 3. Entradas

| Entrada | Tipo | Valor | Semântica |
|---|---|---:|---|
| Close | Série de preço | plataforma | Fechamento de cada barra |
| Período da média | Integer | 9 | Janela da SMA |
| Período ATR | Integer | 9 | Janela do AvgTrueRange |
| Multiplicador | Float | 1,0 | Escala da distância das bandas |

A aplicação deve ser individual por ativo. Não combinar WIN e WDO numa mesma série.

## 4. Fórmulas

Média central:

`M_t = SMA(Close, 9, aritmética)`

Volatilidade usada como distância:

`V_t = AvgTrueRange(9, aritmética)`

Bandas:

`U_t = M_t + (V_t × 1,0)`

`L_t = M_t − (V_t × 1,0)`

Invariante de simetria:

`U_t − M_t = M_t − L_t = V_t`

Largura total:

`U_t − L_t = 2 × V_t`

## 5. Convenções NTSL confirmadas no Manual 4.4

- `SMA(Periodo, TipoValor, TipoMedia)`: seção 20.111, página impressa 393. `tvClose` corresponde a 0; `kaArithmetic` corresponde a 0.
- `AvgTrueRange(Periodo, Tipo)`: seção 20.22, página impressa 261. Tipo 0 corresponde a `kaArithmetic`.
- `Plot`, `Plot2` e `Plot3`: seção 19.19, página impressa 221; o manual permite linhas numeradas.
- `SetPlotWidth`: seção 19.29, página impressa 234.

Os números são os valores enumerados documentados pelo manual. A confirmação documental não substitui a compilação no Profit.

## 6. Saídas

| Plot | Série | Significado |
|---|---|---|
| 1 | M_t | Média central |
| 2 | U_t | Banda superior |
| 3 | L_t | Banda inferior |

As três séries são expressas na mesma unidade de preço do ativo e devem aparecer na escala principal do gráfico.

## 7. Dependências e qualidade

- Dependência funcional: histórico OHLC suficiente para SMA e ATR.
- Dependência de plataforma: implementação NTSL 4.4 do Profit.
- Sem feed externo, VIX, delta, VWAP ou calendário nesta versão.
- Não substituir dado ausente por zero.
- Se a plataforma não calcular as séries durante o aquecimento, a saída deve ser considerada indisponível até haver barras suficientes.
- O indicador não publica confiança própria nem envia estado ao Giroscópio nesta etapa.

## 8. Granularidade

A configuração inicial destina-se a gráficos de 60K trades, em linha com o padrão do BRICKMASTER. Nessa granularidade, 9 períodos significam 9 barras de 60.000 negócios. Não significa 9 minutos nem 9 sessões. Qualquer aplicação em tempo, Renko ou outro volume de negócios requer validação separada.

## 9. Proteção contra look-ahead

As fórmulas usam a barra corrente e o histórico passado, sem referência a barras futuras. Em tempo real, os valores da barra ainda em formação podem variar até o fechamento. Para qualquer sinal derivado posterior, definir explicitamente se a avaliação ocorre intrabar ou apenas após fechamento; esta versão apenas plota as séries.

## 10. Limitações de interpretação

ATR é uma medida de amplitude baseada em True Range. Não equivale a desvio-padrão, volatilidade implícita, distribuição de retornos ou intervalo de confiança. Tocar uma banda não prova exaustão, reversão ou absorção. O multiplicador 1,0 é uma escolha de desenho aprovada para o protótipo, não um parâmetro otimizado.

## 11. Critérios de aceite

1. Compilar sem erros no Profit usando o Manual NTSL 4.4.
2. Visualizar exatamente três linhas.
3. Confirmar a média central contra SMA(9) do fechamento.
4. Confirmar a distância superior e inferior idêntica ao ATR(9) aritmético, dentro da precisão de preço exibida.
5. Confirmar largura total igual a 2 × ATR.
6. Repetir em WIN e WDO em gráficos 60K trades, separadamente.
7. Registrar capturas, exportações, versão do Profit, ativo, período do gráfico e data/hora.
8. Não avançar para integração com Giroscópio ou decisão operacional antes de revisão dos resultados.

## 12. Referências

- Manual NTSL 4.4 — 03-08-2026, seções 19.19, 19.29, 20.22 e 20.111.
- Contrato padrão de módulo: `BRICKMASTER_ARQUITETURA/CONTRATO_MODULO.md`.
- Catálogo de indicadores: `MODULOS/VOLATILIDADE/INDICADORES/README.md`.
