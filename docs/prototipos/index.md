---
icon: material/drawing
---

# Prototipação rápida do MVP

Explore os fluxos das **12 histórias do MVP** em cinco grupos de telas conectadas,
com dados fictícios.

[Abrir o protótipo navegável](interface/index.html){ .md-button .md-button--primary }

## Organização

Escolha um grupo para navegar pelas telas ou consultar seu roteiro de avaliação.

<div class="section-grid">
  <section class="section-card section-card--group" aria-labelledby="grupo-01">
    <span class="section-card__number" aria-hidden="true">01</span>
    <span class="section-card__title" id="grupo-01">Cadastro e manutenção</span>
    <span class="section-card__description">Identifique a peça, associe veículos e explore a edição e a mudança de status.<br><strong>US01 · US03 · US05 · US06</strong></span>
    <div class="section-card__links">
      <a href="interface/index.html?grupo=catalog">Explorar telas do grupo 01</a>
      <a href="01-cadastro/">Ver roteiro de cadastro e manutenção</a>
    </div>
  </section>
  <section class="section-card section-card--group" aria-labelledby="grupo-02">
    <span class="section-card__number" aria-hidden="true">02</span>
    <span class="section-card__title" id="grupo-02">Importação de peças</span>
    <span class="section-card__description">Acompanhe a conferência de uma planilha e os resultados da importação simulada.<br><strong>US02</strong></span>
    <div class="section-card__links">
      <a href="interface/index.html?grupo=import">Explorar telas do grupo 02</a>
      <a href="02-importacao/">Ver roteiro de importação de peças</a>
    </div>
  </section>
  <section class="section-card section-card--group" aria-labelledby="grupo-03">
    <span class="section-card__number" aria-hidden="true">03</span>
    <span class="section-card__title" id="grupo-03">Busca e disponibilidade</span>
    <span class="section-card__description">Localize peças por identificação ou aplicação e consulte o saldo disponível.<br><strong>US04 · US12</strong></span>
    <div class="section-card__links">
      <a href="interface/index.html?grupo=search">Explorar telas do grupo 03</a>
      <a href="03-busca/">Ver roteiro de busca e disponibilidade</a>
    </div>
  </section>
  <section class="section-card section-card--group" aria-labelledby="grupo-04">
    <span class="section-card__number" aria-hidden="true">04</span>
    <span class="section-card__title" id="grupo-04">Movimentação de estoque</span>
    <span class="section-card__description">Explore entradas, saídas e ajustes de inventário e confira o efeito no saldo.<br><strong>US08 · US09 · US10</strong></span>
    <div class="section-card__links">
      <a href="interface/index.html?grupo=stock">Explorar telas do grupo 04</a>
      <a href="04-estoque/">Ver roteiro de movimentação de estoque</a>
    </div>
  </section>
  <section class="section-card section-card--group" aria-labelledby="grupo-05">
    <span class="section-card__number" aria-hidden="true">05</span>
    <span class="section-card__title" id="grupo-05">Vendas e cancelamento</span>
    <span class="section-card__description">Monte uma venda e acompanhe a baixa e a devolução das quantidades no cancelamento.<br><strong>US15 · US16</strong></span>
    <div class="section-card__links">
      <a href="interface/index.html?grupo=sales">Explorar telas do grupo 05</a>
      <a href="05-vendas/">Ver roteiro de vendas e cancelamento</a>
    </div>
  </section>
</div>

## Como explorar

Comece por **cadastro → busca → estoque → vendas e cancelamento**. A importação
oferece outro caminho para adicionar peças. Use o menu do protótipo para trocar de
grupo e manter os dados da sessão.

As alterações duram apenas enquanto a página estiver aberta. Recarregar a página
ou usar **Reiniciar demonstração** restaura os exemplos iniciais.

## Avaliação

<span id="registro-sugerido-para-a-issue-ou-ata"></span>

Em **30/11/2026**, os cinco grupos foram avaliados com o proprietário via [vídeo demonstrativo de 5 minutos](https://youtu.be/GW2wKjHsDrE) e navegação direta na simulação:

- **[Resultados e evidências da avaliação (30/11/2026)](avaliacao.md#resultados-avaliacao-30-11):** modo de uso, respostas do cliente, confirmação dos fluxos de estoque/cadastro/vendas e divergência identificada sobre importação parcial na `US02`.
- **[Roteiro e modelo de registro](avaliacao.md#roteiro-referencia):** sequência integrada e campos para novas rodadas.

## Versionamento

| Versão | Data | Descrição | Autor(es/as) |
| :----: | :--: | --- | --- |
| 1.0 | 10/11/2026 | Criação da página de apresentação, organização e acesso aos cinco grupos de prototipação rápida do MVP. | [Bruno Ferreira](https://github.com/brunnf) |
| 1.1 | 10/11/2026 | Identificação do grupo como Protótipos, com ícone próprio e posicionamento após os documentos de requisitos na navegação lateral. | [Thiago Gomes](https://github.com/thgomxs) |
| 1.2 | 30/11/2026 | Vinculação dos resultados e evidências da avaliação de 30/11/2026 com o proprietário (#87). | [Bruno Ferreira](https://github.com/brunnf) |
