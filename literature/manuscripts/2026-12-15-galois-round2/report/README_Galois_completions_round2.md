# Galois groups of factored Atlas families — second research dossier

14 December 2026

## What is delivered

The PDF contains complete mathematical proofs for the exact scopes in
`Completed_Galois_scopes_2026-12-14.json`. The CSV is a concise audit of
the fifteen factorization-parent records whose Galois status was still
“Not determined” at the reference commit. Twelve of those parents gain
complete subscopes in this continuation. Their broad parent statuses
remain unchanged outside those subscopes.

The ledger contains sixteen theorem scopes. Fifteen map to the twelve
catalogue parents just described. The additional symmetric-conic
boundary `C02` is a supporting extension: its Carlitz application at
`q=-1` lies outside the current rational-composition parent, which
assumes a base of infinite multiplicative order.

Reference repository commit:
[dc68dc08948a508e7aefd8cd78d92d72fb92613c](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/commit/dc68dc08948a508e7aefd8cd78d92d72fb92613c).

The audit independently replayed 615 ordered editions and found 860
scoped records, including 27 strict undetermined-group records. Among
those 27, three have “Factored as specified,” twelve have “Factorization
criterion,” eleven are irreducibility scopes, and one is probabilistic.
These are exact catalogue counts, not a claim of worldwide open status.

## Mathematical highlights

- Joint scaled products for every rational cubic spectral map and every
  geometrically indecomposable rational quartic map.
- All rational spectral maps with symmetric, alternating (degree at
  least five), or cyclic geometric monodromy, including every sign or
  pure-power boundary and nonsplit cyclic forms.
- An explicit Klein-four quartic family with geometric group
  `C2^(n+1)` and exact joint constants `Q(sqrt(-q))` for `n >= 2`.
- Powered rational Newton-conic parametrizations, with all exceptional
  shifts and all smooth-conic coefficient boundaries, including coalesced
  poles, exact field intersections, additional even-power factor splitting,
  and nonsplit extensions. The exceptional q-Charlier base `q=-1/3` is included.
- Reciprocal Krawtchouk conics at every cutoff and rational shift,
  transferred to Meixner shape `-N`. The unit-shift arithmetic part for
  general `N` is a complete effective classification using one explicit
  number-field binomial factorization; it is labeled accordingly.
- Carlitz quadratic and cubic residuals at every permitted primitive
  order; all indices at primitive cube and fourth roots follow with
  the retained lower-residual proofs.
- Alternative q-Charlier quadratic and cubic residuals at every permitted
  primitive order, completing all indices at primitive cube and fourth
  roots with the retained proofs.
- Explicit rational examples with complete proofs: the quartics
  `X^4-4X^3+28` and `X^4-4X^3+31` have joint group `A4 x A4`, and
  `X^6-6X^5+3124` has group `A6`.
- An explicit degree-two q-Charlier composition at `q=-1/3` has three
  irreducible factors of degrees `2,2,4` and joint regular group `D8`.
  Its specialization at `t=1` gives the completely factored rational
  polynomial `(X^2-X-1)(X^2+X-1)(X^4-X^2-1)`, again with group `D8`.

All displayed function-field theorems keep the parameter transcendental.
Arithmetic groups, geometric groups, irreducible factors, multiplicities,
exact constants and faithful root actions are distinguished throughout.
No theorem is inferred from a finite sample of computations.

## Source layout

| Directory | Contents |
| --- | --- |
| `symmetric/` | Rational-cover theorems, cubic/quartic classifications, cyclic and alternating families, independent exact certificates. |
| `rational_exceptions/` | Newton-conic proofs, native named-family transfers, independent root-block audits. |
| `krawtchouk/` | Closed reciprocal-conic cases, effective all-cutoff unit-shift procedure, exact number-field checks. |
| `root_blocks/` | New quadratic/cubic residual proofs and exact identity, inertia and permutation certificates. |
| `retained/` | Two unchanged earlier proof chapters needed for the complete small-order index classifications; provenance hashes identify them. |
| `audit/` | Compact catalogue snapshot, independent replay scripts, root mathematical reviews and native finite-series checks. |
| `report/` | Overview, physical-page index, scope ledger and reproducible document-building scripts. |

The retained chapters are supporting prior work, not new results of this
continuation. The separate fourth-root cubic chapter is also retained in
the sources as an audited intermediate result; the stronger all-order
cubic chapter is the one bound into the main PDF.

## Reproducing the documents and checks

The recorded environment uses Python 3.12.16, SymPy 1.14.0 and
PyMuPDF 1.26.6. Tectonic compiles the LaTeX. Node.js is needed only for
the optional catalogue replay. Mathematical scripts use exact rational,
algebraic-number, finite-field or permutation calculations.

From the source-bundle root, run:

```bash
python report/build_scope_manifest.py
python report/build_dossier.py
```

The document builder compiles all new chapters, reuses the two retained
PDFs, stabilizes the physical-page index, resolves internal theorem links,
and creates the merged PDF in
the sibling `output` directory. Each chapter can also be compiled in
its own directory with `tectonic -X compile NAME.tex --keep-logs`.

Run any exact certificate individually, for example:

```bash
python symmetric/verify_A4_boundary.py
python symmetric/verify_klein_four_overlap.py
python audit/verify_native_quadratic_transfers.py
python root_blocks/verify_carlitz_cubic_all_orders.py
python rational_exceptions/verify_symmetric_newton_conic.py
python krawtchouk/verify_unit_shift_effective.py
```

The neighboring JSON files record the exact checks performed. Some
scripts enumerate many actual finite permutation groups and therefore
take longer than simple polynomial-identity checks. The proof texts
establish the infinite ranges. The finite certificates check exact
algebra and examples; they are not proof-assistant formalizations.

To replay the catalogue audit, obtain the Atlas at the specified commit,
then pass its checkout path as the argument:

```bash
node audit/extract_editions.mjs /path/to/atlas
python audit/replay_catalogue.py /path/to/atlas
node audit/extract_catalogue.mjs /path/to/atlas
```

The first two scripts replay the ordered data. The third independently
applies the repository's publication updates in memory. Large generated
HTML and full publication bodies are omitted from this source bundle;
the compact input snapshot and counts needed for the scope ledger are
included.

The archive contains `SHA256SUMS` for every other included file. The
packaging script also checks that each source-hashed verification
certificate points to a source present in the bundle.

## Literature and attribution

Standard inputs are explicitly credited in each chapter. The principal
comparisons are Bary–Soroker's sign-field disjointness criterion,
Serre's monodromy and alternating constructions, the Rédei discussion
of Guralnick–Müller–Saxl, Shanks's cubic, Koekoek–Swarttouw's finite-series
definitions, explicit Kummer theory of Perucca–Sgobba–Tronto and
Hörmann–Perucca–Sgobba–Tronto, and Trager's number-field factorization
method. No historical-priority claim is made without a separate
exhaustive priority review.

The Krawtchouk result concerns a fixed cutoff and a rational spectral
composition. It does not resolve Cullinan's separate conjecture about
the reduced Krawtchouk polynomial with variable cutoff at fixed binary
parameter. No claim that every numerical specialization preserves a
function-field group is made.

Support of the Morningside Center of Mathematics, Chinese Academy of
Sciences, is gratefully acknowledged.
