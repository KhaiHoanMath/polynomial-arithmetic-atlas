#!/usr/bin/env python3
"""Independently check the four supplied-source HTML editions.

This does not import either renderer.  A fresh Pandoc JSON parse supplies the
ordered mathematical expressions; the pinned hashes are from the supplied ZIP.
It also checks source labels, readable appendix references and strict KaTeX.
No finite Galois diagnostic is used as evidence for an infinite theorem.
"""
from __future__ import annotations

import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "literature/manuscripts/2026-12-13-galois-completions"
OUTPUT = ROOT / "content/named-updates/2026-12-13-galois-completions"
ARTICLES = {
    "chebyshev-even-residuals-all-powers": (
        "chebyshev_uniform_all_powers.tex",
        "951eb717e6321445e90efa2c93bb48f803ab11b7ac31b027efde839984f97f3c",
        {"app-quadratic": "B"},
    ),
    "chebyshev-odd-coefficients-all-powers": (
        "odd_coefficient_chebyshev_all_powers.tex",
        "641f19e32af7077cac80286c1d89a29ac57140d4adff7f59a3d0f5a1a2372070",
        {},
    ),
    "meixner-2198-shapes-all-powers": (
        "meixner_complete_groups.tex",
        "5af91dd625be2edd3fbab46e4b20804d10b4195a0cd7a8a538068a8fec879445",
        {
            "sec-meixner-positive": "A",
            "sec-curve-geometry": "A.5",
            "sec-meixner-all-shifts": "B",
            "sec-meixner-origin-supplement": "C",
        },
    ),
    "yamamura-fixed-prime-groups": (
        "yamamura_fixed_primes.tex",
        "1ffa4c7cea50a94fc7474a585d924f79099c05f428d2e4c8f2bf0ab03b540edc",
        {},
    ),
}


class Markup(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.headings = [], [], []
        self.link, self.heading = None, None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a":
            self.link = [attrs.get("href", ""), ""]
        if re.fullmatch(r"h[1-6]", tag):
            self.heading = [tag, ""]

    def handle_data(self, data):
        if self.link is not None:
            self.link[1] += data
        if self.heading is not None:
            self.heading[1] += data

    def handle_endtag(self, tag):
        if tag == "a" and self.link is not None:
            self.links.append(self.link)
            self.link = None
        if re.fullmatch(r"h[1-6]", tag) and self.heading is not None:
            self.headings.append(self.heading)
            self.heading = None


def source_math(tex):
    # Prevent a leading field-degree bracket from becoming a Pandoc optional
    # argument. The empty group is removed from the resulting expression.
    tex = re.sub(r"(\\\[\s*)(?=\[)", r"\1{}", tex)
    process = subprocess.run(
        ["pandoc", "-f", "latex", "-t", "json"],
        input=tex, text=True, capture_output=True, check=True,
    )
    if process.stderr.strip():
        raise ValueError(process.stderr.strip())
    document = json.loads(process.stdout)
    result = []

    def walk(node):
        if isinstance(node, dict):
            if node.get("t") == "Math":
                kind, expression = node["c"]
                expression = re.sub(r"\\label\{[^}]+\}", "", expression)
                expression = re.sub(r"^\s*\{\}(?=\[)", "", expression)
                result.append((kind["t"], expression.strip()))
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    # The website wrapper replaces the manuscript title/abstract metadata.
    # Every expression in the actual article body must survive in order.
    walk(document["blocks"])
    return result


def rendered_math(markup):
    markup = html.unescape(markup)
    return [
        ("DisplayMath" if match[1] is not None else "InlineMath",
         (match[1] if match[1] is not None else match[2]).strip())
        for match in re.finditer(r"\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)", markup)
    ]


def main():
    failures, reports, katex_inputs = [], [], []
    for slug, (filename, source_hash, appendix_labels) in ARTICLES.items():
        tex = (SOURCE / filename).read_text()
        markup = (OUTPUT / (slug + ".html")).read_text()
        page = Markup()
        page.feed(markup)
        local_failures = []
        if hashlib.sha256(tex.encode()).hexdigest() != source_hash:
            local_failures.append("Supplied TeX original changed.")
        body = re.sub(r"<aside\b[\s\S]*?</aside>", "", markup)
        expected, observed = source_math(tex), rendered_math(body)
        if expected != observed:
            first = next((i for i, pair in enumerate(zip(expected, observed))
                          if pair[0] != pair[1]), min(len(expected), len(observed)))
            local_failures.append(
                f"Math differs at expression {first + 1}; "
                f"source/body counts {len(expected)}/{len(observed)}."
            )
        if len(page.ids) != len(set(page.ids)):
            local_failures.append("Duplicate HTML anchors.")
        for target, label in page.links:
            if target.startswith("#") and target[1:] not in page.ids:
                local_failures.append("Missing local target " + target)
            if re.fullmatch(r"\(equation \d+\)", label):
                local_failures.append(
                    "An equation link has an undisplayed placeholder label: "
                    + target + " " + label
                )
            if target[1:] in appendix_labels and target.startswith("#"):
                wanted = appendix_labels[target[1:]]
                # A title may accompany the source appendix number.
                if not re.match(re.escape(wanted) + r"(?:$|[.\s])", label):
                    local_failures.append(
                        f"Appendix link {target} reads {label!r}; expected {wanted}."
                    )
        for label in re.findall(r"\\label\{([^}]+)\}", tex):
            target = re.sub(r"[^a-zA-Z0-9-]+", "-", label).strip("-")
            if target not in page.ids:
                local_failures.append("Source label lost: " + label)
        if re.search(r"\\(?:eqref|ref|label)\{|data-reference=|data-cites=", markup):
            local_failures.append("An unresolved source reference remains.")
        all_math = rendered_math(markup)
        katex_inputs.extend({"page": slug, "kind": kind, "tex": expr}
                            for kind, expr in all_math)
        reports.append({
            "page": slug, "source_math_expressions": len(expected),
            "body_math_expressions": len(observed),
            "display_expressions": sum(kind == "DisplayMath" for kind, _ in expected),
            "strict_katex_expressions": len(all_math),
            "source_sha256": source_hash,
            "failures": sorted(set(local_failures)),
        })
        failures.extend(slug + ": " + value for value in sorted(set(local_failures)))

    node = r"""
import katex from 'katex';
let input = '';
for await (const chunk of process.stdin) input += chunk;
const expressions = JSON.parse(input);
const failures = [];
expressions.forEach((item, i) => {
  try { katex.renderToString(item.tex, {
    displayMode: item.kind === 'DisplayMath', throwOnError: true, strict: 'error'
  }); } catch (error) {
    failures.push({page: item.page, expression: i + 1, error: error.message});
  }
});
console.log(JSON.stringify({expressions: expressions.length, failures}));
"""
    process = subprocess.run(
        ["node", "--input-type=module", "-e", node],
        input=json.dumps(katex_inputs), text=True, capture_output=True,
        check=True, cwd=ROOT,
    )
    katex_report = json.loads(process.stdout)
    failures.extend("KaTeX: " + str(value) for value in katex_report["failures"])
    print(json.dumps({"pages": reports, "katex": katex_report,
                      "passed": not failures}, indent=2))
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
