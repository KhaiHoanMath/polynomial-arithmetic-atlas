#!/usr/bin/env python3
"""Prepare a private, reviewable Atlas edit; this script never publishes."""
from pathlib import Path
import json
import shutil

HERE = Path(__file__).resolve().parent
REPO = HERE.parent / "atlas-factorization"
FOLDER = "2026-12-14-factorization"
DEST = REPO / "content" / "named-updates" / FOLDER
DEST.mkdir(parents=True, exist_ok=True)

notes = [
    ("atlas", "random-factor-transfer",
     "From prime root counts to rational factors",
     "A complete uniform first-moment criterion from an explicit zero-free strip, with discriminants, repeated factors and analytic provenance."),
    ("arithmetic/atlas", "kac-whole-laws",
     "Monic Kac polynomials: every fixed bounded law",
     "A complete implication for every original coefficient law, all-orders cyclotomic probabilities, uniform varying laws and a positive-moment extension."),
    ("arithmetic/atlas", "littlewood-all-degrees",
     "Littlewood polynomials in every degree",
     "A complete implication with exact parity obstructions, quadratic constants and the fixed least-prime hierarchy."),
    ("atlas", "multiplicative-whole-models",
     "Both multiplicative Rademacher models",
     "A complete implication for both original models, including repeated factors and every truncation index."),
    ("atlas", "iid-matrix-whole-laws",
     "Characteristic polynomials for every fixed iid integer law",
     "An exponential irreducibility estimate from the explicit zero-free strip, without a symmetry or mean-zero restriction."),
    ("combinatorial/atlas", "jacobi-prime-mixing",
     "Prime mixing for random tridiagonal matrices",
     "The finite-field generation and expansion estimates shared by the Anderson and Dyson models."),
    ("combinatorial/atlas", "anderson-whole-laws",
     "Anderson characteristic polynomials for every original law",
     "A complete zero-free-strip implication for all original bounded laws and the full logarithmic-tail extension."),
    ("combinatorial/atlas", "dyson-whole-laws",
     "Dyson residuals for every original hopping law",
     "Forced factors, every dimension, and a complete zero-free-strip implication for the full logarithmic-tail class."),
]
chapters = []
for directory, slug, title, description in notes:
    for suffix in [".html", ".json"]:
        shutil.copyfile(HERE / directory / (slug + suffix), DEST / (slug + suffix))
    chapters.append(dict(folder=FOLDER, manifest=slug + ".json", slug=slug,
                         dateLabel="14 December 2026", title=title,
                         description=description, numberedSections=True))
(DEST / "chapters.json").write_text(
    json.dumps({"chapters": chapters}, indent=2, ensure_ascii=False) + "\n")

registry = REPO / "scripts" / "named-polynomial-updates.mjs"
text = registry.read_text()
name = "factorization20261214"
if f"const {name}=" not in text:
    anchor = "const galoisRounds34="
    start = text.index(anchor)
    end = text.index("\n", start)
    text = (text[:end] +
            "\nconst factorization20261214=JSON.parse(await readFile(new URL("
            "'../content/named-updates/2026-12-14-factorization/chapters.json',"
            "import.meta.url),'utf8'));" + text[end:])
    text = text.replace("  ...galoisRounds34.chapters\n];",
                        "  ...galoisRounds34.chapters,\n"
                        "  ...factorization20261214.chapters\n];")
registry.write_text(text)

path = REPO / "content" / "articles" / "random.json"
articles = json.loads(path.read_text())
prefix = "../named-polynomials/notes/"
common = prefix + "random-factor-transfer.html#analytic-provenance"
opening = (
    '<p>The following are complete implications from the explicitly stated '
    'zero-free hypothesis \\(\\mathrm{ZF}_{1/32}\\). Their unconditioned '
    'interpretation uses the Cureton–Thorner v2 preprint and retains '
    '<strong>Claimed</strong> status. The '
    f'<a href="{common}">analytic provenance record</a> identifies the '
    'separately posted local repair and the limits of the review.</p>')
bodies = {
    "random-models": opening + (
        '<p>The <a href="' + prefix + 'kac-whole-laws.html">full Kac proof</a> '
        'covers every fixed nondegenerate finite integer law, conditioned on '
        'a nonzero constant coefficient, with reducibility probability '
        '\\(O_\\mu(n^{-1/2})\\). It identifies the cyclotomic obstruction to '
        'every fixed polynomial accuracy, proves a uniform varying-law '
        'version, and extends to every fixed law with a positive moment. '
        'The <a href="' + prefix + 'multiplicative-whole-models.html">'
        'multiplicative proof</a> covers both complete and squarefree-supported '
        'Rademacher models, after division by \\(X\\), with failure '
        '\\(O_\\varepsilon(N^{-1/2+\\varepsilon})\\).</p>'),
    "littlewood": opening + (
        '<p>The <a href="' + prefix + 'littlewood-all-degrees.html">'
        'complete all-degree deduction</a> gives the exact odd-degree '
        'linear-factor probability, the even-degree cyclotomic restriction, '
        'the quadratic leading term \\(4\\sqrt3/(\\pi(n+1))\\) when '
        '\\(n\\equiv2\\pmod6\\), and the hierarchy for each fixed least '
        'prime divisor of \\(n+1\\). The probability of reducibility tends '
        'to zero through the entire sequence. These are probability '
        'theorems for the original model; they do not classify each '
        'exceptional sign polynomial.</p>'),
    "random-matrices": opening + (
        '<p>The <a href="' + prefix + 'iid-matrix-whole-laws.html">'
        'full iid-matrix proof</a> gives failure \\(Ce^{-cn}\\) for every '
        'fixed nondegenerate bounded integer entry law, with no mean-zero '
        'restriction. Separate complete proofs treat '
        '<a href="' + prefix + 'anderson-whole-laws.html">Anderson</a> and '
        '<a href="' + prefix + 'dyson-whole-laws.html">Dyson</a> matrices. '
        'Both tridiagonal conclusions extend to the full logarithmic-tail '
        'class. The Dyson proof removes the forced odd-dimensional central '
        'factor and controls noninvertible hopping coefficients by a '
        'prime-dependent coupling averaged using a divisor bound. Exact '
        'Galois-group claims require additional arguments.</p>'),
}
for article in articles:
    if article["id"] not in bodies:
        continue
    section = {
        "id": "whole-family-factorization-2026",
        "title": "Complete full-scope implications and their analytic input",
        "body": bodies[article["id"]],
        "citations": [{"key": "CuretonThorner2026Dedekind",
                       "locator": "Theorem 1.1, v2",
                       "note": "External preprint input; the linked proof records its provenance and review limits."}]
    }
    article["sections"] = [
        s for s in article["sections"] if s["id"] != section["id"]
    ] + [section]
    article["checked"] = "2026-12-14"
path.write_text(json.dumps(articles, indent=2, ensure_ascii=False) + "\n")

path = REPO / "content" / "references.json"
refs = json.loads(path.read_text())
for ref in refs["references"]:
    if ref["id"] != "CuretonThorner2026Dedekind":
        continue
    ref["annotation"] = (
        "Theorem 1.1 claims the universal zero-free half-plane Re(s)>31/32. "
        "The version history dates v2 to 14 October 2026, although the "
        "landing-page header retains 12 October. Tang v3, Remark 1.3, "
        "identifies a separately posted local repair of Lemma 8.1. "
        "The Atlas review checked that repair and the final Mellin/abelian "
        "descent, but did not reconstruct the entire earlier theta/Poisson "
        "argument or independently rebuild the Lean dependency graph. "
        "Full-scope probability deductions therefore retain Claimed status; "
        "the implications from the stated zero-free strip are proved.")
    for url in [
        "https://hexagonmath.org/2611.00135v3",
        "https://github.com/tqyqiqi1509/cureton-thorner-v2-review"
    ]:
        if url not in ref["verification_urls"]:
            ref["verification_urls"].append(url)
    ref["accessed"] = "2026-12-14"
path.write_text(json.dumps(refs, indent=2, ensure_ascii=False) + "\n")

path = REPO / "content" / "family-organization.json"
organization = json.loads(path.read_text())
ownership = {
    "random-polynomials": ["kac-whole-laws", "multiplicative-whole-models"],
    "littlewood": ["littlewood-all-degrees"],
    "random-matrices": ["iid-matrix-whole-laws", "anderson-whole-laws",
                        "dyson-whole-laws"],
}
for family in organization["families"]:
    if family["id"] not in ownership:
        continue
    for slug in ownership[family["id"]]:
        if slug not in family.setdefault("primary", []):
            family["primary"].append(slug)
    if "random-prime-average-method" not in family.setdefault("shared", []):
        family["shared"].append("random-prime-average-method")
if not any(f["id"] == "random-prime-average-method"
           for f in organization["families"]):
    organization["families"].append({
        "id": "random-prime-average-method",
        "title": "Prime averages and random polynomial factors",
        "group": "methods",
        "kind": "method",
        "primary": ["random-factor-transfer", "jacobi-prime-mixing"],
        "sections": [],
        "introHtml": (
            "<p>A uniform weighted prime-ideal estimate follows from the "
            "explicit zero-free strip. Its factor-count criterion handles "
            "squarefree parts and repeated factors; the tridiagonal mixing "
            "argument supplies the separate finite-field input. The "
            "analytic-provenance section retains the external preprint "
            "qualification. Each polynomial ensemble has its own statement "
            "and application proof.</p>")
    })
path.write_text(json.dumps(organization, indent=2, ensure_ascii=False) + "\n")

review = REPO / "literature" / "reviews"
review.mkdir(exist_ok=True)
shutil.copyfile(HERE / "catalogue" / "whole-scope-audit-56.json",
                review / "2026-12-14-factorization-whole-scopes.json")
for review_name in ["ct-lemma8-review.md", "ct-quantitative-descent-review.md"]:
    shutil.copyfile(HERE / "catalogue" / review_name, review / review_name)
(review / "2026-12-14-factorization-whole-scopes.md").write_text(
    "# Full-scope factorization audit, 14 December 2026\n\n"
    "Baseline: a56765ba3ac82ad14179f15a36c8af72f97e5ebf; "
    "839 original records, 56 with Factors: Partial.\n\n"
    "Six original probability models have complete deductions from the "
    "explicit universal zero-free strip ZF_1/32. Their proposed original "
    "unconditioned catalogue status is Claimed, not Proved, because the "
    "external zero-free theorem remains a preprint with a separate local "
    "repair and the review does not claim a complete independent replay. "
    "The implications themselves include the full original laws and the "
    "entire degree sequence. They do not classify each random sample.\n\n"
    "The other fifty original rows retain Partial. No strict subfamily, "
    "generic-parameter theorem, root-simplicity theorem, or finite computation "
    "is counted as a completion of an original numerical scope. The JSON "
    "records the remaining question and every original scope.\n\n"
    "All Galois statements and statuses are preserved. No highlight is added: "
    "the new probability deductions do not establish an exact Galois action.\n\n"
    "Eight separate notes contain the common transfer and provenance, "
    "the scalar laws, the Littlewood refinements, both multiplicative models, "
    "full iid matrices, shared tridiagonal mixing, Anderson, and Dyson. "
    "The last two cover the full logarithmic-tail class; Dyson uses "
    "prime-dependent replacement and an averaged divisor bound.\n\n"
    "The source report, audit and private patch are review artifacts. "
    "This preparation script does not publish or push changes.\n")
print(json.dumps({"prepared_chapters": len(chapters), "folder": str(DEST)}))
