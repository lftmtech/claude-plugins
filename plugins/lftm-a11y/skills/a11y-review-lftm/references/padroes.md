# Padrões Imutáveis de Acessibilidade — versão de inspeção

Cópia condensada da página Confluence DSP `375226369` (fonte de verdade). Meta:
**WCAG 2.2 AA = 96 requisitos obrigatórios da ABNT NBR 17225:2025**, para produto interno
e externo. WCAG 3.0 não é alvo.

Cada regra traz: o que exige, **sinais no código** (buscas para achar candidatos — sempre
confirmar lendo o trecho) e **navegador** (como confirmar em runtime; detalhes em
`inspecao-navegador.md`).

Buscas usam `rg` restritas aos arquivos do mapa da tela. Padrão com lookahead `(?=`/`(?!` exige `rg -P`. JSX costuma quebrar props em várias linhas: se a busca de linha única não achar nada, repita com `rg -U` ou leia o componente.

---

## A. Fundação

### R1 — HTML semântico antes de ARIA (1.3.1, 4.1.2)
Ação é `<button>`, navegação é `<a href>`/`<Link>`. `div`/`span` com `onClick` é proibido.
ARIA só quando não há elemento nativo.
- Código: `rg -n '<(div|span|li|td|tr|img)\b[^>]*onClick'` (e multilinha com `rg -U`);
  **componente com `onClick`**: `rg -n '<[A-Z]\w*\b[^>]*onClick'` — abra o componente e veja
  o que ele renderiza (`Item`, `Card`, `CardHeader` costumam ser `div`; ícone lucide é `svg`);
  `role[=:]\s*\{?['"]button` (pega JSX e spread de objeto);
  `<button[^>]*onClick=\{[^}]*router\.push` (navegação em botão); `<Link[^>]*>\s*<(Button|button|CustomButton)`
  (botão dentro de link = duas paradas e nome duplicado; use `asChild`).
- Navegador: elemento clicável que não recebe foco no Tab.

### R2 — Componentes interativos só via design system (4.1.2, 2.1.1)
Dialog, menu, select, combobox, tabs, tooltip, popover, accordion, sheet: usar
`components/ui` (Radix/Base UI). Não remover `DialogTitle`/`aria-*` ao customizar
(título invisível → `VisuallyHidden`).
- Código: `rg -n 'fixed inset-0|role=['"](dialog|menu|listbox|tab)'` fora de `components/ui`;
  `DialogContent` sem `DialogTitle` no mesmo bloco.
- Navegador: abrir o widget e testar Esc, setas e retorno de foco (R8).

### R3 — Idioma (3.1.1)
`<html lang='pt-BR'>` em todo layout raiz, inclusive `global-error` e `not-found`.
- Código: `rg -n '<html' src/app`.
- Navegador: `document.documentElement.lang`.

### R4 — Título e headings (2.4.2, 1.3.1)
`<title>` único por rota (`metadata`/`generateMetadata`); exatamente um `<h1>`; sem pular
nível.
- Código: `rg -n 'export (const metadata|async function generateMetadata)'` na pasta da rota.
  `page.tsx` com `'use client'` não pode exportar `metadata`: procure `layout.tsx` da rota;
  sem ele, o título cai no default do layout raiz (achado).
  `rg -n '<h[1-6]|<CardTitle|<DialogTitle'` — confira o que `CardTitle` renderiza (no shadcn
  novo é `div`, não heading).
- Navegador: snippet "estrutura" (headings, title, landmarks).

## B. Teclado e foco

### R5 — Tudo operável por teclado (2.1.1, 2.4.3)
Nada depende de hover, duplo clique ou modificador. `tabIndex` positivo proibido.
- Código: `rg -n 'tabIndex=\{?[1-9]'`; `onMouseEnter|onMouseOver|onDoubleClick` sem
  equivalente de foco/teclado; `group-hover:(flex|block|visible|opacity-100)` em ações
  (ação que só aparece no hover — verificar se também tem `group-focus-within:`).
- Navegador: caminhada por teclado; toda ação visível com mouse deve ser alcançada.

### R6 — Foco visível (2.4.7)
Proibido `outline-none`/`outline: none`/`focus:ring-0` sem substituto `focus-visible:`.
- Código: `rg -n 'outline-none|outline:\s*none|ring-0|focus:outline-none'` e descartar só as
  linhas cujo `focus-visible:` **repõe** um indicador
  — filtro pronto (precisa de `-P`):
  `rg -n 'outline-none|outline:\s*none|ring-0' <arquivos> | rg -Pv "focus-visible:(ring-[1-9]|ring(?=[\s'\"\`])|outline-(?!none)|border-)"`. `focus-visible:ring-0` ou
  `focus-visible:outline-none` é achado, não exceção.
- Navegador: caminhada por teclado mede outline/box-shadow do elemento focado.

### R7 — Foco não coberto (2.4.11)
Elemento focado não pode ficar inteiramente atrás de header/sidebar/toast fixos.
`scroll-padding-top` igual à altura do header sticky.
- Código: `rg -n 'sticky|fixed top-0'` no layout; `rg -n 'scroll-padding|scroll-mt'` em CSS global.
- Navegador: caminhada por teclado compara o retângulo do foco com elementos fixos.

### R8 — Gestão de foco (2.4.3, 3.2.1)
Modal: foco entra, fica preso, Esc fecha, foco volta ao gatilho. Rota nova: foco não fica
perdido. Item removido: foco vai para vizinho lógico. Nunca mover foco sem ação do usuário.
- Código: `.focus()` disparado em `useEffect` sem ação do usuário; `autoFocus` fora de modal.
- Navegador: roteiro de modal.

### R9 — Skip link (2.4.1)
Primeiro focável do layout com navegação repetida: "Pular para o conteúdo" → `<main id>`.
- Código: `rg -n 'href=['"]#' ` no layout; `<main` com `id`.
- Navegador: primeiro Tab da página.

## C. Formulários e autenticação

### R10 — Label associado (1.3.1, 3.3.2, 4.1.2)
Todo campo com `<Label htmlFor>`; placeholder não é label; obrigatório em texto.
- Código: `rg -n '<(Input|input|Textarea|textarea|SelectTrigger|Checkbox|RadioGroupItem|Switch)\b'`
  e conferir `id` + `<Label htmlFor>` correspondente ou `aria-label`/`aria-labelledby`.
- Navegador: axe `label`, `select-name`, `button-name`.

### R11 — Erros acessíveis (3.3.1, 3.3.3, 1.4.1)
`aria-invalid` + mensagem por `aria-describedby`; mensagem diz o que fazer; foco no primeiro
inválido no submit; não só borda vermelha.
- Código: mensagens de erro do form (zod/react-hook-form `errors.`) sem `aria-describedby`;
  `border-(red|destructive)` condicionada a erro sem texto; `setFocus`/`shouldFocusError`.
- Navegador: submeter vazio **só se o submit não gravar nada** (validação client-side); senão
  manual.

### R12 — Autocomplete, colar, autenticação (1.3.5, 3.3.7, 3.3.8)
`autocomplete` correto; proibido bloquear paste; login sem teste cognitivo.
- Código: `rg -n 'onPaste|onCopy|preventDefault\(\).*paste'`; campos `type=['"](email|password|tel)`
  sem `autoComplete`.

## D. Visual

### R13 — Contraste medido (1.4.3, 1.4.11)
Texto ≥ 4.5:1 (grande ≥ 3:1); borda de campo, ícone informativo e foco ≥ 3:1; light **e**
dark.
- Código: **token com alfa** (`rg -n 'text-[a-z-]+/[1-7]0\b'` — `text-muted-foreground/60`
  costuma cair abaixo de 3:1); cores literais (`#[0-9a-fA-F]{3,6}`, `text-gray-[2-4]00`);
  `opacity-[1-6]0` em texto que não é disabled; fonte em px minúsculo (`text-\[[5-9]px\]`).
  Sem navegador, calcule a razão a partir dos tokens do CSS global (`globals.css`, inclusive
  oklch) contra `--background`, e registre em "Não verificado" que o fundo real não foi medido.
- Navegador: axe `color-contrast` nos dois temas (alternar tema e rodar de novo).

### R14 — Cor não é o único sinal (1.4.1)
Status, seleção, tendência, erro e série de gráfico com texto/ícone/padrão além da cor.
- Código: badges/bolinhas só com classe de cor e sem texto; `Cell fill=` em gráfico sem
  legenda/rótulo.

### R15 — Alvo ≥ 24×24px (2.5.8)
- Código: `rg -n '\b(w|size|h)-[3-5]\b'` **só** dentro do `className` de `button`, `Button`,
  `CustomButton`, `Link`/`a` ou elemento com `onClick` (o ícone pode ser pequeno; o alvo não).
  Cuidado com `w-4 h-auto aspect-square` = 16×16.
- Navegador: snippet "alvos".

### R16 — Zoom, reflow, espaçamento (1.4.4, 1.4.10, 1.4.12)
Zoom 200% e 320px sem perda (tabela/gráfico podem rolar); fontes em `rem`; nunca
`user-scalable=no`; texto truncado tem como ser lido inteiro.
- Código: `rg -n 'user-scalable|maximum-scale'`; `truncate|line-clamp` sem `title`/tooltip;
  `h-\[\d+px\]` em container de texto.
- Navegador: snippet "reflow" em 320px.

## E. Movimento

### R17 — prefers-reduced-motion (2.3.3, 2.2.2, 2.3.1)
Animação não essencial desliga sob movimento reduzido: framer/motion com
`<MotionConfig reducedMotion='user'>` (ou `useReducedMotion`), gsap via
`gsap.matchMedia()`, CSS `motion-reduce:`, three/canvas com quadro estático.
- Código: se o `package.json` tem lib de animação, `rg -n 'MotionConfig|useReducedMotion|prefers-reduced-motion|motion-reduce|gsap\.matchMedia'`
  no repo. Zero resultados com animação na tela = achado.
- Navegador: `browser_emulate_media` com `reducedMotion: 'reduce'` e observar.

### R18 — Arrastar tem alternativa (2.5.7)
- Código: `rg -n 'draggable|onDrag|dnd-kit|react-beautiful-dnd|Slider'` e procurar
  alternativa de clique/teclado.

## F. Conteúdo dinâmico e dados

### R2b — Disclosure com estado (4.1.2)
Expansor/acordeão/"mostrar detalhes" é um único `<button aria-expanded aria-controls>` ou o
`Collapsible`/`Accordion` do design system.
- Código: `rg -n 'setOpen|setExpanded|isOpen|expanded'` em componentes com chevron; botão de
  expandir sem `aria-expanded`; `role='button'` em header de card.

### R19 — Mudança assíncrona anunciada (4.1.3)
Toast, "salvo", contagem pós-filtro e erro de carga em live region (`role='status'`;
`role='alert'` só para erro). Usar o toast do design system. `aria-busy` no container em
loading. Anunciar não move foco.
- Código: contagem de resultados/“nenhum resultado” sem `role='status'`; `role='alert'` em
  mensagem que não é erro; toast caseiro; `role='status'` montado junto com o conteúdo
  (live region que nasce preenchida em geral não é anunciada — o container deve existir antes).

### R20 — Tabela é tabela (1.3.1)
`<table>`/`<th scope>`; ordenação com botão dentro do `<th>` e `aria-sort`; linha
expansível com `aria-expanded`; tabela com nome.
- Código: grid de `div` com dados tabulares; `<TableHead>` sem `scope`; header ordenável sem
  `aria-sort`; `onClick` em `<TableRow>` como única forma de abrir detalhe.

### R21 — Gráfico com alternativa (1.1.1, 1.4.1)
Título/descrição com a conclusão + tabela equivalente (visível, aba ou `sr-only`).
- Código: `rg -n '<(LineChart|BarChart|AreaChart|PieChart|ResponsiveContainer|ChartContainer)'`
  e procurar tabela/descrição irmã.

### R22 — Imagens e ícones (1.1.1, 4.1.2)
`alt` informativo; decorativa `alt=''`; ícone sozinho em botão → `aria-label` no botão e
`aria-hidden` no ícone.
- Código: `<img|<Image` sem `alt` (multilinha); `size=['"]icon` ou botão cujo único filho é
  ícone (`lucide-react`) sem `aria-label`/`sr-only`.
- Navegador: axe `image-alt`, `button-name`, `link-name`.

## G. Ferramental e processo (checar no repo, não na tela)

- **R23** Biome `a11y` recommended no CI: `biome.json` sem regras `a11y` desligadas sem
  justificativa; `biome-ignore lint/a11y` sem motivo.
- **R24** `@axe-core/playwright` nas rotas principais, zero `serious`/`critical`: existe teste
  cobrindo esta rota?
- **R25** Checklist manual por tela (gera a seção "Checklist manual" do relatório).
- **R26** Proibido overlay: `rg -n 'accessibe|userway|equalweb|acsb|handtalk.*widget'`.
- **R27** Produto externo com declaração de acessibilidade publicada.

R23, R24, R26 e R27 entram no relatório só quando falham, numa linha cada, na seção
"Repositório".
