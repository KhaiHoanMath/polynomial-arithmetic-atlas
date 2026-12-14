#!/usr/bin/env python3
"""Render the three common-transfer Atlas fragments in research scratch only."""
from __future__ import annotations
import html
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
OUT = HERE / "atlas"
OUT.mkdir(exist_ok=True)
SOURCE = (HERE / "common_transfer.tex").read_text()
PROVENANCE = (HERE / "provenance_and_boundaries.tex").read_text().split(
    r"\section{Boundaries of the whole-family audit}", 1)[0]
COMMON = "random-factor-transfer"
MULT = "multiplicative-whole-models"
IID = "iid-matrix-whole-laws"
split_mult = r"\section{The full multiplicative Rademacher models}"
split_iid = r"\section{Characteristic polynomials of full iid integer matrices}"
common_tex, remainder = SOURCE.split(split_mult, 1)
mult_tex, iid_tex = (split_mult + remainder).split(split_iid, 1)
iid_tex = split_iid + iid_tex
common_tex += "\n\n" + PROVENANCE

CT = "https://hexagonmath.org/pdf/2610.00200v2"
HT = "https://hexagonmath.org/pdf/2611.00927v1"
TANG = "https://hexagonmath.org/pdf/2611.00135v3"
VX = "https://arxiv.org/pdf/2511.04240v2"
VX_DOI = "https://doi.org/10.1093/imrn/rnag178"
EBERHARD = "https://arxiv.org/pdf/2008.01223v2"
EBERHARD_DOI = "https://doi.org/10.1007/s00493-020-4657-0"
KP = "https://www.numdam.org/article/PMIHES_1984__59__35_0.pdf"
UPSTREAM = "https://github.com/AxiomMath/DedekindZetaZeroFree"
SHA = "15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4"
REPAIR = ("https://github.com/tqyqiqi1509/cureton-thorner-v2-review/blob/main/"
          "DedekindZeta-v2-local-revised.tex")
REPAIR_PROVENANCE = ("https://github.com/tqyqiqi1509/cureton-thorner-v2-review/blob/main/"
                     "DedekindZeta-v2-local-revised.provenance.json")
CITES = {
    "CT2026": ("Cureton--Thorner v2", CT),
    "HT2026": ("Hu--Tang", HT),
    "Tang2026": ("Tang v3", TANG),
    "KP1984": ("Kazhdan--Patterson", KP),
    "VX2026": ("Varj\\'u--Xu", VX),
    "Eberhard2022": ("Eberhard", EBERHARD),
}
REFS = {
    "sec:transfer": (COMMON, "random-factor-transfer-theorem", "the common transfer"),
    "sec:provenance": (COMMON, "analytic-provenance", "analytic provenance"),
    "sec:multiplicative": (MULT, "multiplicative-whole-models-theorem", "the multiplicative models"),
    "sec:iid-matrix": (IID, "iid-matrix-whole-laws-theorem", "the iid matrix model"),
    "lem:factor-count": (COMMON, "transfer-factor-count", "T1"),
    "lem:repeated": (COMMON, "transfer-repeated-factors", "T2"),
    "thm:criterion": (COMMON, "transfer-criterion", "T3"),
    "thm:multiplicative": (MULT, "multiplicative-probability-theorem", "M1"),
    "thm:iid-matrix": (IID, "iid-matrix-probability-theorem", "I1"),
}
THM_NAMES = {
    "lem:factor-count": "Lemma T1 (uniform factor count).",
    "lem:repeated": "Lemma T2 (repeated factors).",
    "thm:criterion": "Theorem T3 (first-moment irreducibility criterion).",
    "thm:multiplicative": "Theorem M1 (both complete multiplicative models).",
    "thm:iid-matrix": "Theorem I1 (every fixed finite integer entry law).",
}

sources_common = [
    {
        "url": CT,
        "label": "Dean Cureton and Jesse Thorner, A quasi-Riemann hypothesis for Dedekind zeta functions, Hexagon 2610.00200v2",
        "scope": "External zero-free preprint, Theorem 1.1. Version history dates v2 to 14 October 2026, while the landing header retains 12 October. The full-scope unconditional deductions retain Claimed status because this external input was not completely reconstructed here."
    },
    {
        "url": HT,
        "label": "T. Hu and Q. Tang, Unconditional irreducibility of characteristic polynomials of symmetric Rademacher matrices, Hexagon 2611.00927v1",
        "scope": "Lemma 3.2 states the same uniform smoothed prime-ideal estimate. The common chapter proves it independently from ZF_delta using the classical completed-zeta Hadamard product, Mellin inversion and an explicit prime-power bound. No additional analytic assumption or ensemble-specific theorem is imported from this preprint."
    },
    {
        "url": TANG,
        "label": "Qiyue Tang, Deterministic polynomial-time factorization over finite fields, Hexagon 2611.00135v3",
        "scope": "Remark 1.3 identifies the written-proof issue and links the separate Cureton–Thorner revision. The remark was checked in version 3; the polynomial-factorization theorem of Tang's paper is not used in the present irreducibility arguments."
    },
    {
        "url": REPAIR,
        "label": "Separate revised source repairing Cureton–Thorner Lemma 8.1",
        "scope": "Replaces the residual-norm paragraph by an invariant-form comparison. The targeted repair and the final Mellin/abelian descent were reviewed; the entire preceding theta-function and Poisson argument was not independently reconstructed. This is not an upstream Lean revision."
    },
    {
        "url": REPAIR_PROVENANCE,
        "label": "Exact provenance of the separate Lemma 8.1 repair",
        "scope": "Records the official and revised source hashes and the specific lines replaced. Its stated provenance is kept distinct from that of the original authors' formal development."
    },
    {
        "url": KP,
        "label": "D. A. Kazhdan and S. J. Patterson, Metaplectic forms, Publications Mathématiques de l'IHÉS 59 (1984), 35–142",
        "scope": "Pages 104, 114 and 118: the classical local irreducibility, residual realization and invariant-form inputs used in the targeted Lemma 8.1 repair review."
    },
    {
        "url": UPSTREAM + "/tree/" + SHA,
        "label": "AxiomMath DedekindZetaZeroFree repository at the inspected commit",
        "scope": "Commit 15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4. The target declaration and a successful upstream compilation job were observed. No independent rebuild or complete local axiom replay is claimed, and these polynomial deductions have not been formalized in Lean."
    },
]
sources_vx = [
    {
        "url": VX_DOI,
        "label": "P. P. Varjú and M. W. Xu, A random polynomial with multiplicative coefficients is almost surely irreducible, IMRN 2026, no. 16, rnag178",
        "scope": "Published main theorem gives the two multiplicative-model probability bounds under Dedekind RH. The present deduction preserves both models and replaces the analytic input by the fixed zero-free strip."
    },
    {
        "url": VX,
        "label": "Varjú–Xu, author version arXiv:2511.04240v2",
        "scope": "Unconditional Proposition 4.1: one-prime root and double-root expectations for each fixed mixing parameter ell, permitting the explicit prime scale d^256 used here."
    },
]
sources_iid = [
    {
        "url": EBERHARD_DOI,
        "label": "Sean Eberhard, The characteristic polynomial of a random matrix, Combinatorica 42 (2022), 491–527",
        "scope": "Published predecessor for every fixed nondegenerate finite integer entry law. Theorem 1.3 retains ERH; the unconditional finite-field and simple-eigenvalue inputs are used separately here."
    },
    {
        "url": EBERHARD,
        "label": "Eberhard, author version arXiv:2008.01223v2 (13 August 2021)",
        "scope": "Theorem 1.4 is uniform over translated balanced entry laws. Proposition 3.6 excludes a proper-power characteristic polynomial with exponentially high probability, for both zero-mean and nonzero-mean fixed laws."
    },
]

common_tex = common_tex.replace(
    r"\subsection{The analytic estimate and its uniformity}",
    r"\subsection{The analytic estimate and its uniformity}"
    + r"\label{random-factor-transfer-analytic-estimate}"
    + "\n\nAssume $\\mathrm{ZF}_\\delta$ in this analytic estimate.\n")
common_tex = common_tex.replace(
    r"\subsection{The squarefree discriminant comparison}",
    r"\subsection{The squarefree discriminant comparison}"
    + r"\label{random-factor-transfer-discriminant}")
common_tex = common_tex.replace(
    r"\begin{theorem}[First-moment irreducibility criterion]",
    r"\subsection{The first-moment irreducibility criterion}"
    + r"\label{random-factor-transfer-criterion}" + "\n\n"
    + r"\begin{theorem}[First-moment irreducibility criterion]")
common_tex = common_tex.replace(r"\tag{ZF$_\delta$}", "")
common_tex = common_tex.replace(
    r"Section~\ref{sec:provenance}",
    r"\href{#analytic-provenance}{the analytic-provenance section}")
for slug, varname in [(MULT, "mult_tex"), (IID, "iid_tex")]:
    tex = globals()[varname]
    tex = tex.replace(r"\begin{theorem}",
                      r"\subsection{Complete statement}\label{" + slug + "-statement}"
                      + "\n\n" + r"\begin{theorem}", 1)
    tex = tex.replace(r"\begin{proof}",
                      r"\subsection{Complete proof}\label{" + slug + "-proof}"
                      + "\n\n" + r"\begin{proof}", 1)
    globals()[varname] = tex
if "$N=1$" not in mult_tex:
    mult_tex += ("\n\nFor $N=1$, the exact factorization is $P_1(X)=X$ "
                 "and $R_1=1$; the residual probability statement therefore "
                 "begins at $N=2$.\n")

PAGES = {COMMON: common_tex, MULT: mult_tex, IID: iid_tex}
env_re = re.compile(r"\\begin\{(equation|align)\}(.*?)\\end\{\1\}", re.S)
for slug, tex in PAGES.items():
    number = 0
    prefix = {COMMON: "T", MULT: "M", IID: "I"}[slug]
    for match in env_re.finditer(tex):
        for label in re.findall(r"\\label\{([^}]+)\}", match.group(2)):
            number += 1
            REFS[label] = (slug, f"{slug}-eq-{number}", f"{prefix}{number}")


def transform(tex: str, slug: str) -> str:
    def equation(match: re.Match[str]) -> str:
        env, body = match.groups()
        labels = re.findall(r"\\label\{([^}]+)\}", body)
        anchors = "".join(r"\hypertarget{" + REFS[x][1] + "}{}" for x in labels)
        if env == "align" and len(labels) > 1:
            raise AssertionError("Split multiple tagged alignment rows before conversion")
        for label in labels:
            body = body.replace(r"\label{" + label + "}", r"\tag{" + REFS[label][2] + "}")
        return anchors + r"\begin{" + env + "*}" + body + r"\end{" + env + "*}"

    tex = env_re.sub(equation, tex)

    def theorem(match: re.Match[str]) -> str:
        env, label, body = match.groups()
        return (r"\hypertarget{" + REFS[label][1] + "}{}"
                + r"\textbf{" + THM_NAMES[label] + "}\n\n" + body + "\n")

    tex = re.sub(
        r"\\begin\{(lemma|theorem)\}(?:\[[^]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}",
        theorem, tex, flags=re.S)

    def reference(match: re.Match[str]) -> str:
        kind, label = match.groups()
        target_slug, target, title = REFS[label]
        href = ("" if target_slug == slug else target_slug + ".html") + "#" + target
        display = "(" + title + ")" if kind == "eqref" else title
        return r"\href{" + href + "}{" + display + "}"

    tex = re.sub(r"\\(eqref|ref)\{([^}]+)\}", reference, tex)
    for label, (_, target, _) in REFS.items():
        tex = tex.replace(r"\label{" + label + "}", r"\label{" + target + "}")

    def citation(match: re.Match[str]) -> str:
        detail, key = match.groups()
        name, url = CITES[key]
        display = name + (", " + detail if detail else "")
        return r"\href{" + url + "}{" + display + "}"

    tex = re.sub(r"\\cite(?:\[([^]]+)\])?\{([^}]+)\}", citation, tex)
    result = subprocess.run(
        ["pandoc", "--from=latex", "--to=html5", "--mathjax", "--wrap=none"],
        input=tex, text=True, capture_output=True, check=True)
    if result.stderr.strip():
        raise RuntimeError(result.stderr)
    body = re.sub(r"<(/?)h1\b", r"<\1h2", result.stdout)
    # The Atlas renders the delimiters itself and rejects Pandoc math wrappers.
    # Unwrap only a span containing exactly its matching mathematical expression.
    body = re.sub(r'<span\s+class="math inline">\s*(\\\([^<]*?\\\))\s*</span>',
                  r'\1', body)
    body = re.sub(r'<span\s+class="math display">\s*(\\\[[^<]*?\\\])\s*</span>',
                  r'\1', body)
    if re.search(r'<span\b[^>]*class="math (?:inline|display)"', body):
        raise AssertionError("Unexpected Pandoc math wrapper content")
    if 'data-cites=' in body or 'data-reference=' in body:
        raise AssertionError("Unresolved reference or citation")
    return body


def sources_html(slug: str, items: list[dict[str, str]]) -> str:
    out = [f'<h2 id="{slug}-sources">Primary sources and exact scope</h2>', '<ol>']
    for s in items:
        out.append('<li><a href="' + html.escape(s['url'], quote=True) + '">'
                   + html.escape(s['label']) + '</a>. ' + html.escape(s['scope']) + '</li>')
    return "\n".join(out + ['</ol>']) + "\n"


notice = r'''<div class="named-proof-provenance"><p><strong>Mathematical status.</strong>
The implication from the displayed uniform zero-free hypothesis is proved
completely below. In the applications, \((\mathrm{ZF}_{1/32})\) means
\(\zeta_K(s)\ne0\) for every number field \(K\),
\(\operatorname{Re}s&gt;31/32\), and \(s\ne1\).
The proposed unconditional conclusion depends on the external
Cureton–Thorner v2 preprint and the separate Tang repair of Lemma 8.1.
The catalogue records <strong>Claimed</strong>, <strong>Source checked</strong>,
and <strong>Proposed theorem</strong>. The targeted repair and final descent
were checked, but the entire theta/Poisson argument and Lean dependency graph
were not independently rebuilt. See the
<a href="random-factor-transfer.html#analytic-provenance">analytic provenance and precise verification limits</a>.</p></div>
'''
navigation = r'''<p class="named-proof-overview">Whole-family probability deductions · 14 December 2026 ·
<a href="random-factor-transfer.html">Common transfer</a> ·
<a href="multiplicative-whole-models.html">Multiplicative signs</a> ·
<a href="iid-matrix-whole-laws.html">Full iid matrices</a> ·
<a href="kac-whole-laws.html">Kac laws</a> ·
<a href="littlewood-all-degrees.html">Littlewood degrees</a>.</p>
'''
source_sets = {COMMON: sources_common, MULT: sources_common + sources_vx,
               IID: sources_common + sources_iid}
for slug, tex in PAGES.items():
    dependency = ('' if slug == COMMON else
                  '<p>The root-count notation and uniform error function used below are defined in the '
                  '<a href="random-factor-transfer.html#random-factor-transfer-discriminant">squarefree discriminant comparison</a>. '
                  'The deduction uses the <a href="random-factor-transfer.html#transfer-criterion">complete first-moment criterion</a>.</p>\n')
    body = navigation + notice + dependency + transform(tex, slug) + sources_html(slug, source_sets[slug])
    (OUT / (slug + ".html")).write_text(body)

shared_review = (
    "The implication from ZF_1/32 was checked with explicit uniformity in "
    "degree, discriminant, root height and prime scale. The targeted separate "
    "Lemma 8.1 repair and final analytic descent were reviewed. Neither the "
    "entire theta/Poisson argument nor a full local Lean dependency replay "
    "was independently reconstructed. The upstream target declaration and "
    "successful CI at the recorded commit were observed only. The external "
    "input therefore retains Claimed provenance for the unconditional conclusion.")
mult_entry = {
    "id": "random-multiplicative-rademacher-polynomials",
    "title": "Both complete multiplicative Rademacher models",
    "irreducibilityStatus": "Claimed",
    "irreducibility": (
        r"From \((\mathrm{ZF}_{1/32})\), for both completely multiplicative "
        r"fair signs and the squarefree-supported version, \(P_N/X\) is "
        r"irreducible with probability at least "
        r"\(1-C_\varepsilon N^{-1/2+\varepsilon}\) for every fixed "
        r"\(\varepsilon>0\) and all \(N\ge2\). Thus the complete factorization "
        r"on that event is \(X\) times one irreducible factor. The full-scope "
        "unconditional conclusion uses the external CT v2 preprint and the "
        "separate Lemma 8.1 repair; the displayed implication is proved."),
    "note": (
        r"The forced factor \(X\) has multiplicity exactly one because "
        r"\((P_N/X)(0)=1\). The proof permits the smaller actual degree in "
        r"the squarefree-supported model. At \(N=1\), \(P_1=X\) and "
        r"the residual is the unit \(1\). The prime scale \((N-1)^{256}\) "
        "is compatible with the unconditional local estimate, and the "
        "double-root argument excludes proper powers and other repeated factors. "
        "The existing Galois column is unchanged."),
    "attribution": (
        "Varjú–Xu supplies the published theorem under Dedekind RH and the "
        "unconditional finite-field Proposition 4.1. Hu–Tang states the same "
        "uniform smoothed prime-ideal estimate, which is independently proved "
        "here from the zero-free hypothesis and classical zeta theory. The present proof replaces "
        "the RH prime-average step by the fixed-strip transfer with the "
        "explicit d^256 scale and repeated-factor bound. Cureton–Thorner and "
        "the separate Tang repair retain their external provenance. No "
        "historical-priority claim is made."),
    "review": shared_review + (
        " Both multiplicative models, the free fixed mixing parameter, "
        "actual degree, leading-sign normalization, and forced-factor "
        "multiplicity were independently checked."),
    "reviewStatus": "Source checked",
    "contributionStatus": "Proposed theorem",
    "summary": "The full original two-model factorization probability follows from the stated fixed zero-free strip, with its original exponent and every positive index accounted for.",
    "sections": [
        {"id": "multiplicative-whole-models-statement", "title": "Both models and every positive index"},
        {"id": "multiplicative-whole-models-proof", "title": "Complete prime-scale and repeated-factor proof"},
    ],
    "replaceReferences": False,
}
iid_entry = {
    "id": "babaivuwood-random-matrix-characteristic-polynomials",
    "title": "Full iid matrix characteristic polynomials for every fixed law",
    "irreducibilityStatus": "Claimed",
    "irreducibility": (
        r"From \((\mathrm{ZF}_{1/32})\), for every fixed nondegenerate "
        r"finitely supported integer entry law \(\mu\), "
        r"\(\Pr(\det(XI-M_n)\text{ reducible})\le C_\mu e^{-c_\mu n}\) "
        r"for every \(n\ge1\). No symmetry or mean-zero assumption is added. "
        "The full-scope unconditional conclusion uses the external CT v2 "
        "preprint and separate Lemma 8.1 repair; the implication is proved."),
    "note": (
        "The proof applies Eberhard's local rank estimate after arbitrary "
        "diagonal translations and averages at exponentially large primes. "
        "The squarefree discriminant controls the number of distinct rational "
        "factors, and the existence of a simple eigenvalue excludes proper "
        "powers. Both zero and nonzero fixed means are covered, with constants "
        "allowed to depend on the law. Dimension one is irreducible directly. "
        "The existing Galois assertions and their separate hypotheses are unchanged."),
    "attribution": (
        "Eberhard supplies the published ERH theorem and the unconditional "
        "Theorem 1.4 and Proposition 3.6. Hu–Tang states the same uniform prime-ideal "
        "estimate, which is independently derived here from the stated zero-free "
        "hypothesis. The present proof combines the published inputs through the fixed-strip "
        "first-moment criterion while retaining the exponential error scale "
        "and every original fixed law. Cureton–Thorner and the separate Tang "
        "repair retain their external provenance. No historical-priority claim "
        "is made."),
    "review": shared_review + (
        " Eberhard's translated-law uniformity and the zero-mean/nonzero-mean "
        "cases of Proposition 3.6 were checked directly; the mean-dependent "
        "constant imposes no restriction on a fixed law."),
    "reviewStatus": "Source checked",
    "contributionStatus": "Proposed theorem",
    "summary": "Every fixed nondegenerate finite integer entry law retains the exponential irreducibility bound from the stated fixed zero-free strip, without an extra mean or symmetry condition.",
    "sections": [
        {"id": "iid-matrix-whole-laws-statement", "title": "Every fixed law and all dimensions"},
        {"id": "iid-matrix-whole-laws-proof", "title": "Complete first-moment and proper-power proof"},
    ],
    "replaceReferences": False,
}
manifests = {
    COMMON: {
        "proofFiles": [COMMON + ".html"],
        "summary": "A complete uniform transfer from a fixed Dedekind zero-free strip to rational factor counts, including repeated factors and precise external analytic provenance.",
        "entries": [],
        "sources": source_sets[COMMON],
    },
    MULT: {
        "proofFiles": [MULT + ".html"],
        "summary": mult_entry["summary"],
        "entries": [mult_entry],
        "sources": source_sets[MULT],
    },
    IID: {
        "proofFiles": [IID + ".html"],
        "summary": iid_entry["summary"],
        "entries": [iid_entry],
        "sources": source_sets[IID],
    },
}
for slug, manifest in manifests.items():
    for entry in manifest["entries"]:
        assert not any(k.startswith("galois") for k in entry)
    (OUT / (slug + ".json")).write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"output_directory": str(OUT),
                  "pages": list(manifests),
                  "common_entries": 0,
                  "existing_row_ids": [mult_entry["id"], iid_entry["id"]],
                  "galois_fields": "omitted: retained unchanged"}, indent=2))
