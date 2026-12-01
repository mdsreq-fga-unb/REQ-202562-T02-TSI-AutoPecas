# Grupo 2 — Importação de peças por planilha

[← Todos os grupos](index.md)

[Abrir o grupo no protótipo](interface/index.html?grupo=import){ .md-button .md-button--primary }

## Vínculo e objetivo

Representar a seleção, conferência e conclusão do cadastro em lote da
[US02 / #28](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/28),
vinculada ao [EP01 / CP1](../visao-produto/requisitos-de-software.md#ep01).
Os dados usam o cadastro definido na US01. A interação usa exemplos prontos e não
lê planilhas reais; não representa carga de saldos nem histórico de operações.

**Resultado da avaliação (30/11/2026):** o proprietário validou os campos de conferência (`linha`, `código`, `nome` e `motivo`) e manifestou preferência por importar as linhas válidas separando os erros — divergência registrada em relação aos `CA02.3`/`CA02.6` vigentes em [resultados da avaliação](avaliacao.md#resultados-avaliacao-30-11).

## Telas e caminhos

```mermaid
flowchart LR
    A[Escolher planilha de exemplo] --> B[Conferir validação]
    B --> C[Lote válido]
    C --> D[Confirmar importação simulada]
    D --> E[Resultado e catálogo]
    B --> F[Formato incompatível]
    F --> A
    B --> G[Linhas com pendências]
    G --> H[Corrigir as linhas e tentar novamente]
```

## Roteiro de avaliação

Reinicie a demonstração antes do lote válido para recuperar os dados iniciais.

| Cenário | Tarefa para o proprietário | O que observar | Referência |
| --- | --- | --- | --- |
| Lote válido | Escolha `pecas-validas.xlsx`, confira os registros e conclua a simulação. | Clareza da revisão, confirmação e acesso às duas peças importadas. | CA02.1 |
| Código existente | Escolha `pecas-com-pendencias.xlsx` e encontre a linha com FLT-100. | Entendimento de que o registro existente não será sobrescrito. | CA02.2 |
| Linha incompleta | No mesmo exemplo, identifique a linha sem nome. | Localização da linha rejeitada e compreensão do problema. | CA02.3 |
| Formato incompatível | Escolha `pecas.csv`. | Mensagem sobre a necessidade de `.xlsx` e retorno para seleção. | Formato previsto em RF02 |
| Repetir lote | Após importar o lote válido, tente usá-lo novamente. | Preservação dos códigos já existentes. | CA02.2 |

## Decisões do levantamento e perguntas em aberto

As decisões abaixo vêm dos levantamentos de [27/11](../atas/levantamento-dados-loja-27-11-importacao-categorias.md) e de [29/11](../atas/levantamento-dados-loja-29-11.md). São respostas do proprietário às propostas da equipe e não validam a US02 nem os critérios de aceitação.

- **Colunas:** código do fabricante, nome e categoria são obrigatórios; descrição técnica e localização física são opcionais. A planilha atual do proprietário não tem categoria, e a equipe usa os 10 grupos principais do catálogo de peças Volkswagen indicado por ele.
- **Código repetido e linha incompleta:** o lote com erro é rejeitado por inteiro e o sistema lista as linhas a corrigir. Na primeira carga, a equipe prepara o arquivo sem códigos repetidos, e o proprietário confere a lista. O cenário com pendências do roteiro não efetiva a importação, de acordo com essa regra.
- **Códigos equivalentes:** ficam fora da primeira carga e são cadastrados depois.
- **Saldos:** a importação não os carrega. Para o início da operação, o proprietário aceitou a proposta de lançar o saldo das peças ligadas ao código e ajustar as demais na primeira movimentação de cada uma.
- **Em aberto:** quais informações ajudam a corrigir uma linha e tentar novamente, e como alinhar o CA02.4, de autorização por perfil, com o recorte sem gestão de usuários. Esse critério não é simulado.

**Evidência:** as decisões sobre colunas, lote com erro, equivalentes e saldo estão nas atas citadas acima. A avaliação das mensagens do protótipo com o proprietário continua a produzir. [Orientações de registro](avaliacao.md#registro-sugerido-para-a-issue-ou-ata).

## Versionamento

| Versão | Data | Descrição | Autor(es/as) |
| :----: | :--: | --- | --- |
| 1.0 | 10/11/2026 | Criação do roteiro de prototipação de importação de peças por planilha, contemplando US02. | [Bruno Ferreira](https://github.com/brunnf) |
| 1.1 | 29/11/2026 | Registro das decisões de importação e carga inicial (colunas, lote com erro, equivalentes e saldo) e substituição das perguntas já respondidas, sem validação da US02. | [João Melo](https://github.com/jot4-ge) |
