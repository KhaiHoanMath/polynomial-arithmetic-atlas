# Irreducibility and Galois groups in five polynomial families

Research manuscript prepared for Khai-Hoan Nguyen-Dang on 10 December 2026. These are proposed, unrefereed proofs. The programs reproduce explicit finite steps. Reading the mathematical reductions in the manuscript is essential to interpreting the outputs. Nothing here is a formal proof in a theorem prover.

## Main statements and how to find them

- Theorem 1.1 classifies the rational binomial truncations for **every** n ≥ d+2 and 1 ≤ d ≤ 15. The four exceptional (d,n) are (4,7), (6,8), (6,10) and (12,16). Sections 2–8 give the proofs. The sextic proof includes the determination of a genus-two curve's rational points. Section 8 transports the answer to derivatives of geometric sums and gives a separate all-degree first-derivative corollary using the enclosed Borisov manuscripts.
- Section 9 treats every nonzero polynomial common coefficient over a field of characteristic zero, in degrees at least three. Only the cubic with H = Y factors. The quartic H = 6Y has geometric group A₄. The constant-coefficient classification is attributed in that section.
- Section 10 treats both Shareshian–Wachs enumerators with weight q to the power maj − exc. After removing the displayed forced factors, every positive-degree residual has the full group of signed permutations on the reciprocal pairs. The parameter q is transcendental.
- Section 11 treats every degree at least two and every odd prime for the windmill independence polynomials. It gives an exact square condition. It does not assert that the odd wild alternating condition has solutions.
- Sections 12 and 13 classify the Lommel polynomials of orders 1/2, 3/2 and 1 at every index n ≥ 2. The group formula on the nonzero roots involves two effective square tests. The conclusion does not require an assertion about whether either square is ever attained.

The paper includes source references for the earlier parts of these results. The unrestricted variable-degree truncation conjecture and arbitrary numerical specializations of the permutation enumerators are outside the theorems.

## Repository layout

The [seven linked chapters](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/binomial-truncations-through-fifteen.html) retain the section and equation numbers in the manuscript. The full proof texts are in the website build inputs under `content/named-updates/2026-12-10-five`.

The script `groups.py` evaluates the group criteria for individual parameters. None of the mathematical verifiers use its predictions as premises. The directory `checks` contains the numerical verification programs and the candidate units. The file `expected.json` collects the reference output lines for comparison after recomputation. The Cesàro check uses the existing sibling directory `../borisov_complete`.

## Running the checks

Use a 64-bit machine. The reference environment used CPython 3.12.16, python-flint 0.9.0, NumPy 2.3.5, SymPy 1.14.0, GP/PARI 2.17.2, GNU C++ 14.2.0 and GMP 6 with C++ headers and libraries. No special polynomial or elliptic curve databases are needed. Allow at least a few gigabytes of available memory and several tens of minutes for a complete single-process run, depending on the machine. Keep assertions enabled. Run from `scripts/five_families`.

~~~sh
python3 -B checks/verify.py
~~~

The driver uses the executable names gp and g++ by default. The environment variables GP and CXX may be set to absolute paths to the corresponding programs. It compiles the C++ checker in a temporary directory and calls the Borisov verifier in its own directory. It makes no network requests and does not modify the supplied certificates. A successful run ends with

~~~text
PASS. All requested calculations succeeded.
~~~

The option --skip-companion omits the earlier Borisov checks. The option --sample adds three optional cross-checks as described below. The option --only selects one or more named jobs. For instance the following run covers all computations in the sextic section, including the alternative local tests.

~~~sh
python3 -B checks/verify.py --only sextic_crosscheck
~~~

A direct GP run of a job is also possible, for instance

~~~sh
cd checks
gp -f -q -s 500000000 verify13.gp < /dev/null
~~~

GP can continue after a diagnostic, so require clean standard error and the success marker. The Python driver rejects a GP diagnostic or an output mismatch even when the exit code is zero. If another software release prints different diagnostic text, compare its output and the supplied transcript before drawing a mathematical conclusion.

## Verification map

All names in the middle column are arguments to --only.

| Section | Jobs | What is checked |
| --- | --- | --- |
| 2 | sextic_crosscheck | Runs sextic.gp, including the 19 resolvent interpolation values, the fifth-power equations, the quintic field and local square classes, the five rank bounds and the elliptic computations at 47. Repeats local tests by explicit residues and computes formal digits by a separate chord calculation. |
| 3 | higher | Degree-seven endpoint and cube tests, degree-nine and degree-ten cycles, square classes and Frobenius witnesses. |
| 4 | octic twelve perm | Small-prime slopes, exact Thue lists, irreducible factorizations and cycle tests, plus 108,864 normalised relative positions of the permutations. |
| 5 | verify11 cycle11 | The degree-eleven sieve, direct verification of five units in each of 89 fields, local ranks, comparison of input sets and the cubic equations forcing a 3-cycle. |
| 5 | verify13 brandt cycle13 square13 | The degree-thirteen sieve, 34 unit calculations with six units each at q = 53, six modular cases at level 30030, the cubic equations and the square test with the class 3003 of 13 factorial. |
| 6 | fourteen | The three simultaneous seventh-power constraints, residual equations and the 9-cycle. |
| 7 | fifteen group15 | The three sieves and 27 Thue equations, then all 135,135 involution choices before excluding those with no cross-pair. |
| 8 | low square5 | Low-degree witness lists, the two auxiliary quartic Thue forms and the short square-class sieve. |
| 8 | borisov | Runs all necessary checks in the two earlier manuscripts. No later section uses it. |
| 9 | check_pencil | Finite algebraic identities, residue calculations and point counts, including the quartic discriminant and the exceptional constant case. |
| 10 | check_sw | Two irreducible reductions in the proof and supplementary checks of the Chebyshev, first-order and dyadic expansions. |
| 11 | check_windmill | Integer, polynomial and rational bound checks accompanying the analytic, inertia and group arguments. |
| 12 | verify_half | Congruence periodicity, small slope exclusions, 24,500 interval boxes, good-prime witnesses and short prime intervals. |
| 13 | order_irr | Builds verify_one.cpp. The finite range below 2²²⁴ is treated by congruence and interval exclusions, including 5,720,600 pairs of congruences and 2,145,965 interval tests in the last stage. Progress goes to standard error. |
| 13 | verify_one onegroup | Auxiliary prime inequalities for both parities and exact small-degree signed-action witnesses. |

For the unit arguments the GP files units11.gp and units13.gp are *candidate data*. Every one used is tested by integral characteristic polynomial and norm ±1. Their logarithmic residue vectors are tested by finite linear algebra. There is no need for a certified fundamental system of units, a regulator or a class number in these tests. The expensive search for the units is not part of the proof. Setting regenerate11 or regenerate13 to 1 in a private copy of the respective allthue file reruns that search and can require substantially more time and memory. The 13-adic exponent tests and the calculation over the inert auxiliary prime 53 have distinct roles.

Every required call to thueinit uses the nonzero certification flag. The degree-thirteen coefficient list passed to the modular proof is compared directly with the list excluded by the quaternionic checker. This last computation uses integer arrays and linear algebra over the field with 13 elements. It does not assume diagonalizability of the reduced Hecke operators. The proof of the level and the identification of the Hecke module are in Section 5.

## Optional comparisons

The `--sample` option adds good-prime calculations on 69,867 binomial truncations, tests of the group utility, and symbolic identities. The theorem for every upper index uses the proofs in Sections 2–8.

The independent audit checks below use different calculations for the sextic local digits, prime-degree units, two trace reductions, Lommel signed permutations and analytic margins.

~~~sh
python -B -S check_sextic_digits.py
python -B check_prime_units.py checks
python -B -S audit_sw_permutations.py
python -B check_lommel_independent.py
python -B -S check_lommel_margins.py
~~~

See the [review record](../../literature/reviews/2026-12-10-five.md) for the scope of these additional checks.
