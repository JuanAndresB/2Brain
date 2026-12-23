#!/usr/bin/env python3
"""Validador ligero y multiplataforma (macOS + Windows) para el vault 2Brain.

Sin dependencias externas (solo librería estándar de Python 3).
Comprueba:
  1. Nombres de archivo/carpeta incompatibles con Windows (: ? * " < > |, nombres reservados, etc.)
  2. Colisiones de mayúsculas/minúsculas dentro del mismo directorio
  3. Saltos de línea CRLF en archivos de texto (.md, .base, .json, .yml, .yaml, .py)
  4. Validez JSON en .obsidian/ y archivos .json del vault
  5. Estructura básica de vistas Obsidian Bases en _system/bases/*.base
  6. Frontmatter YAML mínimo (type, created) en notas fuera de 00 Inbox/ y _system/
  7. Proyectos activos en 10 Projects/ sin next_action definido
  8. Enlaces internos [[wikilinks]] rotos
  9. Archivos pesados (> 5 MB) que degradan el rendimiento de Git
 10. Resumen informativo de notas huérfanas (usa --orphans para listarlas)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parent.parent
IGNORED_DIRS = {".git", ".trash", "__pycache__", "node_modules"}
WINDOWS_INVALID_CHARS = re.compile(r'[:?*"<>|]')
WINDOWS_RESERVED = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}
CRLF_EXTENSIONS = {".md", ".base", ".json", ".yml", ".yaml", ".py"}
ORPHAN_EXEMPT_PREFIXES = ("_system/", "00 Inbox/", "50 Daily/")
WIKILINK_RE = re.compile(r"!?\[\[([^\]]+)\]\]")
CODE_BLOCK_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`]+`")
MAX_FILE_BYTES = 5 * 1024 * 1024  # 5 MB


def check_filenames_and_sizes(errors: list[str], warnings: list[str]) -> list[Path]:
    all_files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(VAULT_ROOT):
        dirnames[:] = [d for d in dirnames if d not in IGNORED_DIRS]
        current_dir = Path(dirpath)

        # Colisiones case-insensitive en el mismo directorio
        seen_lower: dict[str, str] = {}
        for entry in dirnames + filenames:
            low = entry.lower()
            if low in seen_lower:
                rel = (current_dir / entry).relative_to(VAULT_ROOT).as_posix()
                errors.append(f"Colisión de mayúsculas/minúsculas (rompe Mac/Windows): {rel}")
            seen_lower[low] = entry

            # Caracteres prohibidos en Windows
            if WINDOWS_INVALID_CHARS.search(entry):
                rel = (current_dir / entry).relative_to(VAULT_ROOT).as_posix()
                errors.append(f"Nombre incompatible con Windows (carácter prohibido): {rel}")

            if entry.endswith((" ", ".")):
                if entry not in {".", ".."}:
                    rel = (current_dir / entry).relative_to(VAULT_ROOT).as_posix()
                    errors.append(f"Nombre incompatible con Windows (termina en espacio o punto): {rel}")

            stem = Path(entry).stem.upper()
            if stem in WINDOWS_RESERVED:
                rel = (current_dir / entry).relative_to(VAULT_ROOT).as_posix()
                errors.append(f"Nombre reservado de Windows: {rel}")

        for fname in filenames:
            fpath = current_dir / fname
            all_files.append(fpath)
            rel_posix = fpath.relative_to(VAULT_ROOT).as_posix()
            if rel_posix.startswith(".obsidian/plugins/"):
                continue
            try:
                size = fpath.stat().st_size
                if size > MAX_FILE_BYTES:
                    mb = size / (1024 * 1024)
                    warnings.append(f"Archivo pesado para Git ({mb:.1f} MB > 5 MB): {rel_posix}")
            except OSError:
                pass

    return all_files


def check_crlf(all_files: list[Path], warnings: list[str]) -> None:
    for fpath in sorted(all_files):
        if fpath.suffix.lower() not in CRLF_EXTENSIONS:
            continue
        rel = fpath.relative_to(VAULT_ROOT).as_posix()
        if rel.startswith(".obsidian/plugins/"):
            continue
        try:
            raw = fpath.read_bytes()
        except OSError:
            continue
        if b"\r\n" in raw:
            warnings.append(f"Saltos de línea CRLF detectados (usa LF para Mac/Windows): {rel}")


def check_json_files(all_files: list[Path], errors: list[str]) -> None:
    for fpath in sorted(all_files):
        if fpath.suffix.lower() != ".json":
            continue
        try:
            json.loads(fpath.read_text(encoding="utf-8"))
        except Exception as exc:
            rel = fpath.relative_to(VAULT_ROOT).as_posix()
            errors.append(f"JSON inválido en {rel}: {exc}")


def check_bases(errors: list[str]) -> None:
    bases_dir = VAULT_ROOT / "_system" / "bases"
    if not bases_dir.exists():
        return
    for bfile in sorted(bases_dir.glob("*.base")):
        rel = bfile.relative_to(VAULT_ROOT).as_posix()
        try:
            content = bfile.read_text(encoding="utf-8")
        except Exception as exc:
            errors.append(f"No se pudo leer vista Base {rel}: {exc}")
            continue
        if not content.strip():
            errors.append(f"Vista Base vacía: {rel}")
            continue
        if not re.search(r"^views\s*:", content, re.MULTILINE):
            errors.append(f"Vista Base sin bloque 'views:' válido: {rel}")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None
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
    return None


def check_markdown(all_files: list[Path], errors: list[str], warnings: list[str]) -> list[str]:
    # Construir índice de destinos válidos (por ruta relativa con/sin .md y por nombre base)
    valid_targets: set[str] = set()
    target_to_md: dict[str, set[str]] = {}
    md_files: list[Path] = []

    for fpath in all_files:
        rel_posix = fpath.relative_to(VAULT_ROOT).as_posix()
        valid_targets.add(rel_posix.lower())
        valid_targets.add(fpath.name.lower())
        if fpath.suffix.lower() == ".md":
            md_files.append(fpath)
            keys = {
                rel_posix.lower(),
                fpath.name.lower(),
                rel_posix[:-3].lower(),
                fpath.stem.lower(),
            }
            valid_targets.update(keys)
            for k in keys:
                target_to_md.setdefault(k, set()).add(rel_posix)

    linked_notes: set[str] = set()

    for md in sorted(md_files):
        rel_posix = md.relative_to(VAULT_ROOT).as_posix()
        if rel_posix.startswith("_system/"):
            continue

        content = md.read_text(encoding="utf-8")

        # Verificar frontmatter mínimo fuera de 00 Inbox/
        fm: dict[str, str] | None = None
        if not rel_posix.startswith("00 Inbox/"):
            fm = parse_frontmatter(content)
            if fm is None:
                warnings.append(f"Nota sin frontmatter YAML: {rel_posix}")
            else:
                missing = {"type", "created"} - set(fm.keys())
                if missing:
                    warnings.append(
                        f"Frontmatter incompleto en {rel_posix} (falta: {', '.join(sorted(missing))})"
                    )

        # Verificar proyectos activos sin next_action
        if rel_posix.startswith("10 Projects/") and fm is not None:
            if fm.get("status", "").lower() == "active":
                next_action = fm.get("next_action", "")
                if next_action.lower() in {"", "null", "~", "[]"}:
                    warnings.append(f"Proyecto activo sin next_action: {rel_posix}")

        # Verificar wikilinks rotos y registrar enlaces entrantes
        cleaned = CODE_BLOCK_RE.sub("", content)
        cleaned = INLINE_CODE_RE.sub("", cleaned)
        for match in WIKILINK_RE.finditer(cleaned):
            raw_target = match.group(1).strip()
            # Quitar alias |... y ancla #...
            target = raw_target.split("|", 1)[0].split("#", 1)[0].strip()
            if not target or "{{" in target or "..." in target:
                continue
            target_low = target.lower()
            if target_low not in valid_targets:
                warnings.append(f"Enlace roto [[{raw_target}]] en {rel_posix}")
            elif target_low in target_to_md:
                for dest in target_to_md[target_low]:
                    if dest != rel_posix:
                        linked_notes.add(dest)

    # Identificar notas huérfanas (excluyendo raíz, _system/, 00 Inbox/ y 50 Daily/)
    orphans: list[str] = []
    for md in sorted(md_files):
        rel_posix = md.relative_to(VAULT_ROOT).as_posix()
        if "/" not in rel_posix or rel_posix.startswith(ORPHAN_EXEMPT_PREFIXES):
            continue
        if rel_posix not in linked_notes:
            orphans.append(rel_posix)

    return orphans


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validador ligero y multiplataforma (macOS + Windows) para el vault 2Brain."
    )
    parser.add_argument(
        "--orphans",
        action="store_true",
        help="Listar las notas huérfanas (sin enlaces entrantes) detectadas en el vault.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    errors: list[str] = []
    warnings: list[str] = []

    all_files = check_filenames_and_sizes(errors, warnings)
    check_crlf(all_files, warnings)
    check_json_files(all_files, errors)
    check_bases(errors)
    orphans = check_markdown(all_files, errors, warnings)

    print(f"Vault auditado: {VAULT_ROOT.name} ({len(all_files)} archivos)")
    if orphans:
        if args.orphans:
            print(f"\nNotas huérfanas ({len(orphans)}):")
            for o in orphans:
                print(f"  [INFO] {o}")
        else:
            print(f"Notas huérfanas: {len(orphans)} (usa --orphans para listarlas)")
    else:
        print("Notas huérfanas: 0")

    if warnings:
        print(f"\nAvisos ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")
    if errors:
        print(f"\nErrores ({len(errors)}):")
        for e in errors:
            print(f"  [ERROR] {e}")
        return 1

    print("\nOK: Sin errores de compatibilidad ni de integridad.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
