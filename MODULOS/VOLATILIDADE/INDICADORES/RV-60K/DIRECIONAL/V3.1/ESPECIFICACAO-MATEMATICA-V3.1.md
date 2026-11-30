---
projeto: "BRICKMASTER RAIZ"
repositorio: "carlos-andrade/BRICKMASTER_GERAL"
tipo_documento: "ESPECIFICACAO_MATEMATICA"
fase: "F2 — PESQUISA E DESENHO"
id_documento: "BM-VOL-DIR-60K-V3.1-SPEC-001"
titulo: "Especificação matemática — BM_VOL_DIRECIONAL_60K V3.1"
status: "EXPERIMENTAL — PROPOSTA PARA TESTE"
versao: "1.0.0"
data_criacao: "2026-11-12"
data_atualizacao: "2026-11-12"
origem: "Evolução conceitual da referência independente V3.0"
autoridade_documental: "BRICKMASTER_GERAL"
cadeia_autoridade: "ESPECIFICACAO -> REFERENCIA PYTHON -> TESTES -> DADOS REAIS -> RECONCILIACAO PROFIT"
rastreabilidade: "Base develop/aa55c559e004fbed2881f583753ae18ea8d3e901; branch feature/volatilidade-v31-rms-explicito"
escopo: "Desenho isolado para gráfico de 60K trades"
objetivo: "Separar dispersão, energia, direção e persistência sem gerar sinais ou ordens"
dependencias: "Close; identificador de sessão; barras fechadas"
sha256_canonico: "0000000000000000000000000000000000000000000000000000000000000000"
commit_referencia: "aa55c559e004fbed2881f583753ae18ea8d3e901"
---

# BM_VOL_DIRECIONAL_60K V3.1 — especificação matemática

## 1. Mandato

Indicador de pesquisa isolado para gráficos de 60K trades. Não é estratégia, não envia ordens, não define entradas/saídas e não se acopla ao Giroscópio ou a qualquer módulo nesta fase. A V3.0 permanece intacta como baseline. 60K trades não significa 60 mil ticks, Renko ou intervalo fixo de tempo. Saídas confirmadas usam barras fechadas.

## 2. Correção conceitual sobre V3.0

MAD, RMS e EWMA não estimam o mesmo objeto:
- MAD: dispersão robusta em torno da mediana.
- RMS: magnitude quadrática dos retornos em torno de zero.
- EWMA: energia quadrática ponderada no tempo, dependente da convenção de seed.

A mediana direta desses estimadores num único consenso mistura estimandos distintos. V3.1 mantém-nos separados e não publica consenso agregado nesta etapa.

## 3. Entradas e convenções

Para cada barra fechada t: Close positivo C_t; sessão S_t; retorno r_t = 100 * ln(C_t/C_(t-1)). Preço inválido, observação ausente ou mudança de sessão produz r_t = None; nunca criar retorno zero sintético. None = indisponível; 0.0 = valor válido. Janelas são contagens de barras 60K, exatas, contíguas e intrassessão. Não saltar lacunas.

## 4. Dispersão robusta

MAD_N = 1.4826 * median(|r_i - median(r)|), numa janela de N retornos anteriores válidos. MAD zero é válido; normalização por zero fica indisponível. MAD não é previsão de risco futuro.

## 5. Energia

RMS_N = sqrt(mean(r_i²)) numa janela exata de N retornos anteriores. A referência expõe os dois componentes usados no VR separadamente: `energy_rms_short` e `energy_rms_long`; não existe um campo RMS único ambíguo.

EWMA: q_t = alpha*r_(t-1)² + (1-alpha)*q_(t-1); EWMA_t = sqrt(q_t); alpha = 2/(P+1). Seed candidata: média aritmética dos primeiros P retornos quadráticos consecutivos válidos da sessão. Reset após lacuna ou mudança de sessão. Esta seed é convenção de pesquisa; não afirmar equivalência a MediaExp do Profit/NTSL sem reconciliação empírica.

## 6. Direção e persistência

Drift_N = mean(r_i) nos últimos N retornos válidos até t, incluindo t. O sinal indica deslocamento médio.

ER_N = |sum(r_i)| / sum(|r_i|). Se o denominador for zero, ER=0; caso contrário ER pertence a [0,1]. ER mede eficiência do caminho, não direção; direção vem do sinal do Drift.

Pressão normalizada P_t = Drift_Nd / MAD_(t-1,Nm), apenas se MAD > 0. P_eff = P * ER_Ne pode ser apresentado como campo derivado, mas Drift, P e ER permanecem separados. Nenhum deles é gatilho de trade.

## 7. Expansão/contração

VR = RMS_curto / RMS_longo, com ambas as janelas estritamente anteriores à barra corrente. Denominador zero torna VR indisponível. VR>1 indica energia recente maior; VR<1 indica energia recente menor. Não definir faixas de regime sem distribuição histórica e validação fora da amostra.

## 8. Interpretação

Alta energia não implica direção. Direção persistente não exige alta energia. Um outlier pode elevar RMS/EWMA sem gerar persistência. O indicador preserva magnitude (RMS/EWMA), dispersão (MAD), deslocamento (Drift), persistência (ER) e expansão (VR) como dimensões distintas.

## 9. Integridade

Toda saída numérica deve ser None ou finita. Não carregar estimativas através de lacunas/sessões. Sem timestamps de evento e receção, atualidade é desconhecida. Nenhum cálculo pode usar observações futuras. None e zero nunca são intercambiáveis.

## 10. Parâmetros e aceitação

Janelas 5/10/20 são apenas pontos iniciais para fixtures, não parâmetros otimizados. Não calibrar limiares antes de obter histórico representativo 60K, analisar distribuições por ativo/sessão, medir sensibilidade, validar temporalmente fora da amostra e documentar estabilidade.

Critérios: janelas exatas; sem saltos ou cruzamento de sessão; sem look-ahead; testes para tendência, alternância, constância, outlier, lacunas, sessão e denominador zero; Drift e ER separados; sem consenso MAD/RMS/EWMA sem justificativa.

## 11. Exclusões

Sem NTSL nesta etapa; sem alteração de V3.0; sem Giroscópio; sem VWAP/TWAP, VIX, fluxo, cumulative delta, risco ou execução; sem sinais de compra/venda; sem promessa de 1% ou alegação de rentabilidade.

## Contexto Histórico

A V3.1 corrige a mistura conceitual de estimadores da V3.0 e separa energia de direção/persistência. A V3.0 permanece como baseline histórico.

## Estado

EXPERIMENTAL — especificação para construção e testes. Não validada com dados reais, Profit ou NTSL.

## Evidências

Referência V3.0 consultada em develop/e8d9b4164ea7d1eeb794ca03cf355978cc11a29c. Manual NTSL 4.4, secção 25.9, documenta MediaExp mas não fixa a seed interna necessária para afirmar paridade com esta EWMA.

## Validação

A suíte sintética ampliada foi executada localmente: 13 testes aprovados. Esta execução não equivale a CI GitHub nem a validação com histórico real de 60K. No SHA examinado, não há workflow runs nem status checks reportados para a PR. SHA-256 canónico pendente de recálculo independente; o campo permanece zerado para não publicar um digest não verificado.

## Resultado

Arquitetura com quatro camadas: dispersão, energia, direção/persistência e expansão/contração.

## Próxima Ação

Executar a suíte ampliada, validar o gate documental e preparar replay histórico 60K. Não iniciar integração nem NTSL antes da validação empírica da referência.
