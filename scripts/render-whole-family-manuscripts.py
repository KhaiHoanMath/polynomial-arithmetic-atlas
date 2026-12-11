"""Render the two reviewed 11 December reports as linked proof chapters.

Usage: python scripts/render-whole-family-manuscripts.py SOURCE_DIRECTORY
The directory must contain complete_irreducibility.tex and its compiled .aux,
and complete_polynomial_families.md. Pandoc is needed only for regeneration.
The website build uses the checked HTML and JSON records directly.
"""

from pathlib import Path
import argparse
import html
import importlib.util
import json
import re
import subprocess
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
FOLDER = "2026-12-11-whole-families"
OUT = ROOT / "content/named-updates" / FOLDER
GUIDE = "https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/whole_families"
SUPPLEMENTS = {
    "pasternack-hahn-irreducibility": "hahn-edge-through-nine.html",
    "pasternack-hahn-all-powers": "hahn-centered-five-shapes.html",
    "orthogonal-all-power-transfers": "zernike-through-nine.html",
}

ORTHOGONAL = [
    ("orthogonal-complete-irreducibility", "Complete irreducibility and power substitutions: orthogonal families"),
    ("norm-and-specialization-transfers", "Norm and specialization principles for irreducibility"),
    ("pasternack-hahn-irreducibility", "Pasternack and fixed-shape Hahn: direct generic irreducibility"),
    ("pasternack-hahn-all-powers", "Pasternack and fixed-shape Hahn under every power substitution"),
    ("jacobi-gegenbauer-complete-irreducibility", "Complete Jacobi and Gegenbauer irreducibility sequences"),
    ("orthogonal-all-power-transfers", "Zernike, Legendre, Schur and Bessel power substitutions"),
    ("narayana-direct-irreducibility", "Both Narayana families: direct irreducibility transfers"),
    ("classical-irreducibility-and-normalizations", "Classical irreducibility proofs and exact normalizations"),
    ("generic-shape-all-powers", "Generic Jacobi, Laguerre and Gegenbauer under every power"),
    ("q-lommel-all-powers", "Three generic q-Lommel systems under every power"),
    ("q-bateman-pasternack-all-powers", "Generic q-Bateman and q-Pasternack power families"),
    ("orthogonal-certificate-guide", "Exact certificates for the complete orthogonal sequences"),
    ("jacobi-edge-direct-resultants", "A direct resultant proof for five Jacobi edges"),
    ("legendre-direct-resultants", "Legendre irreducibility by direct resultants"),
    ("legendre-first-derivative-resultants", "Every first Legendre derivative by direct resultants"),
    ("symmetric-jacobi-direct-resultants", "A direct symmetric Jacobi criterion and complete tails"),
    ("iliev-xu-diagonal-boundary", "The diagonal boundary of the Iliev–Xu conjecture"),
    ("euclid-finite-field-irreducibility", "Euclid polynomials: a complete finite-field proof"),
]

SPARSE = [
    ("whole-polynomial-families", "Complete necklace, factorial and Newman families"),
    ("necklace-derivative-strong-irreducibility", "Every necklace derivative residual is strongly irreducible"),
    ("necklace-critical-values-discriminants", "Necklace critical values and complete discriminant factorizations"),
    ("factorial-all-residues", "Factorial multisections in every natural residue class"),
    ("zeroth-factorial-sections", "Zeroth factorial sections and the norm principle"),
    ("factorial-norm-powers", "Factorial-ratio norms and every power substitution"),
    ("shifted-factorial-ternary", "Shifted factorial sections with ternary coefficients"),
    ("shifted-factorial-height-two", "Shifted factorial sections with coefficients of absolute value at most two"),
    ("newman-symmetric-outer", "Newman pentanomials with symmetric outer exponents"),
    ("signed-divisor-derivatives", "Signed divisor derivatives: complete residual factorizations"),
    ("signed-divisor-critical-values", "Critical values for every full divisor-sign pattern"),
    ("signed-divisor-generic-groups", "Generic symmetric groups for full divisor-sign patterns"),
    ("signed-divisor-all-power-groups", "Full signed divisor pencils under every power substitution"),
    ("weighted-divisor-extensions", "Weighted divisor operators with higher prime valuations"),
    ("signed-operator-discriminants", "Signed divisor operators and their discriminants"),
    ("necklace-generic-groups", "Necklace generic groups and exact constant fields"),
    ("whole-family-sources-verification", "Sources and verification for necklace, factorial and Newman families"),
]


def replace_exact(text, before, after, *, count=1):
    found = text.count(before)
    if found != count:
        raise ValueError(f"Expected {count} occurrences, found {found}: {before[:100]}")
    return text.replace(before, after)


def before_sources(body, addition):
    """Place a supplementary argument before the chapter's source apparatus."""
    for marker in ('<h2 id="wfi-references">', '<h2 id="wfi-proof-inputs-and-source-record">'):
        if marker in body:
            return body.replace(marker, addition + "\n" + marker, 1)
    raise ValueError("Missing source section in the rendered orthogonal chapter")


def make_record(slug, title, body):
    """Keep any reviewed catalogue entries when regenerating chapter HTML."""
    file = OUT / (slug + ".json")
    record = json.loads(file.read_text()) if file.exists() else {
        "proofFiles": [slug + ".html"],
        "summary": title + ". The proof specifies the field, every parameter range, and all exceptional factors.",
        "entries": [],
        "sources": [{
            "url": "https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/" + slug + ".html",
            "label": "Khai-Hoan Nguyen-Dang, " + title,
            "scope": "Reviewed proof notes, 11 December 2026. Classical inputs and antecedent results are attributed in the chapter.",
        }],
    }
    file.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    if f'id="{slug}-theorem"' not in body:
        body = '<span id="' + slug + '-theorem"></span>\n' + body
    (OUT / (slug + ".html")).write_text(body)
    return {"slug": slug, "title": title, "anchors": re.findall(r'\bid="([^"]+)"', body)}


def render_orthogonal(source_directory):
    module_path = ROOT / "scripts/completed_families/render_manuscripts.py"
    spec = importlib.util.spec_from_file_location("atlas_manuscript_renderer", module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    source = (source_directory / "complete_irreducibility.tex").read_text()
    source = re.sub(r"\\begin\{abstract\}[\s\S]*?\\end\{abstract\}", "", source)
    # Pandoc discards the path package's command as an unknown raw macro.
    # Its verbatim equivalent preserves the certificate names, including '_'.
    source = re.sub(r"\\path\{([^{}|]*)\}", lambda m: r"\verb|" + m[1] + "|", source)
    source = replace_exact(source,
        "Relative to the consulted catalogue, Pasternack and uniform-weight Gauss--Radau are complete irreducibility resolutions of rows previously marked partial.",
        "The current Atlas already contains all-degree Pasternack and uniform-weight Gauss--Radau results. This report supplies direct proofs and the explicitly stated all-power extensions.")
    source = replace_exact(source,
        "The Atlas is used as a catalogue and a source of questions. These notes do not alter its pages or repository. The relevant entry page is",
        "The current catalogue preserves the earlier Galois-group classifications and links these direct proofs separately. The relevant entry page is")
    units = [{"slug": slug, "title": title, "description": title, "division": "Section " + str(i + 1) if i < 12 else "Appendix " + chr(65 + i - 12)} for i, (slug, title) in enumerate(ORTHOGONAL)]
    document = {"key": "complete_irreducibility", "prefix": "wfi", "kind": "sections", "units": units}
    with TemporaryDirectory(prefix="atlas-whole-manuscript-") as tmp:
        directory = Path(tmp)
        (directory / "complete_irreducibility.tex").write_text(source)
        (directory / "complete_irreducibility.aux").write_bytes((source_directory / "complete_irreducibility.aux").read_bytes())
        module.render_document(document, directory, OUT)
    records = []
    for slug, title in ORTHOGONAL:
        body = (OUT / (slug + ".html")).read_text()
        body = body.replace("/tree/main/scripts/completed_families", "/tree/main/scripts/whole_families")
        body = body.replace("The theorem and equation numbers agree with the revised manuscript.", "The theorem and equation numbers agree with the source report.")
        if slug == "norm-and-specialization-transfers":
            # The source has precisely one unlabelled theorem environment.
            body = replace_exact(body, '<strong>Remark 4</strong>', '<strong>Remark 2.4</strong>')
        if slug == "orthogonal-certificate-guide":
            body = '<aside class="named-latest-result"><p><strong>Replay from this repository.</strong> The filenames below are the original package layout. The <a href="' + GUIDE + '">verification guide</a> gives the current commands and restores those files without changing their bytes.</p><pre><code>python -m pip install -r scripts/whole_families/requirements.txt\npython -B scripts/whole_families/run_certificates.py --group orthogonal</code></pre></aside>\n' + body
        if slug == "orthogonal-complete-irreducibility":
            body = before_sources(body, '<aside class="named-latest-result"><p><strong>Further consequences in this edition.</strong> Separate supplements combine this report with the earlier Atlas theorems to give <a href="pasternack-hahn-irreducibility.html#hahn-edge-through-nine-theorem">Hahn endpoint shapes one through nine</a>, <a href="pasternack-hahn-all-powers.html#hahn-centered-five-shapes-theorem">five centered Hahn shapes</a>, and <a href="orthogonal-all-power-transfers.html#zernike-through-nine-theorem">complete Zernike power factorizations through order nine</a>. The source report itself retains the narrower ranges in its summary table.</p><p>The Jacobi citations retain their original version-one locators. The <a href="../../bibliography.html#NguyenDang2026Jacobi">current bibliography record</a> identifies version two, dated 10 December 2026, and records which statements were compared.</p></aside>')
        if slug in SUPPLEMENTS:
            supplement = ROOT / "literature/manuscripts/2026-12-11/supplements" / SUPPLEMENTS[slug]
            body = before_sources(body, supplement.read_text())
        records.append(make_record(slug, title, body))
    return records


def render_sparse(source_directory):
    source = (source_directory / "complete_polynomial_families.md").read_text()
    # Define the three report macros in every math expression instead of requiring
    # a page-global macro dictionary. This keeps each formula independently valid.
    source = re.sub(r"\\Disc(?![A-Za-z])", r"\\operatorname{Disc}", source)
    source = re.sub(r"\\Res(?![A-Za-z])", r"\\operatorname{Res}", source)
    source = re.sub(r"\\rad(?![A-Za-z])", r"\\operatorname{rad}", source)
    source = source.replace("The current Atlas labels its uniform irreducibility assertion as claimed\nin a supplied manuscript.", "The earlier Atlas attributed its uniform irreducibility assertion to a supplied manuscript.")
    source = source.replace("necklace polynomials and their logarithmic derivatives", "necklace polynomials and their higher normalized derivatives")
    source = source.replace("Atlas already reports", "Atlas previously reported")
    source = source.replace("first-in-the-\nliterature priority", "historical priority")
    process = subprocess.run(["pandoc", "--from=markdown+tex_math_single_backslash+autolink_bare_uris", "--to=html5", "--mathjax", "--wrap=none"], input=source, text=True, capture_output=True, check=True)
    if process.stderr.strip():
        raise ValueError(process.stderr)
    raw = process.stdout
    raw = re.sub(r'<span class="math (inline|display)">([\s\S]*?)</span>',
        lambda m: ('<span class="named-equation">' if m[1] == "display" else "") + html.unescape(m[2]) + ('</span>' if m[1] == "display" else ""), raw)
    chunks = [part for part in re.split(r'(?=<h1\b)', raw) if part.startswith("<h1")]
    if len(chunks) != len(SPARSE):
        raise ValueError(f"Expected {len(SPARSE)} sparse chapters, found {len(chunks)}")
    owners = {}
    chapters = {}
    for (slug, _), body in zip(SPARSE, chunks):
        prefix = slug + "-"
        body = re.sub(r'\bid="([^"]+)"', lambda m: 'id="' + prefix + m[1] + '"', body)
        body = re.sub(r'<h[3-6]([^>]*)>([\s\S]*?)</h[3-6]>', r'<p\1><strong>\2</strong></p>', body)
        body = re.sub(r'<(/?)h2\b', r'<\1h3', body)
        body = re.sub(r'<(/?)h1\b', r'<\1h2', body)
        for identifier in re.findall(r'\bid="([^"]+)"', body):
            old = identifier[len(prefix):]
            owners.setdefault(old, []).append((slug, identifier))
        chapters[slug] = body
    records = []
    overview = SPARSE[0]
    for index, (slug, title) in enumerate(SPARSE):
        body = chapters[slug]
        def link(match):
            target = match[1]
            options = owners.get(target, [])
            same = [o for o in options if o[0] == slug]
            options = same or options
            if len(options) != 1:
                raise ValueError(f"Unresolved or ambiguous report link: {slug} -> {target}")
            owner, identifier = options[0]
            return 'href="' + (owner + '.html' if owner != slug else '') + '#' + identifier + '"'
        body = re.sub(r'href="#([^"]+)"', link, body)
        if index == 0:
            navigation = '<nav aria-labelledby="whole-proof-chapters"><h2 id="whole-proof-chapters">Proof chapters</h2><ol>' + ''.join('<li><a href="' + key + '.html">' + html.escape(label) + '</a></li>' for key, label in SPARSE[1:]) + '</ol></nav>\n'
            body = navigation + body
        else:
            body = '<p class="named-proof-overview"><a href="' + overview[0] + '.html">' + overview[1] + '</a> · Chapter ' + str(index) + '.</p>\n' + body
        body = body.replace("https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html", "../../named-polynomials.html")
        body = body.replace("https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/", "")
        if slug == "signed-divisor-generic-groups":
            body += "\n" + (ROOT / "literature/manuscripts/2026-12-11/supplements/divisor-gap-indecomposability.html").read_text()
        body += '<h2 id="' + slug + '-verification">Verification and sources</h2><p>The <a href="' + GUIDE + '">repository verification guide</a> distinguishes exact proof certificates from illustrative identity checks. The <a href="whole-family-sources-verification.html">source review</a> identifies the precise external inputs and their attribution.</p>\n'
        # Historical package commands remain meaningful via the exact staging layout.
        if slug == "whole-family-sources-verification":
            body = '<aside class="named-latest-result"><p><strong>Current website scope.</strong> The comparison table records the state consulted for the source report. The catalogue now incorporates the proofs below, while retaining the separate hypotheses of its existing Galois-group theorems.</p></aside>\n' + body
        if slug == "shifted-factorial-ternary":
            body = body.replace("from the chapter on all factorial residue classes", 'from the <a href="factorial-all-residues.html">chapter on all factorial residue classes</a>')
        records.append(make_record(slug, title, body))
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    records = render_orthogonal(args.directory) + render_sparse(args.directory)
    configuration = {"folder": FOLDER, "date": "2026-12-11", "chapters": records}
    (ROOT / "scripts/whole-family-chapters.json").write_text(json.dumps(configuration, ensure_ascii=False, indent=2) + "\n")
    print(f"Rendered {len(ORTHOGONAL)} orthogonal and {len(SPARSE)} necklace/factorial/Newman chapters.")


if __name__ == "__main__":
    main()
