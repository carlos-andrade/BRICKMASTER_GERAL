---
repositorio: carlos-andrade/BRICKMASTER_GERAL
tipo_documento: PROPOSTA_TECNICA
fase: F2 — PESQUISA E REFERENCIA
id_documento: BM-VOL-DIR-60K-V3-DESIGN-001
titulo: "Proposta V3.0 — Motor multidimensional"
status: EXPERIMENTAL
data_criacao: 2026-11-11
data_atualizacao: 2026-11-11
origem: Pesquisa quantitativa do indicador BM_VOL_DIRECIONAL_60K V3.0
autoridade_documental: BRICKMASTER_GERAL
cadeia_autoridade: ESPECIFICACAO -> REFERENCIA INDEPENDENTE -> TESTES -> EVIDENCIA PROFIT
rastreabilidade: commit Git e SHA-256 registados no cabeçalho
escopo: Desenho multidimensional do indicador direcional em gráfico de 60K trades
objetivo: Separar impulso, escala de volatilidade, eficiência direcional, expansão/compressão e assimetria
dependencias: Python 3; biblioteca padrão; dados Close e sessão para reconciliação posterior
projeto: BRICKMASTER RAIZ
modulo: VOLATILIDADE
id: BM-VOL-DIR-60K-V3-DESIGN-001
tipo: PROPOSTA_TECNICA
versao: 1.0.0
estado: EXPERIMENTAL — DESENHO, NAO IMPLEMENTADO
grafico_alvo: 60K trades
data: 2026-11-11
commit_referencia: 303405022892eb6a8fac77cbe85f410799165c91
sha256_documento: 4f8616b636927edd95260921fae697b208aa68a9222a6a40bfea170ebe1241f5
---

# Proposta V3.0 — Motor multidimensional para BM_VOL_DIRECIONAL_60K

## 1. Objetivo

Evoluir o BM_VOL_DIRECIONAL_60K para medir, sem confundir conceitos, (a) impulso direcional, (b) escala de volatilidade, (c) eficiência direcional, (d) expansão/compressão e (e) assimetria de risco. A interface principal continua a ser um único histograma assinado, acima/abaixo de zero. A paleta permanece sob controlo da regra de coloração externa do Profit.

Esta proposta não altera a V2.0 e não declara implementação, compilação ou validação no Profit.

## 2. Princípio de desenho

Volatilidade é magnitude, não direção. Direção é o sinal do retorno. Eficiência mede a proporção do movimento que resultou em deslocamento líquido. Expansão/compressão compara escalas em horizontes diferentes. Estas variáveis serão calculadas separadamente antes de qualquer combinação.

## 3. Componentes candidatos

### A. Retorno direcional

Para preços positivos:

r_t = 100 * ln(C_t / C_(t-1))

A primeira barra de cada sessão/data não cria retorno overnight no indicador intradiário. Dados inválidos produzem estado inválido/desconhecido, não zero sintético.

### B. Escala robusta MAD

Em janela retrospectiva N:

m_t = median(r)
MAD_t = median(|r_i - m_t|)
sigma_MAD_t = 1.4826 * MAD_t

A escala 1.4826 aproxima MAD do desvio-padrão sob normalidade. É robusta a observações extremas, mas não elimina risco de cauda. A janela deve usar apenas observações disponíveis antes do retorno que será normalizado.

### C. Escala EWMA

Manter EWMA como estimador responsivo candidato, com inicialização, parâmetro, warm-up e tratamento de fronteira de sessão explicitamente especificados. Não presumir que a inicialização da função MediaExp do Profit equivale à implementação independente.

### D. RMS de retornos / variância realizada local

Em janela retrospectiva N:

sigma_RMS,t = sqrt(mean(r_i^2))

É uma medida de magnitude quadrática média por barra, não desvio-padrão amostral centrado. A janela, o tratamento de sessão e a regra de dados ausentes têm de ser explícitos.

### E. Consenso robusto de escala

Candidato principal para investigação:

sigma_consenso,t = median(sigma_MAD,t, sigma_EWMA,t, sigma_RMS,t)

A mediana entre estimadores na mesma unidade reduz dependência de um único estimador. Não é garantia de superioridade: MAD, EWMA e RMS têm sensibilidades e dependências diferentes. Avaliar estabilidade, divergência e sensibilidade; se houver menos que o mínimo de estimadores válidos, resultado DESCONHECIDO.

Não usar média ponderada nem pesos ajustados ao resultado sem validação cronológica e teste fora da amostra.

### F. Eficiência direcional

Em janela N:

ER_t = |sum(r_i)| / sum(|r_i|)

ER fica entre 0 e 1 quando o denominador é positivo. Mede deslocamento líquido face ao caminho total. Se denominador for zero, ER é DESCONHECIDO ou zero apenas quando a série for comprovadamente constante; a semântica deve ser distinguida.

ER não é liquidez, agressão, volume nem probabilidade de continuação.

### G. Impulso direcional ajustado

Candidato para histograma único:

Z_consenso,t = r_t / sigma_consenso,t

D_t = Z_consenso,t * ER_t

D preserva o sinal do retorno atual e reduz a magnitude quando o caminho recente é pouco eficiente. É um escore experimental, não probabilidade, previsão, sinal de entrada ou score de rentabilidade.

Antes de adoção, comparar Z_consenso e D lado a lado em dados exportados; medir se ER acrescenta informação ou apenas atrasa/reduz movimentos.

### H. Expansão/compressão

VolRatio_t = sigma_curta,t / sigma_longa,t

As duas escalas devem usar o mesmo estimador, unidade, tipo de barra e política de sessão. VolRatio > 1 indica escala curta superior à longa; < 1 indica inferior. Não definir limiares de regime sem calibração cronológica. Este componente é diagnóstico interno na primeira implementação e não altera o histograma até validação.

### I. Assimetria de semivariância

Downside_t = mean(min(r_i, 0)^2)
Upside_t = mean(max(r_i, 0)^2)

A comparação entre as componentes identifica assimetria observada de retornos positivos e negativos. Não confundir semivariância negativa com risco de perda futuro. Manter como diagnóstico, não como multiplicador do histograma na primeira etapa.

## 4. Especificidade do gráfico de 60K trades

Uma barra de 60K trades não equivale a um intervalo temporal fixo. A duração real pode variar com atividade e liquidez. A V3 deve registar, quando disponíveis, duração da barra, quantidade de negócios, instrumento/contrato, sessão, timestamps e lacunas.

Não aplicar automaticamente Parkinson, Garman–Klass, Rogers–Satchell ou Yang–Zhang a barras de ticks: são estimadores OHLC com pressupostos próprios. Podem ser estudados em barras temporais compatíveis, mas ficam fora do núcleo 60K até demonstração de adequação.

ATR em pontos/ticks pode ser apresentado como diagnóstico de amplitude operacional, mas não deve ser misturado diretamente com sigma percentual sem conversão e contrato de unidade explícitos.

## 5. O que fica fora do indicador V3

- VIX e volatilidade implícita: contexto externo separado; não são volatilidade local observada.
- Cumulative Delta, volume financeiro, fluxo agressor e spread: módulos de fluxo/microestrutura, não componentes silenciosos do estimador de volatilidade.
- FVG, VWAP/TWAP e médias direcionais: contexto/estrutura de preço, não estimadores de volatilidade.
- GARCH/HAR-RV: candidatos de previsão para estudo posterior; não inserir na NTSL antes de existir referência independente, dados suficientes e avaliação fora da amostra.
- Classificação de regime e decisões operacionais: não fazem parte do escopo da primeira V3.

## 6. Plano de desenvolvimento

1. Preservar a V2.0 imutável.
2. Corrigir e validar separadamente o tratamento de sessão/fronteira de dados numa V2.1, sem alterar a semântica do indicador.
3. Construir referência independente em Python para MAD, EWMA, RMS, ER, VolRatio e semivariâncias.
4. Reconciliar séries exportadas do Profit com a referência, incluindo warm-up, primeira barra, dados inválidos e mudanças de sessão.
5. Fazer estudo comparativo cronológico em WIN/WDO e outros contratos apenas quando os dados estiverem disponíveis e identificados.
6. Comparar Z_EWMA, Z_consenso e D ajustado por ER: estabilidade, sensibilidade a outliers, frequência de extremos, comportamento por sessão e capacidade descritiva fora da amostra.
7. Só então implementar uma V3.0 NTSL isolada, com parâmetros fixos documentados.
8. Compilar no Profit, capturar evidências, reconciliar valores e manter estado EXPERIMENTAL até aprovação.

## 7. Testes mínimos

- Série constante: escalas zero devem produzir DESCONHECIDO, sem divisão por zero.
- Tendência monotónica: ER próximo de 1, sem assumir que isso prevê continuação.
- Caminho alternado com retorno líquido baixo: ER reduzido.
- Outlier isolado: comparar sensibilidade de MAD, EWMA e RMS.
- Expansão gradual: VolRatio deve reagir conforme os horizontes.
- Compressão gradual: VolRatio deve cair conforme os horizontes.
- Fronteira de sessão: sem retorno overnight artificial e sem contaminar estimadores.
- Lacunas, duplicados e timestamps fora de ordem: invalidar/degradar segundo contrato.
- Barra em formação: documentar se o cálculo é provisório ou apenas confirmado no fecho.
- Reprodutibilidade: mesma entrada e versão devem produzir a mesma saída.

## 8. Critérios de aceitação

A V3 só poderá ser considerada VALIDADA se:
- as fórmulas estiverem fechadas e as unidades forem consistentes;
- existir implementação independente testada;
- dados e barras de 60K estiverem identificados e reconciliados;
- não houver look-ahead nem mistura de sessões;
- os resultados forem comparados cronologicamente e fora da amostra;
- limitações, resultados negativos e sensibilidade forem registados;
- o Profit compilar e os valores coincidirem dentro de tolerância numérica previamente definida.

## 9. Integridade das janelas e sessões

A referência exige janelas retrospectivas contíguas: nenhuma função de escala, ER ou semivariância pode saltar observações ausentes/não finitas para completar N amostras. As janelas também não podem atravessar sessões. A EWMA reinicia seed e estado em cada fronteira de sessão e após retorno ausente/não finito. A primeira barra da sessão não gera retorno overnight.

## 10. Estado e integridade

Estado: EXPERIMENTAL — PROPOSTA DE DESENHO; NÃO IMPLEMENTADA.

Código V2.0 preservado; referência de commit: 303405022892eb6a8fac77cbe85f410799165c91.

SHA-256 canónico do conteúdo UTF-8, excluindo o próprio campo de hash do cabeçalho: 219304d8e0759a95836f832eef648b67d521a2e12e3ba960eb99b705f357ea3f.

Nenhum teste de V3 foi executado nesta etapa.

## Contexto Histórico

A V2.0 calcula retorno logarítmico direcional normalizado pela EWMA anterior. A V3.0 investiga estimadores adicionais sem alterar a fonte V2.0.

## Estado

EXPERIMENTAL — proposta de desenho; não implementada em NTSL e não compilada no Profit.

## Evidências

A referência Python e os testes sintéticos estão registados nos ficheiros irmãos desta pasta. Não existem dados reais de 60K nesta etapa.

## Validação

21 testes unitários sintéticos definidos para cobrir lacunas e reinicialização por sessão; execução CI desta correção pendente. Paridade com Profit, validação em dados reais e compilação NTSL permanecem pendentes.

## Resultado

A arquitetura candidata separa magnitude, direção, eficiência, expansão e assimetria. Nenhum componente foi promovido a sinal operacional.

## Próxima Ação

Reconciliar a referência com exportação real do Profit contendo timestamp, sessão, Close e saída V2.0 antes de codificar a V3.0 NTSL.
