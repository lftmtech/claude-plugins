# Modo PR — PRs abertos no GitHub

Serve para revisão sob demanda de um PR ("revisa o PR 42") e para a routine agendada
("revisa os PRs abertos da develop"). Não existe memória entre execuções: o estado
vive no próprio PR, na marca `<!-- lftm-auto-review sha=... -->` do corpo da review.
Não pergunte nada no meio do fluxo; decida pelos defaults e reporte no fim.

## 1. Repositório

Ordem de resolução:
1. Informado no pedido (`owner/repo`, URL ou caminho) → use.
2. Senão, a pasta atual: `gh repo view --json nameWithOwner -q .nameWithOwner`.
3. Nada resolve → pare e diga que não achou repositório.

Leia a config da base sem mexer na working tree:

```bash
gh api "repos/$REPO/contents/.claude/code-review.md?ref=$BASE" -H "Accept: application/vnd.github.raw"
```

Nunca faça `checkout` na pasta do dev. Se precisar do código do PR em disco, use
`git worktree add` num diretório temporário e remova-o no fim.

## 2. Fila

```bash
python3 <skill>/scripts/pr_queue.py --repo "$REPO" --base "$BASE"   # todos os abertos na base
python3 <skill>/scripts/pr_queue.py --repo "$REPO" --pr 42          # um PR específico
```

Por PR, a saída traz `needs_review`, `reason`, `head_sha`, `last_review_sha`,
`last_review_id`, `is_draft` e `author`, além do `login` do revisor. Um PR entra na
fila quando nunca teve review com a marca, ou quando o head mudou desde a última
(commit novo, rebase ou force-push). A marca é reconhecida de qualquer autor, para
dois devs rodando a skill não duplicarem review.

PR pedido explicitamente é revisado mesmo sem commits novos. Se a base dele não for
a configurada, revise e mencione. Fila vazia → mensagem final curta.

## 3. Padrões

Carregue uma vez por execução, não por PR. Liste os `CLAUDE.md` da base com
`gh api "repos/$REPO/git/trees/$BASE?recursive=1" --jq '.tree[].path | select(endswith("CLAUDE.md"))'`
e leia os que se aplicam aos arquivos de algum PR da fila.

## 4. Revisar cada PR

```bash
gh pr view $N -R "$REPO" --json title,body,headRefName,baseRefName,author,isDraft,commits,files,statusCheckRollup,mergeStateStatus,additions,deletions
gh pr diff $N -R "$REPO"
```

- **CI** — `statusCheckRollup`. Check vermelho é Alta no corpo da review.
- **Re-review** — com `last_review_id`, leia os inline anteriores
  (`gh api repos/$REPO/pulls/$N/reviews/$ID/comments`) e classifique cada achado
  atual como *Novo* ou *Recorrente*. Achado anterior que sumiu vira *Resolvido*.
- **Linhas** — ancore no lado `RIGHT` (arquivo novo), em linha que aparece no diff;
  são as únicas que a API aceita. Linha removida → lado `LEFT`, numeração antiga.

## 5. Evento da review

| Veredito | `event` |
|---|---|
| 🟢 Aprovar | `APPROVE` |
| 🟡 Corrigir | `COMMENT` |
| 🔴 Reprovar | `REQUEST_CHANGES` |

PR em draft ou de autoria do próprio `login` nunca recebe `APPROVE` (o GitHub rejeita
auto-aprovação). O script rebaixa para `COMMENT` e avisa.

## 6. Publicar

```bash
python3 <skill>/scripts/post_review.py review.json   # --dry-run para só validar
```

```json
{
  "repo": "lftmtech/hub-core",
  "pr": 42,
  "commit_id": "<head_sha da fila>",
  "event": "REQUEST_CHANGES",
  "body": "<corpo com a marca na 1ª linha — formato-saida.md>",
  "comments": [
    {"path": "src/Modules/Mappi/Features/GetX/GetXEndpoint.cs", "line": 27, "side": "RIGHT", "body": "**Média** — ..."}
  ]
}
```

O script valida cada âncora contra o diff, move para o corpo o que não é ancorável e,
se a API recusar a review, cai para um comentário único com os achados em lista. Use
o `head_sha` da fila no `commit_id` e na marca: se alguém der push entre a leitura e a
publicação, a review fica presa ao commit lido e a próxima execução revisa de novo.

## 7. Aprovar e completar

Só com veredito 🟢, review `APPROVE` publicada (não rebaixada), e `auto_merge`
ligado na config (default):

```bash
gh pr view $N -R "$REPO" --json mergeStateStatus,isDraft -q '.mergeStateStatus + " " + (.isDraft|tostring)'
# prossiga só com "CLEAN false"
gh pr merge $N -R "$REPO" --$MERGE_METHOD
```

`merge_method` vem da config; sem ela, use o único habilitado no repo ou, havendo
vários, `squash`. `mergeStateStatus` diferente de `CLEAN` → não force, não use
`--admin`; reporte "aprovado, aguardando <motivo>".

## 8. Mensagem final

Formato em `references/formato-saida.md`, seção "Mensagem final do modo PR".
