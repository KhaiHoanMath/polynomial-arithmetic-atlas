# Complete factorization of the (2pq) necklace family

This directory contains the exact finite certificates used in the complete factorization theorem for distinct primes (p>q\ge5). Define

\[
P_{2pq}(X)=X^{2pq}-X^{pq}-X^{2p}-X^{2q}+X^p+X^q+X^2-X,
\]

\[
C_{p,q}(X)=\operatorname{lcm}(X^{p-1}-1,X^{q-1}-1,\Phi_6(X)),
\qquad R_{p,q}(X)=\frac{P_{2pq}(X)}{X C_{p,q}(X)}.
\]

The written proof establishes that (C_{p,q}) is the complete cyclotomic part, that its factors are simple, and that **(R_{p,q}(X^s)) is irreducible over \(\mathbb Q\) for every positive integer (s)**. Consequently

\[
P_{2pq}(X^s)=X^s C_{p,q}(X^s)R_{p,q}(X^s)
\]

is a complete description of its rational factors: the cyclotomic terms split by the identity

\[
\Phi_d(X^s)=\prod_{\substack{e\mid ds\\e/\gcd(e,s)=d}}\Phi_e(X).
\]

The certificates below discharge the finite cases left by the uniform mathematical arguments. They do not make a Galois-group classification.

## Reproduce every certificate

Use Python 3.10 or later and the pinned dependency in `requirements.txt`. From the repository root:

```sh
python -m pip install -r scripts/necklace_completion_20261214/requirements.txt
python scripts/necklace_completion_20261214/verify_all.py --workers 2
```

The runner executes the short boundary and cube checks first, then the complete reciprocal and seed suites. The two long suites receive `--workers`; the other two scripts have no worker option. Every invocation of `verify_all.py` runs all four suites, and any failure stops the run with a nonzero exit status. There is no option to skip a suite or substitute a layout check for a full seed replay. The runner resolves its files relative to its own directory, so it can also be called from another working directory.

Run without Python's `-O` or `-OO` flags. The certificates use assertions, and the runner checks that they remain enabled. Progress and the final summary go to standard output. A successful complete seed replay refreshes `seed-report.json`. Runtime depends on the machine; the finite-field irreducibility checks for the largest seeds account for much of it.

The individual full suites are also available:

```sh
python scripts/necklace_completion_20261214/verify_boundaries.py
python scripts/necklace_completion_20261214/verify_cubes.py
python scripts/necklace_completion_20261214/verify_reciprocal.py --workers 2
python scripts/necklace_completion_20261214/verify_seeds.py --workers 2
```

## Exactly what is certified

| Suite | Exhaustive finite scope | Exact verification |
|---|---|---|
| Reciprocal factors | **4,554** pairs with prime (5\le q<67), (q<p\le64q) | A modular gcd of (P_{2pq}/X) and its reversal has exactly the degree of the proved cyclotomic divisor. |
| Irreducibility seeds | **35** collision pairs with prime (5\le q<67), (q<p\le4q) | **64** complete modular factorizations, retaining and checking all **447** irreducible factor coefficient lists and multiplicities, exclude every proper rational factor degree. |
| Noncube witnesses | **53** collision pairs with prime (5\le q<131), (q<p\le4q) | A simple finite-field root satisfies the three nonzero tests that yield a Hensel obstruction to being a cube in the residual root field. |
| Boundaries | The exact finite collision set and circuit-rank possibilities | The split into 35 finite seeds and 18 uniform seeds, integer threshold inequalities, the exceptional small squarefreeness case, and nine implementation checks of the cyclotomic formula. |

A **collision** means that two of the 28 positive differences between

\[
\{1,2,q,2q,p,2p,pq,2pq\}
\]

are equal. The finite scopes are enumerated in the programs and compared with the stored records; they are not inferred from a sample of prime pairs.

### Reciprocal exclusions

The uniform inverse-pair arguments cover (q\ge67) and (p>64q). This leaves precisely the 4,554 pairs recorded in `certificates/reciprocal.json`.

Let (F=P_{2pq}/X). The written proof supplies the divisor (C_{p,q}\mid\gcd(F,F^*)). Both polynomials and the divisor are monic, so reduction preserves their degrees. A modular gcd of degree (deg C_{p,q}) proves that their rational gcd is exactly (C_{p,q}). This excludes every remaining noncyclotomic inverse pair.

### Irreducibility seeds

For a noncyclotomic irreducible factor of degree (e), the written root estimate (|z|^{pq}<4) and [Dimitrov's Theorem 1](https://arxiv.org/html/1912.12545v1) imply the strict inequality (8e>pq). Thus a proper factor and its complement both have degree at least

\[
\left\lfloor\frac{pq}{8}\right\rfloor+1.
\]

At each retained prime, a rational factor degree must be a subset sum of the finite-field factor degrees, with every multiplicity available. Intersecting these sets and the proved degree interval leaves only zero and the full residual degree. The reduction need not be squarefree: monicity preserves factor degrees at every prime.

Generation used `nmod_poly.factor`; independent replay uses `fmpz_mod_poly.is_irreducible`, checks the stored factors individually, multiplies them with their multiplicities, and verifies the exact residual modulo each prime. The largest residual degree is 22,105 and the largest retained modulus is 17. Full coefficient lists are in `certificates/seeds/`; its README and degree-pattern tables describe every seed.

### Noncube witnesses and all powers

Each record in `certificates/cubes.json` supplies a prime \(\ell\equiv1\pmod3\) and \(a\in\mathbb F_\ell^*\) satisfying

\[
P(a)=0,\quad P'(a)\ne0,\quad P(a^{-1})\ne0,
\quad a^{(\ell-1)/3}\ne1.
\]

The cube verifier uses only standard-library integer arithmetic. Hensel's lemma gives a local root, the inverse-root test places it in the unique nonreciprocal residual, and the last condition prevents this root from being a cube in its number field. The largest witness prime is 103.

The written proof uses norm and Mahler-measure arguments to exclude the other Capelli obstructions. Collision-free supports already give every power substitution by the eight-mark ruler theorem. The Laurent lifting argument gives every power substitution for (q\ge131), and seed irreducibility for (q\ge67). Consequently the 53 noncube records close exactly the remaining cases: 35 finite seeds and 18 seeds covered by the uniform argument.

## Boundary checks and verification scope

`verify_boundaries.py` checks all relevant ranks and row types in the two circuit bounds, the threshold constants, and the complete finite collision list. Its nine cyclotomic examples compare the explicit Mann–Ramanujan implementation in `cyclotomic.py` with the compact lcm formula. These examples check the implementation; the uniform cyclotomic classification is supplied by the written proof.

For a quick data-relocation check, the seed verifier also accepts:

```sh
python scripts/necklace_completion_20261214/verify_seeds.py --check-layout
```

This checks the exact seed scope, recorded degree patterns, and degree intersections. It omits irreducibility tests and polynomial products, so the complete runner always uses the full replay instead.

The proof combines a written mathematical argument with exact computation. Python and FLINT are part of the trusted implementation; the proof has not been formalized in a proof assistant. The finite certificates establish the stated finite arithmetic obligations. The uniform parameter reductions, cyclotomic classification, lifting lemmas, and use of the cited published theorems remain explicit mathematical parts of the companion proof.
