"""Render the complete proofs and exact-scope Daubechies catalogue record."""
from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent


def render(name):
    html = subprocess.run(
        ["pandoc", "--from=markdown+tex_math_single_backslash", "--to=html5",
         "--mathjax", "--shift-heading-level-by=1", str(ROOT / name)],
        check=True, capture_output=True, text=True).stdout
    html = re.sub(r'<span\s+class="math (?:inline|display)">(.*?)</span>',
                  r'\1', html, flags=re.S)
    assert 'class="math ' not in html
    return html


intro = r'''<h2 id="daubechies-odd-degree-classes-theorem">Complete symmetric groups in three odd-degree classes</h2>
<p>Let \(D_n(X)=P_{n+1}(X)=\sum_{j=0}^n\binom{n+j}{j}X^j\), with odd \(n\ge3\). Its Galois group over \(\mathbb Q\) is \(S_n\) whenever at least one of the following holds:</p>
<ul><li>\(\omega(n)\le2\);</li><li>\(\operatorname{rad}(n)\le1200\);</li><li>\(P^-(n)\ge12\omega(n)+1\).</li></ul>
<p>Here \(\omega\) counts distinct prime divisors, \(\operatorname{rad}\) is their product, and \(P^-\) is the least one. In particular every odd degree \(p^a q^b>1\), with both primes and both nonnegative exponents unrestricted, is completed. All-index irreducibility follows from the published Khanduja–Khassa–Laishram theorem. The unrestricted group question remains partial. The two proofs below include every boundary case and their exhaustive finite certificates.</p>
'''
html = intro + render("daubechies_smooth_and_rough_degrees.md")
html += render("daubechies_two_prime_degrees.md")
html = html.replace(
    'id="daubechies-polynomials-in-every-odd-degree-with-at-most-two-prime-divisors"',
    'id="daubechies-two-prime-degree-theorem"')
(ROOT / "daubechies-odd-degree-classes.html").write_text(html)

definition = (r"\(P_{n+1}(X)=\sum_{j=0}^{n}\binom{n+j}{j}X^j\), with odd \(n\ge3\), "
              r"provided \(\omega(n)\le2\), or \(\operatorname{rad}(n)\le1200\), "
              r"or \(P^-(n)\ge12\omega(n)+1\).")
entry = dict(
    id="daubechies-odd-degree-classes",
    title="Daubechies polynomials in complete odd-degree classes",
    catalogueTitle="Daubechies polynomials in complete odd-degree classes",
    definition=definition, catalogueDefinition=definition,
    field=r"\(\mathbb Q\)", topic="Algebra and arithmetic",
    insertBefore="daubechies-spectral-polynomials",
    outcome="Irreducible in stated scope",
    irreducibilityStatus="Proved", galoisStatus="Proved",
    irreducibility=("Every member is irreducible by the fractional-linear transfer "
                    "to the published Khanduja–Khassa–Laishram binomial theorem."),
    galois=r"The exact group is \(S_n\) for every member, with no exceptions in the stated scope.",
    note=(r"The first alternative includes every odd degree \(p^a q^b>1\), with "
          r"both odd primes and both nonnegative exponents unrestricted. The other "
          r"alternatives also cover unbounded degrees with more prime divisors. "
          r"The all-index Daubechies entry remains partial."),
    attribution=("Published irreducibility, Jones's primitive-cycle theorem, "
                 "Bennett–Martin–O'Bryant–Rechnitzer's progression bounds, "
                 "Rosser–Schoenfeld's prime count and Montgomery–Vaughan's interval "
                 "Brun–Titchmarsh bound retain their attribution. The proof supplies "
                 "uniform prime-witness existence, intersection-class counting and "
                 "complete finite bridges. No historical-priority claim is made."),
    review=("Both complete written proofs independently audited without a substantive "
            "gap. Exact standard-library verifiers reconstruct all 6453 degrees in "
            "the first finite range, verify 6449 prime witnesses, and certify its "
            "four exceptions using seven squarefree reductions with 14 irreducible "
            "factors. The second bridge reconstructs all 3143 degrees on 560 supports "
            "and verifies every prime witness. These are exhaustive proof components, "
            "not sampled numerical evidence."),
    sections=[dict(id="daubechies-odd-degree-classes-theorem", title="Complete statement"),
              dict(id="daubechies-two-prime-degree-theorem", title="Every odd two-prime-support degree")],
    summary=(r"Full symmetric groups in every odd degree with at most two prime "
             r"divisors, every odd degree of radical at most 1200, and every odd "
             r"degree with least prime divisor at least \(12\omega(n)+1\)."))
entry["search"] = " ".join(entry[k] for k in
                           ["title", "definition", "field", "irreducibility", "galois", "note"])
sources = [
    dict(label="Khanduja–Khassa–Laishram, Some irreducibility results for truncated binomial expansions (2011)",
         url="https://arxiv.org/abs/1306.0758v1",
         scope="Theorem 1.1 proves irreducibility at (upper index, degree)=(2n+1,n); equation (1) gives the shifted coefficients."),
    dict(label="Jones, Primitive permutation groups containing a cycle (2014)",
         url="https://doi.org/10.1017/S000497271300049X",
         scope="Corollary 1.3: a primitive group containing a cycle fixing at least three points contains the alternating group."),
    dict(label="Bennett–Martin–O'Bryant–Rechnitzer, Explicit bounds for primes in arithmetic progressions (2018)",
         url="https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf",
         scope="Corollary 1.6, printed page 433: explicit lower and upper bounds for pi(x;Q,a), for Q<=1200 and x>=50Q^2."),
    dict(label="Rosser–Schoenfeld, Approximate formulas for some functions of prime numbers (1962)",
         url="https://doi.org/10.1215/ijm/1255631807",
         scope="Corollary 3, equation (3.8), printed page 69: pi(2x)-pi(x)>3x/(5log x); the proof uses the conservative range x>=20."),
    dict(label="Montgomery–Vaughan, The large sieve (1973)",
         url="https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf",
         scope="Theorem 2, equation (1.10), printed page 121: the interval Brun–Titchmarsh bound for y>k and a reduced residue class modulo k."),
    dict(label="Dilcher–Ulas, Arithmetic properties of polynomial solutions of the Diophantine equation P(x)x^(n+1)+Q(x)(x+1)^(n+1)=1 (2022)",
         url="https://doi.org/10.1007/s10998-020-00376-5",
         scope="Proposition 2.3 identifies the polynomial after X->-X; Conjecture 9.1 records the broader all-index A_n/S_n question."),
    dict(label="Prior Atlas Daubechies-polynomial arithmetic",
         url="https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/daubechies-polynomial-arithmetic.html",
         scope="The baseline already gives all-index irreducibility, every prime degree and the sufficient prime-witness criterion. Those results and the overall partial record are preserved.")]
manifest = dict(proofFiles=["daubechies-odd-degree-classes.html"],
                summary=entry["summary"], entries=[entry], sources=sources)
(ROOT / "daubechies-odd-degree-classes.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
print("Rendered complete proof and exact-scope manifest; the broad record is unchanged.")
