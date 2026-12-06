# Replaying the logarithmic-family checks

The notation and reductions are in `proofs.md`. A C++17 compiler suffices for both exhaustive checks. `check_logarithms.py` uses `python-flint` (verified with version 0.9.0).

```sh
c++ -O3 -std=c++17 -Wall -Wextra -pedantic logarithm_sieve.cpp -o logarithm_sieve
./logarithm_sieve 1000000000
c++ -O3 -std=c++17 -Wall -Wextra -pedantic replay_logarithms.cpp -o replay_logarithms
./replay_logarithms 1000000000
python check_logarithms.py
python check_square_places.py
python check_square_range.py 100000000
g++ -O3 -std=c++17 replay_square_range.cpp -o replay_square_range
./replay_square_range 100000000
```

| Check | Result |
| --- | ---: |
| Direct use of published degrees, including $1,5,25$ | 750,000,003 |
| Dyadic nontrivial unit, both full runs | 192,108,862 |
| One-term upper-half prime | 57,887,255 |
| Two-term prime | 3,880 |
| Either odd-prime witness, independent full run | 57,891,135 |
| Degrees left in $1\le n\le10^9$ | 0 |
| Exact rational discriminants checked independently | 45 |
| Odd-prime character comparisons to those discriminants | 996 |

`logarithm_sieve.cpp` searches downwards and evaluates Jacobi symbols. `replay_logarithms.cpp` searches upwards, evaluates Euler’s criterion independently, and rechecks the number of candidate degrees. Both use Eratosthenes sieves. The larger one uses about 125 MB for its sieve.

`logarithm-cofactors.json` contains complete prime factorizations (including exponents) of the numerators of $X(m)$ and $Y(m)$, and a local witness for each remaining prime index. `check_logarithms.py` recomputes both rationals, checks the recursive primality certificates in `pratt-cofactors.json`, checks the products, and verifies the witnesses with polynomial arithmetic over finite fields. For odd primes the reported residue is a representative of the discriminant’s square class. At two it is the exact normalized discriminant modulo eight.

`check_square_places.py` verifies explicit square degrees with prescribed local squares. It also recomputes full finite-field resultants at square degrees divisible by the test prime.

The square-only programs cover $1\le s\le10^8$ at $n=s^2$. They agree on 38,757,941 dyadic and 11,242,057 two-term witnesses. The FLINT program also checks $s=5$ locally, and the C++ replay counts degree 25 in the published range. The latter uses 128-bit integer multiplication supported by GCC and Clang.
