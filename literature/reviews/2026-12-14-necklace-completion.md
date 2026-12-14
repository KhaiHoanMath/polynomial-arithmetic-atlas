# Complete factorization of the original 2pq necklace scope

Date: 14 December 2026.

## Scope and outcome

The baseline commit `dc68dc08948a508e7aefd8cd78d92d72fb92613c` contains 860 catalogue entries, including 55 with Partial irreducibility/factorization status. This update completes exactly one existing original scope: `necklace-at-twice-a-product-of-two-odd-primes`, for every pair of distinct odd primes p > q ≥ 5 and every positive substitution exponent. The catalogue therefore has 54 remaining Partial factorization entries. No record is added or narrowed to manufacture completion.

The complete cyclotomic part of P_(2pq) is lcm(X^(p−1)−1, X^(q−1)−1, Phi_6), with each cyclotomic factor simple. The quotient after removal of this part and X is irreducible after every positive power substitution. The Möbius-sum identity also gives every index with radical 2pq. The existing Galois-group statement is unchanged and remains Partial. The broader arbitrary-squarefree-index necklace row is also unchanged. The new proof is not added to the full-group highlights.

## Proof structure and review

The full manuscript supplies an elementary classification of the required balanced eight-term vanishing sums and all possible cyclotomic conductors. It separately excludes inverse pairs of noncyclotomic roots using two eliminations, a proved nonvanishing divided-difference resultant, and Dimitrov's quantitative house theorem. All remaining reciprocal possibilities lie in an explicit finite list.

A sparse factor-reversal argument lifts exponent equations to a Laurent polynomial identity. Its circuit determinant bound preserves all signed cancellations, including zero autocorrelation classes. The required absolute irreducibility after arbitrary separate powers is proved using a modulo-four obstruction and a smooth-point valuation. The six-variable argument covers every substitution power for q ≥ 131. A five-variable refinement covers seeds for q ≥ 67 and is deliberately restricted to substitution exponent one.

For collision-free supports, the exact arbitrary-real eight-mark theorem of Postpischil–Gilbert supplies reconstruction. Every p > 4q is collision-free. The remaining scope contains 53 pairs: 35 seed cases below q = 67 and 18 covered by the refined lifting theorem. Full modular coefficient certificates exclude every possible proper rational factor degree at each of the 35 seeds. A norm obstruction, Smyth's nonreciprocal Mahler bound and 53 simple-root noncube certificates discharge every obstruction in Capelli's criterion and prove all powers.

Separate proof reviews checked the elementary cyclotomic argument, resultant nonvanishing, circuit bounds, denominator clearing, cancellation classes, absolute irreducibility, reciprocal factors, parameter partition and all-power deduction. Exact source-reference and mathematical-notation checks repaired a small number of equation-reference transcription errors before publication. This review is AI-assisted and is not an external human peer review or a formal proof-assistant certification.

## Completed exact verification

- All 4,554 reciprocal gcd cases were replayed over their recorded finite fields. The scope was regenerated independently and compared exactly.
- All 35 seed certificates were replayed, including 64 complete modular factorizations and 447 irreducible finite-field factors. Every factor's coefficients, irreducibility, multiplicity and product were checked; all rational-degree intersections reduce to {0,D}.
- All 53 noncube witnesses were independently checked using standard-library modular arithmetic, including every stored derivative, inverse value and cubic residue test.
- Boundary checks regenerate the 35 + 18 parameter split, check the circuit inequalities, compare the closed cyclotomic formula with independent Ramanujan-sum computations at explicit boundary examples, and check the smallest squarefreeness case.

The seed generation and replay use different FLINT polynomial representations, but share the FLINT arithmetic library. The report does not claim independent library implementations. Full finite-field replay was completed before relocating the seed inputs into the repository; byte hashes and proof-function AST comparisons confirmed that relocation preserved the checked inputs and proof logic.

## Reproduction and preservation

The complete source is `literature/manuscripts/2026-12-14-necklace-completion/necklace-completion.md`, assembled from nine complete sections. The web renderer compares every ordered mathematical expression and records source and output hashes. The LaTeX file is generated from the same assembled Markdown source. Prior necklace proofs remain accessible.

Run:

```sh
python -m pip install -r scripts/necklace_completion_20261214/requirements.txt
python -B scripts/necklace_completion_20261214/verify_all.py --workers 2
python -B scripts/necklace_completion_20261214/render_sources.py --check
npm run build
npm run check
node --test scripts/necklace-completion-edition.test.mjs
```

Both validation and Pages workflows require the complete new certificate replay, source-fidelity check and scoped catalogue regressions. Every earlier deployment prerequisite is retained.

The remaining-scope JSON and CSV list the 54 still-Partial original records. Their question summaries are carried forward from the existing dated audit and are explicitly labelled as such. No solution of those remaining problems is claimed.

## Publication validation

The final local build retained all 860 catalogue entries and produced the expected 788 Proved / 54 Partial / 12 Open / 6 Claimed factorization counts. All 93 catalogue, family-organization and edition regression tests passed. The site checker verified 1,716 pages, 85,878 local links/assets and 16,598 external URL references, including citation keys and rendered mathematics. The 31-page PDF was compiled from the source-faithful LaTeX edition and visually inspected. The final source check preserved all 1,141 ordered mathematical expressions and all 63 distinct equation tags, with no undefined equation reference.
