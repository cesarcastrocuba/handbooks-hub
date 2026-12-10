"""Test helpers shared by the hub's own tests (catalog script, issue forms, workflows).

The toolkit is installed from a pinned HandbookForge release (requirements.txt); its own tests
live in HandbookForge.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = REPO_ROOT / "scripts"


def write_json(path: Path, data: object) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return path


def catalog_document() -> dict:
    return {
        "schema_version": "1.0",
        "books": [
            {
                "id": "example-book",
                "slug": "example-book",
                "title": "Example Book",
                "summary": "An example book used by the toolkit tests.",
                "categories": ["authoring"],
                "status": "published",
                "reading_url": "https://example.github.io/example-book/",
                "latest_release": {
                    "version": "1.0.0",
                    "tag": "v1.0.0",
                    "url": "https://github.com/example/example-book/releases/tag/v1.0.0",
                    "published_at": "2026-12-01",
                    "manifest_url": "https://github.com/example/example-book/releases/download/v1.0.0/publication-manifest.json",
                    "checksums_url": "https://github.com/example/example-book/releases/download/v1.0.0/SHA256SUMS.txt",
                },
            }
        ],
    }


def copy_document(document: dict) -> dict:
    return copy.deepcopy(document)
