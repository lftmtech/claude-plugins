# Checklist .NET — padrão LFTM

> Destilado de: Manual 1 (id 375554050) v2, Manual 2 (id 375357451) v2, Manual 4 (id 375455754) v2, Manual 5 (id 375488541) v2, Manual 6 (id 375652353) v2, Manual 7 (id 375455775) v2 em 2026-10-02. Se a página estiver mais nova que isto, a página manda.

Aplique item a item **só quando o diff tocar a área correspondente**. O `CLAUDE.md`
do repo tem precedência: se ele definir diferente, vale o `CLAUDE.md`, e o item daqui
não vira achado. A severidade sai do nível (SKILL.md, "Nível normativo → severidade"):
MUST = Alta, SHOULD sem justificativa = Média. Nível `—` = item local sem página por
trás; vale a Sev. da coluna e a fonte é `checklist .NET`.

## Build e testes (via CI, não comentário inline)

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Build falha em warning (Release, `-warnaserror`) | MUST | Manual 1 — Travas automáticas | Alta |
| `dotnet format --verify-no-changes` verde | SHOULD | Manual 1 — Travas automáticas | Média |
| Testes verdes, incluindo `Architecture.Tests`, como `needs` do `ci-ok` | MUST | Manual 6 — Regras | Alta |
| Integração com banco contra SQL Server real (não SQLite/InMemory) | MUST | Manual 6 — Regras | Alta |

Leia do `statusCheckRollup`. Não rode build local a menos que pedido.

## Slice CQRS

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Uma pasta por caso de uso com Query/Command + Handler + Validator + DTO em `*.Contracts` + `IEndpoint` | SHOULD | Manual 2 — Vertical slice | Média |
| Command com entrada tem validator | MUST | Manual 7 — Checklist de review | Alta |
| Handler `sealed`, implementa `IQueryHandler`/`ICommandHandler` do `Common` (não `IRequestHandler` cru) | SHOULD | Manual 2 — CQRS | Média |
| Evento de domínio despachado **depois** do commit | MUST | Manual 2 — Eventos de domínio | Alta |
| Zero reflexão em runtime em handler, behavior ou mapper (`Activator`, `GetType().GetProperty`, `dynamic`, `Assembly.GetTypes` em caminho quente) | — | checklist .NET | Alta |
| `CancellationToken` recebido no endpoint e propagado até o EF (`ToListAsync(ct)`, `SaveChangesAsync(ct)`) | — | checklist .NET | Média |

## Fronteira da API

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| `.RequireAuthorization()` explícito em toda rota de dado; rota anônima nova é EXCEPTION | MUST | Manual 2 — Endpoints; Manual 5 — Autenticação | Alta |
| Entidade nunca exposta; body e `Produces<T>` só com tipos de `*.Contracts` | MUST | Manual 7 — Arquitetura | Alta |
| Metadados: `WithName`, `WithTags`, `WithSummary`, `Produces` de sucesso e de cada erro | SHOULD | Manual 2 — Endpoints | Média |
| Versão pelo segmento de URL (`[EndpointVersion(n)]`) | MUST | Manual 2 — Endpoints | Alta |
| Lista paginada com teto e ordenação determinística | MUST | Manual 4 — Leitura | Alta |
| Paginação via Gridify (`Skip`/`Take` manual é desvio) | SHOULD | Manual 4 — Leitura | Média |
| Status sai do `ErrorType`, nunca escolhido no endpoint; erro do catálogo `<Operacao>Errors` | MUST | Manual 5 — `AppError` e `ErrorType` | Alta |
| Erro previsível é `Result.Fail(AppError)`, não exceção | SHOULD | Manual 5 — Erros | Média |
| Mudança em rota, verbo, status, campo ou envelope: ver `checklist-dados-e-contrato.md` | — | — | — |

## Status HTTP (convenção da casa)

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| 400 só para corpo ininterpretável (JSON malformado, corpo ausente); 415 para `Content-Type` | MUST | Manual 5 — mapa HTTP | Alta |
| 422 para JSON válido com tipo errado e para validator — **decisão deliberada da casa**; o pipeline normaliza o 400 do binding do ASP.NET Core | MUST | Manual 5 — mapa HTTP; Manual 2 — 400 × 415 × 422 | Alta |
| Teste de pipeline HTTP cobre 400 × 415 × 422 | MUST | Manual 5; Manual 6 — Regras | Alta |
| 422 não é catch-all: estado que impede = 409; permissão = 403; fora do escopo = 404 | MUST | Manual 5 — mapa HTTP | Alta |
| Com `If-Match` adotado: ausente = 428 `concurrency.ifMatchRequired`, divergente = 412 `concurrency.versionMismatch` (adotar ETag é MAY) | MUST na forma | Manual 5; Manual 4 — concorrência | Alta |
| Dependência fora do ar = 503; 504 só para timeout | MUST | Manual 5 — mapa HTTP; Manual 3 — BFF | Alta |

## Configuração × segredo

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Segredo nunca literal em Git, `appsettings*.json`, Bicep, workflow; o Key Vault é a fonte | MUST | Manual 5 — Configuração e segredos | Alta |
| Permitido: KV reference do ACA (`keyVaultUrl`) → env var, ou `AddAzureKeyVault`; proibido: `value` em texto plano no Bicep | MUST | Manual 5 — Configuração e segredos | Alta |
| Config não secreta (URL, timeout, limite) fora do Key Vault, como env var via parâmetro Bicep; App Insights connection string é `RuntimeConfiguration` | SHOULD | Manual 1 e 5 — Configuração | Média |
| Chave obrigatória nova na lista de fail-fast e no runbook no mesmo PR | MUST | Manual 5 — Configuração e segredos | Alta |
| Acesso ao vault por identidade gerenciada (`DefaultAzureCredential`) | MUST | Manual 5 — Configuração e segredos | Alta |

## Observabilidade e health

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| `traceId` do envelope e dos logs = `Activity.Current.TraceId` (W3C); sem identificador técnico paralelo | MUST | Manual 5 — Rastreamento | Alta |
| Log por template com propriedades nomeadas, nunca `$""`; sem PII nem segredo | MUST | Manual 5 — Logs estruturados | Alta |
| `SendDefaultPii = false` no Sentry | MUST | Manual 5 — Sentry | Alta |
| `/health/live` (sem dependência) e `/health/ready` (dependências críticas) como probes | MUST | Esteira §6 | Alta |

## Dados (EF Core)

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| SQL sempre parametrizado, inclusive Dapper e `FromSqlRaw` | MUST | Manual 4 — Regra de ouro | Alta |
| Um `DbContext` por módulo; contexto adicional só com motivo arquitetural em ADR | SHOULD | Manual 4 — `DbContext` por bounded context | Média |
| Dado de outro owner: `DbContext` read-only com `SaveChanges` lançando exceção; sem migration contra base externa | MUST | Manual 4 — Dado legado de outro owner | Alta |
| Módulo dono do seu schema; nenhum join entre ownerships | MUST | Manual 4 — `DbContext` por bounded context | Alta |
| Nunca `Database.Migrate()` no startup em HML/PRD | MUST | Manual 4 — Migrations; Banco §1 | Alta |
| Handler não chama `SaveChanges` de outro módulo | MUST | Manual 4 — Transação | Alta |
| `AsNoTracking` e projeção direta para DTO em leitura; sem N+1 | SHOULD | Manual 4 — Leitura | Média |
| Dapper fora de módulo de negócio; uso novo com ADR | SHOULD | Manual 4 — Regra de ouro | Média |

## Cache e multi-tenancy

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Chave de cache isolada por usuário (e tenant) quando o dado depende de escopo | MUST | Manual 7 — Performance | Alta |
| `ICurrentUserService` e similares resolvidos **antes** da factory do `HybridCache` | — | checklist .NET | Alta |
| Tenant/escopo vem só da claim JWT validada (`franchise_id`) — nunca de header, query ou rota; query só restringe | MUST | Manual 4 — tenant; Manual 5 — Autenticação | Alta |
| Query nova em entidade multi-tenant sem filtro de tenant (explícito ou global) | MUST | Manual 4 — tenant | Alta |

## Stack e dependências

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Biblioteca fora do default (MediatR, AutoMapper, Moq, FluentAssertions, Swashbuckle, Carter, Controllers, Quartz, TUnit, Blazor) **sem justificativa** no PR/ADR — fora do default ≠ proibido | SHOULD | Manual 2 — Stack fora do default | Média |
| Versão com licença comercial sem licença contratada: MediatR ≥ 13, AutoMapper ≥ 15, FluentAssertions ≥ 8 | MUST | Manual 2 — Stack fora do default | Alta |
| Entrada removida/adicionada no `BannedSymbols.txt`, `#pragma warning disable` ou `NoWarn` de analyzer sem EXCEPTION formal | Supressão de gate | Manual 1 — Travas; Manual 2 | Alta |
| Defaults: Mediator (martinothamar), Mapperly, NSubstitute, Shouldly, Scalar, Minimal APIs/`IEndpoint`, Hangfire, xUnit v3 | SHOULD | Manual 2 | — |
| Versão de pacote só em `Directory.Packages.props`; `Version=` no `.csproj` (NuGet `NU1008`) | SHOULD | Manual 4 — CPM | Média |
| Módulo não referencia `Domain`/`Application`/`Infrastructure`/`Contracts` de outro | MUST | Manual 1 — Fronteiras entre módulos | Alta |

## Estilo com efeito

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Classe concreta nova não `sealed` sem motivo (herança real) | SHOULD | Manual 2 — Nomenclatura | Baixa |
| DI por primary constructor | SHOULD | Manual 2 — C# moderno | Baixa |
| Namespace file-scoped | SHOULD | Manual 2 — C# moderno | Baixa (o `dotnet format` costuma pegar — não duplique) |
| Comentário descreve o quê em vez do porquê | — | checklist .NET | Baixa |

## Testes

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| Handler novo sem teste cobrindo sucesso e ao menos um erro do catálogo | — | `tests/CLAUDE.md` | Média se `tests/CLAUDE.md` exigir; senão Baixa |
| Regra de arquitetura nova sem fitness test, quando verificável por código | MUST | Manual 6 — Regras | Alta |
| Teste com Moq ou FluentAssertions < 8 sem justificativa | SHOULD | Manual 6 — Ferramentas | Média |
| Fixture/seed com dado de cliente real | MUST | `checklist-geral.md` | Alta |
