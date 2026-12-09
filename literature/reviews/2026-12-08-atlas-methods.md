# Method review of the atlas's named-polynomial contributions

> Historical review. The [9 December 2026 review](2026-12-09-methods.md) supersedes the method-selection decision below after closer proof and predecessor comparisons. This dated record is preserved.

Date: 8 December 2026

## Scope and decision

This review covers all thirty-nine families in the atlas's **New results at a
glance** list, including the proofs first presented on the website. It supplements
the [review of the four preprint constructions](2026-12-08-methods.md).
The source edition is commit
[`d3adc7357152f791241fd07f5c1b2363c1b2a041`](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/commit/d3adc7357152f791241fd07f5c1b2363c1b2a041),
with the citation and scope corrections described below.

The question is whether an additional reusable proof construction has been
established, rather than whether a theorem, parameter range, calculation, or
certificate is new. A method highlight needs an identifiable additional step,
precise hypotheses, a complete argument, and a comparison with the closest
inspected precedents. A search that finds no earlier occurrence does not establish
historical priority.

**Decision:** retain the four precisely scoped constructions already on the
methods page; add no further method card from these thirty-nine families. The
website notes contain substantial additional mathematics. The strongest candidates
examined here nevertheless use identifiable earlier mechanisms. Their additional
steps remain described in their proof notes and in the review below. This decision
does not assert that the resulting theorems, calculations, or combinations appeared
in the earlier sources.

The review concerns the mathematical mechanism and the accuracy of its
attribution. The most plausible candidates and the four retained constructions
received detailed proof checks. It is not a claim to have reconstructed every
archived finite calculation or every line of every proof chapter independently.
Finite certificate ranges and all remaining partial or open cases retain their
stated scope.

## The thirty-nine families

Every row below has the same display decision: keep its contributions in the
results and proof sections, without adding a new-method card. The last column
identifies the established framework and, where especially relevant, a precise
predecessor. Further locators for the strongest comparisons follow the table.

| Family | Additional work supplied in the atlas | Method assessment and attribution |
| --- | --- | --- |
| 1. Adler–Moser polynomials | The recurrence supplies a square derivative up to a nonzero scalar. Induction using the preceding primitive group and a degree inequality separates the critical values; a resultant recursion determines the arithmetic discriminant square class. | Square-derivative pencils, triple-root branch fibres and alternating monodromy already occur in Mestre, §2, p. 319. The recurrence-specific induction is additional. See the [special-polynomial note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/special.html). |
| 2. Apéry polynomials for ζ(2) | Explicit prime-power towers, seed congruences and local factor-degree restrictions extend the proved ranges. | Hensel lifting, Frobenius, Eisenstein and valuation comparisons supply the mechanism. The separable-seed criterion is a useful synthesis of these tools, without a separately established methodological priority claim. See the [Apéry notes](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/apery.html). |
| 3. Apéry polynomials for ζ(3) | Fourteen seed calculations, explicit integral centres and uniform error estimates prove the binary factor-degree theorem outside the stated residue class. | Higher Newton-polygon representative refinement and Artin–Schreier reduction are established. The exact normalized telescoping identity is given below. The [binary theorem](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/apery-binary-blocks.html) does not give an unrestricted global group classification. |
| 4. Bateman polynomials | Factorial coefficient identities, local polygons and a Wronskian cancellation determine additional irreducibility and discriminant ranges. | The Wronskian numerator acquires a falling-factorial divisor by specialization; this is an explicit hypergeometric calculation inside standard local discriminant and prime-cycle arguments. No distinct general method is established. See the [prime-power note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/bateman-prime-power-groups.html). |
| 5. Borisov abc-polynomials | Residual-binomial calculations extend irreducibility; dyadic clusters, their quadratic subfields and their differents exclude possible blocks in additional complete-group cases. | Ore residual-polynomial theory and Borisov's Mahler-measure argument give the irreducibility mechanism. The group proofs use the classical correspondence between blocks and intermediate fields, with new local calculations. See the [powerful-offset note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/borisov-powerful-offsets.html). |
| 6. Boros–Moll polynomials | The note identifies the normalized binary reduction, proves its factor degrees and reduces the all-index group question to irreducibility, with further unconditional ranges. | An integer lift of the reduction is the reciprocal of an odd-index Golomb–Lempel recurrence. Its cyclotomic/Frobenius factorization mechanism is classical. The [all-index reduction](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/round2-orthogonal.html) remains conditional on irreducibility outside the proved ranges. |
| 7. Carlitz q-Eulerian polynomials | Explicit width-one Newton edges give rational Laurent expansions and equality of the arithmetic and geometric groups. | Newton polygons, Hensel lifting and the constant-field deduction are established. These calculations do not themselves settle unrestricted generic irreducibility. The [combinatorial note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/combinatorial.html) preserves the normalization distinction from other q-Eulerian families. |
| 8. Cauchy–Liouville–Mirimanoff polynomials | The note proves non-alternation in the stated all-index scope, further base-field refinements and finite full-group certificates. | The six-root blocks precede the atlas in Helou and in Karapetyan–Hambardzumyan, Proposition 6.5. Sign modules, Pell-unit bounds and integral-point arguments are established tools. Non-alternation is separate from uniform irreducibility or a full wreath-product theorem; see the [Mirimanoff note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/mirimanoff.html). |
| 9. Constant-coefficient geometric-sum pencils | A coefficient recurrence, critical-fibre elimination and a Möbius-pairing calculation determine the complete exceptional list. | Formal approximate roots are the classical decomposition test described by Bodin, Corollary 3 and Proposition 4. Primitivity and branch-cycle criteria are established. The [pencil proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/geometric.html) supplies the family calculations. |
| 10. Coordinate double discriminants | Exact dyadic and odd-prime valuations determine the integer content in every coordinate and extend to independent prescribed poles. | Anderson et al. already provide the critical-value difference and integration identity; Lewenstein Sanpera, Theorem 4.12(i), proves the odd-prime support. The finer valuations are additional results. See the [discriminant note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/discriminants.html); no univariate root group is assigned to the multivariate coefficient polynomial. |
| 11. Exponential Padé polynomials | Prime-power polygons, auxiliary prime cycles, discriminant calculations and a positive integral settle further diagonals and parameter ranges. | The mechanisms are classical Newton-polygon, permutation-group and real-root arguments, together with the cited Jindal–Laishram theorem. See the [near-diagonal note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/pade-near-diagonals.html). |
| 12. Extended binary Hamming weight enumerators | Exact factor and group classifications transfer from the dual Reed–Muller enumerator after checking the exceptional projective point. | The transfer is MacWilliams's identity followed by a rational fractional-linear substitution, preserving the splitting field. It is not a new transfer method. See the [code note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/codes.html). |
| 13. First-order Reed–Muller weight enumerators | The all-index classification includes the two exceptional indices and explicit root actions over the appropriate quadratic-cyclotomic fields. | Vahlen–Capelli binomial irreducibility, quadratic-field square tests and Kummer theory supply the method. The exceptional cases require the separate further nonsquare test actually given in the [code proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/codes.html). |
| 14. Generalized Laguerre polynomials, Hajir's family | The Padé/Laguerre correspondence and a positivity argument complete additional stated diagonal ranges. | These website additions apply published Laguerre irreducibility and classical Newton arguments. They are distinct from the separately retained bounded-residual trace criterion from the Laguerre preprint. See the [Padé note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/pade-near-diagonals.html). |
| 15. Gončarov polynomials | A Morse specialization and a separate discriminant-divisor argument establish the residual group and the required independence from derivative fields. | Marking a root gives a point stabilizer; ramification and normal closure prove the disjointness. These are established monodromy and specialization methods. Kung–Yan, §3, supplies the family identities used in the [proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/goncarov.html). |
| 16. Gould–Hopper polynomials | Explicit Newton clusters and square-class exclusions establish additional bands, specialization criteria and exceptional cases. | Conjugated subset-sum relations are the elementary case of Wilson's inclusion-matrix theory; Kummer duality and valuations are classical. The residual constant vector needs the additional norm/square-class check supplied in the [group notes](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/gould-hopper-sixty-four-bands.html). |
| 17. Hall–Littlewood, Jack and Macdonald polynomials | Explicit face specializations, critical-value expansions, two-scale limits and incompatible pairings settle further rank-three and higher-rank groups. | Newton-face propagation, specialization, Hensel separation and degeneration have precedents in Faust–Lopez Garcia, Lemma 2.3–Corollary 2.5, and Vakil, §§3.3–3.5. The [higher-rank note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/higher-rank-symmetric-groups.html) adds the family computations. |
| 18. Heine–Stieltjes polynomials | The note distinguishes accessory parameters, a marked eigenpolynomial and the action on all root packets, with explicit collision and sign calculations. | Tridiagonal specialization, Schur complements, local inertia and normal closure are established. Shapiro's Heine–Stieltjes theory supplies the setup; see the [packet proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/guide.html). Algebraic root groups are kept separate from differential monodromy. |
| 19. Heun spectral polynomials | Isolated adjacent eigenvalue collisions give the accessory symmetric group; additional packet calculations determine the joint root action. | The collision calculation is additional, but the Schur-complement and transposition method is classical. Shapiro–Tater supplies the spectral family and matrix formulation used in the [guide](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/guide.html). |
| 20. Higher-order Eulerian polynomials | Reversal at the order parameter, the coefficient linear in that parameter, and a Bertrand-prime specialization prove the generic all-degree theorem and further fixed-order ranges. | Eisenstein, a local transposition, Newton ramification, Cauchy's theorem and primitive-group criteria supply the method. The explicit coefficient and polygon calculations are the additional work in the [combinatorial proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/combinatorial.html). |
| 21. Higher-order Heun–Van Vleck polynomials | An order-three perturbation separates simultaneous packet collisions and supplies individual transpositions. | The distinct accessory eigenvalues give different tangent directions, an additional family calculation within classical deformation and inertia arguments. See the [higher-order packet proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/guide.html). |
| 22. Independence polynomials of complete bipartite graphs | Scalar Kummer obstructions are excluded by descent and unramified-prime valuations of unit roots; cyclotomic persistence and composite exponents are handled separately. | Cohen–Stothers, Theorem 8 and §2 equation (1), gives the small-kernel framework. Norm descent, unit valuations and Kummer theory are established. The [graph proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/graphs.html) verifies the extra family hypotheses; the strongest candidate is examined below. |
| 23. Kishi–Yamada quintics | Rational reducibility covers and finite Thue reductions determine the stated integral parameter classifications. | Genus-zero parametrization, subgroup specialization, quadratic units and Thue solving are established. The original dihedral families and Komatsu's quadratic-subextension algorithm retain their attribution in the [arithmetic note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/arithmetic.html). |
| 24. Ljunggren–Mills quadrinomials | Prime-degree alternatives, local permutations, a Fermat-prime projective exclusion and Kummer calculations determine additional full groups. | The methods are prime-degree group classification, Wang's obstruction and Cohen–Stothers Kummer theory. The full composite-exponent action requires the separate cyclotomic-persistence proof supplied in the [quadrinomial notes](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/quadrinomial-and-perron-groups.html). |
| 25. Logarithmic Taylor polynomials | Discriminant congruences, density bounds, an explicit constant and an obstruction to finite local tests refine the remaining group question. | Gallagher's prime number theorem and Heath-Brown's quadratic large sieve are applied to discriminant characters. The [Yamamura proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/watch.html) does not introduce either analytic method or settle the unrestricted conjecture. |
| 26. Mignotte polynomials | Explicit quintic, octic and twice-prime groups use real signatures, resolvents and square-class separation of factor fields. | Eisenstein, published solvable-quintic and prime-degree classifications, elliptic descent, discriminant characters and common-quotient arguments are established. The [Mignotte proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/mignotte.html) supplies the parameter calculations and exceptional cases. |
| 27. Multiple Hermite polynomials | Smoothness induction, two-centre branch calculations and a third-centre expansion separate critical values at cubic order; Lucas/Pell arguments settle further infinite ranges. | Heat-operator commutation, the implicit-function theorem, local inertia, specialization and Lucas congruences are established. The cubic separation formula is a useful explicit lemma, not evidence of a first general deformation method. See the [multiple-Hermite note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/multiple.html). |
| 28. Nanninga polynomials | The discriminant refinement fills the additional even-index congruence class; separate certificates establish further exact groups. | The six-root quotient and earlier even-index result are in Karapetyan–Hambardzumyan, Theorem 1.9, Remark 6.3 and Proposition 6.5. The [note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/mirimanoff.html) extends those results with established tools. |
| 29. Necklace polynomials: generic levels | Degree gaps, small-support branch permutations and a discriminant obstruction determine every squarefree core and its power-pullback group. | Local ramification, primitive-group bounds, Kummer modules and constant-field calculations are established. The [generic-level proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/nf.html) adds explicit necklace lemmas; it does not concern every numerical level. |
| 30. Necklace polynomials: noncyclotomic residuals | Reciprocal-factor norm bounds, signed-support reconstruction and explicit house bounds establish further residual families and ranges. | Filaseta's proof of Theorem 3.1, equation (3.5), already uses factor reversal, equality of Euclidean norms and exponent lifting. Bekir–Golomb supplies the turnpike reconstruction input. See the [residual note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/necklace6.html). |
| 31. Pasternack polynomials | Folded sign control, continuation of a positive root through integer grids and a degree count prove absolute irreducibility; local inertia completes the signed groups. | Contour continuation, finite-grid factors, quasi-orthogonality and line-intersection bounds are established. Costas-Santos–Sánchez-Lara, Tcheutia–Jooste–Koepf and Cohen–Odoni provide close precedents. The exact additional combination is identified in the [all-degree proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/pasternack-all-degrees.html). |
| 32. Perron trinomials | Local cluster calculations, precise ramification cutoffs and residual-block exclusions extend complete groups at specified common divisors and prime powers. | This is Osada's transposition-quotient strategy combined with established local ramification and global discriminant bounds. The [common-prime-power note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/perron-common-prime-powers.html) retains the different hypotheses for its two sign families. |
| 33. Polynomials with Stern-number coefficients | A doubling-orbit identity proves an infinite cyclotomic divisibility range, beyond earlier finite examples. | The recurrence is Dilcher–Ericksen, equation (10) and Lemma 3; their §5.3 already contains some finite examples. Cyclotomic orbit products provide the method. See the [continuation note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/continuation-2026-12-07.html). |
| 34. Robbins generalized Heron polynomials | Specializations, discriminant characters and disjointness of conjugate factor fields give the additional hexagon groups over two different base fields. | The equations and parametrizations come from Maley–Robbins–Roskies; the established pentagon result retains its attribution. Specialization and common-quotient arguments give the further groups in the [Heron note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/heron-galois-groups.html). |
| 35. Schur perturbations of falling factorials | Discriminant evaluations, including a quadratic norm modulo five, add prime residue classes and exact sign obstructions. | The prior prime-degree criterion, group classification, Swan's binary discriminant argument and existing density-one proof are explicitly credited in the [prime-class note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/schur-prime-residue-classes.html). Additional arithmetic coverage does not establish a new method. |
| 36. Stern (0,1)-polynomials | New seeds and exact modular certificates yield additional irreducible dyadic towers and their complete groups. | The finite-field factor degrees specialize Bhargava–Zieve's Dickson factorization theorem. Capelli, Kummer modules and cyclotomic characters give the tower argument. See the [binary-Stern note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/binary-stern-arithmetic.html). |
| 37. Stern polynomials | Matrix recurrences, quartic resolvents and independent discriminant classes establish complete stated dyadic and repunit families. | Cayley–Hamilton, Dickson/Chebyshev identities, elementary permutation modules and common-quotient arguments are established. The [Stern note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/stern-complete-families.html) proves the field degrees and root action, without assuming an unjustified splitting of group extensions. |
| 38. Wronskian Hermite polynomials: two rows | A Wronskian differential identity controls residual multiple roots; resultant calculations and local inertia determine further sign kernels. | Hermite/Laguerre discriminants, Kummer theory and permutation modules supply the method. The conjugate-partition twist is tracked separately because adjoining a square root of minus one can change the splitting field. See the [Hermite proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/hermite.html). |
| 39. Wronskian Hermite polynomials: general partitions | Staircase-tail identities reduce to explicit half-integral Laguerre parameters; local cycles, norm classes and finite exceptions determine additional exact signed groups. | Published Laguerre groups supply the quotient. Even-weight sign modules and ramification determine the kernel, as in earlier even-polynomial Galois theory, including Hajir's Legendre work. The [staircase note](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/wronskian-staircase-groups.html) retains each range and exception. |

## The strongest candidates, examined more closely

### Apéry: a uniform construction within established local methods

Let $Q\ge8$ be a power of two dividing $n$. The binary theorem says that,
when $n\not\equiv5Q\pmod{16Q}$, every irreducible factor of the indicated
Apéry polynomial over $\mathbb Q_2$ has degree divisible by $Q$.
The excluded class is real: the note separately certifies the failure of that
divisibility in the stated smallest block. Local splitting in an excluded case
does not imply reducibility over $\mathbb Q$.

The proof's substantial additional content consists of the integral centres,
the fourteen seed computations, the coefficient congruences, and the weighted
error estimates that transport those centres through all powers of two. The
precision thresholds four and nine-halves are part of that calculation.

The transport correction itself has a close classical interpretation. In
characteristic two, put

$$
M=2^k,\qquad
V=\sum_{\ell\in J}\sum_{j=0}^{k-1}X^{-\ell2^j}.
$$

Then

$$
V^2+V=\sum_{\ell\in J}(X^{-\ell M}+X^{-\ell}).
$$

For (U5), the normalized correction is $V=X^{-D}U$ and
$J=\{2,3\}$. For (U6), it is $V=X^{-8M}U$ and $J=J_a$.
Thus both telescoping steps use Artin–Schreier coboundary reduction. Kuhlmann,
*The defect*, [author version](https://fvkuhlmann.de/DEFECT.pdf), §5.1, p. 31,
describes the classical removal of power terms modulo $c^p-c$; Lemma 3.19,
p. 15, gives the related mixed-characteristic error principle. These are author
preprint page numbers, not the pagination of the published chapter.

Guàrdia–Montes–Nart,
[*Newton polygons of higher order in algebraic number theory*](https://arxiv.org/pdf/0807.2620v2),
§2.3, Proposition 2.10 and Definition 2.12, pp. 21–24, constructs representatives with prescribed residual data
in the higher Newton process. Section 4.3, pp. 48–49, includes
an explicit dyadic refinement. Neither source asserts the atlas's Apéry theorem;
they identify the established machinery within which its explicit calculations
operate. This closer comparison is why the binary proof is not added as a new
method highlight.

### Pasternack: sign control and one branch prove a new family statement

The folded moment calculation puts the polynomial in ordinary orthogonality or
quasi-orthogonality of order one for each positive nonintegral parameter. At
integer parameters, the finite-grid factorization and the remaining imaginary
roots fit the same real-branch picture. One positive root continues through all
the required grid points. The explicit restriction to the line $X=u-1$
then gives enough points on one irreducible component to force the full degree.

The additional proof is this explicit sign analysis together with the branch
continuation and degree count. Its ingredients have precise predecessors:

- Costas-Santos–Sánchez-Lara,
  [arXiv:0710.4930v5](https://arxiv.org/pdf/0710.4930v5), §2, equations (4)–(6),
  pp. 5–6, for continuous-Hahn contour continuation; Proposition 3 and
  Remark 4, p. 8, for the finite-grid factorization.
- Tcheutia–Jooste–Koepf,
  [SIGMA 14 (2018), 051](https://sigma-journal.com/2018/051/sigma18-051.pdf),
  Lemma 1.1, p. 2, for the linear-combination criterion for
  quasi-orthogonality; §4.3, Theorems 4.9–4.10, pp. 22–24, for continuous-Hahn
  parameter shifts.
- Cohen–Odoni,
  [Glasgow Mathematical Journal 32 (1990), 35–46](https://doi.org/10.1017/S0017089500009046),
  Lemma 2.1, p. 39, and the proof of Lemma 3.3(ii), p. 40, for the signed-kernel
  framework and generation by a ramified root-pair flip.

The earlier sources do not supply the atlas's complete Pasternack argument.
They do show why the continuation, quasi-orthogonality and sign-change mechanisms
should receive classical attribution. The new wording identifies the additional
family proof without claiming a new general irreducibility method.

### Complete bipartite graphs: the scalar Kummer obstruction

This was the strongest candidate among the composition and sparse families.
After the Cohen–Stothers reduction, a hypothetical small odd-prime Kummer kernel
gives $\alpha=c\gamma^p$ over a cyclotomic extension. The class of $c$
is invariant under the cyclotomic Galois action. Taking a norm of degree
$p-1$, which is prime to $p$, descends that class to a rational scalar.
At every rational prime, the root field has a suitable unramified place. Since
$\alpha$ is a unit, its valuation forces the corresponding valuation of the
rational scalar to be divisible by $p$. The scalar is therefore a rational
$p$-th power, contradicting the separately established strong irreducibility.

The extra family facts are essential: the root-field structure, unit condition,
unramified places, strong irreducibility and the low-degree exceptions must all
be checked. The square case has different sign and norm conditions. The note
also proves persistence after adjoining roots of unity before passing to a
composite exponent.

Cohen–Stothers,
[*The Galois group of f(x^r)*](https://doi.org/10.1017/S0017089500005449),
Theorem 8, p. 83, and §2, equation (1), p. 77, gives the classical small-kernel
framework, with its stated exceptions. Norm descent of a Kummer class and
valuations of units are standard arithmetic operations. The atlas successfully
verifies the hypotheses needed here; it has not established a distinct new
general descent method.

### Geometric and discriminant calculations

For Adler–Moser, the derivative is a square up to the nonzero scalar
$2j+1$, so the resulting geometric triple-root fibres fit
Mestre's earlier pencil construction. The atlas's recurrence-specific induction
separates critical values: primitivity gives either singleton fibres or one
common critical value, while the latter violates the displayed degree inequality.
This additional induction is retained and precisely distinguished from the
classical branch-cycle mechanism. The directly inspected source is Mestre,
[*Constructions polynomiales et théorie de Galois*](https://www.imj-prg.fr/wp-content/uploads/2020/prix/mestre1994.pdf),
ICM Zürich 1994 proceedings, published 1995, §2, p. 319.

For coordinate double discriminants,
[Anderson et al.](https://arxiv.org/html/2507.16138v2), Lemma 3.10(a),(e),
already factor the derivative and integrate to obtain the cubic critical-value
difference. Lewenstein Sanpera,
[*Factorization of the double discriminant*](https://hdl.handle.net/2445/231652),
Theorem 4.12(i), printed p. 49, proves the odd-prime support. The atlas's
additional dyadic calculation gives the exact root-distance and critical-value
valuations under the specified unit hypotheses, and the global argument
assembles all prime exponents. The independent-pole extension requires
independent pole parameters; it is not a theorem for arbitrary fixed integer
pole positions.

For multiple Hermite polynomials, the explicit third-centre deformation separates
two critical values at cubic order. The coefficient of their difference is
proportional to the difference of the two critical points, so it is nonzero in
the stated situation. This is a useful additional lemma. Heat-operator
commutation, implicit functions and transposition inertia remain its established
inputs. Neither that calculation nor the Heun packet-collision calculations
justify a first general deformation method claim.

## Other direct predecessor corrections

- **Boros–Moll.** If $q_0=0$, $q_1=1$, and
  $q_{j+1}=q_j+Xq_{j-1}$, then the polynomial occurring in the atlas satisfies
  $\widetilde R_n(Y)=Y^nq_{2n+1}(1/Y)$ over $\mathbb Z$, where
  $\widetilde R_n=\sum_{j=0}^n\binom{n+j}{n-j}Y^j$ is the integer lift
  of the displayed binary polynomial.
  [Golomb–Lempel (1977)](https://doi.org/10.1137/0133041) already study this
  second-order family and its binary factorization. The exact identification
  with the Boros–Moll normalization is the additional step. The publisher
  abstract was inspected; no unread theorem number is supplied.
- **Geometric-sum pencils.** Bodin,
  [arXiv:0910.1676](https://arxiv.org/pdf/0910.1676), Corollary 3, p. 2, and
  Proposition 4, pp. 3–4 of the author version, gives the approximate-root
  decomposition framework. The atlas's coefficient recurrence determines its
  pencil's exceptional parameters. Publication: *Proceedings of the American
  Mathematical Society* 138 (2010), 1989–1994,
  [DOI 10.1090/S0002-9939-10-10245-7](https://doi.org/10.1090/S0002-9939-10-10245-7).
- **Mirimanoff and Nanninga.**
  [Karapetyan–Hambardzumyan, Proposition 6.5](https://arxiv.org/html/2510.00020v4#S6),
  constructs the six-root blocks and the wreath-product upper bound in the
  reduced family, with explicit credit to Helou for the odd-index predecessor.
  The atlas's subsequent certificates establish equality only in their stated
  cases. The even-index extension is compared with Theorem 1.9 and Remark 6.3.
- **Necklace residuals.** Filaseta,
  [arXiv:2207.11648v1](https://arxiv.org/pdf/2207.11648), proof of Theorem 3.1,
  equation (3.5), pp. 16–18, directly precedes the factor-reversal,
  Euclidean-norm and exponent-lifting mechanism. The atlas supplies its
  particular residual applications and bounds.
- **Perron.** Osada,
  [Tohoku Mathematical Journal 39 (1987), 437–445](https://www.jstage.jst.go.jp/article/tmj1949/39/3/39_3_437/_pdf/-char/en),
  Lemma 7 and the proof of Theorem 1, pp. 440–441, supplies the transposition
  quotient. Jones's
  [*Number fields unramified away from 2*](https://hobbes.la.asu.edu/papers/awayfrom2.pdf),
  introduction and §1.1, equation (3), explains the local-upper/global-lower
  discriminant comparison. His slope convention is an upper break plus one;
  the two conventions should not be conflated.

## Recheck of the four retained constructions

The existing [method review](2026-12-08-methods.md) gives the fuller primary
comparisons. The present pass independently checked the following vulnerable
steps and narrowed two short descriptions.

1. **Finite fibres and trace obstructions.** A factor's centred trace is bounded
   by the real-part strip even when imaginary parts are large. Bounded residual
   degree and polynomial coefficient heights bound the subset-trace evaluation.
   Two distinct nonzero tests give two positive nearby integers with controlled
   radicals. Matveev's rational real estimate, Corollary 2.3, p. 1219, has the
   required dependence on the growing number of prime logarithms. This produces
   the stated effective contradiction for positive integral parameters with
   $\log t\ge n^\varepsilon$. It is an irreducibility criterion with an
   essential nonvanishing hypothesis, not a complete Galois-group theorem.
2. **Prescriptions for every Taylor segment.** The common coefficient controls
   all reversed segments ending at a stage. Isolated branch transpositions give
   the product group, and specialization preserves joint independence from the
   entire earlier compositum. After adjoining a prefix root, the function field
   is regular over the new rational parameter field. Hilbert irreducibility is
   applied over that new base; a nonconstant map is not used to assert an
   arbitrary pullback of a Hilbert subset. The independently selectable prefix
   alternatives start at $n\ge3$; the quadratic case remains $S_2$.
   Both qualifications are now explicit in the short exposition.
3. **Laurent interpolation and cyclic field obstructions.** The cover is in
   characteristic zero, with at least two poles of one common order greater
   than one. Under the stated finite-ramification cutoff, residue duality and
   the coherent local character give the required power-trace vanishings.
   Newton identities produce the exact nontrivial cyclic intermediate
   extension. Primitive monodromy excludes it. Failed interpolation implies
   the obstruction; no converse is asserted. The short summary now includes
   the pole and cutoff conditions. Ordinary moment vanishing alone does not
   imply this theorem, and arithmetic height bounds are separate.
4. **Shifted-prime transfer of Franel annihilators.** The finite rational basis
   spans products of deformation constants and recurrence coefficients. After
   fixing the output index, one chooses primes avoiding a fixed finite set of
   denominators; the highest denominator power isolates the desired nonzero
   term. The transfer holds for every finite deformation combination in its
   stated scope, without an extra $2J<r$ restriction. Operator irreducibility
   additionally uses the independently proved minimal order and an
   order-attaining telescoper before applying Straub–Zudilin's common-solution
   theorem. The proper-right-factor argument uses Ore division in the correct
   direction.

These are the specific additional constructions in the cited public preprints,
not assertions that traces, Hilbert irreducibility, residue duality, or reduction
modulo primes were invented there. Their articles retain the inspected
predecessors and publication status. No absolute claim of exhaustive historical
priority is added.

## Editorial changes and verification record

- Removed the requested preprint-only introductory sentence and the repeated
  author label from each method card. Scholarly citations and the site's
  authorship/copyright records remain intact.
- Kept the four method cards and their exact-source links. No card was added for
  a website result that uses the established mechanisms identified above.
- Added direct predecessor comparisons at the relevant steps of the Apéry,
  Pasternack, Adler–Moser, double-discriminant, Boros–Moll, geometric-pencil,
  and Mirimanoff proofs, with matching source records.
- Reconciled the general discriminant article and question with the already
  completed exact-valuation proof; the earlier support theorem remains
  separately attributed.
- Checked the Apéry seed, transport, precision and telescoping verifier. It
  reports 14 principal parts, 98 centres, 4,866 coefficient identities,
  9,730 doubling checks, 49,104 precision checks, 60 telescoping identities
  and 10 excluded-class certificates. These finite checks audit the displayed
  formulas; the proof's induction establishes the unbounded statement.
- The local site build, content/link/math checks and 55 JavaScript tests passed
  during the review. The publication workflow reruns the repository's required
  arithmetic checks and verifies the deployed edition against the built files.
  The workflow result, rather than this source note, records completion of
  those deployment checks. Withdrawn website downloads remain disabled.

## Source-access limits

Primary author or publisher texts were used for the decisive new comparisons.
The Mestre ICM exposition, Kuhlmann author chapter, Guàrdia–Montes–Nart
preprint, continuous-Hahn and quasi-orthogonality papers, Cohen–Odoni,
Cohen–Stothers, Bodin, Anderson et al., the Barcelona thesis,
Karapetyan–Hambardzumyan and the retained method preprints were directly
inspected. Preprint and printed-page locators are distinguished above and in
the bibliography.

Golomb–Lempel's publisher abstract supports the stated recurrence/factorization
comparison; its full text was not inspected, so no exact internal theorem
locator is claimed. Helou's publisher record was checked, but its current
captcha-protected PDF was not accessed; the accessible later paper explicitly
records the predecessor. The Yuan–Lu–Schmidt recurrence paper's publisher
abstract and Straub–Zudilin's account were available, but its complete proof
was not obtained. That limitation remains recorded in the Franel method
comparison. Some already verified older sources could not be fetched again;
their existing locators were retained without pretending to a fresh full-text
inspection.

These access limits and the finite extent of any literature search are reasons
to keep the contribution descriptions precise. They do not weaken a proved
family statement, and they do not justify a universal first-method claim.
