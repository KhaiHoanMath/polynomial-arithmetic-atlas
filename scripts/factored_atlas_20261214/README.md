# Factored-family edition: reproducible checks

The immutable source tree is `literature/manuscripts/2026-12-14-factored-atlas/`.
The two-bundle manifest `literature/reviews/2026-12-14-uploaded-source-hashes.json`
records all 118 retained files. Original TeX, supporting code, reports and
supplied outputs are not rewritten during checking.

## Exact mathematical checks

```sh
python -m pip install -r scripts/factored_atlas_20261214/requirements.txt
python -B scripts/factored_atlas_20261214/run_checks.py
```

The runner verifies the source hashes and the complete `verify_*.py` / `audit_*.py`
inventory, copies the sources into a temporary directory, then executes all
twenty distinct mathematical programs. Two duplicate paths are checked to be
byte-identical to their executed counterparts. Two PDF-layout audits are
explicitly excluded: this edition publishes HTML, and the website's own page,
link and rendering checks cover that deliverable. These exclusions do not omit
a mathematical program. `checks.json` records each role and exclusion.

Use `--report PATH` for machine-readable execution results. The independent
review and this edition's completed run are retained in
`literature/reviews/2026-12-14-family-integration/`.

Finite polynomial identities, exhaustive finite group certificates and bounded
diagnostics have their separate roles recorded in the supplied programs and
reviews. A bounded computation does not establish an unbounded theorem. The
public articles contain the arguments for the uniform conclusions.

## Public-source fidelity

```sh
python -B scripts/factored_atlas_20261214/run_checks.py --check-sources
python -B scripts/factored_atlas_20261214/render_sources.py --check
python -B scripts/partial_completions_20261214/verify_source_fidelity.py
```

The renderer uses the repository's pinned Pandoc 3.1.11.1. It expands only
source-tree-local TeX inputs, rejects recursive input cycles, preserves all
4,468 ordered mathematical expressions, and uses the compiled label map for
theorem and equation numbers. `source-edition.json` records source files and
small explicit prose corrections. Two standalone TeX end-of-proof markers
produced Pandoc control-character artifacts; their exact, unique replacements
are recorded there. The source expression fingerprints are retained. Four algebraic-closure accents in two notes have explicit, equivalent bracing for KaTeX; each replacement and its exact occurrence count is recorded in the source map.

The two short Carlitz reader notes are authored family statements. They link
to the complete common proof and are checked separately for definitions,
scopes, proof anchors and family ownership. They are not counted as original
TeX articles or included in the 4,468-expression total.

After building the site, run the integration regressions:

```sh
node --test --test-concurrency=1 scripts/factored-atlas-edition.test.mjs scripts/partial-completions-edition.test.mjs
```

Both GitHub workflows include the source checks and integration tests; the
publication workflow requires both mathematical replay jobs before deployment.
