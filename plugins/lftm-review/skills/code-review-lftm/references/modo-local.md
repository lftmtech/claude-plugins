# Modo local — revisão antes do PR

Roda na máquina do dev, no terminal ou no app desktop, sobre o repositório da pasta
atual. Revisa o que o PR **vai** conter: commits da branch + staged + unstaged +
untracked, contra o merge-base com a base. Não publica nada, não deixa marca e não
precisa do GitHub.

## Parâmetros reconhecidos no pedido

| Pedido contém | Efeito |
|---|---|
| `--base X`, "contra a main" | Base diferente da default `develop` |
| `--rapido`, "sem build", "só o diff" | Pula os checks (build, format, testes) |
| `--full`, "com todos os testes" | Roda também `test_command` da config ou `dotnet test <sln>` completo |
| `--repo <caminho>` | Revisa outro repo local (faça `cd` nele antes do script) |

## 1. Contexto

```bash
python3 <skill>/scripts/local_context.py --base develop
```

O JSON devolve `branch`, `base_ref`, `merge_base`, `commits_ahead`,
`has_uncommitted`, `totals`, `files[]` (status, `changed_lines` no arquivo novo,
`excluded`), `jira_keys`, `stack`, `claude_md` (os que se aplicam, lidos da base),
`config_in_base` (conteúdo cru de `.claude/code-review.md` na base, ou `null`),
`suggested_checks` e `warnings`.

- Se `config_in_base` define `base_branch` diferente de `develop`, rode o script de
  novo com `--base` correto antes de seguir.
- Se `jira_prefixes` da config difere do default, rode com `--jira-prefixes`.
- Aplique `exclude_paths` da config por cima do `excluded` do script.
- Sem mudanças (`files` vazio) → relatório de uma linha e fim.

## 2. Checks (a menos que `--rapido`)

Use `build_command`, `format_command` e `test_command` da config quando existirem;
senão, `suggested_checks`. Rode em sequência e pare no primeiro que falhar por
compilação: não há sentido rodar testes sobre build quebrado.

Guarde só o essencial de cada check: status, duração aproximada e as primeiras
mensagens de erro com `arquivo(linha)`. A saída completa de build fica no seu
contexto, não no relatório.

Restrições:
- `dotnet format` **sempre** com `--verify-no-changes`. Sem isso ele reescreve os
  arquivos do dev.
- Nada de `git stash`, `checkout`, `reset`, `commit`, `clean` ou `push`. O estado do
  repo é do dev.
- Check que precisa de infraestrutura indisponível (banco, Service Bus) e falha por
  isso: registre como "não executado — motivo", não como falha do código.

Build ou teste falhando é Alta e entra no relatório com os erros, sem comentário por
linha para cada warning.

## 3. Padrões e Jira

Siga a seção "Padrões" do SKILL.md usando `claude_md` do script. Leia cada um da base:
`git show <base_ref>:<caminho>`. Leia o Confluence e os cards de `jira_keys`.

## 4. Revisar

Para cada arquivo não excluído:
- `modified`/`renamed`: `git diff <merge_base> -- <path>`. Leia o arquivo inteiro só
  quando o diff sozinho não basta para entender o efeito da mudança.
- `untracked`/`added`: leia o arquivo inteiro.
- `deleted`: verifique se algo ainda referencia o que foi removido (`grep`).

Arquivos untracked entram na revisão porque vão para o PR se o dev der `git add .`.
Se algum parece não pertencer à mudança (dump, `.env`, arquivo de teste solto),
aponte isso como achado.

Cada achado precisa de um `arquivo:linha` que exista no arquivo atual. Use
`changed_lines` para confirmar que a linha pertence à mudança. Um achado em linha
não alterada só vale quando a mudança o torna um problema, e o relatório diz isso.

## 5. Relatório

Formato em `references/formato-saida.md`, seção "Relatório local". O caminho
`arquivo:linha` sai relativo à raiz do repo, porque terminal e VS Code transformam
esse formato em link clicável.

Termine no relatório. Não aplique correções e não ofereça aplicá-las; a sessão
principal decide isso com o dev.
