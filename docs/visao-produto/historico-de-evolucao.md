# <span id="12-historico-de-evolucao-dos-requisitos"></span><span id="historico-de-evolucao-dos-requisitos"></span>Organização e atualização dos requisitos {#organizacao-e-atualizacao-dos-requisitos}

O [Backlog](requisitos-de-software.md) reúne os requisitos em uma única lista, organizada por
**épicos e histórias de usuário**. Cada épico informa a CP de origem e cada US mantém o RF
correspondente. O mesmo registro apresenta detalhamento, RNFs, prioridade, recorte de entrega,
checklists e evidências; as páginas de priorização e rastreabilidade explicam como consultar esses dados.

## Fonte de cada informação {#fontes-dos-dados}

Cada informação tem uma fonte de edição. O Backlog combina essas fontes automaticamente:

| Informação | Onde editar | Como aparece no Backlog |
| --- | --- | --- |
| Declaração do RF, origem CP/OE, vínculo RF/US/épico, RNFs, dependências aprovadas, prioridade, recorte e sprint | `tools/docs/data/backlog.json` | Dados aprovados e cálculos de prioridade no registro da US |
| Narrativa, critérios, dependências detalhadas, DoR, DoD e Evidências | Corpo da issue da US | Conteúdo atualizado e checklists somente para consulta |
| Objetivo do épico e vínculo de suas histórias | Issue do épico e sub-issues no GitHub | Objetivo e agrupamento das US; o parentesco é conferido com a base |
| Andamento da US | Campo **Status** do [GitHub Projects](https://github.com/orgs/mdsreq-fga-unb/projects/126) | Situação e origem da informação |
| Responsáveis e estado aberto/fechado da issue | Metadados da issue | Identificação e acompanhamento, sem inferir conclusão |
| PRs, commits e checks da CI | Vínculo em Development ou marcador no corpo do PR | Links e resultados coletados do GitHub |
| Evolução do requisito | Campo `history` da base e histórico da issue | Decisões no registro; edições da issue continuam consultáveis no GitHub |

A base mantém todas as histórias, inclusive as que ainda não têm issue. Narrativas e critérios
não são copiados para o JSON. O arquivo Markdown do Backlog contém o ponto de geração;
o cache em `.cache/docs/backlog/github.json` é descartável e não deve ser editado manualmente.

Se a issue informar vínculos diferentes da base, o registro apresenta a diferença para revisão.
Redações equivalentes de ausência de dependências e referências RF/US equivalentes não geram
uma segunda linha. Alterar o corpo da issue não muda automaticamente o escopo aprovado na base.

## Preenchimento e refinamento das issues {#padrao-das-issues}

1. Use o ID reservado na base e o formulário **História de usuário**. US01 é o ID da história;
   **#27**, por exemplo, é o número da issue usado nas referências de commits e PRs.
2. Preencha narrativa, critérios no formato **Dado / Quando / Então**, RNFs em bullets,
   dependências, checklists de DoR/DoD e **Evidências**. Preserve os títulos e os itens das checklists.
3. Vincule a US ao épico como **sub-issue**. Selecionar o épico no formulário não cria esse parentesco.
4. Discuta dúvidas nos comentários e incorpore as decisões aos critérios. Não há uma seção
   obrigatória de **A refinar** no formato atual. Mudanças relevantes registram motivo, data e origem.
5. Antes do desenvolvimento, confira a [DoR](dor-e-dod.md#definition-of-ready-dor).
   Marque apenas o que foi verificado. O andamento é atualizado no Projects, sem repeti-lo na descrição.
6. Durante a entrega, preencha a [DoD](dor-e-dod.md#definition-of-done-dod) e os links de Evidências.
   Uma ata ou PR pode demonstrar verificações de várias US, desde que identifique quais foram avaliadas.

Os **RNFs aplicáveis são uma relação de vínculos**, sem checklist adicional. Seus critérios
continuam definidos nos registros dos RNFs. Relacioná-los não comprova seu atendimento.

Issues antigas continuam reconhecidas. Ao migrar, use o formulário atual e preserve evidências
já registradas; não é necessário recriar a issue nem marcar retroativamente verificações não realizadas.

## <span id="121-rotina-de-atualizacao"></span>Rotina de atualização {#rotina-de-atualizacao}

<span id="122-propagacao-de-uma-mudanca"></span><span id="propagacao-de-uma-mudanca"></span>

| Passo | Ação e registro |
| --- | --- |
| Registrar a decisão | Anotar na issue ou na ata o que mudou, a data, quem tomou a decisão e o motivo. Identificar os itens afetados e vincular a evidência que sustenta a decisão. |
| Atualizar as fontes | Na mesma revisão, atualizar os campos afetados conforme a [fonte de cada informação](#fontes-dos-dados). Quando a decisão afetar a issue e a base versionada, referenciar a mesma decisão na issue e no PR da base. |
| Conferir o impacto | Usar a [rastreabilidade](rastreabilidade.md) para revisar as histórias, os critérios, os RNFs, as dependências e o recorte afetados. Atualizar o cronograma e os diagramas quando a mudança chegar a eles. |
| Preservar o histórico | Datar a mudança no campo `history` do requisito e registrá-la também nesta página quando mudar o escopo geral. Ao preservar um registro superado, indicar a data, o alcance daquele registro e vincular a decisão que o substituiu. |
| Verificar e publicar | [Atualizar a coleta e gerar o Backlog](#consulta-local). Conferir os registros alterados com a base, as issues e as evidências e revisar os alertas antes de publicar. A publicação ocorre após sucesso do workflow de documentação. |

Por exemplo, se uma regra de importação mudar, atualize o critério correspondente na issue da
US02. Se a mudança também alterar a declaração do RF02, atualize a base no mesmo ciclo de revisão.
Registre em ambos os casos a origem da decisão e confira no Backlog o critério e a declaração
exibidos.

Ao revisar evidências, identifique o incremento, os critérios cobertos e o resultado registrado.
Uma verificação técnica deve indicar o PR ou teste. Uma validação operacional deve indicar
o que o cliente executou e qual resultado foi observado. Registre as pendências na história
correspondente para que seu andamento reflita a situação atual.

## Andamento e conclusão da US {#andamento-e-conclusao}

O **Projects informa o andamento**. A **DoD e as evidências sustentam a conclusão**:

| Condição | Resultado no Backlog |
| --- | --- |
| Status disponível no Projects | Exibe a situação do quadro. |
| US em andamento, revisão ou concluída com DoR incompleta | Mantém a situação e apresenta um alerta de prontidão. |
| Projects em **Done/Concluído**, DoD completa e link HTTPS válido em Evidências | Contabiliza a US como concluída e atualiza o progresso do épico. |
| Projects em **Done/Concluído**, mas falta item da DoD ou link de evidência | Exibe **Conclusão a confirmar**, sem contabilizar a conclusão. |
| Projects sem leitura disponível ou item sem Status | Exibe **Status do Projects indisponível** no formato atual. |

A DoD precisa conter os cinco itens oficiais, sem omissões, duplicações ou itens desmarcados.
A automação verifica o preenchimento e a presença do link; não valida seu conteúdo nem realiza
aceite pelo cliente. Marcar caixas não altera o Projects e não fecha a issue. Fechar a issue ou
integrar um PR, isoladamente, também não conclui a US.

Histórias sem issue continuam visíveis, com o planejamento da base e o detalhamento ainda não
preenchido. Apenas o formato legado usa o campo de situação da descrição e as inferências anteriores
como alternativa ao Projects.

### Entregas parciais de uma história {#entregas-parciais}

A relação 1:1 entre RF e US é mantida mesmo quando os critérios de uma história são entregues em
momentos diferentes. Cada parte é registrada como um **incremento** na seção **Evidências** da
própria issue, sem criar outra US para o mesmo RF. O vínculo com o requisito de origem fica
preservado, e o Backlog exibe os incrementos junto do registro da US.

Cada incremento informa os critérios que cobre, o PR que o integrou e a etapa que alcançou.
As etapas são cumulativas, e cada uma exige uma evidência diferente:

| Etapa do incremento | Evidência que a distingue | O que ainda não comprova |
| --- | --- | --- |
| Implementação parcial | PR aberto ou branch com os critérios cobertos identificados | Que o código está na `main` |
| Integração | PR integrado à `main` | Que os critérios foram verificados |
| Verificação | Testes por critério e checks da CI do PR, citados pelo nome | Revisão por outro integrante ou aceite |
| Validação com o cliente | Ata ou gravação com o que o cliente executou e o resultado observado | Conclusão das demais partes da história |

A história só é **concluída** quando todos os incrementos foram validados, a DoD está completa e
o Projects está em **Done**, conforme a [tabela acima](#andamento-e-conclusao). Enquanto houver
incremento pendente, o Status do Projects reflete a história inteira, e a lista de incrementos
mostra o que falta.

Registro dos incrementos da US05 e da US06 consultado em 30/11/2026, antes do vínculo da gravação:

| História | Incremento | Critérios | Integração | Verificação | Evidência com o cliente na consulta inicial |
| --- | --- | --- | --- | --- | --- |
| [US05](requisitos-de-software.md#us05) | Edição cadastral | CA05.1 a CA05.4 e CA05.6 | [PR #65](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/65), 14/11 | `test_parts.py`, `partEditing.test.jsx` | Concordância com a descrição em 16/11, sem execução |
| US05 | Correção e remoção de aplicações | CA05.5 e CA05.7 | [PR #77](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/77), 24/11 | `test_vehicle_application_updates.py`, `vehicleApplicationEditing.test.jsx` | Sem registro |
| [US06](requisitos-de-software.md#us06) | Inativação e reativação | CA06.1 a CA06.3 | PR #65, 14/11 | `test_parts.py`, `partStatus.test.jsx` | Concordância com a descrição em 16/11, sem execução |
| US06 | Visibilidade da peça inativa | CA06.4 | PRs #65 e #77 | `test_part_search.py`, `partSearch.test.jsx` | Sem registro |
| US06 | Bloqueio de entrada, saída, ajuste e venda | CA06.5 | PRs #77, [#98](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/98), [#104](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/104) e [#96](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/96), de 24/11 a 29/11 | Testes de bloqueio de cada operação | Sem registro |

O [feedback final da Sprint 6](../entregas/entrega-4.md#feedback-final-do-cliente) já está vinculado às issues das duas histórias. O status e as evidências atuais estão no Backlog, nos registros da [US05](requisitos-de-software.md#us05) e da [US06](requisitos-de-software.md#us06). Os testes por incremento estão na [revisão das evidências de conclusão](dor-e-dod.md#revisao-evidencias-us05-us06).
Os demais pontos de acompanhamento do backlog são mantidos em um só lugar e não são repetidos
aqui:

- a situação e as evidências de cada história do MVP, no [Backlog](requisitos-de-software.md#objetivo-do-incremento);
- as dependências entre peças, aplicações, busca, estoque, venda e cancelamento, em
  [Dependências e evidências no MVP](rastreabilidade.md#dependencias-e-evidencias);
- as histórias condicionadas e de evolução futura, em
  [Evolução do recorte do MVP](rastreabilidade.md#evolucao-do-recorte-do-mvp) e no motivo de
  entrega de cada registro do Backlog;
- as estimativas com reestimativa pendente, na [avaliação DEEP](engenharia-de-requisitos.md#resultados-das-tecnicas-aplicadas).
  Novas notas de esforço dependem de decisão da equipe no planejamento da sprint.

## Vínculos de implementação e evidências {#vinculos-e-evidencias}

### Antes do merge

1. Abra a issue da US e, na barra lateral, selecione **Development**.
2. Escolha o repositório e o PR aberto que implementa a história. Clique em **Apply** e confira se o PR aparece na issue.
3. Se o PR implementar várias histórias, faça o vínculo em cada issue antes do merge.

O GitHub pode fechar a issue automaticamente ao integrar o PR à branch padrão.
Confira a [DoD](dor-e-dod.md#definition-of-done-dod) e as evidências antes de marcar
a história como **Done** no Projects. [Guia de vínculos do GitHub](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue#manually-linking-a-pull-request-or-branch-to-an-issue-using-the-issue-sidebar)

### PR já integrado sem vínculo

Se o PR já foi integrado à `main` sem o vínculo em **Development**, edite
a descrição do próprio PR e adicione uma linha por história. Por exemplo, se o
PR implementou a US09, cuja issue é a #34, copie esta linha:

```text
Implementa: US09 (#34)
```

Cole a linha como texto simples na descrição, fora de listas, citações,
comentários HTML e blocos de código. Use o ID da US e o número da issue
correspondente e salve a descrição. Na próxima coleta, o Backlog lista o PR
com **(Implementa)** e coleta seus commits e checks. O marcador registra a
evidência técnica no Backlog. O andamento é mantido no Projects e o cumprimento
da DoD é registrado na issue.

Se houver vínculo em **Development** e linha `Implementa:` para o mesmo PR e US,
o Backlog exibe o PR uma única vez, com prioridade para o vínculo em
**Development**. Ao remover uma das associações, o PR continua visível enquanto
a outra estiver registrada. Menções como `Refs #27`, referências em comentários
e URLs no campo **Evidências** continuam disponíveis para consulta nos registros
de origem. A associação automática usa **Development** ou a linha `Implementa:`.

A CI da aplicação executa testes e verificações técnicas; a automação do Backlog consulta os
resultados. CI aprovada não comprova, sozinha, TDD, todos os RNFs ou validação com o cliente.
Os resultados complementares podem ser registrados no PR e referenciados em Evidências.

## Publicação e acompanhamento automático {#automacao-do-backlog}

O fluxo é **GitHub → coleta e cache → validação → geração → publicação no GitHub Pages**.
O workflow `.github/workflows/docs.yml` usa o código da `main` e executa em alterações de issues,
comentários e PRs, pushes na `main`, conclusão do workflow **Validate application**, execução
manual e reconciliação programada a cada 30 minutos. Mudanças de Projects e de vínculos manuais
podem ser recuperadas nessa reconciliação.

O acesso ao repositório usa `GITHUB_TOKEN`, fornecido pelo GitHub Actions. A leitura do Projects
exige o secret `BACKLOG_PROJECT_TOKEN`, com acesso ao quadro e às issues envolvidas. Se o secret
não estiver configurado, o restante do conteúdo continua disponível e o status é identificado como
indisponível. Se um token for informado e sua consulta ao Projects falhar, a coleta é interrompida
e a última publicação válida permanece disponível.

A coleta é somente leitura: não cria nem edita issues, não marca checklists e não faz commits
na `main`. Os registros são gerados durante o build pelo hook `tools/docs/hooks/backlog.py`,
sem reescrever o Markdown. Uma falha de coleta preserva o cache anterior; uma falha de coleta,
validação ou build interrompe a nova publicação.

## Consulta e verificação local {#consulta-local}

No terminal, configure `GITHUB_TOKEN` para ler o repositório e `BACKLOG_PROJECT_TOKEN` para ler o
Projects. A autenticação do `gh`, sozinha, não define essas variáveis para o script.

```powershell
python tools/docs/scripts/backlog.py sync
python -m mkdocs serve
```

**O servidor local usa a última coleta salva.** Alterar uma issue no GitHub ou recarregar o
navegador não executa `sync`. Depois de sincronizar, reinicie o servidor para carregar os dados.
Sem cache, o Backlog apresenta o inventário da base e identifica os campos remotos não coletados.

Para verificar mudanças no repositório antes do PR:

```powershell
python tools/docs/scripts/backlog.py check
python -m unittest discover -s tools/docs/tests -t tools/docs -v
python -m mkdocs build --strict
python tools/docs/scripts/check_links.py site
```

O comando `check` valida os dados locais; não consulta o GitHub. As verificações de PR são
executadas sem secrets e sem publicar o código da branch em análise.

## <span id="123-decisoes-que-alteraram-o-escopo"></span>Decisões que alteraram o escopo {#decisoes-que-alteraram-o-escopo}

Registro das decisões que mudaram requisitos, características ou o recorte de entrega. Cada linha
indica a data, a decisão, os elementos afetados e a origem da mudança.

| Data | Decisão | Elementos afetados | Origem |
| :--: | --- | --- | --- |
| 09/09/2026 | Revisão dos nomes e das descrições das características de produto. | CP1 a CP9 | Revisão interna da equipe |
| 22/09/2026 | Correção da afirmação sobre custos e inclusão das fontes na pesquisa de mercado. | Solução e características (2.5) | Issue #4 |
| 24/09/2026 | Reescrita dos objetivos específicos e das características no padrão de capacidade, com rastreabilidade explícita. | OE1 a OE5, CP1 a CP9 | Feedback da monitoria |
| 27/09/2026 | Inclusão do OE6 — centralização dos dados, com o sistema como fonte única. | OE6, CP1, CP5 | Feedback da monitoria (issue #4) |
| 30/09/2026 | Atualização geral dos RFs e RNFs para a versão vigente dos requisitos. | RF01 a RF40, RNF01 a RNF05 | Revisão interna da equipe |
| 02/10/2026 | Remoção da característica de vinculação do estoque aos anúncios: a integração com o Mercado Livre saiu do escopo do MVP. Características renumeradas. | CP1 a CP9, RF25 a RF40 | Validação com a monitoria |
| 02/10/2026 | Separação das operações de despesa em registrar, editar e excluir. | [RF28](requisitos-de-software.md#rf28), [RF29](requisitos-de-software.md#rf29), [RF30](requisitos-de-software.md#rf30) | Feedback da monitoria |
| 02/10/2026 | Esclarecimento do demonstrativo financeiro e correção da sobreposição entre os dados fiscais da peça e os da operação fiscal. | [RF31](requisitos-de-software.md#rf31), [RF32](requisitos-de-software.md#rf32), [RF33](requisitos-de-software.md#rf33) | Feedback da monitoria |
| 03/10/2026 | Devolução de peça passou a ser vinculada a uma venda; atualização de estoque no registro de venda simplificada. | [RF11](requisitos-de-software.md#rf11), [RF15](requisitos-de-software.md#rf15) | Feedback da monitoria |
| 05/10/2026 | Definição do método de priorização — VN, ET, MoSCoW e Score — e seleção de 13 requisitos para o MVP, incluindo o RF14, com 5 requisitos condicionados e 22 como evolução futura. | Todos os RFs e [Priorização](priorizacao.md) | Decisão da equipe e confirmação do recorte inicial na [ata da Sprint 3](../atas/sprint-3.md#decisoes) |
| 10/10/2026 | Fragmentação da característica de integridade em duas: segurança/integridade dos dados e acessibilidade/responsividade. | CP7, CP8, RNF01 a RNF05 | Feedback da monitoria |
| 12/10/2026 | Definição dos três épicos e das 13 histórias de usuário do MVP, com os vínculos de CP, RF e RNF. | [EP01](requisitos-de-software.md#ep01), [EP02](requisitos-de-software.md#ep02), [EP03](requisitos-de-software.md#ep03) e as 13 US | Decisão da equipe |
| 13/10/2026 | Realinhamento das características de origem dos RF25 a RF40, com a unificação de compras e análise na CP4. | [RF25](requisitos-de-software.md#rf25) a [RF40](requisitos-de-software.md#rf40) | Revisão de rastreabilidade |
| 03/11/2026 | **Consolidação do escopo em um catálogo integrado.** Cada requisito passou a ter um registro único, reunindo declaração, intenção e valor, origem, condições, priorização, entrega, situação e evolução. As listas paralelas de requisitos mantidas no Backlog de produto foram eliminadas, e as páginas de priorização, MVP e rastreabilidade passaram a consultar o catálogo. | Todos os registros; páginas 8 a 12 na numeração original | Estudo de caso do Capítulo 12 |
| 03/11/2026 | Adoção dos nomes das características definidos na Visão do Produto como versão vigente, corrigindo a divergência com os nomes usados na página de requisitos (CP1 e CP2). | [CP1](solucao-e-caracteristicas.md#cp1), [CP2](solucao-e-caracteristicas.md#cp2) e seus requisitos | Revisão de consistência |
| 03/11/2026 | Registro das dependências entre requisitos, derivadas da leitura das declarações, com marcação explícita de que aguardam validação no refinamento. | Campo *Condições e avaliação* de 35 registros | Revisão de consistência |
| 10/11/2026 | Consolidação de 12 US após a retirada da US14. O cliente dispensou o filtro por período na primeira versão. O filtro depende da US13, que também ficou condicionada. Ambas seguem separadas, sem sprint. | [US13](requisitos-de-software.md#us13), [US14](requisitos-de-software.md#us14) e recorte do MVP | [Decisão do cliente em 04/11](priorizacao.md#excecoes-ao-corte), [evidências da conversa](cliente-e-negocio.md#validacao-do-cliente) e [PR #63](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/63) |
| 12/11/2026 | Correção da fundamentação da área de toque do RNF01 (44×44 px como decisão adicional baseada no critério AAA) e delimitação do RNF02 por resultado: confirmação, pendência, reenvio e rejeição, sem impor o mecanismo no critério de aceitação. | [RNF01](requisitos-de-software.md#rnf01-responsividade-da-interface-em-dispositivos-moveis), [RNF02](requisitos-de-software.md#rnf02-tolerancia-a-falhas-de-conexao), [D04](intervencao-social.md#d04) | Feedback do professor (issue #49) |
| 14/11/2026 | <span id="evolucao-do-recorte-do-mvp"></span> Integração do recorte consolidado em 10/11. A [Ata da Sprint 3](../atas/sprint-3.md) preserva a lista inicial de 13, e a [decisão do cliente de 04/11](cliente-e-negocio.md#validacao-do-cliente) retirou o histórico por período da primeira versão. O MVP passou a 12 US. US13 e US14 permanecem separadas, condicionadas e sem sprint; US14 depende de US13. Entrada de peças deixa de exigir fornecedor e de depender de US07. | [US08](requisitos-de-software.md#us08), [US13](requisitos-de-software.md#us13), [US14](requisitos-de-software.md#us14), EP02 e recorte do MVP | [PR #63](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/63), alterações registradas na base em 10/11/2026 |
| 14/11/2026 | US02: VN corrigido de 4 para 2, Score 3 e Q3, mantida no MVP por exceção documentada como Must Have. US16: Should Have alterado para Must Have, com Score 5. Fórmula e notas de esforço preservadas. | [US02](requisitos-de-software.md#us02), [US16](requisitos-de-software.md#us16) e priorização | [PR #63](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/63), com referências às atas nos registros das US |
| 14/11/2026 | Consolidação das regras de códigos principais/equivalentes únicos, importação sem sobrescrita, busca por equivalentes, campos editáveis explícitos, código principal imutável e edição fiscal reservada à US33. Peças inativas permanecem visíveis e impedem novas movimentações e vendas. | [US01](requisitos-de-software.md#us01), [US02](requisitos-de-software.md#us02), [US04](requisitos-de-software.md#us04), [US05](requisitos-de-software.md#us05), [US06](requisitos-de-software.md#us06), US33 | [PR #63](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/63) |
| 14/11/2026 | Consolidação das regras de entrada sem fornecedor, bloqueio de saídas e vendas acima do saldo, ajuste sem saldo negativo e identificação dos canais e do preço unitário na venda. Dados obrigatórios/opcionais do fornecedor explicitados; recebimento descrito sem impor um componente de interface. | [US07](requisitos-de-software.md#us07), [US08](requisitos-de-software.md#us08), [US09](requisitos-de-software.md#us09), [US10](requisitos-de-software.md#us10), [US15](requisitos-de-software.md#us15), [US18](requisitos-de-software.md#us18) | [PR #63](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/63) |
| 14/11/2026 | Retirada das restrições por perfil das declarações do MVP, mantendo a solução de acesso como pendência. Revisão de esforço de US01/US04 sinalizada sem atribuir novas estimativas; justificativas de entrega e dependências passam a ser apresentadas por US no catálogo. | Declarações do MVP, [US01](requisitos-de-software.md#us01), [US04](requisitos-de-software.md#us04) e apresentação do catálogo | [PR #63](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/pull/63); detalhamento remoto permanece nas issues |
| 14/11/2026 | Correção da descrição de RF14 na ata de 05/10: de associação a anúncios do Mercado Livre para filtro do histórico por período. | [US14 / RF14](requisitos-de-software.md#rf14) | [Ata da Sprint 3](../atas/sprint-3.md), [issue #47](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/47) |
| 16/11/2026 | Criação do RNF06, com backup diário criptografado no GitHub Actions, retenção de 30 dias, RPO de 24 horas e RTO de 8 horas, compatível com o plano gratuito do Supabase no lugar do PITR. | [RNF06](requisitos-de-software.md#rnf06-backup-e-recuperacao-de-dados), [D01](intervencao-social.md#d01) | Feedback do professor (issue #49) |
| 16/11/2026 | Registro da validação com o cliente, em 04/11, das regras de acesso sem login, bloqueio de saída e venda acima do saldo, entrada sem fornecedor, histórico por período, ajuste sem saldo negativo e peças com mais de um código, o que resolve a pendência da solução de acesso registrada em 14/11. | [Priorização](priorizacao.md), [Cliente e negócio](cliente-e-negocio.md) | [Issue #53](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/53) |
| 27/11/2026 | Registro da decisão de manter o MVP sem autenticação, com uso na loja por um operador e endereço não divulgado. O cliente foi informado do risco de acesso e respondeu "Sem senha por enquanto."; a equipe verifica uma restrição simples antes do deploy em produção. | [RNF05](requisitos-de-software.md#rnf05-seguranca-de-dados), [Cliente e negócio](cliente-e-negocio.md#acesso-ao-mvp) | [Complemento do levantamento (27/11)](../atas/levantamento-dados-loja-27-11.md), issue #83 |
| 29/11/2026 | Registro das decisões de importação e carga inicial: colunas da primeira carga (código do fabricante, nome e categoria), lote com erro rejeitado por inteiro com arquivo preparado pela equipe, categoria pelos 10 grupos do catálogo Volkswagen indicado pelo proprietário, códigos equivalentes fora da primeira carga e procedimento inicial de saldo (peças ligadas ao código e ajuste nas demais). São respostas do proprietário às propostas da equipe e não validam histórias. | [US02](requisitos-de-software.md#us02), [Cronograma](cronograma-e-entregas.md), [D06](intervencao-social.md#d06) | [Levantamento de 27/11](../atas/levantamento-dados-loja-27-11-importacao-categorias.md), [complemento de 29/11](../atas/levantamento-dados-loja-29-11.md), issue #84 |
| 29/11/2026 | Criação da página do ciclo operacional do MVP, com a situação das 12 histórias, o roteiro de verificação do ciclo (cadastro, entrada, venda, saldo, bloqueio e cancelamento), a condição da carga inicial e a reconciliação entre o recorte de 13 e o de 12 requisitos, sem alterar o registro de 05/10. | [Verificação do ciclo operacional](../entregas/entrega-4.md#verificacao-do-ciclo-operacional), [US14](requisitos-de-software.md#us14) | [Issue #93](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/93) |

## <span id="125-referencia-de-cada-entrega"></span>Referência de cada entrega {#referencia-de-cada-entrega}

A tabela resume o escopo apresentado em cada unidade. As páginas de cada entrega reúnem o vídeo,
os artefatos e as correções correspondentes; os registros anteriores preservam o contexto de sua época.

| Entrega | Período | Escopo registrado |
| --- | --- | --- |
| [Entrega 1](../entregas/entrega-1.md) | Unidade 1 | Visão do produto e do projeto: contexto do cliente, problema, objetivos, características do produto, intervenção social, estratégia de desenvolvimento e planejamento inicial. |
| [Entrega 2](../entregas/entrega-2.md) | Unidade 2 | Declaração dos requisitos funcionais e não funcionais, DoR/DoD, priorização e definição inicial do MVP com 13 histórias de usuário, além das correções da Unidade 1. |
| [Entrega 3](../entregas/entrega-3.md) | Unidade 3 | Representação dos requisitos por protótipos; verificação e validação; organização do backlog e atualização automatizada; revisão do MVP para 12 US; incremento das US01, US05 e US06 e correções da Unidade 2. |
| [Entrega 4](../entregas/entrega-4.md) | Unidade 4 | Demonstração do MVP publicado, evidências de execução, validação com o cliente, conferência dos RNFs e correções da Unidade 3. |

## Versionamento

| Versão | Data | Descrição | Autor(es/as) |
| :----: | :--: | --- | --- |
| 1.0 | 03/11/2026 | Criação da página, reunindo a rotina de atualização, a propagação de mudanças, o histórico de decisões de escopo e as pendências em aberto | Equipe |
| 1.1 | 04/11/2026 | Remoção da numeração estrutural e ajuste da hierarquia dos títulos, com links estáveis e preservação das âncoras anteriores. | [Thiago Gomes](https://github.com/thgomxs) |
| 2.0 | 05/11/2026 | Explicitação das fontes por campo, formulários, geração do catálogo, rastreabilidade e critérios da automação, preservando a memória das decisões. | [Thiago Gomes](https://github.com/thgomxs) |
| 2.1 | 07/11/2026 | Reorganização das fontes de apoio em `tools/docs/`, com atualização dos caminhos de manutenção, testes e automação. | [Thiago Gomes](https://github.com/thgomxs) |
| 2.2 | 15/11/2026 | Novo formato de US com DoR/DoD e Evidências, status pelo Projects, transição das issues legadas e coleta dos checks dos PRs. | [Thiago Gomes](https://github.com/thgomxs) |
| 2.3 | 15/11/2026 | Revisão do fluxo de organização e atualização, adoção do nome Backlog e remoção da seção de pendências gerais de escopo. | [Thiago Gomes](https://github.com/thgomxs) |
| 2.4 | 15/11/2026 | Registro das decisões de 14/11 e de suas relações com o MVP e a rastreabilidade. | [Thiago Gomes](https://github.com/thgomxs) |
| 2.5 | 12/11/2026 | Registro das correções do RNF01 e do RNF02 e de sua origem na issue #49. | Equipe |
| 2.6 | 16/11/2026 | Registro da validação de 04/11 com o cliente, que resolve a pendência da solução de acesso (issue #53). | [João Melo](https://github.com/jot4-ge) |
| 2.7 | 16/11/2026 | Revisão do resumo do escopo de cada entrega, destacando os temas da Unidade 3 e preservando o recorte histórico da Unidade 2. | [Thiago Gomes](https://github.com/thgomxs) |
| 2.8 | 27/11/2026 | Registro da decisão de acesso ao MVP sem autenticação (issue #83). | [João Melo](https://github.com/jot4-ge) |
| 2.9 | 29/11/2026 | Registro das decisões de importação e carga inicial da issue #84, com as respostas do proprietário e seus limites. | [João Melo](https://github.com/jot4-ge) |
| 2.10 | 28/11/2026 | Registro do marcador `Implementa:` para recuperar evidências de PRs integrados no Backlog (#95). | [Thiago Gomes](https://github.com/thgomxs) |
| 2.11 | 28/11/2026 | Orientação para vincular PRs antes do merge e registrar retroativamente os PRs já integrados. | [Thiago Gomes](https://github.com/thgomxs) |
| 2.12 | 29/11/2026 | Registro da página do ciclo operacional do MVP e da reconciliação entre 13 e 12 requisitos (issue #93). | [João Melo](https://github.com/jot4-ge) |
| 2.13 | 30/11/2026 | Registro de entregas parciais por incremento, mantendo a relação 1:1 entre RF e US, com as etapas de implementação, integração, verificação e validação e a situação dos incrementos da US05 e da US06 (issue #92). | [Rodrigo Barbosa](https://github.com/RodrigoCBarbosa) |
| 2.14 | 01/12/2026 | Atualização das referências ao Backlog e à gravação da validação prática e registro do escopo da Entrega 4. | Equipe |
