# Checklist .NET — padrão LFTM

Aplique item a item **só quando o diff tocar a área correspondente**. O `CLAUDE.md`
do repo tem precedência: se ele definir diferente, vale o `CLAUDE.md`, e o item daqui
não vira achado. A coluna de severidade é o default — ajuste se o contexto do PR
tornar o impacto claramente maior ou menor.

## Build e testes (via CI, não comentário inline)

| Item | Sev. |
|---|---|
| Build limpo em Release com warning como erro | Alta |
| `dotnet format` aplicado (check de format verde) | Média |
| Testes verdes, incluindo `Architecture.Tests` | Alta |

Leia do `statusCheckRollup`. Não rode build local a menos que pedido.

## Slice CQRS

| Item | Sev. |
|---|---|
| Uma pasta por caso de uso com Query/Command + Handler + Validator (quando há input) + DTO em `*.Contracts` + `IEndpoint` | Média |
| Handler `sealed`, implementa `IQueryHandler`/`ICommandHandler` do `Common`, retorna `ValueTask<Result<T>>` | Média |
| Zero reflexão em runtime em handler, behavior ou mapper (AOT-safety do Mediator source-gen): nada de `Activator`, `GetType().GetProperty`, `dynamic`, `Assembly.GetTypes` em caminho quente | Alta |
| `CancellationToken` recebido no endpoint e propagado até a chamada EF (`ToListAsync(ct)`, `SaveChangesAsync(ct)`) | Média |

## Fronteira da API

| Item | Sev. |
|---|---|
| Nenhum tipo de Domain/Application no body ou em `Produces<T>` — só tipos de `*.Contracts` | Alta |
| `.RequireAuthorization()` presente | Alta |
| Metadados completos: `WithName`, `WithTags`, `WithSummary`, `Produces` (sucesso e erros) | Média |
| Lista paginada via Gridify — `Skip`/`Take` manual é achado | Média |
| Erro vem do catálogo estático do módulo com `ErrorType` correto; resposta usa o envelope `EndpointResults` | Média |
| Mudança em rota, verbo, status code, nome de campo ou envelope: conferir contra "Padrões Imutáveis dos Contratos de API" | Alta se quebra contrato publicado |

## Cache e dependências ambiente

| Item | Sev. |
|---|---|
| `ICurrentUserService` e similares resolvidos **antes** da factory do `HybridCache` — dentro da factory o escopo pode não ser o do request | Alta |
| Chave de cache isolada por `UserId` (e tenant, quando aplicável) | Alta |

## Multi-tenancy

| Item | Sev. |
|---|---|
| Em módulo gravável, tenant vem só da claim JWT validada `franchise_id` — nunca de header, query string ou rota | Alta |
| Query nova em entidade multi-tenant sem filtro de tenant (explícito ou global) | Alta |

## Dependências

| Item | Sev. |
|---|---|
| Nenhum pacote banido: MediatR, AutoMapper, Moq, FluentAssertions, Swashbuckle, Carter, Controllers tradicionais (`ControllerBase`/`[ApiController]`), Quartz, TUnit | Alta |
| Substitutos esperados: Mediator (martinothamar), Mapperly, NSubstitute, Shouldly, Scalar, Minimal APIs/`IEndpoint`, Hangfire, xUnit v3 | — |
| Versão de pacote só em `Directory.Packages.props`; `Version=` em `.csproj` é achado | Média |

## Estilo com efeito

| Item | Sev. |
|---|---|
| Classe concreta nova não `sealed` sem motivo (herança real) | Baixa |
| DI por primary constructor | Baixa |
| Namespace file-scoped | Baixa (geralmente o `dotnet format` já pega — não duplique) |
| Comentário descreve o quê em vez do porquê | Baixa |

## Testes

| Item | Sev. |
|---|---|
| Handler novo sem teste cobrindo sucesso e ao menos um erro do catálogo | Média se `tests/CLAUDE.md` exigir; senão Baixa |
| Teste usando lib banida (Moq, FluentAssertions, TUnit) | Alta |
| Fixture/seed com dado de cliente real | Alta (ver `checklist-geral.md`) |
