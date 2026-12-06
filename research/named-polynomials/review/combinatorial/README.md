# Verification files

The five reciprocal-polynomial CSV files give prime witnesses for the Galois groups of the reduced polynomials over the rationals. Each table ends at index 420. The two zero-degree derangement residuals have empty witnesses recorded as zeroes.

| Table | Coefficients | Indices | Records |
|---|---|---:|---:|
| `Eulerian.csv` | Ordinary Eulerian | 3–420 | 418 |
| `TypeD.csv` | Even-signed Eulerian | 4–420 | 417 |
| `Derangement.csv` | Derangements by excedances | 2–420 | 419 |
| `NarayanaA.csv` | Type A Narayana | 3–420 | 418 |
| `NarayanaB.csv` | Type B Narayana | 2–420 | 419 |

Run the following commands from this directory with Python 3.10 or later. The reciprocal and left-factorial checks use python-flint 0.9. The windmill check uses the standard library.

```sh
python -m pip install python-flint==0.9.0
python verify_reciprocal.py
python windmill.py
python left_factorial_tree.py 5000000
```

The verifier reconstructs each polynomial from two coefficient formulas and factors its trace polynomial at every recorded prime. To regenerate a witness table, run `python verify_reciprocal.py make NarayanaA 420 15001` and redirect standard output to a new file. Substitute any family name in the table. The theoretical interpretation of each test is in the proof notes.

For an independent direct check of the residue-one exceptions among odd primes at most one million, compile the C++ program.

```sh
c++ -std=c++17 -O3 left_factorial.cpp -o left_factorial
./left_factorial 1000000
```

The disk-backed version, `python left_factorial_blocks.py 144000000`, checks the interval below the two published large-prime tables in batches and prints the cumulative exception list. The saved `left-factorial-through-144m.txt` records the complete run through 144,000,000. It found only $3$ and $11$ among 8,125,403 odd primes. The calculation writes temporary products to disk. To choose a temporary directory on a drive with adequate space, set `ATLAS_PRODUCT_TMP`. By default each run uses fresh products.

The two further tables `Stirling2.csv` and `Stirling3.csv` certify the ordinary symmetric group in orders 2 and 3 of the Stirling-permutation Eulerian polynomials. Run `python stirling_eulerian.py 2 160` and `python stirling_eulerian.py 3 160` to verify them.

Run `python windmill_blades.py 1001` for the all-prime classification at 516 blade counts. It enumerates the exact difference-of-squares candidates and verifies six extra transpositions and one alternating group.
