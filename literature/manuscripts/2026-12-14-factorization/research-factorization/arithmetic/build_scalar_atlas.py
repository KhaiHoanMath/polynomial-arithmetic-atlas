#!/usr/bin/env python3
"""Build reviewable Atlas fragments in scratch, without repository edits."""
from __future__ import annotations
import html
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
OUT = HERE / "atlas"
OUT.mkdir(exist_ok=True)
SOURCE = (HERE / "scalar_whole_family.tex").read_text()
SPLIT = r"\subsection{Exact Littlewood parity obstructions}"
kac_tex, littlewood_tex = SOURCE.split(SPLIT, 1)
littlewood_tex = SPLIT + littlewood_tex
KAC = "kac-whole-laws"
LITTLEWOOD = "littlewood-all-degrees"
IDS = {
    "scalar:section": f"{KAC}-theorem",
    "scalar:statements": f"{KAC}-statement",
    "scalar:analytic-input": f"{KAC}-analytic-input",
    "scalar:concentration": f"{KAC}-concentration",
    "scalar:cyclotomic-tail": f"{KAC}-cyclotomic-tail",
    "scalar:completion": f"{KAC}-completion",
    "scalar:moment-extension": f"{KAC}-moment-extension",
    "scalar:littlewood-parity": f"{LITTLEWOOD}-statement",
    "scalar:fourier": f"{LITTLEWOOD}-leading-constants",
    "scalar:prime-hierarchy": f"{LITTLEWOOD}-prime-hierarchy",
    "scalar:dominance": f"{LITTLEWOOD}-conditional-dominance",
}
BV_PDF = "https://arxiv.org/pdf/1810.13360"
BV_DOI = "https://doi.org/10.4310/ACTA.2019.v223.n2.a1"
CT_PDF = "https://hexagonmath.org/pdf/2610.00200v2"
BORST_PDF = "https://people.math.harvard.edu/~pmwood/Publications/RandPoly5.pdf"
BORST_DOI = "https://doi.org/10.1080/10586458.2017.1325790"
REPAIR = ("https://github.com/tqyqiqi1509/cureton-thorner-v2-review/blob/main/"
          "DedekindZeta-v2-local-revised.tex")
REPAIR_PROVENANCE = ("https://github.com/tqyqiqi1509/cureton-thorner-v2-review/blob/main/"
                     "DedekindZeta-v2-local-revised.provenance.json")
sources = [
    {
        "url": BV_DOI,
        "label": "Emmanuel Breuillard and Peter P. Varjú, Irreducibility of random polynomials of large degree, Acta Mathematica 223 (2019), 195–249",
        "scope": "Published Theorem 5: a polynomial coefficient-height bound, a common interior law with a uniform l2 gap, arbitrary independent endpoint laws, and a shrinking zero-free disk for every root field imply one irreducible core plus cyclotomic factors. No Galois-group conclusion is imported from this theorem."
    },
    {
        "url": BV_PDF,
        "label": "Breuillard–Varjú, author version arXiv:1810.13360v2 (16 October 2019)",
        "scope": "Theorem 5 on author-PDF page 5; Lemma 45 and Section 9.2 on pages 44–45. The present chapter independently proves uniform concentration and the complete cyclotomic tail, including the changed constant-term law after conditioning."
    },
    {
        "url": CT_PDF,
        "label": "Dean Cureton and Jesse Thorner, Report: A quasi-Riemann hypothesis for Dedekind zeta functions, Hexagon 2610.00200v2",
        "scope": "External October 2026 preprint, Theorem 1.1 on page 3: every number-field Dedekind zeta function is zero-free in Re(s)>31/32 away from its pole at 1. The catalogue retains Claimed status for deductions that depend on this external input."
    },
    {
        "url": REPAIR,
        "label": "Tang review repository: separate repair of Cureton–Thorner Lemma 8.1",
        "scope": "A separately posted local revision replaces the compact-integral justification in Lemma 8.1 by an invariant-form argument. It is not an upstream revision of the original authors' Lean proof. The common analytic-provenance chapter records the review scope."
    },
    {
        "url": REPAIR_PROVENANCE,
        "label": "Provenance record for the separate Lemma 8.1 repair",
        "scope": "Identifies the official and revised source hashes and the specific replaced lines. The complete Lean dependency graph was not independently rebuilt for this Atlas deduction."
    },
]
borst_sources = [
    {
        "url": BORST_DOI,
        "label": "Christian Borst, Evan Boyd, Claire Brekken, Samantha Solberg, Melanie Matchett Wood and Philip Matchett Wood, Irreducibility of Random Polynomials, Experimental Mathematics 27(4) (2018), 498–506",
        "scope": "Published predecessor for the linear-factor count and conditional dominance conjecture; online publication 30 May 2017. The odd-degree event count is not claimed as new here."
    },
    {
        "url": BORST_PDF,
        "label": "Borst–Boyd–Brekken–Solberg–Wood–Wood, author PDF",
        "scope": "Lemma 5.2 and Proposition 5.3 give the parity and linear-factor count; Conjecture 2.1 asks for asymptotic conditional dominance of linear factors in odd degree. The present all-orders theorem proves that conclusion from ZF_1/32, with an explicit error."
    },
]

provenance = r'''<div class="named-proof-provenance">
<p><strong>Input provenance and catalogue status.</strong>
The implication proved here is complete from
\((\mathrm{ZF}_{1/32})\): every number-field Dedekind zeta function is
zero-free in \(\operatorname{Re}s&gt;31/32\), apart from its pole at one.
The proposed unconditional conclusion depends on the external
<a href="https://hexagonmath.org/pdf/2610.00200v2">Cureton–Thorner v2 preprint</a>
together with the separately posted Tang repair of Lemma 8.1.
The repair is not an upstream formal-proof revision, and the complete Lean
dependency graph was not independently rebuilt. The catalogue status is
<strong>Claimed</strong>, the review status is <strong>Source checked</strong>,
and the contribution status is <strong>Proposed theorem</strong>.
See the <a href="random-factor-transfer.html#analytic-provenance">common analytic provenance and repair review</a>.
The mathematical deduction below does not assume Dedekind RH in addition to
\((\mathrm{ZF}_{1/32})\).</p>
</div>
'''
overview = ('<p class="named-proof-overview">'
            '<a href="random-factor-transfer.html">Whole-family factorization probabilities</a>'
            ' · Reviewed 14 December 2026.</p>\n')

equation_data: dict[str, tuple[str, str, str]] = {}
env_re = re.compile(r"\\begin\{(equation|align)\}(.*?)\\end\{\1\}", re.S)
for slug, tex, prefix in [(KAC, kac_tex, "K"), (LITTLEWOOD, littlewood_tex, "L")]:
    number = 0
    for match in env_re.finditer(tex):
        for label in re.findall(r"\\label\{([^}]+)\}", match.group(2)):
            number += 1
            tag = f"{prefix}{number}"
            target = f"{slug}-eq-{number}"
            equation_data[label] = (slug, target, tag)
            IDS[label] = target


def transform(tex: str, slug: str) -> str:
    def equation(match: re.Match[str]) -> str:
        env, body = match.groups()
        if env == "align":
            # Pandoc wraps align in aligned, where nested row tags are invalid.
            # The source has two independent formulas; give each its own display.
            displays = []
            for row in re.split(r"\\\\\s*", body):
                row_labels = re.findall(r"\\label\{([^}]+)\}", row)
                if len(row_labels) != 1:
                    raise AssertionError("Expected one reference per aligned formula")
                label = row_labels[0]
                row = row.replace("&", "").replace(
                    r"\label{" + label + "}",
                    r"\tag{" + equation_data[label][2] + "}")
                displays.append(r"\hypertarget{" + IDS[label] + "}{}"
                                + r"\begin{equation*}" + row + r"\end{equation*}")
            return "\n".join(displays)
        labels = re.findall(r"\\label\{([^}]+)\}", body)
        anchors = "".join(r"\hypertarget{" + IDS[label] + "}{}" for label in labels)
        for label in labels:
            body = body.replace(r"\label{" + label + "}",
                                r"\tag{" + equation_data[label][2] + "}")
        return anchors + r"\begin{" + env + "*}" + body + r"\end{" + env + "*}"

    tex = env_re.sub(equation, tex)

    def eqref(match: re.Match[str]) -> str:
        target_slug, target, tag = equation_data[match.group(1)]
        href = ("" if target_slug == slug else target_slug + ".html") + "#" + target
        return r"\href{" + href + "}{(" + tag + ")}"

    tex = re.sub(r"\\eqref\{([^}]+)\}", eqref, tex)
    for old, new in IDS.items():
        tex = tex.replace(r"\label{" + old + "}", r"\label{" + new + "}")

    def cite(match: re.Match[str]) -> str:
        detail, key = match.groups()
        name, url = {
            "BV2019": ("Breuillard--Varj\\'u", BV_PDF),
            "CT2026": ("Cureton--Thorner", CT_PDF),
            "BorstEtAl2018": ("Borst et al.", BORST_PDF),
        }[key]
        text = name + (", " + detail if detail else "")
        return r"\href{" + url + "}{" + text + "}"

    tex = re.sub(r"\\cite(?:\[([^]]+)\])?\{([^}]+)\}", cite, tex)
    result = subprocess.run(
        ["pandoc", "--from=latex", "--to=html5", "--mathjax", "--wrap=none"],
        input=tex, text=True, capture_output=True, check=True)
    if result.stderr.strip():
        raise RuntimeError(result.stderr)
    body = result.stdout
    body = re.sub(r"<(/?)h1\b", r"<\1h2", body)
    # Leave the exact math delimiters for the Atlas renderer, without Pandoc spans.
    body = re.sub(r'<span\s+class="math inline">\s*(\\\([^<]*?\\\))\s*</span>',
                  r'\1', body)
    body = re.sub(r'<span\s+class="math display">\s*(\\\[[^<]*?\\\])\s*</span>',
                  r'\1', body)
    if re.search(r'<span\b[^>]*class="math (?:inline|display)"', body):
        raise AssertionError("Unexpected Pandoc math wrapper content")
    if 'data-cites=' in body or 'data-reference=' in body:
        raise AssertionError("Unresolved citation/reference")
    return body


kac_tex = kac_tex.replace(
    r"\section{The entire scalar Kac and Littlewood probability families}",
    r"\section{Every fixed integer coefficient law in the Kac family}")
kac_tex = kac_tex.replace(
    "in the original\nprobabilistic Kac and Littlewood families.",
    "in the original\nprobabilistic Kac family. The fair-sign specialization is proved in the\n"
    + r"\href{littlewood-all-degrees.html}{all-degree Littlewood chapter}.")
littlewood_tex = littlewood_tex.replace(
    "For even $n$ both $L_n(1)$ and $L_n(-1)$",
    r"\subsection{The complete characteristic-two restriction}" + "\n"
    + r"\label{littlewood-all-degrees-mod-two}" + "\n\n"
    + "For even $n$ both $L_n(1)$ and $L_n(-1)$")
littlewood_tex = littlewood_tex.replace(
    "The only cyclotomic polynomials of degree two are",
    r"\subsection{The exact quadratic obstruction}" + "\n"
    + r"\label{littlewood-all-degrees-quadratic-obstruction}" + "\n\n"
    + "The only cyclotomic polynomials of degree two are")
littlewood_tex = littlewood_tex.replace(
    "Corollary~S2", r"\href{kac-whole-laws.html#kac-whole-laws-statement}{Corollary S2}")

littlewood_intro = r'''<h2 id="littlewood-all-degrees-theorem">Littlewood polynomials in every degree</h2>
<p>This chapter covers the entire original family of independent fair-sign
polynomials over \(\mathbb Q\), with no restriction on the degree. Its
full-law input is the <a href="kac-whole-laws.html#kac-whole-laws-statement">finite cyclotomic obstruction theorem</a>.
The <a href="kac-whole-laws.html#kac-whole-laws-analytic-input">exact Breuillard–Varjú hypotheses</a>,
<a href="kac-whole-laws.html#kac-whole-laws-concentration">uniform concentration lemma</a>,
and <a href="kac-whole-laws.html#kac-whole-laws-cyclotomic-tail">all-degree cyclotomic tail</a>
are proved in the companion chapter. The remaining arithmetic and all
leading constants are proved below. The original Galois-group column is
unchanged.</p>
'''


def references(slug: str, items: list[dict[str, str]]) -> str:
    out = [f'<h2 id="{slug}-sources">Primary sources and exact review scope</h2>', '<ol>']
    for source in items:
        out.append('<li><a href="' + html.escape(source["url"], quote=True) + '">'
                   + html.escape(source["label"]) + '</a>. '
                   + html.escape(source["scope"]) + '</li>')
    out.append('</ol>')
    return "\n".join(out) + "\n"


kac_html = overview + provenance + transform(kac_tex, KAC) + references(KAC, sources)
littlewood_html = (overview + provenance + littlewood_intro
                  + transform(littlewood_tex, LITTLEWOOD)
                  + references(LITTLEWOOD, sources + borst_sources))
(OUT / (KAC + ".html")).write_text(kac_html)
(OUT / (LITTLEWOOD + ".html")).write_text(littlewood_html)

shared_attribution = (
    "Breuillard–Varjú supplies the published shrinking-disk factorization theorem. "
    "Cureton–Thorner supplies the external zero-free preprint input, with Tang's "
    "separately posted Lemma 8.1 repair identified in the common provenance "
    "chapter. The present notes give complete elementary proofs of uniform "
    "concentration, the all-order cyclotomic tail, endpoint conditioning, "
    "and the stated consequences. No historical priority claim is made.")
shared_review = (
    "The complete implication from the fixed zero-free half-plane was checked, "
    "including the exact hypotheses of Breuillard–Varjú Theorem 5 and uniformity "
    "in the coefficient and endpoint laws. The external CT v2 input and "
    "separate Tang repair retain their precise provenance; the complete Lean "
    "dependency graph was not independently rebuilt. The unconditioned "
    "catalogue conclusion therefore remains Claimed, while the implication "
    "from (ZF_1/32) is proved.")

kac_entry = {
    "id": "kac-polynomials-with-fixed-integer-coefficient-law",
    "title": "Kac polynomials with every fixed integer coefficient law",
    "irreducibilityStatus": "Claimed",
    "irreducibility": (
        r"From \((\mathrm{ZF}_{1/32})\), every fixed nondegenerate finitely "
        r"supported integer law, conditioned on \(a_0\ne0\), has irreducibility "
        r"probability \(1-O_\mu(n^{-1/2})\) in all degrees. More precisely, for "
        r"each fixed \(R\ge1\), reducibility differs by \(O_{\mu,R}(n^{-R/2})\) "
        r"from the probability of a cyclotomic factor of degree below \(R\). "
        r"The leading obstruction is \(P_n(1)P_n(-1)=0\), with remainder "
        r"\(O_\mu(n^{-1})\). The full-scope conclusion depends on the external "
        "CT v2 preprint and separate Lemma 8.1 repair; the implication is proved."),
    "note": (
        r"The chapter also proves a uniform theorem for laws supported in "
        r"\([-n^B,n^B]\) with maximum atom at most \(1-\eta\), and extends "
        r"the fixed-law conclusion to every nondegenerate integer law with "
        r"\(\mathbb E|A|^s<\infty\) for some \(s>0\). On the main event the "
        r"polynomial has one multiplicity-one noncyclotomic irreducible core "
        r"and a cyclotomic part of degree \(O(\sqrt n)\). These are whole-law "
        "probability statements, not deterministic irreducibility of every "
        "sample. The existing Galois statements are retained unchanged."),
    "attribution": shared_attribution,
    "review": shared_review,
    "reviewStatus": "Source checked",
    "contributionStatus": "Proposed theorem",
    "summary": (
        "Full original finite-law scope, with all-orders cyclotomic probabilities, "
        "uniform degree-dependent laws and a positive-moment extension; external "
        "zero-free input retains Claimed provenance."),
    "sections": [
        {"id": f"{KAC}-statement", "title": "Full original and uniform-law statements"},
        {"id": f"{KAC}-analytic-input", "title": "Exact analytic hypotheses"},
        {"id": f"{KAC}-concentration", "title": "Uniform concentration by quantile pairing"},
        {"id": f"{KAC}-cyclotomic-tail", "title": "All cyclotomic degrees and the core"},
        {"id": f"{KAC}-moment-extension", "title": "Every fixed law with a positive moment"},
    ],
    "replaceReferences": False,
}

littlewood_entry = {
    "id": "littlewood-polynomials-independent-fair-signs",
    "title": "Littlewood polynomials in every degree",
    "irreducibilityStatus": "Claimed",
    "irreducibility": (
        r"From \((\mathrm{ZF}_{1/32})\), the full sequence of degrees has an "
        r"all-orders finite-cyclotomic-obstruction formula. In odd degree "
        r"the reducibility probability is \(2\sqrt{2/(\pi(n+1))}+O(n^{-1})\), "
        r"with the exact \(\pm1\) event given in the proof. In even degree "
        r"it is \(4\sqrt3/(\pi(n+1))+O(n^{-2})\) when \(n\equiv2\pmod6\), "
        r"and \(O(n^{-2})\) otherwise. The fixed least-prime-divisor leading "
        "constants are also explicit. The full-scope conclusion depends on "
        "the external CT v2 preprint and separate Lemma 8.1 repair; the "
        "implication is proved."),
    "note": (
        r"For even \(n\), every cyclotomic factor has order \(d\) or \(2d\) "
        r"for an odd divisor \(d>1\) of \(n+1\), and partner factors cannot "
        r"both occur. If the least prime divisor of \(n+1\) is a fixed odd "
        r"prime \(p\), the leading reducibility probability is "
        r"\(\frac2{\sqrt p}(\frac{2p}{\pi(n+1)})^{(p-1)/2}\), with error "
        r"\(O_p(n^{-(p+1)/2})\). Conditional dominance of the linear factor "
        r"event in odd degree is \(1-O(n^{-1/2})\), and of the cyclotomic "
        r"partner pair for fixed \(p\) is \(1-O_p(n^{-1})\). Constants are "
        r"not uniform in growing \(p\). The initial-degree boundaries are "
        "stated explicitly. The existing Galois statements are retained unchanged."),
    "attribution": shared_attribution + (
        " Borst–Boyd–Brekken–Solberg–Wood–Wood supplies the classical "
        "linear-factor count and Conjecture 2.1. This chapter reproduces "
        "the parity normalization and proves the conditional-dominance "
        "conclusion from the stated zero-free input. It also proves the "
        "characteristic-two order restriction and fixed-prime lattice constants."),
    "review": shared_review + (
        " Independent enumeration of 65,532 sign choices in degrees 1–14 "
        "checks the displayed event identities and covariance determinant; "
        "the unbounded conclusions follow from the proofs, not those checks."),
    "reviewStatus": "Source checked",
    "contributionStatus": "Proposed theorem",
    "summary": (
        "Every degree in the original fair-sign family, with exact parity "
        "obstructions, even-degree constants and a fixed-prime hierarchy; "
        "external zero-free input retains Claimed provenance."),
    "sections": [
        {"id": f"{LITTLEWOOD}-statement", "title": "All-degree statement and exact odd-parity count"},
        {"id": f"{LITTLEWOOD}-mod-two", "title": "All admissible cyclotomic orders in even degree"},
        {"id": f"{LITTLEWOOD}-quadratic-obstruction", "title": "The exact degree-two obstruction"},
        {"id": f"{LITTLEWOOD}-leading-constants", "title": "Lattice proof of every displayed constant"},
        {"id": f"{LITTLEWOOD}-prime-hierarchy", "title": "The fixed least-prime-divisor hierarchy"},
        {"id": f"{LITTLEWOOD}-conditional-dominance", "title": "Conditional dominance and the predecessor conjecture"},
    ],
    "replaceReferences": False,
}

for slug, entry in [(KAC, kac_entry), (LITTLEWOOD, littlewood_entry)]:
    manifest = {
        "proofFiles": [slug + ".html"],
        "summary": entry["summary"],
        "entries": [entry],
        "sources": sources + (borst_sources if slug == LITTLEWOOD else []),
    }
    assert not any(k.startswith("galois") for k in entry)
    (OUT / (slug + ".json")).write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

print(json.dumps({
    "output_directory": str(OUT),
    "files": [KAC + ".html", KAC + ".json", LITTLEWOOD + ".html", LITTLEWOOD + ".json"],
    "existing_row_ids_only": [kac_entry["id"], littlewood_entry["id"]],
    "galois_fields": "omitted: retained unchanged",
}, indent=2))
