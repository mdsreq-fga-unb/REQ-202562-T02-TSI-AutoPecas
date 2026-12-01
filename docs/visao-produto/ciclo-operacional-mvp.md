---
icon: material/sync
---

# Ciclo operacional do MVP {#ciclo-operacional-do-mvp}

O MVP existe para que o proprietário substitua parte do controle em planilhas por um ciclo único: **cadastrar peças, registrar entradas, vender e consultar o saldo resultante**. Entregar cadastro e saldo isoladamente não prova isso. Esta página reúne o que já foi verificado sobre o ciclo completo, o que ainda depende do cliente e o que precisa ser preparado antes de a loja operar no sistema.

## Situação das 12 histórias {#situacao-das-12-historias}

A coluna *No código* indica o que está integrado à branch principal, com o PR de origem, e foi conferida pelos testes automatizados do backend. A coluna *Validação do cliente* só registra o que há em ata.

| História | Papel no ciclo | No código | Validação do cliente |
| --- | --- | --- | --- |
| [US01](requisitos-de-software.md#us01) Cadastrar peça | Cadastro | Integrada ([PR #65](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/65)) | Validada em 16/11 |
| [US02](requisitos-de-software.md#us02) Importar peças via planilha | Cadastro em lote e carga inicial | Integrada ([PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77)) | Não validada; há apenas respostas sobre regras e dados |
| [US03](requisitos-de-software.md#us03) Associar veículo à peça | Cadastro | Integrada ([PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77)) | Validada em 16/11 |
| [US04](requisitos-de-software.md#us04) Buscar peça | Consulta | Integrada ([PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77)) | Validada em 16/11 |
| [US05](requisitos-de-software.md#us05) Editar peça | Cadastro | Integrada ([PR #65](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/65)) | Validada em 16/11 |
| [US06](requisitos-de-software.md#us06) Alterar status da peça | Cadastro | Integrada ([PR #65](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/65)) | Validada em 16/11 |
| [US08](requisitos-de-software.md#us08) Registrar entrada de peças | Estoque | Integrada ([PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77)) | Validada em 16/11 |
| [US09](requisitos-de-software.md#us09) Registrar saída manual | Estoque | Integrada ([PR #98](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/98)) | Sem validação registrada |
| [US10](requisitos-de-software.md#us10) Registrar ajuste de inventário | Estoque | Integrada ([PR #104](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/104)) | Sem validação registrada |
| [US12](requisitos-de-software.md#us12) Consultar saldo de peça | Consulta | Integrada ([PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77)) | Sem validação registrada |
| [US15](requisitos-de-software.md#us15) Registrar venda | Venda | Integrada ([PR #96](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/96)) | Sem validação registrada |
| [US16](requisitos-de-software.md#us16) Cancelar venda | Venda | Integrada ([PR #103](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/103)) | Sem validação registrada |

A [validação de 16/11](../atas/validacao-us-cliente.md) cobre as seis funções então enviadas ao cliente (US01, US03, US04, US05, US06 e US08), e a própria ata registra que elas representam apenas a primeira parte do sistema. Seis histórias do MVP ainda não passaram por uso ou conferência do cliente. "Integrada" não significa "aceita": a aceitação depende do uso pelo proprietário.

## O que o ciclo precisa demonstrar {#o-que-o-ciclo-precisa-demonstrar}

O teste `backend/tests/test_operational_cycle.py` executa o ciclo completo sobre a API, com dados fictícios, em um único cenário. Ele prova que as histórias funcionam em conjunto; não substitui o uso pelo proprietário.

| Verificação | Histórias | Cenário automatizado | Uso pelo proprietário |
| --- | --- | --- | --- |
| Situação das histórias do MVP | As 12 | Tabela acima | Não se aplica |
| Peça cadastrada ou importada | US01, US02 | Passo 1: importação de três peças por planilha, com saldo inicial zero | Pendente |
| Entrada inicial e atualização do saldo | US08, US12 | Passo 2: entradas de 10 e 4 unidades e consulta do saldo | Pendente |
| Venda e baixa correspondente | US15 | Passo 3: venda de duas peças e baixa de cada saldo | Pendente |
| Consulta do saldo resultante | US12 | Passos 2, 3 e 6: saldo consultado após cada movimentação | Pendente |
| Venda acima do saldo | US15, US10 | Passos 4 e 5: lote recusado por inteiro; peça sem saldo só vende após o ajuste | Pendente |
| Cancelamento e reversão das quantidades | US16 | Passo 6: quantidades devolvidas e segundo cancelamento recusado | Pendente |
| Conferência com amostra de dados da loja | US02, US08, US10 | Não coberta: o cenário usa dados fictícios | Pendente |

Para repetir a verificação, rode na pasta `backend`:

```
python -m pytest tests/test_operational_cycle.py
```

### Roteiro para a demonstração com o proprietário {#roteiro-da-demonstracao}

A demonstração segue a mesma sequência, agora com peças reais da loja e o proprietário operando o sistema:

1. Importar uma amostra pequena de peças reais pela planilha, ou cadastrar uma peça pelo formulário.
2. Registrar a entrada inicial de cada peça e conferir o saldo exibido com a contagem na prateleira.
3. Registrar uma venda de duas peças e conferir a baixa em cada saldo.
4. Tentar vender mais do que o saldo e verificar que o sistema recusa e nada muda.
5. Ajustar o saldo de uma peça sem entrada e vender uma unidade dela.
6. Cancelar a venda do passo 3 e conferir que as quantidades voltaram.
7. Registrar em ata o que o proprietário conseguiu fazer sozinho, o que precisou de ajuda e o que ele disse sobre cada passo.

Sem esse registro, o ciclo fica demonstrado só pela equipe, e nenhuma das seis histórias ainda sem validação pode ser tratada como aceita.

## Preparação e carga inicial como condição dos benefícios {#carga-inicial-como-condicao}

Os benefícios do MVP pressupõem um catálogo povoado e saldos corretos, e o sistema não cria esses dados sozinho. A [condição já registrada](solucao-e-caracteristicas.md#condicao-para-alcancar-os-beneficios-do-mvp) continua valendo: cerca de 80% do estoque físico antigo não está catalogado ([R05](intervencao-social.md#r05)). O que isso exige antes da operação real, segundo o [procedimento da D06](intervencao-social.md#d06):

- **Arquivo de carga.** A equipe prepara o arquivo `.xlsx` com código do fabricante, nome e categoria, e o proprietário confere a lista. Um erro rejeita o lote inteiro (decisões de 27/11, issue #84).
- **Saldo inicial.** Entra pela entrada (US08) nas peças que podem ser ligadas a um código e pelo ajuste de inventário (US10) nas demais, na primeira movimentação de cada uma (proposta aceita em 29/11, issue #84).
- **Peças sem saldo registrado.** Elas não vendem até o ajuste, porque a venda acima do saldo é bloqueada. O passo 5 do cenário acima verifica esse comportamento. Na prática, o proprietário terá de informar a quantidade da prateleira no primeiro uso de cada peça.
- **Digitação dupla.** Quase todas as vendas ocorrem no Mercado Livre, que já baixa o estoque. O proprietário aceitou lançar também no sistema, o que significa registrar duas vezes enquanto não houver integração ([levantamento de 26/11](../atas/levantamento-dados-loja.md)).
- **Trabalho manual que permanece.** A ligação dos anúncios do Mercado Livre com saldo aos códigos das peças segue pendente, a ser completada com o proprietário. Esse trabalho, a conferência física e a digitação dupla são condições para que o sistema substitua a planilha, e não resultados do MVP em si.

## Do recorte de 13 para 12 requisitos {#recorte-de-13-para-12}

O recorte anterior e o vigente convivem na documentação. O registro histórico não foi apagado.

| Registro | O que diz |
| --- | --- |
| [Ata da Sprint 3](../atas/sprint-3.md), 05/10/2026 | Confirma o MVP com 13 requisitos: RF01 a RF06, RF08, RF09, RF10, RF12, RF14, RF15 e RF16. O texto da ata é preservado. |
| [Cliente e negócio](cliente-e-negocio.md#validacao-do-cliente), 04/11/2026 | O cliente respondeu "Não faz" para o histórico por período na primeira versão, o que tirou o RF14 do MVP, e o RF14 depende do RF13, também condicionado ([priorização](priorizacao.md#decisoes-gerais-da-priorizacao)). |
| [Histórico de evolução](historico-de-evolucao.md), 10/11 e 14/11/2026 | A equipe consolidou o MVP com 12 US ([PR #63](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/63)); US13 e US14 ficam separadas, condicionadas e sem sprint. |
| Recorte vigente | US01 a US06, US08, US09, US10, US12, US15 e US16. |

A diferença entre as duas listas é só o RF14. A decisão de retirá-lo foi do cliente, em 04/11. A lista reduzida de 12 histórias, como conjunto, não foi apresentada de novo ao cliente para confirmação; o que está validado é a regra que a originou.

## Versionamento {#versionamento}

| Versão | Data | Descrição | Autor(es/as) |
| :----: | :--: | --- | --- |
| 1.0 | 29/11/2026 | Criação da página, com a situação das 12 histórias, o cenário do ciclo operacional, a condição da carga inicial e a reconciliação entre 13 e 12 requisitos (issue #93). | [João Melo](https://github.com/jot4-ge) |
