"""Render the five reviewed manuscripts as complete, linked proof chapters.

Compile the named .tex files first and pass their directory. LaTeX's .aux
files supply every theorem, equation and reference number. Pandoc is used
only when regenerating the authored HTML; the website build needs no TeX.
"""
from pathlib import Path
import argparse
import html
import json
import re
import subprocess


HERE = Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "editions.json").read_text())
REPO = HERE.parents[1]

# The manuscript package and the website have different file layouts. Keep
# these editorial adaptations explicit, so regeneration preserves working
# reproduction instructions without changing the mathematical source.
WEB_COPY_REPLACEMENTS = {
    "third-geometric-irreducibility-proof": [
        (
            "The accompanying exact verification files are included in the same directory.",
            'The exact verification inputs and replay instructions are documented in the '
            '<a href="https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/selected_families">'
            'repository’s selected-family verification guide</a>.',
        ),
    ],
    "gould-hopper-complete-verification": [
        (
            "The file <code>gould_hopper_complete_report.tex</code> contains",
            "In the supplied manuscript package, <code>gould_hopper_complete_report.tex</code> contains",
        ),
        (
            "The <code>sources</code> directory preserves",
            "That package’s <code>sources</code> directory preserves",
        ),
        (
            "<p>Run each listed verifier from a checkout retaining its adjacent certificate files. The report may be compiled with</p>",
            '<p>From the repository root, use Python 3.12 and follow the '
            '<a href="https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/completed_families">'
            'completed-family verification guide</a>:</p>\n'
            '<pre><code>python -m pip install -r scripts/completed_families/requirements.txt\n'
            'python -B scripts/completed_families/run_certificates.py --group gould-hopper</code></pre>\n'
            '<p>This runs the nine new Gould–Hopper verifiers after checking the packaged hashes and restoring the '
            'compressed ledgers to their exact original bytes. The earlier cubic, quartic and expanded-region checks '
            'are documented in the <a href="https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/continuation_families">'
            'continuation-family guide</a>; the inherited core and fixed-order checks are documented in the '
            '<a href="https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/selected_families">'
            'selected-family guide</a>.</p>\n'
            '<p>Within the supplied manuscript package, the standalone report may be compiled with</p>',
        ),
    ],
    "gould-hopper-fixed-arithmetic-rule": [
        (
            "The remaining unrestricted large-order core problem is unchanged by a specialization theorem.",
            "The remaining unrestricted large-order core Galois-group problem is unchanged by a specialization theorem.",
        ),
    ],
    "bateman-uniform-successor": [
        (
            "<em>A uniform binary theorem for terminating Bateman polynomials</em>",
            '<a href="bateman-uniform-binary.html"><em>A uniform binary theorem for terminating Bateman polynomials</em></a>',
        ),
    ],
    "bateman-odd-prime-obstruction": [
        (
            "<p>The accompanying Python program uses exact integer and rational arithmetic and requires only the Python standard library. Run</p>\n"
            "<pre><code>python odd_prime_counterexample_verify.py</code></pre>",
            "<p>The accompanying Python program uses exact integer and rational arithmetic and requires only the Python standard library. "
            "From the repository root, run this check with Python 3.12:</p>\n"
            "<pre><code>python -B scripts/completed_families/run_certificates.py --only bateman_odd_prime_obstruction</code></pre>",
        ),
    ],
}


def adapt_web_copy(slug, chunk):
    for old, new in WEB_COPY_REPLACEMENTS.get(slug, []):
        occurrences = chunk.count(old)
        if occurrences != 1:
            raise ValueError(f"Expected one web-copy source passage in {slug}; found {occurrences}")
        chunk = chunk.replace(old, new, 1)
    return chunk


def companion_navigation(document):
    if not document["key"].startswith("bateman-"):
        return ""
    identifier = document["prefix"] + "-companion-proofs"
    companions = [
        other["units"][0] for other in CONFIG["documents"]
        if other["key"].startswith("bateman-") and other["key"] != document["key"]
    ]
    links = "".join(
        '<li><a href="' + other["slug"] + '.html">' + html.escape(other["title"]) + "</a></li>"
        for other in companions
    )
    return (
        '<nav aria-labelledby="' + identifier + '"><h2 id="' + identifier + '">'
        'Companion Bateman proofs</h2><ul>' + links + "</ul></nav>\n"
    )


def pandoc(source):
    process = subprocess.run(
        ["pandoc", "--from=latex", "--to=html5", "--mathjax", "--wrap=none"],
        input=source, text=True, capture_output=True,
    )
    if process.returncode:
        raise ValueError("Pandoc could not parse the manuscript: " + process.stderr)
    if process.stderr.strip():
        raise ValueError("Pandoc reported a conversion issue: " + process.stderr)
    return process.stdout


def render_document(document, directory, output):
    path = directory / (document["key"] + ".tex")
    source = path.read_text()
    aux = path.with_suffix(".aux").read_text()
    prefix = document["prefix"]

    def anchor(label):
        normalized = re.sub(r"[^a-z0-9-]", "-", label.lower())
        return normalized if normalized.startswith(prefix + "-") else prefix + "-" + normalized

    labels = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux))
    bib_numbers = dict(re.findall(r"\\bibcite\{([^}]+)\}\{([^}]+)\}", aux))
    preamble, body = source.split(r"\begin{document}", 1)
    body = body.split(r"\end{document}", 1)[0]
    entries = {}

    def bibliography(match):
        for key, text in re.findall(
            r"\\bibitem\{([^}]+)\}([\s\S]*?)(?=\\bibitem|\Z)", match.group(1)
        ):
            if key in entries:
                raise ValueError("Repeated bibliography key: " + key)
            entries[key] = text.strip()
        return ""

    body = re.sub(r"\\begin\{thebibliography\}\{[^}]*\}([\s\S]*?)\\end\{thebibliography\}", bibliography, body)
    if set(entries) != set(bib_numbers):
        raise ValueError("Bibliography and compiled labels disagree: " + str(set(entries) ^ set(bib_numbers)))

    def citation(match):
        locator, keys = match.groups()
        links = []
        for key in map(str.strip, keys.split(",")):
            links.append(r"\href{#" + anchor("ref-" + key) + "}{" + bib_numbers[key] + "}")
        return "[" + ", ".join(links) + (", " + locator if locator else "") + "]"

    body = re.sub(r"\\cite(?:\[([^\]]*)\])?\{([^}]+)\}", citation, body)

    def reference(match):
        command, key = match.groups()
        value = labels[key]
        return r"\href{#" + anchor(key) + "}{" + ("(" + value + ")" if command == "eqref" else value) + "}"

    body = re.sub(r"\\(eqref|ref)\{([^}]+)\}", reference, body)
    body = body.replace(r"\texttt{\string\input}", r"\verb|\input|")
    if document["kind"] == "chapters":
        start = body.index(r"\chapter*{Results and precise scope}")
        body = body[start:]
        body = re.sub(r"\\part\{[^}]+\}", "", body)
    elif document["kind"] == "parts":
        start = body.index(r"\section*{Results and proof organization}")
        body = body[start:]
        front, remainder = body.split(r"\part{", 1)
        front = front.replace(r"\section*{", r"\chapter*{")
        body = front + r"\chapter{" + remainder.replace(r"\part{", r"\chapter{")
        preamble = re.sub(r"(\\documentclass(?:\[[^\]]*\])?)\{article\}", r"\1{book}", preamble)
    else:
        body = body.replace(r"\maketitle", "")
        body = body.replace(r"\begin{abstract}", r"\section*{Overview}").replace(r"\end{abstract}", "")
    body = re.sub(r"\\(?:tableofcontents|clearpage|newpage|frontmatter|mainmatter|backmatter)\b", "", body)
    body = re.sub(r"\\pagenumbering\{[^}]+\}", "", body)
    body = re.sub(r"\\addcontentsline\{[^}]+\}\{[^}]+\}\{[^}]+\}", "", body)
    body = body.replace(r"\begin{abstract}", r"\subsection*{Overview}").replace(r"\end{abstract}", "")

    def numbered_rows(match):
        rows = re.split(r"\\\\(?:\[[^\]]*\])?", match.group(2))
        if len(re.findall(r"\\label\{", match.group(2))) < 2:
            return match.group(0)
        pieces = []
        for row in rows:
            if not row.strip():
                continue
            if len(re.findall(r"\\label\{", row)) != 1:
                raise ValueError("A numbered alignment row needs an explicit label")
            pieces.append(r"\begin{equation}\begin{aligned}" + row + r"\end{aligned}\end{equation}")
        return "\n".join(pieces)

    body = re.sub(r"\\begin\{(align|gather)\}([\s\S]*?)\\end\{\1\}", numbered_rows, body)

    def portable_table(match):
        # Pandoc does not expand array's custom L column type. Its underlying
        # p column preserves the cell content and produces a semantic HTML table.
        table = match.group(0)
        table = re.sub(
            r"(\\begin\{longtable\}\{[^\n]*\})",
            lambda header: re.sub(r"\bL(?=\{)", "p", header.group(0)),
            table,
        )
        # The print edition's manual cell line break is ordinary spacing online.
        return re.sub(r"\\newline\b", " ", table)

    body = re.sub(r"\\begin\{longtable\}[\s\S]*?\\end\{longtable\}", portable_table, body)
    expected_tables = len(re.findall(r"\\begin\{(?:longtable|tabular\*?|tabularx)\}", body))
    raw = pandoc(preamble + r"\begin{document}" + body + r"\end{document}")
    if len(re.findall(r"<table(?:\s|>)", raw)) != expected_tables or re.search(r'class="(?:longtable|tabular)', raw):
        raise ValueError("A manuscript table was not converted to an HTML table")

    def mathematics(match):
        expression = html.unescape(match.group(1))
        names = re.findall(r"\\label\{([^}]+)\}", expression)
        expression = re.sub(r"\\label\{[^}]+\}", "", expression)
        if names:
            if not expression.endswith(r"\]"):
                raise ValueError("An equation label appeared in inline mathematics")
            if r"\tag{" not in expression:
                expression = expression[:-2].rstrip() + r"\tag{" + labels[names[0]] + r"}\]"
        result = '<span class="named-equation">' + expression + '</span>' if expression.startswith(r"\[") else expression
        return "".join('<span id="' + anchor(name) + '"></span>' for name in names) + result

    raw = re.sub(r'<span class="math (?:inline|display)">([\s\S]*?)</span>', mathematics, raw)
    raw = re.sub(r'\bid="([^"]+)"', lambda match: 'id="' + anchor(match.group(1)) + '"', raw)
    for key, number in labels.items():
        pattern = r'(<div id="' + re.escape(anchor(key)) + r'" class="(?:theorem|lemma|proposition|corollary|remark|definition|example)">\s*<p><(?:strong|em)>)([A-Za-z]+) [A-Za-z\d.]+(</(?:strong|em)>)'
        raw = re.sub(pattern, lambda match: match.group(1) + match.group(2) + " " + number + match.group(3), raw)

    if document["kind"] == "single":
        chunks = [raw]
    else:
        chunks = [part for part in re.split(r'(?=<h1\b)', raw) if re.match(r'<h1\b', part)]
        if document["kind"] == "parts":
            chunks = [chunks[0] + chunks[1], *chunks[2:]]
    if len(chunks) != len(document["units"]):
        raise ValueError(f"{document['key']}: expected {len(document['units'])} pages, found {len(chunks)}")

    pages = {}
    for index, (unit, chunk) in enumerate(zip(document["units"], chunks)):
        chunk = re.sub(r'<h[3-6]([^>]*)>([\s\S]*?)</h[3-6]>', r'<p\1><strong>\2</strong></p>', chunk)
        chunk = re.sub(r'<(/?)h2\b', r'<\1h3', chunk)
        chunk = re.sub(r'<(/?)h1\b', r'<\1h2', chunk)
        chunk = chunk.replace(' class="unnumbered"', '')
        if document["kind"] == "chapters" and index:
            designation = unit.get('division', str(index))
            chunk = re.sub(r'(<h2\b[^>]*>)', lambda match: match.group(1) + designation + '. ', chunk, count=1)
        pages[unit["slug"]] = chunk

    identifiers = {}
    for slug, chunk in pages.items():
        for identifier in re.findall(r'\bid="([^"]+)"', chunk):
            if identifier in identifiers:
                raise ValueError("Repeated HTML identifier: " + identifier)
            identifiers[identifier] = slug

    rendered_refs = {}
    if entries:
        bib_tex = "\n".join(r"\section*{proofref" + str(i) + "}\n" + re.sub(r"\\(eqref|ref)\{([^}]+)\}", reference, text) for i, text in enumerate(entries.values()))
        bib_html = pandoc(preamble + r"\begin{document}" + bib_tex + r"\end{document}")
        parts = re.split(r'<h1 class="unnumbered" id="proofref(\d+)">proofref\d+</h1>', bib_html)
        keys = list(entries)
        for i in range(1, len(parts), 2):
            key = keys[int(parts[i])]
            paragraph = re.sub(r'<span class="math (?:inline|display)">([\s\S]*?)</span>', lambda match: html.unescape(match.group(1)), parts[i + 1].strip())
            paragraph = paragraph.replace('<p>', '<p id="' + anchor('ref-' + key) + '"><strong>[' + bib_numbers[key] + ']</strong> ', 1)
            rendered_refs[anchor('ref-' + key)] = paragraph
        if len(rendered_refs) != len(entries):
            raise ValueError("Bibliography conversion lost entries")

    overview = document["units"][0]
    index_records = []
    for index, unit in enumerate(document["units"]):
        slug = unit["slug"]
        chunk = pages[slug]
        cited = set(re.findall(r'href="#(' + re.escape(prefix) + r'-ref-[^"]+)"', chunk))

        def link(match):
            identifier = match.group(1)
            if identifier in rendered_refs:
                return match.group(0)
            target = identifiers.get(identifier)
            if target is None:
                raise ValueError("Unresolved manuscript link in " + slug + ": " + identifier)
            return 'href="' + (target + '.html' if target != slug else '') + '#' + identifier + '"'

        chunk = re.sub(r'href="#([^"]+)"', link, chunk)
        if document["kind"] != 'single':
            if index == 0:
                navigation = '<h2 id="' + prefix + '-chapters">Proof chapters</h2><ol>' + ''.join('<li><a href="' + item['slug'] + '.html">' + html.escape(item['title']) + '</a></li>' for item in document['units'][1:]) + '</ol>'
                chunk = '<p class="named-proof-overview">' + html.escape(unit['description']) + '</p>\n' + navigation + chunk
            else:
                designation = unit.get('division', ('Chapter ' if document['kind'] == 'chapters' else 'Part ') + str(index))
                chunk = '<p class="named-proof-overview"><a href="' + overview['slug'] + '.html">' + html.escape(overview['title']) + '</a> · ' + designation + '. The theorem and equation numbers agree with the revised manuscript.</p>\n' + chunk
        if cited:
            chunk += '<h2 id="' + prefix + '-references">References</h2>\n'
            chunk += '\n'.join(text for key, text in rendered_refs.items() if key in cited) + '\n'
        chunk = re.sub(r'href="#([^"]+)"', link, chunk)
        chunk = adapt_web_copy(slug, chunk)
        chunk += companion_navigation(document)
        chunk += '<h2 id="' + prefix + '-proof-inputs-and-source-record">Verification and source</h2><p>The <a href="https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/completed_families">repository verification guide</a> records the finite proof inputs, their exact checks and the relation to earlier certificates. The proofs retain their stated base fields and parameter ranges.</p>\n'
        chunk = re.sub(r'class="(theorem|lemma|proposition|corollary|remark)"', r'class="\1 math-block"', chunk)
        chunk = chunk.replace('https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/', '')
        if re.search(r'\\(?:label|cite|eqref|ref)\{|data-cites|class="math (?:inline|display)"', chunk):
            raise ValueError('Unresolved TeX structure in ' + slug)
        final_identifiers = re.findall(r'\bid="([^"]+)"', chunk)
        if len(final_identifiers) != len(set(final_identifiers)):
            raise ValueError('Repeated final HTML identifier in ' + slug)
        (output / (slug + '.html')).write_text(chunk)
        index_records.append({'slug': slug, 'title': unit['title'], 'anchors': re.findall(r'\bid="([^"]+)"', chunk), 'references': [key for key in rendered_refs if key in cited]})
    return {'document': document['key'], 'pages': index_records, 'labels': len(labels), 'bibliography': len(entries)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    parser.add_argument('--output', type=Path, default=REPO / 'content/named-updates' / CONFIG['folder'])
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    results = [render_document(document, args.directory, args.output) for document in CONFIG['documents']]
    (HERE / 'rendered-index.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps([{'document': r['document'], 'pages': len(r['pages']), 'labels': r['labels'], 'references': r['bibliography']} for r in results], indent=2))


if __name__ == '__main__':
    main()
