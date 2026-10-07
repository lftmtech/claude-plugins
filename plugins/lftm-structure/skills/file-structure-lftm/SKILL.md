---
name: file-structure-lftm
description: Use when auditing, reviewing or organizing a LFTM front-end project's folder structure, file naming, or tsconfig aliases. Run when the user says "audita estrutura", "revisa nomenclatura", "verifica padrões LFTM", "tem algo fora do padrão?" or similar. Also trigger proactively when creating new features or moving files in a LFTM project.
---

# LFTM File Structure Auditor

## Overview

Audita um projeto Next.js front-end contra os padrões obrigatórios de estrutura e nomenclatura LFTM. Produz lista categorizada de desvios, analisa o impacto de cada fix, aplica as correções aprovadas pelo usuário e valida com build ao final.

Fonte oficial: https://lftmtech.atlassian.net/wiki/spaces/DSP/pages/381845506

---

## Step 1 — Executar comandos de detecção automática

Rodar na raiz do projeto:

```shell
# A. Pastas com PascalCase (exclui libs externas e pastas de template)
git ls-files src/ | grep -P '/[A-Z]' | grep -Ev '(@core|@layouts|@menu|components/ui|assets/iconify)'

# B. Pastas proibidas: views/, configs/ (atenção: lib/ é CORRETO, libs/ é errado — ver K)
git ls-files src/ | grep -E '/(views|configs)/'

# C. Catch-all 404 (deve ser not-found.tsx nativo no app/, nunca [...qualquercoisa])
git ls-files src/ | grep '\[\.\.\..*\]'

# D. Plural incorreto: shareds/ (correto: shared/)
git ls-files src/ | grep 'shareds/'

# E. Antipadrão types/types.ts dentro de pasta types/
git ls-files src/ | grep -E 'types/types\.'

# F. Aliases proibidos no tsconfig.json (@configs/* e @views/* — @lib/* é OPCIONAL, não proibido)
grep -E '"@(configs|views)/\*"' tsconfig.json

# G. Arquivos não-rota dentro de app/
git ls-files src/app/ | grep -Ev '(page|layout|loading|error|not-found|route|template|default)\.(tsx|ts|css)$'

# H. Hooks fora da pasta hooks/ (custom hooks em services/ ou components/)
git ls-files src/ | grep -E '(services|components)/use[A-Z].*\.ts$'

# I. Chamadas de cliente HTTP diretamente em hooks (fetch deve estar em services/)
grep -rl 'axios\.\|fetch(' src/features/ --include='*.ts' | grep '/hooks/'

# J. Imports cruzados entre features (features não devem importar umas das outras)
grep -rn "from '@/features/" src/features/ --include='*.ts' --include='*.tsx' | grep -v '/shared'

# K. libs/ no plural (correto é lib/ singular — padrão Bulletproof React)
git ls-files src/ | grep '/libs/'

# L. Pasta contexts/ dentro de features (Context.tsx deve ficar na raiz da feature)
git ls-files src/features/ | grep '/contexts/'

# M. interceptor.ts (nome legado — correto é httpClient.ts ou equivalente descritivo)
git ls-files src/ | grep 'interceptor\.ts'
```

---

## Step 2 — Verificações manuais

Após os comandos acima, verificar:

- **Cross-feature imports**: resultado de J — imports `from '@/features/X'` dentro de `src/features/Y/` onde X ≠ Y e não é `shared`
- **Lógica de negócio em `components/`**: componentes que referenciam conceitos de domínio (portfolio, análise, cliente) pertencem a `features/`
- **Context.tsx no lugar certo**: deve estar na raiz da feature (ex: `contacts/ContactsContext.tsx`), nunca em subpasta `contexts/`
- **Convenção de arquivos próprios**:
  - Componentes React: `PascalCase.tsx`
  - Custom hooks: `useCamelCase.ts`
  - Services/utils/types: `camelCase.ts`
  - Barrels: `index.ts`
  - Arquivos de rota Next.js: lowercase (`page.tsx`, `layout.tsx`, etc.)
  - Arquivo de tipos dentro de `types/`: nome descritivo, nunca `types.ts`

---

## Step 3 — Apresentar resultados

Agrupar por categoria e exibir como checklist numerado:

```
Desvios encontrados — Padrões LFTM:

NOMENCLATURA DE PASTAS
  [1] src/features/Portfolio/ → deve ser portfolio/ (PascalCase em pasta)
  [2] src/features/portfolio/shareds/ → deve ser shared/ (plural incorreto)
  [3] src/libs/ → deve ser lib/ (plural errado — padrão é singular)

NOMENCLATURA DE ARQUIVOS
  [4] src/features/portfolio/services/AnalysisService.ts → deve ser analysisService.ts
  [5] src/lib/api/interceptor.ts → deve ser httpClient.ts (nome descritivo)

ESTRUTURA — app/
  [6] src/app/portfolio/components/Chart.tsx → componentes não pertencem a app/
  [7] src/app/[...not-found]/page.tsx → usar not-found.tsx nativo na raiz de app/

ESTRUTURA — features/
  [8] src/features/portfolio/contacts/contexts/ContactsContext.tsx → Context.tsx deve ficar na raiz da feature
  [9] src/features/portfolio/hooks/useAnalysis.ts faz chamada HTTP diretamente → fetch deve estar em services/

IMPORTS CRUZADOS
  [10] src/features/reports/hooks/usePortfolio.ts importa de '@/features/portfolio' → features não importam umas das outras

TSCONFIG
  [11] "@configs/*" → pasta configs/ não deve existir; usar config/ (singular)
  [12] "@views/*" → pasta views/ não deve existir

Quais deseja corrigir? (ex: 1,3,5 — ou "todos" / "nenhum")
```

Se não houver desvios em uma categoria, omiti-la do relatório.

---

## Step 4 — Analisar blast radius antes de aplicar

**Antes de qualquer rename**, para cada item aprovado, mapear quais arquivos serão afetados:

```shell
# Exemplo: quantos arquivos importam o caminho que será renomeado
grep -r "OldName\|old-path" src/ --include="*.ts" --include="*.tsx" -l
```

Apresentar o resultado de forma resumida:

```
Impacto estimado:
  [1] Portfolio/ → portfolio/: 12 arquivos com import afetado
  [3] libs/ → lib/: 8 arquivos com import afetado
  [5] interceptor.ts → httpClient.ts: 4 arquivos com import afetado
```

Só então prosseguir com os fixes.

---

## Step 5 — Aplicar fixes aprovados

### Rename de pasta com mudança de casing (Windows — OBRIGATÓRIO 2 passos)

O filesystem Windows é case-insensitive: `git mv Management management` falha silenciosamente.

```shell
# Passo 1: nome temporário
git mv OldName folder_temp
# Passo 2: nome final correto
git mv folder_temp new-name
```

### Após qualquer rename — atualizar imports

```shell
grep -r "OldName" src/ --include="*.ts" --include="*.tsx" -l
# Editar cada arquivo encontrado
```

Não considerar um rename concluído enquanto todos os imports não forem atualizados.

---

## Step 6 — Validação obrigatória

**Após todos os fixes aplicados**, rodar o build do projeto:

```shell
pnpm build   # ou npm run build / yarn build conforme o projeto
```

**Se o build falhar**, verifique se o erro foi causado por um fix aprovado nesta execução:

1. Se sim, corrija o import afetado e rode o build novamente.
2. Se não (falha preexistente, de ambiente ou fora do escopo), registre o erro e encerre a validação como inconclusiva.
3. Não altere código adicional sem nova aprovação explícita do dev.

---

## Nunca tocar

| Pasta / arquivo | Motivo |
|---|---|
| Qualquer pasta com prefixo `@` (ex: `@core/`, `@layouts/`, `@menu/`) | Configurada pelo template de UI — rename quebra a integração com o template |
| `components/ui/` | Gerenciada por biblioteca de componentes (CLI externo) — rename impede updates |
| Arquivos com comentário de geração automática no topo | Gerados por CLI externo |
| Qualquer pasta ou arquivo adicionado por CLI de biblioteca | Origem externa — renomear quebra o gerador |

**Regra geral:** se a pasta tem prefixo `@`, se o arquivo tem comentário de geração no topo, ou se você não sabe de onde veio — não renomear. Em caso de dúvida, perguntar.
