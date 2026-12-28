"""The Explore pages (hub change 0189): records joined with what each book does with them."""

from __future__ import annotations

import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import support  # noqa: E402

sys.path.insert(0, str(support.REPO_ROOT))

from docsite import explore  # noqa: E402

URL = "https://example.github.io/handbook-x/"
SECTION = {"number": "1.2", "title": "1.2 Agents", "url": URL + "ch01.html#sec_1_2"}
RECORDS = {
    "sources": {
        "iso-x": {"kind": "standard", "citation": "ISO X:2023. *Title*.", "label": "ISO X", "year": 2023},
        "web-y": {"kind": "web", "citation": "Y. *A page*. 2026.", "url": "https://example.org/y"},
    },
    "terms": {"agent": {"term": "Agent", "definition": "Chooses its steps.", "source": "book:X:1.2"}},
    "products": {},
}
BOOK = {
    "slug": "x-handbook", "key": "X", "title": "X Handbook", "reading_url": URL, "edition": "1.0.0",
    "published": "2026-12-28", "library": True,
    "numbers": {"chapters": 2, "appendices": 1, "sections": 5, "figures": 3, "tables": 4, "words": 900,
                "cases": 6, "videos": 2, "audio": 2, "video_minutes": 3},
    "cites": {"sources": {"iso-x": [SECTION]}, "terms": {}, "products": {}},
    "used": {"sources": ["iso-x", "web-y"], "terms": ["agent"], "products": []},
    "defined": {"agent": [SECTION]},
    "sections": {"1.2": {"url": SECTION["url"], "title": "1.2 Agents"}},
    "lock": {"commit": "0" * 40, "sources": {"iso-x": RECORDS["sources"]["iso-x"],
                                           "web-y": {**RECORDS["sources"]["web-y"], "url": "https://old"}}},
}
OTHER = {**{k: BOOK[k] for k in ("numbers", "reading_url", "edition", "published")},
         "slug": "z-handbook", "key": "Z", "title": "Z Handbook", "library": False}


class ExploreTests(unittest.TestCase):
    def setUp(self) -> None:
        self.pages = explore.pages(RECORDS, [BOOK, OTHER], support.REPO_ROOT)

    def test_every_page_is_written(self) -> None:
        for path in ("explore/index.qmd", "explore/dictionary.qmd", "explore/standards.qmd",
                     "explore/references.qmd", "explore/review-status.qmd", "project/review-work.qmd",
                     "explore/dictionary/agent.qmd", "explore/standards/iso-x.qmd"):
            self.assertIn(path, self.pages)
        # Only standards, frameworks, laws and guidelines get a page of their own.
        self.assertNotIn("explore/standards/web-y.qmd", self.pages)

    def test_a_standard_lists_the_sections_that_cite_it(self) -> None:
        body = self.pages["explore/standards/iso-x.qmd"][2]
        self.assertIn(SECTION["url"], body)
        self.assertIn("1 section in 1 handbook", body)

    def test_a_term_links_its_defining_section(self) -> None:
        body = self.pages["explore/dictionary/agent.qmd"][2]
        self.assertIn(f"[1.2 Agents]({SECTION['url']})", body)

    def test_a_changed_record_is_a_section_to_review(self) -> None:
        self.assertEqual([c["key"] for c in explore.changes(BOOK, RECORDS)], ["web-y"])
        self.assertIn("1 to review", self.pages["explore/review-status.qmd"][2])
        self.assertIn("| url |", self.pages["project/review-work.qmd"][2])
        self.assertIn("join at their next edition", self.pages["explore/review-status.qmd"][2])

    def test_numbers_and_totals(self) -> None:
        self.assertEqual(explore.totals([BOOK, OTHER])["figures"], 6)
        self.assertIn("2 handbooks, 4 chapters", explore.home_line([BOOK, OTHER]))
        self.assertIn("| Figures | 3 |", explore.book_numbers_section(BOOK))
        self.assertIn("4 chapter videos and 4 podcast episodes", explore.home_line([BOOK, OTHER]))

    def test_numbers_are_counted_from_the_manuscript(self) -> None:
        with tempfile.TemporaryDirectory() as scratch:
            archive = Path(scratch) / "source.zip"
            with zipfile.ZipFile(archive, "w") as z:
                z.writestr("book.yaml", "id: x\n")
                z.writestr("manuscript/chapters/ch01.qmd",
                           "# 1 One\n\n## 1.1 Part {#sec-part}\n\nSome words here.\n\n"
                           "![Figure 1.1 — A](a.png){#fig-1-1}\n\n| A | B |\n| --- | --- |\n| 1 | 2 |\n\n"
                           "<!-- library:glossary terms -->\n| T | M |\n| --- | --- |\n<!-- /library -->\n")
            root = explore._extract(archive.read_bytes(), Path(scratch) / "out")
            numbers = explore.book_numbers(root, cases=2)
        self.assertEqual((numbers["chapters"], numbers["sections"], numbers["figures"], numbers["tables"]),
                         (1, 1, 1, 1))
        self.assertEqual(numbers["cases"], 2)

    def test_the_deployed_site_reads_releases_only(self) -> None:
        # A Git ref (--ref) is for a local preview; a workflow never shows a branch as an edition.
        for name in ("portal-pages.yml", "ci.yml"):
            text = (support.REPO_ROOT / ".github/workflows" / name).read_text(encoding="utf-8")
            self.assertIn("python -m docsite fetch-books\n", text)
            self.assertNotIn("--ref", text)


if __name__ == "__main__":
    unittest.main()
