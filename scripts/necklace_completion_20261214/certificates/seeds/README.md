# Finite irreducibility seeds for the complete 2pq theorem

The 35 compressed JSON records in this directory are complete exact certificates for all collision pairs of primes `5 <= q < 67`, `q < p <= 4q`. A collision means that two of the 28 positive differences between `1,2,q,2q,p,2p,pq,2pq` coincide. The verifier enumerates this entire finite scope independently.

Write `P = X^(2pq)-X^(pq)-X^(2p)-X^(2q)+X^p+X^q+X^2-X`, `F=P/X`, `C=gcd(F,X^(2pq-1)F(1/X))`, and `R=F/C`, with monic gcd. The uniform reciprocal-exclusion proof identifies `C` with the cyclotomic product in the theorem. The verifier reconstructs `F`, checks `C` exactly, and divides to obtain `R`.

If an irreducible noncyclotomic factor has degree `e`, the proved root bound `|z|^(pq)<4` and Dimitrov's bound `house >= 2^(1/(4e))` imply the strict inequality `8e>pq`. Thus both a proper factor and its complement have degree at least `floor(pq/8)+1`. At each retained prime, the complete finite-field factorization supplies a set of possible factor degrees, including every recorded multiplicity. Intersecting these sets with the degree interval leaves only degrees zero and `deg R`. This proves irreducibility over Q. Reduction need not be squarefree, since the integral factors are monic and preserve their degrees at every prime.

All 447 irreducible finite-field factors at the 64 retained primes are recorded with their full coefficient lists. The factor generator used `nmod_poly.factor`; the completed separate replay used `fmpz_mod_poly.is_irreducible`, checked every exact product, and repeated all degree intersections. The largest residual degree is 22105; the largest retained modulus is 17. The report is `../../seed-report.json`.

Run the complete replay from the repository root:

```sh
python scripts/necklace_completion_20261214/verify_seeds.py --workers 2
```

A quick relocation check is available with `--check-layout`. It independently checks the full 35-pair scope, stored degree patterns, and all degree intersections. It does not repeat irreducibility tests or polynomial products and is not a replacement for the complete replay.

The certificate bytes and the four proof-checking functions are unchanged from the successful completed replay before relocation. `integration-summary.json` records this check and all certificate SHA-256 hashes. `degree-patterns.md` and `degree-patterns.csv` give the finite-field degree patterns for an appendix. A notation `d^e` in those tables means that degree `d` occurs `e` times, counting multiplicity. The coefficient lists remain the definitive factor certificates.

## Seed summary

| q | p | Residual degree | Minimum proper-factor degree | Retained primes |
|---:|---:|---:|---:|---|
| 5 | 7 | 61 | 5 | 3, 17, 5 |
| 5 | 11 | 95 | 7 | 3, 7 |
| 5 | 13 | 117 | 9 | 7, 3 |
| 5 | 19 | 169 | 12 | 13 |
| 7 | 13 | 169 | 12 | 3 |
| 7 | 19 | 247 | 17 | 3 |
| 11 | 13 | 265 | 18 | 2, 3 |
| 11 | 23 | 473 | 32 | 7, 3 |
| 11 | 31 | 651 | 43 | 7, 3 |
| 11 | 43 | 895 | 60 | 3 |
| 13 | 19 | 469 | 31 | 11 |
| 13 | 37 | 925 | 61 | 11, 3, 5 |
| 17 | 19 | 613 | 41 | 5 |
| 17 | 67 | 2197 | 143 | 5 |
| 19 | 37 | 1369 | 88 | 7, 13 |
| 23 | 47 | 2093 | 136 | 3 |
| 23 | 67 | 3015 | 193 | 5, 13 |
| 29 | 31 | 1741 | 113 | 11, 5 |
| 29 | 43 | 2437 | 156 | 5, 7 |
| 29 | 59 | 3335 | 214 | 5, 3 |
| 31 | 61 | 3721 | 237 | 11, 5 |
| 37 | 73 | 5329 | 338 | 7 |
| 37 | 109 | 7957 | 505 | 3 |
| 41 | 43 | 3445 | 221 | 5, 7 |
| 41 | 61 | 4921 | 313 | 17, 5 |
| 41 | 83 | 6683 | 426 | 5, 3, 11 |
| 41 | 163 | 13165 | 836 | 5, 3, 7 |
| 43 | 127 | 10795 | 683 | 11, 5 |
| 47 | 139 | 12927 | 817 | 5, 3 |
| 53 | 79 | 8269 | 524 | 7 |
| 53 | 107 | 11183 | 709 | 11 |
| 53 | 157 | 16485 | 1041 | 7, 5 |
| 53 | 211 | 22105 | 1398 | 5, 11, 13, 3 |
| 59 | 61 | 7081 | 450 | 7, 5 |
| 61 | 181 | 21901 | 1381 | 7, 3 |

## Source for the factor-degree bound

V. Dimitrov, *A proof of the Schinzel–Zassenhaus conjecture on polynomials*, Theorem 1: <https://arxiv.org/html/1912.12545v1>. The strict root upper bound is proved in the companion manuscript. No finite computation is extrapolated beyond the finite scope established by the uniform arguments.
