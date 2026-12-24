#!/usr/bin/env python3
"""Tests unitarios (stdlib) para los scripts portables de 2Brain (.scripts/)."""

from __future__ import annotations

import datetime as dt
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import capture  # noqa: E402
import weekly_report  # noqa: E402


class TestCaptureScript(unittest.TestCase):
    def test_sanitize_filename_windows_forbidden_chars(self) -> None:
        self.assertEqual(
            capture.sanitize_filename('Idea: probar? *cosa* "nueva" <a|b> / \\'),
            "Idea - probar cosa nueva ab",
        )

    def test_sanitize_filename_reserved_windows_names(self) -> None:
        self.assertEqual(capture.sanitize_filename("CON"), "CON-nota")
        self.assertEqual(capture.sanitize_filename("prn"), "prn-nota")
        self.assertEqual(capture.sanitize_filename("   ...  "), "Captura")

    def test_parse_tags_deduplicates_and_cleans(self) -> None:
        self.assertEqual(
            capture.parse_tags(" #ia, arquitectura , IA, ,obsidian "),
            ["ia", "arquitectura", "obsidian"],
        )
        self.assertEqual(capture.parse_tags(None), [])

    def test_resolve_unique_path_case_insensitive_collision(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "2026-12-24 - Nota.md").write_text("x", encoding="utf-8")
            candidate = capture.resolve_unique_path(base, "2026-12-24 - nota")
            self.assertEqual(candidate.name, "2026-12-24 - nota-2.md")

    def test_build_inbox_note_has_valid_frontmatter(self) -> None:
        note = capture.build_inbox_note(
            title="Test Inbox",
            today_iso="2026-12-24",
            body="Contenido de prueba",
            url="https://example.com",
            tags=["pkm", "test"],
        )
        self.assertIn("type: inbox\n", note)
        self.assertIn("status: pending\n", note)
        self.assertIn("created: 2026-12-24\n", note)
        self.assertIn("updated: 2026-12-24\n", note)
        self.assertIn("up: []\n", note)
        self.assertIn("  - pkm\n  - test\n", note)
        self.assertIn("- **URL:** https://example.com", note)
        self.assertIn("Contenido de prueba", note)
        self.assertNotIn("\r\n", note)

    def test_insert_daily_log_entry_places_under_heading(self) -> None:
        existing = (
            "---\ntype: daily\nstatus: active\ncreated: 2026-12-24\n---\n\n"
            "## Log rápido (Interstitial Journaling)\n"
            "- 09:00 Inicio\n\n"
            "## Cierre rápido\n"
            "- Bien\n"
        )
        updated = capture.insert_daily_log(existing, "- 10:30 Segunda nota")
        log_idx = updated.index("- 09:00 Inicio")
        new_idx = updated.index("- 10:30 Segunda nota")
        close_idx = updated.index("## Cierre rápido")
        self.assertTrue(log_idx < new_idx < close_idx)


class TestWeeklyReportScript(unittest.TestCase):
    def test_parse_frontmatter_and_iso_date(self) -> None:
        md = '---\ntype: project\nstatus: "active"\nupdated: 2026-12-20\nnext_action: "Revisar"\n---\n# Hola\n'
        fm = weekly_report.parse_frontmatter(md)
        self.assertEqual(fm.get("type"), "project")
        self.assertEqual(fm.get("status"), "active")
        self.assertEqual(fm.get("next_action"), "Revisar")
        self.assertEqual(weekly_report.parse_iso_date(fm.get("updated")), dt.date(2026, 12, 20))
        self.assertIsNone(weekly_report.parse_iso_date("not-a-date"))

    def test_parse_frontmatter_without_yaml_returns_empty(self) -> None:
        self.assertEqual(weekly_report.parse_frontmatter("# Solo titulo\n"), {})


if __name__ == "__main__":
    unittest.main()
