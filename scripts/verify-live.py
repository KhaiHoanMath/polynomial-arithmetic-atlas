#!/usr/bin/env python3
# Copyright © 2026 Khai-Hoan Nguyen-Dang. All rights reserved.
"""Compare deployed pages and display assets; check withdrawn export paths."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen
import os
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
BASE = "https://khaihoanmath.github.io/polynomial-arithmetic-atlas/"
REVISION = os.environ.get("GITHUB_SHA", "release-check")
REMOVED = [
    "articles/chern-flow-packets.html",
    "articles/finite-matroid-chern-certificates.html",
    "articles/mixed-content-splitting.html",
    "articles/rectangular-level-interpolation.html",
    "articles/quadratic-character-compensation.html",
    "articles/shifted-prime-transfer.html",
    "scripts/research_hook_schur_flow.py",
    "scripts/research_cubic_period_reconstruction.py",
    "downloads/polynomial_arithmetic_atlas_handbook.pdf",
    "downloads/polynomial_arithmetic_atlas_handbook.tex",
    "handbook.html",
    "downloads/polynomial-atlas-offline.zip",
    "downloads/polynomial-atlas-source.zip",
    "downloads/atlas_references.bib",
    "downloads/atlas_references.json",
    "downloads/atlas_references.csv",
    "downloads/atlas_content.json",
    "downloads/atlas_certificates.py",
    "downloads/review_certificates.py",
    "downloads/polynomial_bibliography.pdf",
    "content/references.json",
    "content/articles/random.json",
    "scripts/build.mjs",
    "author-only/bibliography/atlas_references.bib",
    "named-polynomials/named-polynomial-catalogue.pdf",
    "named-polynomials/named-polynomial-proofs.pdf",
    "named-polynomials/families.csv",
    "named-polynomials/families.json",
    "named-polynomials/contributions.json",
    "named-polynomials/named-polynomial-verification.zip",
    "content/named-updates/2026-12-07/entries.json",
    "content/named-updates/2026-12-07/pade.html",
    "content/named-updates/2026-12-07/sparse.html",
    "content/named-updates/2026-12-07/geometric.html",
    "content/named-updates/2026-12-07/geometric-certificates.json",
    "scripts/named-polynomial-updates.mjs",
    "scripts/check_carlitz_irreducibility.py",
    "scripts/check_carlitz_galois.py",
    "scripts/check_perturbed_carlitz.py",
    "scripts/check_carlitz_middle.py",
    "scripts/check_perturbed_blocks.py",
    "scripts/check_perturbed_small.py",
    "scripts/research_pade_certificates.py",
    "scripts/research_sparse_certificates.py",
    "scripts/verify_small_symmetric_families.py",
]
# Diagrams remain embedded in the articles; their standalone exports are withdrawn.
for source in sorted((ROOT / "content/diagrams").glob("*.json")):
    REMOVED.extend("assets/diagrams/" + diagram["id"] + ".svg"
                   for diagram in json.loads(source.read_text()))

# Research inputs belong to the repository, never to the website publication.
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "content/named-updates").rglob("*"))
               if source.is_file())
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "scripts").glob("research_*.py")))
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "scripts/borisov_complete").rglob("*"))
               if source.is_file() and "__pycache__" not in source.parts)
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "scripts/five_families").rglob("*"))
               if source.is_file() and "__pycache__" not in source.parts)
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "scripts/selected_families").rglob("*"))
               if source.is_file() and "__pycache__" not in source.parts)
REMOVED.append("scripts/selected-family-editions.mjs")
REMOVED.extend(source.relative_to(ROOT).as_posix()
               for source in sorted((ROOT / "scripts/continuation_families").rglob("*"))
               if source.is_file() and "__pycache__" not in source.parts)
REMOVED.append("scripts/continuation-editions.mjs")
for directory in ("scripts/completed_families", "scripts/whole_families", "scripts/further_families", "scripts/uniform_families",
                  "literature/manuscripts"):
    REMOVED.extend(source.relative_to(ROOT).as_posix()
                   for source in sorted((ROOT / directory).rglob("*"))
                   if source.is_file() and "__pycache__" not in source.parts)
REMOVED.extend(("scripts/completed-family-editions.mjs",
                "scripts/whole-family-editions.mjs",
                "scripts/whole-family-chapters.json",
                "scripts/render-whole-family-manuscripts.py",
                "scripts/further-family-editions.mjs",
                "scripts/further-family-chapters.json",
                "scripts/render-further-family-manuscripts.py",
                "scripts/uniform-family-editions.mjs",
                "scripts/uniform-family-chapters.json",
                "scripts/render-uniform-family-manuscripts.py"))
REMOVED = list(dict.fromkeys(REMOVED))

def check(item):
    relative, expected = item
    url = urljoin(BASE, relative) + "?release=" + REVISION
    reason = ""
    for attempt in range(5):
        try:
            request = Request(url, headers={"Cache-Control": "no-cache"})
            with urlopen(request, timeout=20) as response:
                actual = response.read()
                if expected is None:
                    reason = "withdrawn file returned HTTP " + str(response.status)
                elif actual == expected:
                    return None
                else:
                    reason = "deployed file differs from the build"
        except HTTPError as error:
            if expected is None and error.code == 404:
                return None
            reason = "HTTP " + str(error.code)
        except (URLError, TimeoutError, OSError) as error:
            reason = str(error)
        if attempt < 4:
            time.sleep(5)
    return relative + ": " + reason

def main():
    pages = [(p.relative_to(DIST).as_posix(), p.read_bytes())
             for p in sorted(DIST.rglob("*.html"))]
    display_assets = [(path.relative_to(DIST).as_posix(), path.read_bytes())
                      for path in sorted((DIST / "assets").rglob("*"))
                      if path.is_file()]
    if not pages:
        raise SystemExit("No built HTML to verify.")
    tasks = pages + display_assets + [(path, None) for path in REMOVED]
    with ThreadPoolExecutor(max_workers=6) as pool:
        failures = [result for result in pool.map(check, tasks) if result]
    if failures:
        print("\n".join(failures), file=sys.stderr)
        raise SystemExit(1)
    print(f"Verified {len(pages)} live HTML pages byte for byte; "
          f"all {len(display_assets)} display assets match; "
          f"{len(REMOVED)} withdrawn or private file paths returned 404.")

if __name__ == "__main__":
    main()
