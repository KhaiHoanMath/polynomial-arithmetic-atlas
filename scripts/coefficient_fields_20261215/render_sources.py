#!/usr/bin/env python3
"""Render seven complete notes with Pandoc 3.1.11.1 and ordered-math equality.

Original research sources are verified byte for byte before rendering.
--check compares in-memory results and never changes an output file.
"""
from __future__ import annotations

if not __debug__:
    raise RuntimeError("Run this verifier without -O or -OO.")

import argparse
import hashlib
import html
import json
from pathlib import Path, PurePosixPath
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "literature/manuscripts/2026-12-15-coefficient-fields"
ORIGINAL = SOURCE / "original"
OUTPUT = ROOT / "content/named-updates/2026-12-15-coefficient-fields"
MANIFEST_SHA = "d48d8bc676c29caadfa0114a1cf681133f8e49f67377fa731e1b86ce0d87fbcc"
SLUGS = ("rudin-shapiro-fields", "rudin-shapiro-gaussian", "rudin-shapiro-arithmetic",
         "littlewood-totally-real-factors", "newman-cm-factors",
         "prime-power-phase-cm", "autocorrelation-descent")


def digest(value: str | bytes) -> str:
    return hashlib.sha256(value.encode("utf-8") if isinstance(value, str) else value).hexdigest()


def expressions(value: str) -> list[str]:
    # A TeX row break followed by a parenthesis, such as \\(a,b), is not
    # an inline-math opener. Ignore delimiters preceded by a backslash.
    found = re.findall(r"(?<!\\)\\\(([\s\S]*?)(?<!\\)\\\)|(?<!\\)\\\[([\s\S]*?)(?<!\\)\\\]",
                       html.unescape(value))
    return [" ".join((a or b).split()) for a, b in found]


def verify_original_sources() -> dict:
    path = ORIGINAL / "manifest.json"
    raw = path.read_bytes()
    if digest(raw) != MANIFEST_SHA:
        raise ValueError("Immutable source manifest changed")
    manifest = json.loads(raw)
    if not isinstance(manifest, dict) or len(manifest) != 24:
        raise ValueError("Expected exactly 24 original payload files")
    expected = set(manifest) | {"manifest.json"}
    actual = {p.relative_to(ORIGINAL).as_posix() for p in ORIGINAL.rglob("*") if p.is_file()}
    if actual != expected:
        raise ValueError("Original inventory differs: " + repr({"missing": sorted(expected - actual), "extra": sorted(actual - expected)}))
    total = 0
    for name, record in sorted(manifest.items()):
        relative = PurePosixPath(name)
        if relative.is_absolute() or ".." in relative.parts or (ORIGINAL / name).is_symlink():
            raise ValueError("Invalid original-source path: " + name)
        content = (ORIGINAL / name).read_bytes()
        if len(content) != record["bytes"] or digest(content) != record["sha256"]:
            raise ValueError("Immutable original changed: " + name)
        total += len(content)
    return {"path": path.relative_to(ROOT).as_posix(), "sha256": MANIFEST_SHA,
            "files": len(manifest), "payload_bytes": total, "verified": True}


def render_note(slug: str) -> tuple[str, dict]:
    source_path = SOURCE / "edited" / (slug + ".md")
    raw = source_path.read_bytes()
    source = raw.decode("utf-8")
    if re.search(r"^#\s", source, re.MULTILINE):
        raise ValueError("The layout owns the page-level heading: " + slug)
    headings = re.findall(r"^#{2,6}\s+.+$", source, re.MULTILINE)
    if not headings or any(not re.search(r"\{#[A-Za-z0-9_-]+\}\s*$", h) for h in headings):
        raise ValueError("Every heading needs an explicit anchor: " + slug)
    for start, end in ((r"\(", r"\)"), (r"\[", r"\]")):
        if len(re.findall(r"(?<!\\)" + re.escape(start), source)) != len(re.findall(r"(?<!\\)" + re.escape(end), source)):
            raise ValueError("Unbalanced mathematical delimiters: " + slug)
    math = expressions(source)
    if any(not item for item in math):
        raise ValueError("Empty mathematical expression: " + slug)
    body = subprocess.run(["pandoc", "--from=markdown+tex_math_single_backslash",
                           "--to=html5", "--mathjax", "--wrap=none"],
                          input=source, text=True, encoding="utf-8", check=True,
                          capture_output=True).stdout
    body = re.sub(r'<span class="math (?:inline|display)">([\s\S]*?)</span>', r"\1", body)
    if expressions(body) != math:
        raise ValueError("Ordered mathematical expressions changed: " + slug)
    if re.search(r"<h1\b|[\x00-\x08\x0b\x0c\x0e-\x1f]", body):
        raise ValueError("Page-level heading or control character in proof: " + slug)
    anchors = re.findall(r'\bid="([^"]+)"', body)
    source_anchors = re.findall(r"\{#([A-Za-z0-9_-]+)\}", source)
    if len(anchors) != len(set(anchors)) or len(source_anchors) != len(set(source_anchors)):
        raise ValueError("Duplicate proof anchors: " + slug)
    if not set(source_anchors).issubset(anchors):
        raise ValueError("A heading anchor was lost: " + slug)
    for anchor in re.findall(r'href="#([^"]+)"', body):
        if anchor not in anchors:
            raise ValueError("Unresolved local link: " + slug + "#" + anchor)
    tags = re.findall(r"\\tag\{([^{}]+)\}", source)
    if len(tags) != len(set(tags)):
        raise ValueError("Duplicate equation tags: " + slug)
    body = "<!-- Complete family proof; generated by coefficient_fields_20261215/render_sources.py. -->\n" + body
    record = {"slug": slug, "source": source_path.relative_to(ROOT).as_posix(),
              "html": (OUTPUT / (slug + ".html")).relative_to(ROOT).as_posix(),
              "source_sha256": digest(raw), "html_sha256": digest(body),
              "mathematical_expressions": len(math),
              "ordered_math_sha256": digest(json.dumps(math, ensure_ascii=False)),
              "anchors": anchors}
    return body, record


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    original = verify_original_sources()
    version = subprocess.check_output(["pandoc", "--version"], text=True).splitlines()[0]
    if version != "pandoc 3.1.11.1":
        raise ValueError("Use the pinned converter: " + version)
    bodies, chapters = {}, []
    for slug in SLUGS:
        body, record = render_note(slug)
        bodies[slug] = body
        chapters.append(record)
    anchors_by_slug = {item["slug"]: set(item["anchors"]) for item in chapters}
    all_anchors = [anchor for item in chapters for anchor in item["anchors"]]
    if len(all_anchors) != len(set(all_anchors)):
        raise ValueError("The seven notes need distinct prefixed anchors")
    for slug, body in bodies.items():
        for target, anchor in re.findall(r'href="([A-Za-z0-9_-]+)\.html#([^"]+)"', body):
            if target in anchors_by_slug and anchor not in anchors_by_slug[target]:
                raise ValueError("Broken edited-note link: " + slug + " -> " + target + "#" + anchor)
    record = {"pandoc": version,
              "policy": "Seven complete notes; ordered TeX equality with whitespace normalization only.",
              "original_source_manifest": original, "chapters": chapters,
              "mathematical_expressions": sum(c["mathematical_expressions"] for c in chapters),
              "anchor_count": len(all_anchors)}
    outputs = {OUTPUT / (slug + ".html"): body for slug, body in bodies.items()}
    outputs[OUTPUT / "source-map.json"] = json.dumps(record, ensure_ascii=False, indent=2) + "\n"
    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_bytes() != content.encode("utf-8"):
                raise ValueError("Stale source rendering: " + path.relative_to(ROOT).as_posix())
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content.encode("utf-8"))
    print(("Checked" if args.check else "Rendered") +
          f" {len(SLUGS)} coefficient-field notes: {record['mathematical_expressions']} mathematical expressions, " +
          f"{record['anchor_count']} anchors; all {original['files']} original sources match.")


if __name__ == "__main__":
    main()
