---
projeto: "BRICKMASTER RAIZ"
repositorio: "carlos-andrade/BRICKMASTER_GERAL"
tipo_documento: "AUDITORIA_MATEMATICA_INDICADOR"
id_documento: "BM-VOL-DIR-60K-V2-MATH-001"
titulo: "Auditoria matematica independente — BM_VOL_DIRECIONAL_60K V2.0"
estado: "AUDITORIA FORMULARIA CONCLUIDA; CORRECAO DE SESSAO RECOMENDADA; PARIDADE PROFIT PENDENTE"
versao: "1.0.0"
data: "2026-11-11"
commit_codigo_auditado: "303405022892eb6a8fac77cbe85f410799165c91"
sha256_codigo_auditado: "b58a415044757e8567c5d438d375903a3e901fc6df1172072d94e5f2435df7e1"
sha256_documento: "1b99b9dd00971f2d7045341b52f6c7080d5b78ba2ca787889449c7a790080339"
sha256_script_teste: "bea45c6a89f8da22377cbeb27f09bccb9fad3847db41d8a8c37132f889d98f67"
---

# Auditoria matematica independente — V2.0

## 1. Escopo e limite

Auditoria da formula e da logica do ficheiro NTSL BM_VOL_DIRECIONAL_60K_V2.0.src, sem alterar o codigo e sem interferir na regra de coloracao do utilizador.

A validacao foi executada com casos sinteticos deterministas e calculo independente. Nao foram fornecidos ficheiros exportados do Profit com serie de Close e valores do indicador; portanto, esta auditoria nao certifica paridade numerica candle a candle com o Profit nem comportamento empirico do mercado 60K.

## 2. Formula auditada

Retorno logaritmico percentual:
r_t = 100 * ln(Close_t / Close_(t-1))

Variancia exponencial de retornos quadrados:
h_t = EMA_20(r_t^2)

Denominador defasado:
h_(t-1)

Impulso:
Z_t = r_t / sqrt(h_(t-1))

Para EMA de periodo 20, a convencao recursiva padrao usada no teste independente foi alpha = 2/(20+1) = 0.095238095238 e h_t = alpha*r_t^2 + (1-alpha)*h_(t-1). O Manual NTSL 4.4 identifica MediaExp como media movel exponencial, mas nao especifica nesta secao a inicializacao interna nem a formula de seed; por isso, a paridade exata da semente deve ser confirmada com o codigo-fonte do exemplo MediaExp no Profit ou exportacao real.

## 3. Casos sinteticos executados

- Retorno de 100 para 101: +0.9950330853%; sinal positivo correto.
- Retorno de 100 para 99: -1.0050335854%; sinal negativo correto.
- Retorno de 100 para 100: 0%; sinal nulo correto.
- Invariancia de escala: 100 para 101 e 10000 para 10100 produzem o mesmo retorno logaritmico, 0.9950330853%.
- Simetria do Z para retornos de mesmo modulo e denominador igual: Z(+r) = -Z(-r).
- Defasagem: o denominador usa EMA da barra anterior por indexacao [1], evitando incorporar o retorno atual no proprio denominador, desde que a semantica de serie do Profit corresponda ao esperado.
- Protecao: quando a variancia anterior nao e positiva, o codigo devolve zero e evita divisao por zero.

## 4. Achado relevante — fronteira de data

O codigo define retorno zero na primeira barra de nova data civil e, em seguida, inclui retornoQuadrado = 0 na serie passada a MediaExp.

Isto nao equivale a ignorar a observacao. A EMA e atualizada com um zero:
h_novo = (1-alpha) * h_anterior.

Com periodo 20, a variancia cai 9.5238% nessa atualizacao, mesmo sem uma observacao intrassessao. O desvio-padrao cai aproximadamente 4.88%, e o Z da barra seguinte pode aumentar aproximadamente 5.13% apenas por causa do zero artificial, mantendo o mesmo retorno e a mesma variancia pre-fronteira.

Caso sintetico reproduzivel:
- Variancia anterior: 0.013908
- Variancia apos inserir zero: 0.0125834286
- Z relativo aumenta pelo fator 1.051315.

**Resultado: REPROVADO para a semantica “excluir a barra de fronteira da estimacao”.** O codigo atual exclui o retorno overnight do numerador, mas ainda altera o denominador ao inserir zero na EMA. Isto cria uma distorcao sistematica na primeira barra apos a fronteira.

O mesmo problema ocorre se Close/Close[1] for invalido e a logica deixar retornoLog em zero: esse zero tambem e incorporado na EMA. O tratamento de dado invalido deve ser distinto de retorno genuinamente nulo.

## 5. Outros pontos pendentes

1. Aquecimento: CurrentBar() > periodoEWMA + 1 e uma guarda global. A documentacao consultada define CurrentBar como indice do candle atual, mas a contagem efetiva inicial e a seed da MediaExp devem ser confirmadas com dados exportados do Profit. Nao declarar que 21 observacoes validas estao garantidas.
2. Seed da EMA: a secao 25.9 do Manual NTSL 4.4 define MediaExp(Periodo, Dados) como media movel exponencial, mas nao descreve no texto a regra de inicializacao. A formula recursiva padrao foi usada apenas como referencia independente.
3. 60K trades: a logica deve ser testada em exportacao real do mesmo grafico 60K, pois a auditoria sintetica nao avalia microestrutura, distribuicao, estabilidade nem sensibilidade do periodo.
4. Sem dados reais exportados, nao e possivel conferir o valor 0.90 visto na captura.

## 6. Matriz de resultados

- Retorno logaritmico, sinal e invariancia de escala: PASS em casos sinteticos.
- Normalizacao por raiz da variancia positiva: PASS algebricamente.
- Defasagem [1] contra look-ahead: PASS na leitura do codigo; paridade Profit pendente.
- Divisao por zero: PASS pela guarda varianciaAnterior > 0.
- Fronteira de data sem contaminar EWMA: FAIL.
- Dado invalido sem contaminar EWMA: FAIL/NAO TRATADO.
- Seed e warm-up exatos do Profit: PENDENTE.
- Paridade quantitativa com exportacao Profit: PENDENTE.
- Validacao empirica em grafico 60K: PENDENTE.

## 7. Recomendacao tecnica

Nao alterar a V2.0 validada visualmente. Criar uma revisao V2.1 isolada que mantenha o ultimo estado valido da variancia EWMA nas barras de fronteira de data e nas barras sem dados validos, em vez de alimentar zero na EMA. A implementacao deve ser explicitamente testada para nao recalcular ou usar retorno overnight e para preservar o denominador atraves da fronteira.

Alternativamente, se a regra desejada for resetar a variancia a cada data, isso precisa ser uma decisao formal distinta: o indicador teria aquecimento novo em cada sessao. Nao misturar “nao contar o overnight” com “reiniciar ou decair a EWMA”.

## 8. Referencias documentais

Manual NTSL 4.4 fornecido no projeto:
- Secao 4.1 / 4.2: variaveis de serie, indexacao e dados por candle.
- Secao 19.4: CurrentBar() retorna o indice do candle atual.
- Secao 22.18: Log() retorna o logaritmo natural.
- Secao 25.9: MediaExp(Periodo, Dados) retorna media movel exponencial.

A documentacao da secao MediaExp nao especifica a seed no trecho consultado. Essa lacuna permanece explicitamente aberta.

## 9. Teste reproduzivel

- Script: `MODULOS/VOLATILIDADE/INDICADORES/RV-60K/DIRECIONAL/V2.0/TESTES/test_bm_vol_direcional_60k_v2.py`
- SHA-256 do script: `bea45c6a89f8da22377cbeb27f09bccb9fad3847db41d8a8c37132f889d98f67`
- Resultado local: 8 testes executados, 8 aprovados. Os testes comprovam propriedades matematicas sinteticas e reproduzem a contaminacao da EMA por zero na fronteira; nao sao testes executados no Profit.

## 10. Integridade e estado

- Codigo auditado: BM_VOL_DIRECIONAL_60K_V2.0.src
- SHA-256 do codigo: `b58a415044757e8567c5d438d375903a3e901fc6df1172072d94e5f2435df7e1`
- Commit do codigo: `303405022892eb6a8fac77cbe85f410799165c91`
- Branch: `feature/volatilidade-direcional-v2`
- PR: #46
- Resultado: formula basica aprovada em testes sinteticos; tratamento de fronteira de data reprovado; paridade Profit pendente.
- Estado: V2.0 permanece EXPERIMENTAL. Nao promover a producao.
