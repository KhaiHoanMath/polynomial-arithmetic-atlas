# Independent review: factored quadratic, cyclic, Dickson and Morse fibers

Date: 14 December 2026. Reviewed against the supplied `Factored_Atlas_Galois_sources_2026-12-14(1).zip` extraction. This review is an independent mathematical reading and exact certificate replay; it is not a claim of formal proof verification or historical priority.

## Verdict and integration decision

**No substantive mathematical correction was identified in the assigned six TeX sources.** The proofs justify complete results within their stated scopes. They do **not** justify upgrading the broader zero-shape big q-Laguerre record for an arbitrary rational spectral map.

The following four separate family notes can be marked proved for factorization and Galois groups, with their hypotheses visible:

| Note | Completed scope | Essential qualification |
|---|---|---|
| Quadratic rational fibers | Every degree-two rational map over every characteristic-zero coefficient field; every nonzero base, index and positive parameter exponent; rational full-orbit descent | Includes nonsplit quadratic forms. The power-map boundary and finite cycles must remain explicit. |
| Cyclic rational fibers | Every cyclic rational map over algebraically closed characteristic-zero constants; all degrees, bases and exponents; complete rational full orbits | Arithmetic over a general field assumes the displayed split normal form `G=M(H^d)` with both Möbius maps defined over that field. |
| Dickson fibers | Every progression of nonzero Dickson levels for degree at least three, and every rational full orbit in every positive Dickson degree; every parameter exponent and source Möbius map | Opposite levels share their geometric field. The arithmetic constants are real cyclotomic, with full cyclotomic level constants added in rational descent. |
| Morse and simply branched rational fibers | Every rational map with the specified simple finite branch fibers at levels distinct modulo roots of unity; every infinite-order progression and parameter power; complete rational `X^d-X+c` progression family | The general theorem keeps its branch and level conditions. All rational bases are covered only for the explicit `X^d-X+c` family and the other separately proved regimes. |

The graph–Kummer chapter belongs in a **shared method note**, with no independent named-family row or extra family count. Its graph theorem handles arbitrary nonzero cycle constants as a finite Kummer extension; the closed Smith/conductor formula is expressly for **positive rational** cycle constants.

The uploaded sources were not edited. Four new scoped metadata records and one method metadata file were written at the parent's request, listed below. Their existing broad parent row is unchanged.

## Sources read

- `quadratic_maps/quadratic_zero_shape_chapter.tex`
- `quadratic_maps/quadratic_rational_norm_chapter.tex`
- `cyclic_maps/cyclic_zero_shape_chapter.tex`
- `dickson/dickson_joint_groups.tex`
- `morse/morse_scaled_fibers.tex`
- `report/graph_kummer_method.tex`

The scope manifest and relevant supplied independent reviews were also read, including the separate Morse/rational, Dickson, and graph–Kummer audits. The conclusions below were checked directly against the mathematical proofs rather than inferred from those audit verdicts.

## 1. Quadratic rational maps

### Branch discriminant and factors

For a coprime degree-two rational map `G=U/V`, the polynomial

\[
\Delta(Z)=(u_1-Zv_1)^2-4(u_2-Zv_2)(u_0-Zv_0)
\]

is a nonconstant linear polynomial or a squarefree quadratic. The proof by the primitive polynomial `U-ZV` correctly excludes a constant or repeated-root discriminant: over algebraically closed constants those possibilities would make the discriminant a square and contradict the irreducibility of `U-ZV` over the rational function field. The degree in the spectral coordinate remains two because its leading coefficient cannot vanish identically in the transcendental parameter.

For `Delta != lambda Z`, every level has a simple nonzero branch point after any positive parameter power, so each displayed quadratic remains geometrically irreducible. Distinct levels cannot share a spectral root because coprimeness would force both `U` and `V` to vanish. The multiplicity formula for a base of order `ell` is exactly the count of its repeated residue classes.

### Complete joint square-class calculation

The collision graph has vertices at the scaled nonzero branch values. For an infinite-order base it consists of finite paths; for a root of unity it consists of paths and whole cycles. Shared branch points on a path do not produce a square-class relation. A leaf valuation removes an edge, proving independence by induction. Whole cycles give all relations.

In the finite-order cycle case, with

\[
d=\gcd(\ell,h),\quad L=\ell/d,\quad
c=\max(0,r-\ell+d),\quad \rho=r-c,
\]

the listed supports `E_a={a,a+d,...,a+(L-1)d}` are the complete cycle supports contained in the first `r` levels. Their incidence relations are independent. The geometric group has rank `rho` and is exactly the subgroup of root exchanges with zero parity on each cycle.

The arithmetic constant from a complete cycle has square class `kappa^L`. Thus only an odd cycle with nonsquare `kappa` adds a quadratic constant. Several such cycles add **one common** `sqrt(kappa)`, not separate constants: their arithmetic parity characters must all agree. The proof's normalization of cycle squares to monic polynomials makes this valid even when the branch values themselves are not in the coefficient field.

### Power boundary and rational full orbits

When `Delta=lambda Z`, odd parameter exponent gives one moving quadratic extension and possibly `sqrt(q)` as a constant. Even exponent gives only a constant extension, generated by the stated square classes. The signs `epsilon_j=u+(j-1)v` are exactly the allowed characters, and the individual square criterion is exact.

For a rational quadratic map with a finite nonzero torsion branch ratio, the branch field has degree at most two, so the only possible nontrivial ratio orders are `2,3,4,6`. For order greater than two, the nonzero rational trace expresses a branch value in the appropriate cyclotomic field. The opposite-value case requires only the rational square of a branch value. These observations correctly support the rational full-orbit descent.

The cyclotomic factors `Phi_a(U,Dt^s V)` are irreducible because the geometric group is transitive inside a level and the arithmetic cyclotomic quotient is transitive on primitive levels. The monic cycle polynomials transform without an untracked scalar, so the claimed arithmetic bit action is exact. The order-three example correctly produces the extra `sqrt(7)` in the joint constants. The separate full-orbit power boundary reduces to one binomial of degree `2 ell`, and its stated constants and constant-polynomial orbit factorization are correct.

## 2. Cyclic rational maps

### Scope and normal form

Over algebraically closed characteristic-zero constants, a finite-order Möbius transformation is diagonalizable and conjugate to multiplication by a root of unity. Its invariant field is generated by a power. Thus `G=M(H^d)` is precisely the cyclic rational-map class there. Over an arbitrary field the same assertion does not classify every twisted form; the manuscript explicitly imposes the normal form over the coefficient field. This distinction has been retained in the metadata.

### Composite radical degrees and cycles

Each nonboundary fiber has a simple nonzero zero or pole. The forest proof is valid for **composite** `d`: in the completed local field over algebraically closed constants, all the other edge functions are units with `d`th roots; the remaining edge has valuation `+1` or `-1` and gives degree `d` by Eisenstein. No prime-degree-only Kummer shortcut is used.

Removing one edge per cycle leaves a forest. The product of radicands on every cycle equals `gamma^L`, so the same root `eta`, with `eta^d=gamma^L`, can normalize every cycle. The field generated by forest roots over `k(zeta_d,eta)` has the geometric degree `d^(r-c)`; the matching upper bound excludes further constants. The exact arithmetic action is the affine action with common cyclotomic multiplier and cycle sum equal to the phase of `eta`.

The equivalent constant-field expression using `gamma^(1/d0)`, where `d0=d/gcd(d,L)`, follows by Bézout and is valid for all composite degrees. Multiple cycles do not yield independent copies of that same constant extension.

### Complete boundary and full-orbit descent

At `G=lambda T^d`, the reduction by `g=gcd(d,s)` produces `g` geometric factors of degree `d/g`. Each arithmetic factor is the product over one irreducible factor of the constant polynomial `Z^g-aq^(j-1)`; recovery of that constant from a spectral root proves the orbit degree exactly.

The joint boundary field is `K(t,theta)`, with `theta^(d/g)=delta t^(s/g)`, and the coprimality of the reduced exponents rationalizes it over `K`. Hence its constants are exactly the stated `K`, including the additional `d`th root of `q` when there is more than one distinct level. The affine label action and its congruence condition follow directly from the images of these generators.

In rational full-orbit descent, nonboundary cycles can only come from opposite rational branch values. The constants are the stated cyclotomic compositum, enlarged by a `d`th root of `gamma^2` exactly when that cycle occurs. At the full-orbit power boundary the relevant degree is `N=d ell`; the cyclotomic order is **`d ell`**, not merely `lcm(d,ell)`. The example `X^4-t^(2s)` with odd `s` correctly has constants `Q(i)` and geometric group `C_2`.

## 3. Dickson fibers

The identity

\[
D_e(u+a/u,a)=u^e+a^eu^{-e}
\]

provides an explicit degree-`2e` dihedral deck cover. For `e>=3`, its action on the `e` Dickson roots is faithful and transitive. Its finite branch support consists of the two nonzero opposite values. No square root of the Dickson parameter `a` is required as an arithmetic constant in the chosen model.

Two levels have the same finite branch support exactly when they differ by sign. Their geometric splitting fields coincide. Distinct sign classes have disjoint finite branch supports, and the intersection with the **entire preceding compositum** can ramify only at infinity. Riemann–Hurwitz forces that intersection to be trivial. Since zero is unramified, the same argument proves invariance under every positive parameter power.

The auxiliary field with the necessary roots of unity has geometric degree equal to its elementary degree upper bound. This proves regularity before adjoining cyclotomic constants. The root-fixing kernel is exactly the possible simultaneous reflection and cyclotomic inversion. If a paired block is present it imposes the congruence modulo `2e`, rather than just modulo `e`; this is why the real-cyclotomic order changes when opposite levels occur. The resulting exact constants are `k(zeta_M+zeta_M^-1)`.

For rational full orbits, evaluating `D_e` at a spectral root recovers the level root of unity, so `Q(zeta_n)` really is contained in the splitting field. The CRT conditions fixing the full constant field are `h=1 mod n`, `h=±1 mod M`. The possible extra involution exists exactly when `gcd(n,M)` divides two. Consequently the stated degree `phi(lcm(n,M))/epsilon` is correct, including all small `n` and overlaps between the cyclotomic orders.

I checked the even-level carry formula directly from the images of the radical coordinates. Its parity records the switch of sign representative, and the manuscript does not assume that its chosen cyclotomic lifts form a homomorphic section. The degree-one and degree-two full-orbit cases are correctly separated from the faithful dihedral calculation. Möbius changes preserve root fields and factor degrees because no root is a constant spectral value and the cleared numerator and denominator remain coprime.

## 4. Morse and simply branched rational fibers

### Symmetric group and parameter powers

The finite inertia groups are generated by transpositions. Their normal closure is the whole group: the quotient cover would be branched at most over infinity, which is impossible in characteristic zero by Riemann–Hurwitz. A transitive permutation group generated by transpositions is the full symmetric group.

For a positive power substitution, intersect the original splitting field with the cyclic cover of the parameter line. A nonzero finite branch transposition maps trivially into that intersection quotient because the cyclic cover is unramified there. Since a transposition normally generates `S_d`, the intersection is trivial. This proves that the entire `S_d` action, not only irreducibility, survives every positive parameter exponent.

### Independence with overlaps

The multiplicative group generated by the nonzero branch values and levels is finitely generated. Quotienting by torsion produces a free abelian group. A real linear functional can separate the level images because pairwise level quotients are not roots of unity. Sort the levels by this functional and choose a branch value of minimal functional value. Its new scaled branch point cannot be a branch of an earlier level: equality would produce a branch value with strictly smaller functional value.

The new field therefore contains an inertia transposition absent from the entire earlier compositum. The same normal-closure argument proves that the intersection with the entire compositum is trivial. This is stronger than pairwise linear disjointness and correctly proves `S_d^r` even along overlap chains and with a shared zero critical value. Since the arithmetic group fixes each displayed factor and the geometric group already attains the product upper bound, the exact constants are the original coefficient field.

The rational extension correctly uses projective ramification. A ramification point at source infinity over a finite branch value is included; an affine leading-coefficient drop alone is not treated as ramification. Under the stated finite simple-branch hypothesis, Riemann–Hurwitz gives at least `d-1` finite branch values, so a nonzero finite branch value is automatic for `d>=3`.

### Complete rational trinomial family

For `X^d-X+c`, the critical points are simple and have distinct critical values. The unique rational zero-critical-value boundary is `(d,c)=(2,1/4)`. The argument excluding a rational ratio between distinct critical values for nonzero rational `c` is valid: two circles confine all conjugates of the pure radical to at most two points, and the subsequent integral norm divisibility excludes a degree at most two in the remaining higher-degree cases. The small degrees are separately handled.

For `c=0`, ratios of critical values are roots of unity. Rational ratios can only be `±1`; the opposite-level exception occurs precisely in odd degree, with the exact common-field identification `alpha -> -alpha`. Thus the all-rational-base classification is complete. The square quadratic boundary has the stated common moving quadratic field for odd parameter exponent and purely constant square-class field for even exponent. Its factor and multiplicity rules are exact.

## 5. Shared graph–Kummer theorem

For a finite loopless multigraph, the integer fundamental-cycle rows have an identity block on chord coordinates. Subtracting an arbitrary relation's chord coordinates leaves a relation supported on a forest; leaf valuations force it to vanish modulo `d`. This proves that the displayed cycles generate **all** radical relations, for every composite as well as prime degree.

Products of the chosen edge roots recover the cycle radicals. Conversely, after choosing the forest roots and all cycle radicals, every chord root is recovered from its cycle identity. The upper degree bound `d^r` over those constants equals the geometric lower bound, proving that the constant field is exact. For each constant automorphism, the affine cycle equations have precisely `d^r` solutions. The action therefore describes the entire arithmetic group. Duplicate parallel factors are synchronized by the cycle equations, and merging identical root sets preserves the faithful action. The empty-edge case is separated correctly and does not artificially adjoin roots of unity.

For positive rational cycle constants, a positive radical lying in a cyclotomic field generates a real subfield of an abelian extension. It is normal over `Q`, and its real binomial conjugates can only be itself and its negative. Therefore its square is rational. This reduces every possible prime-radical relation to zero for odd `d`, and to the half-exponent quadratic relations for even `d`. The fundamental-discriminant divisibility criterion is exact. Consequently

\[
[K:\mathbb Q]=\varphi(d)\frac{|B|}{|B\cap R|}
=\varphi(d)\frac{|B+R|}{|R|}
\]

and the appended-column Smith formula works modulo composite `d`. The Kronecker parity equations give the exact cyclotomic action. Restriction to the cycle radicals is the matrix transpose on phase vectors; the manuscript correctly quotients its possible kernel.

## 6. Literature verification and attribution

Only primary mathematical texts were used for technical inputs.

1. **Koekoek–Swarttouw, 1998 report, §3.11, equation (3.11.4)**. Read the author-hosted PDF at <https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=93>. The normalized monic recurrence directly yields the zero-second-shape product. The 1996 arXiv edition has different equation numbering; it should not be substituted for the cited 1998 equation without changing the reference. The attached manuscripts correctly cite the 1998 equation.
2. **Milne, Fields and Galois Theory, v5.10, Theorem 5.30 and Remark 5.32**, <https://www.jmilne.org/math/CourseNotes/FT.pdf>. Checked the Kummer correspondence, degree and perfect pairing used by the radical arguments. The graph-specific independence and exact constants are proved in the supplied chapter.
3. **Serre, Topics in Galois Theory, notes by Darmon, §4.4**, <https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf>. Checked the Morse symmetric-group results (Theorems 4.4.1 and 4.4.5), finite inertia generation (Proposition 4.4.6) and the characteristic-zero one-branch consequence (Corollary 4.4.7). These are classical inputs, not the source of the new joint-level formulas.
4. **Abhyankar–Cohen–Zieve, Bivariate factorizations connecting Dickson polynomials and Galois theory, Trans. AMS 352 (2000), 2871–2887**, author page <https://websites.umich.edu/~zieve/papers/acz.html>. The author page verifies the bibliographic identity and classical Dickson/dihedral provenance. The PDF extraction has unreadable font encoding in the available search interface, so I do not claim a fresh readable inspection of its §4. The supplied chapter's complete elementary single-cover proof was checked independently. The same Dickson identity was checked in the readable primary manuscript below.
5. **Zieve, Bivariate factorizations via Galois theory, with application to exceptional polynomials**, <https://websites.umich.edu/~zieve/papers/biv.pdf>. Read its introduction, printed p. 4, for the Dickson identity, and §2 for the connection between root orbits and irreducible factors. It is not presented as a source for the supplied joint constant-field formulas.
6. **Moree, On the distribution of the order and index of g (mod p) over residue classes III**, <https://arxiv.org/pdf/math/0405527>. Read Lemmas 1–2 on pp. 4–5: the conductor of a quadratic field is its fundamental discriminant in absolute value, and the cyclotomic automorphism acts through the Kronecker character. These lemmas are unconditional. The GRH assumptions in other parts of that paper are not being imported into the graph theorem.
7. **Baril Boudreau–Perucca, Kummer theory for function fields**, <https://arxiv.org/pdf/2407.10783>. Checked its introductory scope: geometric Kummer degree/group calculations reduce to constant-field information. Used as context; the supplied graph proof supplies its explicit hypotheses and calculations directly.

No search result was taken as evidence of priority for the classifications. The literature citations distinguish definitions, classical inputs and the supplied proofs.

## 7. Exact certificate replay

Every program was read before execution. Programs were copied with their required TeX sources into `reviews/factored-checks`; execution and all new JSON output occurred there. The supplied original sources and certificates were not overwritten.

Working directory for every command:

`/workspace/scratch/3f00b64ebfd6/reviews/factored-checks`

Interpreter for every command:

`/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python`

Each command was exactly that interpreter followed by the absolute working-copy path in the second column. All seven exited with code zero and produced no stderr. The runs used up to four concurrent workers, so elapsed times are wall times under that replay load.

| Certificate | Relative script path | Observed checks | Wall seconds |
|---|---|---:|---:|
| Quadratic core | `quadratic_maps/verify_quadratic_zero_shape.py` | 965,619 assertions | 27.499 |
| Quadratic rational full orbit | `quadratic_maps/verify_quadratic_rational_norm.py` | 4,841 assertions | 17.229 |
| Cyclic core and descent | `cyclic_maps/verify_cyclic_zero_shape.py` | 6,362 assertions | 22.937 |
| Dickson identities and CRT | `dickson/verify_dickson_identities.py` | 18 Laurent + 24 cyclotomic + 2,760 CRT + 1 quartic = 2,803 | 1.386 |
| Independent Dickson permutations | `graph/audit_dickson_permutations.py` | 63 rational + 340 general cases | 1.040 |
| Graph–Kummer | `report/verify_graph_kummer_method.py` | 7 groups + 104 Smith/class calculations + 5 independent number-field degrees | 6.046 |
| Extremal Morse branches | `morse/verify_morse_extremal_branches.py` | 8 cases, 32 private-branch steps, one nonpolynomial rational-map example | 0.736 |

Selected diagnostic details:

- Quadratic tests independently factor over `Q(t)` and compare square-class ranks; the full-orbit verifier checks nonsplit opposite branches, orders three/four/six, monic cycle descent and boundary factors.
- Cyclic tests use integer Smith forms and exhaustive modular kernels at composite degrees, as well as actual polynomial factorizations and arithmetic permutation closure.
- Dickson groups are constructed as permutations and their orders and orbits computed by Schreier–Sims, independently of the predicted order formula.
- Graph tests include number-field primitive-element degrees, rather than only recomputing the claimed Smith formula.
- The Morse tests deliberately include overlap chains, a zero critical value and parameter powers that kill the zero inertia while preserving the private nonzero transpositions.

Exact commands, exit codes, runtimes, and log locations are recorded in `reviews/factored-checks/replay-index.json`; each script has a separate `.run.json`, stdout log and stderr log. `reviewed-source-hashes.json` records the hashes of all six reviewed TeX files and seven replayed scripts and confirms byte identity between the original extraction and the copied source files. These finite checks support, but do not replace, the proofs for unbounded parameters.

## 8. Metadata delivered for integration

Only the following five files were written in the shared repository:

- `content/named-updates/2026-12-14-factored-atlas/big-q-laguerre-quadratic-fibers.json`
- `content/named-updates/2026-12-14-factored-atlas/big-q-laguerre-cyclic-fibers.json`
- `content/named-updates/2026-12-14-factored-atlas/big-q-laguerre-dickson-fibers.json`
- `content/named-updates/2026-12-14-factored-atlas/big-q-laguerre-morse-fibers.json`
- `content/named-updates/2026-12-14-factored-atlas/graph-kummer-joint-constants.json`

Each cover file has one new scoped record with ID `<slug>-joint-groups`, anchor `<slug>-theorem`, and `insertBefore` equal to the verified existing ID `big-q-laguerre-zero-shape-rational-factorization`. Every record belongs to the existing family `big-q-laguerre`. The graph file has `entries: []` and primary-source method metadata.

Recommended highlight organization: one expanded **zero-shape rational fibers** highlight in the big q-Laguerre family, with clear sublinks for quadratic, cyclic, Dickson and Morse/simple-branch regimes and a retained link to the earlier shifted-power result. These are complete large stated scopes, not isolated parameter examples. The graph method can be linked as shared background without inflating the family count. The general arbitrary-map row must retain its prior unresolved joint-group status.

## Corrections required

**None to the assigned mathematical source statements.** Integration must preserve the scope distinctions above, source numbering, field distinctions, repeated-factor multiplicities and the exact arithmetic actions. The earlier affine-power result must retain prior attribution and should not be recounted as a newly discovered family.
