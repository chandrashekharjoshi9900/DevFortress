"""UI/UX slop detector for DevFortress.

Implements static detection of common AI-generated UI tells documented by
unslop (Damir Sokolovsky / @heydamir, CC BY 4.0).
"""

from __future__ import annotations

import re
from pathlib import Path

from tools.common import Finding, iter_project_files, read_text_safe, relative_posix

UI_EXTENSIONS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".dart"}

UI_SLOP_RULES: list[dict[str, object]] = [
    {
        "id": "UI-SLOP-GRADIENT-HUE",
        "severity": "Medium",
        "pattern": r"(?:bg-gradient-to-[a-z]+\s+[^\n\"']*(?:purple|violet|fuchsia|indigo)[^\n\"']*(?:blue|pink|purple|violet)|linear-gradient\([^)]*(?:#8b5cf6|#7c3aed|#6366f1|#ec4899|purple|violet))",
        "title": "Generic AI purple/violet hue gradient detected",
        "explanation": "Multi-hue purple/violet gradients on chrome and cards are a hallmark of generic AI-generated interfaces.",
        "fix": "Use a neutral tinted surface ramp for chrome and reserve one restrained accent color for primary actions or data highlights.",
    },
    {
        "id": "UI-SLOP-GRADIENT-TEXT",
        "severity": "Medium",
        "pattern": r"(?:bg-clip-text\s+text-transparent|text-transparent\s+bg-clip-text|-webkit-text-fill-color:\s*transparent)",
        "title": "Gradient text effect detected",
        "explanation": "Gradient text reduces legibility and reads as template decoration rather than intentional typography.",
        "fix": "Use solid primary or secondary text from your neutral ramp and create hierarchy through scale and whitespace.",
    },
    {
        "id": "UI-SLOP-GLOW",
        "severity": "Medium",
        "pattern": r"(?:shadow-\[0_0_[^\]]*rgba\(|drop-shadow-\[0_0_)",
        "title": "Colored glow shadow detected",
        "explanation": "Neon/colored box glows compete with real content and muddy visual hierarchy.",
        "fix": "Create depth with subtle surface elevation steps and 6-10% opacity hairline borders.",
    },
    {
        "id": "UI-SLOP-LOOPING-MOTION",
        "severity": "Low",
        "pattern": r"\b(?:animate-pulse|animate-ping|animate-bounce)\b",
        "title": "Continuous looping animation class detected",
        "explanation": "Looping animations on non-live badges, cards, or placeholders distract users and add visual noise.",
        "fix": "Remove decorative looping animations; keep motion purposeful (hover surface steps, subtle press feedback, or genuine live indicators).",
    },
    {
        "id": "UI-SLOP-TRANSITION-ALL",
        "severity": "Low",
        "pattern": r"\btransition-all\b",
        "title": "Catch-all `transition-all` utility detected",
        "explanation": "Transitioning all CSS properties can animate layout properties like width/height/margin and cause stutter.",
        "fix": "Transition explicit properties (`transition-colors`, `transition-[transform,opacity]`) with a consistent easing curve.",
    },
    {
        "id": "UI-SLOP-ARBITRARY-SPACING",
        "severity": "Low",
        "pattern": r"\b(?:m|mt|mb|ml|mr|mx|my|p|pt|pb|pl|pr|px|py|gap|h|w)-\[(\d+)px\]",
        "title": "Off-grid arbitrary pixel spacing utility",
        "explanation": "Arbitrary pixel steps break the 4px spacing scale and create uneven alignment across sibling components.",
        "fix": "Snap spacing and fixed dimensions to multiples of 4px on the layout scale.",
        "check_group_div4": True,
    },
    {
        "id": "UI-SLOP-HYPE-COPY",
        "severity": "Low",
        "pattern": r"(?i)\b(?:supercharge|revolutionize|game-changing|unlock the power|ai-powered magic|welcome back,)\b|!!",
        "title": "Generic hype copy or exclamation-heavy UI text",
        "explanation": "Shouty marketing phrases, greetings, and double exclamation marks undermine product credibility.",
        "fix": "Replace hype with concrete, product-specific copy and plain interface labels without trailing exclamation marks.",
    },
    {
        "id": "UI-SLOP-UPPERCASE-TRACKED",
        "severity": "Low",
        "pattern": r"\buppercase\b[^\n\"']*\btracking-(?:wider|widest)\b|\btracking-(?:wider|widest)\b[^\n\"']*\buppercase\b",
        "title": "Uppercase wide-tracked label style detected",
        "explanation": "Overused uppercase tracked micro-labels reduce scannability and flatten hierarchy.",
        "fix": "Prefer sentence case labels with clear size, spacing, and muted text hierarchy.",
    },
]

EMOJI_CHROME_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2728\U0001F680\U0001F525]")


def audit_ui_slop(root: Path) -> list[Finding]:
    """Scan frontend/UI source files for AI-generated UI slop tells."""
    root = root.resolve()
    findings: list[Finding] = []
    compiled = [(rule, re.compile(str(rule["pattern"]))) for rule in UI_SLOP_RULES]

    for path in iter_project_files(root, extensions=UI_EXTENSIONS):
        rel = relative_posix(path, root)
        text = read_text_safe(path)
        if text is None:
            continue

        for lineno, line in enumerate(text.splitlines(), start=1):
            stripped = line.strip()
            if not stripped:
                continue
            for rule, regex in compiled:
                match = regex.search(line)
                if not match:
                    continue
                if rule.get("check_group_div4") and match.lastindex:
                    px = int(match.group(1))
                    if px % 4 == 0:
                        continue
                findings.append(
                    Finding(
                        id=str(rule["id"]),
                        category="UI/UX Craft",
                        severity=str(rule["severity"]),
                        file=rel,
                        line=lineno,
                        title=str(rule["title"]),
                        explanation=str(rule["explanation"]),
                        recommended_fix=str(rule["fix"]),
                        evidence=stripped[:140],
                        tool="ui_slop_auditor",
                        tags=["ui-ux", "unslop"],
                    )
                )

            if EMOJI_CHROME_RE.search(line) and re.search(r"<(?:h[1-6]|button|a|span|label|nav|title|Text)\b", line):
                findings.append(
                    Finding(
                        id="UI-SLOP-EMOJI-CHROME",
                        category="UI/UX Craft",
                        severity="Low",
                        file=rel,
                        line=lineno,
                        title="Emoji used inside UI chrome or label",
                        explanation="Decorative emojis in navigation, buttons, and card headers create inconsistent visual weight.",
                        recommended_fix="Replace decorative emojis with a consistent 16-18px line icon set (e.g., Lucide) or remove them.",
                        evidence=stripped[:140],
                        tool="ui_slop_auditor",
                        tags=["ui-ux", "unslop"],
                    )
                )

    return findings
