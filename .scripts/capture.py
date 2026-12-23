#!/usr/bin/env python3
"""Captura ultrarrápida fuera de Obsidian para el vault 2Brain (macOS + Windows).

Sin dependencias externas (solo librería estándar de Python 3).
Uso:
  python3 .scripts/capture.py inbox "Titulo" --body "texto..." --url "https://..." --tags tag1,tag2
  python3 .scripts/capture.py daily "Apunte rápido"
  Añade --dry-run para previsualizar ruta y contenido sin escribir archivos.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parent.parent
INBOX_DIR = VAULT_ROOT / "00 Inbox"
DAILY_DIR = VAULT_ROOT / "50 Daily"
DAILY_LOG_HEADING = "## Log rápido (Interstitial Journaling)"

WINDOWS_FORBIDDEN_RE = re.compile(r'[?*"<>|\\/]')
CONTROL_CHARS_RE = re.compile(r"[\x00-\x1f\x7f]")
WHITESPACE_RE = re.compile(r"\s+")
WINDOWS_RESERVED_NAMES = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}


def sanitize_filename(title: str) -> str:
    """Convierte un título libre en un nombre de archivo seguro para macOS y Windows."""
    cleaned = title.replace(":", " -")
    cleaned = CONTROL_CHARS_RE.sub("", cleaned)
    cleaned = WINDOWS_FORBIDDEN_RE.sub("", cleaned)
    cleaned = WHITESPACE_RE.sub(" ", cleaned).strip(" .")

    if not cleaned:
        cleaned = "Captura"

    base = cleaned.split(".", 1)[0].upper()
    if base in WINDOWS_RESERVED_NAMES:
        cleaned = f"{cleaned}-nota"

    return cleaned


def parse_tags(raw_tags: str | None) -> list[str]:
    """Normaliza una lista de etiquetas separadas por comas."""
    if not raw_tags:
        return []
    seen: set[str] = set()
    result: list[str] = []
    for item in raw_tags.split(","):
        tag = item.strip().lstrip("#").strip()
        if not tag or tag.lower() in seen:
            continue
        seen.add(tag.lower())
        result.append(tag)
    return result


def resolve_unique_path(directory: Path, stem: str, suffix: str = ".md") -> Path:
    """Evita sobrescrituras y colisiones case-insensitive añadiendo -2, -3, ..."""
    existing_lower: set[str] = set()
    if directory.exists():
        existing_lower = {p.name.lower() for p in directory.iterdir()}

    candidate_name = f"{stem}{suffix}"
    if candidate_name.lower() not in existing_lower:
        return directory / candidate_name

    counter = 2
    while True:
        candidate_name = f"{stem}-{counter}{suffix}"
        if candidate_name.lower() not in existing_lower:
            return directory / candidate_name
        counter += 1


def format_yaml_list(key: str, items: list[str]) -> str:
    if not items:
        return f"{key}: []"
    lines = [f"{key}:"]
    for item in items:
        lines.append(f"  - {item}")
    return "\n".join(lines)


def build_inbox_note(
    title: str,
    today_iso: str,
    body: str | None = None,
    url: str | None = None,
    tags: list[str] | None = None,
) -> str:
    """Genera una nota de 00 Inbox/ conforme al esquema YAML de AGENTS.md."""
    tag_block = format_yaml_list("tags", tags or [])
    parts = [
        "---",
        "type: inbox",
        "status: pending",
        f"created: {today_iso}",
        f"updated: {today_iso}",
        "up: []",
        tag_block,
        "---",
        "",
        f"# {title.strip()}",
    ]

    if url and url.strip():
        parts.extend(["", f"- **URL:** {url.strip()}"])

    if body and body.strip():
        parts.extend(["", body.strip()])

    return "\n".join(parts).rstrip() + "\n"


def build_daily_fallback(today_iso: str, log_entry: str) -> str:
    """Estructura limpia de Daily Note si todavía no existe la nota de hoy."""
    lines = [
        "---",
        "type: daily",
        "status: pending",
        f"created: {today_iso}",
        f"updated: {today_iso}",
        "up: []",
        "tags:",
        "  - daily",
        "---",
        "",
        f"# {today_iso}",
        "",
        "## Foco del día (máx. 3)",
        "- [ ] ",
        "- [ ] ",
        "- [ ] ",
        "",
        DAILY_LOG_HEADING,
        log_entry,
        "",
        "## Aprendizajes / TIL / Decisiones",
        "- ",
        "",
        "## Cierre rápido",
        "- **Queda para mañana:** ",
        "- **Capturas para procesar en `00 Inbox/`:** ",
        "",
    ]
    return "\n".join(lines)


def insert_daily_log(existing_content: str, log_entry: str) -> str:
    """Inserta la entrada al final de la sección de Log rápido preservando LF."""
    normalized = existing_content.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalized.split("\n")

    heading_idx: int | None = None
    for idx, line in enumerate(lines):
        if line.strip() == DAILY_LOG_HEADING:
            heading_idx = idx
            break

    if heading_idx is None:
        base = normalized.rstrip("\n")
        return f"{base}\n\n{DAILY_LOG_HEADING}\n{log_entry}\n"

    # Buscar el final de la sección (justo antes del siguiente encabezado ##)
    next_heading_idx = len(lines)
    for idx in range(heading_idx + 1, len(lines)):
        if lines[idx].startswith("## "):
            next_heading_idx = idx
            break

    insert_at = next_heading_idx
    while insert_at > heading_idx + 1 and lines[insert_at - 1].strip() == "":
        insert_at -= 1

    lines.insert(insert_at, log_entry)
    return "\n".join(lines).rstrip("\n") + "\n"


def write_lf(path: Path, content: str) -> None:
    """Escribe un archivo UTF-8 garantizando saltos de línea LF en macOS y Windows."""
    path.parent.mkdir(parents=True, exist_ok=True)
    lf_content = content.replace("\r\n", "\n").replace("\r", "\n")
    path.write_bytes(lf_content.encode("utf-8"))


def preview_output(path: Path, content: str, action: str) -> None:
    rel = path.relative_to(VAULT_ROOT).as_posix()
    print(f"[DRY-RUN] Acción: {action}")
    print(f"[DRY-RUN] Ruta:   {rel}")
    print("--- CONTENIDO ---")
    print(content, end="" if content.endswith("\n") else "\n")
    print("-----------------")


def handle_inbox(args: argparse.Namespace) -> int:
    today_iso = dt.date.today().isoformat()
    safe_title = sanitize_filename(args.title)
    stem = f"{today_iso} - {safe_title}"
    target_path = resolve_unique_path(INBOX_DIR, stem)

    body = args.body
    if body == "-":
        body = sys.stdin.read()

    tags = parse_tags(args.tags)
    content = build_inbox_note(
        title=args.title,
        today_iso=today_iso,
        body=body,
        url=args.url,
        tags=tags,
    )

    if args.dry_run:
        preview_output(target_path, content, "crear nota en 00 Inbox/")
        return 0

    write_lf(target_path, content)
    print(f"Creado: {target_path.relative_to(VAULT_ROOT).as_posix()}")
    return 0


def handle_daily(args: argparse.Namespace) -> int:
    now = dt.datetime.now()
    today_iso = now.date().isoformat()
    time_str = now.strftime("%H:%M")
    log_entry = f"- {time_str} {args.entry.strip()}"
    target_path = DAILY_DIR / f"{today_iso}.md"

    if target_path.exists():
        existing = target_path.read_text(encoding="utf-8")
        content = insert_daily_log(existing, log_entry)
        action = "añadir entrada a Daily Note existente"
    else:
        content = build_daily_fallback(today_iso, log_entry)
        action = "crear Daily Note y añadir entrada"

    if args.dry_run:
        preview_output(target_path, content, action)
        return 0

    write_lf(target_path, content)
    print(f"Actualizado: {target_path.relative_to(VAULT_ROOT).as_posix()}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Captura rápida en 00 Inbox/ o 50 Daily/ para el vault 2Brain."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    inbox_parser = subparsers.add_parser(
        "inbox",
        help="Crear una nota nueva en 00 Inbox/ con nombre seguro para Windows.",
    )
    inbox_parser.add_argument("title", help="Título de la captura.")
    inbox_parser.add_argument(
        "--body",
        default=None,
        help="Texto del cuerpo (usa '-' para leer desde stdin).",
    )
    inbox_parser.add_argument(
        "--url",
        default=None,
        help="URL de referencia opcional.",
    )
    inbox_parser.add_argument(
        "--tags",
        default=None,
        help="Etiquetas separadas por comas (ej. ia,ideas).",
    )
    inbox_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Previsualizar ruta y contenido sin escribir ningún archivo.",
    )
    inbox_parser.set_defaults(func=handle_inbox)

    daily_parser = subparsers.add_parser(
        "daily",
        help="Añadir un apunte con hora al Log rápido de la Daily Note de hoy.",
    )
    daily_parser.add_argument("entry", help="Texto del apunte rápido.")
    daily_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Previsualizar ruta y contenido sin escribir ningún archivo.",
    )
    daily_parser.set_defaults(func=handle_daily)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
