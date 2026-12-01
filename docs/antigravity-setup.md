# Google Antigravity Setup Guide

DevFortress follows the **Antigravity Customization System** specification:

- **Workspace-level discovery:** `.agents/skills/<skill-name>/SKILL.md`
- **Workspace rules:** `AGENTS.md` and `GEMINI.md` at repository root
- **Progressive disclosure:** Concise `SKILL.md` entry points (`<= 500` lines) paired with `references/` for deeper lookup tables

## Option 1: Use Directly in This Workspace

Open `f:\DevFortress` in Antigravity. Antigravity automatically discovers `.agents/skills/*`, `AGENTS.md`, and `GEMINI.md`.

## Option 2: Install into Another Project

### Windows (PowerShell)

```powershell
.\integrations\antigravity\install.ps1 -TargetProject "C:\path\to\your-project"
```

### macOS / Linux (Bash)

```bash
bash integrations/antigravity/install.sh /path/to/your-project
```

## Option 3: Install Globally for All Projects

### Windows (PowerShell)

```powershell
.\integrations\antigravity\install.ps1 -Global
```

### macOS / Linux (Bash)

```bash
bash integrations/antigravity/install.sh --global
```

## Validate Skill Compliance

Run after editing or adding any skill:

```bash
python scripts/validate_skills.py
```
