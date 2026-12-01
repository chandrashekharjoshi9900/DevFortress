# UI/UX Slop Signs & Design Token Reference

*Adapted from unslop by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), CC BY 4.0.*

## Common Slop Tells & Fixes

| Category | Slop Tell | Fix |
|---|---|---|
| Surfaces | Purple/blue/pink gradients, colored box glows, radial blobs, glassmorphic white borders | World-tinted neutral surface ramp + 6–10% opacity hairlines |
| Type | Weight 800–900 headings, gradient text, `UPPERCASE` wide-tracked micro-labels, mixed number formats | Weights 400–600, solid text, sentence case, `tabular-nums` |
| Icons | Emojis in nav/buttons/cards (`🚀`, `✨`, `🔥`), mixed icon strokes | Single line-icon set (Lucide), 16–18px, 1.5 stroke, aligned icon box |
| Spacing | Arbitrary pixel classes (`mt-[13px]`, `p-[7px]`), mismatched sibling card padding | Strict 4px grid (`4, 8, 12, 16, 20, 24, 32, 48, 64`) |
| Copy | `Welcome back! 👋`, `Supercharge`, `Revolutionize`, `!!`, `[X]` mockups | Product-specific nouns, concrete deltas (`+12% vs last month`), plausible data |
| Components | Equal-width stat cards each with sparklines, rainbow charts, `PRO`/`New ✨` pills | 1 primary chart + compact stat row, single chart accent, nested radius math |
| Motion | `animate-pulse` on static chrome, `transition-all`, `hover:scale` on cards, animating `width`/`height` | `transition-colors` or `transition-[transform,opacity]`, single ease-out curve |

## Starter Neutral Ramps

- **Graphite (Technical / SaaS):** `#0f1012` bg, `#17181c` surface, `#22242a` raised, `#f4f4f6` primary text, `#a1a5b0` secondary, `#6c717d` muted
- **Warm Paper (Editorial / Notes):** `#faf8f5` bg, `#ffffff` surface, `#f2efe9` raised, `#1c1917` primary text, `#57534e` secondary, `#8a847c` muted
- **Ink Slate (Analytics / DevTools):** `#0b1117` bg, `#121a22` surface, `#1a2430` raised, `#eef2f6` primary text, `#9aa7b4` secondary, `#667585` muted

## RTL Quick Rules

- Set `dir="rtl"` and `lang` on the root element when serving Arabic, Persian, Urdu, or Hebrew.
- Use CSS logical properties (`ms-*`, `me-*`, `ps-*`, `pe-*`, `text-start`) instead of `left`/`right`.
- Set letter-spacing to `0` on Arabic scripts and wrap embedded numbers/LTR tokens in `<bdi>`.
