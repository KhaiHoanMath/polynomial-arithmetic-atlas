## Complete finite certificate list {#necklace-2pq-certificates}

This table lists every support-collision pair with \(q<131\). For the 35 pairs with \(q<67\), the seed column gives all recorded modular primes; for the other 18, theorem L2 supplies the seed. The last two columns give the simple-root noncube witness in (K4). The checker regenerates the entire parameter list and requires equality, so a missing row is a verification failure.

| \(q\) | \(p\) | \(\deg R\) | Seed proof: modular primes or L2 | \(\ell\) | \(a\) |
|---:|---:|---:|:---|---:|---:|
| 5 | 7 | 61 | 3, 17, 5 | 31 | 21 |
| 5 | 11 | 95 | 3, 7 | 37 | 15 |
| 5 | 13 | 117 | 7, 3 | 31 | 11 |
| 5 | 19 | 169 | 13 | 67 | 17 |
| 7 | 13 | 169 | 3 | 67 | 47 |
| 7 | 19 | 247 | 3 | 43 | 26 |
| 11 | 13 | 265 | 2, 3 | 67 | 35 |
| 11 | 23 | 473 | 7, 3 | 79 | 44 |
| 11 | 31 | 651 | 7, 3 | 43 | 15 |
| 11 | 43 | 895 | 3 | 67 | 18 |
| 13 | 19 | 469 | 11 | 67 | 26 |
| 13 | 37 | 925 | 11, 3, 5 | 79 | 43 |
| 17 | 19 | 613 | 5 | 103 | 53 |
| 17 | 67 | 2,197 | 5 | 43 | 19 |
| 19 | 37 | 1,369 | 7, 13 | 67 | 63 |
| 23 | 47 | 2,093 | 3 | 43 | 26 |
| 23 | 67 | 3,015 | 5, 13 | 61 | 16 |
| 29 | 31 | 1,741 | 11, 5 | 73 | 37 |
| 29 | 43 | 2,437 | 5, 7 | 73 | 32 |
| 29 | 59 | 3,335 | 5, 3 | 37 | 22 |
| 31 | 61 | 3,721 | 11, 5 | 43 | 30 |
| 37 | 73 | 5,329 | 7 | 67 | 32 |
| 37 | 109 | 7,957 | 3 | 97 | 49 |
| 41 | 43 | 3,445 | 5, 7 | 61 | 31 |
| 41 | 61 | 4,921 | 17, 5 | 73 | 2 |
| 41 | 83 | 6,683 | 5, 3, 11 | 37 | 15 |
| 41 | 163 | 13,165 | 5, 3, 7 | 61 | 31 |
| 43 | 127 | 10,795 | 11, 5 | 61 | 17 |
| 47 | 139 | 12,927 | 5, 3 | 43 | 19 |
| 53 | 79 | 8,269 | 7 | 73 | 50 |
| 53 | 107 | 11,183 | 11 | 61 | 31 |
| 53 | 157 | 16,485 | 7, 5 | 43 | 15 |
| 53 | 211 | 22,105 | 5, 11, 13, 3 | 73 | 38 |
| 59 | 61 | 7,081 | 7, 5 | 67 | 36 |
| 61 | 181 | 21,901 | 7, 3 | 79 | 16 |
| 67 | 199 | 26,467 | L2 | 79 | 26 |
| 71 | 73 | 10,225 | L2 | 67 | 23 |
| 71 | 211 | 29,751 | L2 | 79 | 49 |
| 71 | 283 | 39,835 | L2 | 67 | 17 |
| 73 | 109 | 15,769 | L2 | 67 | 4 |
| 79 | 157 | 24,649 | L2 | 73 | 62 |
| 83 | 167 | 27,473 | L2 | 67 | 28 |
| 83 | 331 | 54,535 | L2 | 73 | 32 |
| 89 | 179 | 31,595 | L2 | 43 | 12 |
| 97 | 193 | 37,249 | L2 | 79 | 31 |
| 101 | 103 | 20,605 | L2 | 61 | 31 |
| 101 | 151 | 30,301 | L2 | 43 | 19 |
| 103 | 307 | 62,935 | L2 | 61 | 17 |
| 107 | 109 | 23,113 | L2 | 79 | 11 |
| 109 | 163 | 35,317 | L2 | 103 | 18 |
| 113 | 227 | 50,963 | L2 | 37 | 15 |
| 113 | 337 | 75,825 | L2 | 61 | 16 |
| 127 | 379 | 95,887 | L2 | 79 | 40 |

### Exact inputs and replay

The complete modular factor coefficients, multiplicities and reciprocal-gcd witnesses are retained in the [verification directory](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/necklace_completion_20261214). The seed certificate documentation in `certificates/seeds/README.md` records the exact degree-intersection method. The 64 modular degree patterns in `certificates/seeds/degree-patterns.md` provide a compact human-readable view; the compressed JSON inputs contain every coefficient needed for replay.

From the repository root:

```sh
python -m pip install -r scripts/necklace_completion_20261214/requirements.txt
python -B scripts/necklace_completion_20261214/verify_all.py --workers 2
python -B scripts/necklace_completion_20261214/render_sources.py --check
```

The first verification command replays all proof certificates. The final command checks the complete web proof against its mathematical source; it requires Pandoc 3.1.11.1, installed by the existing repository helper `scripts/galois_completions_20261213/install-pandoc.sh`. No claim of an independent implementation of the finite-field arithmetic library or of formal proof-assistant certification is made.
