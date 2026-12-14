#!/usr/bin/env python3
"""Targeted KaTeX and link preflight for the eight proposed proof fragments."""
from __future__ import annotations

from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
WORK = ROOT.parent
FOLDERS = [ROOT / "atlas", ROOT / "arithmetic/atlas", ROOT / "combinatorial/atlas"]
PATHS = sorted(path for folder in FOLDERS for path in folder.glob("*.html"))
KATEX = WORK / "atlas/node_modules/katex"


class Fragment(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.tags: dict[str, str] = {}
        self.links: list[str] = []
        self.h1_count = 0
        self.math_wrappers = 0

    def handle_starttag(self, tag: str, attributes: list[tuple[str, str | None]]) -> None:
        attrs = dict(attributes)
        if tag == "h1":
            self.h1_count += 1
        classes = (attrs.get("class") or "").split()
        if tag == "span" and "math" in classes and ({"inline", "display"} & set(classes)):
            self.math_wrappers += 1
        if attrs.get("id"):
            self.ids.append(attrs["id"])
            self.tags[attrs["id"]] = tag
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])


def strings(value, prefix="$."):
    if isinstance(value, str):
        yield {"key": prefix, "text": value}
    elif isinstance(value, list):
        for i, child in enumerate(value):
            yield from strings(child, f"{prefix}[{i}]")
    elif isinstance(value, dict):
        for key, child in value.items():
            yield from strings(child, f"{prefix}.{key}")


errors = []
warnings = []
pages = {}
manifests = {}
math_inputs = []
for path in PATHS:
    raw = path.read_text()
    controls = sorted({ord(c) for c in raw if ord(c) < 32 and c not in "\n\r\t"})
    if controls:
        errors.append({"file": path.name, "kind": "unexpected-control-character",
                       "codepoints": controls})
    page = Fragment()
    page.feed(raw)
    pages[path.name] = page
    if page.h1_count:
        errors.append({"file": path.name, "kind": "internal-h1", "count": page.h1_count})
    if page.math_wrappers:
        errors.append({"file": path.name, "kind": "pandoc-math-wrapper", "count": page.math_wrappers})
    for ident, count in Counter(page.ids).items():
        if count > 1:
            errors.append({"file": path.name, "kind": "duplicate-id", "id": ident})
    # This is the exact delimiter-state check used by named-polynomial-updates.mjs.
    expected = None
    for token in re.findall(r"(?<!\\)\\[\[\]()]", raw):
        if expected is None and token in (r"\[", r"\("):
            expected = r"\]" if token == r"\[" else r"\)"
        elif token == expected:
            expected = None
        else:
            errors.append({"file": path.name, "kind": "unbalanced-math-delimiters"})
            break
    if expected:
        errors.append({"file": path.name, "kind": "unclosed-math-delimiter"})
    if re.search(r"\\(?:eqref|ref|cite)(?:\[[^\]]*\])?\{", raw):
        errors.append({"file": path.name, "kind": "unresolved-tex-reference"})
    manifest = json.loads(path.with_suffix(".json").read_text())
    manifests[path.name] = manifest
    manifest_strings = list(strings(manifest))
    for value in manifest_strings:
        controls = sorted({ord(c) for c in value["text"]
                           if ord(c) < 32 and c not in "\n\r\t"})
        if controls:
            errors.append({"file": path.with_suffix(".json").name,
                           "kind": "unexpected-control-character",
                           "key": value["key"], "codepoints": controls})
    math_inputs.append({"file": path.name, "values": [{"key": "html", "text": raw}]})
    math_inputs.append({"file": path.with_suffix(".json").name,
                        "values": manifest_strings})

local_links = 0
for name, page in pages.items():
    for href in page.links:
        url = urlsplit(href)
        if url.scheme or url.netloc:
            continue
        target = Path(url.path).name if url.path else name
        if target not in pages:
            errors.append({"file": name, "kind": "unknown-local-target", "href": href})
            continue
        local_links += 1
        if url.fragment and unquote(url.fragment) not in pages[target].tags:
            errors.append({"file": name, "kind": "missing-anchor", "href": href})

section_targets = 0
row_ids = []
for name, manifest in manifests.items():
    proof_files = manifest.get("proofFiles", [])
    for proof_file in proof_files:
        if proof_file not in pages:
            errors.append({"file": name, "kind": "missing-proof-file", "target": proof_file})
    for entry in manifest.get("entries", []):
        row_ids.append(entry["id"])
        for section in entry.get("sections", []):
            section_targets += 1
            hits = [(f, pages[f].tags[section["id"]]) for f in proof_files
                    if f in pages and section["id"] in pages[f].tags]
            if len(hits) != 1:
                errors.append({"file": name, "kind": "manifest-section-target",
                               "id": section["id"], "matches": len(hits)})
            elif hits[0][1] != "h2":
                errors.append({"file": name, "kind": "manifest-target-not-h2",
                               "id": section["id"], "tag": hits[0][1]})

node_source = r"""
const fs = require('fs');
const katex = require(process.argv[1]);
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const errors = [], files = {};
for (const file of input) {
  const counts = {inline: 0, display: 0};
  for (const value of file.values) {
    // Exact extraction, entity decoding, and KaTeX options from scripts/build.mjs.
    String(value.text ?? '').replace(/\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)/g,
      (_, display, inline) => {
        const tex = (display ?? inline).replace(/&(?:lt|gt|amp|quot|#39);/g,
          e => ({'&lt;':'<','&gt;':'>','&amp;':'&','&quot;':'"','&#39;':"'"}[e]));
        counts[display !== undefined ? 'display' : 'inline']++;
        try {
          katex.renderToString(tex,
            {displayMode: display !== undefined, throwOnError: true, strict:'error'});
        } catch (error) {
          errors.push({file: file.file, key: value.key, tex, error: String(error.message)});
        }
        return '';
      });
  }
  files[file.file] = counts;
}
process.stdout.write(JSON.stringify({version: katex.version, files, errors}));
"""
node = subprocess.run(["node", "-e", node_source, str(KATEX)],
                      input=json.dumps(math_inputs), text=True, capture_output=True, check=True)
math = json.loads(node.stdout)
errors.extend({"kind": "katex", **error} for error in math["errors"])
result = {
    "status": "failed" if errors else "passed-with-warnings" if warnings else "passed",
    "fragments": len(pages),
    "manifests": len(manifests),
    "katex_version": math["version"],
    "katex_options": {"throwOnError": True, "strict": "error", "displayMode": "per delimiter"},
    "entity_decoding": "exact scripts/build.mjs mapping: lt, gt, amp, quot, #39",
    "math_expressions": sum(c["inline"] + c["display"] for c in math["files"].values()),
    "math_by_file": math["files"],
    "local_links_checked": local_links,
    "manifest_section_targets_checked": section_targets,
    "pandoc_math_wrappers": sum(p.math_wrappers for p in pages.values()),
    "internal_h1": sum(p.h1_count for p in pages.values()),
    "original_row_updates": row_ids,
    "errors": errors,
    "warnings": warnings,
}
(ROOT / "integration-preflight.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
