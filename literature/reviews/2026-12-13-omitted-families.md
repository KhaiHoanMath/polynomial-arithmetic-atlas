# Important omitted polynomial families — source and proof review

## Scope and catalogue comparison

The comparison used repository commit `d0451a76d08672ade120fcb4f8977d7051752f11`, whose built catalogue contained **714 records**. It checked the rendered definitions and parameter scopes, not just names. The original publication inventory of 479 records is a historical subset of that catalogue.

This edition adds **25 scoped records**, **24 proof notes**, **22 family guides**, **two shared-method guides**, and **three comparison guides**. It also refines the existing Thue–Morse record, included among those 22 guides but not counted as a newly omitted family. After preserving the concurrent Galois-completion edition, the resulting local build has **745 records** and **270 family guides**; that other edition contributes six additional records. These counts do not mean that 25 unrelated new polynomial families or 25 historically new theorems have been discovered. Two records describe shared methods, several records share a family, and many conclusions are explicit deductions from published theorems.

Twenty of the 21 omitted-family guides give complete irreducibility/factorization and exact Galois conclusions in their stated parameter fields and ranges. The Daubechies guide gives all-degree irreducibility but deliberately retains a partial all-degree group status. A generic coefficient-line result is stated as such: it does not determine the group of every numerical specialization of the original multivariate invariant.

There is no finite, canonical universe of all important polynomials. This is a broad review of omissions in finite-field arithmetic, elliptic curves, dynamics, topology, elimination theory, tensors, statistical mechanics, cluster algebras, graph invariants and quantum-optical matching sums. The machine-readable [scope manifest](../../content/named-updates/2026-12-13-omitted-families/scope-manifest.json) records the exact edition.

## Family-by-family results

The filenames in this table are proof-note slugs below the public [proof directory](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/proofs.html). A geometric group means the group after extending the constant field to an algebraic closure.

| Family | Complete scope and conclusion | Proof note |
| --- | --- | --- |
| Moore determinant levels | Every prime power, rank and constant level. Nonzero levels are absolutely irreducible, with additive geometric group and precisely the coefficient Frobenius arithmetic action. Zero levels have explicit orbit factors. | `moore-determinant-levels` |
| Semaev summation polynomials | Every elliptic curve in every characteristic, every number of summands, and all nonzero integer multiplication weights. Degree `2^(m−2)`, regular group `(C2)^(m−2)`, and no new constants. | `semaev-summation-groups` |
| Incomplete-beta levels and iterates | All positive integral indices and every iterate over `Q(T)`. Exact symmetric/alternating first-level groups, full iterated root actions and all constant fields. | `incomplete-beta-levels-and-iterates` |
| Figure-eight A-polynomials | Every simultaneous positive longitude and meridian power. Geometric dihedral group of order `2m`, exact arithmetic cyclotomic semidirect product and complete abelian-factor convention. | `figure-eight-a-coordinate-powers` |
| Torus-knot A-polynomials | Every coprime positive torus-knot pair and both coordinate powers. Complete cyclotomic factors, exact groups and constants, including a nonsplit arithmetic quotient; abelian factors and mirrors are included. | `torus-knot-a-factorization` |
| Circuit A-discriminants | All circuits, with primitive lattice relation and coefficient signs retained. Absolute irreducibility, exact degree and symmetric generic-line groups; all powers. | `circuit-discriminant-groups` |
| Hyperdeterminants | All formats, including defective formats and factors of dimension one. Complete existence criterion, exact degrees, symmetric generic-pencil groups and all powers. | `hyperdeterminant-pencil-groups` |
| Sparse eliminants and resultants | Every tuple of finite nonempty supports. Essential-subsystem criterion and lattice-index/mixed-volume multiplicity; reduced generic lines have full symmetric groups. | `sparse-resultant-all-supports` |
| Generic tensor-pair eigenvalue polynomials | All positive form degrees and unrestricted and symmetric generic tensor pairs. Complete resultant degree, symmetric group and every spectral power. | `tensor-pair-eigenvalue-groups` |
| Chow forms | Every geometrically integral projective variety in characteristic zero. Absolute irreducibility, total degree `(r+1)d`, symmetric generic-line group and component multiplicities for cycles. | `chow-form-line-groups` |
| Hurwitz forms | Geometrically integral varieties regular in codimension one, degree at least two. Matrix-coordinate degree `r(2d+2g−2)` and symmetric generic-line group. | `hurwitz-form-line-groups` |
| Lattice-gas partition polynomials | All finite hypergraphs with independent interactions; also all finite simple graphs with fixed nonzero pair interactions. Active components give all factors and symmetric groups. | `lattice-gas-partition-groups` |
| Ising partition polynomials | Every fixed nonzero coupling and independent vertex activities. Active edges have `b_e² ≠ 1`; components give all factors and groups. A separate exact zero-coupling contraction is included. | `ising-partition-groups` |
| Potts external-field polynomials | Every fixed color parameter over every field, with independent vertex/edge variables. Symmetric component groups for `q ≠ 1`; complete degeneration at `q=1`. | `potts-external-field-groups` |
| Cluster F-polynomials | Published absolute irreducibility for every non-initial principal-coefficient cluster variable. All generic affine lines and their powers have exact symmetric/wreath groups. | `cluster-f-polynomial-groups` |
| Chromatic symmetric polynomials | Every connected `n`-vertex graph in every `N ≥ n+1` color variables. Absolute irreducibility and symmetric generic-line groups; the uniform bound is sharp. | `chromatic-symmetric-irreducibility` |
| Simplicial face/hypergraph independence polynomials | Every finite complex on its actual vertices. Minimal-nonface components give all absolutely irreducible factors; generic-line groups and joint independence are determined. | `simplicial-face-factorization` |
| Multivariate edge-cover polynomials | Every finite simple graph, including zero polynomials and forced edges. Exact residual-constraint factorization and componentwise generic-line groups. | `edge-cover-factorization` |
| Hafnians and perfect-matching partition polynomials | All hypergraphs after deletion of edges in no perfect matching. Allowed components are exactly the absolutely irreducible factors; all generic hafnians and uniform hypermatching sums are covered. | `hafnian-perfect-matching-factors` |
| Normalized hyperpfaffians | Every even block size and every positive multiple of that size, in every characteristic for absolute irreducibility; all generic-line groups and powers in characteristic zero. | `hyperpfaffian-all-orders` |
| Daubechies spectral polynomials | Irreducible over `Q` in every positive degree. Exact discriminant and Pell square criterion. Every prime degree has full symmetric group, with an all-prime proof and exact small cases. Finite published groups are recorded; all-degree alternating containment is not proved here. | `daubechies-polynomial-arithmetic` |

## Reusable proof arguments

### Generic coefficient lines and isolated Kummer valuations

If `F` is absolutely irreducible of total degree `D` in characteristic zero, then `F(a+bT)` is irreducible over the independent coefficient field and has both groups `S_D`. Irreducibility follows from a polynomial automorphism. A general plane section and classical characteristic-zero sectional monodromy give the symmetric group. The extra choice of an origin and scale on a line is a purely transcendental extension and does not change the group.

For every positive `r`, the polynomial `F(a+bT^r)` has geometric group `C_r wr S_D` and arithmetic group

`(C_r)^D ⋊ (S_D × Gal(k(mu_r)/k))`.

At the prime `F(a)=0`, exactly one seed root has valuation one and all other roots are units; the seed splitting extension is unramified. Conjugating this valuation separates every radical coordinate. This proves the Kummer independence required for the full wreath group. The exact constant field is `k(mu_r)`. The proof is [shared explicitly](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/generic-hypersurface-line-groups.html).

For every nonconstant rational map `R=A/B` of degree `r`, the same generic-line construction gives the degree-`rD` polynomial `B^D F(a+bR)`. If the inner geometric and arithmetic groups are `H` and `G`, and its exact constant field is `C`, the geometric group is `H wr S_D`. The arithmetic group consists of tuples in `G^D ⋊ S_D` having the same restriction to `C` in every coordinate; the constants are exactly `C`. Isolated inertia at each prime `F(a+c b)=0`, together with the incidence-field description, proves the full base group. This formulation includes nonsplit constant-field quotients.

For partition polynomials with independent interactions, every rational spectral map `R` has geometric pullback group `H_R wr S_n`, where `H_R` is its monodromy. The decoupled stratum supplies independent copies of `H_R` in individual fibers. Fixed pair couplings use a separate deletion-and-inertia argument for powers. Their scopes are not conflated. Disconnected powers have one common cyclotomic multiplier rather than independent copies of the same constant-field action.

### Multiaffine factors and combinatorial constraints

Factorization of a multiaffine polynomial partitions its variables. For a polynomial with constant term one, normalized factors are coordinate restrictions. A crossing interaction or minimal nonface contradicts the relevant monomial coefficient. For perfect-matching sums, variables in different factors must occur together in a monomial; intersecting allowed edges cannot do so. These two versions explain component factorizations for lattice gases, face polynomials, edge covers, hafnians and normalized hyperpfaffians.

The proofs work over every coefficient extension and therefore establish absolute irreducibility. Generic-line groups are separate consequences, with independent line parameters visible in each statement.

### Independent elliptic sign changes

For `r` independent points on an elliptic curve, the coordinate extension over their independent x-coordinates has group `(C2)^r`, including in characteristic two. The x-coordinate of their sum has stabilizer exactly the diagonal sign subgroup. Its root field is the corresponding normal fixed field, so the group is `(C2)^(r−1)` and that root field already splits the polynomial. Nonzero integer multiplication weights preserve the stabilizer, because multiplication by `2a` is a nonzero elliptic endomorphism for every nonzero integer `a`, in every characteristic.

The note includes the explicit rational quartic

`3249Y^4 − 19120Y^3 − 14424Y^2 + 2560Y + 2256`

with splitting field `Q(sqrt(7),sqrt(61))`, derived from `y²=x³−x+1` and input coordinates `0,2,4`. A radical formula and a four-element orbit prove irreducibility; symbolic resultant and norm identities check the displayed coefficients.

## Source correction: the beta discriminant

The final odd-degree sentence in Bouw–Ejder–Karemaker, Remark 2.4.1, is contradicted by the normalized polynomial

`B_(5,5)(X)=70X^9−315X^8+540X^7−420X^6+126X^5`.

Its level discriminant is exactly

`Disc_X(B_(5,5)(X)−T) = (3^9 · 70^4 · T² · (T−1)²)²`.

The first-level arithmetic and geometric groups are both `A_9`. More generally, when both beta indices are odd, the arithmetic constant is `sqrt((-1)^((d−1)/2)d)` and disappears exactly when `d` is a square. This correction concerns the specified sentence, not the paper's geometric iterated-monodromy theorem. That theorem is used with its precise exceptional types, neither of which is a polynomial beta type. The arithmetic descent is proved using local Vandermonde signs and their parent-child products. Ejder’s 2022 paper, Theorem 6.1, already proves the general arithmetic/geometric index bound two; that result is explicitly credited. The beta calculation specifies the exact quadratic constant and the whole finite-level action. The alternating first-level discriminant is treated separately from the product-discriminant criterion.

## Daubechies: a complete prime-degree theorem

For every prime `n`, the degree-`n` polynomial `P_(n+1)` has group `S_n` over `Q`. For a prime `n+1 < p < 2n+1`, the shifted binomial truncation has exactly two Newton edges of horizontal lengths `r=2n+1−p` and `ell=p−n−1`. The tame inertia permutation has type `(r)(ell)`. When `n` is prime these lengths are coprime, so powers isolate the two cycles. Nagura supplies a suitable `p` for every prime `n≥23`, and the remaining prime degrees are explicitly handled. Prime-degree transitivity gives primitivity, Jones gives alternating containment, and the original two-cycle permutation is odd. A separate exact degree-five certificate closes that case.

The local calculation must retain both cycles: treating the valuation-zero root cluster as unramified would be incorrect. The proof also gives the precise sufficient condition `n+4≤p≤2n−2` and `gcd(n,p−1)=1`. This does not settle general even composite degrees. The all-index group status remains partial, while the prime-degree result has its own scoped highlight.

## Existing coverage and explicit remaining limits

The following searches did not warrant duplicate family records: weighted graph Laplacians, signless Laplacians, graph Schrödinger characteristic polynomials, independently weighted matching residuals, Kirchhoff/matroid basis polynomials, generic Pfaffians, generic permanents, and the standard classical and basic-hypergeometric systems. Their existing definitions already contain the relevant parameter scopes.

The existing `thuemorse-polynomials` record is preserved and expanded to all finite integral-base Mahler products and every positive-characteristic multiplicity. Its original dyadic factorization and rational group were already in the Atlas. This is a refinement, not an omitted family.

Daubechies is a name/application omission with an existing arithmetic ancestor: `P_(n+1)` is the middle derivative of `1+X+...+X^(2n)`, divided by `n!`. Its all-index irreducibility follows from a published binomial-truncation theorem by a fractional-linear transformation. It is not the central-binomial Taylor polynomial, which has different coefficients. Dilcher–Ulas Conjecture 9.1 is the precise all-index group question for this same polynomial after `X -> −X`. The search did not locate a later all-index proof, and no such proof is asserted here.

The fixed nonzero pair-interaction, nonzero Ising-coupling and independently weighted preferred-color Potts symmetric-group theorems hold over every field. Their tame power classifications require the exponent to be prime to the characteristic. General independent many-body groups retain the characteristic-zero scope.

Zero Ising couplings contract blocks and replace ordinary spectral exponents by block sizes. The four-vertex path with couplings 2,0,0 gives `1+xT+yT^3+(xy/4)T^4`, with geometric group `A_4`, arithmetic group `S_4` over `Q(x,y)`, and constants `Q(sqrt(-3))`. The complete proof and exact discriminant are included. The general contraction identity is included, but the unweighted symmetric-group theorem is not applied to the resulting general weighted-exponent problem. The tensor-pair theorem keeps both tensors generic, and the chromatic symmetric theorem keeps its color bound. These are hypotheses in the results and remain visible in the catalogue.

## Verification and attribution

The mathematical audit checked constant fields, root actions, unit/zero boundaries, primitive coefficient normalizations and multiplicities. It corrected an initial Moore example: for `q=4` over `F_2(x)`, the arithmetic group is `V_4 ⋊ C_2`, of order eight, hence the dihedral square group; it is not `A_4`. The general Moore theorem was unaffected. The proof notes retain the corrected example.

Source inputs are cited at theorem or proposition level in each note: Kadets for sectional monodromy; Diem for elliptic summation geometry; Bouw–Ejder–Karemaker for geometric iteration and Ejder for the arithmetic index bound; Ottaviani for classical GKZ degrees; D'Andrea–Jeronimo–Sombra for sparse-resultant conventions; Sturmfels for Hurwitz forms; Cao–Keller–Qin for F-polynomial irreducibility; Schinzel for a direct predecessor of the sharp chromatic symmetric range; and Khanduja–Khassa–Laishram, Klappenecker and Dilcher–Ulas for the distinct Daubechies inputs.

Exact certificate scripts are retained in [scripts/omitted_families](../../scripts/omitted_families/). They check normalization identities and explicitly stated finite examples; the general conclusions use the written proofs. These checks do not constitute Lean formalization or external peer review. Build, link, rendered-math and catalogue-status results are recorded in the verification report for the final integrated edition.

## Final integrated verification

The rebased edition passed the full build and release check: **745 catalogue records, 270 family guides, 895 proof chapters and 167 curated results**. The checker validated **1,507 pages and 76,019 local links/assets**, together with citation keys and rendered mathematics. All **91 JavaScript tests** passed, with zero failures or skips. All **seven exact certificate suites** passed, including the independently reviewed Daubechies prime-degree base cases. The final ownership report has no unassigned notes or records.

The [machine-readable verification record](2026-12-13-omitted-families-verification.json) records the baseline, preserved concurrent Galois-completion edition, counts and exact commands’ outcomes. Both validation and publication workflows replay the seven new certificate suites. The build outputs remain rendered-only; the source proofs and certificate programs remain available in the repository.
