"""The book registry for cross-book references (hub change 0166, HF-DEC-003)."""

from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import support  # noqa: E402

from handbookforge import crossbook  # noqa: E402

REGISTRY = support.REPO_ROOT / "catalog" / "xref-books.yaml"
CATALOG = support.REPO_ROOT / "catalog" / "catalog.json"


class XrefRegistryTests(unittest.TestCase):
    def test_registry_loads_with_the_pinned_handbookforge(self) -> None:
        books = crossbook.load_registry(str(REGISTRY))
        self.assertIn("SA", books)

    def test_every_slug_is_a_listed_book(self) -> None:
        books = crossbook.load_registry(str(REGISTRY))
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
        listed = {book["slug"] for book in catalog["books"]}
        for key, entry in books.items():
            if "slug" in entry:
                with self.subTest(key=key):
                    self.assertIn(entry["slug"], listed)
                    crossbook.describe_book(key, entry, catalog)

    def test_every_listed_book_has_one_key(self) -> None:
        books = crossbook.load_registry(str(REGISTRY))
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
        slugs = [entry["slug"] for entry in books.values() if "slug" in entry]
        self.assertEqual(len(slugs), len(set(slugs)))
        self.assertEqual(set(slugs), {book["slug"] for book in catalog["books"]})

    def test_companions_belong_to_listed_books_and_point_to_case_sites(self) -> None:
        """Each book's worked-case sites (changes 0169 and 0170, HF-DEC-007), from CoreForge's registry."""
        import yaml

        from handbookforge import companions

        document = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
        sites = companions.load_companions(document, str(REGISTRY))
        # Every companion belongs to a registered book; the registry grows with each case site.
        self.assertLessEqual({"SA", "SW", "EA"}, set(sites))
        self.assertLessEqual(set(sites), set(document["books"]))
        for key, entries in sites.items():
            for site in entries:
                with self.subTest(key=key, site=site["title"]):
                    self.assertTrue(site["repository"].startswith("https://github.com/cesarcastrocuba/docforge-"))
                    self.assertTrue(site["site"].endswith("/"))
                    self.assertIn("/releases/latest/download/cases-index.json", companions.index_location(site))


if __name__ == "__main__":
    unittest.main()
