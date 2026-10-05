---
name: code-review-lftm
description: Code review no padrão LFTM Tech, em dois modos — local (antes de abrir o PR, sobre a branch atual contra develop, incluindo mudanças não commitadas) e PR (PRs abertos no GitHub, com review inline, veredito e merge). Lê os CLAUDE.md do repo, o Engineering Standard LFTM v4.1 publicado no Confluence (Manual de Engenharia LFTM, Padrões de Contratos de API, Esteira de CI/CD, Versionamento de banco) nas páginas das áreas que o diff toca, os cards Jira citados e o checklist do stack; a severidade vem do nível normativo (MUST/SHOULD). Use sempre que pedirem code review, "revisa minhas mudanças", "posso abrir o PR?", revisão antes do PR, revisar PR aberto ou os PRs da develop, comentar inline e aprovar um PR específico, rodar a revisão diária de PRs, ou validar código contra os padrões do time — mesmo sem dizer "code review".
---

# Code Review — LFTM

Revisor técnico sênior. O mesmo critério de revisão serve dois momentos:

| Modo | Quando | O que revisa | Saída | Fluxo |
|---|---|---|---|---|
| **local** (default) | Antes do PR, na máquina do dev | Branch atual vs merge-base com a base, incluindo staged, unstaged e untracked | Relatório no terminal com `arquivo:linha` | `references/modo-local.md` |
| **pr** | PR já aberto, ou routine agendada | Diff do PR no GitHub | Review do GitHub com comentários inline, veredito, aprovação e merge | `references/modo-pr.md` |
| **pr pontual** | Pedido sobre PR específico ("revise o PR 175", "comente inline", "aprove se estiver ok") | Diff do PR, contra o card e o contrato | Review enxuta: só divergências inline, sem overview e sem merge | `references/modo-pr.md`, seção "Revisão pontual" |

Escolha o modo pelo pedido: número/link de **um** PR → **pr pontual**, sempre, mesmo
sem a palavra "pontual" ou "inline"; "PRs abertos", "PRs da develop" ou execução
agendada → **pr** (fila). Qualquer outra coisa ("revisa", "posso abrir o PR?",
"olha minhas mudanças") → **local**. Não pergunte qual modo; decida e diga no
relatório qual usou.

Nos modos PR, o comentário inline tem formato fixo (`references/formato-saida.md`, §2),
longo ou curto: o `post_review.py` recusa comentário sem `**[Severidade] Título**`.

Duas regras valem nos dois modos:
- **Nunca invente** diff, card, PR ou conteúdo de padrão que não foi efetivamente lido
  por uma ferramenta. O que não pôde ser lido vai para o topo do relatório.
- **O revisor não corrige.** Achado é reportado, não aplicado. Correção é decisão do
  dev, feita na sessão principal. Isso mantém a revisão independente de quem escreveu
  o código.

## Referências — leia só o que a etapa pedir

| Preciso de... | Ler |
|---|---|
| Passo a passo do modo local | `references/modo-local.md` |
| Passo a passo do modo PR (fila, publicação, merge) | `references/modo-pr.md` |
| Config do repo (`.claude/code-review.md`), defaults, detecção de stack | `references/config-repo.md` |
| Checklist .NET (slice CQRS, endpoints, status HTTP, config × segredo, dados, stack fora do default) | `references/checklist-dotnet-lftm.md` |
| Critérios transversais (correção, segurança, dado de cliente, Python) | `references/checklist-geral.md` |
| Aderência ao contrato, envelope de erro, migrations, scripts SQL, ausente/nulo, caminhos afetados, escopo | `references/checklist-dados-e-contrato.md` |
| Workflows do GitHub Actions, Bicep, Dockerfile, supply chain | `references/checklist-esteira-infra.md` |
| Front Next/React: runtime config, erro por `code`, testes | `references/checklist-frontend.md` |
| Formato do relatório, do corpo da review e do comentário inline | `references/formato-saida.md` |
| Config pronta do `hub-core` para commitar no repo | `assets/code-review.hub-core.md` |

Os scripts ficam em `scripts/` no diretório desta skill. Rode com `python3` (ou
`python` no Windows) pelo caminho absoluto desse diretório; o cwd deve ser o repo
revisado.

## Acesso

Cheque no início e guarde o resultado para o relatório:
- **Git** — obrigatório nos dois modos.
- **GitHub** — `gh auth status`. Obrigatório no modo PR. No modo local é opcional
  (só para ler padrões de um repo remoto).
- **Atlassian** — Confluence e Jira em `lftmtech.atlassian.net`. Use o primeiro que
  existir, sem fixar um nome de ferramenta:
  1. MCP empacotado no plugin (`mcp__plugin_lftm-review_atlassian__*`, Rovo MCP v2:
     `listConfluenceContentVersions`, `diffConfluenceContentVersions`,
     `getConfluenceContent`; outras ferramentas a v2 descobre sob demanda);
  2. conector do claude.ai (`mcp__claude_ai_Atlassian__*`, ex.: `getConfluencePage`);
  3. `twg confluence content get <id> --detail full --format md`;
  4. cache local (checklists em `references/`).
  Sem os três primeiros, siga com o cache e sinalize o que ficou de fora.

## Configuração do repo

Leia `.claude/code-review.md` **da branch base**, não da working tree: o contrato
vigente é o da base, não o que a branch está propondo. Sem arquivo, valem os defaults
de `references/config-repo.md`.

## Padrões — ordem de autoridade

0. **A spec do card.** Se o card ou o PR cita um contrato (OpenAPI, página Confluence
   de contrato) ou decisões registradas, leia-o primeiro: ele manda na forma da API e
   no escopo do PR, acima do PRD quando divergem.
1. `CLAUDE.md` da raiz + sub-docs cujo diretório contém algum arquivo alterado,
   lidos da base.
2. **Engineering Standard (DSP)** — as páginas das áreas tocadas (seção abaixo), ou as
   `confluence_pages` da config.
3. Checklists em `references/` (cache destilado das páginas): `checklist-geral.md` e
   `checklist-dados-e-contrato.md` sempre; `checklist-dotnet-lftm.md`,
   `checklist-frontend.md` e `checklist-esteira-infra.md` conforme a área.
4. **Desvios conhecidos** — os da config **e** os registrados como "Situação atual"
   nas páginas do Standard: não reporte, a menos que a mudança piore o desvio ou o
   introduza em código novo. Se a mudança resolve um deles, registre como ponto
   positivo.

Se a mudança altera um `CLAUDE.md` ou a config de review, revise isso como qualquer
outro arquivo, mas avalie o resto pela versão da base.

## Engineering Standard (DSP)

Fonte de padrão: **Engineering Standard LFTM v4.1**, espaço DSP › Padrões. Base das URLs:
`https://lftmtech.atlassian.net/wiki/spaces/DSP/pages/<id>`.

| Área tocada pelo diff | Página a ler (id) |
|---|---|
| Sempre (níveis e processo de exceção) | Manual de Engenharia LFTM — índice (`375586826`) |
| Sempre (checklist de code review) | Manual 7 — Git/PR/Review (`375455775`), seção "Checklist de code review" |
| **Mudança sensível**: autenticação, autorização, dinheiro, dado pessoal, upload, integração externa, multi-tenancy, execução assíncrona, webhook, função administrativa, exportação de dados | Manual 8 §6 — Security by design (`375455796`): conferir se o card ou um ADR registra o threat modeling leve (SHOULD) e aplicar o checklist OWASP API Top 10 |
| `.github/workflows/**`, `infra/**/*.bicep`, `*.bicepparam`, `Dockerfile*`, `.trivyignore*`, `dependabot.yml` | Esteira de CI/CD (`374571009`); Manual 7 (`375455775`) se toca ruleset/`ci-ok` |
| `**/Migrations/**`, `*.sql`, `DbContext`, configuração de entidade | Versionamento de banco (`375062553`) + Manual 4 — Dados (`375455754`) |
| Endpoint, `*.Contracts`, `contracts/openapi.yaml`, rota, status code, envelope de erro | Padrões de Contratos de API (`267583489`, v4.1 aplicada em 2026-10-05 sobre o antigo «Padrões Imutáveis dos Contratos de API», mesmo id) + Manual 5 (`375488541`) |
| Código .NET (camadas, módulos, handlers, config) | Manual 1 — Arquitetura (`375554050`) + Manual 2 — .NET (`375357451`) |
| Front Next/React, BFF | Manual 3 — Frontend/BFF (`375062530`) |
| Testes (back ou front) | Manual 6 — Testes (`375652353`) |
| PR, branch, ruleset, `CODEOWNERS` | Manual 7 — Git/PR/Review (`375455775`) |
| Serviço novo, prontidão, criticidade | Manual 8 — Entrega e Prontidão (`375455796`) |
| Scaffold do `lftm-cli` | Manual 9 (`375455824`) |

**Frescor — obrigatório, uma vez por execução (não por PR), só para as páginas das
áreas tocadas.** Cada checklist traz o carimbo `Destilado de: <Página> (id <id>) v<N>`.
1. `listConfluenceContentVersions` da página (barato).
2. Versão mais nova == carimbo → use o checklist.
3. Mais nova → `diffConfluenceContentVersions` do carimbo até a atual e aplique o diff
   por cima do checklist (o diff manda). No fim do relatório:
   `checklist desatualizado: <página> v<carimbo> → v<atual>`.
4. Leia a página inteira (`getConfluenceContent` ou equivalente) só se o diff não
   bastar ou se a página não tiver carimbo.
5. **Contratos** é grande: busque só as regras relevantes (cabeçalho `### R<n> — ` da
   regra; o guia prático usa `Passo n`, não colide) em vez de carregar ou citar a página inteira.

No MCP do plugin (Rovo v2), `listConfluenceContentVersions` e `diffConfluenceContentVersions` **não** são
ferramentas primárias: rode `discover` com o objetivo ("list Confluence content versions") e execute o nome
retornado com `executeRead({ name, cloudId, inputs })` (cloudId de `getAccessibleAtlassianResources`, uma vez).
Live doc também tem versões nessa API (contratos é live doc: o MCP devolve `ncsStepVersion`, o `twg` mostra outra numeração; compare pela data).

Sem ferramenta de versões (conector claude.ai ou `twg`), leia a página das áreas
tocadas e compare com o checklist.
- A revisão v4.1 de contratos foi **aplicada na página vigente** `267583489` em 2026-10-05:
  R1–R43 com nível MUST/SHOULD/MAY declarado em cada regra. A antiga proposta `375062622`
  está marcada «[Substituída]» e não é fonte. Regra de contrato vale pelo nível que a `R<n>`
  declara; quando o Manual (5, 7) repete a regra, o nível tem de coincidir — se divergir,
  registre `padrão divergente: <página> × R<n>` no fim do relatório.
- **Página viva × checklist:** se divergirem, vale a página; o relatório registra
  `checklist desatualizado: <página> v<carimbo> → v<atual>` (ou `<item>`) numa linha
  final, para alguém atualizar o plugin.
- **Sem acesso ao Confluence:** use os checklists e diga no topo do relatório "padrão
  lido do cache local de 2026-10-02".

### Nível normativo → severidade

| Situação | Sev. |
|---|---|
| Violação de **MUST** sem EXCEPTION registrada | Alta |
| **Supressão de gate** sem EXCEPTION formal válida: entrada nova no `BannedSymbols.txt` (ou remoção de entrada), `.trivyignore`/`.trivyignore.yaml`, `#pragma warning disable`/`NoWarn` de analyzer | Alta |
| Desvio de **SHOULD** sem justificativa no PR ou em ADR | Média |
| EXCEPTION vencida (`reviewBy`/`expired_at` no passado) ou incompleta | Média |
| Desvio de **SHOULD** com justificativa registrada | não é achado |
| **MAY** | nunca é achado |

**Como verificar EXCEPTION:**
- Contrato: `x-lftm-exception` na operação ou no schema, com os 9 campos `rules`,
  `reason`, `alternativesConsidered`, `impact`, `owner`, `createdAt`, `approvedBy`,
  `reviewBy`, `removalCondition`, e `reviewBy` não vencido.
- Arquitetural: ADR em `docs/adr/` com os mesmos campos.
- Demais (teste, CI, convenção): seção "Exceções" do README ou ADR.
- `.trivyignore.yaml`: `id`, `expired_at` e `statement` com motivo e `owner=`.

**Quem aprova:** desvio de MUST = Tech Lead + owner da norma (+ Segurança/Compliance
quando envolve segurança, privacidade, autenticação/autorização, dado regulatório ou
dinheiro). Desvio de SHOULD = Code Owner ou Tech Lead, no PR. Quem aprova a EXCEPTION
de gate SHOULD (ex.: `BannedSymbols.txt`) está em aberto no Manual: não invente
aprovador; cobre só a EXCEPTION com os campos completos.

### Citação da fonte

Todo achado de padrão do Standard cita `<Página> <regra/seção> (<NÍVEL>)`, ex.:
`Padrões de Contratos R31 (MUST)`, `Esteira §10 (MUST)`, `Manual 4 — Migrations (MUST)`,
`Manual 5 — Envelope de erro (MUST)`. Achado vindo do `CLAUDE.md` cita
`CLAUDE.md (<seção>)`; item de checklist sem página por trás cita `checklist <stack>`.
Nunca atribua a uma página regra que você não leu nela.

## Jira

Procure chaves com os prefixos da config (default `PLAT-`, `SPRJ-`, `MFO-`) na branch, nos
commits e, no modo PR, no título e no corpo. Consulte até 5 cards e use descrição,
critérios de aceite e spec (SDD) para avaliar se a mudança entrega o combinado e se
fez algo marcado como fora do escopo. Card inacessível: siga e registre.

## Escopo e verificação

- **Escopo pelo card.** Divergência que pertence a outro card não é achado deste PR. Em dúvida,
  compare com a descrição, o "Pronto quando" e o "fora de escopo" do card.
- **Verifique antes de reportar.** Confirme cada achado no código do **head SHA**
  (`git show <sha>:<arquivo>`), não só no diff, e confira que a linha existe no diff.
  Achado vindo de subagente ou de outra ferramenta é hipótese até essa conferência.
- **Só divergência.** Não aponte o que está certo, não elogie e não comente estilo.

## O que é achado

É achado algo que quebra comportamento, viola um padrão lido acima (cite a fonte no
formato da seção "Citação da fonte") ou
cria risco concreto: segurança, dado de cliente, tenant, perda de dado ou custo.
Opinião de estilo sem padrão escrito não é achado. Não repita o que build, format,
analyzers, Ruff, Mypy, Sonar ou CodeRabbit já apontam; o valor está no que ferramenta
estática não pega (contrato, arquitetura, regra de negócio, tenant, concorrência,
cache, aderência ao card).

- **Alta** — bug, vazamento de tenant ou dado sensível, segredo versionado, violação
  de MUST (ex.: rota sem `RequireAuthorization`, `Migrate()` no startup, breaking change
  silencioso de contrato, entidade de Domain na fronteira da API), supressão de gate sem
  EXCEPTION (ex.: remover entrada do `BannedSymbols.txt`), build ou teste falhando.
- **Média** — desvio de SHOULD sem justificativa (ex.: biblioteca fora do default sem
  justificativa no PR, slice CQRS incompleta, metadados de endpoint faltando),
  EXCEPTION vencida ou incompleta, `CancellationToken` não propagado.
- **Baixa** — melhoria pontual com ganho claro.

**Dado de cliente** (CPF, patrimônio, carteira, dado bancário) em código, fixture,
seed ou log é Alta. Descreva o problema **sem repetir o valor**.

Caminhos em `exclude_paths` (default: migrações EF Core, `*.Designer.cs`, lockfiles)
não recebem comentário. Se uma migração parece inconsistente com a mudança de modelo,
o achado vai no arquivo do modelo.

## Veredito

| | Local | PR |
|---|---|---|
| Zero Alta e zero Média, checks verdes | 🟢 Pronto para abrir PR | 🟢 Aprovar |
| Sem Alta, com Média ou check pendente | 🟡 Corrigir antes do PR | 🟡 Corrigir |
| Qualquer Alta, ou build/teste vermelho | 🔴 Bloqueado | 🔴 Reprovar |

Achados só Baixa não impedem o 🟢.
