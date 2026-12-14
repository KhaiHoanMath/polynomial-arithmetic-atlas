# Complete Galois classifications from partial Atlas entries

Author: Khai-Hoan Nguyen-Dang. Research and review: 14 December 2026.

The 36-page PDF and standalone TeX give full proofs in the stated domains: all rational Laguerre shapes in degree at least six with nonnegative spectral shift; all rational Jacobi moving shapes in degree at least four in the stated fixed-shape domain; generalized Bessel transfers; the full fixed-cutoff Krawtchouk coordinate-power classification; every dyadic Daubechies degree and reciprocal filter; and three unbounded Ihara subdivision families.

The source audit has all 114 original Partial records. Their broader statuses are unchanged. Ten new complete records and the existing fixed-cutoff Krawtchouk completion are distinguished explicitly. The review credits published and earlier Atlas inputs and makes no claim of historical priority or Lean verification.

## Read and reproduce

- Read `Galois_partial_completions_2026-12-14.pdf` for the complete manuscript.
- Compile the identically named `.tex` with Tectonic or XeLaTeX (twice). It requires standard AMS packages, fontspec and Latin Modern fonts; no external figures or bibliography are required.
- Use `scope_audit/partial-scope-audit-2026-12-14.csv` to filter the original scopes and their remaining questions. The JSON also retains the original full scope text and exact status accounting.
- Inspect `proof_reviews/` for the independent mathematical checks performed during this work. These are research checks, not external peer review.

With Python 3.12:

```sh
python -m pip install -r verification/requirements.txt
python -B verification/run_checks.py
```

The runner copies programs into a temporary directory before running them. The JSON files in `verification/results/` are recorded evidence. The finite computations verify explicit identities, finite certificates, actions and boundary cases; the uniform proofs are in the manuscript.

The current online edition is at https://khaihoanmath.github.io/polynomial-arithmetic-atlas/ . The included repository patch applies to the base commit recorded in `validation.json`, which also records the final site-validation results. The patch contains website build inputs and verification programs; the standalone manuscript is supplied separately in this bundle. Applying or publishing the patch is a separate repository action.
