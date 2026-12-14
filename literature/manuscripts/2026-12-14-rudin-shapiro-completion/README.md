# Complete rational factorization of the Rudin–Shapiro polynomials

For every even level k ≥ 2, P_k and Q_k are irreducible over Q. For every odd level k ≥ 3, removing X + 1 from P_k and X − 1 from Q_k leaves an irreducible polynomial; the linear factors are simple. The residuals remain irreducible after every dyadic input substitution.

The note completes the original catalogue entry rudinshapiro-polynomials without restricting its parameter range. The all-level Galois-group classification remains Partial.

## Complete sources

The editable source sections are introduction.md, phase-rigidity.md, local-polygons.md, reciprocal-separation.md, completion.md, dyadic-towers.md, verification.md, and references.md. The assembled manuscript is rudin-shapiro-completion.md, with its complete LaTeX edition in rudin-shapiro-completion.tex.

The proof contains:

1. A uniform sign-product rigidity theorem, including all short and truncated boundary cases.
2. Integral autocorrelation rigidity and the factor-reversal criterion.
3. A self-contained proof of every shifted Newton polygon.
4. A general divided-difference comparison and the exact reciprocal gcd.
5. The full rational factorization and all dyadic input towers.

Exact diagnostics and their deterministic reports are in scripts/rudin_shapiro_completion_20261214/. They check identities and boundary cases; the infinite theorem has no finite-search premise.

## Rebuild

~~~sh
python -B scripts/rudin_shapiro_completion_20261214/render_sources.py
python -B scripts/rudin_shapiro_completion_20261214/render_sources.py --check
tectonic literature/manuscripts/2026-12-14-rudin-shapiro-completion/rudin-shapiro-completion.tex
~~~

The source renderer checks exact ordered mathematical-expression equality in the web and LaTeX editions. The repository keeps reproducible sources.

The remaining-partial-scopes JSON and CSV list the 53 original catalogue records still marked Partial after this completion. Their question summaries are carried forward from the preceding scope audit and are not newly claimed theorems.

## Arithmetic supplement

[arithmetic-supplement.md](arithmetic-supplement.md), with its [LaTeX edition](arithmetic-supplement.tex), gives complete additional consequences for this same family:

1. Irreducibility after every input power whose odd prime divisors p have even multiplicative order of 2 modulo p. A finite-field self-reciprocity argument handles prime powers, and a field-degree lemma combines coprime exponents.
2. An independent local Eisenstein proof of all dyadic towers, the exact factorization of the prime 2 in their root fields, and an exact 2-adic index formula.
3. A self-contained proof of the classical real-root theorem and the resulting signatures, negative discriminants, and odd complex-conjugation permutations of the irreducible residual fields.

These results do not add catalogue rows or change the remaining Galois-group question. The supplement can be compiled with the same Tectonic command, replacing the main TeX filename by arithmetic-supplement.tex.
