# Mathematical scope review for the grouped family catalogue

This review concerns the omitted-family notes added at commit
`009b90e82a175f1e10605b3131c2d43a8aee1153`, in conjunction with the family-first
catalogue reorganization of 13 December 2026. It checks the hypotheses and
principal proof dependencies of the attached summary. It is a mathematical
editorial review, not a claim of external peer review or formal verification.

## Corrections and standalone definitions

The standalone Hurwitz-form note previously began “Suppose now” and did not
state the characteristic of its ground field. Its opening now explicitly
assumes characteristic zero. This is necessary for the asserted reduced
Hurwitz degree and the generic-line symmetric-group argument. The note retains
geometric integrality, regularity in codimension one, positive dimension and
degree at least two. See Sturmfels,
[Theorem 1.1](https://arxiv.org/pdf/1410.6703), together with Kadets,
[Proposition 1.1](https://arxiv.org/pdf/1809.07293).

The inspection covered all 24 split notes. The following repairs make their
scope explicit without depending on the order of an earlier combined note:

- The Ising note now defines its coefficient field, graph, independent vertex
  activities, edge cut and nonzero edge couplings. The Potts note defines the
  graph and its vertex/edge monomials, and states the coefficient field in its
  factorization claim. Both retain a separately stated theorem over arbitrary
  fields and a separate treatment of excluded or degenerate parameters.
- The hafnian, simplicial-face and edge-cover notes now name their coefficient
  fields where needed. The tensor note explicitly introduces the vector
  spaces used in its contractions, and the Moore note states that the
  prime-power exponent is a positive integer.
- The shared partition theorem now names and links the exact families to
  which its arithmetic power conclusion applies. References inherited from
  a combined note, such as “any preceding power statement” and a standalone
  “Theorem 4”, were replaced with explicit scope or local theorem labels.
- The hyperpfaffian note now distinguishes the even integer block size from
  the ground-field symbol, states the exact arithmetic group and constant
  field of generic powers, and spells out the integral normalization before
  reduction in small characteristic. Its odd-block cancellation statement
  now correctly requires more than one block.
- The torus-knot note includes the previously unstated unknot boundary when
  one positive torus parameter is one: the nonabelian polynomial is the unit,
  while the full convention gives `L - 1` and its cyclotomic coordinate
  powers. It also explicitly identifies the longitude and meridian variables.
- The incomplete-beta note explains that conjugating by `X -> 1 - X`
  interchanges `a` and `b`, so the ordering convention in the geometric
  iterated-monodromy source imposes no restriction.

Direct model-source paragraphs were added to the three statistical-mechanics
notes. These identify sources for their definitions and state sums while
distinguishing them from the algebraic factorization and Galois deductions
proved in the notes. A source proving zero-free regions is not presented as a
source for an exact Galois group.

The 16 new application notes in `content/family-organization-ii.json` were
also compared with their shared theorem statements. The resulting edits add
recurrence links, explicit coefficient fields, root-of-unity block parameters,
exact theorem anchors and definitions of the factorial seed invariants and
primitive elliptic polynomial. Their final formula transcriptions were
checked against the shared statements. This is a consistency and
standalone-scope check; it is not a new independent verification of every
older shared proof used by those applications.

## Claims reviewed in detail

| Note | Checked reasoning and essential scope |
| --- | --- |
| Generic hypersurface lines and rational substitutions | The polynomial automorphism proves irreducibility; characteristic-zero sectional monodromy supplies the outer symmetric group. The divisors `F(a + c b) = 0` isolate finite branch inertia in one inner block, and the incidence field preserves the full inner group. Normal generation by finite inertia proves the full geometric base group. The arithmetic fiber-product description retains one common action on the inner constant field; it does not assume that the arithmetic extension splits. |
| Semaev summation polynomials | Independent inversions act on the product of elliptic curves in every characteristic. The stabilizer of the output coordinate is exactly simultaneous inversion, giving the regular elementary-abelian group. In characteristic two the inversion automorphism is still nonidentity and its invariant-field extension is separable. Nonzero multiplication weights preserve the stabilizer because multiplication by a nonzero integer is a nonzero elliptic-curve endomorphism. The equation must be reduced and primitive after rational substitutions. |
| Chromatic symmetric polynomials | For a connected graph, the coefficient of the top power sum is a nonzero constant. Symmetric-ring irreducibility descends to the full polynomial ring when the color count exceeds the vertex count. The elementary alternating-group argument and Schinzel's theorem both apply. The uniform bound is `N >= n + 1`, in characteristic zero. The complete graph at `N = n` verifies sharpness of this uniform range. |
| Daubechies polynomials | The fractional-linear identity transfers irreducibility from the truncated binomial theorem. The shifted Newton polygon has two edges; their tame inertia gives a product of two cycles. Coprime cycle lengths are essential before isolating either cycle. Prime degree gives primitivity, and Jones's theorem applies once an isolated cycle fixes at least three points. Nagura's bound and the listed small-prime cases cover every prime degree. |
| Incomplete-beta iterates | The first-level branch cycles have supports meeting in one point. The exact discriminant distinguishes geometric and arithmetic groups. The local Vandermonde sign relations yield the displayed quadratic constant fields at higher levels; the odd-odd case retains its first-level discriminant field. |
| Cluster F-polynomials | Cao–Keller–Qin's theorem applies to skew-symmetrizable exchange matrices with principal coefficients and non-initial cluster variables over every characteristic-zero field, not just to finite type or acyclic examples. Applying it after extending constants gives absolute irreducibility. The exact symmetric and wreath groups concern independent generic affine lines and their powers. |
| Normalized hyperpfaffians | The support consists of all uniform perfect matchings, with nonzero coefficients even in characteristic two. Multiaffinity partitions variables between any proposed factors; intersecting blocks cannot belong to different factors. Connectivity of the block-intersection graph proves absolute irreducibility. This argument uses the normalized integral partition polynomial, not division by factorials in the coefficient field. |
| Sparse resultants | The unique essential subsystem determines when the common-root image is a hypersurface. The reduced eliminant and the cycle resultant are kept distinct. The lattice index and the projected mixed volume give the exact multiplicity; generic-line groups belong to the reduced equation. |
| Fixed nonzero pair interactions and external-field Potts | Independent activity variables give irreducibility, and separable specialization supplies a root-fixing symmetric subgroup in every characteristic. A valuation isolating one spectral root gives the full tame-power kernel. The all-characteristic assertions keep powers divisible by the characteristic outside their separable scope. |

The review also checked the written arguments for Moore levels, Chow and
Hurwitz forms, generic tensor pairs, simplicial-face factorization, edge-cover
factorization, hafnian and uniform-perfect-matching factors, the
opposed-valuation argument for figure-eight coordinate powers, torus-knot
cyclotomic factors and Thue–Morse products. No additional concrete
contradiction was identified in those stated scopes. This is not a claim that
every possible specialization of these families has been classified.

### Beta arithmetic signs and constants

For odd `a,b`, the first discriminant is a square times
`eta = (-1)^((d - 1)/2) d`. Local Vandermonde square roots can be chosen to
recover this same constant at every internal vertex. The arithmetic group
therefore has all local signs equal; it equals the geometric iterated
alternating group precisely when `d` is a square. A square product
discriminant cannot discard this first-level constant field.

For the symmetric first-level case, the product of the discriminant at a
vertex and at its children has constant squareclass `1` for odd `d`, and
`(-1)^(d/2)` for even `d`. Choosing fiber orderings recursively gives precisely
the displayed local sign constraints. The only extra constant in this case is
`i`, when `d = 2 mod 4` and the height is at least two. The uniform local
transposition gives an involution outside the geometric subgroup, establishing
the asserted split index-two extension. The two exceptional geometric Belyi
types in the cited theorem are not polynomial types `(d; a, b, d)`.

### Hyperpfaffian normalization

For an alternating tensor with even block size `k`, each unordered partition
has `m!` block orderings and `(k!)^m` internal orderings. Consequently the full
permutation sum is `m!(k!)^m` times the normalized partition polynomial.
Barvinok's Definition 3.4 divides the full sum by `m!`; its alternating-tensor
specialization is therefore `(k!)^m` times the polynomial in this note. This
explains why the coefficient convention matters in small characteristic.
The support proof itself uses coefficients `+1` or `-1` and remains valid
after any field extension. The generic-line monodromy input is still stated
only in characteristic zero.

## Primary-source checks

The following statements were checked in the source text, not only in a search
summary:

- [Khanduja–Khassa–Laishram, Theorem 1.1](https://arxiv.org/pdf/1306.0758):
  irreducibility of the degree-`k` binomial truncation when
  `2k <= n < (k + 1)^3`.
- [Jones, Corollary 1.3](https://arxiv.org/pdf/1209.5169): a primitive group
  containing a nontrivial cycle fixing at least three points contains the
  alternating group. The adjoining comments explicitly distinguish a cycle
  from a general permutation having that cycle among other cycles.
- [Nagura, p. 180](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf):
  the prime interval used for prime degrees at least 23.
- [Schinzel, Theorem 2](https://www.impan.pl/shop/publication/transaction/download/product/85626):
  the isobaric symmetric-polynomial criterion and its exceptional forms.
- [Diem, Proposition 3.2](https://doi.org/10.1112/S0010437X10005075): the
  summation hypersurface and the birational quotient by simultaneous inversion.
- [Kadets, Proposition 1.1](https://arxiv.org/pdf/1809.07293): the
  characteristic-zero sectional-monodromy theorem.
- [Cao–Keller–Qin, Section 1.4 and Theorem 6.2](https://webusers.imj-prg.fr/~bernhard.keller/publ/CaoKellerQinValuationPairing.pdf):
  irreducibility of non-initial principal-coefficient F-polynomials over any
  characteristic-zero field, as well as over the integers; the setup permits
  skew-symmetrizable exchange matrices.
- [Bouw–Ejder–Karemaker, Theorem 2.3.1](https://arxiv.org/pdf/1811.10086):
  the exact iterated geometric groups and their exceptional types. The note's
  elementary first-level calculation and arithmetic descent are separate
  arguments.
- [Ejder, Theorem 6.1](https://arxiv.org/pdf/2201.09005): the arithmetic/geometric
  quotient bound for the stated nonexceptional dynamical Belyi types.
- [Barvinok, Definition 3.4 and Lemma 3.5](https://doi.org/10.1007/BF01585571):
  the general-tensor hyperpfaffian convention and its matroid application,
  including the normalization distinction explained above.
- [Sturmfels, Theorem 1.1](https://arxiv.org/pdf/1410.6703): irreducibility and
  degree of the Hurwitz form in characteristic zero.
- [D'Andrea–Jeronimo–Sombra, Remark 3.5, equation (3.4) and Propositions 3.6–3.7](https://www.maia.ub.edu/~sombra/publications/Macaulay%20formula/Sparse_Resultants.pdf):
  the essential-subsystem and multiplicity statements for sparse resultants.
- [Bohn–Cameron–Müller, Proposition 4 and Lemma 6](https://arxiv.org/pdf/1006.3869):
  separable specialization and the root-fixing symmetric-subgroup argument.
  Their Theorem 1 concerns the `q` variable of a multivariate Tutte polynomial;
  it is not the displayed fixed-`q`, activity-variable Potts theorem.
- [Ni–Zhang, pp. 67–69](https://msp.org/agt/2017/17-1/agt-v17-n1-p04-s.pdf):
  the torus-knot A-polynomial convention and the unknot normalization.
- [Peters–Regts, equation (1.1)](https://doi.org/10.1112/jlms.12286),
  [Neumann, Sections 2–2.1](https://arxiv.org/pdf/2508.12078), and
  [McDonald–Moffatt, Theorems 4.2–4.3](https://arxiv.org/pdf/1107.2363): the
  Ising cut normalization, lattice-gas interaction convention, and Potts
  external-field component expansion, respectively.

## Editorial consequences

The all-degree Daubechies Galois classification remains **partial**. Its
prime-degree theorem is a complete theorem on an infinite subfamily; it must
not be relabeled as an all-degree result. The exact generic-line theorems for
multivariate invariants remain over fields generated by independent line
parameters. They do not determine all numerical specializations or arbitrary
coordinate projections. The catalogue and the new-results overview must carry
those scopes into their short statements.

The zero-coupling Ising contraction is retained as a reduction to a weighted
spectral problem. The tetrahedral example has a complete calculation, but it
does not classify arbitrary zero-coupling models and should not serve as a
whole-family completion claim.

## Replayed finite certificates

The command `python -B scripts/omitted_families/run_checks.py` passed all seven
existing suites during this review. These cover the explicit elimination,
Daubechies, analysis/dynamics, combinatorics, beta, Semaev/hafnian, and rational
torus/Thue–Morse calculations. They certify the listed finite identities and
examples. The general theorems depend on the written proofs and their cited
inputs, not on extrapolation from the certificate samples.

The deployment review separately found a portability defect in
`verify_rational_torus_thue_audit.py`: after completing its assertions, it
wrote an audit artifact to a hard-coded scratch directory from an earlier
workspace. That path does not exist on GitHub Actions. The unnecessary write
and unused import were removed while retaining the assertions and the JSON
output consumed by the runner. Replaying the corrected script from an empty
temporary working directory passed 576 torus cases, 180 rational-substitution
cases and 720 positive-characteristic multiplicity cases without creating
files. The project-level validation then reran the full seven-suite command
after this portability correction: all seven suites passed.

## Concurrent-edition integration check

The repository subsequently advanced to
`3dbfaf20f52651a565e2a64f83d87df665ec76b3`, adding the classical-omissions and
Galois-continuation editions. Their existing source changes were retained.
The two documented validation commands were replayed against that integrated
checkout:

- `python -B scripts/classical_omissions/run_checks.py`: all nine suites
  passed, each executed in its own isolated temporary directory.
- `python -B scripts/galois_continuation_20261213/run_checks.py`: the frozen
  public-proof fingerprints and scoped identifiers matched, and all seven
  continuation diagnostic scripts passed.

Both commands exited successfully. The continuation scripts regenerated their
reports without producing a tracked-file difference. These results verify the
finite assertions and source integrity enforced by those runners; they do not
replace the written infinite proofs.

The integration reading inspected the new reviews and standalone openings,
and more closely checked the fixed-determinant Dickson, Hermitian-unitary and
Artin–Schreier–Witt definitions and boundaries. The Dickson and unitary notes
already give exact automorphism groups and constants at their zero parameters,
as well as the nonzero-level Galois groups. Their zero residuals are
inseparable: overview text must call those groups automorphism groups on
distinct roots, not describe the full splitting extensions as Galois.
The Witt note defines the actual last-coordinate norm polynomial, retains
repeated coset factors, and proves the primitive-coordinate assertion. No
additional concrete correction was identified in this bounded integration
check. The other new chapters were not independently reproved here.
