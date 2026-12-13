"""Render the reviewed Galois III component proofs into separate family notes.

The original input proofs and their hashes remain unchanged.  Pandoc is needed
only to repeat this editorial preparation, not for the normal website build.
"""
from pathlib import Path
import argparse
import hashlib
import html
import json
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
DEST = ROOT / "content/named-updates/2026-12-13-galois-iii"
DEST.mkdir(parents=True, exist_ok=True)
EDITED = HERE / "edited-proofs"
EDITED.mkdir(exist_ok=True)

parser = argparse.ArgumentParser(description=__doc__)
modes = parser.add_mutually_exclusive_group()
modes.add_argument("--check", action="store_true",
                   help="regenerate in memory and compare every output; requires Pandoc")
modes.add_argument("--check-integrity", action="store_true",
                   help="check the reviewed input/output snapshot without requiring Pandoc")
args = parser.parse_args()
SNAPSHOT = HERE / "prepared-manifest.json"

if args.check_integrity:
    snapshot = json.loads(SNAPSHOT.read_text())
    for kind in ("inputs", "outputs"):
        for name, expected in snapshot[kind].items():
            actual = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
            if actual != expected:
                raise SystemExit(f"Prepared-source integrity mismatch: {name}")
    print(f"Verified {len(snapshot['inputs'])} preparation inputs and "
          f"{len(snapshot['outputs'])} reviewed outputs.")
    raise SystemExit(0)

outputs = {}

def emit(path, content):
    data = content.encode("utf-8")
    name = path.relative_to(ROOT).as_posix()
    outputs[name] = hashlib.sha256(data).hexdigest()
    if args.check:
        if not path.is_file() or path.read_bytes() != data:
            raise SystemExit(f"Generated proof differs: {name}; rerun prepare_chapters.py")
    else:
        path.write_bytes(data)

CHAPTERS = [
 ("uniform_tutte_complete.md", "tutte-uniform-all-ranks", "Uniform-matroid Tutte polynomials in every rank and size",
  "A separate exposition of the retained all-size theorem, with the differential identities used for coordinate powers.", "tutte"),
 ("uniform_tutte_coordinate_powers.md", "tutte-uniform-coordinate-powers", "Uniform-matroid Tutte polynomials under both coordinate powers",
  "Every independent coordinate power, its radical kernel, exact constants and the complete rank-one binomial boundary.", "tutte"),
 ("thick_edge_cycles_odd_thickness.md", "tutte-odd-thick-cycles", "Tutte polynomials of every odd-thickness cycle",
  "An alternative odd-thickness proof supporting the stronger retained theorem for all positive thicknesses and uniform parallel extensions.", "tutte"),
 ("multinacci_supporting_proof.md", "multinacci-ramification-proof", "Multinacci groups: a ramification proof in every degree",
  "A supporting consolidation of the retained multinacci theorem, using exact dyadic valuation and field discriminants.", "multinacci"),
 ("yamamura_three_prime_powers.md", "yamamura-cofactor-three-prime-powers", "Logarithmic Taylor polynomials of degree three times a prime power",
  "The full symmetric group in every degree 3 p^e, with p different from 3, including the exceptional residue prime 11.", "yamamura"),
 ("perron_coefficients_3_4_5.md", "perron-coefficients-three-four-five", "Perron coefficients three, four and five in every degree",
  "A consolidation of the complete fixed-coefficient results, including the exact cyclic cubic and dihedral quartic exceptions.", "perron"),
 ("perron_low_discriminant_input.md", "perron-small-discriminant-fields", "Small discriminant fields used in the Perron proofs",
  "The exact unconditional field bounds and complete low-degree tables needed by the fixed-coefficient arguments.", "method"),
 ("perron_coefficient_eight.md", "perron-coefficient-eight", "Perron coefficient eight in every degree",
  "Every degree and both coefficient signs give the full symmetric group, with a finite coefficient obstruction and complete finite bridge.", "perron"),
 ("quadratic_obstruction_all_coprime.md", "coprime-trinomial-quadratic-obstructions", "Quadratic obstructions for coprime trinomials",
  "Exclusion of the real quadratic obstruction at coefficients four and five, retaining the explicit irreducibility hypothesis.", "method"),
 ("Carlitz_III_mixed_monomial_groups.md", "carlitz-three-mixed-monomials", "Carlitz index three under every mixed monomial substitution",
  "All full-rank integer exponent matrices, every radical kernel, the tetrahedral exceptions and exact arithmetic constants.", "carlitz"),
 ("Carlitz_IV_mixed_monomial_groups.md", "carlitz-four-mixed-monomials", "Carlitz index four under every mixed monomial substitution",
  "The complete residual and companion actions, geometric components, irreducible factors and exact constant-field intersections.", "carlitz"),
 ("odd_prime_norm_kummer.md", "odd-prime-norm-radical-actions", "Radical powers of odd-degree prime-norm polynomials",
  "An exact root action with both quadratic conductors, a proved local replacement, and a counterexample when the local hypothesis is dropped.", "method"),
 ("prime_leading_b2_complete.md", "prime-leading-shape-two-groups", "Seven prime-leading families under every power",
  "An explicit alternating-or-symmetric seed test and complete radical actions for seven fixed primes and every degree.", "stern"),
 ("stern_offset11_complete.md", "stern-offset-eleven-groups", "Ordinary Stern polynomials at offset eleven",
  "The unbounded offset-eleven sequence, every positive power, the fixed zero, cyclotomic companions and the linear boundary.", "stern"),
 ("winding_five_even_partners.md", "jones-winding-five-all-partners", "Jones polynomials at winding five: completing every partner",
  "The even-partner theorem completes winding five, with an exact discriminant test and the retained signed action for odd partners.", "jones"),
]

REPLACEMENTS = {
 "uniform_tutte_complete.md": [
  ("The argument below was developed independently during this continuation. It proves", "The proof also establishes"),
  ("No claim of historical priority is made for the proof below.\n", ""),
  ("The proof below removes that restriction and proves the geometric group.",
   "The all-size arithmetic and geometric conclusion is already recorded in the Atlas "
   "from Jacob Noel, Theorem 1.2 of the versioned Zenodo preprint "
   "[Full symmetric Tutte monodromy](https://doi.org/10.5281/zenodo.22857279). "
   "This chapter is a separate family exposition and supplies the differential identities "
   "used in the coordinate-power extension; the seed conclusion is not counted again as a new result."),
 ],
 "thick_edge_cycles_odd_thickness.md": [
  ("## Source and exact extension", "## Earlier results and proof dependency"),
  ("the companion multinacci consolidation note", "[the multinacci consolidation note](multinacci-ramification-proof.html#multinacci-ramification-proof-theorem)"),
  ("the companion multinacci note consolidates", "[the multinacci note](multinacci-ramification-proof.html) consolidates"),
  ("No automatic constant-field extension claim is used, and no unrestricted even-thickness conclusion is asserted.",
   "No automatic constant-field extension claim is used. The Atlas already has a "
   "stronger theorem for every positive thickness and every uniform parallel extension, "
   "proved from normalized geometric sums. The odd-thickness argument above is a "
   "supporting alternative and does not restrict that retained result."),
 ],
 "Carlitz_III_mixed_monomial_groups.md": [
  (r"\((P1)(1)\)", r"\((3)(1)\)"),
  ("roots. at either", "roots. At either"),
  ("valuations. at either", "valuations. At either"),
  ("\\(1,-1\\). at a", "\\(1,-1\\). At a"),
  ("valuation, so \\(v_2(\\psi(u))<0\\). at a", "valuation, so \\(v_2(\\psi(u))<0\\). At a"),
  ("three. coprimality", "three. Coprimality"),
  ("\\(-1\\). at zero", "\\(-1\\). At zero"),
 ],
 "Carlitz_IV_mixed_monomial_groups.md": [
  (r"q^aT^{-C}", r"q^AT^{-C}"),
  (r"with \(ja+kc=1\) express \(X\)", r"with \(jA+kC=1\) express \(Y\)"),
  ("between \\(X\\) and \\(u\\) over", "between \\(Y=X^g\\) and \\(u\\) over"),
  ("\\(u\\) is rational in \\(X,Q\\)", "\\(u\\) is rational in \\(Y,Q\\)"),
 ],
 "odd_prime_norm_kummer.md": [
  (r"with \((-b)^\ell=a^r\)", r"with \(\bigl((-1)^r b\bigr)^\ell=a^r\)"),
  ("because the companion note\ndetermines every seed group there", "because [the offset-eleven theorem](stern-offset-eleven-groups.html#stern-offset-eleven-groups-theorem) determines every seed group there"),
 ],
 "perron_low_discriminant_input.md": [
  (" The blocked LMFDB search query is\nnot claimed to have succeeded.", ""),
 ],
 "perron_coefficient_eight.md": [
  ("Section 4 of the Perron note", "[Section 4 of the fixed-coefficient Perron note](perron-coefficients-three-four-five.html#positive-constants)"),
 ],
 "quadratic_obstruction_all_coprime.md": [
  ("Sections 5.1–5.2 of\n*perron_coefficients_3_4_5.md*", "[Sections 5.1–5.2 of the fixed-coefficient Perron note](perron-coefficients-three-four-five.html#negative-constants-a-quadratic-coefficient-argument)"),
  ("That proof uses only (1)", "That proof uses only identity (1) of this note"),
  ("The local estimate in the Perron note", "The [local estimate in the fixed-coefficient Perron note](perron-coefficients-three-four-five.html#local-bounds-and-the-block-quotient)"),
  ("the independently sourced low-field lemma", "the [independently sourced small-field lemma](perron-small-discriminant-fields.html#perron-small-discriminant-fields-theorem)"),
  ("positive-constant exclusions in the Perron note", "[positive-constant exclusions in the fixed-coefficient Perron note](perron-coefficients-three-four-five.html#positive-constants)"),
 ],
 "prime_leading_b2_complete.md": [
  ("The companion note *All radical powers of odd-degree prime-norm\npolynomials* proves the full action (4) from either a good prime-norm\nprime or the two-unramified-primes criterion in its Section 7.",
   "The [prime-norm radical theorem](odd-prime-norm-radical-actions.html#odd-prime-norm-radical-actions-theorem) gives formula (4) of this note from either a good prime-norm prime or its [two-unramified-primes criterion](odd-prime-norm-radical-actions.html#a-local-replacement-for-the-good-prime-hypothesis)."),
 ],
 "uniform_tutte_coordinate_powers.md": [
  ("The cyclic-descent step needed here is proved in Section 4.", "The cyclic-descent step needed here is proved in [Section 4 of this note](#corank-one-all-relations-are-exactly-the-norm-relations)."),
  (r"The groups and constants are still exactly (T.2)--(T.3), now with geometric order \(u/d\).",
   r"Consequently this boundary polynomial is geometrically irreducible exactly when \(d=1\), and arithmetically irreducible exactly when \(d\) is a power of two, including \(d=1\). The groups and constants are still exactly (T.2)--(T.3), now with geometric order \(u/d\)."),
 ],
 "winding_five_even_partners.md": [
  ("Combined with the existing odd-partner theorem for", "Combined with the [retained odd-partner theorem](jones-winding-five.html#section-1) for"),
  ("`literature/manuscripts/2026-12-12-galois-ii/Jones_five.tex`.", "`literature/manuscripts/2026-12-12-galois-ii/Jones_five.tex`; see the [complete public odd-partner proof](jones-winding-five.html#section-1)."),
 ],
}

RELATED = {
 "tutte-uniform-all-ranks": [("tutte-uniform-coordinate-powers", "All independent coordinate powers")],
 "tutte-uniform-coordinate-powers": [("tutte-uniform-all-ranks", "The all-rank seed and its simple branch points")],
 "tutte-odd-thick-cycles": [("multinacci-ramification-proof", "The multinacci specialization")],
 "perron-coefficients-three-four-five": [("perron-small-discriminant-fields", "The exact small-field input"), ("perron-coefficient-eight", "The coefficient-eight extension")],
 "perron-small-discriminant-fields": [("perron-coefficients-three-four-five", "Fixed coefficients three, four and five")],
 "perron-coefficient-eight": [("perron-coefficients-three-four-five", "The earlier fixed-coefficient consolidation"), ("coprime-trinomial-quadratic-obstructions", "The general quadratic-obstruction argument")],
 "coprime-trinomial-quadratic-obstructions": [("perron-coefficients-three-four-five", "Its complete fixed-coefficient application")],
 "carlitz-three-mixed-monomials": [("carlitz-four-mixed-monomials", "Index four and its additional quadratic relation")],
 "carlitz-four-mixed-monomials": [("carlitz-three-mixed-monomials", "Index three under every mixed monomial map")],
 "odd-prime-norm-radical-actions": [("prime-leading-shape-two-groups", "The seven unbounded prime-leading applications"), ("stern-offset-eleven-groups", "The offset-eleven Stern application")],
 "prime-leading-shape-two-groups": [("odd-prime-norm-radical-actions", "The exact radical-action theorem"), ("stern-offset-eleven-groups", "The complete ordinary Stern specialization")],
 "stern-offset-eleven-groups": [("prime-leading-shape-two-groups", "The parent prime-leading theorem"), ("odd-prime-norm-radical-actions", "Its radical and conductor calculation")],
 "jones-winding-five-all-partners": [("jones-winding-five", "The retained odd-partner theorem")],
}

def clean_source(filename, source):
    source = re.sub(r"^# [^\n]+\n", "", source, count=1).lstrip()
    source = source.replace("Research proof, 13 December 2026. ", "")
    source = source.replace("Research continuation, 13 December 2026 (Asia/Shanghai).\n\n", "")
    source = source.replace("**Research note, 13 December 2026.** ", "")
    for old, new in REPLACEMENTS.get(filename, []):
        if old not in source:
            raise ValueError(f"Missing correction in {filename}: {old}")
        source = source.replace(old, new)
    if filename == "uniform_tutte_complete.md":
        source = (
            "The all-rank seed theorem is already recorded in the Atlas with "
            "[Noel’s attribution](https://doi.org/10.5281/zenodo.22857279). "
            "This separate exposition supports the "
            "[coordinate-power theorem](tutte-uniform-coordinate-powers.html).\n\n" + source)
    if filename == "thick_edge_cycles_odd_thickness.md":
        source = (
            "The Atlas already determines every positive thickness, including even thickness, "
            "and every uniform parallel extension in "
            "[the bundled-cycle theorem](normalized-geometric-complete-groups.html#normalized-geometric-tutte). "
            "The proof here is an alternative for odd thickness and is retained as a dependency "
            "comparison, without adding another completed catalogue scope.\n\n" + source)
    # Make the separate proofs reachable wherever the source named a component.
    for original, slug, title, _, _ in CHAPTERS:
        for marker in (chr(96) + original + chr(96), "*" + original + "*"):
            source = source.replace(marker, f"[{title}]({slug}.html)")
    # Executable inputs remain in the GitHub reproduction directory.
    source = source.replace(
        "The replay command is:\n\n    python verify_perron_eight.py",
        "From the repository root, the replay command is:\n\n"
        "    python scripts/galois_iii/verification/arithmetic/verify_perron_eight.py")
    return source

chapters = []
section_ids = {}
for filename, slug, title, description, family in CHAPTERS:
    source = clean_source(filename, (HERE / "proofs" / filename).read_text())
    emit(EDITED / filename, source)
    rendered = subprocess.run(
        ["pandoc", "-f", "markdown+tex_math_single_backslash", "-t", "html5",
         "--mathjax", "--wrap=none"], input=source, text=True,
        check=True, capture_output=True).stdout
    rendered = re.sub(r'<span class="math (?:inline|display)">([\s\S]*?)</span>', r"\1", rendered)
    # A stable first anchor survives future changes to descriptive headings.
    first = re.search(r'<h2 id="([^"]+)">', rendered)
    if not first:
        raise ValueError(f"No theorem/statement heading in {filename}")
    old_id = first.group(1)
    theorem_id = slug + "-theorem"
    rendered = rendered.replace(f'id="{old_id}"', f'id="{theorem_id}"', 1)
    rendered = rendered.replace(f'href="#{old_id}"', f'href="#{theorem_id}"')
    if RELATED.get(slug):
        rendered += '<h2 id="related-proofs">Related family proofs</h2>\n<ul>\n'
        for related_slug, related_title in RELATED[slug]:
            rendered += ('<li><a href="' + related_slug + '.html">' +
                         html.escape(related_title) + '</a></li>\n')
        rendered += '</ul>\n'
    rendered += ('\n<p class="named-note">Exact programs, original proof inputs and '
        'replay instructions: <a href="https://github.com/KhaiHoanMath/'
        'polynomial-arithmetic-atlas/tree/main/scripts/galois_iii">'
        'Galois III verification guide</a>.</p>\n')
    emit(DEST / (slug + ".html"), rendered)
    section_ids[slug] = theorem_id
    chapters.append({
        "folder": DEST.name, "manifest": slug + ".json", "slug": slug,
        "title": title, "description": description, "dateLabel": "13 December 2026",
        "numberedSections": True,
    })

def row(slug, id, title, definition, field, topic, before, irr, gal, note,
        outcome="Irreducible in stated scope", irr_status="Proved", gal_status="Proved",
        attribution=None):
    return {
        "id": id, "title": title, "catalogueTitle": title,
        "definition": definition, "catalogueDefinition": definition,
        "field": field, "topic": topic, "insertBefore": before,
        "outcome": outcome, "irreducibilityStatus": irr_status,
        "galoisStatus": gal_status, "irreducibility": irr, "galois": gal,
        "note": note,
        "attribution": attribution or (
            "The family normalization and established inputs retain their cited attribution. "
            "The linked Atlas proof supplies the stated extension; its exact hypotheses "
            "and computational dependencies are explicit."),
        "review": "Read the uniform proof, checked its boundary cases and coefficient field, "
                  "and replayed the finite inputs identified in the reproduction guide. "
                  "Finite diagnostics have the separate scope stated there.",
        "sections": [{"id": section_ids[slug], "title": "Complete statement and proof"}],
        "summary": gal,
        "search": " ".join([title, definition, irr, gal, note]),
    }

ROWS = {c[1]: [] for c in CHAPTERS}
ROWS["tutte-uniform-all-ranks"] = [
 row("tutte-uniform-all-ranks", "tutte-polynomial-of-uniform-matroids",
     "Tutte polynomial of uniform matroids",
     r"\(T_{U_{r,N}}(X,Y)\), for every pair \(1\le r<N\).",
     r"\(k(Y)\), \(\operatorname{char}k=0\)", "Graphs and combinatorics",
     "tutte-polynomial-of-a-connected-matroid",
     "Absolutely irreducible for every displayed rank and size.",
     r"Both arithmetic and geometric groups are \(S_r\). The splitting field has constant field exactly \(k\). Its discriminant in \(Y\) is squarefree of degree \((N-r)(r-1)\).",
     "The all-size seed theorem was already recorded with Noel’s attribution. This separate exposition supports the coordinate-power extension; the seed result is not counted again as new.",
     attribution="Merino–de Mier–Noy prove connected-matroid irreducibility. Goodall–Jouve–Sereni prove symmetry for sufficiently large size at fixed rank. The all-size arithmetic and geometric theorem is already attributed to Jacob Noel, Theorem 1.2, with an independently checked exposition in the Atlas. This chapter supplies a separate presentation of the differential-identity argument."),
]
ROWS["tutte-uniform-coordinate-powers"] = [
 row("tutte-uniform-coordinate-powers", "uniform-matroid-tutte-coordinate-powers",
     "Uniform-matroid Tutte polynomials under independent coordinate powers",
     r"\(T_{U_{a,b}}(X^u,Q^v)\), where \(1\le a<b\) and \(u,v\ge1\). Put \(s=b-a\) and \(d=\gcd(u,v)\).",
     r"\(\mathbb Q(Q)\) and \(\mathbb C(Q)\)", "Graphs and combinatorics",
     "tutte-polynomial-of-a-connected-matroid",
     r"Geometrically irreducible if \(s\ge2\), or if \(s=1,a\ge2\). At \(a=s=1\), the exact geometric and arithmetic cyclotomic factorizations of \(X^u+Q^v\) are given.",
     r"For \(s\ge2\), the geometric group is \(C_u\wr S_a\), with exact arithmetic constants \(\mathbb Q(\zeta_u)\). For \(s=1\), the rotations satisfy \(\sum t_i\equiv0\pmod d\); the arithmetic constants and the affine product character are explicit, including the binomial boundary.",
     "All independent positive coordinate powers are allowed. The theorem specifies the entire permutation action, including every constant-field correction.",
     outcome="Factored as specified"),
]
ROWS["tutte-odd-thick-cycles"] = []
ROWS["yamamura-cofactor-three-prime-powers"] = [
 row("yamamura-cofactor-three-prime-powers", "yamamura-cofactor-three-prime-powers",
     "Logarithmic Taylor polynomials of degree three times a prime power",
     r"\(F_n(X)=1+\sum_{j=1}^{n}X^j/j\), with \(n=3p^e\), \(p\ne3\) prime and \(e\ge1\).",
     r"\(\mathbb Q\)", "Taylor sections",
     "yamamura-logarithmic-taylor",
     "Irreducible by the established all-degree theorem.",
     r"The Galois group is \(S_{3p^e}\) for every displayed prime and exponent, with no remaining discriminant test.",
     "The prime 11 is resolved by an exact valuation formula for every exponent. Yamamura’s unrestricted all-degree conjecture is not settled here.",
     attribution="Shokri–Shaffaf–Taleb supply all-degree irreducibility and alternating containment, as recorded by Cullinan–Gajek-Leonard. Their published Proposition 2 proves degree 3p. The linked valuation proof treats every exponent."),
]
ROWS["perron-coefficient-eight"] = [
 row("perron-coefficient-eight", "perron-coefficient-eight",
     "Perron trinomials with dominant coefficient eight",
     r"\(X^n+aX+b\), for every \(n\ge2\), \(a=\pm8\), \(b=\pm1\); equivalently, by reciprocation, \(X^n+AX^{n-1}+B\) with \(|A|=8\), \(B=\pm1\).",
     r"\(\mathbb Q\)", "Sparse and recursive polynomials",
     "perron-s-dominant-coefficient-trinomials",
     "Every member is irreducible.",
     r"Every member has the full symmetric group \(S_n\), with no exceptions.",
     "The proof combines a uniform quadratic-field obstruction with all 396 signed cases through degree 100. Coefficients three, four and five are separately consolidated without being counted again as new completions."),
]
ROWS["carlitz-three-mixed-monomials"] = [
 row("carlitz-three-mixed-monomials", "carlitz-three-mixed-monomial-groups",
     "Carlitz index three under all mixed integer monomial substitutions",
     r"\(1+2X^AQ^B+2X^CQ^D+X^{A+C}Q^{B+D}\), where \(A,B,C,D\in\mathbb Z\), \(AD-BC\ne0\); remove the least spectral monomial. This is every dominant monomial pullback of \(C_3(T,q)\).",
     r"\(\mathbb Q(Q)\) and \(\mathbb C(Q)\)", "Graphs and combinatorics",
     "carlitz-simultaneous-coordinate-powers",
     r"Geometrically irreducible of degree \(|A|+|C|\) for every full-rank exponent matrix.",
     r"With \(g=\gcd(|A|,|C|)\), the primitive block group is symmetric, except for the four explicitly listed tetrahedral directions. The exact rotation kernel, arithmetic action and cyclotomic constant field are given for every matrix, including zero and negative exponents.",
     "This completes index three in all monomial directions. It does not assert the mixed-monomial theorem at every Carlitz index."),
]
ROWS["carlitz-four-mixed-monomials"] = [
 row("carlitz-four-mixed-monomials", "carlitz-four-mixed-monomial-groups",
     "Carlitz index four under all mixed integer monomial substitutions",
     r"\(C_4(T,q)=(1+q^2T)R_4(T,q)\), \(R_4=1+q(3+4q+3q^2)T+q^4T^2\), with \(T=X^aQ^b,q=X^cQ^d\), \(ad-bc\ne0\). Remove the least spectral monomial.",
     r"\(\mathbb Q(Q)\) and \(\mathbb C(Q)\)", "Graphs and combinatorics",
     "carlitz-simultaneous-coordinate-powers",
     r"The residual is always arithmetically irreducible. It has exactly two geometric factors when \(a+c\) and \(b+d\) are both even, and one otherwise. The companion has its complete cyclotomic factorization, or is a coefficient-field unit.",
     r"Exact residual and full-polynomial permutation actions are given by finite congruence conditions for every exponent matrix. The geometric group, arithmetic constants and residual–companion intersection are all explicit.",
     "The joint action retains diagonal quadratic constants, including the stated example with constant field Q(√3). Higher-index mixed monomial scopes remain separate.",
     outcome="Factored as specified"),
]
ROWS["prime-leading-shape-two-groups"] = [
 row("prime-leading-shape-two-groups", "prime-leading-shape-two-all-powers",
     "Seven prime-leading shape-two families under all powers",
     r"\(A_{n,p}(X)=pX^n+(p+2)\sum_{j=2}^{n-1}X^j+(p+1)X+1\), \(n\ge2\), \(p\in\{3,5,7,11,13,17,19\}\). Put \(\delta=[2\mid n]\), \(D=n-\delta\), \(R=A/(X+1)^\delta\), and take every \(R(X^u)\), \(u\ge1\).",
     r"\(\mathbb Q\)", "Sparse and recursive polynomials",
     "prime-leading-stern-strong-residuals",
     r"Every residual \(R(X^u)\) is irreducible. The forced \(X^u+1\) for even \(n\) has its full cyclotomic factorization.",
     r"The seed group is \(A_D\) or \(S_D\), selected by the explicit cubic-resultant integer square test. The entire radical action and every cyclotomic companion are determined by two explicit quadratic-conductor conditions.",
     "The formulas cover unbounded degree and arbitrary powers for all seven primes. They do not require an unknown seed splitting field and do not assert that the alternating branch is empty.",
     outcome="Factored as specified"),
]
ROWS["stern-offset-eleven-groups"] = [
 row("stern-offset-eleven-groups", "ordinary-stern-offset-eleven",
     "Ordinary Stern polynomials: the complete offset-eleven sequence",
     r"\(S_0=0,S_1=1,S_{2j}=XS_j,S_{2j+1}=S_j+S_{j+1}\). Take \(S_{2^h(2^k-11)}(X^u)\), \(h\ge0,k\ge4,u\ge1\). For \(k\ge5\), \(S_{2^k-11}=3X^{k-3}+5\sum_{j=2}^{k-4}X^j+4X+1\).",
     r"\(\mathbb Q\)", "Sparse and recursive polynomials",
     "prime-leading-stern-strong-residuals",
     r"After removing the prescribed zero power and \(X^u+1\) when the auxiliary index is even, every residual is irreducible. At \(k=4\), \(S_5=2X+1\), whose power compositions are also completely classified.",
     r"For \(k\ge5\), the residual seed has the exact alternating-or-symmetric test, and every power has the stated radical action; the norm relation occurs exactly when \(6\mid u\). At \(k=4\), the binomial action has its index-two correction exactly when \(8\mid u\). The joint cyclotomic action and every fixed zero are explicit.",
     "Every positive index of the specified form is covered. The broader prime-leading and quadratic-seed Stern families retain their separate scope.",
     outcome="Factored as specified"),
]
ROWS["jones-winding-five-all-partners"] = [
 row("jones-winding-five-all-partners", "jones-winding-five-all-partners",
     "Jones polynomials at winding five: every coprime partner",
     r"\(J_{5,b}(X)=(X^{b+5}-X^{b+1}-X^6+1)/(X^2-1)\), for every \(b\ge2\) with \(\gcd(5,b)=1\).",
     r"\(\mathbb Q\)", "Dynamics, geometry and topology",
     "jones-polynomials-of-torus-knots",
     "Every member is irreducible, by the stated quadrinomial theorem with its reciprocal factors removed.",
     r"For even \(b\), put \(N=b+3\): the group is \(A_N\) or \(S_N\), selected by an explicit cubic-determinant integer square test; it is \(S_N\) unless \(N\equiv9\pmod{24}\). For odd \(b\), the retained folded discriminant test and exact signed action apply. Together these determine every member.",
     "The discriminant test is part of the complete determination. It is not a proof that all seed groups are symmetric; arbitrary winding numbers retain their separate scope."),
]

# Update broad scopes only where a new subfamily advances them; retain unresolved
# status and earlier statements outside the new parameter ranges.
def broad(slug, id, title, gal, status, attribution, note=None, irr=None):
    r = {
        "id": id, "title": title, "galois": gal, "galoisStatus": status,
        "attribution": attribution, "review": (
            "The linked proof extends only the specified parameters. Earlier "
            "results and unresolved ranges retain their original scope."),
        "sections": [{"id": section_ids[slug], "title": "New complete subfamily"}],
        "summary": gal,
    }
    if note: r["note"] = note
    if irr: r["irreducibility"] = irr
    return r

ROWS["yamamura-cofactor-three-prime-powers"].append(broad(
    "yamamura-cofactor-three-prime-powers", "yamamura-logarithmic-taylor",
    "Logarithmic Taylor polynomials (Yamamura)",
    r"Contains \(A_n\) in every degree. Published results give \(S_n\) for \(n\not\equiv1\pmod4\), odd positive powers of primes, and \(n=mq\) for fixed \(m\) and sufficiently large primes \(q\), including every prime for \(m=3,5,7\). The additional theorem gives \(S_n\) for every \(n=3p^e\), \(p\ne3\), \(e\ge1\). The all-degree symmetric-group assertion remains Yamamura’s conjecture.",
    "Open", "Shokri–Shaffaf–Taleb prove all-degree irreducibility and alternating containment; Cullinan–Gajek-Leonard give the published discriminant ranges. The linked proof extends the cofactor-three range to every prime-power exponent.",
))
ROWS["carlitz-four-mixed-monomials"].append(broad(
    "carlitz-four-mixed-monomials", "carlitz-simultaneous-coordinate-powers",
    "Carlitz coordinate powers and dominant monomial pullbacks",
    r"The native-coordinate theorem determines every \(R_n(X^u,Q^v)\), including the geometric exception and forced binomial. Every full-rank mixed integer monomial pullback is now determined at indices three and four, with exact constants and the full index-four companion action. Higher indices under arbitrary mixed monomial maps retain their unresolved scope.",
    "Partial", "The native-coordinate results retain their earlier proofs. Separate rational parametrizations, critical-value separation and exact Kummer relations give the complete index-three and index-four mixed-monomial actions.",
))
ROWS["prime-leading-shape-two-groups"].append(broad(
    "prime-leading-shape-two-groups", "prime-leading-stern-strong-residuals",
    "Prime-leading Stern residuals under every power",
    r"The \(A_{n,p,2}\) families are determined for \(p\in\{3,5,7,11,13,17,19\}\), all \(n\ge2\) and all input powers: an explicit integer discriminant test gives the seed group, and the complete radical and cyclotomic action is explicit. Other primes, other shape parameters and the unrestricted \(B\)-family remain outside this group theorem.",
    "Partial", "The earlier disk argument proves strong irreducibility in the full recorded range. The linked proof determines the seven shape-two families by small-support inertia, unconditional discriminant bounds and complete finite bridges.",
))
ROWS["jones-winding-five-all-partners"].append(broad(
    "jones-winding-five-all-partners", "jones-polynomials-of-torus-knots",
    "Jones polynomials of torus knots",
    r"For \(a+b\le112\) and for every pair with one winding \(2\) or \(3\), opposite parities give \(S_{a+b-2}\); when both windings are odd, the previously stated full or even-sign kernel over \(S_{(a+b-2)/2}\) applies. At winding five, every coprime partner is now determined: even partners have the explicit \(A_N/S_N\) integer discriminant test, while odd partners have the exact folded discriminant test and signed action.",
    "Partial", "Mills supplies the nonreciprocal quadrinomial irreducibility theorem. The earlier finite range and windings two and three are retained. The separate odd- and even-partner proofs now complete every partner at winding five.",
))

# Retain the full earlier Perron summary: adding coefficient eight must not erase
# its independent common-divisor, prime-degree or integral-sextic theorems.
perron_previous = json.loads((ROOT / "content/named-updates/2026-12-12-galois-ii/perron-mignotte-specializations.json").read_text())
perron_previous = next(r for r in perron_previous["entries"]
                      if r["id"] == "perron-s-dominant-coefficient-trinomials")
ROWS["perron-coefficient-eight"].append(broad(
    "perron-coefficient-eight", perron_previous["id"], perron_previous["title"],
    perron_previous["galois"] + r" In addition, every member with \(|A|=8\) has group \(S_n\), for every degree and both constant signs.",
    "Partial", perron_previous["attribution"] +
    " The coefficient-eight theorem completes all signs and degrees in that fixed-coefficient subfamily.",
))

SOURCES = [
 {"label": "Galois III: proofs and exact replay guide",
  "url": "https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/galois_iii",
  "scope": "Separate source proofs, corrections, exact certificates and verification instructions."},
]

PRIMARY = {
 "milne": {"label": "J. S. Milne, Algebraic Number Theory, version 3.08",
  "url": "https://www.jmilne.org/math/CourseNotes/ANT.pdf",
  "scope": "Discriminant towers, local ramification and the Minkowski bounds in Theorems 4.3 and 4.9."},
 "tutte": {"label": "Goodall–Jouve–Sereni, Galois groups of Tutte polynomials, arXiv:2510.05658v1",
  "url": "https://arxiv.org/html/2510.05658v1",
  "scope": "Connected-matroid irreducibility and the precise earlier fixed-rank large-size and thick-cycle group ranges. The all-size attribution is separately retained."},
 "yamamura": {"label": "Cullinan–Gajek-Leonard, On the Discriminants of Truncated Logarithmic Polynomials, Integers 25 (2025), A39",
  "url": "https://math.colgate.edu/~integers/z39/z39.pdf",
  "scope": "All-degree irreducibility and alternating containment as attributed there; published discriminant ranges, including Proposition 2 at cofactors three, five and seven."},
 "garmi": {"label": "Garmi, Galois Groups of Trinomials with Small Coefficients, arXiv:2610.22764v3",
  "url": "https://arxiv.org/html/2610.22764v3",
  "scope": "The local-inertia and field-discriminant method, with the remaining quadratic obstructions explicitly identified in Remark 4.2."},
 "field-tables": {"label": "John W. Jones, Tables of Number Fields with Prescribed Ramification",
  "url": "https://hobbes.la.asu.edu/Number_Fields/",
  "scope": "The exact low-degree one-prime field lists; transcription and arithmetic deductions are replayed, while completeness is an external enumeration result."},
 "field-completeness": {"label": "LMFDB, Number Field Completeness",
  "url": "https://www.lmfdb.org/NumberField/Completeness",
  "scope": "The documented completeness of one-prime ramification lists for primes below 102 and degrees at most seven."},
 "odlyzko-tables": {"label": "A. M. Odlyzko, unconditional discriminant bound tables",
  "url": "https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.tables.txt",
  "scope": "Tables 2 and 4 are unconditional; the note states the exact degree and signature cutoffs used."},
 "odlyzko-formula": {"label": "A. M. Odlyzko, discriminant-bound survey, JTNB 2 (1990), 119–141",
  "url": "https://www.numdam.org/article/JTNB_1990__2_1_119_0.pdf",
  "scope": "Page 122, formulas (2.3)–(2.4); the note supplies an unconditional Gaussian test-function calculation with its positivity checks."},
 "lenstra": {"label": "H. W. Lenstra, Galois Groups of Radical Extensions",
  "url": "https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf",
  "scope": "Theorem 1.1, the Kummer pairing used after roots of unity have been adjoined. Every additional root relation is proved in the family note."},
 "maroti": {"label": "A. Maróti, Minimal degree, base size, order — selected topics on primitive permutation groups",
  "url": "https://www.renyi.hu/~maroti/SelectedTopics.pdf",
  "scope": "Theorem 3.1 states the precise Babai minimal-degree bound used in the prime-leading proof."},
 "mills": {"label": "W. H. Mills, The factorization of certain quadrinomials, Math. Scand. 57 (1985), 44–50",
  "url": "https://journals.msp.org/mscand/article/download/1562/1561/1593",
  "scope": "Theorem 2 on page 50. All four exceptions have the wrong constant coefficient for the displayed Jones numerator."},
 "lpwz": {"label": "Lovász–Pyber–Welsh–Ziegler, Combinatorics in Pure Mathematics",
  "url": "https://www.mi.fu-berlin.de/math/groups/discgeom/ziegler/Preprintfiles/016PREPRINT.pdf",
  "scope": "Section 4 proves the weaker uniprimitive bound sqrt((N−1)/6) used for the even Jones partners; the note gives the remaining double-transitivity argument."},
 "jordan": {"label": "G. A. Jones, Primitive permutation groups containing a cycle",
  "url": "https://arxiv.org/abs/1209.5169",
  "scope": "Theorem 1.1, Jordan's prime-cycle implication, used with the stated primitivity hypotheses."},
}

SOURCE_KEYS = {
 "tutte-uniform-all-ranks": ["tutte"],
 "tutte-uniform-coordinate-powers": ["lenstra"],
 "tutte-odd-thick-cycles": ["tutte", "milne"],
 "multinacci-ramification-proof": ["milne", "garmi"],
 "yamamura-cofactor-three-prime-powers": ["yamamura"],
 "perron-coefficients-three-four-five": ["garmi", "field-tables", "odlyzko-tables"],
 "perron-small-discriminant-fields": ["field-tables", "field-completeness", "odlyzko-tables"],
 "perron-coefficient-eight": ["garmi", "milne", "jordan"],
 "coprime-trinomial-quadratic-obstructions": ["garmi"],
 "carlitz-three-mixed-monomials": ["lenstra"],
 "carlitz-four-mixed-monomials": ["lenstra"],
 "odd-prime-norm-radical-actions": ["lenstra"],
 "prime-leading-shape-two-groups": ["odlyzko-formula", "maroti", "jordan", "lenstra"],
 "stern-offset-eleven-groups": ["milne", "jordan", "lenstra"],
 "jones-winding-five-all-partners": ["mills", "milne", "lpwz", "jordan"],
}
for filename, slug, title, description, family in CHAPTERS:
    sources = list(SOURCES) + [PRIMARY[key] for key in SOURCE_KEYS[slug]]
    if slug == "tutte-uniform-all-ranks":
        sources.append({
            "label": "Jacob Noel, Full symmetric Tutte monodromy, Zenodo v1",
            "url": "https://doi.org/10.5281/zenodo.22857279",
            "scope": "The all-size uniform-matroid theorem is already attributed to Theorem 1.2 in the retained Atlas. This note does not count that theorem again as new.",
        })
    if slug == "tutte-odd-thick-cycles":
        sources.append({
            "label": "Retained bundled-cycle theorem for every positive thickness",
            "url": "https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/normalized-geometric-complete-groups.html#normalized-geometric-tutte",
            "scope": "The stronger all-thickness and uniform-parallel-extension result remains unchanged.",
        })
    data = {"proofFiles": [slug + ".html"], "summary": description,
            "entries": ROWS[slug], "sources": sources}
    emit(DEST / (slug + ".json"), json.dumps(data, ensure_ascii=False, indent=2) + "\n")

emit(HERE / "chapters.json", json.dumps({"folder": DEST.name, "chapters": chapters},
                                       ensure_ascii=False, indent=2) + "\n")
emit(HERE / "family-assignments.json", json.dumps([
    {"slug": slug, "family": family, "entryIds": [r["id"] for r in ROWS[slug]],
     "title": title, "theoremAnchor": section_ids[slug]}
    for filename, slug, title, description, family in CHAPTERS
], ensure_ascii=False, indent=2) + "\n")
inputs = [Path(__file__).resolve()] + [HERE / "proofs" / c[0] for c in CHAPTERS]
inputs.append(ROOT / "content/named-updates/2026-12-12-galois-ii/perron-mignotte-specializations.json")
snapshot = {
    "description": "Reviewed source-to-HTML preparation; --check reruns Pandoc, --check-integrity checks the exact reviewed snapshot.",
    "pandocVersion": subprocess.run(["pandoc", "--version"], text=True,
                                    check=True, capture_output=True).stdout.splitlines()[0],
    "inputs": {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
               for p in inputs},
    "outputs": outputs,
}
if args.check:
    previous = json.loads(SNAPSHOT.read_text())
    for kind in ("inputs", "outputs"):
        if previous[kind] != snapshot[kind]:
            raise SystemExit(f"Prepared-source snapshot differs: {kind}")
else:
    SNAPSHOT.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n")
print(f"{'Checked' if args.check else 'Rendered'} {len(CHAPTERS)} separate proof notes, "
      f"their manifests, and {len(outputs)} total prepared files.")
