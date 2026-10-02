# Inspeção no navegador

Usa as ferramentas `browser_*` do MCP Playwright (o prefixo varia: `mcp__playwright__…` ou
`mcp__plugin_playwright_playwright__…`). Sem MCP Playwright, pule este arquivo e registre
"navegador não verificado" no relatório.

Ordem: abrir → axe → estrutura → teclado → alvos → reflow → reduced-motion → modais →
dark mode. Cada passo é independente; se um falhar, registre e siga.

## 0. Abrir a tela

1. `browser_navigate` para a URL. Rota privada que redireciona para login: **não** tente
   credenciais. Registre "tela exige login — inspecionada só a página de login/estático" e
   siga com o estático, a menos que o navegador já esteja autenticado.
2. `browser_resize` 1366×768 (desktop padrão da casa).
3. Espere o conteúdo carregar (`browser_wait_for` com um texto da tela ou 2s).

## 1. axe-core (WCAG 2.2 AA)

`browser_evaluate` com:

```js
async () => {
  if (!window.axe) {
    await new Promise((ok, fail) => {
      const s = document.createElement('script')
      s.src = 'https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.12.0/axe.min.js'
      s.onload = ok
      s.onerror = () => fail(new Error('axe não carregou (CSP ou rede)'))
      document.head.appendChild(s)
    })
  }
  const r = await window.axe.run(document, {
    runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] },
  })
  return {
    violations: r.violations.map(v => ({
      id: v.id, impact: v.impact, help: v.help, tags: v.tags.filter(t => /^wcag\d/.test(t)),
      count: v.nodes.length,
      nodes: v.nodes.slice(0, 5).map(n => ({ target: n.target.join(' '), why: n.failureSummary })),
    })),
    incomplete: r.incomplete.map(v => ({ id: v.id, count: v.nodes.length })),
  }
}
```

- `violations` → achados (impacto axe → severidade: critical=Alta, serious=Média,
  moderate/minor=Baixa; a skill pode subir a severidade pelo contexto).
- `incomplete` → itens que o axe não conseguiu decidir (geralmente contraste sobre imagem
  ou gradiente): viram itens do checklist manual, não achados.
- Se o axe não carregar (CSP), registre em "Não verificado" e siga.
- Volte do seletor CSS ao código: procure classes, textos ou `data-*` do `target` nos
  arquivos do mapa para dar o `arquivo:linha`.

## 2. Estrutura (R3, R4, R9)

`browser_evaluate`:

```js
() => ({
  lang: document.documentElement.lang,
  title: document.title,
  h1: document.querySelectorAll('h1').length,
  headings: [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')]
    .map(h => h.tagName + ' ' + h.textContent.trim().slice(0, 60)),
  landmarks: [...document.querySelectorAll('main,nav,header,footer,aside,[role=main],[role=navigation]')]
    .map(e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '')),
})
```

Heading pulando nível, zero ou vários `h1`, `title` genérico ou sem `<main>` → achado.

## 3. Caminhada por teclado (R5, R6, R7, R9)

`browser_run_code_unsafe` (Playwright), até 40 paradas:

```js
async (page) => {
  // âncora temporária: faz o próximo Tab partir do início do documento (blur() não basta)
  await page.evaluate(() => {
    window.scrollTo(0, 0)
    const a = document.createElement('span'); a.tabIndex = -1
    document.body.prepend(a); a.focus(); a.remove()
  })
  const stops = []
  for (let i = 0; i < 40; i++) {
    await page.keyboard.press('Tab')
    const s = await page.evaluate(() => {
      const el = document.activeElement
      if (!el || el === document.body) return null
      const cs = getComputedStyle(el)
      const r = el.getBoundingClientRect()
      const visible = (cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0) || cs.boxShadow !== 'none'
      const cx = r.left + r.width / 2, cy = r.top + Math.min(r.height / 2, 4)
      const top = document.elementFromPoint(cx, cy)
      const covered = !!top && top !== el && !el.contains(top) && !top.contains(el)
      const name = (el.getAttribute('aria-label') || el.innerText || el.getAttribute('title') || '').trim().slice(0, 50)
      return {
        tag: el.tagName.toLowerCase(), role: el.getAttribute('role'), name,
        tabindex: el.getAttribute('tabindex'), focusVisible: visible,
        covered, coveredBy: covered ? top.tagName.toLowerCase() + '.' + [...top.classList].slice(0, 3).join('.') : null,
        size: Math.round(r.width) + 'x' + Math.round(r.height),
      }
    })
    if (!s) break
    const k = s.tag + s.name
    if (stops.length > 2 && stops[0].tag + stops[0].name === k) break
    stops.push(s)
  }
  return stops
}
```

Leitura:
- 1ª parada não é skip link em layout com navegação → R9.
- `focusVisible: false` → R6 (confirme com `browser_take_screenshot` de 1 ou 2 casos; algumas
  libs indicam foco por `background`/`border`, que o snippet não mede).
- `covered: true` → R7 (Focus Not Obscured).
- `name` vazio em botão/link/campo → R10/R22 (placeholder não conta como nome de propósito).
- `tabindex` positivo → R5.
- Ações vistas no snapshot da página que **não aparecem** na lista de paradas → R5
  (inalcançável por teclado). Compare com `browser_snapshot`.

## 4. Alvos de toque (R15)

`browser_evaluate`:

```js
() => [...document.querySelectorAll('a[href],button,input,select,textarea,[role=button],[role=link],[role=checkbox],[role=tab],[role=menuitem]')]
  .filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && (r.width < 24 || r.height < 24) })
  .filter(e => !(e.tagName === 'A' && getComputedStyle(e).display === 'inline'))
  .slice(0, 30)
  .map(e => ({ tag: e.tagName.toLowerCase(), name: (e.getAttribute('aria-label') || e.innerText || '').trim().slice(0, 40), size: Math.round(e.getBoundingClientRect().width) + 'x' + Math.round(e.getBoundingClientRect().height) }))
```

`div onClick` do React **não** aparece aqui nem vira atributo `onclick` (o React delega
eventos): elemento clicável sem papel só se acha pela busca estática da R1 e pela
comparação snapshot × paradas de Tab. Links inline em texto são exceção do WCAG 2.5.8 e já estão filtrados. Alvo pequeno com
espaçamento suficiente ao redor também passa — confirme no screenshot antes de reportar.

## 5. Reflow em 320px (R16)

`browser_resize` 320×800, espere 1s, depois `browser_evaluate`:

```js
() => {
  const vw = document.documentElement.clientWidth
  const overflow = document.documentElement.scrollWidth > vw + 1
  const culprits = [...document.querySelectorAll('body *')]
    .filter(e => e.getBoundingClientRect().right > vw + 1 && !e.closest('table,[role=table],svg,canvas,[data-allow-scroll]'))
    .filter(e => ![...e.children].some(c => c.getBoundingClientRect().right > vw + 1))
    .slice(0, 10)
    .map(e => e.tagName.toLowerCase() + '.' + [...e.classList].slice(0, 3).join('.'))
  return { viewport: vw, scrollWidth: document.documentElement.scrollWidth, overflow, culprits }
}
```

`overflow: true` com culprits fora de tabela/gráfico → R16. Volte para 1366×768 depois.

## 6. Movimento reduzido (R17)

`browser_emulate_media` com `reducedMotion: 'reduce'`, recarregue a página e confira se
animações de entrada, parallax, contadores e canvas continuam se movendo
(`browser_take_screenshot` em dois instantes, ou ler `getAnimations()`):

```js
() => document.getAnimations().filter(a => a.playState === 'running').map(a => ({ name: a.animationName || a.constructor.name, target: a.effect?.target?.tagName?.toLowerCase() + '.' + [...(a.effect?.target?.classList || [])].slice(0, 2).join('.') }))
```

Animação via JS (gsap, framer em `requestAnimationFrame`, three) não aparece em
`getAnimations()`: aí vale o screenshot e a busca estática da R17. Restaure com
`reducedMotion: null`.

## 7. Modais e menus (R2, R8)

Para **cada** gatilho de dialog/sheet/menu da tela (até 3), sem acionar nada destrutivo:
1. Foque o gatilho e pressione Enter (`browser_press_key`).
2. `browser_evaluate` `() => ({ active: document.activeElement?.outerHTML.slice(0, 120), dialog: !!document.querySelector('[role=dialog][aria-modal=true],[role=alertdialog],dialog[open]'), labelled: !!document.querySelector('[role=dialog][aria-labelledby],[role=dialog][aria-label]') })`
   → o foco tem que estar dentro do dialog, e o dialog tem que ter nome.
3. Tab ~15 vezes: o foco não pode sair do dialog.
4. Esc: o dialog fecha e `document.activeElement` volta a ser o gatilho.

## 8. Dark mode (R13)

Se o produto tem tema escuro: `browser_emulate_media` `colorScheme: 'dark'` (ou o toggle
de tema da tela), recarregue e rode só a regra de contraste:

```js
async () => (await window.axe.run(document, { runOnly: ['color-contrast'] })).violations
  .flatMap(v => v.nodes.slice(0, 10).map(n => ({ target: n.target.join(' '), why: n.failureSummary })))
```

Restaure com `colorScheme: null`. Ao terminar tudo, `browser_close`.
