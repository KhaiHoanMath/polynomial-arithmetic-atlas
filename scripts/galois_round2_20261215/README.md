# Joint Galois continuation and family organization — 15 December 2026

This edition retains the uploaded source bundle unchanged, publishes ten full
proof chapters with compiled source numbering, and supplies seventeen separate
named-family reading notes. The 23 new catalogue records are exact scopes in
11 named families; they are not 23 new polynomial families. The Newton-conic
calculation also has its own shared method guide.

## Reproduce the mathematical checks

```sh
python -m pip install -r scripts/galois_round2_20261215/requirements.txt
python -B scripts/galois_round2_20261215/run_checks.py
```

The runner first checks every retained source hash, copies the source tree to a
temporary directory, and runs all 24 distinct exact verification programs there.
It leaves the uploaded source edition unchanged. These finite checks support the
written proofs; they do not establish infinite ranges by extrapolation.

## Reproduce the web proof edition

The common renderer uses Pandoc and the checked, source-hashed theorem-number
cache. It preserves 4,036 ordered mathematical expressions across ten complete
proof chapters. Tectonic is needed only to refresh the numbering cache when an
editorially approved source changes.

```sh
python -B scripts/galois_round2_20261215/render_sources.py --check
npm ci
npm run build
npm run check
node --test scripts/galois-round2-edition.test.mjs
```

`create_conic_family_notes.py` produces the eight separate finite-series conic
applications. `assemble_edition.py` assembles the reviewed manifests and family
ownership without changing mathematical source files.

## Selection and boundaries

The edition upgrades four existing first-glance results: the three root-of-unity
family summaries and the broad big q-Laguerre cover summary. It adds no separate
headline for a degree-two seed, an isolated rational specialization, a fixed
cubic/quartic example, or a partial group bound. Those results remain in their
family guides. The fifteen broader arbitrary-composition records retain their
previous undetermined group status.

Root residual degree two is complete at orders at least three, and residual
degree three at orders at least four. Combining these with the earlier zero and
one residuals gives all indices at primitive orders three and four. Larger
residual degrees at higher orders are not asserted complete. General Krawtchouk
unit-shift arithmetic is a terminating exact procedure, distinct from the
closed formulas at special cutoffs.
