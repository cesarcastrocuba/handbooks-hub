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
                                           "web-y": {**RECORDS["sources"]["web-y"], "citation": "Y. *Old title*. 2025."}}},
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
        self.assertIn("| citation |", self.pages["project/review-work.qmd"][2])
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

    def test_a_detail_page_opens_its_place_in_the_menu(self) -> None:
        page = (
            '<nav class="site-crumbs" aria-label="Breadcrumb"><a href="../../index.html">Home</a>'
            '<span aria-current="page">ISO X</span></nav>'
            '<button type="button" class="sidebar-item-text sidebar-item-toggle sidebar-link text-start collapsed" '
            'data-bs-toggle="collapse" data-bs-target="#quarto-sidebar-section-7" aria-controls="quarto-sidebar-section-7" '
            'aria-expanded="false">\n <span class="handbook-nav-mark" aria-hidden="true"></span>'
            '<span class="menu-text" id="quarto-sidebar-section-7-label">Explore</span></button>'
            '<ul id="quarto-sidebar-section-7" aria-labelledby="x" class="collapse list-unstyled sidebar-section depth1 ">'
            '<li class="sidebar-item"><a href="../../explore/standards.html" class="sidebar-item-text sidebar-link">'
            'Standards and laws</a></li></ul>'
        )
        html = explore.detail_chrome(page, "standards", "iso-x")
        self.assertIn('<a href="../index.html">Explore</a><a href="../standards.html">Standards and laws</a>', html)
        self.assertIn('aria-expanded="true"', html)
        self.assertIn("depth1 show", html)
        self.assertIn('href="iso-x.html" class="sidebar-item-text sidebar-link handbook-nav-practice active" aria-current="page"', html)
        self.assertEqual(explore.detail_chrome(html, "standards", "iso-x"), html)

    def test_a_new_address_leaves_nothing_to_review(self) -> None:
        moved = {**RECORDS, "sources": {**RECORDS["sources"], "iso-x": {**RECORDS["sources"]["iso-x"], "url": "https://iso"}}}
        self.assertNotIn("iso-x", [c["key"] for c in explore.changes(BOOK, moved)])

    def test_term_names_and_related_terms(self) -> None:
        self.assertTrue(explore._term_pattern("Acceptance (of risk)").search("the acceptance was recorded"))
        self.assertFalse(explore._term_pattern("RAG").search("a rag doll"))
        records = {**RECORDS, "terms": {**RECORDS["terms"],
                                        "registry": {"term": "Agent registry", "definition": "The list of every agent."}}}
        self.assertEqual(explore.related_terms("agent", records), ["registry"])

    def test_dictionary_fields_make_the_term_page(self) -> None:
        records = {**RECORDS, "areas": {"ai": {"title": "AI"}}, "terms": {
            "agent": {**RECORDS["terms"]["agent"], "areas": ["ai"], "broader": ["system"], "not_confused_with": ["bot"],
                      "note": "A bot only answers.", "reviewed": "2026-12-28",
                      "example": {"text": "An agent books a delivery.", "source": "book:X:1.2"}},
            "system": {"term": "System", "definition": "Infers.", "source": "book:X:1.2", "areas": ["ai"]},
            "bot": {"term": "Bot", "definition": "Answers.", "source": "book:X:1.2", "areas": ["ai"],
                    "full_name": "Chat robot"}}}
        self.assertEqual(explore.term_problems(records), [])
        pages = explore.pages(records, [BOOK], support.REPO_ROOT)
        agent = pages["explore/dictionary/agent.qmd"][2]
        for text in ("Area: AI", "## Example", "From: X, section [1.2 Agents]", "A bot only answers.",
                     "[Bot](bot.qmd)", "Broader: [System](system.qmd)", "28 December 2026"):
            self.assertIn(text, agent)
        self.assertIn("Narrower: [Agent](agent.qmd)", pages["explore/dictionary/system.qmd"][2])
        self.assertIn("- Chat robot: see [Bot](dictionary/bot.qmd)", pages["explore/dictionary.qmd"][2])
        # Dictionary-only fields leave no section to review.
        book = {**BOOK, "lock": {**BOOK["lock"], "terms": {"agent": RECORDS["terms"]["agent"]}}}
        self.assertNotIn("agent", [c["key"] for c in explore.changes(book, records)])

    def test_dictionary_field_problems(self) -> None:
        records = {**RECORDS, "areas": {"ai": {"title": "AI"}}, "terms": {"agent": {
            **RECORDS["terms"]["agent"], "areas": ["law"], "broader": ["agent"], "reviewed": "soon",
            "example": {"text": "x", "source": "chapter 1"}}}}
        problems = " ".join(explore.term_problems(records))
        for text in ("areas names unknown law", "names itself", "example needs", "reviewed must be a date"):
            self.assertIn(text, problems)

    def test_the_lists_say_which_books_they_cover(self) -> None:
        for path in ("explore/dictionary.qmd", "explore/standards.qmd", "explore/references.qmd"):
            self.assertIn("So far the records come from X; the other 1 handbooks join", self.pages[path][2])

    def test_a_list_page_passes_through_explore(self) -> None:
        html = ('<nav class="site-crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a>'
                '<span aria-current="page">Dictionary</span></nav>')
        once = explore.list_chrome(html)
        self.assertIn('<a href="index.html">Explore</a><span aria-current="page">Dictionary', once)
        self.assertEqual(explore.list_chrome(once), once)

    def test_the_library_terms_are_valid(self) -> None:
        records = explore.load_records(support.REPO_ROOT / "library")
        self.assertEqual(explore.term_problems(records), [])


if __name__ == "__main__":
    unittest.main()
