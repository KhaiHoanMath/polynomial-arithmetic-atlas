# Complete-family source audit — 13 December 2026

## Decision and scope

The two supplied complete-family bundles support a family-separated edition of the positive-base q-polynomial, Meixner, Wilson, continuous dual Hahn and signed weighted-divisor results. Their original proof sources and finite certificates are retained unchanged, and the edited pages make the coefficient fields, fixed parameters, variable parameters, power exponents and exceptional cases explicit.

This edition contains **22 proof chapters and 17 scoped catalogue records**. These are not 17 unrelated named families. The records are grouped under the existing family guides. A common local-monodromy note serves the q-families, while the two joint-source q-Charlier and q-Laguerre consequences receive their own transformation proofs. The larger generic-composition and complex-parameter results already in the repository are preserved.

The source round2 scope manifest contains **22 result records**. Every one is mapped in [scope-map.json](../../content/named-updates/2026-12-13-complete-families/scope-map.json). Three further explicitly identified deductions are recorded: the source proof's all-sign weighted structural supplement, the round1 signed quintic theorem, and affine transport of the Meixner complex-shift theorem to Meixner–Pollaczek. A repeated consequence is not counted as another broad highlight.

The review used repository baseline `28b405798c46c0d9781b30aacadc05e4d4adab0f`. The supplied research proofs are attributed as Atlas proofs; the literature sources below supply their stated classical inputs. No historical-priority claim is made. The checks and written audit do not constitute a claim of formal proof verification or external peer review.

## Main mathematical conclusions

| Family | Complete scope retained in the edition | Group and relevant qualification |
| --- | --- | --- |
| Signed weighted divisor, prime step | Every odd prime step `s >= 3`, every signed squarefree coprime pair with absolute values at least two, and every input power | An exact affine root action selected by the discriminant and the three possible quadratic conductor conditions. The quintic seed is always symmetric. For larger prime steps, the seed is alternating exactly when its discriminant is square. |
| Wall, q-Charlier, q-Laguerre | Every fixed positive base other than one, every degree, and both independent coordinate and parameter powers | Full cyclic wreath group geometrically; full semilinear wreath group over the rational function field for rational fixed data. |
| Little q-Jacobi | The two stated positive-shape/base ranges, every degree, every nonnegative-real or nonreal shift, both powers | Full cyclic wreath group. This is a precise simultaneous-parameter-power extension; earlier arbitrary-complex-shape translated-power formulas remain in place. |
| q-Hahn | `0 < q < 1`, `0 < a < 1/q`, every integer cutoff `N >= n`, every shift `B >= aq` or nonreal `B`, both powers | Full cyclic wreath group, including the endpoint shift and the entire grid-factor cutoff range. |
| Meixner, positive shape | Every positive real shape, every degree, and every complex shift other than the two norm origins, in both parameter conventions | Full cyclic wreath group, with exact cyclotomic constants over any stated coefficient subfield of the complex numbers. |
| Meixner, integer shapes one through six | Every degree, every complex shift and both independent powers | Complete norm-index action and exact radical constants. The direct degree-one zero-shift polynomial can factor, and the factor count is retained. |
| Meixner–Pollaczek | Every positive shape, every angular power, every coordinate power and every real shift | Full cyclic wreath group over the angular function field. The two excluded complex shifts are exactly the two Meixner norm origins under the affine identification. |
| Continuous dual Hahn | Fifty-six complete rational fixed-sum lines, plus the exact denominator-restricted part of the sum-two line | Symmetric seed and full cyclic power groups except for the explicitly split quadratic. Positive solved pairs admit the stated native/shifted powers and Morse extensions. |
| Wilson | Every positive fixed pair, every degree and both independent parameter powers | Full cyclic wreath groups for native and grid-shifted coordinate powers; full symmetric wreath groups for the stated fixed Morse families. The nonreal-critical-value addendum retains its nonintegral shape-difference hypothesis. |

For a degree-`n` seed followed by a coordinate power `d`, “full semilinear wreath group” means

\[
C_d^n\rtimes\bigl(S_n\times(\mathbb Z/d\mathbb Z)^\times\bigr),
\]

acting by `(i,j) -> (sigma(i),u j+v_i)`. Its geometric subgroup is `C_d wr S_n`, and its exact algebraic constant field in the rational cases is `Q(zeta_d)`. The Morse group `S_m wr S_n` is a different action, and its arithmetic and geometric groups agree for rational fixed data in the stated theorems.

## Proof audit

### Signed weighted-divisor polynomials

For

\[
F_{s,a,b}(X)=abX^{2s-1}-bX^{s-1}-aX+1,
\]

the reciprocal polynomial has a degree-`2s-2` Eisenstein local factor and one unit root at a prime dividing `b`. This establishes the irreducibility mechanism and a transitive point stabilizer without imposing a tame-ramification assumption. A prime divisor of `a` supplies the prime cycle needed for Jordan's alternating-containment theorem when `s >= 5`. The input-power irreducibility follows separately from a valuation-one root and the degree tower, and in fact works for every odd integer step at least three.

The radical calculation is not inferred from a generic polynomial theorem. The proofs exclude nonconstant radical relations through the appropriate root-stabilizer descent, then compute the remaining norm radical and its intersection with the seed/cyclotomic fields. The quintic proof also treats the remaining wild pairs with exact residue certificates. The three conductors attached to the square classes of the discriminant, the norm `−ab`, and their product all remain in the public formula. Omitting the mixed character would give an incorrect group in some cases.

The structural supplement explicitly permits a square discriminant for an arbitrary signed prime-step pair. Therefore the formula is an exact classification even where the source does not prove uniform nonsquareness. The example `s=5,b=−2` is not promoted to a universal `S_9` family. Conversely, the complete signed `s=7` sector is retained as a consequence inside the single unbounded prime-step record.

### Positive q-families

The local arguments distinguish a cluster of roots approaching zero from roots escaping to infinity. A simple zero of the appropriate endpoint coefficient yields a pure cycle; a private simple zero or pole then supplies one independent radical coordinate. Conjugation under the symmetric seed group produces the full Kummer kernel.

Parameter powers require a separate disjointness argument. Each family checks an unramified endpoint or a private branch away from the ramification locus of the power cover. A statement about a coordinate power alone is not silently extended to parameter powers.

The q-Hahn proof separately handles `N < 2n−1`: its reduced fiber contains a finite grid and a smaller q-Hahn polynomial. The shift `B=aq` uses the dedicated private-zero argument and does not rely on the strict-inequality private-pole argument. Both points are necessary for the stated whole-cutoff theorem.

The ordinary q-Charlier and q-Laguerre results follow from exact finite-sum transformations to Wall at inverse base. Their source definitions were checked against Koekoek–Swarttouw. For q-Laguerre, the algebraic parameter is `z=q^(−alpha)`, which remains transcendental; the statement is not about all fixed numerical values of `alpha`.

### Meixner and Meixner–Pollaczek

The positive-shape seed proof establishes its first simple collision analytically and proves the required group action. The numerical collision and integral evaluations are only diagnostics. They are not used to pass from finitely many shapes to all positive real shapes.

For nonexceptional complex shifts, the audit checked the Coxeter-lift descent, smooth plane-curve and bounded-pole arguments, the falling-factorial critical-value obstruction, and the exclusion of a norm/discriminant square relation. The low-degree resultant certificates are polynomial identities in the shape and shift, not tests of finitely many parameter values.

The two distinguished shifts have a genuine norm obstruction. Their geometric action has the condition `sum(v_i)=0 mod J`, rather than automatically being the full wreath product. For arbitrary positive shapes the stated restriction `n <= 4` or `gcd(n,d,6)=1` is retained. The six integer shapes remove that restriction by the upper-half-prime lemma plus the finite exact perfect-power-fiber certificates.

At direct degree one and zero shift, `g=gcd(d,r)` geometric factors have degree `d/g`; arithmetic factorization is governed by the corresponding constant binomial. This exception is visible in the catalogue outcome, rather than hidden behind a universal irreducibility badge.

For rational data at the two native origins and direct shift `B=−a`, the explicit arithmetic supplement allows arbitrary nonzero rational scales. Its constant field is `Q(zeta_d,(a)_n^(1/J))`. Its index-two exception is determined by the quadratic conductor and translation parity; no extra sign condition on the seed permutation is inserted.

The Meixner–Pollaczek corollary is a direct affine transport with `a=2 lambda` and Meixner shift `−lambda−iB`. Thus its two exceptional complex shifts are `B=±i lambda`, while every real shift is permitted. The edition makes only the stated geometric assertion over `C(T)`; a change of coordinates involving `i` is not treated as a proof over `Q(T)`.

### Continuous dual Hahn and Wilson

The source abbreviation “Hahn” in these sections means **continuous dual Hahn**. It has been expanded in the edited text. Classical Hahn, continuous Hahn and q-Hahn have their own definitions and remain separate families.

The continuous dual Hahn seed proof uses an unramified Laguerre limit and a rational split fiber. The latter establishes regularity, allowing the arithmetic slope group to give geometric information. The split quadratic at `n=2,{a,c}={11/8,−1/8}` is retained with its two exact factors and their product action.

The initial fifty-four sum lines, two fractional supplements and the sum-two theorem are separate proofs with a clear dependency chain. The sum-two denominator condition excludes primes `p >= 19` congruent to three modulo four from the reduced denominator of `a`; it allows powers of `3,7,11`. The positive-pair theorem consequently covers all positive rational pairs on the fifty-six completed lines and the specified denominator-restricted part of the sum-two line. It does not claim the whole positive sum-two line.

The universal discriminant certificates reconstruct two necessary coefficients for a hypothetical formal square root. Their degree bounds, nonvanishing leading terms and Bezout identities make the statements universal in the shape parameter. The elementary replay reconstructs all thirteen certificates independently using recurrence and Sylvester arithmetic. The evaluations used with a proved degree bound are exact polynomial reconstruction, not a sampled-shape argument.

The level and private-zero lemmas for positive continuous dual Hahn pairs do not themselves assume a symmetric seed. This matters in the Wilson limit argument: Wilson's seed theorem covers every positive fixed pair without inheriting the continuous dual Hahn fixed-sum restrictions. Its private branch gives a transposition in precisely one composition block, and the unramified projection proves the full block stabilizer needed to generate independent symmetric groups.

The real Morse theorem requires a largest real critical value in the displayed interval. The parameter-power extension requires that value to be nonpositive. The explicit `H_m` family satisfies that condition in every degree. The generic-translation theorem retains an independent `h`. The complex Wilson addendum keeps `a−c` nonintegral; its all-parameter-power conclusion is stated for `X^m+X`, `m >= 3`, rather than every complex Morse polynomial.

## Primary literature and corrections

| Source | Checked use |
| --- | --- |
| [Koekoek–Swarttouw, Delft report 98-17 (1998)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf) | Wilson §1.1, continuous dual Hahn §1.3, Meixner–Pollaczek §1.7, Meixner §1.9; q-Hahn §3.6, little q-Jacobi §3.12, Wall §3.20, q-Laguerre §3.21 and q-Charlier §3.23. |
| [NIST DLMF §18.20](https://dlmf.nist.gov/18.20), [§18.25](https://dlmf.nist.gov/18.25) | Hypergeometric normalizations and the positive-parameter orthogonality inputs. These references are not cited as proofs of the new Galois classifications. |
| [Laishram (2014)](https://hrj.episciences.org/1317/pdf) | Theorem 1.1 and Lemma 2.3. The printed theorem omits the cyclic cubic at `(alpha,n)=(-2/3,3)`. The supplement checks the cubic directly: discriminant `784`, and irreducibility modulo five after integral scaling. |
| [Laishram–Nair–Shorey (2020), author version](https://arxiv.org/pdf/1901.01072) | Theorem 2, the half-integral Laguerre range and its cubic exception. The proof deals with the exceptional slope separately. |
| [Breusch (1932)](https://doi.org/10.1007/BF01180606), [original GDZ volume](https://gdz.sub.uni-goettingen.de/id/PPN266833020_0034) | Original scan p.505 explicitly states the four progression ranges for `x >= 7`; p.526 handles the remaining finite interval. Both scan pages were inspected directly. |
| [Sondow (2009)](https://arxiv.org/abs/0907.5232) | The exact Ramanujan-prime values `R_2=11`, `R_3=17`, as used in the six-shape prime-selection proof. |
| [Jones (2014)](https://arxiv.org/pdf/1209.5169) | Theorem 1.1, the classical prime-cycle criterion used after primitivity has been proved. |
| [Milne, Fields and Galois Theory v5.10](https://www.jmilne.org/math/CourseNotes/FT.pdf) | Theorem 5.30 and Remark 5.32, pp.75–76: Kummer theory and radical relations. |
| [Milne, Class Field Theory v4.03](https://www.jmilne.org/math/CourseNotes/CFT.pdf) | Chapter V, Example 3.11 and conductor discussion, pp.158–159: quadratic cyclotomic containment. |
| [Sharifi, Group and Galois Cohomology §2.5](https://www.math.ucla.edu/~sharifi/notes/groupcoh-ch02.html) | Proposition 2.5.10 for the inflation–restriction consequence, and Theorem 2.5.13 with Remark 2.5.14 for Kummer duality and its pairing. These locators are distinguished explicitly. |

## Verification, provenance and publication checks

All **13** replay jobs, including the separately labeled numerical diagnostic job, passed with the pinned package versions. The twelve default jobs reconstruct the exceptional certificates and the source identities; the optional thirteenth also evaluates several analytic examples numerically. The complete log is [verification-report.json](../../scripts/complete_families_20261213/verification-report.json).

Each original verifier runs in its own temporary copy, so a generating program cannot overwrite a retained certificate before its independent replay. All **70 original source/certificate assets** pass their archive-byte SHA-256 checks, and every proof hash in the source scope manifest agrees. The original TeX is retained unchanged. The edited HTML is reproducible with the retained renderer, with explicit cross-note theorem, lemma and equation links.

The initial strict KaTeX pass checked every new formula. The builder's stronger delimiter scan then caught one nested inline math switch inside a TeX text box; the renderer now converts it to equivalent adjacent text/math fragments. All twenty-two proof files pass the builder's balanced-delimiter scan. Descriptive cross-note links replace ambiguous references such as two separately numbered “Theorem 1” labels.

A subsequent source-to-display reread found a distinct conversion defect in the signed quintic Kummer degree equation: Pandoc 3.1.11.1 consumed the initial `[M(\beta_1,\ldots,\beta_4):M]` as an optional argument to the `equation` environment, leaving only `=u^4`. The renderer now inserts an empty math group before such a bracket in memory, restoring the complete field degree without changing any retained original source. A scan of all 22 notes found six displays beginning with a bracketed field degree; this quintic equation was the only damaged one. The renderer and the Pandoc-free `verify.py --check-sources` path now compare each of those source expressions with its corresponding output display, so a syntactically valid omission is a failing source-fidelity check. Removing the field-degree prefix in memory was separately confirmed to trigger that check.

Run the commands in the [replay README](../../scripts/complete_families_20261213/README.md) for source fidelity, complete certificate reconstruction, deterministic editorial reproduction, and the repository build/link checks. Full-site build and publication verification are performed by the integration workflow; this review does not infer publication success from the local proof checks.
