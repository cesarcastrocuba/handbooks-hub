"""The library site's builder (HUB-DEC-069): pages, links, redirects and llms.txt from the catalog."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import support  # noqa: E402

sys.path.insert(0, str(support.REPO_ROOT))

from docsite import build  # noqa: E402


class DocsiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.scratch = tempfile.TemporaryDirectory()
        cls.out = Path(cls.scratch.name) / "_docsite"
        build.build_site(cls.out, log=lambda _: None)
        cls.catalog = build.load_catalog()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.scratch.cleanup()

    def test_every_relative_link_resolves(self) -> None:
        self.assertEqual(build.check_site(self.out), [])

    def test_a_page_per_series_and_per_book(self) -> None:
        for series in build.series_of(self.catalog):
            self.assertTrue((self.out / series.path).is_file(), series.path)
            for book in series.books:
                page = (self.out / build.book_path(book)).read_text(encoding="utf-8")
                self.assertIn(book["reading_url"], page)
                self.assertIn(book["latest_release"]["checksums_url"], page)
                for url in (book["latest_release"].get("assets") or {}).values():
                    self.assertIn(url, page)

    def test_every_procedure_of_the_runbook_is_a_guide(self) -> None:
        for cut in build.CUTS:
            self.assertTrue((self.out / cut.path).is_file(), cut.path)

    def test_moved_notes_and_internal_documents_stay_off_the_site(self) -> None:
        self.assertIn("docs/implementation-plan.md", build.OFF_SITE)
        self.assertIn("docs/onboarding.md", build.OFF_SITE)
        self.assertFalse((self.out / "implementation-plan.md").exists())
        self.assertFalse((self.out / "onboarding.md").exists())

    def test_old_guide_addresses_redirect(self) -> None:
        for old, new in build.FORGE_GUIDES.items():
            self.assertIn(build.FORGE_URL + new, (self.out / old).read_text(encoding="utf-8"))
        self.assertIn(build.DESIGNFORGE_LOOK, (self.out / "design.html").read_text(encoding="utf-8"))

    def test_llms_lists_every_book_and_the_context_when_given(self) -> None:
        text = build.llms(self.catalog, frozenset({self.catalog["books"][0]["slug"]}))
        for book in build.books(self.catalog):
            self.assertIn(book["title"], text)
        self.assertIn("## Context", text)
        self.assertNotIn("## Context", build.llms(self.catalog))


if __name__ == "__main__":
    unittest.main()
