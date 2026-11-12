# Módulo VOLATILIDADE — BRICKMASTER RAIZ

| Campo | Valor |
|---|---|
| **ID** | BM-VOL-README-001 |
| **Projeto** | BRICKMASTER RAIZ |
| **Repositório** | [carlos-andrade/BRICKMASTER_GERAL](https://github.com/carlos-andrade/BRICKMASTER_GERAL) |
| **Tipo documental** | README_MODULO |
| **Fase** | F2 — Requisitos e desenho, com componentes isolados em F3 |
| **Estado** | EM_REVISAO — estado global; RV-60K V1.0 integrado em main; V3.0 experimental integrada em develop |
| **Versão** | 1.6.0 |
| **SHA-256 (conteúdo canónico)** | bd27025b47f9628a84d275fc5417472a890d639109dd713baceccbc168ecaef5|
| **Commit de referência (retirada da pasta VIX)** | [d1f91fdcae5d92ac56449b570022011ae7857e6b](https://github.com/carlos-andrade/BRICKMASTER_GERAL/commit/d1f91fdcae5d92ac56449b570022011ae7857e6b) |
| **Commit de referência (organização por indicador — checkpoint da branch)** | [8f69fba6e8abf8fb5db748755705552d92f5d0b9](https://github.com/carlos-andrade/BRICKMASTER_GERAL/commit/8f69fba6e8abf8fb5db748755705552d92f5d0b9) |
| **Commit de referência (versão anterior)** | [70f09f95cfbfdc2df8a0dfffaa6a4b157e367b86](https://github.com/carlos-andrade/BRICKMASTER_GERAL/commit/70f09f95cfbfdc2df8a0dfffaa6a4b157e367b86) |
| **Data de criação** | 2026-10-18 |
| **Data de atualização** | 2026-11-11 |
| **Responsável** | Responsável técnico do BRICKMASTER RAIZ |
| **Aprovador** | Pendente de aprovação formal |
| **Origem** | Evolução do README preexistente; adoção documental baseada no repositório GOVERNANCA |
| **Autoridade superior** | [CONSTITUICAO.md](https://github.com/carlos-andrade/GOVERNANCA/blob/main/CONSTITUICAO.md), [Norma de cabeçalho](https://github.com/carlos-andrade/GOVERNANCA/blob/main/CABE%C3%87ALHO/NORMA-CABECALHO-PADRAO.md), [Carta de roadmap](https://github.com/carlos-andrade/GOVERNANCA/blob/main/CARTA-CONTRATO-PADRAO-ROADMAP.md) |
| **Cadeia de autoridade** | PROMPTS → CARTAS → LAYOUT ÚNICO → CÓDIGO |
| **Rastreabilidade** | Adoção documental registada no histórico Git; fontes e evidências ligadas nas secções próprias |
| **Escopo** | Estrutura, especificação, teste e validação isolada do módulo VOLATILIDADE |
| **Objetivo** | Definir governança rastreável para o módulo antes da integração com o BRICKMASTER |
| **Dependências** | Giroscópio, Estado Gráfico, Dados/Qualidade, Fluxo/Volume, VWAP/TWAP, Intermercado e Risco; contratos efetivos ainda por verificar |

## Contexto Histórico

A pasta foi criada para reunir a definição do módulo de volatilidade. O documento `BASE PARA PROMPT.md` preserva o texto conceitual fornecido para orientar o desenvolvimento. A revisão documental atual aplica os padrões de cabeçalho, rastreabilidade, roadmap, evidência e ciclo de vida consultados no repositório GOVERNANCA.

A pasta `MODULOS/10_VOLATILIDADE_VIX/` foi removida de `main` pelo PR #33, que eliminou o único README de proposta inicial encontrado, sem implementação funcional identificada. O histórico Git foi preservado. O VIX poderá ser estudado como referência externa, mas só poderá ser adotado após validação de proveniência, horário/fuso, atraso, sincronização e relação estatística.

## Objetivo e âmbito

Centralizar a especificação e a evolução dos componentes de volatilidade do BRICKMASTER RAIZ, produzindo contexto para o Giroscópio sem gerar ordens de negociação.

Incluído:
- métricas de volatilidade observada e sua variação;
- classificação de regimes, com fórmulas, janelas, unidades e limiares documentados;
- qualidade, proveniência, sincronização e atualidade dos dados;
- interfaces propostas com os módulos consumidores;
- testes isolados, evidências reproduzíveis, limitações, decisões e versões.

Excluído nesta fase:
- execução ou envio de ordens;
- afirmações de rentabilidade ou garantia de atingir 1% desde a abertura;
- declarar limiares como validados sem evidência;
- considerar VIX substituto direto da volatilidade realizada do ativo operado.

## Contrato preliminar

### Entradas

Dados de mercado identificados, quando aplicável, por ativo, fonte, horário do evento, horário de receção, unidade, janela, método de cálculo e estado de qualidade. Dados externos, inclusive VIX, só podem ser usados após verificação de origem, disponibilidade, sincronização e finalidade.

### Saídas

O contexto proposto deverá identificar:
- regime: `DESCONHECIDO`, `BAIXO`, `NORMAL`, `ELEVADO` ou `EXTREMO`;
- métrica, valor, unidade, método e janela;
- ativo e fonte de origem;
- timestamp do evento e da receção;
- qualidade, atualidade e confiança;
- motivo de bloqueio ou advertência, quando aplicável.

Esta interface é preliminar. O contrato não será considerado estável até ser confrontado com os módulos dependentes.

## Regras de governança e segurança

1. **Evidência antes de alegação:** não declarar testes, publicação técnica, integração, aceitação ou produção sem artefactos verificáveis.
2. **Fail-closed:** dado crítico ausente, atrasado, inválido ou contraditório deve produzir `UNKNOWN/DESCONHECIDO` e bloquear decisões que dependam dessa informação.
3. **Separação de responsabilidades:** dados, cálculo, interpretação, decisão soberana de risco e execução permanecem separados. Este módulo não envia ordens.
4. **Risco prevalece sobre metas:** a hipótese de 1% desde a abertura é objetivo de investigação, nunca promessa nem autorização para ultrapassar limites de risco.
5. **Rastreabilidade:** decisões, requisitos, alterações, testes, evidências, desvios e exceções devem apontar para referências verificáveis.
6. **Histórico preservado:** mudanças devem acrescentar contexto e não apagar resultados desfavoráveis ou decisões anteriores.
7. **Dados governados:** registar origem, qualidade, atualidade, unidade, transformação e limitações; não confundir zero, nulo, desconhecido e dado não recebido.
8. **Segurança:** não gravar segredos, tokens ou dados pessoais desnecessários no repositório.
9. **Revisão humana:** mudanças de alto impacto, alteração de limiares e promoção de estado exigem revisão e aprovação explícitas.
10. **Conformidade individual:** inserir cabeçalho ou citar GOVERNANCA não significa que o módulo esteja totalmente conforme, validado ou aprovado.

## Organização por indicador

A estrutura canónica em construção é `INDICADORES/`, com uma pasta para cada indicador ou família formalmente identificada. O inventário inicial separa:
- `INDICADORES/RV-60K/`: volatilidade realizada no gráfico de 60K trades.
- `INDICADORES/IV-WIN/`: investigação experimental de volatilidade implícita para contexto do WIN.
- `INDICADORES/README.md`: catálogo e convenção de criação de pastas.

Os diretórios originais `NTSL/` e `VALIDACAO/` são mantidos como fontes históricas durante a migração. Não apagar até a reconciliação das referências internas e da integridade dos conteúdos estar concluída.

## Índice de diretórios dos indicadores

- [Catálogo dos indicadores](INDICADORES/README.md)
- [RV-60K — Volatilidade Realizada](INDICADORES/RV-60K/README.md)
- [IV-WIN — Volatilidade Implícita](INDICADORES/IV-WIN/README.md)

Os ficheiros-fonte antigos permanecem nos respetivos caminhos durante a transição. Os documentos acima são os pontos de entrada da organização por indicador; consultar os ficheiros de origem para preservar a rastreabilidade.

## Estrutura documental do módulo

- `README.md` — contexto, estado, contrato preliminar, regras e roadmap.
- `CARTA-CONTRATO-VOLATILIDADE-B3.md` — mandato, limites, responsabilidades, gates, riscos e critérios de aceitação do módulo.
- `PROMPT_ESPECIALISTA_VOLATILIDADE_B3.md` — prompt especializado para investigação quantitativa, sujeito a revisão.
- `LAYOUT-UNICO-VOLATILIDADE-B3.md` — desenho lógico proposto, componentes, pipeline, contratos preliminares, falhas e gates; ainda sujeito a aprovação.
- `BASE PARA PROMPT.md` — base conceitual fornecida, preservada com a identificação documental.
- `ESPECIFICACAO.md` — métricas, fórmulas, unidades, janelas, regimes e decisões de desenho.
- `CONTRATOS.md` — interfaces, dependências e semântica dos campos.
- `TESTES.md` — casos, dados de teste, critérios de aceitação e evidências.
- `CHECKPOINTS.md` — histórico de fases, validações, decisões e pendências.
- `CHANGELOG.md` — resumo versionado das alterações.
- `tests/` e `evidencias/` — implementar quando existirem testes e artefactos reais, sem ficheiros vazios que sugiram validação inexistente.

Ficheiros previstos não são considerados entregáveis concluídos até serem efetivamente criados e verificados.

## Dependências previstas

- **Giroscópio:** consolidar contexto, qualidade e confiança; interface pendente de confirmação.
- **Estado Gráfico:** declarar tipo e granularidade, incluindo gráficos de ticks e referência de 60K quando usados; compatibilidade a validar.
- **Dados/Qualidade:** garantir proveniência, sincronização, integridade e tratamento de dados ausentes/atrasados.
- **Fluxo/Volume e VWAP/TWAP:** possíveis fontes auxiliares para contexto, não pré-requisitos assumidos sem contrato.
- **Intermercado/VIX:** contexto externo sujeito à validação de origem e sincronização.
- **Risco:** autoridade soberana sobre bloqueios; o módulo VOLATILIDADE não substitui nem enfraquece esse controlo.
- Pasta `10_VOLATILIDADE_VIX`: retirada por decisão do responsável; não é dependência nem módulo ativo. O VIX pode ser estudado apenas como referência externa sujeita aos controlos de qualidade definidos neste README.

## Roadmap oficial do módulo

O progresso percentual só será publicado quando houver scorecard com critérios e evidências conforme a norma da GOVERNANCA. Não atribuir percentual estimado neste documento.

| Fase | Objetivo e entregáveis | Critério de saída | Estado |
|---|---|---|---|
| F0 — Estrutura inicial | Criar pasta e README inicial | Artefactos existentes e recuperáveis no GitHub | CONCLUIDA — evidência no histórico Git |
| F1 — Adoção documental e levantamento | Cabeçalho padronizado, regras aplicáveis documentadas e decisão sobre a pasta VIX separada | PR #33 integrado; inventário documental preservado. Reconciliação final continua aberta | CONCLUIDA_COM_RESSALVAS |
| F2 — Requisitos e desenho | Definir métricas, fórmulas, janelas, unidades, fontes, regimes, atualidade e falhas | Contratos globais e dependências revistos; RV-60K possui implementação isolada, sem encerrar F2 global | EM_EXECUCAO_PARCIAL |
| F3 — Construção isolada | Implementar somente após fechar os requisitos | RV-60K V1.0 NTSL integrada; referência V3.0 Python integrada em develop, ainda experimental | EM_EXECUCAO_PARCIAL |
| F4 — Testes e evidências | Testes sintéticos, fronteira, dados inválidos, replay/backtest, reconciliação e limitações | Logs/relatórios reproduzíveis e critérios satisfeitos | PLANEADA |
| F5 — Revisão e integração | Rever compatibilidade e integração com o Giroscópio e Risco | Aprovação explícita, contratos conciliados e rollback definido | BLOQUEADA por F2–F4 |
| F6 — Prontidão/produção | Avaliar observabilidade, suporte, recuperação e autorização | Gate de prontidão e lançamento aprovados com evidência | BLOQUEADA por gates anteriores |

### Ações prioritárias

1. Pasta `MODULOS/10_VOLATILIDADE_VIX/` removida de `main` pelo PR #33; manter qualquer estudo futuro de VIX sob o módulo canónico VOLATILIDADE.
2. Inventariar as métricas candidatas e distinguir volatilidade histórica/realizada, implícita e índices externos.
3. Definir contratos e critérios de dados antes de implementar a classificação dos regimes.
4. Criar testes isolados reproduzíveis e registar evidência antes de qualquer integração.

## Riscos e bloqueios

- **Pasta VIX separada:** removida de `main` pelo PR #33; qualquer uso futuro de VIX permanece opcional e condicionado à validação.
- **Fórmulas e janelas:** ainda não especificadas; qualquer regime numérico permanece por definir.
- **Fontes e dados externos:** feeds, timestamps, atraso permitido e reconciliação ainda por confirmar.
- **Contratos entre módulos:** interfaces dos consumidores ainda não verificadas.
- **Validação de plataforma:** nenhuma validação NTSL, replay, backtest ou tempo real é alegada neste checkpoint.

Sem resolver dependências críticas e cumprir os critérios de saída, as fases posteriores permanecem bloqueadas.

## Evidências

- [Repositório de governança](https://github.com/carlos-andrade/GOVERNANCA)
- [Constituição do sistema de governança](https://github.com/carlos-andrade/GOVERNANCA/blob/main/CONSTITUICAO.md)
- [Norma de cabeçalho documental](https://github.com/carlos-andrade/GOVERNANCA/blob/main/CABE%C3%87ALHO/NORMA-CABECALHO-PADRAO.md)
- [Carta/Contrato de roadmap](https://github.com/carlos-andrade/GOVERNANCA/blob/main/CARTA-CONTRATO-PADRAO-ROADMAP.md)
- [Roadmap padrão](https://github.com/carlos-andrade/GOVERNANCA/blob/main/ROADMAP-PADRAO-GOVERNANCA.md)
- [Norma de estado e percentual](https://github.com/carlos-andrade/GOVERNANCA/blob/main/standards/status-e-percentual-de-conclusao.md)
- [Índice modular do BRICKMASTER](https://github.com/carlos-andrade/BRICKMASTER_GERAL/blob/main/MODULOS/README.md)
- [Carta/Contrato do módulo VOLATILIDADE B3](CARTA-CONTRATO-VOLATILIDADE-B3.md)
- [Prompt especializado de volatilidade B3](PROMPT_ESPECIALISTA_VOLATILIDADE_B3.md)
- [Base conceptual para prompt](BASE%20PARA%20PROMPT.md)

## Validação

Verificações executadas nesta atualização documental:
- consultada a árvore e os documentos canónicos relevantes do repositório GOVERNANCA;
- inspecionados os ficheiros atuais de VOLATILIDADE e o índice modular;
- preservado o conteúdo conceptual de `BASE PARA PROMPT.md`;
- confirmada a ausência de `MODULOS/10_VOLATILIDADE_VIX/` na árvore `main` após o merge do PR #33;
- não foram executados testes de código, cálculos de volatilidade, replay, backtest ou testes de integração.

A normalização documental ainda requer verificação de integridade SHA-256 canónico após o conteúdo final ser fixado. Esta revisão não constitui certificação de conformidade integral nem aprovação para produção.

## Resultado

O módulo passa a documentar os controlos de governança aplicáveis, o estado real, as dependências, os bloqueios e a sequência de gates. Fica em revisão; não está validado para produção.

## Próxima Ação

Próxima fase: concluir F2 — requisitos e desenho, com fórmulas, janelas, unidades, fontes, atualidade e critérios de falha. O VIX permanece apenas como possível dado externo, sem integração presumida.

## Documentos operacionais principais

- [Carta/Contrato — Módulo VOLATILIDADE B3](CARTA-CONTRATO-VOLATILIDADE-B3.md) — proposta para aprovação formal.
- [Prompt Especialista — Inteligência de Volatilidade B3](PROMPT_ESPECIALISTA_VOLATILIDADE_B3.md) — investigação e desenho; estado experimental.
- [Layout Único — Módulo VOLATILIDADE B3](LAYOUT-UNICO-VOLATILIDADE-B3.md) — arquitetura lógica em revisão, sem implementação presumida.
- [Base conceptual](BASE%20PARA%20PROMPT.md) — origem conceptual e limites de interpretação.

## Histórico de alterações

| Versão | Data | Alteração | Responsável | Evidência |
|---|---|---|---|---|
| 1.0.0 | 2026-10-18 | Criação inicial do README do módulo | Responsável técnico do projeto | Histórico Git do repositório |
| 1.1.0 | 2026-10-18 | Adoção documental de regras de governança, roadmap por gates, riscos, dependências e evidências | Responsável técnico do projeto | Histórico Git |
| 1.2.0 | 2026-10-18 | Ligação à Carta/Contrato VOLATILIDADE B3 e ao prompt especializado | Responsável técnico do projeto | Histórico Git |
| 1.3.0 | 2026-10-18 | Ligação ao Layout Único e atualização do índice documental do módulo | Responsável técnico do projeto | Histórico Git |
| 1.5.0 | 2026-10-19 | Catálogo de indicadores individualizados, pastas RV-60K/IV-WIN e candidatos metodológicos; preservação dos caminhos de origem durante a transição | Responsável técnico do projeto | PR #37 — draft |

## Reconciliação de estado — 2026-11-11

Este registo complementa o histórico anterior e prevalece sobre estados de PR que tenham ficado desatualizados:

- PR #32 (RV-60K NTSL): merged; commit de integração `cbcafadbb7bceb50cc6fb52c7f57b03439860964`.
- PR #49 (correções da referência direcional V3.0): merged em `develop`; commit de integração `e8d9b4164ea7d1eeb794ca03cf355978cc11a29c`. A integração não certifica execução CI nem validação com dados reais.
- RV-60K V1.0: implementação NTSL e evidência funcional documentada. Não promover automaticamente a produção.
- V3.0: referência matemática Python experimental; 21 testes definidos, mas aprovação CI deve ser demonstrada separadamente. Não há paridade Profit/NTSL nem backtest comprovados.
- F2 global permanece parcialmente aberta; a existência de um indicador implementado não encerra requisitos, contratos e dependências do módulo inteiro.
- IV-WIN e VIX permanecem investigação; não declarar implementação ou validação.

Commit de referência da revisão: `e8d9b4164ea7d1eeb794ca03cf355978cc11a29c`.
