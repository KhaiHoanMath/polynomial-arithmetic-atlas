# Independent audit: Wilson isolated poles and rational substitutions

Auditor: basic-hypergeometric research agent, 13 December 2026.

Reviewed the complete source
`/tmp/atlas-round3/wilson_poles/wilson_all_shifts_rational_parameters.tex`.

**Finding: no mathematical gap found.**

1. The degree-loss specialization is valid under the stated full shape domain. After ordering `a<=c`, the grid specialization has nonzero coefficient because every factor of `(a-c-n+j)_(n-j)` is strictly negative. Distinctness of grid points follows from `a>-1/2`. The Newton substitution gives the claimed pure cycle, including the degree-one boundary.
2. The seed has the full symmetric group; its primitive coefficient content and its degree in the dual parameter `d` are justified. The dual splitting polynomial reduces at `Y=infinity` to a product with distinct roots already in `C(b)`, so its full Galois closure is unramified there.
3. The intersection of the map splitting field and the dual Galois closure is Galois and unramified at infinity. Condition (N) therefore forces trivial intersection. Restriction from the full composition block stabilizer to the map splitting field over one seed root is surjective, giving the required full internal `H` action.
4. At `T=1-n`, only one seed root has a simple pole; the finite roots avoid every fixed finite branch value. The resulting inertia is supported in one block. Conjugation by the block stabilizer and (N) produce that whole copy of `H`; seed transitivity gives all copies independently.
5. The second diagonal degree-loss line contributes a seed transposition, so the two line inertia groups normally generate `H wr S_n`. The Galois closures of arbitrary separate rational maps in `b` and `d` are unramified at generic points of both diagonal lines. Thus the field-intersection argument preserves the full group for every allowed pair of rational parameter changes.
6. Each map splitting field embeds in the composition field, showing the common constant field `K` is visible. Matching the full geometric degree with the exact semilinear upper bound proves that no additional arithmetic constants occur and every listed permutation occurs; this does not assume a splitting of the map's arithmetic extension.
7. The even-degree Morse corollary follows because its map group is `S_e` and an even-length cycle normally generates `S_e`. The stated odd-degree exclusion from this criterion is correct.

The theorem keeps both parameter variables independent, and no numerical-specialization claim is made. The exact verifier is diagnostic; the proof is uniform in all degrees and parameters in the stated domain.
