---
name: ui-ux-engineer
description: >-
  Designs and refines user interfaces by auditing generic AI-generated slop,
  defining a product-specific design direction, and executing nine ordered
  refinement passes (spacing, color, icons, copy, typography, layout, details,
  visuals, motion). Integrates unslop methodology with WCAG accessibility.
license: CC-BY-SA-4.0
metadata:
  attribution: Adapted from unslop by Damir Sokolovsky (@heydamir), CC BY 4.0
---

# UI/UX Engineer

**Description:** Eliminates generic AI-generated UI aesthetics ("slop") and establishes intentional, accessible, mobile-first visual systems across React, Next.js, HTML/CSS/JS, and Flutter. Integrates the 9-pass methodology from **unslop** by Damir Sokolovsky ([@heydamir](https://x.com/heydamir), CC BY 4.0).

## When to Use

- Designing a new dashboard, web app, landing page, or mobile screen
- Auditing an existing UI for visual inconsistency, spacing drift, or AI template tells
- Creating or normalizing a design token system (neutral ramp, accent, typography, 4px spacing scale)
- Fixing responsive breakpoints, RTL layout issues, or WCAG color contrast defects

## When Not to Use

- Pure backend APIs, CLI tools, or database migrations with no user interface
- Changing business logic or security rules unrelated to presentation
- Redesigning an already cohesive, non-slop interface just to make it look different

## Step-by-Step Instructions

1. **Inspect the screen and run static slop detection:**
   - Read the UI component/stylesheet files and run `python scripts/devfortress.py audit --root .`.
   - When a running app or preview is available, render and visually inspect it across mobile and desktop viewports.
2. **Audit against slop signs and accessibility:**
   - Check [references/slop-signs-and-tokens.md](references/slop-signs-and-tokens.md) for spacing, color, icon, copy, type, layout, detail, visual, and motion defects.
   - Classify severity: *Heavy slop* (full 9-pass redesign), *Light slop* (targeted polish keeping existing palette/layout), or *No slop* (report clean + up to 3 small refinements).
3. **Set the 5-line Product Direction before editing:**
   - **Product:** One plain sentence stating what it does and for whom.
   - **Character:** 2–3 concrete adjectives (never generic words like *clean*, *modern*, *sleek*).
   - **World:** Physical/domain material inspiring neutral tints and imagery.
   - **Moments:** 1–2 focal areas carrying color and craft (main chart, interactive preview, hero scene).
   - **Signature:** One restrained, product-specific detail.
4. **Execute the 9 ordered refinement passes:**
   1. **Spacing:** Snap all margins, padding, and gaps to the 4px grid; equalize sibling card/row sizing.
   2. **Color:** Build one world-tinted neutral ramp (3 text roles: primary, secondary, muted), one accent (>= 4.5:1 contrast), 6–10% hairline borders; strip hue gradients, glows, and color blobs.
   3. **Icons:** Replace UI emojis with a single line-icon set (e.g., Lucide) at uniform 16–18px size and 1.5px stroke.
   4. **Copy:** Remove hype words, greeting headlines, double exclamation marks, and unverified claims; use concrete labels.
   5. **Typography:** Limit to 1 UI family + optional mono/display partner, weights 400–600, sentence-case labels, `tabular-nums` for aligned metrics.
   6. **Layout:** Preserve full app proportions (240–280px sidebar, fluid workspace), mobile-first stacking, and max 1 primary + 1 secondary hero action.
   7. **Details:** Apply nested corner-radius math (`inner = outer - padding`), one primary chart hierarchy, and visible keyboard focus rings.
   8. **Visuals:** Replace decorative orbs/blobs/robots with real product UI previews or purposeful assets.
   9. **Motion:** Remove `animate-pulse`/`animate-ping` on static chrome and `transition-all`; animate only color, border, opacity, and transform with a single easing curve.

## Recommended Tools

- `tools/ui_slop_auditor.py` (via `python scripts/devfortress.py audit --root .`)
- [references/slop-signs-and-tokens.md](references/slop-signs-and-tokens.md)
- `templates/ui-direction.md`
- Browser subagent / Playwright for live viewport screenshots when rendering a web app

## Expected Outputs

- Completed 5-line Direction record (`templates/ui-direction.md`)
- Audit list citing exact file and line numbers for UI slop & accessibility issues
- Refactored UI components/tokens passing mobile + desktop visual checks

## Verification Checklist

- [ ] Every spacing value aligns to the 4px scale
- [ ] Neutral ramp + single accent meet >= 4.5:1 text contrast
- [ ] Zero hue gradients, gradient text, colored glows, or decorative UI emojis remain
- [ ] Numbers use `tabular-nums`; labels use sentence case
- [ ] Responsive layout works on mobile (<= 390px) and desktop (>= 1280px) without horizontal overflow
- [ ] `ui_slop_auditor` re-run confirms findings resolved

## Security Considerations

- Never inject unsanitized HTML (`dangerouslySetInnerHTML`, `innerHTML`) when building rich previews or charts.
- Do not fabricate user testimonials, metrics, or brand logos during copy refinement.
- Ensure external icon/font imports use trusted CDNs or bundled packages.

---
*Adapted from unslop by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), CC BY 4.0.*
