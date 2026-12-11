"""Render the two preserved uniform-family reports as linked proof chapters.

The reports are kept unchanged in literature/manuscripts.  This renderer only
adapts heading levels, links, historical catalogue wording, and navigation,
and clarifies the label of one constant leading coefficient in the prose.
Pandoc is needed for regeneration; it is not needed for the website build.
"""

from pathlib import Path
import hashlib
import html
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "literature/manuscripts/2026-12-11-uniform-families"
CONFIG_PATH = ROOT / "scripts/uniform-family-chapters.json"
CONFIG = json.loads(CONFIG_PATH.read_text())
OUT = ROOT / "content/named-updates" / CONFIG["folder"]
GUIDE = "https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/uniform_families"


def prepare(source):
    for macro in ("Disc", "Res"):
        source = re.sub(r"\\" + macro + r"(?![A-Za-z])", lambda _: r"\operatorname{" + macro + "}", source)
    # KaTeX supports the array itself but not TeX's intercolumn insertion.
    # Only spacing changes; all four columns and every entry are preserved.
    source = source.replace(r"{c|l@{\qquad}c|l}", "{c|lc|l}")
    return source


def math_expressions(text):
    return re.findall(r"\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)", text)


def normalize_math(expression):
    return re.sub(r"\s+", "", html.unescape(prepare(expression)))


def math_digest(expressions):
    data = "\n".join(normalize_math(a or b) for a, b in expressions)
    return hashlib.sha256(data.encode()).hexdigest()


def render_report(key):
    chapters = [c for c in CONFIG["chapters"] if c["source"] == key]
    source = prepare((SOURCE / (key + ".md")).read_text())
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
        raise ValueError(f"Expected {len(chapters)} {key} chapters, found {len(chunks)}")
    owners, bodies = {}, {}
    for chapter, body in zip(chapters, chunks):
        slug = chapter["slug"]
        chapter["math_count"] = len(math_expressions(body))
        chapter["math_sha256"] = math_digest(math_expressions(body))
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
                raise ValueError(f"Unresolved source link: {slug} -> {match[1]}")
            owner, identifier = options[0]
            return 'href="' + (owner + '.html' if owner != slug else '') + '#' + identifier + '"'

        body = re.sub(r'href="#([^"]+)"', link, body)
        body = body.replace("with nonzero constant coefficient", "with nonzero constant leading coefficient")
        body = body.replace("The live catalogue consulted in this round contains 540 entries.",
                            "The report compared its results with a 540-record catalogue snapshot.")
        body = body.replace("The current catalogue contains 540 entries.",
                            "The source comparison used a 540-record catalogue snapshot.")
        body = body.replace("The linked catalogue was inspected on 11 December 2026 and contains 540 entries.",
                            "The source report compared its results with a 540-record catalogue snapshot inspected on 11 December 2026, before this integration.")
        body = body.replace("The current irreducibility label is", "The irreducibility label in that snapshot was")
        body = body.replace("Exact correspondence with the current Atlas", "Scope index and catalogue comparison")
        body = body.replace("The current Atlas entry states reducibility", "Before this integration, the Atlas entry recorded reducibility")
        body = body.replace("The starting point is the current", "The starting point was the")
        body = body.replace("The current Atlas, retrieved on 11 December 2026, already gives", "The Atlas snapshot consulted by the report already gave")
        body = body.replace("https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html", "../../named-polynomials.html")
        body = body.replace("https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/", "")
        if index == 0:
            body = '<nav aria-labelledby="' + slug + '-chapters"><h2 id="' + slug + '-chapters">Proof chapters</h2><ol>' + ''.join(
                '<li><a href="' + c["slug"] + '.html">' + html.escape(c["title"]) + '</a></li>' for c in chapters[1:]) + '</ol></nav>\n' + body
        else:
            body = '<p class="named-proof-overview"><a href="' + chapters[0]["slug"] + '.html">Report overview</a> · ' + chapter["division"] + '.</p>\n' + body
        if key == "uniform" and slug in ("uniform-methods-overview", "laguerre-integral-earlier-band"):
            body = '<aside class="named-latest-result"><p><strong>Expanded positive-parameter range.</strong> The <a href="laguerre-integral-complete-band.html">subsequent classification through parameter 2160</a> includes this report’s positive band. The negative-parameter classification here still has its separate bound 1806.</p></aside>\n' + body
        if slug.endswith("verification"):
            body = '<aside class="named-latest-result"><p><strong>Current reproduction commands.</strong> Use the <a href="' + GUIDE + '">repository verification guide</a> and its <code>run_certificates.py</code> entry point. The package inventory and commands below describe the supplied source archive, including its original build script and assembled PDF. Those archive-root paths are historical; the repository preserves the manuscript sources and verification inputs in the layout documented by the guide. Complete finite proof inputs and illustrative identity checks have separate roles.</p></aside>\n' + body
        if 'id="' + slug + '-theorem"' not in body:
            body = '<span id="' + slug + '-theorem"></span>\n' + body
        body += '<h2 id="' + slug + '-verification-guide">Verification and source record</h2><p>The <a href="' + GUIDE + '">verification guide</a> identifies the exact source files and reproducible checks. The unbounded conclusions use the mathematical arguments in this chapter; finite diagnostics retain their stated ranges.</p>\n'
        if len(math_expressions(body)) != chapter["math_count"] or math_digest(math_expressions(body)) != chapter["math_sha256"]:
            raise ValueError("A web adaptation changed a mathematical expression: " + slug)
        (OUT / (slug + ".html")).write_text(body)
        chapter["anchors"] = re.findall(r'\bid="([^"]+)"', body)
        if len(chapter["anchors"]) != len(set(chapter["anchors"])):
            raise ValueError("Duplicate chapter anchors: " + slug)
        path = OUT / (slug + ".json")
        if not path.exists():
            record = {
                "proofFiles": [slug + ".html"],
                "summary": chapter["title"] + ". The full statement specifies its coefficient field, parameters and exceptional cases.",
                "entries": [],
                "sources": [{"url": "https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/" + slug + ".html",
                             "label": "Polynomial Arithmetic Atlas, " + chapter["title"],
                             "scope": "Supplied research report, 11 December 2026; the chapter gives the proof and credits its published inputs."}],
            }
            path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for key in ("uniform", "round2"):
        render_report(key)
    CONFIG_PATH.write_text(json.dumps(CONFIG, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"chapters": len(CONFIG["chapters"]), "mathematical_expressions": sum(c["math_count"] for c in CONFIG["chapters"])}))


if __name__ == "__main__":
    main()
