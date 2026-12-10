"""Render the reviewed LaTeX manuscript into linked, numbered proof chapters.

Run after compiling the manuscript so that its adjacent .aux file is current.
Pandoc is needed only to regenerate the authored HTML, not to build the site.
"""
from pathlib import Path
import argparse
import html
import json
import re
import subprocess

CHAPTERS = [
    ("sec:ore", "ore-scalar-all-ranks"),
    ("third-geometric-derivatives-at-three-prime-offsets", "third-derivative-prime-offsets"),
    ("ghx:section", "gould-hopper-expanded-regions"),
    ("sec:prime-sections", "exponential-section-discriminants"),
    ("te:chapter", "cubic-step-exponential-zero"),
    ("te1:chapter", "cubic-step-exponential-one"),
    ("ft:chapter", "prime-index-factorial-trinomials"),
    ("gpc:chapter", "gould-hopper-folded-cubics"),
    ("gpq:chapter", "gould-hopper-folded-quartics"),
    ("uniform-block-exclusions-for-even-third-derivatives", "third-derivative-even-block-exclusions"),
]
OVERVIEW = "polynomial-arithmetic-continuation"


def anchor(label):
    return "cont-" + re.sub(r"[^a-z0-9-]", "-", label.lower())


def pandoc(source):
    return subprocess.run(
        ["pandoc", "--from=latex", "--to=html5", "--mathjax", "--wrap=none"],
        input=source, text=True, capture_output=True, check=True,
    ).stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript", type=Path)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[2] / "content/named-updates/2026-12-10-ore-and-extensions")
    args = parser.parse_args()
    source = args.manuscript.read_text()
    aux = args.manuscript.with_suffix(".aux").read_text()
    introductions = json.loads(Path(__file__).with_name("chapter_introductions.json").read_text())
    labels = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux))
    preamble = source.split(r"\begin{document}", 1)[0]
    body = source.split(r"\chapter*{Scope and dependencies}", 1)[1]
    body = r"\chapter*{Scope and dependencies}" + body.split(r"\backmatter", 1)[0]
    bibliography = source.split(r"\begin{thebibliography}{99}", 1)[1].split(r"\end{thebibliography}", 1)[0]
    entries = re.findall(r"\\bibitem\{([^}]+)\}([\s\S]*?)(?=\\bibitem|\Z)", bibliography)
    bib_numbers = {key: index for index, (key, _) in enumerate(entries, 1)}

    def citation(match):
        locator, keys = match.groups()
        refs = [r"\href{#cont-ref-" + str(bib_numbers[key]) + "}{" + str(bib_numbers[key]) + "}" for key in keys.split(",")]
        return "[" + ", ".join(refs) + (", " + locator if locator else "") + "]"

    body = re.sub(r"\\cite(?:\[([^\]]*)\])?\{([^}]+)\}", citation, body)

    def reference(match):
        command, label = match.groups()
        number = labels[label]
        display = "(" + number + ")" if command == "eqref" else number
        return r"\href{#" + anchor(label) + "}{" + display + "}"

    body = re.sub(r"\\(eqref|ref)\{([^}]+)\}", reference, body)

    def separate_numbered_rows(match):
        rows = match.group(1)
        if len(re.findall(r"\\label\{", rows)) < 2:
            return match.group(0)
        # Pandoc collapses align to aligned, whose outer tag cannot number rows.
        # Give each numbered row its own display and preserve its .aux number.
        pieces = re.split(r"\\\\(?:\[[^\]]*\])?", rows)
        if any(len(re.findall(r"\\label\{", piece)) != 1 for piece in pieces):
            raise ValueError("A multi-label align row needs explicit handling")
        return "\n".join(r"\begin{equation}\begin{aligned}" + piece
                         + r"\end{aligned}\end{equation}" for piece in pieces)

    body = re.sub(r"\\begin\{align\}([\s\S]*?)\\end\{align\}", separate_numbered_rows, body)
    raw = pandoc(preamble + r"\begin{document}" + body + r"\end{document}")

    def math_span(match):
        expression = html.unescape(match.group(1))
        names = re.findall(r"\\label\{([^}]+)\}", expression)
        expression = re.sub(r"\\label\{[^}]+\}", "", expression)
        if names:
            if not expression.endswith(r"\]"):
                raise ValueError("Label in inline mathematics: " + str(names))
            expression = expression[:-2].rstrip() + r"\tag{" + labels[names[0]] + r"}\]"
        rendered = ('<span class="named-equation">' + expression + '</span>') if expression.startswith(r"\[") else expression
        return "".join('<span id="' + anchor(name) + '"></span>' for name in names) + rendered

    raw = re.sub(r'<span class="math (?:inline|display)">([\s\S]*?)</span>', math_span, raw)
    raw = re.sub(r'\bid="([^"]+)"', lambda m: 'id="' + anchor(m.group(1)) + '"', raw)
    # Equation anchors were added before the global identifier pass.
    raw = raw.replace('id="cont-cont-', 'id="cont-')
    for label, number in labels.items():
        expression = r'(<div id="' + re.escape(anchor(label)) + r'" class="(?:theorem|lemma|proposition|corollary|remark)">\s*<p><strong>)([A-Za-z]+) [A-Za-z\d.]+(</strong>)'
        raw = re.sub(expression, lambda m: m.group(1) + m.group(2) + " " + number + m.group(3), raw)

    chunks = re.split(r'(?=<h1\b)', raw)
    chunks = [chunk for chunk in chunks if re.match(r'<h1\b', chunk)]
    expected = ["scope-and-dependencies", "dependencies-and-verification", *[label for label, _ in CHAPTERS]]
    if len(chunks) != len(expected):
        raise ValueError(f"Expected {len(expected)} sections; got {len(chunks)}")
    by_slug = {}
    titles = {}
    for index, (chunk, label) in enumerate(zip(chunks, expected)):
        found = re.match(r'<h1[^>]*id="([^"]+)"[^>]*>([\s\S]*?)</h1>', chunk)
        if not found or found.group(1) != anchor(label):
            raise ValueError("Unexpected section heading: " + chunk[:180])
        title = found.group(2)
        slug = OVERVIEW if index < 2 else CHAPTERS[index - 2][1]
        # Paragraph headings become bold paragraphs, avoiding skipped levels.
        chunk = re.sub(r'<h[3-6]([^>]*)>([\s\S]*?)</h[3-6]>', r'<p\1><strong>\2</strong></p>', chunk)
        chunk = re.sub(r'<(/?)h2\b', r'<\1h3', chunk)
        chunk = re.sub(r'<(/?)h1\b', r'<\1h2', chunk)
        chunk = chunk.replace(' class="unnumbered"', '')
        if index >= 2:
            chunk = chunk.replace('>' + title + '</h2>', '>' + ('A' if index == len(expected) - 1 else str(index - 1)) + '. ' + title + '</h2>', 1)
            if slug in introductions:
                chunk = re.sub(r'(<h2\b[^>]*>[\s\S]*?</h2>)',
                               lambda match: match.group(0) + "\n" + introductions[slug], chunk, count=1)
        by_slug[slug] = by_slug.get(slug, "") + chunk
        if slug != OVERVIEW:
            titles[slug] = re.sub(r"<[^>]+>", "", html.unescape(title))

    all_ids = {}
    for slug, chunk in by_slug.items():
        for identifier in re.findall(r'\bid="([^"]+)"', chunk):
            if identifier in all_ids:
                raise ValueError("Duplicate manuscript anchor: " + identifier)
            all_ids[identifier] = slug

    bib_tex = "\n".join(r"\section*{ref-" + str(index) + "}\n" + text for index, (_, text) in enumerate(entries, 1))
    bib_html = pandoc(preamble + r"\begin{document}" + bib_tex + r"\end{document}")
    bib_chunks = re.split(r'<h1 class="unnumbered" id="ref-(\d+)">ref-\d+</h1>', bib_html)
    rendered_refs = {}
    for i in range(1, len(bib_chunks), 2):
        number = int(bib_chunks[i])
        paragraph = bib_chunks[i + 1].strip()
        paragraph = re.sub(r'<span class="math (?:inline|display)">([\s\S]*?)</span>', lambda m: html.unescape(m.group(1)), paragraph)
        paragraph = paragraph.replace("<p>", '<p id="cont-ref-' + str(number) + '"><strong>[' + str(number) + ']</strong> ', 1)
        rendered_refs[number] = paragraph
    if len(rendered_refs) != len(entries):
        raise ValueError("Bibliography conversion lost entries")

    args.output.mkdir(parents=True, exist_ok=True)
    outline = []
    for index, (slug, chunk) in enumerate(by_slug.items()):
        cited = sorted({int(n) for n in re.findall(r'href="#cont-ref-(\d+)"', chunk)})

        def link(match):
            identifier = match.group(1)
            if identifier.startswith("cont-ref-"):
                return match.group(0)
            target = all_ids.get(identifier)
            if target is None:
                raise ValueError("Unresolved manuscript link: " + identifier)
            return 'href="' + (target + ".html" if target != slug else "") + "#" + identifier + '"'

        chunk = re.sub(r'href="#([^"]+)"', link, chunk)
        if slug == OVERVIEW:
            navigation = '<h2 id="cont-chapters">Proof chapters</h2><ol>' + "".join('<li><a href="' + key + '.html">' + title + '</a></li>' for key, title in titles.items()) + '</ol>'
            chunk = '<p class="named-proof-overview">Complete statements and proofs for Ore scalar pencils, expanded Gould–Hopper ranges, factorial sections and third derivatives. Each result keeps its stated base field, parameter range and exceptions.</p>\n' + navigation + chunk
            chunk = chunk.replace('<code>python3 -B run_certificates.py --diagnostics</code>', '<code>python3 -B scripts/continuation_families/run_certificates.py --diagnostics</code>')
            chunk = chunk.replace('in the accompanying source package, run', 'from the Atlas repository root, run')
        else:
            chunk = '<p class="named-proof-overview"><a href="' + OVERVIEW + '.html">Polynomial arithmetic: complete theorems and further deductions</a> · ' + ('Appendix A' if index == len(CHAPTERS) else 'Chapter ' + str(index)) + '. The theorem and equation numbers agree with the revised manuscript.</p>\n' + chunk
            if slug == "ore-scalar-all-ranks":
                verification = 'The all-rank theorem has a written proof with no finite computational input. The Singer-overgroup classification is cited in its precise form, and the local inertia and fixed-space arguments are proved above.'
            elif slug == "exponential-section-discriminants":
                verification = 'The all-index formulas are proved above. The companion program <code>root/check_prime_sections.py</code> checks 700 prime-step and 200 dyadic instances as exact diagnostics.'
            elif slug == "prime-index-factorial-trinomials":
                verification = 'The uniform argument is symbolic and uses Bertrand’s theorem, norm descent, and the quadratic-unit trace identity. The exceptional sextic identity and the shifted first member are also checked in the companion cubic-step verifiers.'
            else:
                verification = 'The finite inputs are checked by the programs in <code>scripts/continuation_families</code> in the Atlas repository. Run the complete collection with <code>python3 -B scripts/continuation_families/run_certificates.py --diagnostics</code>.'
            chunk += '<h2 id="cont-verification">Verification</h2><p>' + verification + ' The <a href="' + OVERVIEW + '.html#cont-dependencies-and-verification">verification guide</a> gives the dependencies and coverage.</p>\n'
        if cited:
            chunk += '<h2 id="cont-references">References</h2>\n' + "\n".join(rendered_refs[n] for n in cited) + "\n"
        chunk = re.sub(r'class="(theorem|lemma|proposition|corollary|remark)"', r'class="\1 math-block"', chunk)
        # Local links to existing Atlas chapters use the same canonical HTML URLs.
        chunk = chunk.replace('https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/', '')
        if re.search(r'\\(?:label|cite|eqref|ref)\{|data-cites|class="math (?:inline|display)"', chunk):
            raise ValueError("Unresolved TeX structure in " + slug)
        (args.output / (slug + ".html")).write_text(chunk)
        outline.append({"slug": slug, "title": titles.get(slug, "Polynomial arithmetic: complete theorems and further deductions"), "references": cited})
    print(json.dumps({"chapters": len(outline), "labels": len(labels), "references": len(entries), "output": str(args.output)}, indent=2))


if __name__ == "__main__":
    main()
