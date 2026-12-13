# Verification and proof scope

The Atlas checks mathematical calculations, source fidelity, rendering and
publication separately. A verified modular factorization supplies its stated
finite input. A theorem for all degrees requires the written argument connecting
those inputs to every parameter.

## Website and organization

From the repository root:

```sh
npm ci
npm run build
npm run check
node --max-old-space-size=5120 --test --test-concurrency=1 scripts/*.test.mjs
```

The release check validates pages, citations, local paths and mathematical
markup. Family tests compare ordered TeX expressions and proof fingerprints
before and after splitting a composite note. They check unique ownership,
preservation of old anchors and the full statement in every summary view.
Interaction tests exercise filters, search, deep links and disclosure controls.

## Mathematical suites

Use Python 3.12 with assertions enabled. Each guide pins its requirements and
distinguishes required certificates from diagnostics. Run from the repository
root unless a guide says otherwise.

| Edition | Reproduction guide |
| --- | --- |
| Chebyshev, adjacent pencils, Meixner and Yamamura completions | [Eleven exact suites, source hashes and independent formula comparison](../scripts/galois_completions_20261213/README.md) |
| Six further Galois classifications, 13 December | [Full proofs and exact diagnostic checks](../scripts/galois_completion_20261213/README.md) |
| Complete families, 13 December | [Arguments, certificates and source fidelity](../scripts/complete_families_20261213/README.md) |
| Galois Volume III | [Exact actions and classifiers](../scripts/galois_iii/README.md) |
| Galois Volume II | [Source correspondence and exact checks](../scripts/galois_ii/README.md) |
| Galois actions, Volume I | [Manuscript rendering and finite checks](../scripts/galois_actions/README.md) |
| Family classifications | [Exceptions and finite witnesses](../scripts/family_classifications/README.md) |
| Complete family groups | [Hahn and other finite inputs](../scripts/family_groups/README.md) |
| Uniform families | [Finite proofs and identities](../scripts/uniform_families/README.md) |
| Further families | [Complete replay targets](../scripts/further_families/README.md) |
| Whole families and powers | [Finite proofs and normalizations](../scripts/whole_families/README.md) |
| Completed families | [Required certificate inputs](../scripts/completed_families/README.md) |
| Continuation families | [Certificates and diagnostics](../scripts/continuation_families/README.md) |
| Selected families | [Arithmetic, group and factor checks](../scripts/selected_families/README.md) |
| Five complete families | [Finite and symbolic verifications](../scripts/five_families/README.md) |

The complete release commands, including older standalone scripts, are in
[pages.yml](../.github/workflows/pages.yml). Publication depends on every
required mathematical and website job. The companion
[validate.yml](../.github/workflows/validate.yml) checks repository changes
without publishing them.

## Review records

A dated review identifies the input and source version, the statement or proof
step inspected, every finite range replayed, corrections and remaining scope.
Distinguish identity checks from exhaustive certificates. Do not infer a full
Galois group from irreducibility or a successful finite sample. If a group
formula requires a seed-field or discriminant test, retain that requirement
in its summary.

The [family organization guide](family-organization.md) describes source
partition rules. [Editorial conventions](../EDITORIAL.md) explain theorem
status, attribution and parameter fields.

## Published site

After deployment, `scripts/verify-live.py` checks the live publication and
prohibited download paths. The release manifest records expected files and
digests. Representative desktop and narrow-screen interaction checks supplement
the automatic checks.

## Further complete Galois groups

The [continuation review](../literature/reviews/2026-12-13-galois-continuation.md) records ten complete proof chapters for new arithmetic and parameter-cover scopes. The exact diagnostic runner is `scripts/galois_continuation_20261213/run_checks.py`; its scope and classical inputs are documented alongside the proofs.

The [further Galois review](../literature/reviews/2026-12-13-galois-further.md)
records the Daubechies all-input-power proof, cubic Stern arithmetic groups,
the independent Meixner supplement, and the branch-cover results. Run
`python -B scripts/galois_further_20261213/run_checks.py` after installing
its pinned requirements. The runner checks reviewed source fingerprints,
all exhaustive Daubechies finite bridges, uniform Meixner square-fiber
certificates, and separately labelled exact diagnostics. Both CI workflows
run this gate; the Pages deployment depends on it.
