# Independent attachment-coverage audit

## Scope and result

Compared both prose attachments with their corresponding complete LaTeX reports, the recovered original scope indexes, and the current `2026-12-11-uniform-families` proof chapters and catalogue manifests. This is a coverage and statement-consistency review, in addition to the separate mathematical audits of the dynamical and sparse/norm material.

The two reports are fully represented as 35 proof chapters: 13 from `complete_families_and_uniform_methods(1).tex` and 22 from `complete_irreducibility_families_2026_12_11_round2(1).tex`. The final edition contains 56 manifest rows: 54 new scoped records and two updates to existing records. Those are scoped results, not a count of distinct classical families; several entries split one historical family into different fields or parameter ranges, while other entries combine two variants. The dynamical manuscript is an additional independent source and proof note.

No prose-only mathematical enhancement was found that is absent from the complete proof chapters. Four named enhancements from the first report were initially present only in the proof chapter, without their own current catalogue rows: fixed-first-shape Jacobi, generalized Bessel with fixed nonzero scale, truncated binomial with an indeterminate upper parameter, and connected graph Schrödinger polynomials with independent potentials under arbitrary rational substitution. All four now have separate scoped catalogue rows in the Newton/translation chapter. The more specialized one-moving-potential graph theorem already has a row and does not by itself replace the independent-potentials theorem.

One genuine wording contradiction was found and has now been corrected by the Newton/q reviewer: the Al-Salam–Carlitz I/II row formerly said every base that is not a root of unity gives irreducibility, inadvertently including zero. Its opening now explicitly requires a nonzero base. The row correctly gives the type-I zero-base factors separately.

## First prose attachment: coverage by result

Source: `Pasted text (2)(20261211-105027).txt`, accompanying the earlier all-family report.

| Prose result | Complete proof chapter(s) | Current catalogue coverage |
| --- | --- | --- |
| Positive integral Laguerre through 1806, exact quadratic/quartic exceptions, every power for residual degree at least two | `laguerre-integral-earlier-band` | Superseded by the stronger positive-band row through 2160; earlier proof retained |
| Negative integral Laguerre down to −1806, including the finite triangle and forced zero multiplicity | `laguerre-negative-integral-band` | Separate negative-band row with the exact degree-one boundaries; no extension of the negative triangle to 2160 is claimed |
| Rectangular rook and normalized complete-bipartite matching consequences | Both positive Laguerre chapters | Separate rows through offset 2160; signed rook and positive matching degree-one criteria are distinguished |
| Necklace levels ±1, supported substitutions at coprime levels, norm-exponent all-power extension | `necklace-level-compositions` | `necklace-coprime-supported-compositions` gives the full quantified scope |
| Prime-power levels with size bound or prime-power index, exact dyadic exceptions | `necklace-level-compositions` | `necklace-prime-power-level-uniform`; additional fully factored level-three row included |
| Positive-pencil criterion and 57 continuous-dual-Hahn/Wilson fixed-sum lines | `balanced-continuous-dual-hahn`, `positive-pencil-fixed-sum-families` | Separate Hahn and Wilson rows, with rational fixed pairs and the additional real/rational-difference-square extension |
| Six-family continuous-big-q-Hermite to Askey–Wilson tower at all complex bases | `fixed-complex-q-families`, `askey-wilson-complex-bases` | All six families visible; independent fields, root-of-unity blocks, and zero-base continuations stated |
| Little q-Jacobi at every nonzero complex base with rational substitutions; fixed lower shape at non-root bases | `fixed-complex-q-families`, `fixed-shape-hahn-little-q-jacobi` | Two distinct rows; their different fields and rational versus polynomial substitution scopes are retained |
| Alternative q-Charlier, Al-Salam–Carlitz I/II, positive-base Wall/q-Laguerre/q-Charlier | `fixed-complex-q-families` | Alternative and Carlitz rows, Wall row with the transfers; later q-Laguerre/q-Charlier rational-composition chapters give stronger additional scope |
| Jacobi with every first shape fixed, including singular factorizations | `newton-translation-principles` | A separate scoped row is now included |
| Hahn, q-Hahn, little q-Jacobi, continuous Hahn with fixed shapes, including all singular cases | `fixed-shape-hahn-little-q-jacobi` | Four rows; normalizations and fixed factors are explicit |
| Generalized Bessel with fixed nonzero scale | `newton-translation-principles` | A separate scoped row is now included |
| Truncated binomial with indeterminate upper parameter and arbitrary polynomial spectral substitution | `newton-translation-principles` | A separate generic-upper-parameter row is now included; numerical truncated-binomial questions retain their separate status |
| Multiple Hermite under arbitrary rational substitutions and the one-center boundary | `multiple-hermite-rational-compositions` | Separate row, with at least two active independent centers and complete one-center factors |
| Connected graph Schrödinger polynomials, independent potentials, arbitrary rational substitution | `newton-translation-principles` | A separate scoped row is now included |
| One moving graph potential, exact fixed/moving factorization and degree loss | `one-moving-graph-potential` | Separate row; correctly allows arbitrary matrices and distinguishes rational-map degree loss |

The original scope index has exactly 27 historical Atlas entries. It is not a promise of 27 new catalogue rows. In particular, little q-Jacobi has two separate scopes in one historical entry, and Al-Salam–Carlitz I and II count as two historical entries but are combined in some new rows.

## Second prose attachment: coverage by result

Source: `Pasted text(20261211-105028).txt`, accompanying the round-two report.

| Prose result | Complete proof chapter(s) | Current catalogue coverage |
| --- | --- | --- |
| Integral Laguerre through 2160, all degrees, all powers and every exceptional factor | `laguerre-integral-complete-band`, `laguerre-two-block-newton`, `consecutive-smooth-pell` | Positive-band row; every bound, degree-one exception, and counted fixed-parameter family is explicit |
| Complete rook and normalized matching classifications | `laguerre-integral-complete-band` | Separate rows; forced zero factor in matching is not included in the irreducibility assertion |
| Quadratic-trace Lucas blocks for every integer shape a≥−1 and every index | `quadratic-trace-lucas-factorization` | Separate row includes U and V, the exceptional block, exact prime/power-of-two criteria, and the unit U1 |
| Repeated ordinary Stern binary words of period at most four | `stern-period-four-factorization` | Separate row with all 26 words, all repetition counts, and trailing powers of two |
| Alternating octal Stern indices and the six stated length-six words | `quadratic-trace-lucas-factorization` | In Lucas-row note and full proof chapter; these are specific subsequences, not the whole Stern family |
| Universal Newton polynomial compositions, parameter powers, and exact degree-one/two boundaries | `newton-polynomial-compositions` | Separate method row with all coefficient hypotheses and exceptions |
| Universal Newton rational compositions, sharp universal threshold five | `newton-rational-compositions` | Separate method row; optional quartic subcase is stated with its additional vanishing-coefficient hypothesis |
| Meixner/Krawtchouk, all admissible fixed shapes/cutoffs, rational maps and parameter powers | `meixner-rational-parameter-powers` | Separate rows; Krawtchouk power coordinate remains c=π/(π−1), not π |
| Charlier/Laguerre, exact rational-composition exceptions and all parameter powers | `charlier-laguerre-rational-compositions`, `charlier-geometric-group-proof`, `charlier-laguerre-rational-powers` | Separate rows state the all-degree-four-and-up conclusion and lower-degree boundaries; full factor formulas linked |
| Six fixed-q polynomial-composition transfers | `fixed-q-polynomial-compositions` | Full chapter retained; newer rational-composition rows encompass the stronger higher-degree scope while retaining explicit lower boundaries |
| Al-Salam–Carlitz I/II and q-Charlier, all rational maps with exact cubic/quadratic exceptional loci | `q-charlier-carlitz-rational-compositions` | Separate Carlitz and q-Charlier rows |
| q-Meixner and quantum/affine q-Krawtchouk, all rational maps with exact low-degree loci | `q-meixner-krawtchouk-rational-compositions` | Three rows, with the admissibility and native-power coordinate transformations |
| Big q-Laguerre and q-Laguerre, including second-shape zero | `q-laguerre-rational-compositions` | Separate nonzero-shape, zero-shape, and q-Laguerre rows |
| Full two-integer sparse quartic and one-integer octic classifications | `quartic-octic-complete-factorization` | Two rows with exact exception sets and complete factors |
| Wider real-cyclotomic pullbacks and totally real algebraic-coefficient cubic/quartic norms | `quartic-octic-complete-factorization`, `totally-real-norm-families` | Two norm rows plus full pullback chapter; coefficient-field generation and embedding-wise inequalities are retained |
| Whole undirected Ihara reciprocal/Hashimoto irreducibility answer | `ihara-hashimoto-reducibility` | Existing family row updated with the forest/cyclic distinction and reducibility of every positive-degree Hashimoto polynomial |
| Provenance and exact scope boundaries | `stern-lucas-source-comparison`, `uniform-families-scope-index`, `uniform-classifications-verification` | Full chapters retained |

The round-two original scope index contains 17 historical named Atlas entries plus five additional construction groups. This count cannot be added directly to the first report's 27 because Laguerre/rook/matching and several q-families occur in both reports.

## Count reconciliation

All small count assertions in the two prose attachments were independently recomputed and agree with the current statements:

- The first additional Laguerre interval has 806 parameters, of which 11 are the quadratic exception shapes t²−2 for 32≤t≤42. Hence 795 fixed-parameter families.
- The larger additional interval 1001≤a≤2160 has 1160 parameters and 15 quadratic exception shapes, giving 1145.
- Among those 1145, exactly 18 have a+1 a proper positive perfect power, leaving 1127 all-degree/all-power families. The excluded parameter values are 1023, 1088, 1155, 1224, 1295, 1330, 1368, 1443, 1520, 1599, 1680, 1727, 1763, 1848, 1935, 2024, 2047, 2115.
- In 0≤a≤2160 there are 2161 parameters. The 45 quadratic exception shapes and the additional quartic-only shape a=5 remove 46 distinct parameters: a=23 is already a quadratic exception. Therefore 2115 parameters give irreducibility at every original degree.
- There are 45 exceptional quadratics, each with two integer roots, and two exceptional quartics with one integer root each: 92 surviving roots. The fact that a=23 occurs in two degrees causes no overcount here.
- The negative triangle 2≤n<m≤1806 has 1804·1805/2=1,628,110 pairs. This does not include n=1, which has its separate binomial rule.
- The fixed-sum set has 12+47−2=57 elements; the overlaps are 1/4 and 3/4.
- Nonzero binary words of lengths one through four number 1+3+7+15=26. The six additional length-six words are a separate family.
- The rendered chapter registry records 35 chapters and 6,452 mathematical fragments for the two complete reports. The additional Misiurewicz manuscript/note is separate from those counts.

The larger arithmetic certificate counts, such as 16,383 Pell equations, 1,153 consecutive 43-smooth pairs, 209,458 nonlinear candidates, 29,332 linear candidates, and 423,694 interval inequalities, are copied consistently from the second report. Their independent exact replay belongs to the dedicated Laguerre audit; this coverage check does not substitute count matching for that verification.

## Boundaries that must survive integration

1. Positive integral Laguerre reaches 2160; the independently checked negative triangle reaches only 1806. The unbounded-degree identity above the negative diagonal does not extend the finite negative triangle.
2. Arithmetic statements over Q must not be confused with statements over C(T) or other function fields. Fixed admissible parameters and the remaining independent parameter must remain explicit.
3. The supported necklace theorem assumes gcd(N,C)=1; the noncoprime prime-level theorem has its separate size or index hypotheses and dyadic exceptions.
4. The 57 fixed-sum Hahn/Wilson lines do not assert every positive fixed pair. The supplied counterexample outside the stated band is useful and retained.
5. Complex-base classifications use a specified canceled or monic continuation. Little q-Jacobi, alternative q-Charlier and type-II Carlitz exclude q=0 in these normalizations; type-I Carlitz includes zero with a different, generally reducible factorization.
6. Polynomial spectral substitutions and arbitrary rational substitutions have different scopes. The explicit q=2 continuous-big-q-Hermite rational counterexample and q=−3 Wall polynomial counterexample prevent careless extensions.
7. Parameter powers use the named coordinate: Krawtchouk c=π/(π−1), q-Laguerre t=q^(−α), and the specified native parameters in q-Krawtchouk. They are not interchangeable with powers of another numerical shape.
8. The ordinary Stern recurrence is distinct from the Dilcher–Stolarsky (0,1) recurrence. All-index conclusions concern the displayed Lucas sequences; the Stern conclusions are stated subsequences.
9. Full factorization is compatible with repeated factors and units. The n=0 or k=1 units, forced powers of X, root-of-unity block multiplicities, and the repeated quartic boundary at a=2 are not irreducible polynomials.
10. Exact finite diagnostics support finite claims unless a proved reduction makes their candidate lists exhaustive. In particular, the sparse integer program checks H_a and K_a for −500≤a≤500; it does not itself prove the full two-integer Q_(a,t) classification or any unbounded theorem.
11. Neither report supplies full Galois groups for every new composition family. Existing group results must retain their original field and parameter hypotheses.
12. The dynamical manuscript is independently attributed and retains its unpublished status; its all-period theorem does not resolve the unrestricted small-tail or periodic-critical conjectures, and its global symmetric-group criteria have additional hypotheses.

## Dynamics verification guide

Added `scripts/uniform_families/dynamics/README.md`. It gives the invocation, dependencies, exact integer construction, finite-field Frobenius/gcd certificates, published local factor-degree input, the deductions of the four symmetric groups, the precise scope of the reduced-sextic check, and the distinction between finite diagnostics and the manuscript's uniform theorem.
