# Formato de saída

Português (Brasil), enxuto, para terminal: nada de tabela larga. `arquivo:linha` relativo
à raiz do repo, em crase, no início do achado. Achado de navegador sem linha no código usa
o seletor ou o nome acessível (`navegador: button "Excluir"`).

Veredito (primeira linha):
- 🟢 **Conforme** — nenhum achado Alta ou Média.
- 🟡 **Ajustes necessários** — há Média, ou partes importantes não verificadas.
- 🔴 **Não conforme** — há Alta.

```markdown
## 🔴 Não conforme — /home (Home do Assessor)
`src/app/(private)/home/page.tsx` + 11 componentes · navegador: http://localhost:3000/home (1366×768, 320px, light/dark)
A tela é navegável na maior parte, mas os cards de ação não recebem foco e o modal de filtros perde o foco ao fechar.

Achados: 2 Alta, 3 Média, 2 Baixa · axe: 1 critical, 2 serious

### Alta
- `src/features/home/components/QuickActions.tsx:42` — **R1 HTML semântico (2.1.1, 4.1.2)**. Card clicável é `<div onClick>`: não recebe Tab nem Enter; na caminhada por teclado as 4 ações não aparecem. Troque por `<button type='button'>` (ou `<Link>` se navega).
- `src/features/home/components/FiltersSheet.tsx:88` — **R8 Gestão de foco (2.4.3)**. Ao fechar com Esc o foco cai no `body`, não volta ao botão "Filtros": o `SheetTrigger` foi trocado por `onClick` com estado próprio. Use `SheetTrigger asChild`.

### Média
- `src/features/home/components/ProductionChart.tsx:15` — **R21 Gráfico com alternativa (1.1.1)**. Gráfico de produção sem tabela equivalente nem descrição; leitor de tela lê só "imagem". Adicione `<table className='sr-only'>` com os mesmos pontos e um resumo no `CardDescription`.
- `navegador: 9 ícones-botão em TableActions` (`src/features/home/components/TableActions.tsx:12,18,24`) — **R15 Alvo 24×24 (2.5.8)**. Alvos de 16×16 colados. Use `Button size='icon'` (32px).
- `src/app/(private)/layout.tsx:20` — **R17 Reduced motion (2.3.3)**. framer-motion sem `MotionConfig reducedMotion='user'`; com movimento reduzido no SO, os cards continuam animando a entrada.

### Baixa
- `src/app/(private)/home/page.tsx:1` — **R4 Título (2.4.2)**. Sem `metadata.title`; a aba mostra só "LFTM Hub".
- `src/features/home/components/Header.tsx:31` — **R4 Headings (1.3.1)**. Pula de `h1` para `h3`.

### Repositório
- `biome.json:52` — **R23**. `a11y.useKeyWithClickEvents` desligada sem justificativa.
- **R24**. Nenhum teste `@axe-core/playwright` cobre esta rota.

### Pontos positivos
- Formulário de busca com `Label htmlFor` e `aria-describedby` no erro — padrão a replicar.

### Checklist manual (o que máquina não decide)
- [ ] Passar a tela com NVDA/VoiceOver: ordem de leitura e anúncio dos KPIs fazem sentido?
- [ ] `alt` do avatar e dos logos descreve a informação certa?
- [ ] Mensagens de erro do filtro dizem o que fazer?
- [ ] Contraste do texto sobre o gradiente do hero (axe marcou como incompleto).

### Não verificado
- Confluence inacessível: régua conferida pela cópia do plugin (`padroes.md`).
- Dark mode não testado: a tela não tem toggle e `prefers-color-scheme` não muda o tema.
```

Regras:
- Cada achado: `local` — **Rnn Nome (critério WCAG)**. O que acontece + evidência (código
  e/ou navegador) + correção concreta, em 2 a 3 frases. Correção usa o componente do design
  system quando existe.
- Agrupe ocorrências iguais num achado com várias linhas (`:12,18,24`).
- No `--estatico`, a linha de contagem fica `Achados: … · axe: não executado (estático)`.
- Seções vazias somem. Sem achado: veredito, contexto e "Nenhum achado."
- "Checklist manual" sempre aparece (a R25 exige verificação humana), com no máximo 6 itens
  específicos desta tela — nada genérico.
- "Não verificado" nunca é omitida quando há algo nela: Confluence, navegador, login,
  dark mode, CSP bloqueando o axe.
