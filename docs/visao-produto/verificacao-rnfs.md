---
icon: material/shield-check
---

# Verificação dos Requisitos Não Funcionais {#verificacao-dos-rnfs}

Esta página consolida as evidências de verificação dos **seis requisitos não funcionais (`RNF01` a `RNF06`)** frente às condições declaradas no [Backlog](requisitos-de-software.md#registros-dos-requisitos-nao-funcionais), separando o que já está comprovado no código e em ensaios locais/CI do que depende exclusivamente do ambiente de produção publicado na [Sprint 6](cronograma-e-entregas.md#sprint-6).

## Síntese do atendimento {#sintese-do-atendimento}

| Requisito | Condição declarada | Verificado no incremento atual | Pendente para conclusão em produção |
| --- | --- | --- | --- |
| **[RNF01](#rnf01)** | WCAG 2.1 AA em `360px`, `390px` e `414px` retrato + alvos `≥ 44×44 px` (automática + manual) | **60 verificações** (10 telas/diálogos × 3 larguras × 2 temas): `0` violações `axe` A/AA, `0 px` de overflow horizontal, menor alvo `44×44 px` e inspeção manual de foco/rótulos | Teste com leitores de tela assistivos reais (NVDA/VoiceOver) |
| **[RNF02](#rnf02)** | Falha antes do envio, durante processamento e pós-gravação sem resposta; sem duplicar saldo e distinguindo estado pendente | Transação + `SELECT FOR UPDATE` + chave idempotente nas 9 escritas; testes dos 3 momentos em PostgreSQL 17 e bloqueio `Tentar novamente` na UI | Persistência pós-fechamento de aba em edição cadastral (`US05`) e status (`US06`), hoje restrita à aba aberta |
| **[RNF03](#rnf03)** | Duas versões mais recentes de Chrome, Firefox, Edge e Safari, sem plugins | Executado sem erros nem quebras em **Chrome 158** e **Edge 158** | Execução sistemática nas 2 versões recentes de **Firefox** e **Safari** (macOS/iOS) |
| **[RNF04](#rnf04)** | `P95 ≤ 3 s` com 2 usuários simultâneos, rede `≥ 10 Mbps`, 5.000 peças e 20.000 movimentações em produção | 5 rotas medidas em PostgreSQL 17 com carga completa e 2 usuários: **`P95` de `35,15 ms` a `348,51 ms`** (`1.000` requisições) | Repetir o ensaio contra a URL HTTPS publicada sob perfil de rede de `10 Mbps` |
| **[RNF05](#rnf05)** | Tráfego protegido por HTTPS com TLS 1.2+ sem fallback HTTP | Configuração HTTPS/CORS preparada, segredos isolados no back-end e erros HTTP sem detalhes internos | Inspeção ativa do certificado TLS 1.2+ e redirecionamento HTTP após deploy na Vercel/Render |
| **[RNF06](#rnf06)** | Backup diário `pg_dump` criptografado no GitHub Actions (`30 dias`, `RPO 24h`, `RTO ≤ 8h`) + teste de restauração | Workflow `db-backup.yml` criado e **ensaio completo de backup AES-256 + restauração** aprovado em **`3,25 s`**, preservando contagens, saldos e fotos | Configurar secrets do Supabase em produção e acompanhar histórico diário contínuo |

---

## RNF01 — Responsividade e acessibilidade móvel {#rnf01}

A verificação combinou auditoria automática com `axe-core 4.10.2` (regras `wcag2a`, `wcag2aa`, `wcag21a` e `wcag21aa`), medição geométrica (`getBoundingClientRect()` e `scrollWidth`) e avaliação manual no **Google Chrome `158.0.8127.37`**, percorrendo todas as telas e diálogos do MVP nas larguras retrato de **`360×800`**, **`390×844`** e **`414×896` pixels CSS**, nos temas **claro e escuro**.

### Resultados por tela e largura (`360px`, `390px` e `414px` — Claro e Escuro)

| Tela / Diálogo avaliado | Controles ativos | Overflow horizontal (`360/390/414 px`) | Menor área de toque medida | Violações `axe` (WCAG 2.1 A/AA) |
| --- | :---: | :---: | :---: | :---: |
| 1. Cadastro de peça ([US01](requisitos-de-software.md#us01)) | 10 | `0 px` | `44 × 44 px` | `0` (22 regras aprovadas) |
| 2. Catálogo e busca ([US04](requisitos-de-software.md#us04), [US06](requisitos-de-software.md#us06)) | 14 | `0 px` | `44 × 44 px` | `0` (22 regras aprovadas) |
| 3. Importação de planilha `.xlsx` ([US02](requisitos-de-software.md#us02)) | 5 | `0 px` | `44 × 44 px` | `0` (22 regras aprovadas) |
| 4. Detalhes, aplicações e saldo ([US03](requisitos-de-software.md#us03), [US05](requisitos-de-software.md#us05), [US12](requisitos-de-software.md#us12)) | 15 | `0 px` | `44 × 44 px` | `0` (27 regras aprovadas) |
| 5. Edição cadastral e diálogo de status ([US05](requisitos-de-software.md#us05), [US06](requisitos-de-software.md#us06)) | 10 | `0 px` | `44 × 44 px` | `0` (22 regras aprovadas) |
| 6. Entrada de estoque ([US08](requisitos-de-software.md#us08)) | 7 | `0 px` | `44 × 44 px` | `0` (22 regras aprovadas) |
| 7. Saída manual de estoque ([US09](requisitos-de-software.md#us09)) | 7 | `0 px` | `44 × 44 px` | `0` (22 regras aprovadas) |
| 8. Ajuste de inventário ([US10](requisitos-de-software.md#us10)) | 6 | `0 px` | `44 × 44 px` | `0` (22 regras aprovadas) |
| 9. Registro de venda com itens ([US15](requisitos-de-software.md#us15)) | 9 | `0 px` | `44 × 44 px` | `0` (26 regras aprovadas) |
| 10. Vendas registradas e diálogo de cancelamento ([US16](requisitos-de-software.md#us16)) | 5 | `0 px` | `44 × 44 px` | `0` (22 regras aprovadas) |

### Inspeção manual complementar

- **Áreas de toque (`44×44 px`):** o tema compartilhado (`frontend/src/theme/theme.js`) aplica `minWidth: 44` / `minHeight: 44` em `IconButton` (menu móvel, alternância de tema e remoção de item da venda) e `minHeight: 46` em botões e campos `OutlinedInput`.
- **Teclado, marcos e foco:** presença confirmada de link de salto (`Ir para o conteúdo` apontando para `main#main-content`), cabeçalho semântico (`header`), gaveta de navegação móvel abaixo de `md` e retenção/fechamento controlado nos diálogos modais (`PartStatusDialog`, `VehicleApplicationDialog`, `SaleCancellationDialog` e `DiscardChangesDialog`).
- **Associação de mensagens e contraste:** aviso de imutabilidade do código e erros de validação vinculados por `aria-describedby`; botões de estoque desabilitados para peça inativa ou saldo zero expõem o motivo associado; mensagens de erro no tema escuro mantêm contraste `7,07:1` (`#ff8a80` sobre `#1e2127`).
- **Limitação declarada:** não foram executados testes manuais com leitores de tela assistivos (como NVDA, TalkBack ou VoiceOver).

---

## RNF02 — Tolerância a falhas de conexão {#rnf02}

O critério exige demonstrar integridade de registros e saldo nos **três momentos possíveis de falha**, além da distinção visual entre tentativa pendente e operação confirmada. A verificação integrada no PostgreSQL 17 está automatizada em [`backend/tests/test_rnf02_fault_tolerance.py`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/backend/tests/test_rnf02_fault_tolerance.py) e nas suítes específicas de cada módulo executadas no workflow [`app-check.yml`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/.github/workflows/app-check.yml).

| Momento da falha / Cenário | Comportamento verificado na API e no banco | Comportamento verificado na interface (`Vitest`) | Evidências principais |
| --- | --- | --- | --- |
| **1. Antes do envio** (sem rede, `localStorage` bloqueado ou cabeçalho ausente) | Nenhuma requisição válida é processada; zero registros criados e `parts.stock_balance` inalterado | Se o navegador impedir preservar a tentativa em `localStorage`, o envio é bloqueado com aviso explícito, sem indicar sucesso | `test_rnf02_pre_send_and_rejection_leave_zero_side_effects`; suítes `partRegistration`, `partImport`, `stockEntry`, `stockExit`, `stockAdjustment`, `saleRegistration` e `saleCancellation` |
| **2. Durante o processamento** (queda de banco antes do commit ou rejeição `409`/`422`) | Rollback integral da transação (`OperationalError` → HTTP `503`); nenhum movimento ou venda parcial persiste; reenvio posterior aplica o efeito uma única vez | Em resposta `503`/rede caída, campos e navegação permanecem bloqueados com ação **Tentar novamente**; em rejeição definitiva (`409`/`422`), libera correção sem alterar saldo | `test_rnf02_mid_processing_failure_rolls_back_and_retry_applies_once`; testes de rollback e concorrência `SELECT FOR UPDATE` nos módulos `US01`–`US16` |
| **3. Após a gravação sem entrega da resposta** (queda na volta ou resposta truncada) | Resposta original fica gravada na mesma transação (`*_requests`); reenvio com a mesma `Idempotency-Key` (inclusive após reconexão ou reinício da API) devolve o registro original sem duplicar saldo | Interface não exibe confirmação até validar o payload; mantém estado **Pendente** (mesmo após recarregar a página, sem reenvio automático) e reutiliza a mesma chave e dados ao clicar em **Tentar novamente** | `test_rnf02_post_commit_lost_response_across_operational_cycle_never_duplicates_balance` (`+10 − 2 + 1 − 4 + 4 = 9` sem duplicação) |

- **Limitação conhecida no incremento:** todas as criações de estoque, vendas, cancelamentos, importação, cadastro e aplicações persistem a tentativa pendente em `localStorage` entre recargas (`pending*.js`). Na edição cadastral (`PartEditForm`, `US05`) e na alteração de status (`PartStatusDialog`, `US06`), o bloqueio e o reenvio com a mesma chave funcionam enquanto a aba permanece aberta, mas não são restaurados se a aba for fechada.

---

## RNF03 — Compatibilidade com navegadores web {#rnf03}

| Navegador | Situação verificada | Observações |
| --- | --- | --- |
| **Google Chrome** | Verificado na versão `158.0.8127.37` | Fluxos completos e auditoria de layout/acessibilidade aprovados sem extensões |
| **Microsoft Edge** | Verificado na versão `158.0.4370.45` | Fluxos de catálogo, recuperação de tentativa, aplicações e listagem/cancelamento de vendas verificados sem quebras |
| **Mozilla Firefox** | **Pendente** (2 versões mais recentes) | A executar na validação pré-implantação da Sprint 6 |
| **Apple Safari** | **Pendente** (2 versões mais recentes) | Depende de execução em ambiente macOS/iOS antes do encerramento da Sprint 6 |

---

## RNF04 — Desempenho de resposta {#rnf04}

O script reproduzível [`backend/tools/benchmark_part_search.py`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/backend/tools/benchmark_part_search.py) cria um schema isolado no **PostgreSQL 17** (Docker), aplica todas as migrações até `0010_stock_and_cancellations`, popula **5.000 peças, 15.000 códigos, 15.000 aplicações por veículo, 20.000 movimentações de estoque e 1.000 vendas (2.000 itens)**, executa `ANALYZE` e dispara **200 requisições HTTP por rota (`1.000` consultas no total) com 2 usuários simultâneos** (`ThreadPoolExecutor(max_workers=2)`):

| Consulta medida | Rota HTTP | Requisições (2 usuários) | P95 medido (30/11/2026) | Maior tempo observado | Meta (`≤ 3.000 ms`) |
| --- | --- | :---: | ---: | ---: | :---: |
| Consulta de saldo ([US12](requisitos-de-software.md#us12)) | `GET /parts/{id}/stock-balance` | 200 | **35,15 ms** | 37,34 ms | Atendida localmente |
| Aplicações da peça ([US03](requisitos-de-software.md#us03)) | `GET /parts/{id}/vehicle-applications` | 200 | **46,16 ms** | 60,82 ms | Atendida localmente |
| Listagem do catálogo ([US01](requisitos-de-software.md#us01)) | `GET /parts?offset=…&limit=20` | 200 | **48,55 ms** | 55,35 ms | Atendida localmente |
| Busca combinada ([US04](requisitos-de-software.md#us04)) | `GET /parts/search?…` | 200 | **69,91 ms** | 94,05 ms | Atendida localmente |
| Listagem de vendas ([US16](requisitos-de-software.md#us16)) | `GET /sales?offset=…&limit=20` | 200 | **348,51 ms** | 657,30 ms | Atendida localmente |

- **Condições e pendências para homologação completa:** (1) os **relatórios analíticos** mencionados na declaração pertencem ao `EP04` (evolução futura, fora do MVP); e (2) a medição acima comprova folga de desempenho da API e das consultas SQL com o volume máximo exigido, mas ocorreu em *loopback* local — a repetição contra o ambiente publicado (Vercel + Render + Supabase) sob conexão controlada de `10 Mbps` permanece prevista após o deploy na Sprint 6.

---

## RNF05 — Segurança de dados (HTTPS / TLS 1.2+) {#rnf05}

Conforme revisão registrada em `17/11/2026` e a decisão de acesso sem autenticação no MVP documentada na [Issue #83](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/83), o `RNF05` avalia estritamente a proteção do tráfego por **HTTPS com TLS 1.2 ou superior, sem fallback HTTP**:

- **Verificado na implementação e configuração:** a aplicação recebe `VITE_API_BASE_URL` HTTPS no build da Vercel (`frontend/vercel.json`) e restringe origens autorizadas via `CORS_ORIGINS` no Render (`render.yaml`); credenciais do banco permanecem exclusivas do back-end e falhas de banco retornam HTTP `503` sem expor instruções SQL ou *stack traces* (verificado em `test_rnf02_fault_tolerance.py`).
- **Pendente para produção:** como os ambientes da Vercel e do Render ainda não foram publicados, a conferência ativa do protocolo TLS (`≥ 1.2`) e da recusa/redirecionamento de conexões HTTP planas será executada na etapa de publicação da Sprint 6.

---

## RNF06 — Backup e recuperação de dados {#rnf06}

### 1. Rotina automatizada implementada

- **Workflow diário:** [`.github/workflows/db-backup.yml`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/.github/workflows/db-backup.yml) agendado para execução diária (`0 6 * * *` UTC / `03h00` BRT) e disparo manual (`workflow_dispatch`), invocando [`backend/tools/backup_restore.py`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/backend/tools/backup_restore.py).
- **Mecanismo e retenção:** exporta o banco com `pg_dump --format=custom --no-owner --no-acl`, criptografa simetricamente com `gpg --cipher-algo AES256` usando `BACKUP_PASSPHRASE` (rejeitando execução sem secrets configurados) e publica o arquivo `.dump.gpg` via `actions/upload-artifact` com **`retention-days: 30`** (`RPO = 24 h`).
- **Escopo de fotos e arquivos no plano de recuperação:** no incremento atual do MVP, as fotos das peças são armazenadas na coluna binária `parts.photo` (`BYTEA`) dentro do próprio PostgreSQL (`backend/app/models/part.py`), e as planilhas `.xlsx` da `US02` são processadas em memória sem armazenamento em disco ou *Storage* externo. Portanto, **a exportação `pg_dump` inclui integralmente as fotos cadastradas**, não havendo arquivos externos fora do backup nesta versão.

### 2. Resultado do teste de restauração (30/11/2026)

O ensaio automatizado (`uv run python -m tools.backup_restore drill` e `backend/tests/test_backup_restore.py`, também integrado ao job PostgreSQL 17 do `app-check.yml`) populou um banco de origem com peças ativas e inativas, foto PNG binária, códigos equivalentes, aplicação veicular, entradas, saída manual, ajuste, venda ativa e venda cancelada, gerou o arquivo `.dump.gpg` (`8.241 bytes`), validou ausência de texto plano e rejeição de senha incorreta, e restaurou os dados em um **banco destino limpo e separado**:

| Indicador verificado | Banco de origem | Banco restaurado | Critério do RNF06 |
| --- | :---: | :---: | --- |
| **Tempo total (exportação + criptografia + restauração + conferência)** | — | **`3,251 s`** | **Atendido** (`RTO ≤ 8 horas / 28.800 s`) |
| Contagem `parts` / `part_codes` / `vehicle_applications` | `3` / `4` / `1` | `3` / `4` / `1` | Igualdade exata das tabelas principais |
| Contagem `stock_movements` / `sales` / `sale_items` | `4` / `2` / `3` | `4` / `2` / `3` | Igualdade exata das movimentações e vendas |
| Saldo da amostra (`FLT-RNF06` / `PST-RNF06` / `INA-RNF06`) | `6` / `4` / `0` | `6` / `4` / `0` | Saldos idênticos ao momento da cópia |
| Foto binária (`GET /parts/{id}/photo`) | PNG íntegro | Byte a byte idêntico | Fotos preservadas na restauração |

- **O que ainda depende de produção:** ativar os secrets `BACKUP_DATABASE_URL` e `BACKUP_PASSPHRASE` apontando para o projeto Supabase de produção no início da operação da Sprint 6 e verificar a geração contínua das cópias diárias nos artefatos do repositório.

---

## Comandos para reprodução local {#reproducao-local}

Com o contêiner descartável `tsi-us03-test-db` (`postgres:17-alpine` na porta `55433`) em execução, a partir de `backend/`:

```powershell
$env:US03_TEST_DATABASE_URL = 'postgresql+psycopg://tsi:tsi_us03_local@127.0.0.1:55433/tsi_us03_test'
uv run pytest tests/test_rnf02_fault_tolerance.py tests/test_backup_restore.py -v
uv run python -m tools.backup_restore drill --docker-container tsi-us03-test-db
uv run python -m tools.benchmark_part_search
```

---

## Versionamento {#versionamento}

| Versão | Data | Descrição | Autor(es/as) |
| :----: | :--: | --- | --- |
| 1.0 | 30/11/2026 | Criação do relatório consolidado de verificação dos `RNF01` a `RNF06`, com resultados da auditoria em `360/390/414 px`, testes dos 3 cenários de falha do `RNF02`, medições das 5 consultas em PostgreSQL 17 (`RNF04`), workflow e ensaio de restauração criptografada (`RNF06`) e pendências de produção (#82). | [Bruno Ferreira](https://github.com/brunnf) |
