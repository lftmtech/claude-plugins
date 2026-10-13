---
name: file-structure-lftm
description: Use when auditing, reviewing or organizing a LFTM front-end project's folder structure, file naming, or tsconfig aliases. Run when the user says "audita estrutura", "revisa nomenclatura", "verifica padrões LFTM", "tem algo fora do padrão?" or similar. Also trigger proactively when creating new features or moving files in a LFTM project.
---

# LFTM File Structure Auditor — Auditoria Rigorosa

## Fonte oficial
https://lftmtech.atlassian.net/wiki/spaces/DSP/pages/381845506

Qualquer desvio de uma regra marcada como **MUST** exige justificativa registrada no PR. Esta skill é **intransigente**: percorre cada arquivo e pasta de `src/` individualmente e valida contra todas as seções do documento oficial. Sem atalhos.

---

## Princípio de execução

**Não há preguiça aqui.** A skill deve:
1. Listar todos os arquivos do projeto com `git ls-files src/`
2. Para cada arquivo e pasta, verificar naming, localização e semântica
3. Cruzar contra a árvore de decisão da seção 4 do documento para cada arquivo
4. Reportar **cada** desvio — mesmo que sejam dezenas
5. Nunca assumir que um arquivo "provavelmente está certo" sem checar

---

## Step 1 — Varredura completa de arquivos

> **Shell:** Os comandos abaixo são **PowerShell**. Execute-os no terminal do projeto.
> PowerShell `-match` é case-insensitive por padrão — use **`-cmatch`** onde casing importa (checks A, B, F, H, J, M, Q, T).
> Defina a variável `$root` uma vez antes de rodar os checks que leem conteúdo de arquivo:
> ```powershell
> $root = git rev-parse --show-toplevel
> ```

---

### Seção 1.1 — Pastas

```powershell
# A. Pastas com PascalCase — nenhuma pasta de código próprio pode ter letra maiúscula inicial
git ls-files src/ | Where-Object { $_ -cmatch '/[A-Z][^/]+/' } |
  Where-Object { $_ -notmatch '@core|@layouts|@menu|components/ui|assets/iconify' }

# B. Pastas com camelCase (ex: clientLiquidity → deve ser client-liquidity)
git ls-files src/ | Where-Object { $_ -cmatch '/[a-z][a-z0-9]*[A-Z][^/]+/' } |
  Where-Object { $_ -notmatch '@core|@layouts|@menu|components/ui' }

# C. Pastas proibidas: views/, configs/
git ls-files src/ | Where-Object { $_ -match '/(views|configs)/' }

# D. Plural incorreto: shareds/, libs/
git ls-files src/ | Where-Object { $_ -match '/(shareds|libs)/' }

# E. Catch-all 404 — deve ser not-found.tsx nativo, nunca [...qualquercoisa]
git ls-files src/ | Where-Object { $_ -match '\[\.\.\..*\]' }
```

---

### Seção 1.2 — Arquivos

```powershell
# F. Arquivos .tsx fora de app/ e components/ui/ com nome não-PascalCase
# Componentes React devem ser PascalCase.tsx
git ls-files src/ | Where-Object { $_ -match '\.tsx$' } |
  Where-Object { $_ -notmatch '^src/app/|components/ui/|@core|@layouts|@menu' } |
  Where-Object { $_ -cmatch '/[a-z][^/]*\.tsx$' }

# G. Custom hooks com nome kebab-case (ERRADO: use-analysis.ts — CERTO: useAnalysis.ts)
# Cobre hooks em /hooks/ e collocated em components/ComponentName/
git ls-files src/ | Where-Object { $_ -match '\.ts$' } |
  Where-Object { $_ -cmatch '/use-[a-z]' }

# H. Arquivos .ts com PascalCase (qualquer pasta) ou camelCase em pasta semântica — deve ser kebab-case.ts
git ls-files src/ | Where-Object { $_ -match '\.ts$' -and $_ -notmatch '/hooks/|index\.ts$|\.test\.ts$|\.generated\.ts$|\.d\.ts$' } |
  Where-Object {
    ($_ -cmatch '/[A-Z][^/]*\.ts$') -or
    ($_ -match '/(services|types|store|constants|utils)/' -and $_ -cmatch '/[a-z][a-z0-9]*[A-Z][^/]*\.ts$')
  }

# I. Antipadrão types/types.ts — nome repete a pasta
git ls-files src/ | Where-Object { $_ -match 'types/types\.' }

# J. Barrels com nome errado — deve ser index.ts, nunca Index.ts ou exports.ts
git ls-files src/ | Where-Object { $_ -cmatch '/(Index|exports|Exports)\.(ts|tsx)$' }
```

---

### Seção 2.1 — Pastas não previstas em src/

```powershell
# K. Pastas na raiz de src/ fora do padrão definido em 2.1
# Permitidas: app/, features/, components/, hooks/, lib/, config/, constants/, providers/, types/, assets/, mocks/
# As abaixo NÃO estão no padrão e precisam de justificativa formal
# data/ → constants/ ou feature; services/ → lib/api/ ou feature; contexts/ → providers/
git ls-files src/ | Where-Object { $_ -match '^src/(data|services|store|contexts)/' }
```

---

### Seção 2.2 — app/

```powershell
# L. Arquivos não-rota dentro de app/
# Permitidos apenas: page, layout, loading, error, not-found, route, template, default, globals
git ls-files src/app/ |
  Where-Object { $_ -notmatch '(page|layout|loading|error|not-found|route|template|default|globals)\.(tsx|ts|css)$' }

# M. Arquivos PascalCase dentro de app/ — indica componente no lugar errado
git ls-files src/app/ | Where-Object { $_ -cmatch '/[A-Z][^/]*\.(tsx|ts)$' }
```

---

### Seção 2.3 — features/

```powershell
# N. Cross-feature imports que ultrapassam a interface pública (regra 2.3)
# Cada feature deve expor símbolos via index.ts (interface pública). Importar internals é violação.
# Permitido: from '@/features/outra-feature'            (raiz/index — interface pública)
# VIOLAÇÃO:  from '@/features/outra-feature/services/'  (acessa internals diretamente)
# Fix: exportar o símbolo em features/outra-feature/index.ts e importar de lá.
# Requer $root definido acima
Get-ChildItem -Path "$root/src/features" -Recurse -Include "*.ts","*.tsx" |
  Select-String -Pattern "from '@/features/([^/']+)/" | ForEach-Object {
    $file = $_.Path.Replace("$root\", "").Replace("\", "/")
    $fileFeature = if ($file -match '^src/features/([^/]+)/') { $matches[1] } else { '' }
    $importedFeature = $_.Matches[0].Groups[1].Value
    if ($importedFeature -and $importedFeature -ne $fileFeature) {
        "${file}:$($_.LineNumber): $($_.Line.Trim())"
    }
}

# O. Context em pasta contexts/ dentro de features
# Context.tsx deve estar na raiz da feature, nunca em subpasta contexts/
git ls-files src/features/ | Where-Object { $_ -match '/contexts/' }

# P. Componentes .tsx dentro de features/ fora de components/
# Componentes de negócio devem estar em components/ ou ser entry point da feature
git ls-files src/features/ | Where-Object { $_ -match '\.tsx$' -and $_ -notmatch '/components/|/page\.tsx$|index\.tsx$' }

# Q. Arquivos .ts soltos na raiz do domínio de feature que não são entry points (regra 2.3)
# .tsx soltos são cobertos pelo check P — entry point legítimo: index.ts
git ls-files src/features/ |
  Where-Object { $_ -cmatch '^src/features/[^/]+/[^/]+\.ts$' -and
                 $_ -notmatch 'index\.ts$' }

# R. Pasta models/ em features — o padrão do doc usa types/ (regra 2.3)
git ls-files src/features/ | Where-Object { $_ -match '/models/' }

# S. [REMOVIDO em v3.0] — constants/, utils/ e hooks/ são subpastas válidas dentro de features/.
# Ver regra 2.3 do documento: subpastas são criadas conforme necessidade semântica.
# Pastas genuinamente inválidas dentro de features/ (views/, configs/, data/, contexts/)
# já são capturadas pelos checks C, K e O.

# T. Sufixos proibidos — a pasta determina a semântica; arquivo deve ser kebab-case.ts sem sufixo (regra 1.2/2.3)
# .model.ts e .service.ts são convenção Angular; .store.ts repete a semântica da pasta store/
git ls-files src/features/ | Where-Object { $_ -cmatch '\.(model|service|store)\.ts$' }

# U. Pasta shared/ sem underscore dentro de features/ — deve ser _shared/ para código intra-domínio (regra 2.3)
git ls-files src/features/ | Where-Object { $_ -match '/shared/' -and $_ -notmatch '/_shared/' }

# UA. Arquivos em store/ com nome fora de kebab-case (deve ser kebab-case.ts, ex: sidebar.ts)
git ls-files src/ | Where-Object { $_ -match '/store/' -and $_ -match '\.ts$' } |
  Where-Object { $_ -cmatch '/[A-Z]' -or $_ -cmatch '/[a-z][a-z0-9]*[A-Z]' }

# UB. Handlers MSW manuais sem convenção entity.handlers.ts
git ls-files src/ | Where-Object { $_ -match '\.ts$' -and $_ -match '/handlers?' } |
  Where-Object { $_ -notmatch '\.handlers\.ts$' -and $_ -notmatch '\.generated\.ts$' }

# UC. Arquivos de teste com extensão .spec.ts em vez de .test.ts
git ls-files src/ | Where-Object { $_ -match '\.spec\.(ts|tsx)$' }

# UD. Nomes com pontos intermediários em pastas semânticas (simula sufixos Angular)
# Correto: visual-identity-pdf.ts | Errado: visual-identity.pdf.ts em constants/
git ls-files src/ | Where-Object { $_ -match '/(services|types|store|constants|utils)/.*\.[^/]+\.[^/]+$' } |
  Where-Object { $_ -notmatch '\.test\.(ts|tsx)$|\.handlers\.ts$|\.generated\.ts$|\.d\.ts$' }

# UE. Arquivos .ts em providers/ — apenas .tsx é permitido (Providers e Contexts React, regra 2.6)
git ls-files src/providers/ | Where-Object { $_ -match '\.ts$' -and $_ -notmatch 'index\.ts$' }
```

---

### Seção 2.4 — components/

```powershell
# V. Subpastas não-padrão dentro de components/
# O doc define: ui/, layout/, dialogs/, shared/; animate-ui/ é gerenciada externamente (equivalente a ui/)
git ls-files src/components/ | Where-Object { $_ -notmatch '^src/components/(ui|animate-ui|layout|dialogs|shared)/' }

# W. Componentes em components/ que importam de features/ — indica lógica de domínio (regra 2.4)
# Requer $root definido acima
Get-ChildItem -Path "$root/src/components" -Recurse -Include "*.ts","*.tsx" |
  Where-Object { $_.FullName -notmatch 'components\\ui\\' } |
  Select-String -Pattern "from '@/features/" | ForEach-Object {
    "$($_.Path.Replace("$root\","").Replace("\","/")):$($_.LineNumber): $($_.Line.Trim())"
  }
```

---

### Seção 2.5 — lib/

```powershell
# X. Conteúdo em lib/ fora das subpastas definidas no doc: api/, styles/, utils/
git ls-files src/lib/ | Where-Object { $_ -notmatch '^src/lib/(api|styles|utils)/' }
```

---

### Seção 3 — tsconfig.json

```powershell
# Y. Aliases proibidos no tsconfig: @configs/* e @views/*
Select-String -Path tsconfig.json -Pattern '"@(configs|views)/\*"'
```

---

## Step 2 — Varredura manual por arquivo (OBRIGATÓRIO — sem pular)

Após os comandos automatizados, percorrer **individualmente** cada arquivo retornado por `git ls-files src/` e validar:

### 2a — Para cada pasta encontrada, perguntar:
1. O nome usa `lowercase-kebab-case`? (regra 1.1)
2. O nome está em inglês? (regra 1.1)
3. A pasta é uma das permitidas pela seção 2.1 para o nível em que está? Permitidas na raiz de `src/`: `app/`, `features/`, `components/`, `hooks/`, `lib/`, `config/`, `constants/`, `providers/`, `types/`, `assets/`, `mocks/`.
4. Se está dentro de `features/`, respeita a estrutura interna: `components/`, `hooks/`, `services/`, `types/`, `store/`, `utils/`, `constants/`, `_shared/`, `index.ts`?
5. Se está dentro de `components/`, é uma das subpastas definidas: `ui/`, `layout/`, `dialogs/`, `shared/`?
6. Se está dentro de `lib/`, é uma das subpastas definidas: `api/`, `styles/`, `utils/`?

### 2b — Para cada arquivo .tsx, perguntar:
1. O nome é `PascalCase.tsx`? (regra 1.2 — exceto arquivos de rota Next.js)
2. Se está em `app/`, é um dos arquivos de rota permitidos? (`page.tsx`, `layout.tsx`, `loading.tsx`, `error.tsx`, `not-found.tsx`, `route.ts`, `template.tsx`, `default.tsx`)
3. Se está em `app/`, **abrir e ler o arquivo** para confirmar que é um thin wrapper sem lógica própria. Um page.tsx válido deve conter apenas import do componente da feature e um `export default` que o renderiza. Qualquer `useState`, `useEffect`, lógica condicional ou fetch direto no arquivo é violação da regra 2.2.
4. Aplicar árvore de decisão (seção 4): o arquivo tem lógica de domínio? Está no lugar certo (feature vs components)?

### 2c — Para cada arquivo .ts, perguntar:
1. É um hook? O nome segue `useCamelCase.ts`? (regra 1.2 — `use-kebab-case.ts` é ERRADO)
2. É um serviço/util/type/constant/store? O nome segue `kebab-case.ts`? (regra 1.2 — `PascalCase.ts`, `camelCase.ts` e sufixos `.model.ts`/`.service.ts`/`.store.ts` são ERRADOS — a pasta determina a semântica)
3. Se está em `types/`, o nome é descritivo, não repete o nome da pasta (`types.ts` é PROIBIDO) e não usa sufixo `.model.ts`?
4. Se está em `services/`, o nome não usa sufixo `.service.ts`?
5. Se está em `store/`, o nome não usa sufixo `.store.ts`?

### 2d — Arquivos de teste (.test.ts / .test.tsx)
Arquivos de teste seguem as mesmas regras de naming do arquivo que testam:
- `useAnalysis.test.ts` → correto (acompanha `useAnalysis.ts`)
- `use-analysis.test.ts` → ERRADO (mesmo que o hook que testa também seja errado)
- `ContactForm.test.tsx` → correto
- Localização: devem ficar na mesma pasta do arquivo testado — **não** em pasta `__tests__/` separada, salvo convenção explícita do projeto documentada no PR

### 2e — Aplicar árvore de decisão da seção 4 para cada arquivo duvidoso:
```
Arquivo → Tem lógica de domínio de negócio?
  SIM → É um transformador puro (sem I/O, sem React)?
          Tem tipos de domínio? → features/dominio/tela/utils/format-entity.ts
          Sem domínio?          → lib/utils/format-entity.ts
        Usado por 1 feature apenas?                  → features/dominio/feature/
        Usado por várias features do mesmo domínio?  → features/dominio/_shared/
        Usado por múltiplos domínios?                → features/shared/
  NÃO → Componente UI genérico?                      → components/
        Hook utilitário?                             → hooks/
        Util / helper puro?                          → lib/utils/
        Configuração de lib externa?                 → lib/
```

Quando a classificação for ambígua, **não assumir** — apresentar o caso ao dev com as duas opções possíveis e aguardar decisão antes de flaggar como violação.

---

## Step 3 — Apresentar resultados

Agrupar por seção do documento e exibir como checklist numerado. Citar a regra violada em cada item.

```
Desvios encontrados — Padrões LFTM (ref: /wiki/spaces/DSP/pages/381845506):

SEÇÃO 1.1 — NOMENCLATURA DE PASTAS
  [1] src/features/home/advisor/components/clientLiquidity/ → deve ser client-liquidity/ (camelCase em pasta — regra 1.1)

SEÇÃO 1.2 — NOMENCLATURA DE ARQUIVOS
  [2] src/hooks/use-debounced-value.ts → deve ser useDebouncedValue.ts (kebab-case em hook — regra 1.2: custom hook = useCamelCase.ts)
  [3] src/contexts/SessionController.ts → deve ser sessionController.ts (PascalCase em .ts não-componente — regra 1.2)

SEÇÃO 2.1 — PASTAS NÃO PREVISTAS EM src/
  [4] src/data/ → não está na estrutura definida em 2.1; dados estáticos vão em constants/ ou na feature correspondente
  [5] src/services/ → não está na estrutura definida em 2.1; cliente HTTP global vai em lib/api/; serviços de domínio vão em features/*/services/
  [6] src/contexts/ → não está na estrutura definida em 2.1; contextos React ficam em providers/ junto com o Provider correspondente

SEÇÃO 2.2 — app/ COM LÓGICA OU COMPONENTES
  [6] src/app/sentry-example-page/page.tsx → página de exemplo em produção; remover ou mover para fora do app/

SEÇÃO 2.3 — ESTRUTURA INTERNA DE features/
  [7] src/features/mappi/home/KpiCards.tsx → componente fora de components/; deve ir para src/features/mappi/home/components/ (regra 2.3)
  [8] src/features/header/hooks/useHeaderSearch.ts → from '@/features/sidebar/hooks/useSidebar' acessa internals; use '@/features/sidebar' (interface pública) (regra 2.3)
  [9] src/features/home/advisor/models/ → estrutura usa models/ onde o padrão define types/ (regra 2.3)
  [10] src/features/home/advisor/types/analysis.model.ts → deve ser analysis.ts (sufixo .model.ts proibido — a pasta determina a semântica) (regra 1.2)
  [11] src/features/home/advisor/services/api.service.ts → deve ser api.ts (sufixo .service.ts proibido) (regra 1.2)
  [12] src/features/mappi/home/shared/ → deve ser _shared/ (underscore — intra-domínio) (regra 2.3)

SEÇÃO 2.4 — components/ COM LÓGICA DE DOMÍNIO OU ESTRUTURA INCORRETA
  [13] src/components/common/ → subpasta não prevista; doc define ui/, layout/, dialogs/, shared/ (regra 2.4)
  [14] src/components/XyzComponent.tsx → importa de @/features/...; tem lógica de domínio; pertence a features/ (regra 2.4)

SEÇÃO 2.5 — lib/ COM CONTEÚDO FORA DO PADRÃO
  [15] src/lib/get-strict-context.tsx → está na raiz de lib/ fora de api/, styles/ ou utils/ (regra 2.5)

SEÇÃO 3 — tsconfig.json
  [16] "@configs/*" detectado → pasta configs/ não deve existir; usar config/ (singular)

Quais deseja corrigir? (ex: 1,3,5 — ou "todos" / "nenhum")
```

**Regra de apresentação:**
- Nunca omitir um desvio por ser "pequeno" ou "improvável de causar problema"
- Se houver dezenas de hooks com nome errado, listar todos — não resumir com "e outros X"
- Cada item deve citar a seção do documento (1.1, 1.2, 2.1, 2.2, 2.3, 2.4, 2.5, 3) e a regra violada
- Se não houver desvios em uma categoria, omitir aquela seção do relatório

---

## Step 4 — Analisar blast radius antes de aplicar

**Antes de qualquer rename ou move**, para cada item aprovado, mapear quais arquivos serão afetados:

```powershell
git grep -l "OldName" -- "src/**/*.ts" "src/**/*.tsx"
```

Apresentar o impacto de forma resumida antes de prosseguir:

```
Impacto estimado:
  [2] use-debounced-value.ts → useDebouncedValue.ts: 4 arquivos com import afetado
  [7] KpiCards.tsx (move) → components/: 3 arquivos com import afetado
```

---

## Step 5 — Aplicar fixes aprovados

### Rename de pasta com mudança de casing (Windows — OBRIGATÓRIO 2 passos)

O filesystem Windows é case-insensitive: `git mv OldName newname` falha silenciosamente.

```shell
# Passo 1: nome temporário
git mv OldName folder_temp
# Passo 2: nome final correto
git mv folder_temp new-name
```

### Após qualquer rename ou move — atualizar imports

```powershell
git grep -l "OldName" -- "src/**/*.ts" "src/**/*.tsx"
# Editar cada arquivo encontrado
```

Não considerar um rename concluído enquanto todos os imports não forem atualizados.

### Cuidado com identificadores JavaScript

Ao renomear arquivos, **nunca** substituir o nome antigo globalmente no conteúdo do arquivo — isso quebra nomes de variáveis, funções e hooks. Atualizar apenas os caminhos nos `import`/`export`, nunca os identificadores JS/TS.

---

## Step 6 — Validação obrigatória

**Após todos os fixes aplicados**, rodar o build:

```shell
pnpm build   # ou npm run build / yarn build
```

**Se o build falhar:**
1. Se o erro foi causado por um fix aprovado nesta execução → corrigir e rodar novamente
2. Se o erro é preexistente, de ambiente ou fora do escopo → registrar e encerrar como validação inconclusiva
3. Não alterar código adicional sem nova aprovação explícita do dev

---

## Nunca tocar — Regra absoluta

| O que não tocar | Por quê |
|---|---|
| Pastas com prefixo `@` (`@core/`, `@layouts/`, `@menu/`) | Geradas por template de UI — rename quebra integração e impede updates |
| `components/ui/` | Gerenciada por biblioteca de componentes via CLI externo |
| Qualquer arquivo com comentário de geração automática no topo | Gerado por CLI — renomear quebra o gerador |
| Arquivos de rota Next.js (`page.tsx`, `layout.tsx`, etc.) | Convenção obrigatória do framework — não renomear |

**Regra geral:** se a pasta tem prefixo `@`, se o arquivo tem comentário de geração no topo, ou se há dúvida sobre a origem — não renomear. Em caso de dúvida: perguntar ao dev antes de agir.
