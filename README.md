# lftm — marketplace de plugins do Claude Code

## lftm-review

Code review no padrão LFTM, em dois modos:

| Comando | O que faz |
|---|---|
| `/lftm-review:pre-pr` | Revisão local da branch atual contra `develop`, incluindo mudanças não commitadas. Roda build, `dotnet format --verify-no-changes` e Architecture.Tests antes. `--rapido` pula os checks. |
| `/lftm-review:review-prs [owner/repo \| nº]` | Revisa PRs abertos no GitHub com comentários inline, veredito e merge quando aprovado. |

Para um PR específico ("revise o PR 175 e comente inline"), a revisão é **pontual**: só divergências contra o card e o contrato, comentários no formato `**[Alta] Título**` com bloco de sugestão quando a correção é certa, corpo curto e sem merge.

Também funciona em linguagem natural ("revisa minhas mudanças", "posso abrir o PR?")
ou por menção direta: `@agent-lftm-review:code-reviewer`.

O revisor roda como subagente (`code-reviewer`): contexto próprio, sem ferramentas de
edição, e devolve só o relatório. Correção é feita pelo dev na sessão principal.

### Instalação (dev)

```
/plugin marketplace add lftmtech/claude-plugins
/plugin install lftm-review@lftm
```

Pré-requisitos na máquina: `git`, Python 3.10+, SDK .NET do repo, e `gh` autenticado
(só para o modo PR). Para Confluence e Jira, o MCP do Atlassian configurado no Claude
Code (`/mcp`).

### Instalação (org inteira)

Em claude.ai → Organization settings → Claude Code → Managed settings:

```json
{
  "extraKnownMarketplaces": {
    "lftm": { "source": { "source": "github", "repo": "lftmtech/claude-plugins" } }
  },
  "enabledPlugins": { "lftm-review@lftm": true }
}
```

### Config por repositório

Cada repo pode ter `.claude/code-review.md` na `develop` com base, prefixos Jira,
comandos de check, `auto_merge` e **desvios conhecidos**. Modelo do hub-core em
`plugins/lftm-review/skills/code-review-lftm/assets/code-review.hub-core.md`.
