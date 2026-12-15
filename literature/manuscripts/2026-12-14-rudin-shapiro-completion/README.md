# Complete rational factorization of the Rudin–Shapiro polynomials

For every even level k ≥ 2, P_k and Q_k are irreducible over Q. For every odd level k ≥ 3, removing X + 1 from P_k and X − 1 from Q_k leaves an irreducible polynomial; the linear factors are simple. The residuals remain irreducible after every monomial input substitution X -> X^r, for every positive integer r.

The note completes the original catalogue entry rudinshapiro-polynomials without restricting its parameter range. The all-level Galois-group classification remains Partial.

## Complete sources

The editable source sections are introduction.md, phase-rigidity.md, local-polygons.md, reciprocal-separation.md, completion.md, dyadic-towers.md, phase-alphabets.md, verification.md, and references.md. The assembled manuscript is rudin-shapiro-completion.md, with its complete LaTeX edition in rudin-shapiro-completion.tex.

The proof contains:

1. A uniform sign-product rigidity theorem, including all short and truncated boundary cases.
2. Integral autocorrelation rigidity and the factor-reversal criterion.
3. A self-contained proof of every shifted Newton polygon.
4. A general divided-difference comparison and the exact reciprocal gcd.
5. The full rational factorization at every level and every monomial input exponent.
6. A general theorem that every nonreciprocal irreducible factor of a Littlewood polynomial of length 2^k is strongly irreducible.
7. A full extension to prime-power root-of-unity alphabets over their cyclotomic fields, with both strong nonreciprocal factors and preservation of reciprocal factors.
8. An exact length-seven counterexample showing why the Littlewood length hypothesis cannot be deleted.
9. Irreducibility of all those nonreciprocal factor compositions over every totally real number field, and the complete Rudin–Shapiro factorization over the field of all totally real algebraic numbers.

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

1. The full factorization after every positive input power, with no restriction on prime divisors.
2. The exact decomposition of the prime 2 in every root field: residue degrees, ramification indices, different exponents, and the exact index at 2.
3. Principal generators for the full radical of 2 and for the product of its residue-one primes in the P-residual fields.
4. An independent proof of the classical real-root theorem, followed by the signatures and discriminant signs for every input exponent.

These results do not add catalogue rows or change the remaining Galois-group question. The supplement can be compiled with the same Tectonic command, replacing the main TeX filename by arithmetic-supplement.tex.

## Revision of 15 December 2026

The Hasse-derivative support theorem removes the unresolved odd-order prime obstruction in the earlier arithmetic supplement. The finite binary diagnostics now replay every allocation in 54 cases (232,510 allocations, none skipped), together with 88 exact rational composition factorizations. All 53 other original Partial records remain unchanged.
