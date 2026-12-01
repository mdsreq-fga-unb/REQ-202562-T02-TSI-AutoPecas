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
.md-typeset .delivery-page .delivery-stories th:nth-child(1) { width: 15%; }
.md-typeset .delivery-page .delivery-stories th:nth-child(2) { width: 65%; }
.md-typeset .delivery-page .delivery-stories th:nth-child(3) { width: 20%; }
.md-typeset .delivery-page .delivery-blocks th:nth-child(1) { width: 28%; }
.md-typeset .delivery-page .delivery-blocks th:nth-child(2) { width: 52%; }
.md-typeset .delivery-page .delivery-blocks th:nth-child(3) { width: 20%; }
</style>

<div class="delivery-page" markdown="1">

# Entrega 4

## Vídeo da apresentação

_Link do YouTube a adicionar._

## Documentação

A Entrega 4 trata da **correspondência entre o que está registrado e o que o
repositório comprova**. Em vez de acrescentar requisitos, a entrega revisa as
evidências já produzidas: relaciona as práticas do processo de Engenharia de
Requisitos aos resultados que elas geraram, revisa as regras de aplicação por
veículo e de busca nas histórias correspondentes e esclarece a situação de
atendimento dos requisitos funcionais, com as evidências técnicas de cada
incremento e o alcance das validações registradas com o cliente.

- [Processo de ER](../visao-produto/engenharia-de-requisitos.md): técnicas
  declaradas passam a apresentar o resultado obtido, incluindo a análise
  documental, a análise de tarefas e a avaliação DEEP do backlog.
- [Levantamento de dados da loja](../atas/levantamento-dados-loja.md): ata de
  26/11/2026, fonte da análise documental e da análise de tarefas. O registro
  declara que não valida critério de aceitação e não substitui a validação com o
  cliente prevista na [DoD](../visao-produto/dor-e-dod.md#definition-of-done-dod).
- [Backlog](../visao-produto/requisitos-de-software.md): histórico dos registros
  atualizado com as decisões desta unidade, mantendo as 40 US e o recorte de 12
  para o MVP.

### Incremento de software e evidências técnicas

O [PR #65](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/65),
apresentado na [Entrega 3](entrega-3.md), entregou a edição cadastral e a mudança
de status da peça. A conferência de **30/11/2026** reúne a evidência daquele
incremento com a dos PRs posteriores integrados à main.

<div class="delivery-stories" markdown="1">

| US | Evidência técnica | Issue |
| --- | --- | :---: |
| [US05](../visao-produto/requisitos-de-software.md#us05) | O PR #65 entregou a edição cadastral com o código principal preservado. O [PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77) completou a edição e a remoção de aplicações por veículo (CA05.5 e CA05.7). Os testes estão em `backend/tests/test_vehicle_application_updates.py`. | [#31](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/31) |
| [US06](../visao-produto/requisitos-de-software.md#us06) | O PR #65 entregou a ativação e a inativação com preservação dos dados. O PR #77 comprova a visibilidade da peça inativa na busca (CA06.4). Os quatro bloqueios do CA06.5 estão integrados e verificados, conforme a tabela abaixo. | [#32](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/32) |

</div>

<div class="delivery-blocks" markdown="1">

| Operação bloqueada para peça inativa | História verificada | Evidência |
| --- | --- | :---: |
| Entrada de estoque | [US08](../visao-produto/requisitos-de-software.md#us08) | [PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77) |
| Saída manual | [US09](../visao-produto/requisitos-de-software.md#us09) | [PR #98](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/98) |
| Ajuste de inventário | [US10](../visao-produto/requisitos-de-software.md#us10) | [PR #104](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/104) |
| Venda | [US15](../visao-produto/requisitos-de-software.md#us15) | [PR #96](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/96) |

</div>

Na conferência de 30/11, as duas histórias seguiam em revisão. O registro de
validação operacional por critério ainda precisava ser vinculado às issues. A [ata de 16/11](../atas/validacao-us-cliente.md)
registra concordância com as descrições apresentadas. Consulte a
[revisão das evidências de conclusão](../visao-produto/dor-e-dod.md#revisao-evidencias-us05-us06)
para os testes por critério e o alcance da validação.

### Correções da Unidade 3

A tabela relaciona os documentos revisados, as issues do professor e os PRs
correspondentes. A integração segue a ordem dos PRs #99, #100 e #101, depois do
incremento da US09 no PR #98.

<div class="delivery-corrections" markdown="1">

| Documentação e correção | Issue | PRs e evidências |
| --- | :---: | :---: |
| [Processo de ER](../visao-produto/engenharia-de-requisitos.md): seção de resultados das práticas declaradas, com a análise documental e a análise de tarefas derivadas da [ata de 26/11/2026](../atas/levantamento-dados-loja.md) e a avaliação DEEP do backlog; registro da decisão no histórico do RF02. | [#79](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/79) | [#99](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/99) |
| [Backlog](../visao-produto/requisitos-de-software.md): revisão das regras de aplicação por veículo e de busca, com registro no histórico do [RF03](../visao-produto/requisitos-de-software.md#rf03) e do [RF04](../visao-produto/requisitos-de-software.md#rf04). | [#85](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/85) | [#100](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/100) |
| [Backlog](../visao-produto/requisitos-de-software.md): consistência do atendimento dos RFs. No [RF05](../visao-produto/requisitos-de-software.md#rf05), atribuição do atendimento do CA05.5 e do CA05.7 ao PR #77 e aos testes por critério, e não ao PR #65. No [RF06](../visao-produto/requisitos-de-software.md#rf06), inventário inicial do CA06.5, atualizado nesta entrega com a evidência dos quatro bloqueios integrados. | [#81](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/81) | [#101](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/101) |

</div>

## Versionamento

| Versão | Data | Descrição | Autor(es/as) |
| :----: | :--: | --- | --- |
| 1.0 | 06/09/2026 | Iniciação do documento | [Thiago Gomes](https://github.com/thgomxs) |
| 1.1 | 27/11/2026 | Inclusão da documentação da entrega, da separação entre o que o PR #65 apresentou e o que o PR #77 completou, do inventário dos bloqueios do CA06.5 e das correções da Unidade 3. | [Luiz Henrique](https://github.com/luizhtmoreira) |
| 1.2 | 30/11/2026 | Atualização das evidências técnicas da US05 e da US06, do alcance da ata de 16/11 e da coerência com o Backlog (#89). | [Thiago Gomes](https://github.com/thgomxs) |

</div>
