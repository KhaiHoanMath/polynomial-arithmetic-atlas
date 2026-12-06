#!/usr/bin/env python3
"""Prepare reproducible HTML fragments from the authored Markdown proof notes.

Run after editing research/named-polynomials/proofs. Pandoc handles Markdown;
the website build subsequently typesets the retained TeX with KaTeX. Source
digests let the ordinary build reject stale fragments without requiring Pandoc.
"""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research" / "named-polynomials"


def render(markdown):
    return subprocess.run(
        ["pandoc", "-f", "markdown+tex_math_single_backslash", "-t", "html5",
         "--mathjax", "--wrap=none"], input=markdown, capture_output=True,
        text=True, check=True).stdout


def chapter(item):
    key, record = item
    source = RESEARCH / "proofs" / record["file"]
    raw = source.read_bytes()
    text = raw.decode()
    prefix = "# " + record["title"] + "\n\n"
    if not text.startswith(prefix):
        raise ValueError("Chapter title changed without updating its index: " + key)
    body = render(text[len(prefix):])
    # Some manuscripts used h3 for their first subdivision inside the former
    # single-page companion. Promote those subdivisions for a standalone page.
    heading_levels = [int(n) for n in re.findall(r'<h([2-6])\b', body)]
    if heading_levels and min(heading_levels) > 2:
        offset = min(heading_levels) - 2
        body = re.sub(r'(<\/?h)([2-6])(\b)',
                      lambda m: m[1] + str(int(m[2])-offset) + m[3], body)
    elif heading_levels and heading_levels[0] > 2:
        # A short opening argument precedes the manuscript's main sections.
        body = '<h2>Opening argument</h2>\n' + body
    body = re.sub(
        r'\b(id|href)="(#?)([^":/ ]+)"',
        lambda m: f'{m[1]}="{m[2]}proof-{key}--{m[3]}"'
        if (m[1] == "id" or m[2]) and not m[3].startswith("proof-") else m[0],
        body)
    return key, {**record, "body": body, "sha256": sha256(raw).hexdigest()}


def main():
    chapters = json.loads((RESEARCH / "edition" / "chapter-index.json").read_text())
    with ThreadPoolExecutor(max_workers=5) as pool:
        rendered = dict(pool.map(chapter, chapters.items()))
    extra = {}
    for name in ["reading-the-index", "contributions", "publication-review"]:
        source = RESEARCH / "proofs" / (name + ".md")
        if source.exists():
            raw = source.read_bytes()
            extra[name] = {"body": render(raw.decode()), "sha256": sha256(raw).hexdigest()}
    target = RESEARCH / "catalogue" / "rendered-notes.json"
    target.write_text(json.dumps({"chapters": rendered, "extra": extra}, ensure_ascii=False, indent=2) + "\n")
    print(f"Prepared {len(rendered)} proof chapters and {len(extra)} introductory documents.")


if __name__ == "__main__":
    main()
