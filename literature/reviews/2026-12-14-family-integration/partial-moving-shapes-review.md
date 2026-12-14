# Independent review: rational moving shapes and complete Krawtchouk powers

Date: 14 December 2026.

Reviewed against the actual TeX and proof sources in `Galois_partial_completions_2026-12-14`, the retained strict-cutoff proof, and the public HTML/JSON edition applied to Atlas baseline `a56765ba3ac82ad14179f15a36c8af72f97e5ebf`.

## Verdict and exact scope

The arguments support the stated rational-shape Laguerre, Jacobi and generalized Bessel theorems, the complete saturated Krawtchouk theorem, and the resulting complete fixed-cutoff coordinate-power classification. I found no substantive mathematical counterexample or missing case within these domains. The degree and fixed-parameter restrictions remain essential. These are complete scoped results, not resolutions of every encompassing catalogue family.

| Result | Reviewed domain | Verdict |
|---|---|---|
| Laguerre | `n ≥ 6`, `d ≥ 1`, real `B ≥ 0`, nonzero complex scale, every nonconstant rational shape | Full geometric wreath group and exact arithmetic constants supported |
| Jacobi | `n ≥ 4`, `α ∉ {−1,…,2−2n}`, every endpoint power and nonconstant rational shape | Full wreath group supported, including degrees four and five |
| Singular Jacobi | `1 ≤ s ≤ n`, residual `m=n−s` equal to zero or at least four | Exact zero multiplicity and complete moving-factor group supported |
| Generalized Bessel | `n ≥ 6`, arbitrary nonzero fixed scales, every coordinate power and nonconstant rational shape | Exact reversal to Laguerre supported |
| Saturated Krawtchouk | `N=n ≥ 2`, every complex shift, both positive powers, both parameter conventions | Complete norm-index and arithmetic-action table supported |
| Original fixed-cutoff row | Fixed integers `N ≥ n ≥ 1`, every complex shift and both coordinate powers | Complete, including reducible degree-one boundary |

This review did not audit the new Daubechies or Ihara proofs, which have separate owners. Nor does it independently re-prove every historical claim in the 114-row Partial-scope audit. The integration tests compare each of those rows with its recorded original statuses.

## 1. Rational-shape proof audit

### Genus criterion

The crucial result concerns every nontrivial intermediate field, rather than only the original root curve. In every coset action, a transitive generating collection contributes at least the degree minus one to the sum of permutation indices. Independently choosing representatives is legitimate because the index is a class function.

For `n ≥ 6`, the disjoint collections of cycle lengths `(n,n−1)` and `(n−2,3,2)` really generate the whole wreath group in the pure-colored case. Powers in the first collection give indicator vectors whose difference is a single-coordinate rotation. In the second collection, conjugate two- and three-subset indicators give the same conclusion. When the specified block cycles have arbitrary colors, a private unit rotation in each collection supplies the kernel.

The extra positive contribution is necessary and present. For `n ≥ 7`, the unused rotation and odd four-cycle projection normally generate the group. At `n=6`, the prescribed block signs have product minus one, so the global product-one relation forces a further odd inertia element at another point. Together with the unused rotation it prevents a genus-zero quotient. Thus `2g−2 ≥ −1` implies integral genus at least one. Lüroth then makes the intersection with the rational parameter field trivial; the splitting extension is Galois, so linear disjointness preserves the entire group for every nonconstant rational substitution.

### Laguerre and nonnegative shifts

The negative-integer Laguerre identity gives the stated root clusters. The residual roots are nonzero and simple by the differential equation; the constant coefficient has a simple parameter zero. At zero shift, powering gives a pure colored cycle.

For positive `B`, the monic Charlier identity and the generating-function proof of orthogonality are correct. Positive Poisson weights give distinct positive zeros. The difference equation prevents adjacent positive integer zeros, so at least `floor(n/2)+1 ≥ 4` zeros are private; three suffice. Extra inactive-block colors at collision fibers are allowed by the second genus criterion. The displayed degree-five discriminant pullback prevents a uniform extension of the theorem to degree five.

### Jacobi and the low-degree arguments

The fixed-shape exclusions keep the hypergeometric denominators, residual leading coefficients and endpoint factors nonzero. The disappearing leading coefficients give the required pole cluster. The opposite endpoint factor gives an uncolored cycle, since the power map is unramified over that nonzero endpoint. The two branch-value sets are disjoint under precisely the stated sufficient exclusions.

The special `n=4,5` generating collections are complete. In degree four the unused colored and uncolored transposition classes together normally generate the wreath group. In degree five the second collection has connected block-transposition support and gives the necessary two- and three-subset indicators; the remaining rotation and uncolored four-cycle supply the positive contribution. The `d=1` cases remain valid with trivial rotations.

The cubic example gives the discriminant quadratic field and the resulting `A_3` group, so the threshold four matters. The singular identity contains its exact nonzero scalar. Evaluation of its moving factor at zero gives a nonzero binomial coefficient, proving exact multiplicity `ds`. The residual indices one through three are explicitly excluded. At residual index zero the group is trivial and the constants are the base field.

### Bessel and arithmetic constants

The generalized Bessel coefficient identity is exact. Reversal transfers the splitting field and irreducibility to zero-shift Laguerre with shape `1−2n−R(t)`. Its constant term one prevents a spurious zero root.

For all three families, within-block root ratios exhibit the roots of unity. The semilinear wreath action bounds the arithmetic group above, while the full geometric group and the exhibited cyclotomic constants attain that bound. Hence the arithmetic action and the absence of further constants both follow over every stated coefficient subfield of `C`.

## 2. Saturated Krawtchouk proof audit

### Seed group and simple transposition

Eisenstein in the parameter variable at spectral prime `Y=0` gives irreducibility. The parameter differential equation excludes other affine singularities, and the endpoint fibers are simple. The highest homogeneous form is a truncated exponential with distinct nonzero roots, giving a smooth plane curve with simple poles of both coordinates at infinity.

The bounded-poles lemma is valid: normality gives an affine polynomial representative; if its least total degree is too large, its leading form vanishes at every infinity point and allows subtraction of a multiple of the defining equation to reduce that degree.

The orbital-sum argument proves double transitivity uniformly. Only the highest-labelled root has nonzero first derivative at the split zero fiber. Applied to an orbital incidence matrix, that derivative forces every off-diagonal entry in the relevant column to be one.

The negative-probability construction genuinely produces one double root with all other roots simple. Logarithmic convexity produces the top double root. The difference equation supplies two roots in each lower allowed interval; together with the negative root in odd degree these exhaust the total degree. Thus the inertia is one transposition, not a product of simultaneous transpositions. Double transitivity gives `S_n` in every degree at least two.

### Square and cube obstructions

The new square/cube argument closes the previously restricted saturated theorem. The local trace lemma correctly retains only Laurent exponents divisible by the ramification index.

For an interior square twist, endpoint valuations force the prime to divide the shift and its complement. Unless the normalized base twist has degree one, the trace vanishes at infinity. Its zero-fiber value cannot vanish: positive and negative spectral values separate into real and imaginary radical sums, and prime isolation via a Kummer automorphism proves the required nonvanishing. In degree one, bounded poles give a linear function satisfying a nonzero quadratic equation on a curve of degree at least four, a contradiction.

For a cubic twist, writing the base factor as `H1 H2^2` makes the adjusted trace of `H2 w^2` regular. At the zero fiber its coefficients are one or two cube roots of unity; such coefficients cannot vanish, and prime isolation applies again. The infinity order leaves only `2 deg(H1)+deg(H2)=2`. Both remaining possibilities give a nonzero cubic equation on a curve of degree at least six. This proves the twist obstruction without asserting the unnecessary stronger claim that no isolated square or cube fiber exists.

### Descent, norm relations and parameter covers

The ratio-descent proof handles the central-extension issue. For odd primes, normalized involutory lifts satisfy the Coxeter relations. At two, disjoint transpositions have a common fixed block for `n≥5`; `n=3` has no disjoint relation. The special `n=4` case uses actual inertia at a simple branch with unit radicands. The point-stabilizer character is then removed by a trivial or sign eigenvector. No unsupported splitting claim is needed.

For primes at least five, a twist would force a perfect-prime-power spectral fiber. The difference equation excludes adjacent and distance-two multiple roots. Mason's inequality for the resulting coprime summands gives the impossible degree inequality. The transposition-difference and Bézout argument therefore excludes every nondiagonal Kummer relation, including higher prime-power relations.

The only remaining relations are the explicit product norm. The endpoint valuations agree with the claimed relation count. Finite inertia away from the two endpoints normally generates the zero-total-rotation subgroup, identifying the cyclic quotient where a parameter-cover intersection can occur. This yields the distinct exact indices

\[
J_{\rm direct}=\gcd(d,j,b(n-j)),\qquad
J_{\rm transformed}=\gcd(d,n,b(n-j)).
\]

The direct constant is `n! (−1)^j D^(n−j)/A^n`; the transformed constant is `n! D^(n−j)/A^n`. Their signs agree with the transformed norms. The product radical and roots of unity are visible in the splitting field; comparison of the geometric order with the semilinear upper bound proves exact constants and every permitted arithmetic action. Augmentation rotations retain transitivity even at nontrivial norm index.

### Other shifts and the inherited strict-cutoff input

The nongrid plane-curve argument and odd-degree critical-value comparison exclude ratio obstructions. The only possible diagonal obstruction is the sign quadratic field. Reflection forces its central-shift candidate, a grid point in the saturated even-degree case. Degrees two through four have exact private-place certificates.

The endpoint trace proof is correct. In its final plane-curve step, dependent linear forms give a reducible binary homogeneous form; independent forms give a singular point. The separate rational parametrization treats degree two, which is outside the descent lemma requiring degree at least three.

I read the retained strict-cutoff proof, rather than relying only on its citation. For `N>n`, its Jacobi-matrix recurrence gives real simple roots for `0<p<1`, and the root intervals `(i,N−n+1+i)` cover `(0,N)`. This supplies private places at all interior real shifts, including every endpoint-grid exception and the possible central norm obstruction. The retained nongrid argument covers the remaining complex shifts. Both parameter powers preserve the necessary private places or are disjoint by endpoint ramification.

At degree one and zero direct shift, the `g=gcd(d,b)` geometric factors share one splitting field with group `C_(d/g)`. They do not contribute independent cyclic factors. The arithmetic lifting rule from the irreducible factors of `Z^g−ND/A` is correct. In the transformed convention, simple poles force irreducibility for every shift.

## 3. Primary literature checks

- **Hajir–Wong (2006), Lemma 14 and Proposition 5(a):** the original paper gives sign-quotient genus `floor((n−2)/4)` and the needed other intermediate-field genus bounds. Lüroth already yields unpowered rational Laguerre preservation for `n≥6`. The public text correctly credits this antecedent and avoids a priority claim. <https://www.numdam.org/item/10.5802/aif.2208.pdf>
- **Koekoek–Swarttouw (1998), §1.10:** equations (1.10.1), (1.10.4), (1.10.5) agree with the Krawtchouk normalization, monic recurrence and difference equation. <https://tudelft.roelofkoekoek.nl/documents/as98.pdf>
- **NIST DLMF §§18.5, 18.8, 18.22:** the standard normalization and differential/difference equation conventions agree with the direct computations. <https://dlmf.nist.gov/18.5>, <https://dlmf.nist.gov/18.8>, <https://dlmf.nist.gov/18.22>
- **Cullinan–Hajir–Sell (2009), Theorem 1.1:** their fixed first shape `−n−1` lies outside the present Jacobi range. The new public comparison explicitly separates that locus and independently checks the connecting identity. This is context, not a new proof input. <https://www.numdam.org/item/JTNB_2009__21_1_97_0.pdf>
- **Cullinan (2022), §1.1 and Conjecture 1.2.6:** fixed binary probability with a varying cutoff and rational specializations is a different problem from the present fixed-cutoff, variable-probability theorem. The new public note now makes the distinction explicit. <https://arxiv.org/html/2212.07539v1>

## 4. Exact verification and integration tests

After reading its code, I independently replayed `verify_nongrid_small_degrees.py` in a scratch copy. It reconstructed the retained general-shape degree-two, -three and -four remainder/resultant certificates and checked every removed factor is nonzero at admissible shapes. The exact resultant gcds were

\[
a(a+1),\qquad a^{16}(a+1)^3,\qquad a^{81}(a+1)^{25}(a+2)^3.
\]

This independently closes the strict-cutoff small-degree dependency.

The independent `verify_boundary_cases.py` imports no supplied verifiers. It checks the quadratic parametrization, 408 quadratic modular relation modules, four degree-one arithmetic factorizations over `Q(t)`, and the Jacobi literature identity in degrees one through eight. For example, `X^12−4t^8` has four geometric cubic factors sharing a cyclic extension of order three, but its two arithmetic factors are `X^6−2t^4` and `X^6+2t^4`. The script and JSON output are in `reviews/partial-independent-checks/`.

Root separately reported all five new supplied exact scripts passed. That is a separate execution report; I did not duplicate those runs. These finite checks support, rather than replace, the all-degree arguments.

Added `scripts/partial-completions-edition.test.mjs`, using the existing text-based catalogue reader without a large catalogue DOM. Its nine tests protect the ten new complete records, both statuses of all 114 original Partial rows, the degree-one Krawtchouk boundary, both saturated indices/constants, rational-shape thresholds, exact singular Jacobi scope, dyadic versus all-index Daubechies scope, concise accurate highlights, and family ownership/anchors. Syntax validation passed; post-build execution belongs to root's integration run.

## 5. Public-edition changes

| Files | Change | Reason |
|---|---|---|
| `jacobi-all-rational-shapes.html` and `.json` | Added Cullinan–Hajir–Sell 2009 and its distinct fixed-shape locus | Correct literature context and explicit limitation |
| `saturated-krawtchouk-all-shifts.html` and `.json` | Added Cullinan 2022's different varying-cutoff problem | Prevents a generic classification being mistaken for a specialization result |
| `saturated-krawtchouk-all-shifts.html` | Made the Koekoek and Milne URLs clickable | Usable primary-source navigation |
| `content/family-highlights.json` | Shortened five new summaries to approximately 122–151 words each, preserving IDs and anchors | Readable first-glance results |
| Jacobi highlight in that registry | Restricted its irreducibility sentence to the nonsingular polynomial; separately stated singular `X^{ds}` factorization | Corrected misleading combined summary wording |
| `scripts/partial-completions-edition.test.mjs` | Added nine regression tests | Protect mathematical scope and publication ownership |

The exact contextual HTML/JSON diffs and supplied/public SHA256 hashes are saved in `reviews/partial-contextual-source-edits.patch` and `.json`. No theorem hypothesis, group formula or proof factorization was changed. An initial suspected dependent/independent typo was withdrawn after direct rereading: both supplied TeX and public HTML already have the correct alternatives.
