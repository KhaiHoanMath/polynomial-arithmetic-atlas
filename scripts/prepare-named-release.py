#!/usr/bin/env python3
"""Refresh metadata for the HTML edition without creating public exports.

The owner's publication policy excludes editable files, PDFs, data exports,
verification archives and standalone diagram downloads from the website.
Research sources and computations remain inputs to the HTML build.
"""
from collections import Counter
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "research" / "named-polynomials"
DATE = "2026-12-06"
AUTHOR = "Khai-Hoan Nguyen-Dang"


def main():
    entries = json.loads((ARCHIVE / "catalogue/families.json").read_text())
    sources = json.loads((ARCHIVE / "catalogue/sources.json").read_text())
    chapters = json.loads((ARCHIVE / "edition/chapter-index.json").read_text())
    release = {
        "author": AUTHOR,
        "date": DATE,
        "scope": "HTML research edition; statements retain their proof status and source attribution.",
        "publicationPolicy": "Rendered pages and display assets only. Downloadable and editable author exports are excluded.",
        "entries": len(entries),
        "chapters": len(chapters),
        "sourceURLs": len(sources),
        "statuses": {field: dict(Counter(r[field] for r in entries))
                     for field in ["irStatus", "gStatus"]},
        "exports": [],
    }
    (ARCHIVE / "catalogue/public-release.json").write_text(
        json.dumps(release, ensure_ascii=False, indent=2) + "\n")
    print("Updated HTML edition metadata; public author exports remain disabled.")


if __name__ == "__main__":
    main()
