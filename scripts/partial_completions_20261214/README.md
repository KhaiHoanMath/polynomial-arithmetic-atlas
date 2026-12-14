# Complete classifications from partial scopes — 14 December 2026

Run with Python 3.12 and the pinned dependency:

```sh
python -m pip install -r scripts/partial_completions_20261214/requirements.txt
python -B scripts/partial_completions_20261214/run_checks.py
```

The runner copies each program to a temporary directory. Regenerated reports
therefore do not modify tracked files.

The proofs are in `content/named-updates/2026-12-14-partial-completions/`.

| Program | Exact check and logical role |
| --- | --- |
| `verify_colored_cycles.py` | Checks generating collections, special-fiber identities, Jacobi pole and endpoint simplicity, the degree-four/five generating collections, singular scalar factors and the sharp Laguerre/Jacobi discriminant obstructions. These support the written uniform genus proof. |
| `verify_saturated_krawtchouk_trace.py` | Reconstructs defining identities, norm pullbacks and intersection-index gcd identities. The trace obstruction is proved in every degree in the text. |
| `verify_saturated_private_places.py` | Reconstructs degree-two, three and four private-place certificates and the integer Bézout identity. This is a finite exact proof component. |
| `verify_daubechies_dyadic.py` | Checks coefficient identities, valuations, Newton polygons, discriminants and filter factorizations in representative dyadic degrees. The all-exponent argument is uniform. |
| `verify_ihara_subdivision.py` | Compares graph-built determinants, radical congruence orbits, rational factorizations and independently constructed splitting degrees. The text proves uniform factor and action formulas. |

There are no floating-point Galois inferences or assumed independence of
radicals. Checks do not promote any encompassing unresolved family to proved.
The full fixed-cutoff Krawtchouk row is upgraded because its entire domain,
including the degree-one reducible boundary, is now covered.
