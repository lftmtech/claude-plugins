# lftm — marketplace de plugins do Claude Code

| Plugin | Para quê |
|---|---|
| [`lftm-review`](#lftm-review) | Code review contra o Engineering Standard LFTM (local e PRs) |
| [`lftm-a11y`](#lftm-a11y) | Auditoria de acessibilidade de telas React |
| [`lftm-structure`](#lftm-structure) | Auditoria de estrutura de pastas, nomenclatura e aliases tsconfig em projetos front-end |

## lftm-review

Code review contra o **Engineering Standard LFTM v4.1** (DSP › Padrões: Manual de Engenharia
LFTM, Padrões de Contratos de API, Esteira de CI/CD, Versionamento de banco). Lê só as páginas
das áreas que o diff toca, confere se estão mais novas que os checklists do plugin e dá a
severidade pelo nível da regra (MUST sem EXCEPTION = Alta; SHOULD sem justificativa = Média).
Todo achado de padrão cita página, regra e nível. Dois modos:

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
(só para o modo PR).

### Acesso ao Confluence

O plugin empacota o MCP remoto do Atlassian (`.mcp.json`, OAuth por usuário, sem segredo).
Depois de instalar, rode `/mcp` uma vez e autentique no Atlassian. Quem já tem o conector
Atlassian do claude.ai também funciona; routines na nuvem usam os conectores do claude.ai.
O mesmo MCP serve à leitura de cards Jira. Sem acesso, a revisão usa os checklists locais e
avisa no topo do relatório.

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

## lftm-a11y

Audita **uma tela existente** contra os
[Padrões Imutáveis de Acessibilidade (Front-end React)](https://lftmtech.atlassian.net/wiki/spaces/DSP/pages/375226369)
— WCAG 2.2 AA = ABNT NBR 17225 — e devolve uma crítica com regra (`R1`…`R27`), critério
WCAG, evidência (`arquivo:linha` e/ou navegador), severidade e correção.

| Comando | O que faz |
|---|---|
| `/lftm-a11y:revisar-tela <rota ou URL> [arquivo] [--estatico]` | Lê o código da tela e, com URL, inspeciona no navegador: axe-core, caminhada por teclado, foco visível/coberto, alvos de 24px, reflow em 320px, reduced-motion, modais e dark mode. |

Exemplos: `/lftm-a11y:revisar-tela http://localhost:3000/home` ·
`/lftm-a11y:revisar-tela /mappi src/app/(private)/mappi/page.tsx --estatico`.
Também em linguagem natural ("essa tela está acessível?") ou `@agent-lftm-a11y:a11y-reviewer`.

O auditor roda como subagente read-only, como o `code-reviewer`: não corrige; o dev escolhe
o que corrigir na sessão principal. A régua é lida do Confluence (MCP Atlassian); sem acesso,
usa a cópia em `plugins/lftm-a11y/skills/a11y-review-lftm/references/padroes.md`.

### Instalação

```
/plugin install lftm-a11y@lftm
```

Pré-requisitos: MCP Playwright para a inspeção no navegador (sem ele, só análise estática)
e a tela rodando localmente ou em HML. Rota que exige login: deixe o navegador do Playwright
já autenticado — o auditor não digita credenciais.

## lftm-structure

Audita a estrutura de pastas, nomenclatura de arquivos e aliases do `tsconfig.json` de
qualquer projeto Next.js front-end LFTM contra os
[Padrões de Estrutura e Nomenclatura](https://lftmtech.atlassian.net/wiki/spaces/DSP/pages/381845506).
Roda 13 checks automáticos (PascalCase em pastas, pastas proibidas, catch-all 404, imports
cruzados entre features, `libs/` no plural, `contexts/` dentro de features, aliases proibidos
no tsconfig, entre outros), apresenta os desvios numerados, analisa o impacto de cada rename
antes de aplicar e valida com build ao final.

| Comando | O que faz |
|---|---|
| `/lftm-structure:review-structure` | Audita o projeto da pasta atual e apresenta desvios categorizados. Aplica só os fixes aprovados pelo dev e valida com build. |

Também funciona em linguagem natural ("tem algo fora do padrão?", "audita a estrutura",
"revisa nomenclatura").

Não usa subagente — roda na sessão principal para poder aplicar fixes e conversar com o dev
durante o processo.

### Instalação

```
/plugin install lftm-structure@lftm
```
