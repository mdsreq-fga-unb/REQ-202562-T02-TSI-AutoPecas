# Guia e resultados da avaliação dos protótipos

[← Todos os grupos](index.md)

Esta página reúne o roteiro de condução e o **registro da avaliação realizada com o proprietário em 30/11/2026** sobre os cinco grupos de prototipação rápida do MVP.

---

## Aplicação e resultados com o proprietário (30/11/2026) {#resultados-avaliacao-30-11}

- **Data e formato:** `30/11/2026` (`10h55` às `18h55`), avaliação assíncrona via WhatsApp ([processo de comunicação](../visao-produto/interacao-equipe-cliente.md#comunicacao)).
- **Participantes:** Antônio Marcos (proprietário) e Bruno Ferreira (equipe).
- **Material enviado:** [vídeo demonstrativo de 5 minutos (YouTube)](https://youtu.be/GW2wKjHsDrE) percorrendo os 5 grupos + link aberto para exploração direta do [protótipo navegável](interface/index.html).

!!! note "Alcance metodológico desta avaliação"
    O protótipo utiliza dados fictícios em memória para validar sequência de telas, campos e mensagens. Esta atividade **não substitui a validação com dados reais no sistema publicado** exigida pelo item 5 da [Definição de Pronto (DoD)](../visao-produto/dor-e-dod.md#definition-of-done-dod).

### 1. Protótipos apresentados e modo de participação

| Grupo apresentado | Histórias cobertas | Cenários demonstrados no vídeo e disponíveis no link | Modo de avaliação do proprietário |
| --- | --- | --- | --- |
| **[1. Cadastro e manutenção](01-cadastro.md)** | [US01](../visao-produto/requisitos-de-software.md#us01), [US03](../visao-produto/requisitos-de-software.md#us03), [US05](../visao-produto/requisitos-de-software.md#us05), [US06](../visao-produto/requisitos-de-software.md#us06) | Cadastro obrigatório/opcional, associação de veículo, edição com código somente leitura e alternância ativo/inativo | Assistiu ao vídeo e navegou pelo link interativo (`"1. Verifiquei o youtube e a simulação pelo link."`), sem observação síncrona por tarefa |
| **[2. Importação de peças](02-importacao.md)** | [US02](../visao-produto/requisitos-de-software.md#us02) | Planilha `.xlsx` válida, recusa de `.csv` e conferência de linhas com código existente ou campo ausente | Idem, com respostas específicas sobre política de erro e dados de localização da linha |
| **[3. Busca e disponibilidade](03-busca.md)** | [US04](../visao-produto/requisitos-de-software.md#us04), [US12](../visao-produto/requisitos-de-software.md#us12) | Busca por código/nome/aplicação, consulta de saldo zero/disponível e reflexo pós-movimentação | Demonstrado no vídeo e acessível no link, sem dúvidas ou objeções registradas |
| **[4. Movimentação de estoque](04-estoque.md)** | [US08](../visao-produto/requisitos-de-software.md#us08), [US09](../visao-produto/requisitos-de-software.md#us09), [US10](../visao-produto/requisitos-de-software.md#us10) | Entrada sem fornecedor, saída manual por motivo e ajuste de inventário por diferença (`+`/`−`) | Idem, com confirmação explícita sobre a distinção entre saída manual e ajuste |
| **[5. Vendas e cancelamento](05-vendas.md)** | [US15](../visao-produto/requisitos-de-software.md#us15), [US16](../visao-produto/requisitos-de-software.md#us16) | Composição de venda com baixa de saldo e diálogo de confirmação do cancelamento com estorno | Idem, avaliado no fechamento geral do percurso |

### 2. Perguntas enviadas (`10h55`) e respostas do proprietário (`18h54`–`18h55`)

| # | Tema avaliado | Pergunta enviada pela equipe | Resposta do proprietário |
| :-: | --- | --- | --- |
| 1 | Modo de uso | Você avaliou assistindo ao vídeo ou chegou a clicar e testar pelo link também? | `"1. Verifiquei o youtube e a simulação pelo link."` (`18h54`) |
| 2 | Política de lote com erro ([US02](../visao-produto/requisitos-de-software.md#us02)) | Na importação da planilha, quando o arquivo tiver linhas duplicadas ou não preenchidas corretamente, o que você prefere que o sistema faça: invalidar a planilha inteira até corrigir tudo, ou aceitar e cadastrar somente as linhas corretas (mostrando à parte as que deram erro)? | `"2. Aceitar e cadastrar as linhas corretas."` (`18h55`) |
| 3 | Conferência de erros ([US02](../visao-produto/requisitos-de-software.md#us02)) | Nessa tela de conferência da planilha, mostrar o número da linha, o código, o nome e o motivo do problema já basta para você localizar e corrigir, ou sente falta de mais alguma informação? | `"3. Sim, já basta para localizar."` (`18h55`) |
| 4 | Saída manual vs. ajuste ([US09](../visao-produto/requisitos-de-software.md#us09), [US10](../visao-produto/requisitos-de-software.md#us10)) | Na tela de estoque, ficou clara a diferença entre usar "Saída manual" e "Ajuste de inventário" (informando a diferença `+` ou `−` em relação ao saldo atual), ou algum nome/campo pode gerar confusão na correria? | `"4. Sim, ficou."` (`18h55`) |
| 5 | Fluxos gerais (Grupos 1 e 5) | Olhando as telas de cadastro/veículo, peça inativa, venda e confirmação de cancelamento, você sentiu falta de alguma informação ou mudaria alguma coisa no caminho das telas? | `"5. No momento é suficiente."` (`18h55`) |

### 3. Dificuldades, decisões e impacto nos requisitos e critérios

- **Dificuldades e sugestões:** nenhuma dificuldade de navegação, nomenclatura ambígua ou ausência de campo foi apontada nos fluxos apresentados (`"No momento é suficiente"`).
- **Decisões confirmadas (sem alteração de critérios vigentes):**
  - **Conferência da planilha (`US02`):** validado que exibir **número da linha, código, nome e motivo** basta para localizar e corrigir inconsistências.
  - **Operações de estoque (`US09` e `US10`):** validada a distinção visual e conceitual entre **Saída manual** e **Ajuste de inventário por diferença (`+`/`−`)**, mantendo `CA09.1`–`CA09.3` e `CA10.1`–`CA10.2` sem alterações.
  - **Cadastro, inativação e vendas (`US01`, `US03`, `US05`, `US06`, `US15`, `US16`):** confirmada a sequência proposta, sem alteração de critérios de aceitação.
- **Divergência identificada na `US02` (`CA02.3` e `CA02.6`) — encaminhamento:**
  - Diante das duas alternativas sem indução, o proprietário preferiu **importar as linhas válidas e separar as linhas com erro**, o que difere da regra implementada no MVP (`CA02.3` e `CA02.6`, que rejeitam o lote inteiro quando há erro — regra com a qual ele havia concordado em `27/11` para a primeira carga higienizada pela equipe).
  - **Decisão de escopo:** os critérios `CA02.3` e `CA02.6` **não foram alterados nesta entrega**; na carga inicial da Sprint 6 a planilha das peças já entra pré-higienizada pela equipe, e a **importação parcial com relatório de rejeitadas fica registrada para deliberação de evolução da [US02 / #28](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/28)**.

### <span id="4-o-que-ainda-precisa-ser-avaliado"></span>4. Validação prática no sistema publicado {#validacao-pratica-no-sistema}

A avaliação assíncrona do protótipo registrou a percepção do proprietário sobre as telas. A sessão prática no sistema publicado ocorreu na [Sprint 6](../visao-produto/cronograma-e-entregas.md#sprint-6). O [feedback final gravado](../entregas/entrega-4.md#feedback-final-do-cliente) está vinculado às 12 issues do MVP como evidência do item de validação com o cliente da DoD.

### 5. Evidências (WhatsApp — 30/11/2026) {#evidencias-avaliacao-30-11}

![Envio do vídeo de 5 minutos e do link do protótipo navegável ao cliente às 10h55](avaliacao-cliente-30-11-01.jpg)

*Figura 1: Envio do vídeo demonstrativo (`youtu.be/GW2wKjHsDrE`) e do link do protótipo navegável às 10h55 de 30/11/2026.*

![Perguntas 1 a 4 enviadas ao proprietário às 10h55](avaliacao-cliente-30-11-02.jpg)

*Figura 2: Perguntas abertas 1 a 4 sobre modo de uso, política de erro na planilha, campos de conferência e estoque.*

![Perguntas 4 e 5 e respostas de Antônio Marcos às 18h54 e 18h55](avaliacao-cliente-30-11-03.jpg)

*Figura 3: Pergunta 5 e respostas de Antônio Marcos às 18h54–18h55 confirmando visualização do vídeo e uso da simulação pelo link.*

---

## Roteiro de referência para novas sessões {#roteiro-referencia}

### Condução e percurso integrado

1. Explique que as telas usam dados fictícios em memória; reinicie a demonstração e proponha a tarefa sem ensinar o caminho.
2. Observe localização de campos, leitura das mensagens e dúvidas antes de registrar decisões na issue ou ata.

| Etapa | Ação | Resultado esperado no exemplo |
| --- | --- | --- |
| 1. Busca | Localizar `Filtro de óleo / FLT-100`. | Saldo inicial de 10 unidades. |
| 2. Estoque | Registrar entrada de 3 unidades. | Saldo de 13 unidades. |
| 3. Vendas | Registrar venda de 2 unidades. | Saldo de 11 unidades. |
| 4. Cancelamento | Cancelar a venda registrada. | Saldo de 13 unidades. |

### Registro sugerido para a issue ou ata {#registro-sugerido-para-a-issue-ou-ata}

| Campo | O que registrar na sessão |
| --- | --- |
| Identificação | Data, participantes, versão do protótipo, grupo e US. |
| Tarefa | Cenário proposto e dados utilizados. |
| Observação | Caminho percorrido, hesitações, erros e ajuda necessária. |
| Decisão | Feedback do proprietário e justificativa, sem presumir aprovação. |
| Encaminhamento | Ajuste, responsável, questão em aberto e link da evidência. |

## Referências

- [Engenharia de requisitos](../visao-produto/engenharia-de-requisitos.md).
- [Processo de validação](../visao-produto/interacao-equipe-cliente.md#processo-de-validacao).

## Versionamento

| Versão | Data | Descrição | Autor(es/as) |
| :----: | :--: | --- | --- |
| 1.0 | 10/11/2026 | Criação do guia de condução e modelo de registro da avaliação dos protótipos. | [Bruno Ferreira](https://github.com/brunnf) |
| 1.1 | 30/11/2026 | Registro da avaliação assíncrona dos protótipos com o proprietário, respostas, impacto na US02 e prints (#87). | [Bruno Ferreira](https://github.com/brunnf) |
| 1.2 | 30/11/2026 | Alinhamento do registro da sessão prática e de sua evidência com o Cronograma da Sprint 6 (#89). | [Thiago Gomes](https://github.com/thgomxs) |
| 1.3 | 01/12/2026 | Registro da gravação da Sprint 6 como evidência vinculada às histórias do MVP. | Equipe |
