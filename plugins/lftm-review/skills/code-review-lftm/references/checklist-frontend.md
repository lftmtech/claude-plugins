# Checklist — frontend (Next/React)

> Destilado de: Manual 3 (id 375062530) v3, Manual 6 (id 375652353) v3, Manual 7 (id 375455775) v3, Esteira (id 374571009) v3 em 2026-10-05. Se a página estiver mais nova que isto, a página manda.

Aplique quando o diff tocar código de front (Next, React, SPA). "Situação atual" do
`lftm-hub` registrada nas páginas é desvio conhecido.

## Runtime config

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Nunca enumerar, serializar ou devolver `process.env` (`return process.env`, spread, `Object.entries`, filtro por prefixo) | MUST | Manual 3 — Configuração em runtime | Alta |
| `PublicRuntimeConfiguration` declarado num módulo único, fonte única do allowlist de `/api/env` e `loadRuntimeEnv`; nenhuma lista duplicada | MUST | Manual 3 — Configuração em runtime | Alta |
| Teste que falha se `/api/env` devolver chave fora do allowlist ou env var não declarada | MUST | Manual 3; Manual 6 — Regras | Alta |
| Nenhum segredo no allowlist (DSN do Sentry do browser entra; auth token do Sentry nunca) | MUST | Manual 3 — Configuração em runtime | Alta |
| Variável de ambiente nova lida em runtime, não em build (sem `NEXT_PUBLIC_*` para valor por ambiente) | MUST | Manual 7 — Frontend | Alta |
| Fail-fast: pública obrigatória ausente faz `/api/env` responder 500, sem fallback para string vazia | SHOULD | Manual 3 — Configuração em runtime | Média |

## Contrato e erros

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Comportamento decidido por `code` do envelope, nunca por `message` | MUST | Manual 3 — Erros de API; Manual 5 | Alta |
| Tipos do payload em `models/` e mocks MSW derivados do contrato OpenAPI | SHOULD | Manual 3 — Estrutura; Contrato e mocks | Média |
| Drift do cliente TS (`gen:api` + `git diff --exit-code`) no CI | SHOULD | Esteira §4 | Média |
| Autorização de dado é do back; esconder botão é UX | MUST | Manual 3 — Autenticação | Alta |
| HTML de API sanitizado antes de `dangerouslySetInnerHTML` | MUST | Manual 3 — Componentes | Alta |

## Testes

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| `pnpm test` (unitário + componente) roda como `needs` do `ci-ok` | MUST | Manual 6 — Frontend | Alta |
| Lógica com ramificação tem teste unitário | MUST | Manual 6 — Frontend | Alta |
| Componente com React Testing Library (loading, vazio, erro, erro por `details[].field`), consulta por papel/rótulo | SHOULD | Manual 6 — Frontend | Média |
| Playwright em poucos fluxos críticos; axe nas telas cobertas | SHOULD | Manual 6 — Frontend | Média |
| Asserção de erro pelo `code`, não pela `message` | SHOULD | Manual 6 — Frontend | Média |

## Qualidade

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Typecheck verde; Biome sem warnings | MUST | Manual 7 — Frontend | Alta |
| Sem `any`; props tipadas | SHOULD | Manual 3 — Componentes | Média |
| Estados de loading, vazio e erro no componente | SHOULD | Manual 3 — Componentes | Média |
| TanStack Query para dado do servidor, Jotai para estado de cliente; sem copiar dado do servidor para átomo | SHOULD | Manual 3 — Estado | Média |
