# Levantamento de dados da loja — complemento de 27/11 (importação e categorias)

- **Data:** 27/11/2026
- **Tipo:** Levantamento assíncrono via WhatsApp, sem reunião formal, conforme o processo de registro de evidências descrito em [Comunicação](../visao-produto/interacao-equipe-cliente.md#comunicacao)
- **Participantes:** Antônio Marcos (cliente); João Melo (equipe)

## Contexto

Este registro complementa o [levantamento de 26/11/2026](levantamento-dados-loja.md) e trata da preparação da primeira carga de peças, a partir da planilha `Vendas 2021.xlsx`. Ela não tem coluna de categoria, e o cadastro de peças exige código, nome e categoria. Não houve reunião nem demonstração do sistema, e a conversa não valida critérios de aceitação de nenhuma história.

Pela manhã do mesmo dia, a equipe havia descrito a importação da planilha como um processo em que o sistema lista as linhas com problema e cadastra as demais ("As que estão certas entram normalmente"), e o cliente respondeu "Pode" (pergunta às 11h13; resposta às 12h07). Essa descrição difere do critério de importação da [US02](../visao-produto/requisitos-de-software.md#us02), que rejeita o lote inteiro quando há linha inválida, e a conversa abaixo a corrige.

## Respostas do cliente

| Assunto | Mensagem da equipe | Resposta | Horário |
|---|---|---|---|
| Importação da planilha (correção) | "Antônio, só um ajuste no que te expliquei da planilha: se alguma linha tiver problema (sem código, código repetido ou sem categoria), o sistema não importa o arquivo e mostra a lista do que corrigir. Pra primeira carga, a gente mesmo prepara a planilha pra você, tirando as repetidas e te mandando só as linhas sem código pra você conferir. Pode ser assim?" | "Pode sim" | Pergunta às 20h35; resposta às 20h35 |
| Categoria das peças (proposta de 7 categorias) | "Antônio, pra montar a primeira carga das peças no sistema, cada peça precisa de uma categoria, e na sua planilha não tem. Olhando os nomes das peças, sugiro estas 7: Bombas e motor; Válvulas, mangueiras e dutos; Elétrica e sensores; Carroceria e acabamento; Freios e suspensão; Kits e jogos; Clips e fixadores (lista em tópicos no original). As poucas peças que a gente não conseguir encaixar ficam como "A classificar", e você ajusta depois no sistema. Essas categorias servem pra você, ou quer trocar, tirar ou incluir alguma?" | "Verdade, não tem categoria. Mas existe a categoria correta de cada um." | Pergunta às 20h52; resposta às 20h54 |
| Categoria das peças (10 grupos do catálogo) | "Antônio, perfeito, obrigado pelo link. Vamos usar esses 10 grupos como a categoria das peças (Motor/embreagem, Tanque/escapamento/aquecimento, Transmissão, Eixo dianteiro/direção, Eixo traseiro, Rodas/freios, Alavancas/pedais, Carroceria/acabamentos, Equipamento elétrico e Diversos). Pra não te dar trabalho, a gente classifica as peças pela planilha e depois te mostra o resultado pra você conferir e corrigir o que estiver errado. Pode ser assim?" | "Sim" | Pergunta às 20h58; resposta às 20h58 |
| Conferência da lista de peças com categoria | Arquivo `conferencia-categorias-antonio.xlsx`, com a mensagem: "Aqui está a lista das peças com a categoria que a gente colocou. Dá uma olhada e me diz quais estão erradas, ou marca na planilha" | "Correto" | Envio às 21h01; resposta às 21h01 |

## Leitura das respostas

- **Importação:** às 20h35, a equipe corrigiu a descrição da manhã: se alguma linha tiver problema, o sistema não importa o arquivo e mostra a lista do que corrigir; na primeira carga, a equipe prepara a planilha, tirando as repetidas, e envia ao cliente só as linhas sem código para conferência. O cliente respondeu "Pode sim". A resposta concorda com o comportamento atual da US02 e com o preparo do arquivo pela equipe na primeira carga, sem validar a US02.
- **Categoria das peças:** a planilha de origem não tem categoria, e o cliente respondeu que existe uma categoria correta para cada peça e indicou o catálogo de peças Volkswagen (IFI CarProg2, ifinterface.com) como referência da estrutura. A mensagem com o endereço do site não aparece nos prints. A equipe passou a usar como categoria os 10 grupos principais desse catálogo, e o cliente respondeu "Sim". A equipe classificou as peças pelo nome (e pelo código, quando o nome não indicava o grupo), e a classificação é uma proposta da equipe.
- **Conferência:** o cliente recebeu a lista das 311 peças com a categoria e respondeu "Correto" no mesmo minuto do envio. A resposta é registrada como recebida, sem indicar se o cliente conferiu as peças uma a uma, e não valida a US02 nem os critérios de aceitação.

## Pendências em 27/11/2026

Os desdobramentos são acompanhados nas issues e em registros posteriores, sem alterar esta ata.

- **Primeira carga:** o envio ao cliente das linhas sem código, para conferência, segue pendente. A origem do saldo inicial também segue em aberto.
- **Categorias:** peças de outras marcas (como Volvo e BMW) foram encaixadas pela equipe nos grupos do catálogo Volkswagen pelo nome, e o cliente pode ajustar essas e outras categorias depois da carga.
- Os demais pontos em aberto do levantamento de 26/11 (códigos equivalentes e exportação do Mercado Livre) permanecem como estão naquele registro.

## Evidência

![Conversa no WhatsApp com a correção da descrição da importação, enviada pela equipe, e a resposta "Pode sim".](levantamento-dados-loja-27-11-importacao-categorias-01.png)

*Figura 1: Correção da descrição da importação, às 20h35, e resposta do cliente, às 20h35.*

![Conversa no WhatsApp com a proposta de 7 categorias enviada pela equipe e a resposta do cliente.](levantamento-dados-loja-27-11-importacao-categorias-02.png)

*Figura 2: Proposta de 7 categorias, às 20h52, e resposta do cliente, às 20h54.*

![Conversa no WhatsApp com a proposta dos 10 grupos do catálogo, o envio da lista de peças e a resposta "Correto".](levantamento-dados-loja-27-11-importacao-categorias-03.png)

*Figura 3: Proposta dos 10 grupos e resposta "Sim", às 20h58; envio da lista de peças e resposta "Correto", às 21h01.*
