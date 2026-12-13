"""Render the complete all-input-power proof and its precisely scoped record."""
from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
SLUG = "daubechies-large-prime-input-powers"
html = subprocess.run(
    ["pandoc", "--from=markdown+tex_math_single_backslash", "--to=html5",
     "--mathjax", "--shift-heading-level-by=1", str(ROOT / "daubechies_all_input_powers.md")],
    check=True, capture_output=True, text=True).stdout
html = re.sub(r'<span\s+class="math (?:inline|display)">(.*?)</span>', r'\1', html, flags=re.S)
html = re.sub(r'id="([^"]+)"', lambda m: 'id="' + SLUG + '-' + m[1] + '"', html)
intro = r'''<h2 id="daubechies-all-powers-theorem">Every input power, with the complete arithmetic group</h2>
<p>For every odd \(n\ge3\) with \(\omega(n)\le2\), or \(\operatorname{rad}(n)\le1200\), or \(P^-(n)\ge12\omega(n)+1\), and every \(d\ge1\), the polynomial \(P_{n+1}(X^d)\) is irreducible. Its exact group is the explicitly evaluated subgroup of \((\mathbb Z/d)^n\rtimes H\) below: the only possible Kummer relation is the norm parity, and all cyclotomic intersections are determined by three fundamental discriminants. The same formula includes every enlarged cyclotomic constant field \(\mathbb Q(\zeta_M)\) with \(d\mid M\). No prime-divisor restriction on \(d\) remains.</p>
'''
html = intro + html
assert 'class="math ' not in html
ids = re.findall(r'id="([^"]+)"', html)
assert len(ids) == len(set(ids))
(ROOT / (SLUG + ".html")).write_text(html)

definition = (r"\(P_{n+1}(X^d)=\sum_{j=0}^n\binom{n+j}{j}X^{dj}\), for every \(d\ge1\) "
              r"and odd \(n\ge3\) satisfying \(\omega(n)\le2\), or "
              r"\(\operatorname{rad}(n)\le1200\), or \(P^-(n)\ge12\omega(n)+1\).")
entry = dict(
    id=SLUG, title="Daubechies polynomials under every input power",
    catalogueTitle="Daubechies polynomials under every input power",
    definition=definition, catalogueDefinition=definition,
    field=r"\(\mathbb Q\), and every cyclotomic field \(\mathbb Q(\zeta_M)\) with \(d\mid M\)",
    topic="Algebra and arithmetic", insertBefore="daubechies-spectral-polynomials",
    outcome="Irreducible in stated scope", irreducibilityStatus="Proved", galoisStatus="Proved",
    irreducibility=(r"Every input power is irreducible, including over every \(\mathbb Q(\zeta_M)\) "
                    r"with \(d\mid M\). The proof treats all prime powers in \(d\)."),
    galois=(r"For the splitting field together with \(\mu_M\), the group is exactly "
            r"\(\{(e,\sigma,h)\in(\mathbb Z/d)^n\rtimes H:" 
            r"(-1)^{\sum e_i}=\rho(\sigma,h)\text{ when }\kappa=2\}\), "
            r"of order \(d^n n!\varphi(M)/(c_0\kappa)\). The proof evaluates "
            r"\(H,c_0,\kappa,\rho\) by the fundamental discriminants of "
            r"\((-1)^{(n-1)/2}\binom{2n}{n}/(n+1)\), \(-\binom{2n}{n}\), "
            r"and \((-1)^{(n+1)/2}(n+1)\). For the polynomial alone take \(M=d\)."),
    note=(r"This is an exact arithmetic classification for every input power of the stated seed degrees. "
          r"It includes binary towers, native and unrelated odd primes, all quadratic intersections, "
          r"and possibly nonsplit parity extensions. The broad all-index Daubechies record remains partial."),
    attribution=("Published seed irreducibility, the explicit prime bounds of Bennett–Martin–O'Bryant–Rechnitzer "
                 "and Rosser–Schoenfeld, Montgomery–Vaughan's interval Brun–Titchmarsh inequality, "
                 "Kummer theory and fundamental-discriminant character theory retain their attribution. "
                 "The proof supplies a prime avoiding one residue class, a complete finite bridge, "
                 "all-prime root-class independence and exact binary saturation. No historical-priority claim is made."),
    review=("The complete proof was independently audited. The standard-library verifier proves exact coverage "
            "of all 1,224 odd degrees below 2450, verifies every witness by trial division and every gcd condition, "
            "and separately checks discriminants, Newton valuations, quadratic conductors and faithful small actions, "
            "including the nonsplit binary example. The unbounded theorem is proved symbolically."),
    sections=[dict(id="daubechies-all-powers-theorem", title="Every input power"),
              dict(id=SLUG + "-complete-statement", title="Explicit group and discriminant recipe"),
              dict(id=SLUG + "-saturation-through-every-binary-tower", title="Binary saturation and nonsplitting")],
    summary=("Every positive input power of each completed odd-degree Daubechies seed has a fully determined "
             "arithmetic group and remains irreducible over every allowed cyclotomic field; one explicit "
             "norm-parity relation is the only possible radical exception."))
entry["search"] = " ".join(entry[k] for k in ["title", "definition", "field", "irreducibility", "galois", "note"])
sources = json.loads((ROOT / "daubechies-odd-degree-classes.json").read_text())["sources"]
sources += [
    dict(label="Milne, Fields and Galois Theory, version 5.10 (2022)", url="https://www.jmilne.org/math/CourseNotes/FT.pdf", scope="Theorem 5.30, pp. 75–76, supplies the Kummer pairing after full evaluation of root relations."),
    dict(label="Conrad, Quadratic characters associated to quadratic fields", url="https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf", scope="Theorems 3.3–3.4 identify the Kronecker character and minimal cyclotomic modulus.")]
manifest = dict(proofFiles=[SLUG + ".html"], summary=entry["summary"], entries=[entry], sources=sources)
(ROOT / (SLUG + ".json")).write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
for section in entry["sections"]:
    assert section["id"] in ids, section["id"]
print("Rendered complete all-input-power proof and exact-scope record.")
