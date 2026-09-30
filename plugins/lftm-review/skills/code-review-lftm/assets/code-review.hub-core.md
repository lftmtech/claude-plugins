---
base_branch: develop
jira_prefixes: [PLAT, SPRJ]
confluence_pages:
  - https://lftmtech.atlassian.net/wiki/spaces/DSP/pages/267583489/Padr+es+Imut+veis+dos+Contratos+de+API
checklists: [dotnet]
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

## Checklist adicional

- Sub-docs de contrato: `src/Common/CLAUDE.md`, `src/Modules/CLAUDE.md`,
  `src/Modules/Mappi/CLAUDE.md`, `tests/CLAUDE.md`, `infra/CLAUDE.md` — leia os que o
  diff alcançar.
