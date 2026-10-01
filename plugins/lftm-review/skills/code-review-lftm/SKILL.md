---
name: code-review-lftm
description: Code review no padrão LFTM Tech, em dois modos — local (antes de abrir o PR, sobre a branch atual contra develop, incluindo mudanças não commitadas) e PR (PRs abertos no GitHub, com review inline, veredito e merge). Lê os CLAUDE.md do repo, a página Confluence "Padrões Imutáveis dos Contratos de API", os cards Jira citados e o checklist do stack. Use sempre que pedirem code review, "revisa minhas mudanças", "posso abrir o PR?", revisão antes do PR, revisar PR aberto ou os PRs da develop, comentar inline e aprovar um PR específico, rodar a revisão diária de PRs, ou validar código contra os padrões do time — mesmo sem dizer "code review".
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
| Checklist .NET (slice CQRS, endpoints, cache, deps banidas, multi-tenancy) | `references/checklist-dotnet-lftm.md` |
| Critérios transversais (correção, segurança, dado de cliente, Python) | `references/checklist-geral.md` |
| Aderência ao contrato, persistência, scripts SQL, ausente/nulo, caminhos afetados, escopo | `references/checklist-dados-e-contrato.md` |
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
- **Atlassian** — ferramentas MCP do Atlassian (Rovo ou MCP) para Confluence e Jira em
  `lftmtech.atlassian.net`. Sem elas, siga e sinalize o que ficou de fora.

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
2. Páginas Confluence da config (default: Padrões Imutáveis dos Contratos de API,
   page id `267583489`) — aplique quando o diff tocar contrato de API: endpoint, DTO
   em `*.Contracts`, OpenAPI, rota, status code ou envelope de erro.
3. `references/checklist-dotnet-lftm.md` para repo .NET; `references/checklist-geral.md` e
   `references/checklist-dados-e-contrato.md` sempre.
4. **Desvios conhecidos** da config: não reporte, a menos que a mudança piore o desvio
   ou o introduza em código novo. Se a mudança resolve um deles, registre como ponto
   positivo.

Se a mudança altera um `CLAUDE.md` ou a config de review, revise isso como qualquer
outro arquivo, mas avalie o resto pela versão da base.

## Jira

Procure chaves com os prefixos da config (default `PLAT-`, `SPRJ-`) na branch, nos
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

É achado algo que quebra comportamento, viola um padrão lido acima (cite a fonte) ou
cria risco concreto: segurança, dado de cliente, tenant, perda de dado ou custo.
Opinião de estilo sem padrão escrito não é achado. Não repita o que build, format,
analyzers, Ruff, Mypy, Sonar ou CodeRabbit já apontam; o valor está no que ferramenta
estática não pega (contrato, arquitetura, regra de negócio, tenant, concorrência,
cache, aderência ao card).

- **Alta** — bug, vazamento de tenant ou dado sensível, segredo, dependência banida,
  tipo de Domain/Application na fronteira da API, quebra de contrato imutável, build
  ou teste falhando.
- **Média** — violação de padrão sem risco imediato: slice CQRS incompleta, erro fora
  do catálogo, `CancellationToken` não propagado, metadados de endpoint faltando.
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
