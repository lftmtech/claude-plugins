---
base_branch: develop
jira_prefixes: [PLAT, SPRJ, MFO]
checklists: [dotnet, esteira]
exclude_paths: ["**/Migrations/**", "**/*.Designer.cs", "**/packages.lock.json"]
auto_merge: true
merge_method: squash
build_command: dotnet build Hub.slnx -c Release -warnaserror
format_command: dotnet format Hub.slnx --verify-no-changes
---

<!--
Commitar em lftmtech/hub-core como `.claude/code-review.md` (branch develop).
Lido pela skill code-review-lftm (plugin lftm-review) a partir da base. Quando um item de tech debt for
resolvido, remova-o daqui no mesmo PR que o resolve.
Sem `confluence_pages`: vale o default, o Engineering Standard por área tocada; para contrato,
Padrões de Contratos de API (vigente 267583489).
-->

## Desvios conhecidos

Tech debt já catalogado no roadmap. Não reportar como achado novo, a menos que o PR
piore o desvio ou o introduza em código novo. Se o PR analisado é a tarefa que resolve
um destes itens, registre como ponto positivo no corpo da review.

- **Mapperly** ainda não é usado em nenhum mapper real; projeção direta em LINQ é aceitável hoje.
- **`IApplicationDbContext` / `IUnitOfWork`** ainda não existem — chegam com o primeiro módulo gravável.
- **`UpdateAuditableInterceptor`** registrado mas não anexado ao DbContext.
- **Filtros de tenant** (`ApplyGlobalQueryFilters`) ainda não invocados.
- **Endpoints do módulo `CorporateTools`** não são `sealed` (só os handlers são travados).
- **`ApiResults.Problem` legado** em 11 call sites; migração para `EndpointResults` é oportunista. Call site novo com `ApiResults.Problem` é achado.

### Registrados como "Situação atual" no Engineering Standard

Mesma regra: endpoint ou código **tocado** pelo PR deve alinhar; desvio intocado não é achado.

- **`traceId` vem do `X-Correlation-Id`** (Guid v7), não do trace W3C `Activity.Current.TraceId` (Manual 5 — Rastreamento; R42).
- **`/health` sem checks**, sem `/health/live` nem `/health/ready` (Manual 5 — Health checks; Esteira §6).
- **Dependência fora do ar responde 504** (`ErrorType.Unavailable`); o padrão é 503, e 504 só para timeout (Manual 5).
- **Erro fora do envelope unificado:** `details` como `string[]` (`"campo: mensagem"`) e quatro estilos de `code` (`Authorization.Forbidden`, `corporate_tools.iara_issue_not_found`, `PEN-003`, `validation.bad_request`) (Manual 5 — Envelope; R29).
- **422 de binding só no grupo da Home**; fora dela, tipo errado e JSON malformado saem 400 com o mesmo `code` (Manual 5 — mapa HTTP).
- **Toda configuração no Key Vault**, inclusive as 5 URLs base não secretas (Manual 1 e 5 — Configuração × segredo).
- **`Sentry:Dsn` e `Jwt:Issuer`/`Jwt:Audience` fora do fail-fast** (`RequiredConfiguration`) — dívida de segurança; chave nova continua tendo de entrar na lista (Manual 5).
- **BannedApiAnalyzers em warnings-first** (RS0030/RS0031 não quebram o build) (Manual 1 e 2). Entrada nova ou removida no `BannedSymbols.txt` continua sendo supressão de gate.
- **Sem `contracts/openapi.yaml` versionado** (code-first; Spectral/oasdiff não rodam) (Manual 7; R34/R36).

## Checklist adicional

- Sub-docs de contrato: `src/Common/CLAUDE.md`, `src/Modules/CLAUDE.md`,
  `src/Modules/Mappi/CLAUDE.md`, `tests/CLAUDE.md`, `infra/CLAUDE.md` — leia os que o
  diff alcançar.
