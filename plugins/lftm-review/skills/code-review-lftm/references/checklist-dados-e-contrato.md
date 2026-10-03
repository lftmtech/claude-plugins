# Checklist — dados, contrato e escopo

> Destilado de: Padrões de Contratos de API vigente (id 267583489) v21, proposta v4.1 (id 375062622) v2, Manual 4 (id 375455754) v2, Manual 5 (id 375488541) v2, Manual 7 (id 375455775) v2, Versionamento de banco (id 375062553) v2, Esteira (id 374571009) v2 em 2026-10-02. Se a página estiver mais nova que isto, a página manda.

Critérios que linter e testes de unidade raramente pegam. Valem para qualquer stack e
são o mínimo de toda revisão de PR que toca persistência, contrato ou migração.
Cada item vira achado só com divergência verificada; o que está certo não é comentado.

**Contrato: o vigente 267583489 manda.** Regra marcada "proposta" só existe na proposta
v4.1 (aguardando aprovação do João Sousa): no máximo **Baixa**, citando "(proposta v4.1,
aguardando aprovação)". Onde o Manual ou a Esteira já publicam a regra, vale o nível
dessas páginas, e a fonte primária é a página publicada (`Manual 5 — Envelope (MUST) · R29`).

## Aderência à spec
Spec = o contrato citado no card ou no PR (OpenAPI, página Confluence), depois o PRD e
as decisões registradas. Confira:
- nome de campo, valor e casing de enum, tipo, nulabilidade e default;
- status HTTP e envelope de erro (tabela abaixo);
- opcional × obrigatório: o que a spec chama de opcional não pode lançar quando ausente.

## Regras de contrato

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Envelope de erro `{ "error": { code, message, details[{field,code,message}], traceId } }`, inclusive 401/403 do middleware | MUST | Manual 5 — Envelope de erro · R29 | Alta |
| `code` estável `recurso.camelCase`; mudança de `code` é breaking | MUST | Manual 5 — Envelope de erro; Manual 7 · R29 | Alta |
| Status: 400 ininterpretável · 415 content-type · 422 JSON válido fora do tipo/schema e validator (decisão da casa) · 409 estado · 412/428 `If-Match` | MUST | Manual 5 — mapa HTTP · R31 | Alta |
| ETag/`If-Match` só onde há lost update real; adotar é MAY (nunca achado por ausência); a forma 412/428 é MUST quando adotado | MAY / MUST na forma | Manual 4 e 5 · R37 | Alta só na forma |
| Breaking change nunca silencioso: reflete no `openapi.yaml` e é sinalizado | MUST | Manual 7 — Erros e contrato · R39 | Alta |
| `contracts/openapi.yaml` no repo é a fonte; Spectral + `oasdiff breaking` (+ drift do documento gerado) rodam como `needs` do `ci-ok` | SHOULD (gate default); `ci-ok` único = MUST | Esteira §4 e §12 · R34/R36 | Média |
| `traceId` = `Activity.Current.TraceId` (W3C) | MUST | Manual 5 — Rastreamento · R42 | Alta |
| Data de calendário como `yyyy-MM-dd` | MUST | Contratos vigente R15 | Alta |
| Data de calendário com `type: string, format: date` no OpenAPI; `date-time` só com hora/fuso | — | R15 (proposta v4.1, aguardando aprovação) | Baixa |
| `meta` sempre objeto: `{}` quando vazio, nunca `null` | — | R25/R26 (proposta v4.1, aguardando aprovação) | Baixa |
| Contrato com `x-lftm-exception` sem os 9 campos ou com `reviewBy` vencido | EXCEPTION | Manual — Processo de exceção | Média |

## Persistência
- **Valor canônico gravado:** o casing e o formato que a coluna usa (`'AAI'`, não `Aai`).
  Conversor do ORM e SQL cru (EF × Dapper) precisam gravar e ler o mesmo valor.
- **`NULL` explícito × `DEFAULT` × `NOT NULL`:** parâmetro nulo no INSERT não aciona o
  `DEFAULT` e quebra a coluna `NOT NULL`. Confira todo caminho que cria a linha.
- **Backfill do legado:** linhas antigas têm o valor que a spec manda, e a consulta
  "sem filtro" não vira predicado (`all` ≠ `IN (...)`).

## Migrations e scripts SQL

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Gate `dotnet ef migrations has-pending-model-changes` em todo repo com migrations | MUST | Banco §2.2; Esteira §4 | Alta |
| SQL bruto em `migrationBuilder.Sql(...)` sempre idempotente (`IF ... IS NULL`, `EXEC(N'...')`) | MUST | Banco §2.1; Manual 4 — Migrations | Alta |
| Mudança destrutiva segue expand/contract (remoção em release posterior) | MUST | Banco §1; Manual 4 — Migrations | Alta |
| `Down` não é plano de rollback de PRD; correção é migration para frente | MUST | Banco §2.4 | Alta |
| Lock `sp_getapplock` em `__EFMigrationsLock`, `@LockOwner = 'Session'`, acquire + migrations + release na mesma conexão | MUST | Banco §2.3 | Alta |
| `sqlcmd -b` (sem ele o `THROW` sai com exit 0) | MUST | Banco §2.3 | Alta |
| Migration aplicada por job próprio antes do `containerapp update`; nunca no startup | MUST | Esteira §7; Banco §1 | Alta |
| Migration do módulo com `--context` explícito; history table no schema do owner | SHOULD | Manual 4 — Migrations | Média |

Scripts SQL manuais, além disso:
- Idempotentes: rodar duas vezes não falha nem duplica.
- UP e DOWN não podem estar ativos no mesmo arquivo: executar o script desfaz a mudança.
- Cobrem todas as tabelas e réplicas afetadas (views blue/green, tabelas espelho).
- Quem aplica é manual por ambiente? Então o script é a fonte, não a migração do ORM.

## Ausente, nulo e preservar
- PUT/PATCH com campo omitido **preserva** o valor atual; não zera nem lança.
- Campo opcional tem default definido na spec e aplicado no servidor.
- Valor inválido de enum ou binding responde o status da spec dentro do envelope, não o
  erro padrão do framework.

## Caminhos que passam pela mudança
Mudança de schema ou de contrato afeta quem não foi tocado: cadastro manual, importação
por planilha, importação por posição, clone, jobs. Liste os criadores da entidade e
confira cada um.

## Escopo e PRs vizinhos
- O que o PR deveria entregar vem do card (descrição, "Pronto quando", fora de escopo).
  Divergência que é de **outro card** não é achado deste PR.
- Mesmo arquivo, enum ou migração criado em dois PRs de branches separadas: aponte o
  conflito e a ordem de merge no PR que chega depois.
