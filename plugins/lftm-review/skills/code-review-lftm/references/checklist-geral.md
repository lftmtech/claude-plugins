# Checklist transversal — qualquer stack

> Destilado de: Manual de Engenharia LFTM — índice (id 375586826) v2, Manual 3 (id 375062530) v2, Manual 4 (id 375455754) v2, Manual 5 (id 375488541) v2 em 2026-10-02. Se a página estiver mais nova que isto, a página manda.

Vale para todo PR. É o que distingue uma review útil de um linter caro: foco em
comportamento e risco, não em forma.

## Correção

- A mudança faz o que o título, o corpo e o card Jira dizem? Algo do card ficou de
  fora, ou o PR fez algo que o card marca como fora do escopo? (SDD: a spec manda.)
- Caminhos de erro: exceção engolida, `null` não tratado, retorno de sucesso em falha
  parcial, retry sem idempotência.
- Concorrência: estado compartilhado mutável, `async void`, `.Result`/`.Wait()`,
  job Hangfire que pode rodar duas vezes sem guarda.
- Dados: `UPDATE`/`DELETE` sem `WHERE` restritivo, N+1 dentro de loop, carga sem
  paginação em tabela que cresce.

## Invariantes do Engineering Standard

| Item | Nível | Fonte | Sev. |
|---|---|---|---|
| SQL sempre parametrizado — nada de concatenar entrada, inclusive Dapper e `FromSqlRaw` | MUST | Manual 5 — Invariantes; Manual 4 | Alta |
| Autorização no backend: toda decisão de acesso no servidor; esconder botão no front não é controle | MUST | Manual 5 — Invariantes | Alta |
| Nenhum segredo versionado (código, `appsettings*.json`, workflow, Bicep, PR, log) | MUST | Manual 5 — Invariantes | Alta |
| Front decide por `code` do erro, nunca pela `message` | MUST | Manual 5 — mapa HTTP; Manual 3 | Alta |
| Log sem PII nem segredo | MUST | Manual 5 — Logs estruturados | Alta |

## Segurança e compliance (afiliada BTG)

- **Dado de cliente real** (CPF, patrimônio, carteira, dados bancários) em código,
  teste, seed, fixture, log ou mensagem de erro → Alta. No comentário, descreva o tipo
  do dado e o arquivo; **não repita o valor**.
- Log estruturado com payload inteiro de request/response que pode conter dado sensível.
- Segredo, connection string com senha ou token no código ou em `appsettings*.json`
  versionado — o Key Vault é a fonte (Manual 5 — Configuração e segredos (MUST)).
- Envio de dado de cliente para serviço externo não homologado (API de terceiro nova,
  telemetria nova com payload, LLM externo).
- Endpoint ou função nova sem autenticação/autorização explícita.
- Permissão Azure/IaC mais ampla que o necessário (role `Owner`/`Contributor` onde
  `Reader` ou role específica bastaria) — least privilege é requisito, não preferência.

## Python (pipelines, scripts, ML)

Sem checklist Python dedicado: o `CLAUDE.md` do repo manda. Na falta dele, olhe só:
- tipagem em funções públicas novas (o Mypy do CI pega o resto);
- exceções genéricas (`except Exception: pass`) escondendo falha de pipeline;
- I/O de rede sem timeout;
- pipeline Databricks → as regras da skill `pipeline-lftm` (idempotência por MERGE,
  colunas de auditoria, quarentena) são a referência; cite-as em vez de reinventar.

## O que não comentar

- O que o CI já reporta (format, analyzers, Ruff, Mypy, Sonar, Semgrep, Gitleaks,
  CodeRabbit): se o check falhou, é um achado no corpo; não replique linha a linha.
- Preferência pessoal sem padrão escrito por trás.
- Código não alterado pelo PR, exceto quando a mudança o quebra ou quando o PR
  deveria tê-lo alterado junto (ex.: contrato mudou e o consumidor não).
- Desvios conhecidos listados na config do repo.
