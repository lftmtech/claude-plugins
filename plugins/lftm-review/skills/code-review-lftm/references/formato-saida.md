# Formato de saída

Tudo em português (Brasil) e enxuto. O modelo segue o overview do Copilot, que o
time já lê com facilidade. Modo local usa só a seção 0; modo PR usa as seções 1 a 3.

Status e esforço valem para os dois modos:
- 🟢 sem Alta nem Média · 🟡 há Média ou check pendente · 🔴 há Alta ou build/teste vermelho.
- **Lite** até ~200 linhas alteradas fora de `exclude_paths`, uma área · **Médio** até
  ~800 linhas ou mais de um módulo · **Profundo** acima disso, ou toca contrato de API,
  IaC, auth ou multi-tenancy.

## 0. Relatório local

Sai no terminal, então nada de tabela larga. `arquivo:linha` relativo à raiz do repo,
em crase, no início de cada achado: terminal e VS Code transformam isso em link.

```markdown
## 🟡 Corrigir antes do PR
`feat/PLAT-123-posicoes` → `develop` · 3 commits + mudanças não commitadas · 9 arquivos, +214 −37
Adiciona o endpoint de posições consolidadas do Mappi. Falta propagar cancelamento e completar os metadados do endpoint.

Esforço: Médio · Achados: 0 Alta, 2 Média, 1 Baixa
Checks: build ✅ · format ✅ · Architecture.Tests ✅

### Média
- `src/Modules/Mappi/Features/GetPositions/GetPositionsHandler.cs:41` — `CancellationToken` não chega ao `ToListAsync`; a query segue rodando após o cliente cancelar (checklist .NET, Slice CQRS). Passe `cancellationToken` para `ToListAsync`.
- `src/Modules/Mappi/Features/GetPositions/GetPositionsEndpoint.cs:18` — faltam `WithSummary` e `Produces` dos erros do catálogo (Manual 2 — Endpoints (SHOULD)), sem justificativa no PR. Adicione `.WithSummary(...)` e `.ProducesProblem(404)`.

### Baixa
- `src/Modules/Mappi/Features/GetPositions/PositionDto.cs:5` — record não `sealed`.

### Card PLAT-123
Critérios de aceite 1 e 2 cobertos. O critério 3 (filtro por data de referência) não aparece na mudança.

### Não verificado
- Confluence inacessível: padrão lido do cache local de 2026-10-02 (checklists do plugin).
```

Regras:
- A primeira linha é o veredito: 🟢 **Pronto para abrir PR** · 🟡 **Corrigir antes do PR** · 🔴 **Bloqueado**.
- Com check falhando, abra uma seção `### Checks` logo após o resumo, com as primeiras
  mensagens de erro no formato `arquivo(linha): mensagem`.
- Seções vazias somem. Sem achado: veredito, resumo, checks e a frase "Nenhum achado."
- `### Card` só aparece quando há card lido e algo a dizer sobre a aderência.
- `### Não verificado` lista o que ficou de fora (Confluence, Jira, check não
  executado e o motivo). Esta seção nunca é omitida quando há algo nela.
- Untracked que parece não pertencer à mudança entra como achado Baixa ("não vá para o
  PR se não for intencional").
- Página mais nova que o carimbo do checklist: última linha
  `checklist desatualizado: <página> v<carimbo> → v<atual>`.

## 1. Corpo da review (`body`)

A primeira linha é **sempre** a marca com o sha do head revisado — é o que a próxima
execução usa para saber se precisa revisar de novo.

```markdown
<!-- lftm-auto-review sha=<HEAD_SHA> -->
**LFTM review overview**
🟡 Mudanças recomendadas
<1 frase: o que o PR faz.> <1 frase: o que impede aprovação, se algo impede.>

Esforço de review: Lite · Achados: 1 Alta, 2 Média

**Abertos (3)**
- Alta · Tenant lido do header em vez da claim `franchise_id` · Novo
- Média · `CancellationToken` não chega ao `ToListAsync` · Recorrente
- Média · Endpoint sem `WithSummary`/`Produces` de erro · Novo

**Resolvidos desde a última review (1)**
- Paginação manual com `Skip`/`Take`

<Fontes não lidas, se houver: "Confluence inacessível — padrão lido do cache local de 2026-10-02.">
```

Status e esforço seguem as definições do topo deste arquivo; no modo PR os rótulos
são 🟢 **Aprovado**, 🟡 **Mudanças recomendadas** e 🔴 **Mudanças obrigatórias**.

Cada item da lista "Abertos" é um título curto do achado (não o comentário inteiro),
com a severidade na frente e *Novo*/*Recorrente* no fim. Omita as seções que ficariam
vazias. Sem nenhum achado:

```markdown
<!-- lftm-auto-review sha=<HEAD_SHA> -->
**LFTM review overview**
🟢 Aprovado
<1 frase: o que o PR faz.> Nenhum achado.

Esforço de review: Lite · Achados: 0
```

Sem achado, não crie comentário inline para preencher.

## 2. Comentário inline

**Formato obrigatório** em toda review de PR (fila ou pontual). O `post_review.py` valida:
a primeira linha casa `**[Alta|Média|Baixa] Título**` e o corpo do comentário não é vazio.

Primeira linha: severidade e título curto, em negrito. Depois 1 a 3 frases: o problema, a
regra violada com a fonte e a correção. O dev tem que conseguir agir sem abrir mais nada.

A **fonte** de achado de padrão do Engineering Standard é `<Página> <regra/seção> (<NÍVEL>)`:
`Padrões de Contratos R31 (MUST)`, `Esteira §10 (MUST)`, `Manual 4 — Migrations (MUST)`.
Regra só da proposta de contratos: `R26 (proposta v4.1, aguardando aprovação)`, no máximo
Baixa. Achado do `CLAUDE.md` cita `CLAUDE.md (<seção>)`.

```markdown
**[Alta] Tenant lido do header em vez da claim**

O tenant vem de `X-Franchise-Id`, que o cliente controla. Manual 4 — Tenant (MUST) e `CLAUDE.md` (Multi-tenancy) exigem a claim JWT validada `franchise_id`. Troque por `currentUser.FranchiseId`.
```

Quando a correção é uma troca literal das linhas ancoradas, use o bloco de sugestão
do GitHub — o dev aplica com um clique:

````markdown
**[Média] `CancellationToken` não chega ao EF**

A query continua rodando após o cliente cancelar. Propague o token:
```suggestion
        var items = await query.ToListAsync(cancellationToken);
```
````

A sugestão substitui exatamente as linhas `start_line..line`; confira a indentação e use
só quando a correção é certa e sem decisão de design. Correção em várias linhas: ancore
com `start_line` + `line`. A severidade é texto no título (o GitHub não tem selo para
reviewer humano).
Nada de elogio, "considere talvez", ou repetir o que o código faz.

## 3. Mensagem final do modo PR

Ordem fixa: acesso → vereditos → detalhe.

```markdown
⚠️ Confluence inacessível (conector Atlassian não autenticado): padrão lido do cache local de 2026-10-02.

## 🔴 #128 reprovar · 🟡 #131 corrigir · 🟢 #132 aprovado e mergeado

### [#128 — Adiciona endpoint de posições consolidadas](https://github.com/org/repo/pull/128)
🔴 Mudanças obrigatórias — tenant vem de header em endpoint gravável.
Esforço: Médio · Achados: 1 Alta, 2 Média · 3 comentários inline · [review](<review_url>)

**Abertos (3)**
- Alta · Tenant lido do header · Novo
- Média · `CancellationToken` não propagado · Novo
- Média · Metadados de endpoint incompletos · Novo

### [#132 — Ajusta cache de lookup de franquias](https://github.com/org/repo/pull/132)
🟢 Aprovado — mergeado via squash. · [review](<review_url>)
```

Casos específicos:
- **Fila vazia**: uma frase, sem destaque. "Nenhum PR novo ou atualizado contra
  `develop` em `org/repo`."
- **Aprovado mas não mergeado**: "🟢 Aprovado — aguardando <motivo do mergeStateStatus>."
- **APPROVE rebaixado** (draft ou PR do próprio revisor): diga isso na linha do PR.
- **Fallback para comentário único**: informe que a review inline foi recusada e que
  os achados foram postados como lista.
- **Nada acessível no GitHub**: só o aviso de acesso e o que não pôde ser feito.
  Nenhum veredito.
