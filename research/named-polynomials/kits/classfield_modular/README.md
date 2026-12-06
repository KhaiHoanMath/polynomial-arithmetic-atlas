# Arithmetic geometry and ramification checks

The scripts use Python 3.12 and SymPy 1.14.0. From this directory run

~~~sh
python -m pip install sympy==1.14.0
python -W ignore verify_dickson_periods.py > dickson_periods_new.txt
diff -u dickson_periods_results.txt dickson_periods_new.txt
python -W ignore verify_additional.py > additional_new.txt
diff -u additional_results.txt additional_new.txt
~~~

An empty diff reproduces the recorded output. All tests use exact arithmetic. The first script checks both kinds of Dickson polynomial over the rationals and prime finite fields and checks the arbitrary-modulus Gaussian period stabilizer against exact reduction modulo the cyclotomic polynomial. The second script checks the Deuring polynomial counts on Ogg's exceptional primes, the complete two-block multinacci discriminant formula in a finite range, odd-prime multiplicity bounds for Mignotte polynomials, and all three irreducible quartic Weil group types. The proof chapters give the unrestricted theorems and define the parameter ranges.

The results cover 616 rational Dickson factorizations, 3,036 finite-field Dickson factorizations, 379 Gaussian period subgroups, 14 Hasse root counts, 322 two-block polynomials, 230 Mignotte parameter pairs and 227 quartic Weil polynomials.

References for the finite checks include [Bhargava–Zieve](https://doi.org/10.1006/ffta.1998.0221), [Auer–Top](https://arxiv.org/abs/math/0106273), [Cipu–Luca](https://www.anstuocmath.ro/mathematics/pdf1/cipu.pdf), [Schinzel's irreducibility theorem as stated by Filaseta–Murphy–Vincent](https://doi.org/10.4064/bc118-15), [Garmi's October 2026 preprint](https://arxiv.org/pdf/2610.22764v3) and [Oort's account of the Tate and Honda theorems](https://math.nyu.edu/~tschinke/books/finite-fields/submitted/oort.pdf).

For an independent verification of the three-prime necklace resultants used in the necklace proof companion, use Python with python-flint 0.9.0. The second implementation constructs the divided difference monomial by monomial, takes a multivariate resultant in FLINT, and computes the traces of multiplication in the power basis.

~~~sh
python -m pip install python-flint==0.9.0
python verify_necklace_resultants.py 5 7 11 13 17 > necklace_resultants_new.txt
diff -u necklace_resultants_results.txt necklace_resultants_new.txt
~~~
