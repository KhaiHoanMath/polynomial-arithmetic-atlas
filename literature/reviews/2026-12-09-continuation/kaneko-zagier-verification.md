# Offline Kaneko–Zagier verification bundle

The required files are retained under `scripts/vendor/jacobi-4dcebb4/`. The entry point is:

```sh
python scripts/check_kz_complete.py
```

It needs Python 3.10 or later and `python-flint==0.9.0`, already pinned in the Atlas workflows. No network is used. All nine vendored upstream files remain byte-for-byte identical to companion commit `4dcebb408099c46e16258b0129e8d108299f3a93`; the runner checks their SHA256 hashes before importing them. The provenance file records each original URL, byte count and hash. The pinned upstream tree contains no LICENSE or COPYING file; the existing headers and author credit are preserved.

## What the default run checks

1. **Small irreducibility:** every degree 1–1,809 and all four parameter pairs. The coefficient recurrence, a local Newton bound, and squarefree finite-field factor-degree intersections give 7,236 completed cases with 15,930 reductions.
2. **Exact inequalities:** every degree 1,810–250,000 and all four parameter pairs, using the independent repeated-squaring logarithm implementation. It reconstructs the first-level content/carry sums and higher prime powers from the formulas. No stored decimal approximation is trusted.
3. **Infinite-cutoff constants:** the rational inequalities supporting the analytic arguments at 250,000 and 1,000,000, including interval endpoints and the elementary logarithm bounds.
4. **Finite Galois bridge:** all four parameter pairs below degree 1,000,000. The 3,999,945 prime-pair cases also receive an explicit even tame-cycle prime, eliminating dependence on a separately computed discriminant. Eight linear/quadratic cases and 43 squarefree Frobenius cases complete the bridge. The latter have a `(1,n-1)` witness and exactly one even factor of degree two in their transposition witness.

The runner does not call the original small-check `main()`, which would repeat degrees 1,810–8,332, and does not call the original group-check `main()`, which would repeat previously completed Legendre checks. It therefore avoids those duplicated ranges. The optional `--cross-check-logarithms` runs the other logarithm implementation over the same middle range. Both independent implementations were already run successfully during the mathematical audit; the default CI run needs only one complete replay.

## Measured runtime

On the initial independent audit host, Python 3.12.16 and Python–FLINT 0.9.0:

| Phase | Seconds |
|---|---:|
| Small irreducibility | 191.964188 |
| Exact inequalities | 15.125660 |
| Infinite-cutoff constants | 0.004336 |
| Finite Galois bridge | 5.193703 |
| Total | 212.288063 |

The complete machine-readable measurement is `kaneko-zagier-runtime.json`. To measure the actual CI host:

```sh
python scripts/check_kz_complete.py --report kz-runtime.json
```

Adding about 3.5 minutes to an existing roughly 21-minute validation, together with the other new family checks and host variability, makes a 30-minute workflow timeout tight. A 45-minute validation timeout is justified. An alternative is a separate required job for this complete replay; weakening its ranges is unnecessary.

## Mathematical scope

This is finite verification for the complete theorem in Khai-Hoan Nguyen-Dang, *Arithmetic of Jacobi polynomials*, arXiv:2611.35364v1. The infinite claims rely on the written proof, the cited explicit prime bounds and the cited permutation-group theorems. These computations do not establish those infinite claims by extrapolation. The source manuscript remains research notes.

The integrated repository replay also passed in 218.568 seconds; its per-phase timings are recorded in `kaneko-zagier-runtime.json`.
