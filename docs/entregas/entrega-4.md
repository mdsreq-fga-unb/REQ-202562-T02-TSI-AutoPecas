<style>
.md-typeset .delivery-page .md-typeset__scrollwrap,
.md-typeset .delivery-page .md-typeset__table {
  display: block;
  width: 100%;
  min-width: 0;
  max-width: 100%;
  margin: 0;
  overflow: visible;
}
.md-typeset .delivery-page table {
  display: table;
  width: 100%;
  min-width: 0;
  max-width: 100%;
  table-layout: fixed;
  margin: 1rem 0;
  font-size: .7rem;
}
.md-typeset .delivery-page table th,
.md-typeset .delivery-page table td {
  padding: .55rem .4rem;
  vertical-align: top;
  white-space: normal;
  overflow-wrap: anywhere;
}
.md-typeset .delivery-page .delivery-corrections th:nth-child(1) { width: 64%; }
.md-typeset .delivery-page .delivery-corrections th:nth-child(2),
.md-typeset .delivery-page .delivery-corrections th:nth-child(3) { width: 18%; }
</style>

<div class="delivery-page" markdown="1">

# Entrega 4

## Vídeo da apresentação

<div class="video-embed">
  <iframe
    src="https://www.youtube.com/embed/UGxxt6aDZ6c"
    title="Vídeo da apresentação da Entrega 4"
    loading="lazy"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
    allowfullscreen>
  </iframe>
</div>

[Assistir à apresentação no YouTube](https://youtu.be/UGxxt6aDZ6c){ .md-button .md-button--primary target="\_blank" rel="noopener" }

## Feedback final do cliente

Gravação da sessão prática com Antônio Marcos, proprietário da TSI Peças, registrada no [Cronograma da Sprint 6](../visao-produto/cronograma-e-entregas.md#sprint-6).

<div class="video-embed">
  <iframe
    src="https://www.youtube.com/embed/qMoZ3QAUBz8"
    title="Feedback final do cliente sobre o MVP da TSI Peças"
    loading="lazy"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
    allowfullscreen>
  </iframe>
</div>

[Assistir ao feedback no YouTube](https://youtu.be/qMoZ3QAUBz8){ .md-button target="\_blank" rel="noopener" }

## Documentação

A entrega final reúne a **Visão do Produto e Projeto atualizada**, as **evidências de execução e validação** e o **MVP publicado**. Os tópicos desta página correspondem aos itens de entrega do _Plano da Unidade 4 – Turma 02_ (pp. 6–8). A apresentação está organizada em dois blocos. O primeiro percorre a documentação no GitHub Pages e o segundo demonstra as funcionalidades do MVP com seus critérios de aceite, em um roteiro de até 20 minutos.

### Visão do Produto e Projeto e escopo

- A visão atual reúne contexto, solução, objetivos, características de produto e estratégias do projeto. [Visão do Produto e Projeto](../visao-produto/index.md) · [Solução e características](../visao-produto/solucao-e-caracteristicas.md)
- O recorte vigente tem **12 histórias**. A US14 saiu do MVP e continua separada da US13, da qual depende. A evolução de 13 para 12 histórias e as condições para a operação da loja estão registradas na documentação. [Priorização](../visao-produto/priorizacao.md) · [Evolução do recorte do MVP](../visao-produto/historico-de-evolucao.md#evolucao-do-recorte-do-mvp)

### Execução do processo de engenharia de software

- **Scrum** · O cronograma registra o objetivo, o planejamento e o resultado de cada sprint com os respectivos PRs e atas. As Sprints 5 e 6 registram a transferência de trabalho e a integração final do MVP. [Estratégia de Scrum](../visao-produto/estrategias-engenharia-de-software.md#scrum) · [Sprint 5](../visao-produto/cronograma-e-entregas.md#sprint-5) · [Sprint 6](../visao-produto/cronograma-e-entregas.md#sprint-6)
- **XP** · Os relatos de desenvolvimento registram ciclos de TDD em cenários específicos. Os PRs e a CI registram integração contínua, revisão e execução de testes do frontend e do backend. [Estratégia de XP](../visao-produto/estrategias-engenharia-de-software.md#xp) · [Relatos do frontend](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/frontend/README.md) · [Relatos do backend](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/backend/README.md) · [Execução da CI](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/actions/runs/46216766844)

### Execução do processo de engenharia de requisitos e representação

- A análise documental e a análise de tarefas identificaram a planilha de origem da carga inicial e as necessidades de cadastro e busca. A avaliação DEEP registrou os resultados da revisão do Backlog. [Resultados das técnicas aplicadas](../visao-produto/engenharia-de-requisitos.md#resultados-das-tecnicas-aplicadas) · [Levantamento de 26/11](../atas/levantamento-dados-loja.md)
- Os cinco fluxos navegáveis do MVP relacionam telas e tarefas a histórias e critérios de aceite. Na avaliação de 30/11, o cliente preferiu aproveitar as linhas válidas de uma planilha com erros. A equipe manteve a rejeição do lote inválido no MVP e registrou a importação parcial como possibilidade de evolução. [Protótipos do MVP](../prototipos/index.md) · [Resultados da avaliação](../prototipos/avaliacao.md#resultados-avaliacao-30-11)

### Rastreabilidade e situação dos requisitos

- A cadeia liga objetivos, características de produto, épicos, RFs e histórias. Os registros também mostram dependências e RNFs aplicáveis. O RNF04 ficou com origem transversal e vínculos com as funcionalidades às quais se aplica. [Rastreabilidade](../visao-produto/rastreabilidade.md) · [Árvore de histórias](../visao-produto/rastreabilidade.md#arvore-de-historias-de-usuario)
- **Requisitos funcionais** · O Backlog reúne 40 histórias com seus RFs de origem. O filtro do MVP mostra as 12 histórias do recorte com andamento, critérios, checklists e evidências. [Backlog](../visao-produto/requisitos-de-software.md) · [Quadro de acompanhamento](https://github.com/orgs/mdsreq-fga-unb/projects/126)
- **Requisitos não funcionais** · Os seis RNFs têm registros no Backlog e evidências de acessibilidade móvel, tolerância a falhas, compatibilidade, desempenho, HTTPS e backup com restauração. O relatório informa as condições dos ensaios e o alcance da verificação. [Registros dos RNFs](../visao-produto/requisitos-de-software.md#registros-dos-requisitos-nao-funcionais) · [Relatório dos ensaios](../visao-produto/verificacao-rnfs.md)

### Verificação, validação, DoR e DoD

- **Verificação e validação** · A equipe revisou critérios, executou testes e conferiu o ciclo integrado. A concordância assíncrona de 16/11 tratou da descrição de seis funções. A sessão prática da Sprint 6 foi gravada e está disponível na seção [Feedback final do cliente](#feedback-final-do-cliente). [Processo de validação](../visao-produto/interacao-equipe-cliente.md#processo-de-validacao) · [Registro de 16/11](../atas/validacao-us-cliente.md) · [Cronograma da Sprint 6](../visao-produto/cronograma-e-entregas.md#sprint-6)
- **DoR** · A definição registra os critérios de prontidão. A US01 documenta o refinamento anterior à implementação e a formalização posterior da checklist na issue. [Definição e aplicação do DoR](../visao-produto/dor-e-dod.md#aplicacao-pratica-do-dor)
- **DoD** · A conclusão considera critérios atendidos, revisão do PR, testes, padrões da equipe e validação com o cliente. A revisão da US05 e da US06 documenta o que cada incremento comprovou. O andamento, a checklist e as evidências por história ficam no Backlog. [Definição do DoD](../visao-produto/dor-e-dod.md#definition-of-done-dod) · [Aplicação na US05 e na US06](../visao-produto/dor-e-dod.md#revisao-evidencias-us05-us06)

### Organização e atualização dos requisitos e publicação do site

A base versionada registra escopo, origem e vínculos aprovados. As issues registram o detalhamento e as evidências, e o GitHub Projects informa o andamento. O workflow coleta essas informações e os PRs vinculados e publica o Backlog no GitHub Pages. A rotina inclui registro da decisão, atualização da fonte e conferência das relações afetadas. [Organização e atualização](../visao-produto/historico-de-evolucao.md#rotina-de-atualizacao) · [Workflow da documentação](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/.github/workflows/docs.yml) · [Site do projeto](../index.md)

### MVP entregue e produto disponível

O MVP está publicado com as **12 histórias integradas na `main`**. O status, os PRs, as checklists e a validação de cada US estão no [Backlog](../visao-produto/requisitos-de-software.md#objetivo-do-incremento). A [carga definitiva e a estabilização](../visao-produto/cronograma-e-entregas.md#sprint-6) fazem parte da implantação da loja.

[Acessar o sistema em produção](https://req-202562-t02-tsi-auto-pecas.vercel.app/){ .md-button .md-button--primary target="\_blank" rel="noopener" }

#### Verificação do ciclo operacional {#verificacao-do-ciclo-operacional}

O teste integrado usa dados fictícios na API e acompanha o mesmo saldo da importação ao cancelamento. Ele confere saldo inicial zero, entrada, venda de múltiplos itens, recusa de venda acima do saldo, ajuste de inventário e reversão das quantidades após cancelar. Consulte também a gravação da sessão prática na seção [Feedback final do cliente](#feedback-final-do-cliente).

- [Teste automatizado do ciclo operacional](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/backend/tests/test_operational_cycle.py)
- [Execução aprovada na CI](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/actions/runs/46216766844)
- [Evidências por critério das US05 e US06](../visao-produto/dor-e-dod.md#revisao-evidencias-us05-us06)
- [Procedimento de carga inicial](../visao-produto/intervencao-social.md#d06)

### Correções da Unidade 3

A tabela relaciona os apontamentos do professor aos artefatos e PRs. Os PRs em revisão estão identificados.

<div class="delivery-corrections" markdown="1">

| Documentação e correção                                                                                                                                                      |                                      Issue                                      |                                                                         PRs e evidências                                                                         |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-----------------------------------------------------------------------------: | :--------------------------------------------------------------------------------------------------------------------------------------------------------------: |
| [Engenharia de software](../visao-produto/estrategias-engenharia-de-software.md). Complemento sobre a aplicação das práticas por história.                                   | [#78](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/78) |                                         [#117](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/117)                                          |
| [Engenharia de requisitos](../visao-produto/engenharia-de-requisitos.md#resultados-das-tecnicas-aplicadas). Resultados das técnicas aplicadas e seus efeitos nos requisitos. | [#79](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/79) |                                          [#99](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/99)                                           |
| [Rastreabilidade](../visao-produto/rastreabilidade.md). Origens, dependências e evolução do recorte do MVP.                                                                  | [#80](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/80) |                                         [#111](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/111)                                          |
| [Backlog](../visao-produto/requisitos-de-software.md). Evidências técnicas e evolução do atendimento de RF05 e RF06.                                                         | [#81](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/81) | [#101](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/101), [#108](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/108) |
| [Verificação dos RNFs](../visao-produto/verificacao-rnfs.md). Ensaios dos seis RNFs e rotina de backup e restauração.                                                        | [#82](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/82) |                                         [#112](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/112)                                          |
| [Acesso e proteção do MVP](../visao-produto/cliente-e-negocio.md). Acesso sem autenticação no recorte atual e proteção HTTPS.                                                | [#83](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/83) |                                         [#102](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/102)                                          |
| [Carga inicial](../atas/levantamento-dados-loja-29-11.md). Decisões sobre arquivo, categorias e registro dos saldos.                                                         | [#84](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/84) |                                         [#109](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/109)                                          |
| [US03](../visao-produto/requisitos-de-software.md#us03) e [US04](../visao-produto/requisitos-de-software.md#us04). Regras de aplicação por veículo e busca.                  | [#85](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/85) |                                         [#100](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/100)                                          |
| [Estoque e vendas](#verificacao-do-ciclo-operacional). Revisão das regras dos fluxos.                                                                                        | [#86](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/86) |                                         [#116](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/116)                                          |
| [Prototipação rápida](../prototipos/avaliacao.md#resultados-avaliacao-30-11). Avaliação dos protótipos e decisões resultantes.                                               | [#87](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/87) |                                         [#113](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/113)                                          |
| [Validação com o cliente](../atas/validacao-us-cliente.md). Alcance da concordância assíncrona de 16/11.                                                                     | [#88](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/88) |                                         [#106](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/106)                                          |
| [Organização e atualização](../visao-produto/historico-de-evolucao.md). Revisão de coerência entre as fontes dos requisitos.                                                 | [#89](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/89) |                                         [#115](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/115)                                          |
| [DoR](../visao-produto/dor-e-dod.md#aplicacao-pratica-do-dor). Aplicação prática na US01 e data da formalização da checklist.                                                | [#90](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/90) |                                         [#107](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/107)                                          |
| [DoD](../visao-produto/dor-e-dod.md#revisao-evidencias-us05-us06). Revisão das evidências de conclusão da US05 e da US06.                                                    | [#91](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/91) |                                         [#108](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/108)                                          |
| [Acompanhamento do Backlog](../visao-produto/requisitos-de-software.md). Registro de entregas parciais por incremento.                                                       | [#92](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/92) |                                         [#118](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/118)                                          |
| [Ciclo operacional](#verificacao-do-ciclo-operacional). Integração do MVP, teste do ciclo completo e condições de carga inicial.                                             | [#93](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/93) |                                         [#110](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/110)                                          |
| [Cronograma](../visao-produto/cronograma-e-entregas.md). Resultados das sprints, evidências e trabalho transferido.                                                          | [#94](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/94) |                                         [#114](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/114)                                          |
| [Site do projeto](../visao-produto/historico-de-evolucao.md#vinculos-e-evidencias). Vínculos de PRs e coleta de evidências para o Backlog.                                   | [#95](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/95) |                                         [#105](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/105)                                          |

</div>

## Versionamento

| Versão |    Data    | Descrição                                                                                                                                                                         | Autor(es/as)                                      |
| :----: | :--------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
|  1.0   | 06/09/2026 | Iniciação do documento                                                                                                                                                            | [Thiago Gomes](https://github.com/thgomxs)        |
|  1.1   | 27/11/2026 | Inclusão da documentação da entrega, da separação entre o que o PR #65 apresentou e o que o PR #77 completou, do inventário dos bloqueios do CA06.5 e das correções da Unidade 3. | [Luiz Henrique](https://github.com/luizhtmoreira) |
|  1.2   | 30/11/2026 | Consolidação das evidências da entrega final, atualização do incremento e inclusão do feedback gravado do cliente.                                                                | [Thiago Gomes](https://github.com/thgomxs)        |

</div>
