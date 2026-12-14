# Galois completions, rounds 3–4: sources and verification

This edition integrates the supplied rank-one norm argument and the third and
fourth completion bundles into the family hierarchy. The earlier continuation
and further-completion reports are retained for provenance; their 2,060 and
1,890 ordered mathematical expressions respectively agree with fresh builds
from the already integrated proof chapters. They do not create duplicate
catalogue families. The retained even first-kind Chebyshev manuscript is also
identical to its earlier source in the repository.

## Evidence and scope

The infinite conclusions use the written proofs: local inertia, radical
relations, trace bounds, curve geometry, and explicit field intersections.
Finite computations have two distinct roles, recorded for every program in
`checks.json`:

- Finite proof inputs include the bounded unit enumeration, modular
  factor/irreducibility certificates, and finite-field Bézout identities.
- Exact identity and boundary diagnostics check formulas and representative
  groups. They are not extrapolated to arbitrary degrees or parameters.

The original TeX, certificate inputs, and verification programs are immutable.
Their attachment and individual file hashes are recorded in
`literature/manuscripts/2026-12-13-rounds34/attachment-provenance.json`.
The runner copies inputs to a temporary directory before executing programs
that write their own reports.

## Reproduce the exact checks

```bash
python -m pip install -r scripts/galois_rounds34_20261213/requirements.txt
python -B scripts/galois_rounds34_20261213/run_checks.py
python -B scripts/galois_rounds34_20261213/check_first_kind_joint_compositum.py
python -B scripts/galois_rounds34_20261213/check_laguerre_fixed_multiplicities.py
```

Use `--suite rank-one`, `--suite round3`, or `--suite round4` to select a bundle.
Use `--check-sources` to check every retained fingerprint without running the
programs. `--report PATH` records exits, elapsed times, and output hashes.
All 29 supplied programs are included; the runner rejects a missing or
unlisted Python input.

The additional first-kind program computes exact primitive-element degrees
and generator containment independently of the group-order table. It checks
the residual/full degrees \(8,8\) at exponent two and \(16,32\) at exponent
four. The supplementary proof explains the cyclotomic compositum in every
degree and exponent.

The separate Laguerre regression reconstructs the polynomials from their finite
coefficient formula. It checks that the fixed factor at shape `alpha=-m` has
root multiplicity `dm` at zero spectral shift, and multiplicity `m` at nonzero
shift. The moving factor is coprime to the fixed factor. These checks protect
the corrected boundary wording; the factorization identity proves it for all
degrees and powers.

## Reproduce the web edition

```bash
bash scripts/galois_completions_20261213/install-pandoc.sh
python -B scripts/galois_rounds34_20261213/render_sources.py --check
python -B scripts/galois_rounds34_20261213/verify_source_fidelity.py
```

The renderer uses the pinned Pandoc version. Actual LaTeX section, theorem,
appendix, and equation numbers were obtained by compiling temporary copies
with extra counter-neutral labels. `source-numbering.json` binds that record
to the expanded source hashes. Regenerating a numbering record requires
Tectonic with cached dependencies and the renderer's `--refresh-numbering`
option. Ordinary builds do not need a TeX installation.

The independent fidelity checker does not import the renderer. A fresh
Pandoc JSON parse supplies every ordered formula in the original article
body. The checker compares them with the HTML, verifies all source labels
and local targets, and parses all formulas with strict KaTeX. The only
notation changes are resolving references, retaining equation tags as text
when an aligned block has several tags, and replacing nested math-in-text
delimiters by equivalent adjacent text and math.

The source label “main” becomes “source-main” to keep the page landmark
unique. The publication-link map points an Atlas source citation to its
rendered theorem; the retained manuscript still records the original pinned
source URL. These web changes do not alter any mathematical expression.

`source-edition.json` records exact, explained `proseCorrections` when a
mathematical wording defect is found in an uploaded manuscript. The renderer
requires each original sentence to occur exactly once and refuses a prose
correction that changes its ordered formulas. The independent checker verifies
the corrected sentence, formula preservation, and unchanged manuscript hashes.
The Laguerre fixed-factor correction multiplies each multiplicity already in
`X^d+B/A` by `m`, including the repeated root when `B=0`.

Source chapters that cover several named families are partitioned by the
family organizer. Its separate audit reconstructs every original interval,
formula, and anchor and records the routes from old section URLs. Shared
arguments are retained once, with family-specific statements and applications
linked from the appropriate guides.

## Publication choices

The first-glance selection contains complete classifications and substantial
uniform subfamilies. Small quadratic/cubic seeds, the finite primitive-order
table, and conditional transfer theorems using an unevaluated inner
monodromy group remain on family or shared-method pages. Fully evaluated
Morse and Chebyshev substitution families are distinguished from those
general transfer methods.

The shared note “Evaluated polynomial maps and their arithmetic groups”
derives the explicit affine-power, native Dickson, zero-base and periodic
little-q-Jacobi groups used in the narrowed highlights. Each selected
corollary links both that calculation and its family independence theorem.
The broad arbitrary-map theorems remain in their original family notes.

Arithmetic over a coefficient field and geometry over its algebraic closure
are stated separately. Joint groups of reducible polynomials include field
intersections and repeated factors; a product of individual group orders
is not assumed. Function-field theorems do not assert the same group at every
numerical specialization.
