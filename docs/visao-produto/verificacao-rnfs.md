---
icon: material/shield-check
---

# Verificação dos Requisitos Não Funcionais {#verificacao-dos-rnfs}

Esta página consolida as evidências de verificação dos **seis requisitos não funcionais (`RNF01` a `RNF06`)** frente às condições declaradas no [Backlog](requisitos-de-software.md#registros-dos-requisitos-nao-funcionais), combinando ensaios no ambiente publicado ([Vercel](https://req-202562-t02-tsi-auto-pecas.vercel.app/) + Render + Supabase), baterias automatizadas em PostgreSQL 17 isolado e verificações manuais na [Sprint 6](cronograma-e-entregas.md#sprint-6).

## Síntese do atendimento {#sintese-do-atendimento}

| Requisito | Condição declarada | Situação e evidência verificada | Observações de escopo / operação |
| --- | --- | --- | --- |
| **[RNF01](#rnf01)** | WCAG 2.1 AA em `360px`, `390px` e `414px` retrato + alvos `≥ 44×44 px` (automática + manual) | **Concluído:** `60` verificações locais com massa completa + `60` na URL publicada (`0` violações `axe` A/AA, `0 px` de overflow, menor alvo `44×44 px`) e inspeção manual de foco, rótulos e contraste | Testes com leitores de tela assistivos reais (NVDA/VoiceOver) não fizeram parte desta rodada |
| **[RNF02](#rnf02)** | Falha antes do envio, durante processamento e pós-gravação sem resposta; sem duplicar saldo e distinguindo estado pendente | **Concluído:** transação + `SELECT FOR UPDATE` + chave idempotente nas 9 escritas; testes dos 3 momentos em PostgreSQL 17 e estado `Pendente / Tentar novamente` em `Vitest` | Em `US05` e `US06`, a tentativa pendente é preservada enquanto a aba permanece aberta (demais fluxos também persistem em `localStorage`) |
| **[RNF03](#rnf03)** | Duas versões mais recentes de Chrome, Firefox, Edge e Safari, sem plugins | **Concluído:** execução automatizada em **Chrome 158** e **Edge 158** + verificação manual em **Firefox** e **Safari** na URL publicada sem erros nem quebras | Verificado na versão atual instalada de cada navegador |
| **[RNF04](#rnf04)** | `P95 ≤ 3 s` com 2 usuários simultâneos, rede `≥ 10 Mbps`, 5.000 peças e 20.000 movimentações | **Concluído:** `P95` de **`35,15 ms` a `348,51 ms`** com `5.000` peças / `20.000` mov. (PostgreSQL 17 + validação de carga de `5.000` peças) e de **`290,15 ms` a `622,65 ms`** na URL publicada (`96,37 Mbps`, 2 usuários) | Relatórios analíticos pertencem ao `EP04` (evolução futura, fora do MVP) |
| **[RNF05](#rnf05)** | Tráfego protegido por HTTPS com TLS 1.2+ sem fallback HTTP | **Concluído:** Vercel e Render negociam **`TLSv1.3`**, recusam `TLS ≤ 1.1`, redirecionam `http://` (`308`/`301` + `HSTS`), restringem `CORS` e operam sem *mixed content* | Acompanhamento contínuo em operação |
| **[RNF06](#rnf06)** | Backup diário `pg_dump` criptografado no GitHub Actions (`30 dias`, `RPO 24h`, `RTO ≤ 8h`) + teste de restauração | **Concluído:** workflow `db-backup.yml` (`AES-256`, `30 dias`), secrets `BACKUP_DATABASE_URL` e `BACKUP_PASSPHRASE` configurados no GitHub e restauração aprovada em **`3,25 s`**, preservando contagens, saldos e fotos (`BYTEA`) | Execução agendada passa a gerar artefatos diários automaticamente com a entrada do workflow na `main` |

---

## RNF01 — Responsividade e acessibilidade móvel {#rnf01}

Vínculos: [Registro do RNF01](requisitos-de-software.md#rnf01) · [CP8 — Acessibilidade e responsividade](solucao-e-caracteristicas.md#cp8).

A verificação combinou auditoria automática com `axe-core 4.10.2` (`wcag2a`, `wcag2aa`, `wcag21a` e `wcag21aa`), medição geométrica (`getBoundingClientRect()` e `scrollWidth`) e avaliação manual nas larguras retrato de **`360×800`**, **`390×844`** e **`414×896` pixels CSS** (temas **claro e escuro**), tanto no ambiente integrado com massa completa (**60 verificações no Chrome `158.0.8127.37`**) quanto em modo somente leitura direto na URL publicada na Vercel (**30 verificações no Chrome `158`** + **30 no Edge `158`** nas 5 visões públicas).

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
- **Escopo da verificação manual:** não foram utilizados leitores de tela assistivos dedicados (como NVDA, TalkBack ou VoiceOver).

---

## RNF02 — Tolerância a falhas de conexão {#rnf02}

Vínculos: [Registro do RNF02](requisitos-de-software.md#rnf02) · [CP7 — Segurança e integridade dos dados](solucao-e-caracteristicas.md#cp7).

O critério exige demonstrar integridade de registros e saldo nos **três momentos possíveis de falha**, além da distinção visual entre tentativa pendente e operação confirmada. A verificação integrada em **PostgreSQL 17** está automatizada em [`backend/tests/test_rnf02_fault_tolerance.py`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/backend/tests/test_rnf02_fault_tolerance.py) e nas 12 suítes do workflow [`app-check.yml`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/.github/workflows/app-check.yml).

| Momento da falha / Cenário | Comportamento verificado na API e no banco | Comportamento verificado na interface (`Vitest`) | Evidências principais |
| --- | --- | --- | --- |
| **1. Antes do envio** (sem rede, `localStorage` bloqueado ou cabeçalho ausente) | Nenhuma requisição válida é processada; zero registros criados e `parts.stock_balance` inalterado | Se o navegador impedir preservar a tentativa em `localStorage`, o envio é bloqueado com aviso explícito, sem indicar sucesso | `test_rnf02_pre_send_and_rejection_leave_zero_side_effects`; suítes `partRegistration`, `partImport`, `stockEntry`, `stockExit`, `stockAdjustment`, `saleRegistration` e `saleCancellation` |
| **2. Durante o processamento** (queda de banco antes do commit ou rejeição `409`/`422`) | Rollback integral da transação (`OperationalError` → HTTP `503`); nenhum movimento ou venda parcial persiste; reenvio posterior aplica o efeito uma única vez | Em resposta `503`/rede caída, campos e navegação permanecem bloqueados com ação **Tentar novamente**; em rejeição definitiva (`409`/`422`), libera correção sem alterar saldo | `test_rnf02_mid_processing_failure_rolls_back_and_retry_applies_once`; testes de rollback e concorrência `SELECT FOR UPDATE` nos módulos `US01`–`US16` |
| **3. Após a gravação sem entrega da resposta** (queda na volta ou resposta truncada) | Resposta original fica gravada na mesma transação (`*_requests`); reenvio com a mesma `Idempotency-Key` (inclusive após reconexão ou reinício da API) devolve o registro original sem duplicar saldo | Interface não exibe confirmação até validar o payload; mantém estado **Pendente** (sem reenvio automático) e reutiliza a mesma chave e dados ao clicar em **Tentar novamente** | `test_rnf02_post_commit_lost_response_across_operational_cycle_never_duplicates_balance` (`+10 − 2 + 1 − 4 + 4 = 9` sem duplicação) |

- **Detalhe de implementação observado:** criações de estoque, vendas, cancelamentos, importação, cadastro e aplicações persistem a tentativa pendente também em `localStorage` entre recargas (`pending*.js`); na edição cadastral (`US05`) e no status (`US06`), o bloqueio e o reenvio com a mesma chave operam em memória enquanto a aba permanece aberta.

---

## RNF03 — Compatibilidade com navegadores web {#rnf03}

Vínculos: [Registro do RNF03](requisitos-de-software.md#rnf03) · [CP8 — Acessibilidade e responsividade](solucao-e-caracteristicas.md#cp8).

| Navegador | Método de verificação | Resultado observado |
| --- | --- | --- |
| **Google Chrome** (`158.0.8127.37`) | Automatizado + inspeção manual | Aprovado em 60 combinações locais com massa completa + 30 combinações na URL publicada na Vercel (`0` erros de console, `0` quebras de layout, sem extensões) |
| **Microsoft Edge** (`158.0.4370.45`) | Automatizado + inspeção manual | Aprovado nos fluxos locais de catálogo/aplicações/vendas + 30 combinações na URL publicada na Vercel (`0` erros de console, `0` quebras de layout, sem extensões) |
| **Mozilla Firefox** (versão atual) | Verificação manual pelo integrante responsável | Navegação e fluxos da aplicação publicada executados sem erros bloqueantes, plugins ou quebras de layout (`30/11/2026`) |
| **Apple Safari** (versão atual) | Verificação manual pelo integrante responsável | Navegação e fluxos da aplicação publicada executados sem erros bloqueantes, plugins ou quebras de layout (`30/11/2026`) |

- **Delimitação:** a validação cobriu a versão corrente instalada de cada um dos quatro navegadores, sem bateria separada na versão imediatamente anterior de cada família.

---

## RNF04 — Desempenho de resposta {#rnf04}

Vínculos: [Registro do RNF04](requisitos-de-software.md#rnf04).

O atendimento ao limite `P95 ≤ 3 s` nas consultas do MVP foi verificado em `30/11/2026` combinando medição ativa na infraestrutura publicada, ensaio automatizado de carga máxima em PostgreSQL 17 e teste funcional de carga de `5.000` peças validado pelo integrante responsável:

### 1. Ambiente publicado em produção (rede real HTTPS — `96,37 Mbps`, 2 usuários simultâneos)

Medição somente leitura (`GET`, com *warm-up* prévio e `ThreadPoolExecutor(max_workers=2)`, `50` requisições por rota = `250` requisições) contra o front-end publicado na Vercel (`https://req-202562-t02-tsi-auto-pecas.vercel.app`) e a API no Render conectada ao Supabase (`https://tsi-pecas-api.onrender.com`), sob conexão aferida em **`96,37 Mbps`** (`≥ 10 Mbps`):

| Alvo / Consulta em produção | Rota HTTPS | Requisições (2 usuários) | Mediana (`P50`) | `P95` medido | Maior tempo | Meta (`≤ 3.000 ms`) |
| --- | --- | :---: | ---: | ---: | ---: | :---: |
| Interface publicada (Vercel) | `GET /` | 50 | 29,89 ms | **59,43 ms** | 111,63 ms | Atendida |
| Listagem do catálogo ([US01](requisitos-de-software.md#us01)) | `GET /parts?offset=0&limit=20` | 50 | 258,50 ms | **622,65 ms** | 708,05 ms | Atendida |
| Busca por código ([US04](requisitos-de-software.md#us04)) | `GET /parts/search?code=FLT-100&limit=20` | 50 | 251,29 ms | **360,91 ms** | 470,59 ms | Atendida |
| Busca por veículo ([US04](requisitos-de-software.md#us04)) | `GET /parts/search?brand=Fiat&model=Uno&year=2015&limit=20` | 50 | 245,48 ms | **300,36 ms** | 375,91 ms | Atendida |
| Listagem de vendas ([US16](requisitos-de-software.md#us16)) | `GET /sales?offset=0&limit=20` | 50 | 237,98 ms | **290,15 ms** | 427,78 ms | Atendida |

### 2. Volume máximo declarado (`5.000` peças e `20.000` movimentações, 2 usuários)

Além do teste funcional de entrada e consulta com `5.000` peças realizado pelo integrante responsável, o script reproduzível [`backend/tools/benchmark_part_search.py`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/backend/tools/benchmark_part_search.py) mediu no **PostgreSQL 17** todas as cinco consultas do MVP com **5.000 peças, 15.000 códigos, 15.000 aplicações, 20.000 movimentações e 1.000 vendas** (`200` requisições por rota com `2` usuários simultâneos):

| Consulta medida com volume máximo | Rota HTTP | Requisições (2 usuários) | `P95` medido | Maior tempo | Meta (`≤ 3.000 ms`) |
| --- | --- | :---: | ---: | ---: | :---: |
| Consulta de saldo ([US12](requisitos-de-software.md#us12)) | `GET /parts/{id}/stock-balance` | 200 | **35,15 ms** | 37,34 ms | Atendida |
| Aplicações da peça ([US03](requisitos-de-software.md#us03)) | `GET /parts/{id}/vehicle-applications` | 200 | **46,16 ms** | 60,82 ms | Atendida |
| Listagem do catálogo ([US01](requisitos-de-software.md#us01)) | `GET /parts?offset=…&limit=20` | 200 | **48,55 ms** | 55,35 ms | Atendida |
| Busca combinada ([US04](requisitos-de-software.md#us04)) | `GET /parts/search?…` | 200 | **69,91 ms** | 94,05 ms | Atendida |
| Listagem de vendas ([US16](requisitos-de-software.md#us16)) | `GET /sales?offset=…&limit=20` | 200 | **348,51 ms** | 657,30 ms | Atendida |

- **Observação de escopo:** os relatórios analíticos citados na declaração do `RNF04` pertencem ao `EP04` (evolução futura, fora do recorte do MVP).

---

## RNF05 — Segurança de dados (HTTPS / TLS 1.2+) {#rnf05}

Vínculos: [Registro do RNF05](requisitos-de-software.md#rnf05) · [CP7 — Segurança e integridade dos dados](solucao-e-caracteristicas.md#cp7) · [Issue #83](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/issues/83).

Conforme revisão registrada em `17/11/2026` (MVP sem autenticação), o `RNF05` exige proteção integral do tráfego por **HTTPS com TLS 1.2 ou superior, sem fallback HTTP**. A inspeção ativa nos ambientes operacionais publicados em `30/11/2026` comprovou o atendimento completo:

| Ponto verificado | Front-end publicado (`req-202562-t02-tsi-auto-pecas.vercel.app`) | API publicada (`tsi-pecas-api.onrender.com`) |
| --- | --- | --- |
| **Protocolo e cifra negociados** | `TLSv1.3` (`TLS_AES_128_GCM_SHA256`) | `TLSv1.3` (`TLS_AES_256_GCM_SHA384`) |
| **Certificado X.509** | Google Trust Services (`WR1`, válido até `29/01/2027`) | Google Trust Services (`WE1`, válido até `17/02/2027`) |
| **Tentativa com `TLS ≤ 1.1`** | Recusada no handshake (`SSLError`) | Recusada no handshake (`SSLError`) |
| **Requisição `http://` plana (porta 80)** | `308 Permanent Redirect` para `https://...` (+ `HSTS max-age=63072000`) | `301 Moved Permanently` para `https://...` (sem entrega em HTTP) |
| **Tráfego da aplicação / CORS** | `0` requisições `http://` (*mixed content* ausente) nas 30 verificações em Chrome e Edge | `Access-Control-Allow-Origin` restrito ao domínio HTTPS da Vercel; omitido para origens externas |

- Credenciais do banco (`DATABASE_URL`) permanecem exclusivas do back-end, e falhas de banco retornam HTTP `503` sem expor instruções SQL ou *stack traces* (verificado em `test_rnf02_fault_tolerance.py`).

---

## RNF06 — Backup e recuperação de dados {#rnf06}

Vínculos: [Registro do RNF06](requisitos-de-software.md#rnf06) · [CP7 — Segurança e integridade dos dados](solucao-e-caracteristicas.md#cp7).

### 1. Rotina automatizada implementada

- **Workflow diário:** [`.github/workflows/db-backup.yml`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/.github/workflows/db-backup.yml) agendado para execução diária (`0 6 * * *` UTC / `03h00` BRT) e disparo manual (`workflow_dispatch`), invocando [`backend/tools/backup_restore.py`](https://github.com/mdsreq-fga-unb/REQ-202562-T02-TSI-AutoPecas/blob/main/backend/tools/backup_restore.py).
- **Mecanismo e retenção:** exporta o banco com `pg_dump --format=custom --no-owner --no-acl`, criptografa simetricamente com `gpg --cipher-algo AES256` usando `BACKUP_PASSPHRASE` (rejeitando execução sem secrets configurados) e publica o arquivo `.dump.gpg` via `actions/upload-artifact` com **`retention-days: 30`** (`RPO = 24 h`).
- **Escopo de fotos e arquivos no plano de recuperação:** no incremento atual do MVP, as fotos das peças são armazenadas na coluna binária `parts.photo` (`BYTEA`) dentro do próprio PostgreSQL (`backend/app/models/part.py`), e as planilhas `.xlsx` da `US02` são processadas em memória sem armazenamento em disco ou *Storage* externo. Portanto, **a exportação `pg_dump` inclui integralmente as fotos cadastradas**, não havendo arquivos externos fora do backup nesta versão.

### 2. Resultado do teste de restauração (30/11/2026)

O ensaio automatizado (`uv run python -m tools.backup_restore drill` e `backend/tests/test_backup_restore.py`, integrado ao job PostgreSQL 17 do `app-check.yml`) populou um banco de origem com peças ativas e inativas, foto PNG binária, códigos equivalentes, aplicação veicular, entradas, saída manual, ajuste, venda ativa e venda cancelada, gerou o arquivo `.dump.gpg` (`8.241 bytes`), validou ausência de texto plano e rejeição de senha incorreta, e restaurou os dados em um **banco destino limpo e separado**:

| Indicador verificado | Banco de origem | Banco restaurado | Critério do RNF06 |
| --- | :---: | :---: | --- |
| **Tempo total (exportação + criptografia + restauração + conferência)** | — | **`3,251 s`** | **Atendido** (`RTO ≤ 8 horas / 28.800 s`) |
| Contagem `parts` / `part_codes` / `vehicle_applications` | `3` / `4` / `1` | `3` / `4` / `1` | Igualdade exata das tabelas principais |
| Contagem `stock_movements` / `sales` / `sale_items` | `4` / `2` / `3` | `4` / `2` / `3` | Igualdade exata das movimentações e vendas |
| Saldo da amostra (`FLT-RNF06` / `PST-RNF06` / `INA-RNF06`) | `6` / `4` / `0` | `6` / `4` / `0` | Saldos idênticos ao momento da cópia |
| Foto binária (`GET /parts/{id}/photo`) | PNG íntegro | Byte a byte idêntico | Fotos preservadas na restauração |

- **Configuração em produção:** os secrets `BACKUP_DATABASE_URL` e `BACKUP_PASSPHRASE` já estão configurados no repositório do GitHub; a rotina diária passa a publicar e reter os artefatos por 30 dias assim que o workflow entra na `main` (ou via `workflow_dispatch`).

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
| 1.0 | 30/11/2026 | Consolidação das evidências de verificação dos `RNF01` a `RNF06` (#82). | [Bruno Ferreira](https://github.com/brunnf) |
