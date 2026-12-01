"""Smart Agent Workflow skill selector and execution planner for DevFortress."""

from __future__ import annotations

from typing import Any

SMART_WORKFLOW_STEPS = [
    "1. Analyze the user's request",
    "2. Inspect the existing project",
    "3. Identify the technology stack",
    "4. Prepare an implementation plan",
    "5. Select the appropriate skills",
    "6. Implement the requested functionality",
    "7. Run code formatting and static analysis",
    "8. Execute relevant automated tests",
    "9. Perform a security audit",
    "10. Review UI/UX quality where applicable",
    "11. Fix verified issues",
    "12. Run regression tests",
    "13. Generate a final engineering report",
]

KEYWORD_SKILL_MAP: list[tuple[tuple[str, ...], str]] = [
    (("ui", "ux", "design", "layout", "theme", "css", "tailwind", "unslop", "redesign", "polish"), "ui-ux-engineer"),
    (("react", "next", "nextjs", "frontend", "html", "component", "widget", "flutter", "dom"), "frontend-engineer"),
    (("api", "backend", "server", "database", "sql", "nosql", "node", "express", "fastapi", "python", "rest"), "backend-engineer"),
    (("architect", "architecture", "schema", "design doc", "refactor", "migration", "plan"), "software-architect"),
    (("security", "audit", "owasp", "vuln", "vulnerability", "secret", "xss", "sqli", "auth", "cve"), "security-auditor"),
    (("firebase", "firestore", "rtdb", "realtime database", "google-services", "storage.rules"), "firebase-security"),
    (("android", "apk", "kotlin", "gradle", "manifest", "webview"), "android-security"),
    (("test", "testing", "unit", "integration", "e2e", "coverage", "pytest", "vitest", "jest"), "testing-engineer"),
    (("review", "pr", "diff", "code quality", "duplicate"), "code-reviewer"),
    (("perf", "performance", "slow", "latency", "benchmark", "memory", "optimize", "n+1"), "performance-engineer"),
    (("debug", "bug", "crash", "fix", "error", "traceback", "exception", "regression"), "debugging-engineer"),
]

STACK_SKILL_MAP: dict[str, list[str]] = {
    "flutter_dart": ["frontend-engineer", "ui-ux-engineer"],
    "android_kotlin": ["android-security"],
    "java": ["backend-engineer"],
    "react": ["frontend-engineer", "ui-ux-engineer"],
    "nextjs": ["frontend-engineer", "backend-engineer", "ui-ux-engineer"],
    "web_frontend": ["frontend-engineer", "ui-ux-engineer"],
    "nodejs": ["backend-engineer"],
    "python": ["backend-engineer"],
    "firebase_auth": ["firebase-security"],
    "firebase_firestore": ["firebase-security"],
    "firebase_rtdb": ["firebase-security"],
    "rest_api": ["backend-engineer", "security-auditor"],
    "sql_nosql": ["backend-engineer", "security-auditor"],
}


def select_skills(task_description: str, detected_stacks: list[str]) -> list[str]:
    """Select only the DevFortress skills relevant to the task and detected stack."""
    task_lower = task_description.lower()
    selected: list[str] = ["devfortress"]

    def add(skill: str) -> None:
        if skill not in selected:
            selected.append(skill)

    # 1. Task-intent matching
    for keywords, skill in KEYWORD_SKILL_MAP:
        if any(kw in task_lower for kw in keywords):
            add(skill)

    # 2. Stack-contextual matching only when building/auditing/reviewing broadly
    broad_verbs = ("build", "create", "audit", "full", "implement", "feature", "app", "review")
    is_broad = any(v in task_lower for v in broad_verbs) or len(selected) == 1
    if is_broad:
        for stack in detected_stacks:
            for skill in STACK_SKILL_MAP.get(stack, []):
                if "ui" in skill and not any(
                    ui_stack in detected_stacks for ui_stack in ("flutter_dart", "react", "nextjs", "web_frontend")
                ):
                    continue
                add(skill)

    # 3. Always include testing-engineer when modifying code or fixing bugs
    if any(w in task_lower for w in ("implement", "build", "fix", "refactor", "feature", "migrate")):
        add("testing-engineer")

    # 4. Security-first escalation for auth/db/firebase/android/api keywords
    if any(w in task_lower for w in ("auth", "login", "token", "password", "payment", "database", "api", "rules")):
        add("security-auditor")

    return selected


def build_workflow_plan(task_description: str, project_info: dict[str, Any]) -> dict[str, Any]:
    """Create a structured 13-step Smart Agent Workflow plan for a task."""
    stacks = list(project_info.get("detected_stacks", []))
    skills = select_skills(task_description, stacks)
    ui_applicable = any(s in stacks for s in ("flutter_dart", "react", "nextjs", "web_frontend")) or "ui-ux-engineer" in skills

    return {
        "task": task_description,
        "profile": project_info.get("suggested_profile", "balanced"),
        "detected_stacks": stacks,
        "selected_skills": skills,
        "ui_review_applicable": ui_applicable,
        "validators": project_info.get("validators", []),
        "workflow_steps": SMART_WORKFLOW_STEPS,
    }
