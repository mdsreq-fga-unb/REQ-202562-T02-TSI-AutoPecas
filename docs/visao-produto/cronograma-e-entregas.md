---
icon: material/calendar-clock
---

# <span id="6-cronograma-e-entregas"></span><span id="cronograma-e-entregas"></span>Cronograma {#cronograma}


O semestre é organizado em sprints quinzenais (com exceção da Sprint 0, de 17 dias), e o desenvolvimento do produto distribui as **12 histórias de usuário (US) do MVP** entre as Sprints 3 e 5, conforme a [priorização](priorizacao.md) e o [Catálogo de requisitos](requisitos-de-software.md) — as referências a 13 RFs nas Sprints 2 e 3 preservam o escopo anterior à retirada da [US14](requisitos-de-software.md#rf14) do MVP. Cada sprint distingue **Atividades planejadas**, **Resultados no período**, **Transferências e conclusões posteriores** (com evidências e responsáveis pelo acompanhamento) e, na sprint ativa, a **Sequência restante**.

<div class="schedule-page" markdown="1">

## Visão geral

Selecione uma sprint para consultar seu planejamento completo.

<table class="schedule-overview">
<thead><tr><th scope="col">Sprint</th><th scope="col">Período</th><th scope="col">Foco</th><th scope="col">Status</th></tr></thead>
<tbody>
<tr>
<td data-label="Sprint"><a href="#sprint-0" data-sprint-link>Sprint 0</a></td>
<td data-label="Período"><time datetime="2026-08-24">24/08/2026</time><br>a <time datetime="2026-09-10">10/09/2026</time></td>
<td data-label="Foco">Descoberta do negócio e preparação do projeto</td>
<td data-label="Status"><span class="delivery-status delivery-status--done">Concluída</span></td>
</tr>
<tr>
<td data-label="Sprint"><a href="#sprint-1" data-sprint-link>Sprint 1</a></td>
<td data-label="Período"><time datetime="2026-09-11">11/09/2026</time><br>a <time datetime="2026-09-24">24/09/2026</time></td>
<td data-label="Foco">Revisão da visão e levantamento de requisitos</td>
<td data-label="Status"><span class="delivery-status delivery-status--done">Concluída</span></td>
</tr>
<tr>
<td data-label="Sprint"><a href="#sprint-2" data-sprint-link>Sprint 2</a></td>
<td data-label="Período"><time datetime="2026-09-25">25/09/2026</time><br>a <time datetime="2026-10-08">08/10/2026</time></td>
<td data-label="Foco">Priorização do MVP e padrões técnicos</td>
<td data-label="Status"><span class="delivery-status delivery-status--done">Concluída</span></td>
</tr>
<tr>
<td data-label="Sprint"><a href="#sprint-3" data-sprint-link>Sprint 3</a></td>
<td data-label="Período"><time datetime="2026-10-09">09/10/2026</time><br>a <time datetime="2026-10-22">22/10/2026</time></td>
<td data-label="Foco">Cadastro, edição e status das peças</td>
<td data-label="Status"><span class="delivery-status delivery-status--done">Concluída</span></td>
</tr>
<tr>
<td data-label="Sprint"><a href="#sprint-4" data-sprint-link>Sprint 4</a></td>
<td data-label="Período"><time datetime="2026-10-23">23/10/2026</time><br>a <time datetime="2026-11-05">05/11/2026</time></td>
<td data-label="Foco">Catálogo, importação, entradas e saldo</td>
<td data-label="Status"><span class="delivery-status delivery-status--done">Concluída</span></td>
</tr>
<tr>
<td data-label="Sprint"><a href="#sprint-5" data-sprint-link>Sprint 5</a></td>
<td data-label="Período"><time datetime="2026-11-06">06/11/2026</time><br>a <time datetime="2026-11-19">19/11/2026</time></td>
<td data-label="Foco">Movimentações, vendas e validação do MVP</td>
<td data-label="Status"><span class="delivery-status delivery-status--done">Concluída</span></td>
</tr>
<tr>
<td data-label="Sprint"><a href="#sprint-6" data-sprint-link>Sprint 6</a></td>
<td data-label="Período"><time datetime="2026-11-20">20/11/2026</time><br>a <time datetime="2026-12-03">03/12/2026</time></td>
<td data-label="Foco">Implantação, carga inicial e treinamento</td>
<td data-label="Status"><span class="delivery-status schedule-status--active">Em andamento</span></td>
</tr>
</tbody>
</table>

## Detalhamento por sprint

<div class="schedule-controls">
<button type="button" class="schedule-toggle" data-schedule-toggle aria-expanded="false" aria-controls="sprint-0 sprint-1 sprint-2 sprint-3 sprint-4 sprint-5 sprint-6" hidden>Expandir todas as sprints</button>
</div>

<details class="sprint-details" id="sprint-0" markdown="1">
<summary><span class="sprint-details__title">Sprint 0</span><span class="sprint-details__period"><time datetime="2026-08-24">24/08/2026</time> a <time datetime="2026-09-10">10/09/2026</time></span><span class="delivery-status delivery-status--done">Concluída</span></summary>
<div class="sprint-details__body" markdown="1">

**Objetivo**

Compreender o domínio de autopeças, definir o escopo do produto e preparar o ambiente de desenvolvimento

**Histórias previstas**

—

**Atividades planejadas**

- Elaboração do Documento de Visão do Produto e Projeto (seções 1 a 7 do template original)
- Elaboração do Rich Picture e da análise de causas (Ishikawa) do cenário operacional da loja
- Estruturação inicial do repositório Git/GitHub e publicação da documentação no GitHub Pages

**Resultados comprovados e evidências**

- [Documento de Visão do Produto e Projeto](index.md) e [Entrega 1](../entregas/entrega-1.md) — *Acompanhamento: João Melo (coordenação/PO), Leonardo Lopes, Rodrigo Barbosa e Bruno Ferreira*
- [Rich Picture e Diagrama de Ishikawa](cenario-problema-e-desafios.md#rich-picture) — *Acompanhamento: João Melo*
- [Repositório estruturado no GitHub](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas) e workflow de publicação da documentação ([`docs.yml`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/.github/workflows/docs.yml)) — *Acompanhamento: Thiago Gomes e Luiz Moreira*

**Validação com o cliente**

Validação da viabilidade do projeto: o proprietário confirma que os problemas e as necessidades descritos refletem a realidade da loja — *Acompanhamento: João Melo (PO)*

**Registro da sprint:** [Ata da Sprint 0](../atas/sprint-0.md)

</div>
</details>

<details class="sprint-details" id="sprint-1" markdown="1">
<summary><span class="sprint-details__title">Sprint 1</span><span class="sprint-details__period"><time datetime="2026-09-11">11/09/2026</time> a <time datetime="2026-09-24">24/09/2026</time></span><span class="delivery-status delivery-status--done">Concluída</span></summary>
<div class="sprint-details__body" markdown="1">

**Objetivo**

Correção dos feedbacks do professor; elicitar, analisar e declarar os requisitos do sistema a partir das características de produto (CPs) revisadas

**Histórias previstas**

—

**Atividades planejadas**

- Correção dos apontamentos da Unidade 1 no Documento de Visão do Produto
- Revisão dos Objetivos Específicos (OE1 a OE6) e das Características de Produto (CP1 a CP9)
- Elicitação, análise e declaração dos requisitos funcionais e não funcionais derivados das CPs

**Resultados comprovados e evidências**

- [Correções da Unidade 1 rastreadas por issue e PR (PRs #11 a #18)](../entregas/entrega-2.md) — *Acompanhamento: João Melo (#11, #16), Bruno Ferreira (#13), Thiago Gomes (#14), Luiz Moreira (#15), Leonardo Lopes (#17) e Rodrigo Barbosa (#18)*
- [Objetivos específicos e características de produto revisados](solucao-e-caracteristicas.md#objetivos-especificos-oe-do-produto) — *Acompanhamento: João Melo e Thiago Gomes*
- [Catálogo de requisitos funcionais e não funcionais](requisitos-de-software.md) — *Acompanhamento: Thiago Gomes e Luiz Moreira*

**Validação com o cliente**

Apresentação dos requisitos e funcionalidades levantados ao proprietário para alinhamento — *Acompanhamento: João Melo (PO) e Equipe*

**Registro da sprint:** [Ata da Sprint 1](../atas/sprint-1.md)

</div>
</details>

<details class="sprint-details" id="sprint-2" markdown="1">
<summary><span class="sprint-details__title">Sprint 2</span><span class="sprint-details__period"><time datetime="2026-09-25">25/09/2026</time> a <time datetime="2026-10-08">08/10/2026</time></span><span class="delivery-status delivery-status--done">Concluída</span></summary>
<div class="sprint-details__body" markdown="1">

**Objetivo**

Consolidar os requisitos e o backlog priorizado e definir os padrões técnicos do projeto, sem andamento de funcionalidades

**Histórias previstas**

—

**Atividades planejadas**

- Consolidação dos requisitos funcionais (RF01 a RF40) e não funcionais (RNF01 a RNF05)
- Priorização do backlog e definição do escopo do MVP (13 RFs)
- Definição e adoção do padrão de codificação, nomenclatura, arquitetura em camadas e convenções de Git
- Preparação inicial do pipeline de integração contínua (CI)

**Resultados comprovados e evidências**

- [Catálogo de requisitos](requisitos-de-software.md), [Priorização](priorizacao.md) e [MVP definido com 13 RFs](requisitos-de-software.md#objetivo-do-incremento) — *Acompanhamento: Luiz Moreira (consolidação de VN e MoSCoW), Thiago Gomes (matriz e catálogo) e João Melo (PO)*
- [Padrões de codificação, arquitetura e versionamento](padroes-de-codificacao.md) (também publicados no [`README.md`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas#padr%C3%B5es-de-codifica%C3%A7%C3%A3o)) — *Acompanhamento: Bruno Ferreira, Luiz Moreira e Rodrigo Barbosa*
- Automação de publicação da documentação ([`docs.yml`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/.github/workflows/docs.yml)) e pipeline de CI da aplicação ([`app-check.yml`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/.github/workflows/app-check.yml), consolidado via [PR #57](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/57)) — *Acompanhamento: Thiago Gomes, Bruno Ferreira e Luiz Moreira*

**Validação com o cliente**

Validação do escopo e dos critérios de aceite do MVP com o proprietário — *Acompanhamento: João Melo (PO) e Luiz Moreira*

**Registro da sprint:** [Ata da Sprint 2](../atas/sprint-2.md)

</div>
</details>

<details class="sprint-details" id="sprint-3" markdown="1">
<summary><span class="sprint-details__title">Sprint 3</span><span class="sprint-details__period"><time datetime="2026-10-09">09/10/2026</time> a <time datetime="2026-10-22">22/10/2026</time></span><span class="delivery-status delivery-status--done">Concluída</span></summary>
<div class="sprint-details__body" markdown="1">

**Objetivo**

Definir o DoR e o DoD; corrigir os apontamentos da Unidade 2; iniciar o catálogo de peças com cadastro, edição e status

**Histórias previstas**

[US01](requisitos-de-software.md#rf01), [US05](requisitos-de-software.md#rf05), [US06](requisitos-de-software.md#rf06)

**Atividades planejadas**

- Consolidação da [Entrega 2](../entregas/entrega-2.md) e das correções solicitadas pelo professor
- Definição e adoção de DoR e DoD pela equipe
- Desenvolvimento de US01 (cadastro de peça), US05 (edição de peça) e US06 (alteração de status ativo/inativo) com testes unitários escritos antes da implementação (TDD)
- Relatório de cobertura de testes como critério de verificação da DoD

**Resultados comprovados e evidências**

- [DoR e DoD definidos e publicados](dor-e-dod.md) — *Acompanhamento: Leonardo Lopes (DoR), João Melo (DoD) e Thiago Gomes (revisão)*
- [Entrega 2 consolidada e correções da Unidade 1 rastreadas](../entregas/entrega-2.md) — *Acompanhamento: Thiago Gomes e João Melo*
- Estruturação dos 3 épicos (`#41` a `#43`) e das 13 histórias de usuário do MVP (`#27` a `#39`) no [GitHub Issues e GitHub Projects](interacao-equipe-cliente.md#evidencias) — *Acompanhamento: Thiago Gomes, Rodrigo Barbosa e Luiz Moreira*
- [Validação assíncrona do papel de Gerente de projeto / Product Owner com o cliente](../atas/validacao-papel-po.md) — *Acompanhamento: Luiz Moreira e João Melo*

**Transferência e conclusão posterior**

- **Transferido para a Sprint 5 (e complementos na Sprint 6):** implementação de [US01](requisitos-de-software.md#rf01), [US05](requisitos-de-software.md#rf05) e [US06](requisitos-de-software.md#rf06) e validação operacional com o cliente. *Motivo:* foco do período em DoR/DoD, Entrega 2 e estruturação do backlog antes da base do monorepo/CI ([PR #57](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/57)), somado à dependência de `CA05.5`/`CA05.7` em relação à [US03](requisitos-de-software.md#rf03) e de `CA06.5` em relação às [US08](requisitos-de-software.md#rf08), [US09](requisitos-de-software.md#rf09), [US10](requisitos-de-software.md#rf10) e [US15](requisitos-de-software.md#rf15).
- **Concluído na Sprint 5 (14/11/2026):** cadastro ([US01](requisitos-de-software.md#rf01)), edição cadastral ([US05](requisitos-de-software.md#rf05)) e alternância de status ([US06](requisitos-de-software.md#rf06)) integrados pelo [PR #65](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/65) ([CI #43621478818](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/actions/runs/43621478818)).
- **Concluído na Sprint 6 (24/11 a 29/11/2026):** edição e remoção de aplicações (`CA05.5`/`CA05.7`), visibilidade na busca (`CA06.4`) e bloqueio de entrada integrados no [PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77); demais bloqueios do `CA06.5` concluídos nos PRs [#98](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/98) (saída), [#96](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/96) (venda) e [#104](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/104) (ajuste). Com os débitos de implementação atendidos, o status atual registra sua conclusão, sem atribuir essas entregas ao período de outubro.

**Validação com o cliente**

Além da confirmação histórica da lista de 13 RFs do MVP ([Ata da Sprint 3](../atas/sprint-3.md)) e da [validação do papel de PO](../atas/validacao-papel-po.md), houve o [registro assíncrono de 16/11/2026](../atas/validacao-us-cliente.md) com concordância descritiva das seis funções iniciais (sem registro de ambiente ou tarefas naquela data), complementado na [Sprint 6](#sprint-6) pela validação prática do sistema completo com o proprietário ([gravação da validação](../entregas/entrega-4.md#feedback-final-do-cliente)).

**Registro da sprint:** [Ata da Sprint 3](../atas/sprint-3.md) · [Validação assíncrona do papel de PO](../atas/validacao-papel-po.md) · [Validação assíncrona de 16/11/2026](../atas/validacao-us-cliente.md)

</div>
</details>

<details class="sprint-details" id="sprint-4" markdown="1">
<summary><span class="sprint-details__title">Sprint 4</span><span class="sprint-details__period"><time datetime="2026-10-23">23/10/2026</time> a <time datetime="2026-11-05">05/11/2026</time></span><span class="delivery-status delivery-status--done">Concluída</span></summary>
<div class="sprint-details__body" markdown="1">

**Objetivo**

Concluir o catálogo de peças, importar peças em lote e iniciar o controle de estoque com entradas e saldo

**Histórias previstas**

[US03](requisitos-de-software.md#rf03), [US04](requisitos-de-software.md#rf04), [US02](requisitos-de-software.md#rf02), [US08](requisitos-de-software.md#rf08), [US12](requisitos-de-software.md#rf12)

**Atividades planejadas**

- US03: associação de aplicações por veículo (marca, modelo e ano)
- US04: busca por código do fabricante, nome, categoria ou veículo
- US02: importação de cadastros de peças via planilha .xlsx
- US08: registro de entrada de peças
- US12: consulta de saldo
- Testes unitários das regras de saldo escritos via TDD
- Ensaio da carga inicial com uma amostra da planilha e definição do procedimento de registro dos saldos
- Refatoração dos débitos técnicos da sprint anterior

**Resultados comprovados e evidências**

- Consolidação do escopo em um [Catálogo de requisitos integrado](requisitos-de-software.md) com fonte única em [`tools/docs/data/backlog.json`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/tools/docs/data/backlog.json) e [Organização e atualização dos requisitos](historico-de-evolucao.md) ([PR #56](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/56)) — *Acompanhamento: Thiago Gomes*
- Formulários padronizados de issues para histórias e épicos ([`.github/ISSUE_TEMPLATE/`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/tree/main/.github/ISSUE_TEMPLATE)) e automação de coleta e validação do backlog ([`backlog.py`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/tools/docs/scripts/backlog.py) e workflow [`backlog-check.yml`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/.github/workflows/backlog-check.yml)) — *Acompanhamento: Thiago Gomes e Bruno Ferreira*

**Transferência e motivos**

- **Sprint 4 → Sprint 5:** as cinco US previstas e o ensaio da carga inicial foram transferidos porque a sprint concentrou-se na base única do catálogo ([PR #56](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/56)) e dependia do cadastro ([US01](requisitos-de-software.md#rf01)) e do monorepo ([PR #57](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/57)), ainda não integrados até `05/11` — *Acompanhamento: Bruno Ferreira, Luiz Moreira, Rodrigo Barbosa e Leonardo Lopes*.
- **Sprint 5 → Sprint 6:** as cinco US foram desenvolvidas em `16–18/11`, mas a revisão conjunta e os ajustes de borda concluíram o merge em **24/11/2026** ([Sprint 6](#sprint-6)); já o ensaio da carga inicial dependia das planilhas reais da loja, levantadas em **26–29/11** ([ata de 26/11](../atas/levantamento-dados-loja.md) e [Issue #84](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/84)).

**Conclusão posterior (Sprint 6)**

| Item | Resultado alcançado posteriormente | Evidências |
| --- | --- | --- |
| [US03](requisitos-de-software.md#rf03), [US04](requisitos-de-software.md#rf04) e [US08](requisitos-de-software.md#rf08) | Integradas em `24/11`, [desempenho verificado em produção](verificacao-rnfs.md#rnf04) e fluxos validados com o proprietário ([gravação da validação](../entregas/entrega-4.md#feedback-final-do-cliente)) | [#29](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/29), [#30](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/30), [#33](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/33) · [PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77) · [CI #45468036815](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/actions/runs/45468036815) |
| [US02 — Importar planilha](requisitos-de-software.md#rf02) | Integrada em `24/11`, 10 categorias definidas em `26–29/11` e fluxo validado com o proprietário ([gravação da validação](../entregas/entrega-4.md#feedback-final-do-cliente)) | [#28](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/28) · [PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77) · [Levantamento 27/11](../atas/levantamento-dados-loja-27-11-importacao-categorias.md) |
| [US12 — Consultar saldo](requisitos-de-software.md#rf12) | Integrada em `24/11`, verificada no ciclo completo de estoque/vendas e validada com o proprietário ([gravação da validação](../entregas/entrega-4.md#feedback-final-do-cliente)) | [#36](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/36) · [PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77) · [CI #46216766844](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/actions/runs/46216766844) |
| Ensaio da carga inicial | Planilhas reais analisadas e 311 peças classificadas e conferidas em `26–29/11` para aplicação na Sprint 6 | [Levantamento 27/11](../atas/levantamento-dados-loja-27-11-importacao-categorias.md) · [29/11](../atas/levantamento-dados-loja-29-11.md) |

Com a quitação posterior dos itens transferidos, o status atual da sprint é registrado como concluído, sem atribuir essas entregas ao período original.

**Validação com o cliente**

Catálogo completo, importação e consulta de saldo validados na sessão prática com o proprietário na [Sprint 6](#sprint-6) ([gravação da validação](../entregas/entrega-4.md#feedback-final-do-cliente)) — *Acompanhamento: João Melo (PO)*

</div>
</details>

<details class="sprint-details" id="sprint-5" markdown="1">
<summary><span class="sprint-details__title">Sprint 5</span><span class="sprint-details__period"><time datetime="2026-11-06">06/11/2026</time> a <time datetime="2026-11-19">19/11/2026</time></span><span class="delivery-status delivery-status--done">Concluída</span></summary>
<div class="sprint-details__body" markdown="1">

**Objetivo**

Quitar os débitos técnicos e de implementação das Sprints 3 e 4, completar as movimentações e as vendas do MVP e validá-lo com o proprietário

**Histórias previstas**

- **Escopo próprio da Sprint 5:** [US09](requisitos-de-software.md#rf09), [US10](requisitos-de-software.md#rf10), [US15](requisitos-de-software.md#rf15), [US16](requisitos-de-software.md#rf16)
- **Débitos recebidos:** Sprints [3](#sprint-3) (`US01`, `US05`, `US06`) e [4](#sprint-4) (`US02`, `US03`, `US04`, `US08`, `US12`)

**Atividades planejadas**

- Estruturação do monorepo da aplicação (`frontend/` e `backend/`), containerização Docker e configuração do pipeline de CI com cobertura de testes
- Quitação dos débitos de desenvolvimento das Sprints 3 e 4 e ensaio da carga inicial
- Implementação de saída manual ([US09](requisitos-de-software.md#rf09)), ajuste de inventário ([US10](requisitos-de-software.md#rf10)), venda com baixa automática ([US15](requisitos-de-software.md#rf15)) e cancelamento com reversão ([US16](requisitos-de-software.md#rf16)), com testes do ciclo completo
- Preparação de produção, rotina de backup diária e teste de restauração ([RNF06](requisitos-de-software.md#rnf06-backup-e-recuperacao-de-dados)), manual preliminar e sessão de aceitação com o proprietário

**Resultados concluídos no período (`06/11 a 19/11`)**

- Monorepo (`frontend/`, `backend/`, `compose.yaml` e `render.yaml`) e CI da aplicação ([`app-check.yml`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/actions/workflows/app-check.yml)) ativos via [PR #57](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/57); suítes `pytest`/`Vitest`, artefatos de cobertura e `agent-check.yml` integrados via [PR #58](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/58) — *Acompanhamento: Bruno Ferreira, Luiz Moreira, Rodrigo Barbosa, Leonardo Lopes e Thiago Gomes*
- Prototipação rápida dos 5 fluxos do MVP ([PR #62](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/62)), consolidação do MVP em 12 US e [Entrega 3](../entregas/entrega-3.md) (`PRs #59` a `#76`) — *Acompanhamento: Equipe*
- Quitação de `US01`, `US05` (cadastral) e `US06` (alternância) via [PR #65](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/65) (`14/11`) e concordância descritiva assíncrona em `16/11` ([registro](../atas/validacao-us-cliente.md)) — *Acompanhamento: Thiago Gomes, Bruno Ferreira e João Melo*

**Transferência para a Sprint 6 e conclusão posterior**

- **Motivos da transferência:** o acúmulo da Entrega 3, do `PR #65` e do desenvolvimento das cinco US da Sprint 4 adiou a integração da camada de estoque (`US08`/`US12`) para `24/11`, da qual `US09`, `US10`, `US15` e `US16` dependiam diretamente (`parts.stock_balance` e `stock_movements`). Já o ensaio de carga, o backup, a publicação e a sessão de aceitação dependiam do ciclo completo integrado e das planilhas reais da loja.
- **Concluído posteriormente na Sprint 6 (`24/11 a 30/11`):** após o [PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77) (`24/11`), foram integradas [US09](requisitos-de-software.md#rf09) ([#34](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/34), [PR #98](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/98)), [US10](requisitos-de-software.md#rf10) ([#35](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/35), [PR #104](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/104)), [US15](requisitos-de-software.md#rf15) ([#38](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/38), [PR #96](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/96)) e [US16](requisitos-de-software.md#rf16) ([#39](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/39), [PR #103](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/103)), com CI aprovada ([Run #46216766844](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/actions/runs/46216766844)), além da [publicação em produção](https://req-202562-t02-tsi-auto-pecas.vercel.app/), rotina/ensaio de backup (`RNF06`, [PR #112](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/112)) e validação prática com o proprietário ([gravação da validação](../entregas/entrega-4.md#feedback-final-do-cliente)) — registrando a sprint como concluída sem atribuir essas entregas à quinzena anterior.

**Validação com o cliente**

Após a [concordância assíncrona com a descrição de seis funções em 16/11/2026](../atas/validacao-us-cliente.md), o ciclo operacional completo e as 12 US do MVP foram validados com o proprietário na [Sprint 6](#sprint-6) ([gravação da validação](../entregas/entrega-4.md#feedback-final-do-cliente)) — *Acompanhamento: João Melo (PO) e Leonardo Lopes (QA)*

</div>
</details>

<details class="sprint-details" id="sprint-6" markdown="1">
<summary><span class="sprint-details__title">Sprint 6</span><span class="sprint-details__period"><time datetime="2026-11-20">20/11/2026</time> a <time datetime="2026-12-03">03/12/2026</time></span><span class="delivery-status schedule-status--active">Em andamento</span></summary>
<div class="sprint-details__body" markdown="1">

**Objetivo**

Implantar o MVP em produção, realizar a carga inicial dos cadastros de peças e dos saldos de estoque, treinar o proprietário e estabilizar o sistema

**Histórias previstas**

—

**Atividades planejadas**

- Deploy do MVP em produção no início da sprint, após os testes e a validação com o proprietário
- Ativação e verificação da rotina de backup em produção, com conferência da primeira cópia diária (RNF06)
- Carga inicial dos cadastros de peças via US02, com arquivo `.xlsx` preparado pela equipe (código do fabricante, nome e categoria), sem códigos repetidos e com conferência da lista pelo proprietário
- Registro dos saldos iniciais conforme o procedimento inicial aceito pelo proprietário em 29/11 (entrada nas peças ligadas ao código e ajuste de inventário nas demais, na primeira movimentação), mapeamento do restante do estoque e conferência com o estoque físico junto ao proprietário antes do início da operação real
- Treinamento do proprietário com o manual finalizado em linguagem simples
- Janela de estabilização para correção de problemas encontrados em uso real
- Guia de manutenção finalizado
- Vídeo de demonstração com o sistema em produção

**Resultados já comprovados na sprint (`20/11 a 01/12`)**

- Conclusão e integração na `main` das 9 US recebidas das Sprints 4 e 5 (`PR #77`, `PR #98`, `PR #96`, `PR #103` e `PR #104`), completando **12/12 US do MVP integradas** com CI aprovada ([Run #46216766844](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/actions/runs/46216766844)) — *Acompanhamento: Equipe*
- Publicação do MVP em produção ([catálogo publicado](https://req-202562-t02-tsi-auto-pecas.vercel.app/) + API no Render + Supabase), verificação dos `RNF01` a `RNF06` ([PR #112](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/112)) e avaliação dos protótipos com o proprietário ([PR #113](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/113)) — *Acompanhamento: Bruno Ferreira, Luiz Moreira, Rodrigo Barbosa e Thiago Gomes*
- Classificação das **311 peças** nos 10 grupos do catálogo VW e acordo do procedimento inicial de saldos ([levantamento de 27/11](../atas/levantamento-dados-loja-27-11-importacao-categorias.md) e [29/11](../atas/levantamento-dados-loja-29-11.md)) — *Acompanhamento: João Melo, Luiz Moreira e Thiago Gomes*
- **Validação prática do sistema completo e das 12 US do MVP concluída e gravada com Antônio Marcos** ([gravação da validação](../entregas/entrega-4.md#feedback-final-do-cliente)), consolidada junto ao [vídeo de demonstração da Entrega 4](../entregas/entrega-4.md#video-da-apresentacao) — *Acompanhamento: João Melo (PO), Leonardo Lopes e Equipe*

**Sequência de encerramento da sprint (`30/11 a 03/12`)**

| Janela | Escopo da etapa | Situação | Acompanhamento |
| --- | --- | --- | --- |
| **1. Publicação, RNFs e backup (`RNF06`)**<br>`30/11 a 01/12` | Ambiente publicado na Vercel/Render/Supabase, workflow diário criptografado, secrets no GitHub e teste de restauração em banco isolado. | Concluído ([PR #112](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/112)). | Bruno Ferreira, Luiz Moreira e Rodrigo Barbosa |
| **2. Validação do MVP e Entrega 4**<br>`30/11 a 01/12` | Sessão prática de validação das 12 US e do sistema completo com o proprietário ([gravação da validação](../entregas/entrega-4.md#feedback-final-do-cliente)) e consolidação da [Entrega 4](../entregas/entrega-4.md) ([vídeo da apresentação](../entregas/entrega-4.md#video-da-apresentacao)). | Concluído ([Entrega 4](../entregas/entrega-4.md) e [feedback final](../entregas/entrega-4.md#feedback-final-do-cliente) publicados). | Equipe completa |
| **3. Carga inicial na loja e treinamento**<br>`01/12 a 02/12` | Carga das 311 peças via [US02](requisitos-de-software.md#rf02), lançamento dos saldos iniciais das peças com código via [US08](requisitos-de-software.md#rf08), conferência física por amostragem e entrega do manual de uso. | Planilha de 311 peças conferida pelo proprietário; carga definitiva e treinamento programados. | João Melo, Bruno Ferreira, Leonardo Lopes e Thiago Gomes |
| **4. Estabilização e aceite final**<br>`02/12 a 03/12` | Janela pós-Entrega 4 reservada para estabilização em operação real, entrega do guia de manutenção e termo de aceite ao encerrar a Sprint 6. | Janela reservada; peças sem código e demais anúncios do Mercado Livre seguem incrementalmente no uso diário. | Equipe completa |

A sequência se sustenta porque **as 12 US estão integradas, o ambiente publicado está ativo e a validação prática do sistema com o proprietário já foi concluída**, concentrando `01/12–03/12` na carga definitiva da loja, entrega dos manuais e estabilização operacional.

**Validação com o cliente**

Ciclo operacional completo e as 12 US do MVP validados em sessão gravada com Antônio Marcos ([gravação da validação](../entregas/entrega-4.md#feedback-final-do-cliente)), seguida da conferência dos saldos na carga inicial e do termo de aceite — *Acompanhamento: João Melo (PO) e Equipe*

</div>
</details>

</div>

## Princípios do cronograma

- **Cadência quinzenal nas quintas-feiras:** as sprints de 1 a 6 possuem duração padrão de 14 dias, encerrando sempre em uma quinta-feira em semanas alternadas. A Sprint 0 é excepcional, com 17 dias, por cobrir a formação da equipe e a elaboração do documento de visão.
- **Planejamento por US do MVP:** as 12 US do MVP ([US01](requisitos-de-software.md#rf01), [US02](requisitos-de-software.md#rf02), [US03](requisitos-de-software.md#rf03), [US04](requisitos-de-software.md#rf04), [US05](requisitos-de-software.md#rf05), [US06](requisitos-de-software.md#rf06), [US08](requisitos-de-software.md#rf08), [US09](requisitos-de-software.md#rf09), [US10](requisitos-de-software.md#rf10), [US12](requisitos-de-software.md#rf12), [US15](requisitos-de-software.md#rf15) e [US16](requisitos-de-software.md#rf16)) estão distribuídas pelas sprints 3 a 5, agrupadas por dependência lógica: catálogo de peças → movimentações e saldo → vendas. As US seguem a numeração dos RFs de origem; a US14 (retirada do MVP), os RFs condicionados (RF11, RF13, RF21, RF22 e RF25) e os demais RFs de menor prioridade ficam fora do cronograma, como evolução futura, e só serão reavaliados se houver folga após a Sprint 5.
- **Validação do cliente foca em negócio:** o proprietário valida se o produto atende à operação da loja; decisões técnicas são responsabilidade da equipe.
- **Carga inicial com escopo definido:** serão transferidos os cadastros de peças e estabelecidos os saldos iniciais de estoque. A US02 importa os cadastros a partir de um arquivo `.xlsx` preparado pela equipe (código do fabricante, nome e categoria), sem códigos repetidos, e o proprietário confere a lista; peças sem código e códigos equivalentes são cadastrados depois, conforme o [levantamento de 27/11](../atas/levantamento-dados-loja-27-11-importacao-categorias.md). Para os saldos, a equipe propôs e o proprietário aceitou em 29/11 ([complemento do levantamento](../atas/levantamento-dados-loja-29-11.md)) lançar o saldo pela entrada (US08) nas peças ligadas ao código e ajustar as demais pelo ajuste de inventário (US10) na primeira movimentação de cada uma. A ligação dos demais anúncios com saldo aos códigos das peças segue pendente, a ser completada com o proprietário, e o procedimento é ensaiado com dados de teste para evitar contagem duplicada. O proprietário confere os saldos antes do início da operação real. A importação do histórico de vendas e movimentações não integra essa carga inicial.
- **Propriedade coletiva do código e acompanhamento nominal por tarefa:** conforme a prática de XP adotada em [Estratégias de engenharia de software](estrategias-engenharia-de-software.md#xp), qualquer desenvolvedor pode evoluir e revisar qualquer parte do código seguindo os [Padrões de codificação](padroes-de-codificacao.md). Essa propriedade coletiva não substitui a identificação nominal de quem acompanha cada tarefa: cada entregável da sprint registra os integrantes responsáveis pelo seu acompanhamento neste cronograma, e cada história de usuário possui seus responsáveis (*Assignees*) atribuídos nas issues do GitHub, refletidos no [Catálogo de requisitos](requisitos-de-software.md) e no quadro [GitHub Projects](interacao-equipe-cliente.md#evidencias). O Product Owner (João Melo) coordena as validações com o cliente ao final de cada sprint.
- **Requisitos não funcionais transversais:** RNF01 a RNF06 (responsividade, tolerância a falhas de conexão, compatibilidade com navegadores, desempenho, segurança de dados e backup) não ocupam uma sprint isolada; orientam as decisões técnicas e de interface em todas as sprints de desenvolvimento, garantindo consistência dos dados de estoque e uso adequado em diferentes dispositivos durante a operação da loja.

## Versionamento

| Versão | Data | Descrição | Autor(es/as) |
| :----: | :--: | --- | --- |
| 1.0 | 04/09/2026 | Iniciação do documento | [Thiago Gomes](https://github.com/thgomxs) |
| 1.1 | 07/09/2026 | Adição da tabela de Cronograma de Sprints | [Bruno Ferreira](https://github.com/brunnf) |
| 1.2 | 25/09/2026 | Reestruturação completa do cronograma: cadência quinzenal nas quintas-feiras, agrupamento das CPs por dependência, inclusão de atividades de implantação e marco de especificação; atualização das CPs com base nas características revisadas | [Bruno Ferreira](https://github.com/brunnf) |
| 1.3 | 11/10/2026 | Substituição das CPs por RFs do MVP e reorganização do cronograma | [Bruno Ferreira](https://github.com/brunnf) |
| 1.4 | 12/10/2026 | Substituição dos RFs pelas User Stories (US) do MVP, com links para o Backlog de produto | [Bruno Ferreira](https://github.com/brunnf) |
| 1.5 | 13/10/2026 | Correção do link para a seção de histórias de usuário após a renumeração do backlog. | [Thiago Gomes](https://github.com/thgomxs) |
| 1.6 | 04/11/2026 | Remoção da numeração estrutural e ajuste da hierarquia dos títulos, com links estáveis e preservação das âncoras anteriores. | [Thiago Gomes](https://github.com/thgomxs) |
| 1.7 | 04/11/2026 | Reorganização visual do cronograma em resumo responsivo e detalhes expansíveis por sprint, preservando períodos, objetivos, histórias, entregáveis e validações. | [Thiago Gomes](https://github.com/thgomxs) |
| 1.8 | 05/11/2026 | Acesso direto pela aba Cronograma, simplificação do título e inclusão de links para as atas preenchidas e a entrega citada no planejamento. | [Thiago Gomes](https://github.com/thgomxs) |
| 1.9 | 09/11/2026 | Atualização do andamento até a Sprint 5, distinção entre atividades planejadas, resultados comprovados, débitos transferidos e entregas previstas, inclusão das evidências técnicas (padrão de codificação e CI da aplicação) e identificação nominal de acompanhamento por entrega. | [Bruno Ferreira](https://github.com/brunnf) |
| 1.10 | 10/11/2026 | Retirada da US14 (filtro do histórico por período) da Sprint 5 e atualização da contagem de histórias do MVP no cronograma (12 US), após sua saída do escopo do MVP. | [Bruno Ferreira](https://github.com/brunnf) |
| 1.11 | 16/11/2026 | Vínculo das atividades de backup das Sprints 5 e 6 ao RNF06 e inclusão do RNF06 entre os requisitos transversais (#49). | [Rodrigo Barbosa](https://github.com/RodrigoCBarbosa) |
| 1.12 | 16/11/2026 | Registro da Sprint 3 como concluída, conforme confirmação da equipe, com validação em ambiente local integrado, evidências de CI e comprovação da validação a anexar às issues; atualização do acompanhamento dos débitos na Sprint 5. | [Bruno Ferreira](https://github.com/brunnf) |
| 1.13 | 16/11/2026 | Atualização dos débitos da Sprint 4 acompanhados na Sprint 5, conforme informação da equipe: US03, US04 e US08 em andamento; US02 e US12 em andamento. | [Bruno Ferreira](https://github.com/brunnf) |
| 1.14 | 29/11/2026 | Atualização da carga inicial da Sprint 6 com as decisões de importação e saldo registradas em 27/11 e 29/11 (issue #84), sem validação de histórias. | [João Melo](https://github.com/jot4-ge) |
| 1.15 | 29/11/2026 | Alinhamento do relato de validação da Sprint 3 ao registro assíncrono de 16/11/2026, explicitando concordância com a descrição sem execução comprovada e mantendo pendente o item 5 da DoD (#88). | [Leonardo Lopes](https://github.com/LeonardoLopesJr) |
| 1.16 | 30/11/2026 | Eliminação de repetições e atualização de status, motivos de transferência, conclusões posteriores e sequência restante da Sprint 6 (#94). | [Bruno Ferreira](https://github.com/brunnf) |
| 1.17 | 01/12/2026 | Conclusão das Sprints 4 e 5 após quitação dos itens transferidos e rastreabilidade da gravação do feedback final do cliente e da Entrega 4 nas Sprints 3 a 6. | [Bruno Ferreira](https://github.com/brunnf) e [Thiago Gomes](https://github.com/thgomxs) |
