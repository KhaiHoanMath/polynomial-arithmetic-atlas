"""Regenerate the 45 further-family proof chapters from the preserved reports.

Run from any directory: python scripts/render-further-family-manuscripts.py
Pandoc is required only for regeneration. The original reports are unchanged;
the adaptations below preserve mathematical content, numbered statements and
cross-references while making package paths and editorial history readable.
"""

from pathlib import Path
import html
import importlib.util
import json
import re
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "literature/manuscripts/2026-12-11-further"
CONFIG_PATH = ROOT / "scripts/further-family-chapters.json"
CONFIG = json.loads(CONFIG_PATH.read_text())
OUT = ROOT / "content/named-updates" / CONFIG["folder"]
GUIDE = "https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/further_families"


def make_record(chapter, body):
    slug = chapter["slug"]
    path = OUT / (slug + ".json")
    record = json.loads(path.read_text()) if path.exists() else {
        "proofFiles": [slug + ".html"],
        "summary": chapter["title"] + ". The proof specifies the field, parameter ranges and exceptional factors.",
        "entries": [],
        "sources": [{
            "url": "https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/" + slug + ".html",
            "label": "Polynomial Arithmetic Atlas, " + chapter["title"],
            "scope": "Reviewed proof notes, 11 December 2026. Published inputs and antecedent results are attributed in the chapter.",
        }],
    }
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    if f'id="{slug}-theorem"' not in body:
        body = '<span id="' + slug + '-theorem"></span>\n' + body
    (OUT / (slug + ".html")).write_text(body)
    chapter["anchors"] = re.findall(r'\bid="([^"]+)"', body)
    if len(chapter["anchors"]) != len(set(chapter["anchors"])):
        raise ValueError("Duplicate chapter anchors: " + slug)


def render_composition():
    chapters = [c for c in CONFIG["chapters"] if c["source"] == "composition"]
    source = (SOURCE / "composition.md").read_text()
    for macro in ("Disc", "Res"):
        source = re.sub(r"\\" + macro + r"(?![A-Za-z])", lambda _: r"\operatorname{" + macro + "}", source)
    source = source.replace("The starting point is the current [Polynomial Arithmetic Atlas catalogue]", "The starting point was the [Polynomial Arithmetic Atlas catalogue]")
    source = source.replace("https://arxiv.org/abs/math/9602214", "https://tudelft.roelofkoekoek.nl/documents/as98.pdf")
    process = subprocess.run(
        ["pandoc", "--from=markdown+tex_math_single_backslash+autolink_bare_uris", "--to=html5", "--mathjax", "--wrap=none"],
        input=source, text=True, capture_output=True, check=True,
    )
    if process.stderr.strip():
        raise ValueError(process.stderr)
    raw = re.sub(r'<span class="math (inline|display)">([\s\S]*?)</span>',
        lambda m: ('<span class="named-equation">' if m[1] == "display" else "") + html.unescape(m[2]) + ('</span>' if m[1] == "display" else ""), process.stdout)
    chunks = [part for part in re.split(r'(?=<h1\b)', raw) if part.startswith("<h1")]
    if len(chunks) != len(chapters):
        raise ValueError(f"Expected {len(chapters)} composition chapters, found {len(chunks)}")
    owners, bodies = {}, {}
    for chapter, body in zip(chapters, chunks):
        slug = chapter["slug"]
        prefix = slug + "-"
        body = re.sub(r'\bid="([^"]+)"', lambda m: 'id="' + prefix + m[1] + '"', body)
        body = re.sub(r'<h[3-6]([^>]*)>([\s\S]*?)</h[3-6]>', r'<p\1><strong>\2</strong></p>', body)
        body = re.sub(r'<(/?)h2\b', r'<\1h3', body)
        body = re.sub(r'<(/?)h1\b', r'<\1h2', body)
        for identifier in re.findall(r'\bid="([^"]+)"', body):
            owners.setdefault(identifier[len(prefix):], []).append((slug, identifier))
        bodies[slug] = body
    for index, chapter in enumerate(chapters):
        slug = chapter["slug"]
        body = bodies[slug]

        def link(match):
            options = owners.get(match[1], [])
            options = [o for o in options if o[0] == slug] or options
            if len(options) != 1:
                raise ValueError(f"Unresolved report link: {slug} -> {match[1]}")
            owner, identifier = options[0]
            return 'href="' + (owner + '.html' if owner != slug else '') + '#' + identifier + '"'

        body = re.sub(r'href="#([^"]+)"', link, body)
        if index == 0:
            body = '<nav aria-labelledby="further-composition-chapters"><h2 id="further-composition-chapters">Proof chapters</h2><ol>' + ''.join('<li><a href="' + c["slug"] + '.html">' + html.escape(c["title"]) + '</a></li>' for c in chapters[1:]) + '</ol></nav>\n' + body
        else:
            body = '<p class="named-proof-overview"><a href="' + chapters[0]["slug"] + '.html">' + chapters[0]["title"] + '</a> · ' + chapter["division"] + '.</p>\n' + body
        body = body.replace("https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html", "../../named-polynomials.html")
        body = body.replace("https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/", "")
        if slug == "meixner-polynomial-compositions":
            body += "\n" + (SOURCE / "krawtchouk-rational-boundary.html").read_text()
        body += '<h2 id="' + slug + '-verification">Verification and sources</h2><p>The <a href="' + GUIDE + '">repository verification guide</a> records the original source hashes, exact finite proof certificates, and separate illustrative diagnostics. The <a href="further-composition-verification.html">source review</a> records attribution and the limits of each conclusion.</p>\n'
        if slug == "further-composition-verification":
            body = '<aside class="named-latest-result"><p><strong>Current verification commands.</strong> Original package paths below are restored in a temporary directory by the repository replay script.</p><pre><code>python -m pip install -r scripts/further_families/requirements.txt\npython -B scripts/further_families/run_certificates.py --group composition</code></pre><p>The comparison with earlier Atlas entries records the baseline consulted by the manuscript.</p></aside>\n' + body
        make_record(chapter, body)


def alignment_rows(text):
    """Split only top-level alignment rows, preserving substack line breaks."""
    rows, depth, start, i = [], 0, 0, 0
    while i < len(text):
        if text[i:i + 2] == r"\\" and depth == 0:
            rows.append(text[start:i])
            i += 2
            spacing = re.match(r"\[[^\]]*\]", text[i:])
            if spacing:
                i += len(spacing[0])
            start = i
            continue
        if text[i] == "\\":
            i += 2
            continue
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
        i += 1
    if text[start:].strip():
        rows.append(text[start:])
    if depth:
        raise ValueError("Unbalanced alignment braces")
    return rows


def prepare_arithmetic(source, aux):
    # A manual tag containing a section reference is written as nested braces
    # by amsmath. Read that first field with balanced braces, then resolve it
    # before passing the compact labels to the shared renderer.
    raw_labels = {}
    for match in re.finditer(r"\\newlabel\{([^}]+)\}\{", aux):
        start = match.end()
        if aux[start] != "{":
            raise ValueError("Malformed compiled label")
        depth, end = 1, start + 1
        while depth:
            if aux[end] == "{":
                depth += 1
            elif aux[end] == "}":
                depth -= 1
            end += 1
        raw_labels[match[1]] = aux[start + 1:end - 1]
    normalized = {}
    for key, value in raw_labels.items():
        value = re.sub(r"\\ref\s*\{([^}]+)\}", lambda m: raw_labels[m[1]], value)
        while value.startswith("{") and value.endswith("}"):
            value = value[1:-1]
        if not re.fullmatch(r"[A-Za-z0-9.]+", value):
            raise ValueError("Unresolved compiled number: " + key + " = " + value)
        normalized[key] = value
    aux = "\n".join(r"\newlabel{" + key + "}{{" + value + "}{}}" for key, value in normalized.items()) + "\n"
    labels = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux))
    source = re.sub(r"\\begin\{abstract\}[\s\S]*?\\end\{abstract\}", "", source)
    source = re.sub(r"\\path\{([^{}|]*)\}", lambda m: r"\verb|" + m[1] + "|", source)
    source = re.sub(r"\\tag\{\\ref\{([^}]+)\}([^}]*)\}", lambda m: r"\tag{" + labels[m[1]] + m[2] + "}", source)
    source = source.replace(r"\tag{\(*\)}", r"\tag{*}")
    # Pandoc treats a leading [coefficient] as an alignment-position option.
    # An empty math group preserves that coefficient-extraction operator.
    source = re.sub(r"(\\begin\{(?:align\*?|aligned|gather\*?|gathered)\}\s*)(?=\[)", r"\1{}", source)
    source = source.replace("The catalogue was compared with its current repository build manifests,", "The source report compared the catalogue with the repository build manifests available at the time,")
    # Every theorem shares one section-local counter. Compile-derived labels
    # cross-check it; synthetic labels preserve otherwise unlabelled numbers.
    section, theorem, synthetic = 0, 0, []
    pattern = r"\\section\*?\{|\\begin\{(theorem|lemma|proposition|corollary|remark|definition|example)\}(?:\[[^\]]*\])?"

    def numbered_statement(match):
        nonlocal section, theorem
        if match[0].startswith(r"\section"):
            if "*" not in match[0]:
                section += 1
                theorem = 0
            return match[0]
        theorem += 1
        number = f"{section}.{theorem}"
        following = source[match.end():]
        label = re.match(r"\s*\\label\{([^}]+)\}", following)
        if label:
            if labels.get(label[1]) != number:
                raise ValueError(f"Theorem counter disagrees with compiled report: {label[1]}")
            return match[0]
        key = f"web-statement-{section}-{theorem}"
        synthetic.append((key, number))
        return match[0] + r"\label{" + key + "}"

    source = re.sub(pattern, numbered_statement, source)

    def numbered_alignment(match):
        rows = alignment_rows(match[1])
        labelled = [(i, key) for i, row in enumerate(rows) for key in re.findall(r"\\label\{([^}]+)\}", row)]
        if not labelled:
            raise ValueError("An align environment has no compiled reference")
        last_index, last_key = labelled[-1]
        sec, last_number = map(int, labels[last_key].split("."))
        pieces = []
        for i, row in enumerate(rows):
            number = f"{sec}.{last_number - last_index + i}"
            keys = re.findall(r"\\label\{([^}]+)\}", row)
            if keys:
                if len(keys) != 1 or labels[keys[0]] != number:
                    raise ValueError("Alignment number disagrees with compiled source")
            else:
                key = f"web-equation-{number.replace('.', '-')}"
                synthetic.append((key, number))
                row += r"\label{" + key + "}"
            pieces.append(r"\begin{equation}\begin{aligned}" + row + r"\end{aligned}\end{equation}")
        return "\n".join(pieces)

    source = re.sub(r"\\begin\{align\}([\s\S]*?)\\end\{align\}", numbered_alignment, source)
    aux += "\n" + "\n".join(r"\newlabel{" + key + "}{{" + number + "}{}}" for key, number in synthetic) + "\n"
    return source, aux, len(synthetic)


def render_arithmetic():
    chapters = [c for c in CONFIG["chapters"] if c["source"] == "arithmetic"]
    path = ROOT / "scripts/completed_families/render_manuscripts.py"
    spec = importlib.util.spec_from_file_location("atlas_report_renderer", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    source, aux, extra = prepare_arithmetic((SOURCE / "arithmetic.tex").read_text(), (SOURCE / "arithmetic.aux").read_text())
    units = [{**c, "description": c["title"]} for c in chapters]
    document = {"key": "arithmetic", "prefix": "ffi", "kind": "sections", "units": units}
    with TemporaryDirectory(prefix="atlas-further-render-") as tmp:
        directory = Path(tmp)
        (directory / "arithmetic.tex").write_text(source)
        (directory / "arithmetic.aux").write_text(aux)
        result = module.render_document(document, directory, OUT)
    for chapter in chapters:
        body = (OUT / (chapter["slug"] + ".html")).read_text()
        body = body.replace("/tree/main/scripts/completed_families", "/tree/main/scripts/further_families")
        body = body.replace("The theorem and equation numbers agree with the revised manuscript.", "The theorem and equation numbers agree with the source report.")
        body = body.replace('href="cube-root-complete.html"', 'href="cube-root-taylor-complete-groups.html"')
        body = body.replace('https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/blob/main/content/named-updates/2026-12-07-fourth/geometric.json', 'higher-rank-symmetric-groups.html')
        body = body.replace('https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/blob/main/content/named-updates/2026-12-10-carlitz/carlitz-complete-irreducibility.html', 'carlitz-complete-irreducibility.html')
        if chapter["slug"] == "further-arithmetic-families":
            body += '<aside class="named-latest-result"><p><strong>Replay the exact finite proof inputs.</strong> The repository restores the original package layout and verifies every input hash.</p><pre><code>python -m pip install -r scripts/further_families/requirements.txt\npython -B scripts/further_families/run_certificates.py --group arithmetic</code></pre></aside>\n'
        make_record(chapter, body)
    return {"pages": len(chapters), "compiled_labels": result["labels"] - extra, "additional_numbered_anchors": extra}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    render_composition()
    arithmetic = render_arithmetic()
    CONFIG_PATH.write_text(json.dumps(CONFIG, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"chapters": len(CONFIG["chapters"]), "arithmetic": arithmetic}, indent=2))


if __name__ == "__main__":
    main()
