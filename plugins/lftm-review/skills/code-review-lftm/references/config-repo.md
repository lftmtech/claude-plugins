# Configuração por repositório

A skill é genérica; o que muda de repo para repo fica num arquivo versionado no
próprio repo: **`.claude/code-review.md`**, lido da branch base. Assim cada time mantém
seus desvios conhecidos junto do código, com histórico e review, e a skill da
biblioteca não precisa ser republicada a cada ajuste.

## Formato

Frontmatter YAML com as chaves abaixo + seções markdown livres. Qualquer chave
ausente cai no default.

```markdown
---
base_branch: develop
jira_prefixes: [PLAT, SPRJ, MFO]
# confluence_pages: omita para usar o Engineering Standard (mapa por área do SKILL.md)
checklists: [dotnet, esteira]
exclude_paths: ["**/Migrations/**", "**/*.Designer.cs", "**/packages.lock.json"]
auto_merge: true
merge_method: squash
build_command: dotnet build Hub.slnx -c Release -warnaserror
format_command: dotnet format Hub.slnx --verify-no-changes
test_command: dotnet test tests/Hub.Architecture.Tests -c Release --no-build
---

## Desvios conhecidos
<itens de tech debt catalogado — não reportar a menos que o PR piore ou introduza em código novo>

## Checklist adicional
<itens específicos do repo, aplicados como os do checklist do stack>
```

## Chaves e defaults

| Chave | Default | Efeito |
|---|---|---|
| `base_branch` | `develop` | Base dos PRs revisados e branch de onde se lê `CLAUDE.md`/config |
| `jira_prefixes` | `[PLAT, SPRJ, MFO]` | Prefixos de card buscados em título, branch, corpo e commits |
| `confluence_pages` | Engineering Standard: páginas pelo mapa "área tocada → página" do SKILL.md (Manual de Engenharia LFTM, Padrões de Contratos de API vigente `267583489`, Esteira de CI/CD, Versionamento de banco) | Sobrescreve o mapa: a lista informada substitui o default. Lidas uma vez por execução, com o fluxo de frescor do SKILL.md |
| `checklists` | detectado (abaixo) | `dotnet` → `checklist-dotnet-lftm.md`; `frontend` → `checklist-frontend.md`; `esteira` → `checklist-esteira-infra.md`; `checklist-geral.md` e `checklist-dados-e-contrato.md` valem sempre |
| `exclude_paths` | migrações EF Core, `*.Designer.cs`, lockfiles | Globs sem comentário inline |
| `auto_merge` | `true` | Após `APPROVE`, completa o PR se `mergeStateStatus == CLEAN` |
| `merge_method` | único habilitado no repo; vários → `squash` | `merge`, `squash` ou `rebase` |
| `build_command` | detectado: `dotnet build <sln> -c Release -warnaserror` | Modo local: roda antes da revisão. Modo PR: só se pedido, em `git worktree` |
| `format_command` | detectado: `dotnet format <sln> --verify-no-changes` | Modo local. Precisa ser verificação, nunca reescrita |
| `test_command` | detectado: projeto `*Architecture*Tests*` | Modo local. `--full` roda a suíte completa |

`auto_merge: false` é o ajuste recomendado para repos onde outra pessoa precisa dar
o aceite final; a skill então aprova e reporta "pronto para merge".

## Detecção de stack (sem `checklists` na config)

- `.slnx`, `.sln`, `Directory.Packages.props` ou `*.csproj` na raiz/`src` → `dotnet`.
- `pyproject.toml`, `requirements*.txt` ou `setup.cfg` → só `checklist-geral.md`
  (seção Python). Não existe checklist Python dedicado ainda; o `CLAUDE.md` do repo é
  a fonte principal.
- `package.json` com `next` ou `react` nas dependências → `frontend`.
- `.github/workflows/**` ou `infra/**` (também `*.bicepparam`, `Dockerfile*`,
  `.trivyignore*`) alterados no diff → `esteira`.
- Repo misto → aplique cada checklist só aos arquivos do seu stack.

O `local_context.py` só devolve `stack` (`dotnet`/`python`): `frontend` e `esteira` você
deriva de `files[]` (caminhos) e do `package.json` da base.

Para listar a raiz da base sem checkout:
`gh api "repos/$REPO/contents?ref=$BASE" --jq '.[].name'`.

## Repo sem config e sem `CLAUDE.md`

Revise com defaults + checklists e diga no corpo da review e no relatório que o repo
não tem contrato de engenharia (`CLAUDE.md`) — os achados de padrão ficam limitados ao
que é org-wide. Não invente convenção local.
