# Family curation and navigation review — 13 December 2026

This review implements the requested reading order: mathematical subject, related-family overview, individual polynomial family, exact parameter scope, and proof. It reviews editorial placement and theorem scope; it does not claim an independent reproof of every result in the Atlas.

## Concurrent upstream integration (`3dbfaf20`)

While the reviewed changes were being prepared for publication, upstream advanced by four commits. The semantic merge preserves the reviewed 133-result selection and every concurrent record, proof, scope manifest and validation gate. Upstream appended 26 highlight summaries and 13 new polynomial families; it did not change the old collection or highlight objects.

Of the 26 appended summaries, 24 meet the substantial complete-scope policy. Two stay on the continuous big q-Hermite family page instead of the first glance:

- `continuous-big-q-hermite-quadratic-seed-powers-continuation` is a quadratic seed with additional powers and shifts.
- `continuous-big-q-hermite-minus-one-all-degrees-continuation` factors at every index into powers of the same quadratic block and a linear residual. Its distinct-root seed has degree at most three, despite the unbounded repeated polynomial degree.

Both excluded summaries retain former-highlight routes. The integrated selection therefore has **157 highlights and 43 former-highlight routes**. All 13 new family identities remain. The three upstream overviews—classical finite-group equations, finite-field transform towers and central matrix polynomials—are retained. Weyl folding joins iteration and dynamics; affine Coxeter polynomials join the existing finite Coxeter/Narayana overview; order ideals join lattice and face enumeration. The integrated configuration has **283 polynomial families with exactly one collection home among 69 overviews**; the final build supplies the authoritative catalogue/proof totals.

The appended scopes were checked against their supplied source definitions. Field-only or concatenated scope strings were replaced by explicit polynomial normalizations, independent-variable assumptions and fields. This includes the Witt norm eliminant, the two distinct alpha-permanent normalizations, generic versus finite-field Rédei constructions, Q-transform seed and height data, and generic matrix versus spectral variables. Inseparable zero-level Dickson and unitary splitting extensions are labeled by their distinct-root automorphism groups, with their exact constants and low-rank exceptions, rather than called separable Galois extensions. The source review confirmed these boundary groups before they were included.

The binomial-tree card now advertises exactly its displayed independent-root-potential theorem, with the larger shifted-cover record still available on the family guide. Higher-order Eulerian rational-cover evidence is likewise restricted to the displayed genus-zero theorem. All newly retained numerical families have unbounded natural degree or coefficient ranges; no finite certificate list is promoted. This integration is a definition, scope and organization review, not an independent reproof of every concurrent theorem.

### Integrated build validation

The combined build reports **778 scoped records, 283 polynomial families,
69 collections, 64 shared methods, 157 selected results and 936 proof
chapters**. Every record is mapped and no record or proof note is unassigned.
All 102 composite-source partitions and 453 preserved proof intervals remain
accounted for.

The site check passed for **1,582 pages and 78,767 local links/assets**,
together with citation keys, mathematical rendering and the syntax of 15,519
external URL references. The 157 selected scopes comprise 110 whole-family
scopes, 34 uniform classifications, one finitely exceptional classification
and 12 substantial subfamilies.

The incoming nine classical-omissions suites and seven continuation diagnostics
also passed; the continuation source fingerprints and scoped identifiers
matched. Their evidence and the earlier seven omitted-family suites are
recorded in the companion mathematical review.

The full JavaScript suite was rerun on this combined edition with the same
3,072 MB heap limit: **all 95 tests passed, with no failures or skipped
checks**. The generated catalogue and review agree on every one of the 778
scoped records, and both the original proof routes and the new canonical
destinations pass the preservation checks.

## Original baseline curation (`009b90e`)

### Related-family homes

All **270 polynomial-family guides** now have exactly one home among **66 related-family overviews**. Previously the directory had 62 overviews and 39 loose guides, making 101 directory items. Shared proof methods stay in their own methods directory.

The new omitted families are integrated by mathematical purpose:

| Direction | Integrated families |
| --- | --- |
| Binomial sections and wavelets | Daubechies alongside binomial, central-binomial, Catalan and ordinary truncated-binomial sections |
| Additive and elliptic constructions | Moore determinant levels and Ore scalar pencils with additive/Drinfeld families; Semaev with elliptic torsion and isogeny polynomials |
| Graphs and statistical mechanics | Lattice-gas, Ising and external-field Potts partition polynomials; edge covers; chromatic symmetric polynomials; hafnians |
| Geometry and elimination | Circuit discriminants, sparse eliminants, Chow and Hurwitz forms; tensor invariants have a separate overview |
| Topology | Alexander, Jones, Riley, figure-eight A-polynomials and torus-knot A-polynomials share one knot overview |
| Algebraic combinatorics | Cluster F-polynomials, lattice enumeration and simplicial face polynomials |
| Dynamics | Incomplete-beta levels and iterates sit with iteration and periodic-point equations |

The old `collections/knot-a-polynomials.html` overview is retained as an alias of the unified knot overview, including its family anchors. Family identifiers and scope identifiers are unchanged.

## Selection for “New results at a glance”

The selected list changes from **167 to 133 results**. Forty-one summaries leave the first-glance selection. Six complete, broad omitted-family classifications enter it, and the former combined elliptic/modular trace-table summary becomes two family-specific summaries.

Selection now requires complete factorization/irreducibility **and** an exact Galois action within the stated substantial scope. A general algorithm, unresolved seed action, containment bound or unresolved parameter slice is not promoted as a complete classification. Complete irreducibility by itself remains a useful theorem on the family guide.

The list still includes major complete subfamilies with natural mathematical significance: all prime-degree Daubechies polynomials, all levels of the two unrestricted integer elliptic families, all positive-shape parameter regions, and the substantial integral Laguerre range. This selection is editorial; it does not change the truth or status of a theorem excluded from the first glance.

Generic-line statements keep independent affine-line parameters and characteristic zero in their scope. They do not assert the same group after arbitrary numerical specialization or after setting every activity equal. The all-degree Daubechies Galois record remains partial; its highlighted prime-degree theorem is complete.

### Removed because the displayed scope still has a group limitation or a procedural remainder

- `perron-sixteen-complete-dyadic-ranges` — Perron coefficient sixteen in all proved dyadic ranges. The selected coefficient-sixteen ranges omit an unresolved dyadic stratum and are secondary to the unrestricted coefficient-valuation-three theorem.
- `shifted-factorial-finite-exceptions` — Shifted factorial sections with the complete finite exception list. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `newman-symmetric-outer-complete` — Symmetric-outer Newman pentanomials under every power. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `necklace-numeric-level-classifications` — Necklace levels at all indices in the prime-power range. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `affine-q-krawtchouk-rational-compositions` — Affine q-Krawtchouk at every cutoff. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `al-salam-carlitz-i-complete-compositions` — Al-Salam–Carlitz I at every defined complex base. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `al-salam-carlitz-ii-complete-compositions` — Al-Salam–Carlitz II at every defined complex base. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `big-q-laguerre-all-shapes` — Big q-Laguerre with every admissible second shape. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `charlier-rational-compositions` — Charlier under every rational spectral map and parameter power. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `integer-chebyshev-adjacent-complete` — Adjacent Chebyshev combinations at every integer coefficient. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `factorial-multisections-all-coefficients` — Factorial multisections with arbitrary integer middle coefficients. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `hahn-fixed-real-shapes` — Hahn polynomials for all real shapes in the orthogonality range. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `ihara-whole-polynomial-classification` — Whole Ihara–Hashimoto polynomials for every graph. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `laguerre-free-shape-rational-compositions` — Laguerre with a free shape under every rational spectral map. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `meixner-rational-compositions` — Meixner with every admissible fixed shape. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `necklace-derivatives-all-powers` — Necklace derivatives and critical values. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `one-moving-matrix-potential-complete` — One moving matrix potential. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `odd-degree-trinomial-powers` — Odd-degree trinomials at every prime-power level. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `q-charlier-rational-compositions` — q-Charlier under every rational map and parameter power. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `q-laguerre-rational-compositions` — q-Laguerre under rational maps and multiplicative shape powers. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `q-meixner-rational-compositions` — q-Meixner at every admissible fixed shape. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `quantum-q-krawtchouk-rational-compositions` — Quantum q-Krawtchouk at every cutoff. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.
- `integer-salem-boyd-complete` — Salem–Boyd polynomials at every integer linear seed. The displayed Galois statement leaves an unresolved seed, parameter range, exceptional analysis, or an unevaluated general procedure.

- `iliev-xu-hahn-all-triples` — Iliev–Xu’s bivariate Hahn conjecture. The irreducibility theorem is complete, but the displayed general group remains an orbit-computation procedure; its fully evaluated diagonal does not justify highlighting the whole parameter range.

### Moved to the family guide as a narrower parameter band or low-degree construction

These are not mathematical downgrades. Their exact results and proof links remain accessible. The first glance emphasizes broader uniform theorems and intrinsic named families.

- `hermite-six-second-rows` — Hermite Wronskians with second row of length at most six.
- `binomial-taylor-complete-rational-shapes` — Binomial Taylor sections at thirds, quarters and fifths.
- `fixed-half-taylor-power-groups` — Square-root, three-halves and five-halves Taylor sections.
- `gegenbauer-half-integral-band` — Gegenbauer polynomials at 27 half-integral parameters.
- `hahn-centered-shape-uniform-powers` — Centered Hahn groups at fifteen symmetric shapes.
- `hahn-fixed-shape-uniform-powers` — Hahn groups at eighteen ordered endpoint shapes.
- `jacobi-endpoint-one-through-nine` — Jacobi endpoint parameters one through nine.
- `laguerre-fixed-rational-bands` — Laguerre polynomials at 72 rational parameters.
- `monic-seeds-through-three` — Powers of every monic seed of degree at most three.
- `ternary-necklace-coefficients` — Cubic trinomials with a valuation gcd that is a power of two.
- `cubic-trace-pullback-groups` — Cubic pullbacks at every real cyclotomic trace.
- `quartic-trace-pullback-groups` — Quartic pullbacks with bounded real input roots.
- `totally-real-cubic-norm-region` — Cubic norm polynomials over the full totally real coefficient region.
- `totally-real-quartic-norm-region` — Quartic norm polynomials and the exact zero-trace boundary.
- `zernike-orders-zero-through-nine` — Zernike radial families through order nine.
- `factorial-multisections-natural-power-actions` — Natural exponential sections at eleven consecutive steps.
- `quartic-sextic-integral-levels` — Integral quartic and sextic trinomials under every power.

### Newly selected complete scopes

- `omitted-cluster-f-complete-20261213` — Cluster F-polynomials on generic affine lines; Every non-initial cluster variable with principal coefficients over a characteristic-zero field; independent generic affine-line parameters and every power substitution.
- `omitted-torus-knot-a-complete-20261213` — Torus-knot A-polynomials under every coordinate power; Every coprime torus-knot pair \(p>q\ge2\) and every longitude and meridian power, over \(\mathbb Q(M)\).
- `omitted-simplicial-face-complete-20261213` — Simplicial face and hypergraph independence factors; Every finite simplicial complex on its actual vertices; factorization over every field, and independent generic affine lines in characteristic zero.
- `omitted-edge-cover-complete-20261213` — Edge-cover factors for every finite simple graph; Every finite simple graph with independent edge variables; factorization over every field, and independent generic affine lines in characteristic zero.
- `omitted-hafnians-complete-20261213` — Hafnians and uniform hypermatching sums in every size; Every block size \(k\ge2\) and positive multiple \(N=km\), with independent block variables. Generic affine-line groups are over \(k_0(\mathbf a,\mathbf b)\), \(\operatorname{char}k_0=0\).
- `omitted-hyperpfaffians-complete-20261213` — Normalized hyperpfaffians in every even order; Every even block size \(k\ge2\) and positive multiple \(N=km\), using the normalized partition polynomial with coefficients \(\pm1\). Generic-line groups are in characteristic zero.

### Stable links

Each removed highlight has a `formerHighlights` entry on its actual family. The former result anchor and any aliases route to the corresponding retained scope. The underlying catalogue entries, proofs, source attributions and their status labels are not deleted.

## Six remaining mixed chapters

A scan of explicit primary-note ownership identified six chapters still directly owned by more than one family without an interval partition. Their proofs are now kept once as shared arguments, and **16 individual family application notes** give the normalization, coefficient field, exact scope and deduction. Each common source body is assigned as one lossless interval, retaining all source anchors.

| Original chapter | Separate family applications |
| --- | --- |
| `charlier-laguerre-affine-actions` | Charlier; Laguerre |
| `askey-wilson-all-base-groups` | Askey–Wilson; continuous dual q-Hahn; continuous q-Hahn |
| `al-salam-chihara-all-base-groups` | Al-Salam–Chihara; q-Meixner–Pollaczek |
| `perron-mignotte-specializations` | Perron; Mignotte; necklace levels; integral trinomial levels |
| `natural-factorial-group-actions` | Factorial multisections; cosine sections; sine residual sections |
| `elliptic-trace-actions` | Primitive elliptic division polynomials; specialized modular polynomials |

The common proofs remain shared because the same inertia, resolvent or trace argument proves several applications. Duplicating a proof into multiple files would obscure that dependency. The family notes identify it explicitly and supply local definitions rather than beginning with “as above”.

The elliptic application notes distinguish primitive vectors modulo sign from primitive lines, with kernels `{±I}` and scalar matrices respectively. The q-family notes explain the relevant parameter changes and define the zero-base inertia subgroup. The sine application removes its forced zero before applying the common factorial theorem.

No explicit primary note remains multiply owned by different families without a recorded interval partition.

## Verification

The final build reports 270 polynomial families in 66 collections, 63 shared
methods, 745 scoped records, 133 selected results and 911 proof chapters. All
745 records are mapped, and no proof note or record is unassigned. The 102
original composite sources have 453 preserved proof intervals; the new family
application notes are separate from those original intervals.

`npm run check` passed for all 1,540 generated pages, 76,629 local links and
assets, 15,211 external URL references, citation keys and rendered mathematics.
The external-reference check validates the recorded URLs; it is not an
availability check of every external website. The seven omitted-family
certificate suites passed after removal of the obsolete workspace-specific
output path.

The organization tests compare every preserved source interval, ordered TeX
expression and anchor with the original rendered proof. They also require
exactly one directory home for every polynomial family, working former-result
routes, canonical proof links and consistent status totals. The Pages workflow
attached to the publication commit records the remote verification and release
status.

The full JavaScript suite passed **95 tests**, with no failures or skipped
checks, using
`node --max-old-space-size=3072 --test --test-concurrency=1 scripts/*.test.mjs`.
The lower heap ceiling prompted garbage collection within the available
workspace memory; no check was removed or weakened. The final run covers
scope rendering, status totals, native disclosures, filters, shared URLs,
former-result routes, every preserved proof interval and canonical anchors.

## Final selection audit

A second pass compared every retained summary's displayed parameter scope with its irreducibility and Galois conclusions. It removed the remaining Iliev–Xu orbit-test summary, restricted the Borisov highlight to coprime positive parameters, and kept the little q-Jacobi all-base card to its complete two-independent-shape theorem. These changes do not alter the broader catalogue records or their proofs.

The beta highlight now includes the cyclic power-map boundary when either index is one; the alternating/symmetric iterated formulas are explicitly restricted to both indices at least two. The torus-knot card defines every exponent and gcd used in its group formula and specifies the nonabelian convention. The Potts card treats the empty-graph unit separately from a zero root.

The final selection is **133 results**; **41 former highlights** route to their family scopes. The mathematical audit concerns displayed scope and selection, not an independent reproof of every theorem in the site.

### Final displayed-scope verification

A final read of all 133 retained titles, parameter scopes, factorization statements and group statements found no additional finite seed or unresolved family requiring removal. The little q-Jacobi card now links only its two-independent-shape evidence; the broader one-shape records remain on its family guide. Explicit characteristic-zero function fields were restored to the fixed-cutoff, monomial-parameter, graph-activity and generic-line cards where the linked theorem already imposed them.

The Gould–Hopper card now distinguishes arithmetic irreducibility over \(\mathbb Q(y)\) from its diagonal geometric cyclic action and states the exact extra quadratic-core sign condition. Semaev summation is explicitly restricted to \(m\ge2\); arbitrary nonzero multiplication weights apply to the independent inputs, with an unweighted output, as in the proved corollary. The Moore card states constant levels and independent inputs and separates the trivial rank-one group from the rank-at-least-two constant-field action. The figure-eight card specifies its nonabelian normalization, coefficient \(B(M)\) and arithmetic/geometric fields. These are scope and definition corrections against existing proofs; they do not claim an independent reproof of all historical Atlas mathematics.
