# Necklace composition diagnostics

This directory preserves the two original exact diagnostic programs and their
recorded reports from the supplied 11 December 2026 complete-family archive.
The programs support the necklace chapter of
`literature/manuscripts/2026-12-11-uniform-families/uniform.tex`.

**These computations are diagnostics.** The infinite irreducibility statements
and complete factorization formulas have uniform written proofs. They do not
depend on extrapolating a finite factorization experiment.

## Replay

Use Python 3.9 or later and `python-flint`; the recorded replay used Python
3.12.16 and python-flint 0.9.0. The exact dependency is pinned in
`requirements.txt`.

```sh
python3 -m pip install -r scripts/uniform_families/necklace/requirements.txt
python3 scripts/uniform_families/necklace/run_diagnostics.py
```

The runner checks every source SHA-256 digest and byte length, restores the
unchanged inputs to a temporary directory, executes both original programs,
and requires each regenerated JSON report to match the archived report byte
for byte. It then runs the independent boundary-identity checks. No generated
report overwrites a repository input. The replay uses no network access.

To select one original program or verify only the source inventory:

```sh
python3 scripts/uniform_families/necklace/run_diagnostics.py --only prime-power
python3 scripts/uniform_families/necklace/run_diagnostics.py --only all-indices
python3 scripts/uniform_families/necklace/run_diagnostics.py --check-inputs
```

Do not run with `-O`, and unset `PYTHONOPTIMIZE`: the unchanged original
programs use assertions. The runner rejects optimized execution. Checking
the input inventory and running `verify_boundary_identities.py` require only
the Python standard library.

## Verified counts

| Original program | Exact diagnostics |
|---|---:|
| Prime-power classification and related trinomial statements | 5,792 |
| All-index levels, supported compositions, and flat coefficient examples | 5,440 |
| **Total preserved diagnostics** | **11,232** |

The first program checks 1,920 prime-seed cases, 10 exceptional-factor cases,
816 negative-level examples, 1,904 smooth-exponent examples, 224
power-transform congruences, and 918 sparse-coefficient identities.

The second checks 1,602 odd-index prime-power-level examples, 420 composite
levels, 380 unit levels, 160 odd flat-polynomial examples, 822 even-index
composite levels, 1,416 even-index prime-power levels, and 640 even companion
examples. Every factorization is multiplied back exactly.

The additional `verify_boundary_identities.py` is an independent review
script, separate from the preserved originals. Its 124 checks verify the
factorization of `P_6 − 3`, the quartic residual's irreducibility modulo 2,
60 cyclotomic composition identities and their full residual products, and
two symbolic polynomial identities used by the cubic trace argument.
It uses exact integer coefficients and does not invoke a factorization oracle.

## Mathematical scope

Write `P_N(X) = sum_{a|N} mu(a) X^(N/a)`, the integral necklace numerator.
The main statement covers `P_N(X^u) ± q^(2^e)` for `N ≥ 2`, prime `q`,
`e ≥ 0`, and all `u ≥ 1`, when `q` does not divide `N` or
`q^(2^e) ≥ 2^omega(N)`. Every prime-power index satisfies the size condition.

There are precisely two dyadic exceptions. With `N = 2^r` and
`d = 2^(r−1)u`, the negative level 2 gives

`X^(2d) − X^d − 2 = (X^d − 2) product_{a|2d, a does not divide d} Phi_a(X)`.

The positive level 16 is reducible exactly when `d` is even. Its complete
irreducible factors are:

- `d = 2v`, `v` odd: `(X^(2v) − 3X^v + 4)(X^(2v) + 3X^v + 4)`;
- `d = 4h`: `(X^(4h) − 3X^(2h) + 4)(X^(2h) − X^h + 2)(X^(2h) + X^h + 2)`.

For arbitrary integer `C` coprime to `N`, every exponent `u` whose prime
divisors divide `2N` is permitted. If `|C| > 1` and every prime divisor of
`gcd{v_p(|C|): p prime, p divides C}` divides `2N`, then all positive
exponents `u` are permitted. The condition on `C` is a sufficient condition;
no conclusion is asserted for all omitted noncoprime levels.

For `N = 2^a 3^b`, `a,b ≥ 1`, the separate small-level factorization at
`C = 3` is complete. Set `d = 2^(a−1)3^(b−1)u` and
`G(X) = X^4 + X^3 − 2X − 3`. Then

`P_N(X^u) − 3 = G(X^d) product_{t|d, gcd(6,d/t)=1} Phi_(6t)(X)`.

The factor `G(X^d)` is irreducible for every `d ≥ 1`; all displayed
cyclotomic factors are distinct. Irreducibility of `G` follows modulo 2,
and its prime constant term gives irreducibility under every power by
the norm argument. The remaining composition results use trace
divisibility, coefficient congruences, norms, and the signed binomial
criterion, including its exceptional fourth-power case.

## Provenance and primary sources

`input-manifest.json` records the original source member, digest, and byte
length of each unchanged input. It also identifies the uploaded manuscript
and the recovered archive's original SHA-256 manifest. The recovered archive
passed its complete original checksum inventory before these files were
copied. `verification.json` records the successful replay.

The literature audit checked these exact locators:

- Selmer, *On the irreducibility of certain trinomials* (1956), pp.299–300,
  Theorem 4 and equation (10.3),
  [primary scan](https://journals.msp.org/mscand/article/download/2841/2840/2872),
  [DOI](https://doi.org/10.7146/math.scand.a-10478). The scan confirms the
  condition `2 | b` in (10.2).
- Banerjee–Kundu, *On an irreducibility question concerning palindromic
  non-cyclotomic 0,1-polynomials* (2024), Theorem 3, p.5,
  [primary text](https://math.colgate.edu/~integers/y71/y71.pdf). The paragraph
  preceding the theorem explicitly extends the proof to arbitrary monic
  irreducible even-degree integer polynomials.
- Schur, *Arithmetische Eigenschaften der Potenzsummen einer algebraischen
  Gleichung* (1937), Theorems I–II, p.433, and §2, pp.435–437,
  [primary scan](https://www.numdam.org/item/CM_1937__4__432_0.pdf).
  Schur attributes the underlying power-sum congruence to Jänichen (1921).
- Mazur–Petrenko, *Generalizations of Arnold's version of Euler's theorem
  for matrices* (2010), Theorem 2.5 and Proposition 2.6, p.187,
  [author-hosted primary text](https://people.math.binghamton.edu/mazur/papers/pub5.pdf).
  These give the exact power-transform lifting and reduction congruences
  used in the manuscript's Lemma 5.
- Schinzel, *Solved and unsolved problems on polynomials* (1995), opening
  theorem, p.149,
  [primary text](https://bibliotekanauki.pl/articles/1359644.pdf).
  Its binomial criterion includes the essential `−4 K^4` obstruction.
- Rowlinson, *New proofs for two theorems of Capelli* (1964), Theorem 1,
  p.431, [publisher text](https://doi.org/10.4153/CMB-1964-042-9).
  This is the exact root-field composition equivalence used in the chapter.

The manuscript gives all additional arguments explicitly. The reviewed
conclusions concern irreducibility and the stated factors; no Galois-group
classification or historical-priority claim is inferred from these checks.
