# Further complete Galois groups, 13 December 2026

This package contains complete written proofs in explicit infinite scopes,
exact finite proof certificates, and separately labelled normalization and
example diagnostics. Public notes are in
`content/named-updates/2026-12-13-galois-further-completions/`.

The contributions concern Daubechies odd degrees and input powers, all
input powers of the cubic quadratic-seed Stern family, Meixner and
Meixner–Pollaczek distinguished shifts, Wall and q-Charlier nonpositive
shifts, and parameter covers of Charlier and Laguerre polynomials.
The branch-intersection argument is a shared method, not a polynomial family.
The Meixner chapter is an independent proof and arithmetic supplement to
the stronger concurrent 2,198-shape edition; it adds no duplicate scope.

```sh
python -m pip install -r scripts/galois_further_20261213/requirements.txt
python -B scripts/galois_further_20261213/run_checks.py
```

The Daubechies standard-library verifiers reconstruct the entire finite
ranges and prove the prime and finite-field witnesses exactly. The Meixner
square-fiber verifier reconstructs polynomial identities and resultants in
the shape variable, then checks degree-preserving Bézout certificates modulo
101. These are exhaustive components of the corresponding proofs.

The all-input-power Daubechies verifier also exhausts the 1,224-degree
prime-selection bridge. Its further formula and group examples, and the
Stern and Wall finite checks, are diagnostics. The unbounded
conclusions follow from the written valuation, representation, interlacing
and branch arguments. No floating-point approximation is used as a proof.

Each directory contains full proof sources and a rendering script; rendering
requires Pandoc. `source_manifest.json` freezes the reviewed proof,
catalogue and certificate files and records each verifier's role.
The wider unresolved records retain their partial status.

All groups include their permutation actions. Function-field theorems are
kept separate from arithmetic results over the rational numbers.
No historical priority or formal Lean verification is claimed.
