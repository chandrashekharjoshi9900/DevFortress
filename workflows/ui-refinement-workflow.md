# UI/UX Refinement Workflow

*Incorporates the 9-pass unslop method by Damir Sokolovsky (`@heydamir`, CC BY 4.0).*

1. **Inspect & screenshot** — Read UI files and render live viewports when available.
2. **Audit slop** — Run `python scripts/devfortress.py audit --root .` and review `tools/ui_slop_auditor.py` findings.
3. **Define 5-line Direction** — Fill `templates/ui-direction.md` (Product, Character, World, Moments, Signature).
4. **Execute 9 ordered passes** — Spacing -> Color -> Icons -> Copy -> Typography -> Layout -> Details -> Visuals -> Motion.
5. **Verify & re-audit** — Check mobile/desktop responsiveness, WCAG 4.5:1 contrast, and re-run `ui_slop_auditor.py`.
