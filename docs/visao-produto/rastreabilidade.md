# <span id="11-rastreabilidade-dos-requisitos"></span>Rastreabilidade dos requisitos {#rastreabilidade-dos-requisitos}


Esta página descreve **quais tipos de vínculo** o projeto mantém entre os elementos do escopo e
**onde cada vínculo é consultado**. Os vínculos aprovados são mantidos na base versionada e exibidos nos registros
do [Backlog](requisitos-de-software.md); o detalhamento das histórias é obtido das issues.

## <span id="111-cadeia-de-rastreabilidade"></span>Cadeia de rastreabilidade {#cadeia-de-rastreabilidade}

A hierarquia liga o problema do cliente às declarações dos requisitos. Os RNFs podem ter uma CP de
origem ou ser transversais a várias capacidades. Em ambos os casos, seus vínculos indicam as histórias
a que se aplicam.

```mermaid
flowchart TD
    P["Problema<br/><small>Controle manual em planilhas</small>"] --> OE["Objetivos específicos<br/><small>OE1 a OE6</small>"]
    OE --> CP["Características de produto<br/><small>CP1 a CP9</small>"]
    CP --> EP["Épicos<br/><small>EP01 a EP07</small>"]
    CP --> RF["Requisitos funcionais<br/><small>RF01 a RF40</small>"]
    CP --> RNF["RNFs vinculados a uma CP"]
    TRANS["RNF04<br/><small>Desempenho transversal</small>"] -. condiciona .-> RF
    RNF -. condicionam .-> RF
    RF -. origem .-> US["Histórias de usuário<br/><small>US01 a US40</small>"]
    EP --> US
```

Os registros do Backlog exibem os elos entre esses elementos. O
[RNF04](requisitos-de-software.md#rnf04) tem origem transversal porque o mesmo limite de resposta
se aplica a consultas do catálogo, do estoque e de relatórios. A justificativa e as histórias a que
o requisito se aplica ficam no próprio registro.

## <span id="112-tipos-de-vinculo-mantidos"></span>Tipos de vínculo mantidos {#tipos-de-vinculo-mantidos}

| Vínculo | O que relaciona | Onde é mantido | Como consultar |
| --- | --- | --- | --- |
| **Origem** | Requisito → característica de produto → objetivo específico, ou justificativa de origem transversal | Base versionada | Consultar *Origem* no Backlog. Os vínculos de CP e OE levam à [Solução e características](solucao-e-caracteristicas.md). |
| **Condição** | RNF → requisitos funcionais que ele condiciona | Vínculos RF/RNF na base versionada; condições exibidas no registro | Os dois lados do vínculo aparecem nos [registros dos RNFs](requisitos-de-software.md#registros-dos-requisitos-nao-funcionais) |
| **Dependência funcional** | História → comportamento ou dado necessário para executá-la | Base versionada e observações da issue | Consultar *Dependências funcionais*. Nos vínculos ainda derivados da declaração, o registro indica que é preciso confirmar no refinamento. |
| **Verificação integrada** | Critério de aceitação → histórias necessárias para observar seus efeitos em outros fluxos | Base versionada; critérios e evidências na issue | Consultar *Verificação integrada* e abrir os registros e as evidências vinculadas. |
| **Evidência** | História e critério → revisão, teste, PR, commit ou registro de validação | Issue, PR ou ata | Abrir a seção *Evidências* da história e conferir o alcance de cada registro. |
| **Recorte de entrega** | Requisito → história de usuário → épico | Vínculo RF/US/épico na base; narrativa e parentesco nas issues | Épicos e histórias estão agrupados em [MVP](requisitos-de-software.md#epicos-do-incremento) |
| **Priorização** | Requisito → valor, esforço, Score e quadrante | Notas na base versionada; cálculo exibido na US | Método em [Priorização](priorizacao.md); valores vigentes no [backlog](requisitos-de-software.md#registros-dos-requisitos-funcionais) |
| **Planejamento** | História → sprint de entrega | Recorte e sprint na base; acompanhamento pelas issues e evidências | Distribuição completa em [Cronograma](cronograma-e-entregas.md) |
| **Evolução** | Requisito → decisões que o alteraram | Evolução da base e histórico da issue | Visão por entrega em [Organização e atualização](historico-de-evolucao.md) |

## <span id="113-como-percorrer-uma-relacao"></span>Como percorrer uma relação {#como-percorrer-uma-relacao}

As três consultas mais frequentes, e o caminho de cada uma:

- **"De onde veio este requisito?"** Abra o registro no Backlog e leia *Origem*. A CP leva à
  descrição da característica e o OE ao objetivo atendido. Em um RNF transversal, o registro
  explica a origem e indica onde ele se aplica.
- **"O que quebra se eu mudar este requisito?"** Leia *Dependências funcionais* e
  *Verificação integrada* para saber quais fluxos precisam funcionar e quais precisam ser testados
  de novo. Busque o ID no site para localizar outros registros que o citam.
- **"Este RNF se aplica a quê?"** Abra o registro do RNF e leia *Aplica-se a*, que lista todos os
  requisitos funcionais condicionados por ele.

## Dependências e evidências no MVP {#dependencias-e-evidencias}

Na [US05](requisitos-de-software.md#us05), apenas a edição e a remoção de aplicações por veículo
exigem uma aplicação já associada pela [US03](requisitos-de-software.md#us03). A
[issue da US05](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/31) distingue
a edição cadastral inicial da implementação e dos testes dos critérios CA05.5 e CA05.7 no
[PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77).

A [US06](requisitos-de-software.md#us06) registra os fluxos pelos quais se verifica se a peça
inativa continua visível e se novas operações são bloqueadas. A
[issue da US06](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/32)
identifica as evidências dos bloqueios por incremento. Para US05 e US06, o
[registro de 16/11](../atas/validacao-us-cliente.md) documenta concordância com as
descrições apresentadas. As issues indicam quais critérios ainda precisam de validação operacional.

A [US15](requisitos-de-software.md#us15) valida a venda contra o saldo mantido pelas movimentações
de estoque. A [US16](requisitos-de-software.md#us16) parte da venda registrada e repõe as
quantidades originais. A [US12](requisitos-de-software.md#us12) permite verificar o saldo
resultante de ambas as operações. Os testes e PRs estão nas evidências das issues de
[saldo](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/36),
[venda](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/38) e
[cancelamento](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/39).

## Evolução do recorte do MVP {#evolucao-do-recorte-do-mvp}

A [ata de 05/10](../atas/sprint-3.md#decisoes) registra o recorte inicial de 13 requisitos.
Em [04/11, o cliente dispensou o filtro por período na primeira versão](priorizacao.md#excecoes-ao-corte).
O filtro, [US14](requisitos-de-software.md#us14), depende da consulta de histórico,
[US13](requisitos-de-software.md#us13), que também ficou condicionada.
A consolidação das 12 histórias, com US13 e US14 separadas e sem sprint, foi integrada no
[PR #63](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/63) e consta no
[histórico das decisões de escopo](historico-de-evolucao.md#decisoes-que-alteraram-o-escopo).

## <span id="114-arvore-de-historias-de-usuario"></span>Árvore de histórias de usuário {#arvore-de-historias-de-usuario}

Representação da cadeia entre objetivos específicos, características de produto, épicos,
histórias de usuário e seus requisitos de origem.

[Abrir a árvore diretamente no Miro](https://miro.com/app/board/uXjVENQG9So=/)
· [Consultar a alternativa textual detalhada](#alternativa-textual-da-arvore).

<iframe width="768" height="432" title="Árvore de histórias de usuário: OE, CP, RF e US" src="https://miro.com/app/live-embed/uXjVENQG9So=/?embedMode=view_only_without_ui" frameborder="0" scrolling="no" allow="fullscreen; clipboard-read; clipboard-write" allowfullscreen></iframe>

!!! note "A árvore é uma visão, não a fonte"
    O diagrama reproduz os vínculos registrados no backlog em uma data específica. Quando um
    vínculo muda, a alteração é feita na fonte do vínculo e o diagrama é atualizado a partir
    dela — nunca o contrário.

<details class="diagram-alternative" id="alternativa-textual-da-arvore">
<summary>Ver alternativa textual da árvore</summary>
<div class="diagram-alternative__body">
<p>Vínculos entre objetivos, características, épicos e histórias do MVP.</p>

<!-- RASTREABILIDADE:ARVORE -->

</div>
</details>

## <span id="115-como-a-rastreabilidade-e-mantida"></span>Como a rastreabilidade é mantida {#como-a-rastreabilidade-e-mantida}

Para que os vínculos permaneçam coerentes, a equipe segue a mesma regra em toda alteração de
escopo:

1. **A alteração é feita na fonte do campo**: base versionada para o escopo aprovado e issue para o detalhamento da US.
2. **Os vínculos afetados são conferidos na base e na issue**: origem, RNFs, dependências
   funcionais, verificações integradas, evidências, recorte de entrega e sprint.
3. **O motivo é anotado** na evolução da base ou na issue e no
   [Organização e atualização](historico-de-evolucao.md).
4. **O backlog é regenerado**, e as representações afetadas são conferidas: cronograma e
   diagramas que exibam o vínculo alterado.

A rotina completa, com os cuidados de cada momento do ciclo, está em
[Organização e atualização](historico-de-evolucao.md#rotina-de-atualizacao).

## Versionamento

| Versão | Data | Descrição | Autor(es/as) |
| :----: | :--: | --- | --- |
| 1.0 | 12/10/2026 | Árvore de histórias de usuário relacionando OE, CP, RF e US, originalmente publicada na seção 10.6 do Backlog de produto | [Thiago Gomes](https://github.com/thgomxs) |
| 2.0 | 03/11/2026 | Página dedicada aos **tipos de vínculo e ao acesso à rastreabilidade**. Os vínculos por requisito passaram a ser mantidos nos registros do [Catálogo de requisitos](requisitos-de-software.md) | Equipe |
| 2.1 | 04/11/2026 | Remoção da numeração estrutural e ajuste da hierarquia dos títulos, com links estáveis e preservação das âncoras anteriores. | [Thiago Gomes](https://github.com/thgomxs) |
| 2.2 | 14/11/2026 | Alternativa textual detalhada gerada da base para as 12 US do MVP, acesso direto ao Miro (#47). | [Thiago Gomes](https://github.com/thgomxs) |
| 2.3 | 16/11/2026 | Atualização do quadro do Miro da árvore de histórias de usuário. | [Rodrigo Barbosa](https://github.com/RodrigoCBarbosa) |
| 2.4 | 16/11/2026 | Inclusão do RNF06 na hierarquia de rastreabilidade (#49). | [Rodrigo Barbosa](https://github.com/RodrigoCBarbosa) |
| 2.5 | 16/11/2026 | Substituição do quadro do Miro da árvore de histórias de usuário (OE, CP, RF e US) pelo novo quadro, no link direto e na visualização incorporada. | [Rodrigo Barbosa](https://github.com/RodrigoCBarbosa) |
| 2.6 | 30/11/2026 | Revisão da origem transversal do RNF04, das dependências e evidências por história e da evolução do recorte de 13 para 12 US (#80). | [Thiago Gomes](https://github.com/thgomxs) |
