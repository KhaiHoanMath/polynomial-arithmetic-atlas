# Replaying the calculations

The five commands below require only Python 3. They verify the finite square-class and cycle witnesses, and the finite modular recurrences used for the infinite towers.

```sh
python check_parabolic.py --replay
python check_period4.py --replay
python check_period3_powers.py
python check_period4_powers.py
python check_period4_towers.py
```

The first two read the stored split-prime witnesses for all 999 orders in each period. The period-four replay determines every necessary cycle type by Euclidean polynomial division and modular exponentiation. The last three commands regenerate the power-cover JSON files and assert that the residue witnesses cover the initial segments and every repeating class.

The following independent checks use python-flint 0.9.0 for finite-field or rational factorization. They rebuild the polynomials from their definitions and recreate their result files.

```sh
python check_division.py
python check_mixed.py
python check_bluher.py
python check_hessian.py
```

These check 6,452 prime-to-characteristic elliptic division polynomials, 456 mixed levels, 12,158 Bluher specializations and the complete degrees of twelve Hessian dynatomic polynomials containing 2,082 distinct roots across the tests. The optional SymPy script `check_identities.py` checks the fractional-linear symmetries, changes of variables, discriminants and multiplier identities used in the chapter.
