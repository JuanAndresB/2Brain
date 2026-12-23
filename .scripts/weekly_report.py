#!/usr/bin/env python3
"""Generador determinista de reporte semanal de salud para el vault 2Brain.

Sin dependencias externas (solo librería estándar de Python 3).
Solo lectura por defecto (imprime Markdown en stdout).
Usa --write-agent-inbox para guardar un borrador en 90 Agent-Inbox/.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parent.parent
INBOX_DIR = VAULT_ROOT / "00 Inbox"
PROJECTS_DIR = VAULT_ROOT / "10 Projects"
SOURCES_DIR = VAULT_ROOT / "40 Sources"
DAILY_DIR = VAULT_ROOT / "50 Daily"
AGENT_INBOX_DIR = VAULT_ROOT / "90 Agent-Inbox"
LINT_SCRIPT = VAULT_ROOT / ".scripts" / "lint_vault.py"

STALE_PROJECT_DAYS = 14
DAILY_LOOKBACK_DAYS = 7
EMPTY_YAML_VALUES = {"", "null", "~", "[]"}
DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")


def parse_frontmatter(text: str) -> dict[str, str]:
    """Extrae pares clave: valor simples del frontmatter YAML."""
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return {}
    lines = text.splitlines()
    data: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return data
        match = re.match(r"^([A-Za-z0-9_-]+)\s*:(.*)$", line)
        if match:
            key = match.group(1)
            val = match.group(2).strip()
            if len(val) >= 2 and (
                (val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")
            ):
                val = val[1:-1].strip()
            data[key] = val
    return {}


def parse_iso_date(raw: str | None) -> dt.date | None:
    if not raw:
        return None
    match = DATE_RE.search(raw)
    if not match:
        return None
    try:
        return dt.date.fromisoformat(match.group(1))
    except ValueError:
        return None


def list_markdown_files(directory: Path) -> list[Path]:
    if not directory.exists():
        return []
    return sorted(p for p in directory.rglob("*.md") if p.is_file())


def rel_posix(path: Path) -> str:
    return path.relative_to(VAULT_ROOT).as_posix()


def collect_pending_notes(directory: Path) -> list[str]:
    """Lista notas pendientes en bandejas (00 Inbox/ o 90 Agent-Inbox/)."""
    pending: list[str] = []
    for md in list_markdown_files(directory):
        fm = parse_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
        status = fm.get("status", "").lower()
        if status in {"reviewed", "done", "archived"}:
            continue
        pending.append(rel_posix(md))
    return pending


def collect_sources_status() -> tuple[list[str], list[str]]:
    unread: list[str] = []
    reading: list[str] = []
    for md in list_markdown_files(SOURCES_DIR):
        fm = parse_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
        status = fm.get("status", "").lower()
        if status == "unread":
            unread.append(rel_posix(md))
        elif status == "reading":
            reading.append(rel_posix(md))
    return unread, reading


def collect_projects_health(today: dt.date) -> tuple[int, list[str], list[tuple[str, int]]]:
    active_count = 0
    missing_next_action: list[str] = []
    stale_projects: list[tuple[str, int]] = []

    for md in list_markdown_files(PROJECTS_DIR):
        fm = parse_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
        if fm.get("status", "").lower() != "active":
            continue
        active_count += 1
        rel = rel_posix(md)

        next_action = fm.get("next_action", "").strip()
        if next_action.lower() in EMPTY_YAML_VALUES:
            missing_next_action.append(rel)

        last_touched = parse_iso_date(fm.get("updated")) or parse_iso_date(fm.get("created"))
        if last_touched is not None:
            age_days = (today - last_touched).days
            if age_days > STALE_PROJECT_DAYS:
                stale_projects.append((rel, age_days))

    return active_count, missing_next_action, stale_projects


def collect_recent_dailies(today: dt.date) -> list[str]:
    cutoff = today - dt.timedelta(days=DAILY_LOOKBACK_DAYS)
    recent: list[str] = []
    for md in list_markdown_files(DAILY_DIR):
        fm = parse_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
        dates = [
            parse_iso_date(md.stem),
            parse_iso_date(fm.get("created")),
            parse_iso_date(fm.get("updated")),
        ]
        if any(d is not None and d >= cutoff for d in dates):
            recent.append(rel_posix(md))
    return sorted(recent, reverse=True)


def run_vault_lint() -> tuple[int, str]:
    if not LINT_SCRIPT.exists():
        return 1, "No se encontró .scripts/lint_vault.py"
    proc = subprocess.run(
        [sys.executable, str(LINT_SCRIPT), "--orphans"],
        cwd=str(VAULT_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    output = (proc.stdout + ("\n" + proc.stderr if proc.stderr else "")).strip()
    return proc.returncode, output


def format_bullet_list(items: list[str], empty_message: str) -> list[str]:
    if not items:
        return [f"- _{empty_message}_"]
    return [f"- `{item}`" for item in items]


def build_report(today: dt.date, week_label: str) -> str:
    inbox_pending = collect_pending_notes(INBOX_DIR)
    agent_pending = collect_pending_notes(AGENT_INBOX_DIR)
    unread_sources, reading_sources = collect_sources_status()
    active_projects, missing_next_action, stale_projects = collect_projects_health(today)
    recent_dailies = collect_recent_dailies(today)
    lint_code, lint_output = run_vault_lint()

    lint_status = "OK (0 errores)" if lint_code == 0 else f"FALLO (código {lint_code})"

    lines: list[str] = [
        f"# Reporte Semanal 2Brain — {week_label}",
        "",
        f"- **Fecha de generación:** `{today.isoformat()}`",
        f"- **Estado del linter:** {lint_status}",
        "",
        "## 1. Bandejas pendientes",
        "",
        f"### `00 Inbox/` ({len(inbox_pending)})",
        *format_bullet_list(inbox_pending, "Sin capturas pendientes."),
        "",
        f"### `90 Agent-Inbox/` ({len(agent_pending)})",
        *format_bullet_list(agent_pending, "Sin borradores de agente pendientes."),
        "",
        "## 2. Fuentes externas (`40 Sources/`)",
        "",
        f"- **Sin leer (`unread`):** {len(unread_sources)}",
        f"- **En lectura (`reading`):** {len(reading_sources)}",
    ]

    if unread_sources or reading_sources:
        lines.append("")
        for item in unread_sources:
            lines.append(f"- `[unread]` `{item}`")
        for item in reading_sources:
            lines.append(f"- `[reading]` `{item}`")

    lines.extend([
        "",
        f"## 3. Salud de Proyectos Activos (`10 Projects/` — {active_projects} activos)",
        "",
        f"### Sin `next_action` ({len(missing_next_action)})",
        *format_bullet_list(missing_next_action, "Todos los proyectos activos tienen `next_action`."),
        "",
        f"### Sin actualizar en más de {STALE_PROJECT_DAYS} días ({len(stale_projects)})",
    ])

    if stale_projects:
        for rel, days in stale_projects:
            lines.append(f"- `{rel}` ({days} días sin cambios)")
    else:
        lines.append(f"- _Ningún proyecto activo supera los {STALE_PROJECT_DAYS} días sin actualizar._")

    lines.extend([
        "",
        f"## 4. Actividad en `50 Daily/` (últimos {DAILY_LOOKBACK_DAYS} días: {len(recent_dailies)})",
        "",
        *format_bullet_list(recent_dailies, "Sin notas diarias en los últimos 7 días."),
        "",
        "## 5. Resumen de `lint_vault.py --orphans`",
        "",
        "```text",
        lint_output,
        "```",
        "",
    ])

    return "\n".join(lines)


def write_agent_inbox_note(today: dt.date, week_label: str, report_body: str) -> Path:
    AGENT_INBOX_DIR.mkdir(parents=True, exist_ok=True)
    target = AGENT_INBOX_DIR / f"{week_label} - Reporte Semanal.md"
    frontmatter = "\n".join([
        "---",
        "type: agent-draft",
        "status: pending",
        f"created: {today.isoformat()}",
        f"updated: {today.isoformat()}",
        "up:",
        '  - "[[Home]]"',
        "tags:",
        "  - weekly-review",
        "  - system",
        "---",
        "",
    ])
    full_content = (frontmatter + report_body).replace("\r\n", "\n").replace("\r", "\n")
    target.write_bytes(full_content.encode("utf-8"))
    return target


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Genera un reporte semanal determinista del estado del vault 2Brain."
    )
    parser.add_argument(
        "--write-agent-inbox",
        action="store_true",
        help="Guardar además el reporte en 90 Agent-Inbox/YYYY-Www - Reporte Semanal.md.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    today = dt.date.today()
    iso_year, iso_week, _ = today.isocalendar()
    week_label = f"{iso_year}-W{iso_week:02d}"

    report = build_report(today, week_label)
    if args.write_agent_inbox:
        target = write_agent_inbox_note(today, week_label, report)
        print(f"Reporte guardado en: {rel_posix(target)}", file=sys.stderr)

    print(report, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
