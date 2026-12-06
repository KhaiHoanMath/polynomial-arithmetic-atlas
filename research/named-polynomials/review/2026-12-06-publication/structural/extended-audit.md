# Extended structural audit: chapters 44–46 and a geometric Hermite extension

Date: 6 December 2026. This is a mathematical and source audit for the public revision. It is not a claim of journal peer review or historical priority.

## Conclusions

The stated theorems in chapters 44–46 survive the critical checks below. No status downgrade is indicated. Their contribution is a systematic collection of generic-parameter Galois deductions from named classical polynomial identities. The source definitions, recurrence formulas, and established limits must retain their original attribution. No historical-first claim is justified by the searches completed in this review.

A further multiple-Hermite geometric criterion has been proved, independently checked by a second reviewer in this session, and integrated in the replacement `43-multiple-orthogonal.md`. It leaves the catalogue family's overall group status **Partial**. Its proof is also available separately as `multiple-hermite-geometric-criterion.md`.

## Gončarov

The monodromy proof correctly uses the point stabilizer after adjoining the root a of F(X)−T, rather than incorrectly retaining S_n after that base change. The specialized residual has degree n−1 and remains separable over the one-variable function field. Generic residual coefficients are polynomial in the nodes: the triangular defining equations only divide by nonzero integers. Thus good specialization applies.

In the second proof, the n−1 chosen derivative roots really are independent coordinates: the triangular equations recover the n−1 free coefficients and the extension is finite. The repeated-root witness X(X−1)²∏(X−l) has exactly one double root and all other roots simple; its first derivative has n−1 distinct real roots, and every higher derivative is simple by Rolle. Therefore the derivative splitting fields are unramified on the generic residual-discriminant divisor. Their common normal intersection with the residual splitting field is killed by a transposition and is trivial. The two proofs agree.

The statements at n=1 and n=2 are separate and correct. No unit polynomial is being called irreducible. The arithmetic-progression specialization is a reducible/nonseparable boundary, not a contradiction to the independent-node theorem.

Primary source opened: Kung–Yan, JCTA 102 (2003), 16–37, DOI 10.1016/S0097-3165(03)00009-8. The author-hosted published PDF supplies §3, definition p.22, identities p.23, progression p.24. The DOI resolver itself errored; the matching published PDF was available. Stacks Tag 0EXQ, Lemma 15.113.8 was reopened and confirms the unramified compositum/subextension step.

## Little and big minus-one Jacobi

The bidiagonal product formula was checked directly from the eigenoperator. In odd degree, at alpha=−n only eta_n vanishes and no denominator vanishes over the residue field with beta independent; the constant coefficient has valuation one. In even degree, at alpha+beta=−n−2 only the denominator indexed by j=1 vanishes. The reciprocal zero cluster has degree n−1, and its constant coefficient has valuation one after separating the simple nonzero root. Tame inertia therefore has the stated cycle type. The embedded signed group supplies the remaining transitivity and transposition arguments.

The quadratic change beta=2/t² shrinks the generic group; this is the correct direction for a lower-bound proof. Its normalized limit retains the independent Laguerre parameter. The odd-degree zero root is simple. The big-family c=0 specialization interchanges alpha and beta, as both the published recurrence and weight confirm.

The generic scope matters concretely: at alpha=−1 the little family has a forced X factor. The theorem does not imply irreducibility at every rational parameter pair.

Sources reopened: arXiv:1011.1669v3, (2.8), (2.12)–(2.16), printed pp.4–5; arXiv:1011.1429v3, (2.18)–(2.22), printed p.4, and the paragraph after (4.9), printed p.10. These match the journal DOI records already listed.

## Bannai–Ito and complementary Bannai–Ito

The normalized Bannai–Ito operator at r2=0 has no hidden parameter denominator: reflection differences cancel X and 2X+1, and the coefficient-solving denominators are eigenvalue differences. After the stated substitution, the only 1/h terms cancel into a polynomial difference quotient. The rescaled eigenvalues are independent of h and pairwise distinct over Q(alpha,beta), so normalized eigenpolynomial coefficients are regular at h=0. The limit is the classical little minus-one operator, with exactly the factor −4 used in the note.

The complementary representation is Wilson in −X², with an invertible affine parameter change. The leading hypergeometric term gives the monic prefactor (a+b)_m(a+c)_m(a+d)_m/(m+a+b+c+d−1)_m. This is now included explicitly, avoiding the source's repeated r1 typo after (5.19). Both regular limiting steps retain a free Laguerre parameter. The geometric signed-group lower bound is valid over algebraically closed constants, where the change X↦iX is available. Arithmetic equality follows from the paired-root upper bound. For odd degree, residual irreducibility excludes coincidence with the displayed rational root.

Source reopened: arXiv:1106.3512v2, (2.11)–(2.13), printed p.6; (5.18)–(5.20), pp.18–19; §11, (11.1)–(11.6), pp.31–32. The alias nonsymmetric Wilson is a separate published identification, Genest–Vinet–Zhedanov, Proc. AMS 144 (2016), 5217–5226, DOI 10.1090/proc/13141. Its DOI resolver errored in this pass; the AMS search record and the earlier source audit identify it. No Galois theorem is attributed to that alias paper.

## Chihara, generalized Gegenbauer and dual minus-one Hahn

The monic shifted Jacobi formula matches SIGMA 10 (2014), 038, Definition3.1/(3.5), printed p.6. The gamma=0 identification is §7.1, p.14. The beta=t^−2 degeneration is regular term by term and retains the free Laguerre parameter; the extra rational odd root cannot collide generically with the residual.

For dual minus-one Hahn, all four table rows match arXiv:1108.0132, (4.6)–(4.9), printed pp.7–8. Each affine parameter map is invertible. The prefactor 16^m(b)_m(c)_m is correct. The preprint labels the odd-degree expression (4.9) with 2m; its explicit linear factor makes the intended degree2m+1 unambiguous, and the recurrence confirms it. Continuing the two formulas separately in independent N is legitimate. It does not imply the same group for every integer cutoff: the boundary polynomial on a finite grid is a product of grid factors.

## Pollaczek types 2 and 3

DLMF §18.35 and Charris–Ismail–Monsalve (5.35), printed p.257, agree with the monic recurrence. Restricting first to b=lambda+a leaves the coefficient denominators nonzero generically. The t^−1 substitution and affine variable change give the displayed regular recurrence at t=0. Its Laguerre parameter2lambda−1 remains independent, and the shift2Y+2lambda is correct. The good limit proves separability on the preceding restriction and yields S_n by specialization. The type3 c=0 specialization is regular. The fixed-lambda type1 case is correctly excluded.

A concrete scope check is b=0: the recurrence then has parity, so odd degrees have a root0 and even degrees have paired roots. Thus no all-parameter S_n assertion can be inferred.

## Further multiple-Hermite criterion

For odd N, let m,n be sums of two nonempty parts of the multi-index. If

C = N! floor(m/2)! floor(n/2)! / (floor(N/2)! m! n!)

is nonsquare in Q, the geometric group is S_N. The established arithmetic group is S_N. If the geometric group were inside A_N, the generic discriminant would be a square over algebraically closed constants and hence c times the square of a rational polynomial. At the two-cluster specialization, its constant term is disc(h_N); its degree is2mn and leading coefficient disc(h_m)disc(h_n). The ratio would be a rational square, but its squareclass is exactly C. The leading sign and scalar follow from squared cross-cluster differences, which contribute u^(2mn). Normality gives geometric S_N; N=3 is explicitly covered by the normal subgroups1,A3,S3.

The square-root descent was checked by factor exponents, not an undefined multivariate monic normalization. The Hermite discriminant formula is classical and is derived directly from the recurrence in the note. The new contribution is its application to the independent-center family. This proves, in particular, geometric S_N whenever some entry is2 and odd N is nonsquare. It is a sufficient criterion, not a characterization.

Exact independent checks in `verify_hermite_geometric_criterion.py` passed for all20 two-center splits of total degree2 through9: the Hermite discriminant, two-cluster degree and leading coefficient, value at0, and squareclass comparison all agree. This range checks normalizations only; the all-degree theorem is proved by the argument above. A separate second mathematical review found no gap.

## Files to integrate

- Complete replacement chapters: `43-multiple-orthogonal.md` (now includes the new criterion), `44-goncarov.md`, `45-minus-one.md`, `46-named-continuations.md`.
- Updated `structural-notes.patch` for13,30,43; `extended-notes.patch` for44–46.
- Updated `family-updates.json` and `contribution-scope.json`; eight further contribution records in `extended-contribution-scope.json`.
- Optional standalone theorem note and its exact verification program/report.

Do not publish downloaded third-party PDFs or extraction files from this working directory. The proof notes link to the primary sources instead.
