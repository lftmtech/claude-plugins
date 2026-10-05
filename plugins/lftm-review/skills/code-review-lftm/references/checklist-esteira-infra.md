# Checklist — esteira e infra

> Destilado de: Esteira de CI/CD (id 374571009) v3, Manual 1 (id 375554050) v3, Manual 7 (id 375455775) v3 em 2026-10-05. Se a página estiver mais nova que isto, a página manda.

Aplique quando o diff tocar `.github/workflows/**`, `infra/**`, `*.bicepparam`,
`Dockerfile*`, `.trivyignore*` ou `dependabot.yml`. A "Situação atual por repo" (Esteira
§14) é desvio conhecido: não reporte, a menos que a mudança piore ou o introduza em
código novo.

## Workflow (GitHub Actions)

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| `permissions` mínimas: `contents: read` no topo, elevação por job (`id-token: write` só no deploy) | MUST | Esteira §10 | Alta |
| Reusable workflow: `id-token: write` declarado no **job chamador** (`deploy:` com `uses:`); o chamado não eleva | MUST (decorre de §9/§10) | Esteira §10 | Alta |
| `${{ }}` de input, `github.event.*`, branch ou output nunca dentro de `run:` — vai por `env:` e regex ancorada | MUST | Esteira §10 | Alta |
| Toda action pinada por SHA (`uses: owner/action@<sha> # vX.Y.Z`) | MUST | Esteira §10 | Alta |
| `ci-ok` é o único required check, `if: always()`, reprova em `failure`/`cancelled`; nenhum required check que fique `skipped` por `needs` | MUST | Esteira §4 e §10; Manual 7 — Rulesets | Alta |
| Gates (testes, contrato, scans) como `needs` do `ci-ok`; sem `paths-ignore` no nível do workflow | MUST | Esteira §4; Manual 6 | Alta |
| `concurrency` de deploy global por ambiente com `cancel-in-progress: false` | SHOULD | Esteira §10 | Média |
| `timeout-minutes` em todo job | SHOULD | Esteira §10 | Média |
| `CODEOWNERS` cobre `.github/workflows/` e `infra/` | MUST | Esteira §10 | Alta |

## Deploy

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Deploy por digest (`<repo>@sha256:...`), nunca por tag; tag mutável (`latest`) não é usada para deploy | MUST | Esteira §5 | Alta |
| PRD nunca recompila: promove o digest que rodou em HML | MUST | Esteira §5 | Alta |
| Gate por revisão: identifica a revisão pela imagem, lê `runningState` **e** `healthState` (`Unhealthy` reprova), depois smoke `/health/ready` + rota protegida = 401 | MUST | Esteira §6 | Alta |
| Rollback para o digest baseline capturado antes do update | MUST | Esteira §6 | Alta |
| Job `migrate` com `environment:` antes do `az containerapp update`; artefato do mesmo SHA | MUST | Esteira §7 | Alta |
| PRD por push/merge em `main`; `workflow_dispatch` só redeploy/recuperação/break-glass, restrito a `main` | MUST | Esteira §2; Manual 7 | Alta |

## Identidade e segredos

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| OIDC (`azure/login` com `client-id`/`tenant-id`/`subscription-id`); nada de `AZURE_CREDENTIALS`, client secret ou PAT | MUST | Esteira §9 e §12 | Alta |
| FIC por environment (`repo:lftmtech/<repo>:environment:<env>`) | MUST | Esteira §9 | Alta |
| RBAC mínimo: `AcrPush` + `Container Apps Contributor` no app, não `Contributor` no RG | MUST | Esteira §9 | Alta |
| Segredo real escopado ao environment, nunca ao repo; IDs de OIDC como variables | MUST | Esteira §9 | Alta |
| Segredo nunca literal em workflow, Bicep ou `.bicepparam` | MUST | Esteira §9; Manual 1 | Alta |

## Supply chain

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Trivy bloqueia HIGH/CRITICAL **com fix**; sem fix reporta | MUST | Esteira §11; Manual 7 | Alta |
| Entrada nova no `.trivyignore.yaml` com `id`, `expired_at` e `statement` (motivo + `owner=`); sem ignore permanente — é EXCEPTION a gate MUST | MUST | Esteira §11 | Alta se ausente; Média se vencida/incompleta |
| Dependabot (`github-actions`, `nuget`/`npm`, `docker`) e secret scan (gitleaks com versão fixa + checksum) | MUST | Esteira §11 | Alta |
| SBOM gerado da imagem | SHOULD | Esteira §11 | Média |

## Bicep

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| `.bicepparam` nunca fixa imagem de app vivo; parâmetro de imagem sem default | MUST | Esteira §8; Manual 1 — Bicep | Alta |
| Quem declara o Container Apps Environment declara `appLogsConfiguration` | MUST | Manual 1 — Bicep | Alta |
| Role assignment com `guid()` determinístico | MUST | Manual 1 — Bicep | Alta |
| Naming `{abbr}-{produto}[-{componente}]-{hml\|prd}-brs-01` e as 7 tags, centralizados no `main.bicep` | SHOULD | Esteira §8; Manual 1 — Bicep | Média |
| Deploy de infra por workflow próprio com `environment:`; what-if no PR | MUST (workflow) / SHOULD (what-if) | Esteira §8 | Alta / Média |
| `bicepconfig.json` com regras de segurança em `warning`, lint reprovando warning | SHOULD | Esteira §8 | Média |
