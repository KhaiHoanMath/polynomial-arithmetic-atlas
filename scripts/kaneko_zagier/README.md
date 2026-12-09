# Exact Kaneko–Zagier verification

These eight files are unchanged copies from Khai-Hoan Nguyen-Dang’s
[`arithmetic-of-jacobi-polynomials`](https://github.com/KhaiHoanMath/arithmetic-of-jacobi-polynomials/tree/4dcebb408099c46e16258b0129e8d108299f3a93/verification)
repository, commit `4dcebb408099c46e16258b0129e8d108299f3a93`.
`provenance.json` records their SHA256 digests. The source and mathematical
proof remain attributed to that manuscript and repository; copying and
independently auditing them is not a new discovery.

From the Atlas root, run:

```sh
python scripts/check_kaneko_zagier_complete.py
```

Python 3.12 and `python-flint==0.9.0` are used in CI. The small-degree
irreducibility calculation uses FLINT for finite-field polynomial
arithmetic. Both interval calculations and the Galois verifier use only
the Python standard library. No Galois-group oracle, approximate root,
or unverified stored numerical table is used.

The driver verifies the pinned source digests, reconstructs the small
irreducibility cases, recomputes the finite real inequalities by two
independent integer algorithms, checks the rational cutoff constants,
and verifies the prime pairs and small Frobenius witnesses needed for
the Galois argument. The source Galois script also verifies 46 Legendre
cases; those are ancillary to this chapter and are not counted as
Kaneko–Zagier cases.

The infinite degree ranges follow from the proof in
`content/named-updates/2026-12-09-completions/kaneko-zagier-complete.html`
and the cited manuscript, not from extrapolating these computations.
This exact computational verification does not claim that every input
has been checked by the Lean kernel.
