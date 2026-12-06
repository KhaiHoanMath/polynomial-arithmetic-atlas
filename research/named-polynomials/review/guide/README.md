# Replaying the Euler–Frobenius, Radau and Heun checks

The Euler–Frobenius and Radau tables give exact modular witnesses. The Heun table provides worked rational examples of the discriminant-norm identity in the proof chapter.

Use Python 3 with `python-flint==0.9.0` installed. Run the commands from the directory containing these scripts and their CSV files.

```sh
python euler_frobenius.py verify
python euler_frobenius_bounds.py
python radau_groups.py verify
python heun_norm.py
```

- `euler-frobenius-reverse.csv` contains one row for each degree from 2 through 1,500. The verifier recomputes a signed resultant and checks that two nonzero discriminants have opposite quadratic characters. The numerical inequalities in the analytic argument for all higher degrees are checked separately with Python’s rational arithmetic.
- `euler-frobenius-fixed.csv` covers the four values 2, −2, 3, −3 of the Eulerian coordinate through degree 250. The Frobenius factor degrees, together with the irreducibility proof in the chapter, certify the full symmetric group in the Appell variable.
- `radau-groups.csv` gives a full symmetric group certificate for each Legendre–Radau interior polynomial of degree 1 through 320. Factor-degree subsets at good primes jointly rule out every possible rational factor degree.
- `heun-norms.csv` gives 40 characteristic-polynomial discriminants and norms of Stieltjes discriminants at four rational parameter choices, for degrees 1 through 10. The generic Heun group calculation is proved in the chapter.
