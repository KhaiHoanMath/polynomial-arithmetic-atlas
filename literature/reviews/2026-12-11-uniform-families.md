# Uniform families and dynamical portraits: mathematical and publication review

Date: 11 December 2026.

This review concerns the two supplied complete-family reports, their two prose
summaries, the supplied Misiurewicz manuscript, and their integration with the
existing Atlas. It is a focused proof and source review of these additions,
together with global site validation. It is not an assertion that every
unrelated theorem in the Atlas has received a new complete proof audit.

## Publication scope

The edition adds 54 scoped catalogue records and revises the existing
Ihara–Hashimoto and quadratic Misiurewicz records. The resulting catalogue has
647 records. These count specified fields, normalizations and parameter
ranges; they are not a count of distinct named classical families.

The two complete reports are preserved in 35 full proof chapters, with an
additional dynamical portrait note. The earlier 266 chapters remain, giving
302 proof chapters. Two explanatory articles add the Newton/genus and
primitive-matrix-pencil methods to the methods index. The general Laguerre
articles and the source-specific October-preprint diagram now link to the
independent current classifications.

Both recovered companion archives passed their original complete SHA-256
manifests. Their assembled TeX files match the uploaded files byte for byte.
The preserved sources and the website adaptation are separate files. An
independent read-only comparison checks all 6,452 mathematical expressions
against the original TeX, together with source hashes and chapter anchors.
Only equivalent set-difference notation, declared operators and one array
spacing instruction are normalized; mathematical content is unchanged.

## Principal mathematical conclusions

| Family or method | Scope adopted | Boundary retained |
| --- | --- | --- |
| Integral Laguerre | Every degree and power for integer parameters from 0 through 2160, with the complete quadratic/quartic exceptions | Degree-one binomials have a separate criterion; the parameter is bounded |
| Negative integral Laguerre | Every degree for parameters −1806 through −1, after exact removal of the zero factor | The finite negative triangle was not extended to 2160 |
| Rook and matching | Exact reciprocal and square-substitution transfers from the positive band | Signed degree-one rook exceptions and the matching zero factor are explicit |
| Necklace levels | All-index coprime/size criteria, prime-power indices, supported powers, selected complete noncoprime levels, and the additional trinomial scopes | The unrestricted noncoprime-level problem is not declared complete |
| Newton expansions | Every rational substitution and parameter power in degree at least five | The quartic counterexample proves sharpness; separate quartic subfamilies are stated |
| Primitive matrix pencils | Noncommutation is equivalent to absolute irreducibility in the stated symmetric/Hermitian and positive nonsymmetric classes; every polynomial substitution survives | Primitivity, positivity and the polynomial substitution hypothesis remain explicit |
| Hahn/Wilson | Every index on the 57 specified fixed-sum lines | Remaining parameters stay independent; unrestricted numerical shapes are not covered |
| Classical and q families | The exact fixed/free shapes, numerical bases, singular continuations and low-degree exceptions in the reports | q=0, roots of unity, and different power coordinates have separate rules |
| Multiple Hermite and graph potentials | Every independent rational substitution in the specified function fields | One-center and disconnected/fixed-factor cases are fully separated |
| Ordinary Stern and quadratic-trace Lucas | All 26 nonzero words of lengths at most four and every repetition; all Lucas indices and integral shapes a≥−1 | This is the ordinary Stern recurrence, and not all integer Stern indices |
| Sparse quartics, octics and norm families | Complete classifications under the displayed integer or embedding-wise algebraic hypotheses | Coefficient fields must generate the stated number field; residual factors and multiplicities are retained |
| Ihara–Hashimoto | Every nonconstant whole polynomial is reducible for finite undirected graphs, including the specified loop/multiedge convention | Forest reciprocals are units; arbitrary residual groups remain undetermined |
| Misiurewicz portraits | Precise uniform manuscript range, local splitting formulas, conditional global criteria and certified finite examples | The uniform theorem is labelled Claimed/Source checked; remaining general conjectures stay Open |

Every new composition record keeps its full-group column separate from
irreducibility. Earlier arithmetic and geometric group results retain their
original scope and are not silently promoted to larger substituted actions.

## Proof checks and exact computations

### Laguerre

The positive 2160 proof was checked through its factor-degree reduction,
two-block valuations, finite Pell reduction, integer-root elimination and
large-degree prime bounds. Complete independent replay checked:

- all 16,383 Pell equations and the 1,153 consecutive 43-smooth pairs;
- 209,458 nonlinear candidates and 29,332 linear candidates;
- the exact list of 92 surviving integer roots;
- all 423,694 large-degree prime-interval inequalities.

The earlier 1806 proof was also preserved and replayed: 2,007,108 small-factor
candidates, 21,103 independent local exclusions and 295,970 prime-product
blocks. Its reported mathematical outputs agree with the recovered originals.

The negative replay covers all 1,628,110 rows and 6,184,009 prime witnesses.
Newton polygons settle 1,627,861 cases; positivity or the cubic argument
settles 244; five final cases have separate exact integer-sign or finite-field
certificates. The final five-case report is regenerated byte for byte.

The power argument was checked separately: a norm valuation gcd and the
Erdős–Selfridge theorem exclude prime powers in the root field, with the
signed binomial and fourth-power boundaries retained where necessary.
The counts 2,115, 1,145 and 1,127 for fixed-parameter sequences were
independently recomputed.

The earlier concern about arXiv:2610.10614v1, Lemma 6.1(iii), remains a
source-specific statement/proof concern. The new 2160 proof does not use it,
and proves the overlapping arithmetic classification independently. The old
diagram now says this explicitly.

### Newton, q families and pencils

The Newton rational-composition theorem received a second conceptual check.
When intermediate coefficients vanish, its exact local indices are
`e_j=n−max{i≤j:γ_i≠0}`. These give the required genus lower bound. The
permutation-module comparison uses Müller, Lemma 4.15(a), together with the
included holomorphic-differential argument. It does not use the classification
of finite simple groups or Hilbert-specialization finiteness assumptions.
The parameter-power ramification argument, primitive denominator clearing and
sharp quartic obstruction were all checked independently. The explanatory method articles include exact counterexamples showing that positive genus alone is insufficient without the group hypothesis, and that positivity and the uniform weight range in the nonsymmetric pencil criterion cannot simply be dropped.

Seventeen recovered exact programs and an independently reconstructed
20-check program verify the normalizations, exceptional low-degree loci,
quartic Bézout certificates and residual genus calculations. These exact
finite inputs support their specified proof steps; finite example sweeps
are not used as universal irreducibility arguments.

The pencil proofs were checked through the invariant partition of leading
slopes, the positive trace identity, the unramified/total-ramification
intersection and the commuting factors. The manuscript corrects a small
omission in Laishram's 2014 printed theorem: at `(α,n)=(-2/3,3)` the group is
`A_3`, as its Lemma 2.3 and a direct Eisenstein/discriminant calculation show.
It is still primitive, so the pencil application remains valid. The fixed shapes in the 57-line summaries explicitly retain their rationality assumptions.

The explanatory pencil also supplies a checked rational-substitution counterexample: its irreducible pullback under every polynomial map splits into two irreducible quadratics under the displayed degree-two rational map. Exact resultants exclude cancelled pole factors; the identity and both factor discriminants are included in the structural diagnostics.

The web summaries were checked independently of the full proofs. This caught
and corrected an ambiguity in the Al-Salam–Carlitz base summary: its
non-root-of-unity irreducibility clause now explicitly requires `q≠0`, in
agreement with the separately stated zero-base factorization.
The rational-composition chapter summary also retains the nonzero-base
hypothesis. The little q-Jacobi definition explicitly excludes constant
spectral maps, and the zero-shape big q-Laguerre summary describes a complete
factorization: after a rational pullback, its factors need not be linear.

### Necklace, sparse families and norm descent

The necklace review checked both coefficient square obstructions, the
classical trace divisibility, prime-square lifting, all dyadic exceptional
factors, supported-exponent criteria, and the complete `P_6−3` residual.
Primary source locators were checked in Schur, Selmer, Mazur–Petrenko and
Banerjee–Kundu. Both recovered diagnostic reports reproduce byte for byte
(5,792 and 5,440 checks), supplemented by 124 independently constructed
integer identities. The infinite conclusions use the written proofs.

The sparse cross-review checked the quartic house bound over every totally
real field, the complete integer quartic/octic exception sets, coefficient
field generation in the norm lemma, and distinctness of the two split
quartic-norm factors. It also checked the ordinary Stern transfer matrices,
the cyclotomic trace blocks and the Lucas companion index sets.

Three unchanged programs replay 26 word matrices, 312 transfer identities,
166 product/square-composition identities, three finite-field certificates,
1,670 quadratic-trace checks, and 1,001 examples each of the one-parameter
quartic and octic. The latter program does not scan the full two-integer
quartic family; that theorem has a separate elementary proof.

The one-moving-potential proof was checked for rational degree loss. A star
center example has a fixed zero factor that disappears under `G=1/X` after
clearing denominators. Independent determinant checks cover that boundary,
the explanatory positive-pencil example and 80 small graph normalizations,
including loops and parallel edges. The universal graph statements use their
written determinant and circulation-space proofs.

### Dynamical portraits

The normalized portrait definitions, complete-section restriction, integral
disk estimates, grid/codimension argument and parameter thresholds were
examined in the supplied manuscript. Its local-group and global conditional
statements are presented with their distinct hypotheses. The uniform theorem
retains a provisional review label. Repeated independent checks of the central
local, geometric and lattice steps found no definite gap, but this review is
not an exhaustive independent verification of every argument and dependency.
Its unpublished status is a bibliographic fact, not evidence against the proof.

The four quadratic portraits `(6,3)`, `(6,4)`, `(6,5)` and `(7,3)` have
independent finite proofs of the groups `S_96`, `S_192`, `S_465` and `S_189`.
All eight finite-field factorizations were regenerated and each factor was
certified by the Frobenius/gcd criterion. Goksel's published local
factor-degree restriction, combined with subset-degree intersections,
proves their rational irreducibility without invoking the new uniform
theorem. The proof note supplies the primitivity, prime-cycle and parity
deductions. The reduced sextic identity and discriminant are checked
separately; its group argument is also written out.

For odd prime dynamical degree, scaling and branch blocks prevent an
unqualified full-symmetric-group conclusion. The periodic-critical case,
composite degrees, remaining small tails and additional global discriminant
hypotheses keep their separate statuses.

## Reproduction and site validation

`scripts/uniform_families/README.md` gives the complete commands, pinned
dependencies, source inventory and scope of each suite. Large ledgers are
compressed losslessly with hashes for both stored and original bytes.
Replays use temporary directories and leave every preserved input unchanged.

The new uniform-family job is required by the deployment workflow. All
previous proof-verification jobs remain required. Site checks validate the
content graph, all local links and mathematical rendering; catalogue tests
verify independent statuses, source-review filters and retained broad-family
boundaries. The published-site check compares every page and display asset
with the build and checks that research inputs remain outside the website. Desktop and mobile rendering was inspected; a long existing Gegenbauer exception list received line-break opportunities to prevent horizontal page overflow on the proof and contribution indexes.

The detailed result-to-attachment mapping and independent count reconciliation
are in `2026-12-11-uniform-attachment-coverage.md`. No general claim of
historical priority follows from this source comparison or from successful
finite verification.
