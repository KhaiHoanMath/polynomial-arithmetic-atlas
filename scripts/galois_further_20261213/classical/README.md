# Daubechies complete odd-degree classes

The catalogue entry proves the exact group `S_n` over `Q` for

`D_n(X) = P_(n+1)(X) = sum_(j=0)^n binom(n+j,j) X^j`

whenever `n>=3` is odd and at least one of the following holds:

- `omega(n)<=2`;
- `rad(n)<=1200`;
- `least_prime_factor(n)>=12*omega(n)+1`.

In particular both odd primes and both exponents are unrestricted in
`n=p^a q^b>1`. The broad Daubechies record remains partial. All-index
irreducibility and the prior prime-degree and finite-degree results retain
their existing attribution.

## Proofs

- `daubechies_smooth_and_rough_degrees.md`: full proof of the radical and
  least-prime ranges, including the local cycle criterion and all four
  exceptional finite degrees.
- `daubechies_two_prime_degrees.md`: complete extension to every odd degree
  with at most two distinct prime divisors, by counting intersections of
  arithmetic progressions.
- `source_comparison.md`: exact primary inputs and difference from the
  specified upstream baseline.
- `daubechies-odd-degree-classes.html` and `.json`: combined proof fragment
  and exact-scope catalogue manifest.

Both proofs were independently read and their exact verifiers rerun by the
parent reviewer on 13 December 2026. No substantive gap was found. The
permutation-group input of Jones uses the classification of finite simple
groups; the prime estimates are unconditional.

## Exact finite proof components

From any working directory, run these scripts by their paths:

```sh
python verify_daubechies_degree_classes.py
python verify_daubechies_two_prime_degrees.py
```

Both use only the Python standard library, resolve companion files relative
to their own locations, print a deterministic JSON report, and use no
network, computer-algebra package, floating-point calculation, probable-
prime test, hardcoded workspace path, or generation timestamp.

The first checker reconstructs every odd degree of radical at most 1200
below the explicit analytic threshold. This gives 6453 degrees. It verifies
6449 prime witnesses by trial division; the four remaining degrees
`3,5,9,21` are settled by seven squarefree reductions, with fourteen distinct
irreducible factors checked using Rabin's criterion. The full factor
coefficients and all witnesses are retained in the two corresponding JSON
certificate files.

The second checker reconstructs all 3143 positive-exponent degrees
`p^a q^b<(pq)^2` with `p in {3,5,7,11,13}` and prime `17<=q<653`.
It verifies a prime witness for every degree. This is the entire finite
bridge left by its infinite-range proof; there are no exceptions.

The certificate files are:

- `daubechies_smooth_prime_witnesses.json`;
- `daubechies_small_frobenius.json`;
- `daubechies_two_prime_witnesses.json`.

The saved deterministic reports are
`daubechies_degree_classes_verification.json` and
`daubechies_two_prime_verification.json`.

These finite checks are genuine exhaustive proof components. They are not
samples offered in place of an infinite-family argument.

## Presentation rebuild

`python build_assets.py` regenerates the combined HTML and manifest beside
the script. It requires Pandoc, removes Pandoc's extra math spans to match
the site's renderer, and does not alter a Git worktree or existing catalogue
record. A presentation rebuild is not needed to run either verifier.

## Every input power: exact arithmetic completion

The separate entry `daubechies-large-prime-input-powers` retains its stable integration identifier, but its completed scope is **every positive input power**, without a prime-divisor restriction. The full proof is `daubechies_all_input_powers.md`. It evaluates the exact group over Q, the binary norm-parity exception (including nonsplit extensions), and every enlarged cyclotomic constant field with d dividing M. Seed degrees remain precisely the three classes proved in the two earlier notes.

Run `python verify_daubechies_all_input_powers.py`. Its only additional input is `daubechies_all_power_prime_bridge.json`. The verifier checks the entire finite prime-witness bridge: all 1,224 odd degrees below 2450, primality by exhaustive trial division, interval bounds and gcd one. Separate exact diagnostics check identities, discriminants, Newton valuations, character conductors and faithful group actions. The deterministic reference output is `daubechies_all_input_powers_verification.json`.

`python build_power_assets.py` renders the complete proof and its precisely scoped JSON record. This renderer needs Pandoc; all mathematical verification uses the Python standard library only. The seed metadata must be present alongside it because the power manifest preserves its primary-source list. No obsolete narrower power theorem is part of the publication package.
