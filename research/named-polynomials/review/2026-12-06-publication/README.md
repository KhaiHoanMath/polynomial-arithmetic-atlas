# Review for the public edition

**Khai-Hoan Nguyen-Dang · 6 December 2026**

These reports document source comparisons, mathematical checks and exact computations supporting the public edition. They distinguish fresh proof review from attributions or records carried forward. They do not certify historical priority or external journal acceptance.

## Reports

- `riley-yamamura/evidence.md`: local ramification, global generation, analytic estimates, exact locators and independent finite replays.
- `structural/structural-audit.md` and `extended-audit.md`: Heun, Adler–Moser, multiple Hermite, Gončarov, minus-one Jacobi, Bannai–Ito and related generic families.
- `structural/binomial-arithmetic-audit.md`: unconditional Thue computations and the complete finite Pell certificate.
- `catalogue/public-attribution-review.md`: the row-by-row contribution register and priority comparisons.
- `catalogue/uniform-necklace-mirimanoff-audit.md`: the infinite arguments and finite checks needed by the strong irreducibility and discriminant theorems.
- `catalogue/kishi-yamada-proof-audit.md`: the two integral-parameter classifications and the earlier conditional group results.

The sources and outputs for the checks accompany these reports. The distribution contains verification programs, not precompiled dependencies or copies of third-party papers. Install Python with SymPy and, for the larger polynomial calculations, python-flint. The C++ replays use a C++17 compiler. The Diophantine replays require a local PARI/GP installation with `thueinit(F,1)` for unconditional certification; the fresh runs used PARI/GP 2.19.1.

## Repeating selected checks

From the verification archive root, the structural scripts accept the original source-check directory and a local GP executable explicitly:

```sh
python review/2026-12-06-publication/structural/verify_sextic_thue_independent.py --source review/source-checks --gp /path/to/gp
python review/2026-12-06-publication/structural/verify_binomial_low_degree_independent.py --source review/source-checks --gp /path/to/gp
```

The Riley/Yamamura audit is self-contained. Its `SHA256SUMS` covers the exact proof snapshots, source programs and output records that were reviewed. Run its Python checks from their own directories. In its `checks/watch` directory, compile and execute the full-range replays as follows:

```sh
c++ -O3 -std=c++17 replay_logarithms.cpp -o replay_logarithms
./replay_logarithms 1000000000
c++ -O3 -std=c++17 replay_square_range.cpp -o replay_square_range
./replay_square_range 100000000
```

The outer archive's `SHA256SUMS` covers the complete released collection. Mathematical proofs, finite certificate results and HTTP source-access records have different scopes and are identified separately.
