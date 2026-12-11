# Family organization, scope review, and proof preservation

Date: 12 December 2026.

Baseline: `b379657afc069bb24b07601d73ea3633c6c5706c`.

This revision reorganizes the existing mathematics by polynomial family. It
does not add catalogue records or turn partial statements into uniform theorems.
The original proof bodies, manuscripts, and finite certificates remain inputs.

## Resulting edition

| Item | Count |
|---|---:|
| Scoped catalogue records, unchanged | 647 |
| Family guides | 247 |
| Shared-method guides | 40 |
| Original mixed sources partitioned | 92 |
| Notes produced by those partitions | 430 |
| Family application notes added | 12 |
| Total family and method proof notes | 637 |
| Selected results | 73 |
| Distinct families represented in the selection | 68 |
| Original expressions preserved in split sources | 30,810 |
| Relocated section anchors | 1,261 |

The note count grows because mixed chapters become separate reading units.
It is not a count of newly proved theorems. The build contains 1,142 HTML pages.

## Reading structure and overlaps

The proof directory is now a searchable family directory. A family guide first
states the current complete or substantial results, then lists every scoped
catalogue record with independent irreducibility and Galois determinations.
Principal proofs are visible; additional arguments, earlier proofs, and smaller
ranges remain accessible in a separate disclosure. Methods used by the family
have explicit links.

The previous contributions page's repeated report summaries are replaced by one
curated result register. The four categories contain 54 whole-family results,
two finitely exceptional results, 13 uniform classifications, and four
substantial subfamilies. A result can be a complete irreducibility classification
while its composed Galois action remains undetermined.

The old uniform scope URL now presents the current family scope index. Its
original source comparison is retained once as a dated source record. The
current review page is concise; the earlier reviews remain in one history page.
Composite-note URLs retain correspondence lists and every previous section
destination, rather than competing with the new family guides.

### Representative separations

- Positive and negative integral Laguerre results, the generic composition
  results, rook polynomials, and complete-bipartite matching polynomials have
  distinct family statements and normalization conventions.
- The integer quartic and octic classifications are separate. Relative cubic
  and quartic norm criteria, and the real-cyclotomic arguments used by Lucas and
  Stern families, are independently located and cross-linked.
- Hall–Littlewood, Jack, and Macdonald have separate higher-rank and rank-two
  notes. Connected Newton-face and boundary-specialization arguments are shared
  methods. The common Macdonald specialization proof is not duplicated.
- Al-Salam–Carlitz I and II, quantum and affine q-Krawtchouk, and q-Charlier
  receive exact individual rational-composition application notes. Their fixed
  base, free parameter, cubic boundaries, quadratic degenerations, and linear
  cases remain explicit.
- Ordinary Bernoulli, diagonal Nörlund–Bernoulli, and Eulerian finite-certificate
  results are separate. Ordinary Stern, Dilcher–Stolarsky Stern, and
  Stern-number coefficient polynomials have different family guides.
- Lamé and Lissajous, lemnatomic and Carlitz division, classical modular and
  elliptic division, and Coxeter and Ihara constructions are separated.
- Simplex, Hamming, Golay, hexacode, and Reed–Muller weight enumerators have
  individual family guides. Their common MacWilliams and regular-action
  arguments are preserved once.

## Scope review

The review focused on the exact boundaries that can be lost when a theorem is
moved away from its original setup. It did not treat a successful transcription
or a finite computation as an independent proof of every infinite theorem.

1. **Laguerre.** The nonnegative band remains `0 <= a <= 2160`; the negative
   band remains `-1806 <= a <= -1`. Degree-one binomial criteria, forced zero
   multiplicities, and the exceptional degree-two and degree-four factors are
   retained. No expanded power-composition Galois group is inferred.
2. **Newton compositions.** The polynomial and rational substitution thresholds
   and the special quartic condition stay distinct. The substitution is
   independent of the transcendental parameter. The two general theorems are
   method records, not new named families.
3. **q-families.** Fixed nonzero non-root-of-unity bases, root-of-unity blocks,
   zero-base continuations, and generic shape fields retain separate hypotheses.
   Quantum and affine q-Krawtchouk use different base and parameter transports.
4. **Symmetric functions.** Parameter fields with rational or complex constants
   are distinguished from algebraic closures of those fields. The rank-two
   forced binomial has different rational and complex factorizations. Higher-rank
   base groups are not asserted for coordinate-power root sets.
5. **Necklace levels.** Numerical statements explicitly require `N >= 2`, with
   their additional coprimality, prime-power, or coefficient-size restrictions.
   Generic-level groups do not become groups for every numerical specialization.
6. **Norm and sparse criteria.** The coefficient field, every real embedding,
   zero-trace boundary, and relative-to-rational norm transfer remain explicit.
   The three quartic boundary factors are supplied where the split proof refers
   back to them.
7. **Taylor parameters.** The selected positive half-integral parameter range is
   `a = 1` or an odd prime; an ambiguous phrase that could include `a = 2` was
   removed.
8. **Dynamical portraits.** The proposed uniform Misiurewicz theorem keeps its
   `Claimed / Source checked` distinction. The four independently certified
   finite symmetric groups remain visible on the family page and outside the
   prominent uniform-result list.
9. **Finite Stern and pencil scopes.** Short binary-word classifications, finite
   seeds, and the small fixed-sum pencil list remain family-level results. The
   general matrix-pencil method has its own method guide.
10. **Elliptic constructions.** The two unrestricted integer progressions at
    every level qualify as substantial subfamilies. Primitive division roots
    use the quotient by the two global signs; modular roots use the quotient by
    all scalar units. Twisting preserves these quotient actions; the shared
    semistability and exact-image proof is for the displayed untwisted models.

The fixed-shape Hahn endpoint and centered classifications also qualify as a
substantial uniform classification, with transcendental cutoff and every
degree. This does not assert every numerical cutoff or extend a group theorem
through parameter powers.

## Attribution check for the elliptic progressions

The notes retain Serre's classical seed examples and the earlier study of the
second surface. Harris B. Daniels, *An infinite family of Serre curves*,
Theorem 1.6, treats `Y^2 + XY = X^3 + u` and describes an explicit exceptional
set with at most twelve remaining possible exceptions. It is cited as an
antecedent, not as a theorem already stating the two exception-free integer
progressions in this Atlas. The family application notes invoke the written
local-image proof and its exact hypotheses. No historical-priority claim is
made. [Author's paper](https://hdaniels.people.amherst.edu/Serre_Curves.pdf).

## Verification evidence

The integrated local build and `npm run check` passed. The check inspected
**1,142 pages**, **53,847 local links and assets**, **13,165 external URL
references**, all citation keys, and rendered mathematics. External URL
references here are checked as document references, not claimed to have all
been fetched afresh.

All **73 JavaScript tests** passed. These include the eight new migration tests
and twelve catalogue tests. The migration tests independently inspect the
generated pages and verify:

- contiguous source partitions with no gaps or overlaps;
- exactly one occurrence of every preserved interval;
- unchanged proof prose and coefficient fingerprints, allowing only link and
  heading presentation changes;
- exact ordered TeX hashes and counts for all 30,810 expressions;
- every original anchor in its owning interval;
- no extra mathematics or duplicate anchors from structural ancestor wrappers;
- one correct legacy destination for each of the 1,261 moved anchors;
- direct internal links to the current proof locations, including article links.

The existing source-to-manuscript fidelity checks and every mathematical replay
job remain required. Both validation and publication workflows now explicitly
run the new migration tests after building. The public output remains rendered
pages and display assets, with source inputs and downloads excluded.

Local DOM interaction checks supplement these tests. Actual browser layout and
the complete public file set are checked on the deployed edition; their final
release status is recorded by the publication workflow rather than assumed by
this pre-publication review.

The live-browser review identified an HTML-escaping defect in plain-text
summary inequalities. The follow-up corrects all three summary fields in the
catalogue, contribution cards, family guides, and both scope-index routes. A
browser-DOM regression now checks the complete scope and both conclusion texts
for all 73 selected results, preventing a literal `n<m` or `0<a<b` from being
interpreted as an HTML element. The mathematical source statements are unchanged.
