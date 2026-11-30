# Levantamento de dados da loja — complemento de 29/11 (estoque e saldo inicial)

- **Data:** 29/11/2026
- **Tipo:** Levantamento assíncrono via WhatsApp, sem reunião formal, conforme o processo de registro de evidências descrito em [Comunicação](../visao-produto/interacao-equipe-cliente.md#comunicacao)
- **Participantes:** Antônio Marcos (cliente); João Melo (equipe)

## Contexto

Este registro complementa o [levantamento de 26/11/2026](levantamento-dados-loja.md) e o [complemento de 27/11/2026](levantamento-dados-loja-27-11-importacao-categorias.md). A equipe perguntou como estabelecer o saldo inicial das peças, e o cliente enviou dois arquivos em 29/11: a exportação de anúncios do Mercado Livre (`Estoque_peças_JJA_29112026.xlsx`) e a planilha de vendas de 2025 (`Vendas_2025.xlsx`). Esta última contém dados financeiros da loja e não é anexada a este registro. Não houve reunião nem demonstração do sistema, e a conversa não valida critérios de aceitação de nenhuma história.

## O que os arquivos trazem

Apuração preliminar da equipe, feita sobre os arquivos recebidos:

- **Exportação do Mercado Livre:** 1.747 linhas de anúncio (1.671 anúncios, incluindo variações). Tem estoque no depósito e no Full, mas não tem coluna de código do fabricante: o código só aparece, às vezes, dentro do título do anúncio. Há 901 anúncios com saldo, somando 3.760 unidades (3.462 no depósito e 298 no Full), dos quais 220 estão ativos e 681 estão pausados.
- **Planilha de vendas de 2025:** traz o código da peça e o nome em várias abas, com 489 códigos distintos. Dos 311 códigos da carga preparada em 27/11, 303 aparecem nela.
- **Ligação entre saldo e código:** como os dois arquivos não compartilham um identificador, a equipe estima que menos de um quinto dos anúncios com saldo possa ser ligado a um código pelo texto do título ou por nome semelhante. A estimativa é preliminar e as ligações por nome precisam de confirmação.

## Respostas do cliente

| Assunto | Mensagem da equipe | Resposta | Horário |
|---|---|---|---|
| Código e anúncios pausados | "Duas dúvidas: 1) Esse arquivo não tem uma coluna com o código do fabricante de cada peça (só aparece às vezes no título). Você tem esse código anotado em algum lugar, como SKU no painel, etiqueta na peça ou caderno? 2) Tem 681 anúncios pausados que ainda mostram quantidade. Essas peças continuam fisicamente aí na loja?" | "1, está no arquivo vendas." e "2. Estão sim." | Pergunta às 11h32; resposta às 11h47 |
| Saldo inicial | "pra começar o sistema a gente consegue ligar a quantidade ao código só de uma parte das peças (as que têm o código no título do anúncio ou no nome da planilha de vendas). Pras outras, o sistema começaria com quantidade zero, e na primeira vez que você for vender ou mexer numa dessas peças, você ajusta a quantidade que tem na prateleira (informando quantas tem). Com o tempo, a gente vai completando o restante com você. Pode ser assim pro começo?" | "Sim" | Pergunta às 11h53; resposta às 13h06 |

## Leitura das respostas

- **Código das peças:** o cliente indicou que os códigos estão na planilha de vendas. A equipe usa essa planilha como fonte dos códigos da carga.
- **Anúncios pausados:** o cliente informou que as peças dos anúncios pausados continuam na loja. O estoque a considerar inclui, portanto, os anúncios ativos e os pausados com saldo.
- **Saldo inicial:** o cliente aceitou a proposta da equipe de começar com saldo apenas nas peças ligadas a um código e de ajustar as demais na primeira movimentação de cada uma. O aceite é sobre o procedimento para o início da operação. Ele não valida a US02 nem critérios de aceitação, e a ligação dos demais anúncios com saldo aos códigos das peças continua pendente, a ser completada com o cliente.
- **Outra mensagem da conversa:** às 12h57, a equipe enviou ao cliente uma lista de cenários de homologação e, às 13h06, ele respondeu "Sim". Este registro não trata essa resposta como validação de histórias, porque não há indicação de que os cenários tenham sido executados.

## Pendências em 29/11/2026

Os desdobramentos são acompanhados nas issues e em registros posteriores, sem alterar esta ata.

- **Mapeamento do estoque:** a ligação dos anúncios com saldo aos códigos das peças segue pendente e depende de conferência com o cliente.
- **Peças sem código e códigos equivalentes:** seguem pendentes, conforme os registros de 26/11 e 27/11.

## Evidência

![Conversa no WhatsApp com as perguntas sobre código e anúncios pausados, as respostas do cliente e a proposta de saldo inicial.](levantamento-dados-loja-29-11-01.png)

*Figura 1: Perguntas da equipe, às 11h32, respostas do cliente, às 11h47, e proposta de saldo inicial, às 11h53.*

![Conversa no WhatsApp com a proposta de saldo inicial, o envio de uma lista de cenários de homologação e as respostas "Sim" do cliente.](levantamento-dados-loja-29-11-02.png)

*Figura 2: Proposta de saldo inicial, às 11h53, e resposta "Sim" do cliente, às 13h06.*
