# <span id="3-intervencao-social"></span>Intervenção social {#intervencao-social}


A introdução de um sistema de software em uma organização nunca é um evento puramente técnico; trata-se de uma intervenção sociotécnica que altera práticas cotidianas, fluxos de informação, rotinas de trabalho e a própria dinâmica do negócio. No contexto da TSI Peças — uma microempresa do setor de autopeças operada e administrada diretamente por seu proprietário, Antônio Marcos —, a implantação de uma solução digital de controle de estoque visa apoiar a substituição de práticas manuais consolidadas há anos, apoiadas na memória operacional e em planilhas parciais do Excel.

Essa intervenção busca reestruturar a operação do negócio, visando conferir maior previsibilidade ao estoque e contribuindo para a redução de divergências. Contudo, em uma estrutura de operador único, qualquer atrito ou rigidez tecnológica repercute na capacidade de atendimento ao cliente final e no esforço de trabalho do proprietário. Assim, a engenharia de requisitos mapeia com cuidado tanto os impactos pretendidos quanto os efeitos emergentes e os riscos operacionais, formulando decisões de projeto e requisitos que atuem favorecendo a mitigação de vulnerabilidades e contribuindo para a sustentabilidade da solução.

## <span id="31-impactos-pretendidos"></span>Impactos pretendidos {#impactos-pretendidos}

Os impactos pretendidos representam as mudanças positivas e os ganhos operacionais planejados para o negócio e para o operador:

- **Redução do esforço e do tempo operacional:** visa diminuir o tempo despendido na localização de itens e na consulta de disponibilidade (que hoje pode chegar a 1 hora em casos de dúvidas complexas de aplicação) e no cadastro de novas peças, favorecendo a liberação do proprietário para atividades comerciais e de atendimento.
- **Confiabilidade da informação e mitigação de divergências:** atua contribuindo para mitigar a frequência de divergências entre o estoque físico e o estoque registrado (historicamente ocorrendo de 1 a 2 vezes por mês), visando prevenir perdas de vendas por falta de itens e favorecendo a redução de cancelamentos de pedidos.
- **Proteção da reputação nos canais de venda:** busca diminuir os cancelamentos de pedidos no Mercado Livre — canal que concentra a quase totalidade das vendas da empresa —, contribuindo para preservar os indicadores de reputação exigidos pela plataforma e favorecendo a competitividade da loja.
- **Padronização e centralização da base de conhecimento:** visa estruturar e consolidar dados sobre códigos de fabricantes e aplicações veiculares em uma base organizada, contribuindo para superar a fragmentação do conhecimento hoje disperso em planilhas parciais e anotações informais.
- **Melhoria da dinâmica de trabalho e bem-estar:** visa amenizar o estresse operacional e a sobrecarga de tarefas acumuladas por um operador único, favorecendo uma rotina de trabalho mais previsível e contribuindo para uma gestão mais equilibrada da loja física e dos pedidos remotos.

## <span id="32-efeitos-emergentes-riscos-e-desafios-de-adocao"></span>Efeitos emergentes, riscos e desafios de adoção {#efeitos-emergentes-riscos-e-desafios-de-adocao}

A inserção da ferramenta na rotina diária da TSI Peças pode suscitar desdobramentos não previstos, reações de resistência e novos pontos de vulnerabilidade operacional. Os efeitos emergentes e riscos identificados na dinâmica sociotécnica do cliente compreendem:

| ID | Efeito Emergente / Risco | Descrição do Desafio | Impacto Potencial na Operação |
| :-: | --- | --- | --- |
| <strong id="r01">R01</strong> | **Resistência e sobrecarga por digitação manual** | Sensação de burocratização e aumento do trabalho caso o registro de entradas, vendas e movimentações exija etapas complexas ou formulários extensos. | Abandono do sistema e retorno aos métodos informais caso a ferramenta dispute a atenção do operador durante o atendimento presencial no balcão. |
| <strong id="r02">R02</strong> | **Indisponibilidade de internet ou sistema (loja inoperante)** | Falhas de conexão à internet na loja física ou interrupções temporárias de serviço dos servidores em nuvem onde a aplicação está hospedada. | Dificuldade ou impedimento temporário na consulta de disponibilidade ou registro de baixas em tempo real, gerando potenciais atrasos no balcão ou descompasso transitório de estoque. |
| <strong id="r03">R03</strong> | **Perda ou corrupção de dados** | Incidentes técnicos na infraestrutura, falhas de sincronização no banco de dados ou exclusão acidental de registros pelo usuário. | Perda de integridade da base cadastral de autopeças e do saldo de estoque, gerando desconfiança em relação ao sistema. |
| <strong id="r04">R04</strong> | **Duplicidade temporária (sistema vs. planilhas legadas)** | Manutenção simultânea do controle nas planilhas antigas e no novo software por insegurança ou hábito na fase inicial de transição. | Informações conflitantes entre bases distintas, retrabalho de atualização em dobro e divergência acelerada do saldo real de itens. |
| <strong id="r05">R05</strong> | **Migração incorreta dos registros existentes** | Importação direta de dados das planilhas legadas que contenham duplicidades, códigos incompletos ou estoques desatualizados (~80% das peças antigas ainda não catalogadas formalmente). | Contaminação inicial do banco de dados, propagando dados imprecisos para o novo sistema desde o primeiro dia de operação. |
| <strong id="r06">R06</strong> | **Tratamento inadequado de exceções (cancelamentos, perdas e divergências)** | Dificuldade ou ausência de mecanismos ágeis para reverter baixas quando uma venda for cancelada no Mercado Livre ou quando ocorrer divergência na contagem física de estoque. | Omissão no reajuste do saldo e divergência progressiva entre os dados do sistema e o estoque físico na prateleira. |
| <strong id="r07">R07</strong> | **Assincronia no registro de vendas externas (Mercado Livre)** | Como o MVP não contempla integração automatizada via API com o Mercado Livre, as vendas na plataforma demandam baixa manual por parte do operador. | Atraso no lançamento manual da venda online, criando uma janela de risco na qual a mesma peça pode ser comercializada simultaneamente no balcão. |
| <strong id="r08">R08</strong> | **Dependência de serviços de nuvem e custos futuros** | Utilização de infraestrutura como serviço (Supabase, Vercel, Render) sujeita a limites de planos gratuitos (*free-tier*) e políticas comerciais de terceiros proprietários. | Risco de cobranças imprevistas, bloqueio por limite de tráfego/armazenamento ou lentidão caso os recursos atinjam cotas contratuais. |
| <strong id="r09">R09</strong> | **Descontinuidade de suporte após o encerramento da disciplina** | Conclusão do semestre acadêmico da equipe de desenvolvimento da universidade, cessando o suporte direto e o desenvolvimento evolutivo. | Desamparo técnico do cliente caso surjam falhas críticas, necessidade de correções de bugs ou adaptações futuras de regras de negócio. |
| <strong id="r10">R10</strong> | **Dependência excessiva e perda de autonomia operacional** | Dependência crítica do software para tarefas cotidianas que antes eram conduzidas pelo conhecimento tácito do operador. | Vulnerabilidade da loja a qualquer intercorrência operacional que envolva a utilização de dispositivos eletrônicos. |

## <span id="33-decisoes-de-projeto-e-requisitos-derivados-da-intervencao"></span>Decisões de projeto e requisitos derivados da intervenção {#decisoes-de-projeto-e-requisitos-derivados-da-intervencao}

As decisões abaixo relacionam os riscos da adoção às **12 US do MVP**, aos RNFs
aplicáveis e aos procedimentos de operação. O [catálogo](requisitos-de-software.md#objetivo-do-incremento)
é a referência do recorte; o [cronograma](cronograma-e-entregas.md) mantém períodos,
entregas e validações. Esta seção concentra-se nos efeitos e nas medidas de mitigação.

### <span id="d01"></span>D01 — Confiabilidade de dados e rotinas de backup de infraestrutura (mitigação de R03)
- **Decisão técnica de infraestrutura no MVP:** O plano gratuito do Supabase, adotado no projeto, não realiza backups automáticos, e a recuperação em ponto no tempo (*point-in-time recovery*, PITR) só existe como adicional pago. Por isso, um workflow agendado no GitHub Actions exporta o banco PostgreSQL uma vez por dia, criptografa a cópia com senha e a guarda como artefato do repositório, fora do Supabase e sem custo. A rotina é preparada e a restauração é testada pela equipe na **Sprint 5**, sendo ativada em produção no início da **Sprint 6**, visando permitir a recuperação do ambiente em caso de falhas físicas ou lógicas. O PITR permanece como evolução possível caso o proprietário migre para um plano pago.
- **Requisito não funcional associado:** A rotina é especificada pelo **[RNF06 (Backup e recuperação de dados)](requisitos-de-software.md#rnf06-backup-e-recuperacao-de-dados)**, com cópia diária, retenção de 30 dias, perda máxima de 24 horas (RPO) e recuperação em até 8 horas (RTO). Ela complementa o **RNF02 (Tolerância a falhas de conexão)**, que trata da integridade de cada operação interrompida por falha de rede, enquanto o RNF06 trata da recuperação da base como um todo.
- **Distinção com requisitos de exportação:** O backup é uma rotina técnica de infraestrutura para recuperação de desastres (*disaster recovery*), e não uma tela de usuário. A exportação manual de relatórios em `.xlsx` e PDF (**RF27**) foi classificada na [priorização](priorizacao.md) com Score 1 como **evolução futura (fora do MVP)**. Portanto, a mitigação de perda de dados do MVP não depende de exportações manuais, apoiando-se prioritariamente na resiliência da infraestrutura de banco e nos procedimentos de restauração testados, favorecendo a proteção dos dados da empresa.

### <span id="d02"></span>D02 — Rastreabilidade de movimentações e integridade do saldo (mitigação de R04, R06 e R10)
- **Medida no MVP:** registrar entradas, saídas, ajustes, vendas e cancelamentos pelas [US08](requisitos-de-software.md#us08), [US09](requisitos-de-software.md#us09), [US10](requisitos-de-software.md#us10), [US15](requisitos-de-software.md#us15) e [US16](requisitos-de-software.md#us16), preservando seus efeitos sobre o saldo consultado pela [US12](requisitos-de-software.md#us12).
- **Limite de escopo:** a consulta de histórico ([US13](requisitos-de-software.md#us13)) e seu filtro por período ([US14](requisitos-de-software.md#us14)) permanecem separadas, condicionadas e sem sprint. US14 depende de US13; nenhuma das duas é prometida no MVP.
- **Conferência:** os registros das operações e a conferência física apoiam a identificação de divergências, com menor capacidade de auditoria até a eventual entrega das histórias condicionadas.

### <span id="d03"></span>D03 — Interface para ajustes manuais e reversão de vendas (mitigação de R06 e R07)
- **Decisão técnica:** Inclusão no MVP de operações explícitas e reversíveis para correções de contagem física e cancelamentos de pedidos, visando apoiar a conciliação do estoque diante de imprevistos comerciais.
- **Requisitos funcionais do MVP:** O tratamento de exceções é coberto por:
  - **RF16 (Cancelar venda — no MVP, Sprint 5):** permite ao usuário cancelar uma venda previamente registrada (por exemplo, cancelada no Mercado Livre), favorecendo o retorno automático ao estoque das quantidades baixadas;
  - **RF10 (Registrar ajuste de inventário — no MVP, Sprint 5):** permite ao usuário registrar diferenças físicas de quantidade (positivas ou negativas) com justificativa obrigatória, contribuindo para identificar as razões de perdas ou divergências;
  - **RF09 (Registrar saída manual — no MVP, Sprint 5):** permite registrar saídas de peças que não decorram de venda comercial, registrando data, quantidade e motivo.
- **Observação sobre devoluções:** O requisito **RF11 (Registrar devolução de peça vinculada a uma venda)** recebeu Score 3 e permaneceu **condicionado à capacidade (fora do MVP)**. Operacionalmente, devoluções no balcão durante a operação do MVP serão tratadas pelo cancelamento da venda (**RF16**) ou pelo ajuste de inventário justificado (**RF10**), favorecendo a resolução das exceções sem exigir funcionalidades adicionais fora do MVP.

### <span id="d04"></span>D04 — Redução de etapas e usabilidade para operador único (mitigação de R01 e R07)
- **Decisão de design:** O fluxo de busca e registro de vendas é otimizado para operação rápida, viável diretamente em computadores ou dispositivos móveis no balcão da loja, visando facilitar a rotina diária e contribuindo para a agilidade no atendimento.
- **Requisitos e critérios verificáveis do MVP:**
  - **RF04 (Buscar peça — no MVP, Sprint 4):** localização ágil por código do fabricante, nome, categoria ou aplicação veicular;
  - **RF15 (Registrar venda — no MVP, Sprint 5):** registro direto da venda com identificação obrigatória do canal de origem (Mercado Livre, balcão ou contato direto) e baixa imediata no saldo;
  - **RNF01 (Usabilidade em dispositivos móveis):** conformidade com **WCAG 2.1 AA** em larguras de viewport de 360px a 428px CSS em orientação retrato e, como decisão adicional de projeto para operação por toque, área mínima de **44×44 pixels CSS**, baseada no critério 2.5.5 (nível AAA). A adoção dessa dimensão não exige conformidade com todo o nível AAA. A verificação inclui auditoria automática, avaliação manual e medição dos controles, conforme o [RNF01](requisitos-de-software.md#rnf01-responsividade-da-interface-em-dispositivos-moveis);
  - **RNF04 (Desempenho de resposta):** tempo de resposta **P95 ≤ 3 segundos** para consultas de catálogo e saldo sob conexão mínima de 10 Mbps, contribuindo para a fluidez das pesquisas.

### <span id="d05"></span>D05 — Protocolo de operação degradada e contingência (mitigação de R02)
- **Prática de processo (POP):** Em caso de queda de energia ou interrupção de internet na loja física, adota-se um procedimento operacional padrão simples: o operador utiliza um formulário físico padronizado (*Talonário de Contingência*) para anotar o código do fabricante da peça vendida, o canal e a quantidade, visando manter o controle durante a contingência sem paralisar as vendas.
- **Tratamento no sistema (MVP):** Ao restabelecer a conectividade, o operador registra as vendas acumuladas sequencialmente pelo fluxo normal do **RF15 (Registrar venda)**, favorecendo a regularização gradual e contribuindo para a integridade das transações amparadas pelo **RNF02 (Tolerância a Falhas de Conexão)**.

### <span id="d06"></span>D06 — Carga inicial e importação assistida de planilhas (mitigação de R05)
- **Decisão técnica:** Substituição gradual do cadastro manual de centenas de itens por procedimento automatizado de carga de dados, visando reduzir o tempo de implantação e favorecendo a consistência das informações iniciais.
- **Requisitos funcionais do MVP e procedimento:**
  - **RF02 (Importar peças via planilha — no MVP, Sprint 4):** permite ao usuário selecionar arquivo `.xlsx` de peças, validar os registros e cadastrá-los em lote, sem sobrescrever peças já cadastradas com o mesmo código do fabricante;
  - **Procedimento ensaiado e conferido:** A Sprint 4 realiza o ensaio da importação com uma amostra da planilha atual do proprietário; na **Sprint 6**, a carga real dos cadastros de peças é realizada via RF02, seguida pelo estabelecimento dos saldos iniciais via entrada (**RF08**) e ajuste (**RF10**), com conferência física orientada junto ao proprietário antes do início da operação real, contribuindo para calibrar os dados antes do uso diário. O arquivo da carga é preparado pela equipe, com código do fabricante, nome e categoria (10 grupos do catálogo de peças Volkswagen indicado pelo proprietário), sem códigos repetidos, e o proprietário confere a lista; códigos equivalentes e peças sem código são cadastrados depois ([levantamento de 27/11](../atas/levantamento-dados-loja-27-11-importacao-categorias.md)). Os saldos seguem o procedimento inicial aceito pelo proprietário em 29/11 (entrada nas peças ligadas ao código e ajuste nas demais, na primeira movimentação), e a ligação do restante do estoque aos códigos das peças segue pendente, a ser completada com o proprietário ([complemento de 29/11](../atas/levantamento-dados-loja-29-11.md)).

### <span id="d07"></span>D07 — Implantação gradual alinhada ao cronograma de sprints (mitigação de R04 e R05)
A transição das planilhas para o sistema deve ocorrer com conferência e acompanhamento
do proprietário. O [cronograma oficial](cronograma-e-entregas.md) concentra as datas,
as US por sprint, os responsáveis e as evidências; aqui ficam os cuidados de adoção:

- Demonstrar os incrementos e ensaiar a importação com uma amostra dos dados antes da carga real.
- Conferir os saldos e testar a recuperação do ambiente antes de iniciar o uso diário.
- Acompanhar as primeiras operações e combinar a transição das planilhas, evitando controles paralelos sem reconciliação.

A execução dessas medidas deve ser registrada nas [atas](../atas/index.md) e nas
entregas correspondentes, conforme o planejamento, sem presumir aceite antecipado.

### <span id="d08"></span>D08 — Capacitação, manual simplificado e onboarding visual (mitigação de R01 e R10)
- **Prática de processo e treinamento:** Elaboração de material didático adaptado ao perfil do operador único, visando facilitar o aprendizado prático e contribuindo para uma assimilação natural dos novos fluxos:
  - *Manual em linguagem simples:* Elaboração da versão preliminar na Sprint 5 e entrega da versão finalizada na Sprint 6;
  - *Guia Rápido de Balcão (One-Page):* Folha plastificada com instruções visuais diretas dos fluxos essenciais (busca, venda e ajuste);
  - *Treinamento presencial:* Sessões práticas de simulação na Sprint 5 e acompanhamento assistido no início da Sprint 6 durante a operação real, favorecendo a segurança do operador no uso diário.

### <span id="d09"></span>D09 — Sustentabilidade tecnológica: separação entre código aberto e infraestrutura proprietária (mitigação de R08 e R09)
- **Distinção entre tecnologias abertas e serviços proprietários:**
  - *Tecnologias de desenvolvimento e código-fonte:* A aplicação utiliza linguagens e bibliotecas abertas (React, Python com FastAPI e PostgreSQL). O repositório acadêmico do projeto é público no GitHub sob licença permissiva MIT, visando permitir que o código possa ser auditado, adaptado e mantido no futuro;
  - *Infraestrutura e hospedagem de terceiros (serviços proprietários em plano gratuito):* A hospedagem utiliza plataformas proprietárias operadas em suas camadas gratuitas (*free-tier*): **Vercel** (deploy do front-end), **Render** (deploy do back-end) e **Supabase** (gerenciamento do banco PostgreSQL).
- **Alinhamento com o cliente e transferência de titularidade:**
  - O cliente é formalmente informado de que todo o tráfego de dados entre cliente e servidor deve ser protegido por HTTPS com TLS 1.2 ou superior, conforme o **RNF05**;
  - Na Sprint 6, a equipe finaliza o *Guia de Manutenção* e transfere formalmente a titularidade das contas desses serviços em nuvem (Vercel, Render e Supabase) para o proprietário, favorecendo a autonomia operacional e contribuindo para a continuidade do projeto após o encerramento da disciplina.

## <span id="34-matriz-de-rastreabilidade-riscos-versus-decisoes-e-requisitos"></span>Matriz de rastreabilidade: riscos versus decisões e requisitos {#matriz-de-rastreabilidade-riscos-versus-decisoes-e-requisitos}

A tabela a seguir consolida o mapeamento bidirecional entre os riscos e efeitos emergentes identificados e as decisões, requisitos e práticas de processo formulados no escopo do projeto, visando demonstrar a rastreabilidade entre cada risco, a respectiva decisão vinculada e o status no MVP:

| Efeito Emergente / Risco | Decisão Vinculada | Resposta Formulada | Tipo de Solução | Requisito / Artefato do Escopo | Status no Escopo |
| --- | :---: | --- | :---: | --- | :---: |
| **[R01](#r01)** (Resistência e sobrecarga operacional) | **[D04](#d04)**, **[D08](#d08)** | Interface com múltiplos filtros para operador único e baixa em poucas etapas, visando diminuir o tempo no balcão | Requisito Funcional / RNF | [US04](requisitos-de-software.md#rf04) ([CP1](solucao-e-caracteristicas.md#cp1)), [US15](requisitos-de-software.md#rf15) ([CP3](solucao-e-caracteristicas.md#cp3)), [RNF01](requisitos-de-software.md#rnf01-responsividade-da-interface-em-dispositivos-moveis), [RNF04](requisitos-de-software.md#rnf04-desempenho-de-resposta) | **MVP** |
| **[R02](#r02)** (Indisponibilidade de internet ou sistema) | **[D05](#d05)** | Protocolo de contingência manual (talonário físico) e tolerância a falhas de conexão, visando evitar paradas na operação | Prática de Processo (POP) / RNF | [RNF02](requisitos-de-software.md#rnf02-tolerancia-a-falhas-de-conexao), lançamento posterior via [US15](requisitos-de-software.md#rf15) | **MVP** |
| **[R03](#r03)** (Risco de perda ou corrupção de dados) | **[D01](#d01)** | Rotina diária de backup criptografado fora do Supabase e testes de restauração, contribuindo para a integridade dos dados | Decisão de Infraestrutura / RNF | [RNF06](requisitos-de-software.md#rnf06-backup-e-recuperacao-de-dados), [RNF02](requisitos-de-software.md#rnf02-tolerancia-a-falhas-de-conexao) ([US27](requisitos-de-software.md#rf27) como evolução futura) | **MVP** |
| **[R04](#r04)** (Duplicidade temporária entre sistema e planilhas) | **[D07](#d07)**, **[D02](#d02)** | Implantação gradual articulada por sprints, favorecendo a transição planejada das planilhas para o sistema | Gestão de Produto / Rollout | [Cronograma oficial](cronograma-e-entregas.md) | **MVP** |
| **[R05](#r05)** (Migração incorreta dos registros existentes) | **[D06](#d06)**, **[D07](#d07)** | Importação em lote via planilha com validação prévia de código e ensaio de carga, visando atenuar inconsistências | Requisito Funcional / Prática | [US02](requisitos-de-software.md#rf02) ([CP1](solucao-e-caracteristicas.md#cp1)), [US08](requisitos-de-software.md#rf08), [US10](requisitos-de-software.md#rf10) e conferência física | **MVP** |
| **[R06](#r06)** (Tratamento inadequado de exceções) | **[D03](#d03)** | Comandos para cancelamento de venda e ajuste de inventário justificado, favorecendo a conciliação do estoque | Requisitos Funcionais | [US16](requisitos-de-software.md#rf16) ([CP3](solucao-e-caracteristicas.md#cp3)), [US10](requisitos-de-software.md#rf10) ([CP2](solucao-e-caracteristicas.md#cp2)) ([US11](requisitos-de-software.md#rf11) como condicionado) | **MVP** |
| **[R07](#r07)** (Assincronia nas vendas do Mercado Livre) | **[D04](#d04)**, **[D03](#d03)** | Registro ágil de vendas com canal de origem obrigatório e baixa imediata no saldo, visando prevenir duplicidades | Requisito Funcional | [US15](requisitos-de-software.md#rf15) ([CP3](solucao-e-caracteristicas.md#cp3)) | **MVP** |
| **[R08](#r08)** (Dependência de serviços de nuvem e custos futuros) | **[D09](#d09)** | Arquitetura desacoplada e operação em camadas gratuitas (*free-tier*), contribuindo para a contenção de custos | Decisão Arquitetural | Hospedagem Vercel / Render / Supabase | **MVP** |
| **[R09](#r09)** (Descontinuidade de suporte após o encerramento da disciplina) | **[D09](#d09)** | Repositório público com licença MIT, transferência formal de titularidade e guia de manutenção, favorecendo a autonomia | Prática de Governança / Entrega | Guia de Manutenção e Código Aberto | **MVP** |
| **[R10](#r10)** (Insegurança ou dependência do sistema) | **[D02](#d02)**, **[D08](#d08)** | Consulta de saldo, conferência física e manual didático em linguagem simples, visando dar segurança ao operador | Requisito Funcional / Treinamento | [US12](requisitos-de-software.md#us12) ([CP2](solucao-e-caracteristicas.md#cp2)), Manual do Proprietário; [US13](requisitos-de-software.md#us13) e [US14](requisitos-de-software.md#us14) condicionadas, fora do MVP | **MVP** |

Assim, a intervenção social deixa de ser uma reflexão puramente teórica e passa a direcionar as decisões de engenharia de software, articulando-se com a especificação de requisitos do MVP, o cronograma quinzenal e a arquitetura do sistema TSI Peças.

## Versionamento

| Versão | Data | Descrição | Autor(es/as) |
| :----: | :--: | --- | --- |
| 1.0 | 04/09/2026 | Iniciação do documento | [Thiago Gomes](https://github.com/thgomxs) |
| 1.1 | 07/09/2026 | Preenchimento do tópico 3 e revisão textual | [Leonardo Lopes](https://github.com/LeonardoLopesJr) |
| 1.2 | 28/09/2026 | Correções da issue #5: detalhamento de riscos operacionais, requisitos derivados e matriz inicial | [Leonardo Lopes](https://github.com/LeonardoLopesJr) |
| 1.3 | 11/10/2026 | Ajustes da PR #17: distinção de backup vs exportação, detalhamento de infraestrutura e revisão inicial | [Leonardo Lopes](https://github.com/LeonardoLopesJr) |
| 1.4 | 12/10/2026 | Alinhamento com cronograma do MVP (13 RFs), ajuste de mitigações de escopo, novas colunas na matriz e moderação de termos absolutistas | [Leonardo Lopes](https://github.com/LeonardoLopesJr) |
| 1.5 | 13/10/2026 | Inclusão de links entre riscos, decisões, requisitos e características na matriz de rastreabilidade. | [Thiago Gomes](https://github.com/thgomxs) |
| 1.6 | 04/11/2026 | Remoção da numeração estrutural e ajuste da hierarquia dos títulos, com links estáveis e preservação das âncoras anteriores. | [Thiago Gomes](https://github.com/thgomxs) |
| 1.7 | 10/11/2026 | Substituição de "aproximadamente 99% das vendas" por "a quase totalidade das vendas" em Impactos pretendidos, conforme a issue #44 | [João Melo](https://github.com/jot4-ge) |
| 1.8 | 12/11/2026 | Correção da fundamentação da área de toque na D04: WCAG 2.1 AA mantida e 44×44 pixels CSS como decisão adicional baseada no critério AAA, conforme issue #49. | Equipe |
| 1.9 | 16/11/2026 | Compatibilização do backup com o plano gratuito do Supabase (sem PITR) e vínculo da D01 e do R03 ao novo RNF06 (#49). | [Rodrigo Barbosa](https://github.com/RodrigoCBarbosa) |
| 1.10 | 16/11/2026 | Remoção da referência a autenticação com hash bcrypt na D09, mantendo apenas o tráfego protegido por HTTPS/TLS 1.2+ (RNF05), pois o MVP não tem login. | [João Melo](https://github.com/jot4-ge) |
| 1.11 | 17/11/2026 | Adequação da D09 ao RNF05 revisado, com referência somente à proteção do tráfego por HTTPS com TLS 1.2 ou superior no MVP sem login. | [Thiago Gomes](https://github.com/thgomxs) |
| 1.12 | 29/11/2026 | Detalhamento do procedimento de carga inicial da D06 com as decisões de importação e saldo registradas em 27/11 e 29/11 (issue #84). | [João Melo](https://github.com/jot4-ge) |
