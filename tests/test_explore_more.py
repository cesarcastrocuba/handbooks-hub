"""Explore, second part: catalogue, figures, tables and media read from a book, and their pages."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import support  # noqa: E402

sys.path.insert(0, str(support.REPO_ROOT))
from docsite import explore_more  # noqa: E402

URL = "https://example.github.io/handbook-x/"
SECTIONS = {"2": {"url": URL + "ch02.html#sec_2", "title": "2. Strategy"}, "2.6": {"url": URL + "ch02.html#sec_2_6", "title": "2.6 Strategy"},
            "4.3.2": {"url": URL + "ch04.html#sec_4_3_2", "title": "4.3.2 Break-even"}}
CATALOGUE = """# Appendix E

| Pattern | Problem it solves | Solution in brief | Section |
| :--- | :--- | :--- | :--- |
| Strategy on one page | A long document stops no proposal | One page | 2.6 |

: Patterns

| Anti-pattern | What goes wrong | Section |
| :--- | :--- | :--- |
| *Pilot forever* | Nothing ends | 4.3.2, 9.9 |
"""
CHAPTER = """# 2 Strategy

## 2.6 Strategy {#sec_2_6}

![Figure 2.1 — One page of strategy](../../assets/diagrams/rendered/ch02.png){#fig-2-1 width="100%"}

| A | B |
| :--- | :--- |
| 1 | 2 |

: Two columns
"""


class ExploreMoreTests(unittest.TestCase):
    def setUp(self) -> None:
        self.scratch = tempfile.TemporaryDirectory()
        root = Path(self.scratch.name)
        (root / "manuscript" / "appendices").mkdir(parents=True)
        (root / "manuscript" / "chapters").mkdir()
        (root / "manuscript" / "appendices" / "appendix-e-pattern-catalog.qmd").write_text(CATALOGUE, encoding="utf-8")
        (root / "manuscript" / "chapters" / "ch02.qmd").write_text(CHAPTER, encoding="utf-8")
        (root / "media.lock.json").write_text(json.dumps({"links": {"spotify": "https://example.org/s"}, "videos": [
            {"language": "en", "title": "Chapter 2", "seconds": 90,
             "files": {"mp4": "https://github.com/o/r/releases/download/v1.2.0/ch02.mp4", "mp3": "https://x/ch02.mp3"}},
            {"language": "es", "title": "Capítulo 2", "seconds": 90, "files": {"mp4": "https://x/es.mp4"}}]}), encoding="utf-8")
        self.items = explore_more.book_items(root, SECTIONS, URL)
        self.book = {"slug": "x-handbook", "key": "X", "title": "X Handbook", "reading_url": URL, "edition": "1.3.0",
                     "numbers": {"chapters": 1, "figures": 1, "tables": 1, "videos": 1, "cases": 2},
                     "series": {"id": "architecture", "title": "Architecture trilogy", "position": 1},
                     "case_site": "https://example.github.io/cases/", "library": False, **self.items}

    def tearDown(self) -> None:
        self.scratch.cleanup()

    def test_the_catalogue_is_read_with_its_sections(self) -> None:
        entries = self.items["catalogue"]
        self.assertEqual([(e["kind"], e["name"]) for e in entries],
                         [("pattern", "Strategy on one page"), ("anti-pattern", "Pilot forever")])
        self.assertEqual([s["number"] for s in entries[1]["sections"]], ["4.3.2"])

    def test_figures_tables_and_media(self) -> None:
        figure = self.items["figures"][0]
        self.assertEqual((figure["number"], figure["caption"]), ("2.1", "One page of strategy"))
        self.assertEqual(figure["image"], URL + "assets/diagrams/rendered/ch02.png")
        self.assertEqual(figure["place"]["number"], "2.6")
        self.assertEqual(sorted(t["caption"] for t in self.items["tables"]), ["", "Patterns", "Two columns"])
        self.assertIn(["Anti-pattern", "What goes wrong", "Section"], [t["columns"] for t in self.items["tables"]])
        self.assertEqual(len(self.items["media"]["items"]), 1)
        self.assertEqual(self.items["media"]["items"][0]["made_from"], "1.2.0")

    def test_pages(self) -> None:
        records = {"products": {"tool-a": {"name": "Tool A", "url": "https://a", "category": "model-gateway",
                                           "licence": "MIT", "status": "active", "reviewed": "2026-12-28"}},
                   "sources": {}, "terms": {}}
        pages = explore_more.pages(records, [self.book])
        self.assertIn("Strategy on one page", pages["explore/patterns.qmd"][2])
        self.assertIn("All 1 handbooks are covered", pages["explore/patterns.qmd"][2])
        self.assertIn('loading="lazy"', pages["explore/figures.qmd"][2])
        self.assertIn("Two columns", pages["explore/tables.qmd"][2])
        self.assertIn("| 1.2.0 | 1.3.0 |", pages["explore/media.qmd"][2])
        self.assertIn("[2](https://example.github.io/cases/) | Not yet |", pages["explore/map.qmd"][2])
        self.assertIn("[1](tables.qmd#book=X)", pages["explore/map.qmd"][2])
        self.assertIn("[1](chapters.qmd#book-x)", pages["explore/map.qmd"][2])
        self.assertIn("- [2. Strategy](" + URL + "ch02.html#sec_2)", pages["explore/chapters.qmd"][2])
        self.assertIn("explore-zoom", pages["explore/figures.qmd"][2])
        self.assertIn('data-kind="audio"', pages["explore/media.qmd"][2])
        self.assertIn("Columns: Anti-pattern · What goes wrong · Section", pages["explore/tables.qmd"][2])
        self.assertIn("## Model gateway", pages["explore/tools.qmd"][2])
        self.assertIn("not recommendations", pages["explore/tools.qmd"][1])


if __name__ == "__main__":
    unittest.main()
