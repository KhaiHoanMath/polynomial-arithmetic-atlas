# Structural proof review for the public edition

6 December 2026. Scope: the Heun–Stieltjes section of Chapter 30, the Adler–Moser section of Chapter 13, and the multiple-Hermite section of Chapter 43.

## Result

The stated theorems survive this independent review. No gap was found in the uniform arguments listed below. The review is mathematical and computational checking, not formal verification or peer review. The replacement chapters retain all unrelated sections unchanged.

Authorship is stated as **“Contribution in these notes — Khai-Hoan Nguyen-Dang.”** This records the authorship of the supplied arguments. An absolute claim to the first proof in the literature is not established by the searches performed here. The companion contributions and the classical inputs are recorded separately in `contribution-scope.json`.

## Heun–Stieltjes

The coefficient field is now stated explicitly as `k(t,b0,b1,b2)`, for `k=Q` or its algebraic closure. The accessory, marked-root, and complete-root statements have distinct base fields. The internal-sign condition in odd degree is defined explicitly; it is not a claim that every permutation of the complete root set is even.

The proof was checked at the following points.

1. The tridiagonal degeneration gives individually isolated adjacent accessory transpositions. Other colliding pairs have different eigenvalue clusters and do not contribute at the selected simple branch value.
2. The Jacobi degeneration has a simple marked accessory eigenvalue. The monic eigenvector coefficients remain regular there. The Jacobi cycles of lengths `n`, `n-1`, and `2` give the claimed marked-root group.
3. At the residue divisor for multiplicity `k`, exactly `n-k+1` eigenpolynomials have a `k`-fold root, and their local constant coefficient has valuation one. This justifies the simultaneous `k`-cycles, including the isolated `n`-cycle.
4. The normal closure of that isolated cycle gives an independent copy of `S_n` for even `n`, and of `A_n` for odd `n`. The two-block sign vector gives the full even-sum sign space in odd degree.
5. The product of monic discriminants has no divisorial support beyond the residue and degree-loss divisors. Reversal at infinity preserves discriminant parity. The valuation `(k-1)(n-k+1)` is even for odd `n`.
6. At `Q=x^3-x`, `B=Q'`, the simple accessory spectrum pairs under negation. The paired discriminants are equal, and the product of one value per pair is rational. This determines the remaining rational square class.
7. The third-derivative perturbation separates the simultaneous double-root collisions: its tangent slopes are distinguished by the simple accessory eigenvalues. It therefore supplies a transposition in one block alone.
8. Descending from a marked cubic to an unrestricted cubic introduces no extra quadratic sign: the discriminant-product valuation is zero at the generic cubic-discriminant divisor, while the cubic discriminant has odd valuation.

The higher-order coefficient `theta` is now written explicitly with falling factorials, including the case when the differential order exceeds the polynomial degree. The Shapiro 2026 locator is corrected from the broad introduction to **§3, Lemma 1, pp. 7–8**. His determinant and asymptotic results are not cited as proofs of the companion Galois-group statements.

Primary comparison: Shapiro–Tater, *On spectral polynomials of the Heun equation. I*, §§1–2; Shapiro, arXiv:2607.02700, §3; Holst–Shapiro, *On higher Heine–Stieltjes polynomials*, introduction and definitions. Al-Attas, DOI 10.3934/math.20261476 (17 November 2026), studies a related confluent family and proves a degree-four accessory `S_5` statement. The parameter families differ, so the companion should not claim simply to subsume that theorem.

## Adler–Moser

The monic recurrence has coefficient `2j+1`, as forced by its leading terms and as printed in Clarkson, §2.2, equation (2.9). The publisher and arXiv copies of du Crest de Villeneuve contain a visible `2j-1` typographical inconsistency; the same source lists monic initial polynomials compatible with `2j+1`. The new note cites Clarkson for the recurrence and du Crest de Villeneuve for the independent integration constants.

**Attribution boundary.** Neither of those references is being cited for the root Galois groups. In particular, du Crest de Villeneuve does **not** supply the generic geometric `A_D` classification asserted here. The arithmetic `S_D` / geometric `A_D` theorem is an original theorem in these notes attributed to Khai-Hoan Nguyen-Dang; the search has not established an absolute historical-priority claim. Statements about the differential Galois group of a related differential equation would not by themselves settle this root-permutation problem.

Generic coprimeness and separability were checked before the monodromy induction. Equality of critical values defines an invariant equivalence relation on the roots of the preceding polynomial. Alternating primitivity and the inequality `3T_j>T_(j+1)` force distinct values. Connectedness and finite 3-cycle branching then give the alternating group. Jordan's theorem now has an exact reference to Dixon–Mortimer, Theorem 3.3E.

The signs in the resultant division agree with the stated rational discriminant square class. The modulo-four prime consequence of Cullinan–Hajir is explicitly present on p. 1 for every `x>=7`, so no unstated large numerical threshold is needed. Small indices are treated separately.

The note adds the checked example

`disc(X^6+5aX^3+bX-5a^2)=5^5(b^3+729a^5)^2`.

It also states the immediate constant-field consequence: the algebraic constants in the generic splitting field are exactly `Q(sqrt(Delta_n))`. No assertion is made about every numerical specialization, Yablonskii–Vorob'ev irreducibility, or differential Galois groups.

## Multiple Hermite

The heat-operator representation agrees with the multiple-orthogonality definition. The irreducibility proof uses monicity and the integrally closed parameter ring before specializing all centers. In odd degree a factorization can only have a linear factor; its parameter degree is at most one, and its homogeneous part forces the candidate root to be a center. Coalescing the other centers excludes every such candidate.

The arithmetic group arguments only use separable specialization. For odd total degree, the specialized signed Hermite group fixes one point and is transitive on the others, giving double transitivity in the generic transitive group. Its individual flip yields `S_N`. Balanced two-center indices have the stated pairing upper bound and a matching arithmetic specialization.

For an index equal to one, the Hermite ratio satisfies the stated Riccati identity. At a critical point, its value is nonzero, determines the point uniquely, and gives a nonzero second derivative. All poles, including infinity, are unramified. The resulting simple branch cycles prove the geometric `S_N` statement. This calculation has a classical antecedent in Sawa–Uchida, **Theorem 3.8, equation (3.9), pp. 846–847**, now explicitly cited. The other generic even-degree group cases remain partial.

The Hermite square-coordinate input uses Laishram, Theorem 1.1, only at parameters `±1/2`. A separate printed exception-list omission at `alpha=-2/3, n=3` is irrelevant to these arguments. It should not be propagated into broader summaries of that theorem: the monic cubic has discriminant `784` and group `A_3`.

## Supplementary exact checks

`verify_structural_identities.py` independently differentiates the Heun operators to build their matrices and reconstructs monic eigenpolynomials. It verifies the odd-degree discriminant norms at `n=1,3,5` for two rational parameter tuples, and reproduces the two exact `n=3` values in the higher-order example. It also checks the Hermite heat/pencil/Riccati identities through degree 12 and the first Adler–Moser recurrences and discriminant square classes. The successful output is in `verify_structural_identities.json`.

These finite checks support the algebraic calculations. The general theorems rely on the uniform proofs in the chapters.

## Files suitable for integration

- Complete replacements: `13-special.md`, `30-guide.md`, `43-multiple-orthogonal.md`.
- Equivalent patch: `structural-notes.patch`.
- Attribution and source records: `contribution-scope.json`.
- Two catalogue edits: `family-updates.json` (Sawa–Uchida attribution; corrected Shapiro locator and higher-order outcome).
- Independent checker and report: `verify_structural_identities.py`, `verify_structural_identities.json`.

The downloaded third-party Shapiro PDF and extracted text are research inputs only; they are not proposed for public redistribution in the atlas.
