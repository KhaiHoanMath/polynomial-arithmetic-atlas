# Review of the Galois III continuation

Date: 13 December 2026, Asia/Shanghai.

Input: the uploaded `Galois_III_sources(2).zip`. Its full supplied checksum
list was checked before integration: all 76 listed files matched. The 67
retained component proofs, programs, certificates, source-table snapshots
and requirements are separately hashed in
[`scripts/galois_iii/input-manifest.json`](../../scripts/galois_iii/input-manifest.json).
The public material is prepared as fifteen separate proof notes rather than
one manuscript containing unrelated families.

## Editorial decision and reconciliation with the existing Atlas

The uploaded report's inventory of incomplete catalogue records is not a
complete account of already proved overlapping scopes. Each proposed addition
was therefore compared with the retained family proofs and catalogue.

Eight explicit completed parameter scopes receive new records: all coordinate
powers of uniform-matroid Tutte polynomials; logarithmic Taylor degree
`3 p^e`; Perron coefficient eight; all mixed monomial maps for Carlitz indices
three and four; seven prime-leading shape-two families under all powers;
ordinary Stern offset eleven; and every coprime partner at Jones winding five.
The offset-eleven scope is an explicit Stern specialization of the
prime-leading theorem and is grouped with that parent result, rather than
counted as an independent method.

Four apparent additions required provenance correction:

1. **Uniform-matroid seed.** The existing record already attributes the
   all-rank, all-size arithmetic and geometric symmetric-group theorem to
   Jacob Noel, *Full symmetric Tutte monodromy*, Theorem 1.2, versioned
   [Zenodo DOI 10.5281/zenodo.22857279](https://doi.org/10.5281/zenodo.22857279).
   That attribution is retained. The new seed note is a separate exposition
   of the differential identities and branch argument used for coordinate
   powers. It is not another new completion. The author's
   [research page](https://jacob-noel.com/) confirms the preprint listing;
   the direct Zenodo document was unavailable during this review, so a fresh
   reading of that PDF is not claimed.
2. **Thick cycles.** The Atlas already proves the stronger theorem for every
   positive thickness and every cycle with parallel bundles
   `(m,...,m,mj)`, in
   [the normalized-geometric bundled-cycle theorem](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/normalized-geometric-complete-groups.html#normalized-geometric-tutte).
   The uploaded odd-thickness proof is retained as a supporting alternative.
   Its original suggestion that even thickness remains outside the Atlas
   theorem is removed from the public exposition.
3. **Perron coefficients three, four and five.** Earlier common-divisor
   theorems already cover the stated full fixed-coefficient ranges. These
   notes consolidate them; coefficient eight is the additional completion.
   The broad Perron row retains its earlier common-divisor, prime-degree and
   integral-sextic conclusions.
4. **Multinacci.** The all-degree conclusion was already present. Its new
   ramification proof is a separately linked supporting argument and carries
   no duplicate completion claim.

Broad records for unrestricted Yamamura degrees, arbitrary mixed Carlitz
indices, all prime-leading shapes, unrestricted Perron coefficients and
arbitrary torus-knot windings keep their unresolved status. An exact integer
square test determines an individual alternating or symmetric group without
settling the stronger assertion that the alternating case never occurs.

## Proof review

### Tutte geometry and coordinate powers

The uniform-matroid proof was read through the differential equations,
endpoint evaluations, simple critical points, distinct critical values,
disjoint branch values and the resulting squarefree parameter
discriminant. The Riemann–Hurwitz argument supplies the required absence
of a nontrivial common cover. Regularity is established by the group
comparison; it is not inferred from an arbitrary constant-field extension.

For coordinate powers, the proof separates corank at least two from
corank one. An isolated simple zero gives independent radical classes in
the first range. In corank one, the complete product relation is retained,
including its arithmetic constant and affine character. Rank one at
corank one is treated by the actual cyclotomic factorization of
`X^u+Q^v`. The result concerns function fields over characteristic zero;
it is not a claim about every numerical parameter specialization.

The earlier literature was checked at
[Goodall–Jouve–Sereni, arXiv:2510.05658v1](https://arxiv.org/html/2510.05658v1):
Theorem 4.7 has a sufficiently-large-size condition at fixed rank, and
Theorem 4.9 has its own specified thick-cycle ranges. Neither is cited as
the source of the full coordinate-power theorem. The broader Noel seed
attribution and stronger retained bundled-cycle theorem are explicit.

### Logarithmic Taylor degrees `3 p^e`

The established irreducibility, alternating containment and earlier
discriminant ranges were checked in
[Cullinan–Gajek-Leonard, Integers 25 (2025), A39](https://math.colgate.edu/~integers/z39/z39.pdf).
The article's exact title is *On the Discriminants of Truncated Logarithmic
Polynomials*. Theorem 1 on printed page 3 proves the prime-power case with
an **odd exponent**. Corollary 1 on page 7 explicitly distinguishes odd
exponents from even ones; it does not prove the symmetric-group assertion
for every power of an odd prime. The integration summary has been corrected
from the ambiguous phrase “odd prime powers” to “odd positive powers of
primes”, and its bibliographic label has been corrected. The proof's existing
title and its restriction excluding unresolved powers `3^(2h)` were already
accurate. These corrections do not change the new `3 p^e`, `p != 3`, theorem.

The added proof is an exact valuation argument. Its cofactor-three
resultant is `143/216`, leaving the residue primes 11 and 13; the latter
does not occur in the outstanding congruence range. At 11 the proof gives
the exact valuation
`e(2-3·11^e)+(11^e-1)` for every exponent. The correction term is essential.

Independent exact rational-polynomial discriminants checked seven instances,
including degree 363. These checks support the formulas and boundary handling;
the unbounded claim follows from the root-of-unity valuation proof. The
unrestricted Yamamura symmetric-group question remains open in the catalogue.

### Perron coefficients and quadratic obstructions

The review checked the root-location argument, local different bounds,
normal subgroup generated by transposition inertia, field-discriminant
tower inequality and coefficient obstruction. Coefficient eight uses an
exhaustive finite coefficient tree independent of the degree, followed by
a proved large-degree cutoff and the complete bridge through degree 100.
The separate coprime-trinomial obstruction retains its irreducibility
hypothesis; it is not advertised as a theorem proving irreducibility for
every trinomial in that wider scope.

[Garmi, arXiv:2610.22764v3](https://arxiv.org/html/2610.22764v3) supplies the
related local/discriminant strategy and explicitly identifies the relevant
quadratic obstructions in Remark 4.2. The small-field deduction here was
checked independently against the exact
[John W. Jones source lists](https://hobbes.la.asu.edu/Number_Fields/), the
[LMFDB completeness statement](https://www.lmfdb.org/NumberField/Completeness),
and [Odlyzko's unconditional Tables 2 and 4](https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.tables.txt).
The six small raw polynomial lists were opened and matched to the retained
transcriptions. Completeness of these historical field enumerations is an
external input; this review did not repeat their exhaustive searches.

### Carlitz mixed monomial maps

Full-rank integer exponent matrices, including negative and zero entries,
are allowed. The proof removes only the least spectral monomial, preserving
the nonzero roots. Index three uses a saturated rational torus curve,
coprime inertia cycles, critical-value separation and the four tetrahedral
directions. The arithmetic formula retains the `Q(sqrt(-3))` constant in
those exceptional directions.

Index four has an index-two saturation relation. Its proof keeps the
geometric factorization criterion, primitive parity cases, exact rotation
relations, parameter-power base changes and independent actions on the
two signed primitive covers. It also treats the raw polynomial's forced
companion and the full splitting-field intersection. The diagonal constant
example `Q(sqrt(3))` is retained; replacing every constant field with an
indiscriminate cyclotomic compositum would lose this case.

The Kummer input was checked against
[Lenstra, Galois Groups of Radical Extensions, Theorem 1.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf).
The family notes prove their specific multiplicative relation lattices;
the general Kummer theorem alone does not imply those lattices are maximal.
Finite direction and permutation checks are diagnostics, while the
unbounded proof is the branch and relation argument. Twenty additional
symbolic factorizations over `Q` and `Q(sqrt(-3))` checked the parity
boundary independently of the supplied group-program implementation.

### Prime norms, seven prime-leading families, and Stern offset eleven

The radical-action theorem keeps both quadratic conductors, including the
mixed conductor from the seed discriminant multiplied by the prime norm.
The local hypothesis is explicit: good reduction at the norm prime, or
the separately proved two-unramified-primes replacement in the indicated
degree range. The exceptional twisted cubic action and higher powers of
two are handled in the proof. The displayed cubic of discriminant `-76`
shows that dropping the local hypothesis gives a false conclusion; its
identities were independently recomputed.

The prime-leading seed theorem was checked from the small-support inertia
cubic through the triple-block-field norm estimates, both harmonic
majorants and the unconditional lower bound. The explicit-formula input is
[Odlyzko, JTNB 2 (1990), p.122, (2.3)–(2.4)](https://www.numdam.org/article/JTNB_1990__2_1_119_0.pdf).
The source proof includes the positivity conditions for its Gaussian test
function and exact rational comparisons at the cutoffs. The minimal-degree
input is precisely the Babai bound recorded in
[Maróti, Theorem 3.1](https://www.renyi.hu/~maroti/SelectedTopics.pdf).

All seven finite bridges were replayed. The exceptional cubic `(p,n)=(7,3)`
has its own square-class argument at an unramified prime, rather than an
invalid application of the good-reduction hypothesis at seven. The
independent group selector compares both conductor conditions without
requiring the seed splitting field. Offset eleven additionally includes
the zero power from the dyadic index and every cyclotomic companion. The
linear boundary `S_5=2X+1` is kept separate from the odd-prime norm formula.

### Jones winding five

The even-partner proof uses the quadrinomial irreducibility theorem of
[Mills, Math. Scand. 57 (1985), Theorem 2, p.50](https://journals.msp.org/mscand/article/download/1562/1561/1593).
The scanned last page was inspected: all four exceptional monic forms
have constant coefficient `-1`, excluding them for the numerator here.
The reciprocal factors are removed by a direct gcd calculation.

The inertia argument gives collision deficit at most three, including
possible wild odd primes; two is unramified. Triple-block fields have an
odd squarefree discriminant and an explicit norm upper bound. The proof
then uses Minkowski, the weaker uniprimitive bound actually proved in
[Lovász–Pyber–Welsh–Ziegler, Section 4](https://www.mi.fu-berlin.de/math/groups/discgeom/ziegler/Preprintfiles/016PREPRINT.pdf),
and a supplied support-intersection argument before applying
[Jordan's theorem as stated by G. A. Jones, Theorem 1.1](https://arxiv.org/abs/1209.5169).
The 86-member bridge covers the entire complement of the large-degree
argument. The exact cubic determinant and complete residue calculation
give `S_N` outside `N ≡ 9 mod 24`; the remaining integer square test is
retained as part of the complete determination.

The odd-partner conclusion is explicitly linked to the retained
`jones-winding-five` note. Its finite bridge is separately replayed rather
than silently assuming that a prior catalogue status verifies its inputs.

## Literal corrections

The immutable originals remain in `scripts/galois_iii/proofs/`. Public
corrections are implemented in the checked `REPLACEMENTS` table of
`prepare_chapters.py` and the corresponding catalogue statements:

- The constant term `b` of a monic degree-`r` factor in the odd-prime
  binomial argument satisfies `((−1)^r b)^ell=a^r`. The uploaded expression
  `(-b)^ell=a^r` had the wrong sign when `r` is even; the argument's
  conclusion is unchanged.
- A Carlitz III cycle-type typo `(P1)(1)` is corrected to `(3)(1)`.
- The Carlitz IV primitive coordinate uses `q^A T^(-C)`, the Bézout identity
  `jA+kC=1`, and the folded variable `Y=X^g` consistently.
- The Stern statement assigns the norm relation `6 | u` to `k >= 5` only;
  its `k=4` binomial correction occurs at `8 | u`.
- The two Tutte provenance corrections described above prevent duplicate
  novelty claims and preserve the stronger existing ranges.

No proof conclusion was enlarged by a diagnostic computation. The generated
HTML contains the full arguments, boundary cases, equations and citations,
with cross-links to shared methods and dependencies.

## Exact verification record

The component replays completed successfully for the following supplied
inputs and independent additions:

| Check | Verified scope |
|---|---|
| Uniform Tutte identities | 190 parameter pairs, 45 direct squarefree discriminants, symbolic collision identity |
| Perron field input | All six raw source-list transcriptions, field-discriminant and Eisenstein deductions, unconditional cutoff inequalities |
| Perron coefficients 3, 4, 5 | 588 complete finite groups and 3,190 irreducible modular factors |
| Perron coefficient 8 | 396 complete finite groups, 2,276 irreducible modular factors and the exhaustive coefficient tree |
| Even Jones partners | 86 complete groups, 342 irreducible modular factors, all determinant discriminants and residue tables |
| Retained odd Jones partners | Every folded degree `n=3,...,400`: 398 indices, 1,852 modular factors, maximum witness prime 151, and the four small mod-two irreducibility checks |
| Seven prime-leading bridges | 3,254 finite seeds, all cutoff comparisons and 693 cubic-resultant identities |
| Stern offset eleven | Every auxiliary `n=2,...,300`, squarefree reduction at three, 299 resultant identities, congruences and ten small group diagnostics |
| Carlitz III | Eight symbolic identities, 1,596 critical-value pairs and 1,104 degree checks |
| Carlitz IV residual | Seven symbolic identities and 400 finite permutation cases |
| Carlitz IV raw polynomial | 3,600 order checks, 128 root-permutation images and 4,096 CRT checks |
| Combined classifier | 50,000 conductor checks, 700 prime-leading discriminants, Jones discriminants through partner 200, 60 independent small Perron groups |
| Independent prime-leading selector | 24,000 conductor-containment comparisons and the stated exceptional action examples |
| Editorial boundary checker | Seven exact logarithmic discriminant valuations, twenty symbolic Carlitz factorizations and two radical-hypothesis identities |

The arithmetic replay runner uses temporary copies. Source fidelity has two
checks: `prepare_chapters.py --check` regenerates every output with Pandoc;
`--check-integrity` compares all seventeen preparation inputs and
forty-seven reviewed outputs against the committed snapshot without needing
Pandoc. Both were run successfully during preparation. Reproduction commands
and the distinction between finite proof inputs and diagnostics are given in
[`scripts/galois_iii/README.md`](../../scripts/galois_iii/README.md).
The clean thirteen-target integration replay passed in 535.4 seconds. The
separate retained odd-Jones bridge passed in 1,466.977 seconds under
concurrent load. Their actual outputs are preserved in
[`review-replays.json`](../../scripts/galois_iii/review-replays.json).
