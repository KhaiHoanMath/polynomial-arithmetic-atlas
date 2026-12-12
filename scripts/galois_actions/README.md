# Exact checks for the Galois actions

The eight articles of 12 December 2026 use eleven finite verification programs.
The [family directory](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/proofs.html)
gives the mathematical statements, their parameter ranges and the proofs that
reduce the infinite families to the finite cases.

## Reproduce the calculations

From the repository root, use Python 3.10 or newer with assertions enabled and a
C++17 compiler. The replay was tested with Python 3.12.16 and GCC 14.2.0. The
driver uses `g++` by default. Set `CXX` to the path of another compiler if
needed. There are no third-party Python dependencies.

```sh
python -B scripts/galois_actions/run_checks.py --jobs 4
```

The [driver](run_checks.py) stages the verified inputs in a temporary directory,
runs the calculator regression tests, performs the [additional checks](check_examples.py)
below and replays all eleven original programs. It compares the complete output of
the original programs with the supplied transcript, ignoring the elapsed time
and outer whitespace. A missing or altered result fails the replay. Use
`--jobs 1` for a sequential run.

The [original runner](verify.py) also supports individual checks. For example,
to inspect only the Wronskian rows of lengths five and six, run

```sh
python -B scripts/galois_actions/verify.py --only verify_five_six.py
```

This shorter command omits the full comparison and the calculator tests.

## What the programs establish

| Family | Programs in [certificates](certificates/) | Finite inputs |
|---|---|---|
| Hermite Wronskians | [Diagonal and first two rows](certificates/verify_wronskian.py), [third row](certificates/verify_third_row.py), [fourth row](certificates/verify_fourth_row.py), [fifth and sixth rows](certificates/verify_five_six.py) | The diagonal and low-row certificates, 48 residue tests, 147 and 146 cases in the next two rows and 395 cases for $k=5,6$ through $n=202$. The exceptional folded polynomial at $(11,5)$ is checked separately within those 395. |
| Multiple Hermite | [Hermite checks](certificates/hermite_checks.py) | Prime chains and residue tables, together with determinant comparisons for the two Hermite articles. |
| Odd trinomials | [Odd-degree bounds](certificates/odd_check.py) | Rational estimates, the degree-9 interval calculation and inequalities in degree 27. |
| Integral Laguerre | [Galois and radical tests](certificates/laguerre_verify.py), [irreducibility](certificates/laguerre_irreducibility.py), [negative parameters](certificates/laguerre_triangle.cpp) | The local scan covers 10,258,057 reduced pairs with $5\le n\le4000$. The programs also treat small degrees, exceptional resolvents, Pell bounds and 1,628,110 pairs in the negative-parameter triangle. |
| Jacobi and Zernike | [Power checks](certificates/verify_jacobi.py) | Prime intervals, ten local rows, exceptional norms, quadratic classes and cubic and quartic characters. The earlier Jacobi and Legendre theorems remain separate inputs. |
| Quadratic-trace Lucas and Stern | [Lucas checks](certificates/Lucas_check.py) | 239,620 interval inequalities, residual orders, discriminant norms, wreath products and 112,569,463 stabilizer witnesses for multiples of 30 below 400,000. |

The two articles on symmetric polynomials use mathematical arguments without
external finite computations. None of these programs formally verifies the
unbounded arguments or the cited literature.

## Trinomial calculator

The [calculator](examples/trinomial.py) gives a permutation action for

$$
X^{nd}+\varepsilon X^d-c,\qquad n\ge3\ \text{odd},\quad
\varepsilon\in\{-1,1\},\quad c\in\mathbb Z\setminus\{0\},\quad d\ge1 .
$$

**Before using the result**, establish that $X^n+\varepsilon X-c$ is
irreducible over $\mathbb Q$ and its group contains $A_n$. The program assumes
both hypotheses. In particular, the article proves both when $n$ is an odd
prime, $\varepsilon=-1$ and $|c|$ is a positive power of a prime. For other
inputs the answer is conditional on those hypotheses. The program uses trial
division for $d$ and $|c|$.

```sh
python -B scripts/galois_actions/examples/trinomial.py 7 -1 3 6 --rows
python -B scripts/galois_actions/examples/trinomial.py 7 -1 -3 6 --rows
```

The orders are 2,821,754,880 and 1,410,877,440 respectively. A row specifies
the block permutation sign, the multiplier $u$ modulo $d$ and the required
sum of the rotations modulo $J$. Every rotation vector satisfying that
congruence occurs. Pairs absent from the table are forbidden.

The [supplied regression tests](examples/test_trinomial.py) enumerate 36
small actions and test multiplication and order in 1,116 compatibility tables.

## Additional arithmetic checks

The [supplement](check_examples.py) computes the 395 folded Hermite coefficient
lists from the linearization identity and compares them with the recurrence.
For $(11,5)$ it computes the discriminant by the Euclidean resultant, multiplies
the stated factors modulo 7 and 13 and tests each by trial division. The cubic
and quintic norms modulo 7 are 3 and 2, respectively. Their distinct square
classes explain why the fifteenth power of Frobenius reverses three signs.

For 58 trinomial seeds and $1\le d\le32$, it performs 41,156 comparisons at
good odd primes $p<100$. Write $e=\gcd(J,p-1)$ and let $s$ be the calculator's
predicted sum of rotations at Frobenius. Reducing $\lambda^J=c$ and
$\lambda^{p-1}=\zeta_J^s$ at a prime over $p$ gives

$$
c^{(p-1)/e}=\zeta_e^s.
$$

In these tests the right side is a sign. The left side can be computed
directly modulo $p$. An additional 196 cubic action tables are obtained by
enumerating cyclotomic automorphisms and checking whether the action on each
candidate radical descends to the prescribed field. These checks test the
implementation under the hypotheses of the article.

The [Lucas norm check](check_lucas_norms.py) accompanies the web edition's
[Corollary 9.2](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/stern-lucas-wreath-groups.html#prime-norm-test).
It verifies the periods of the geometric sums modulo 17 and 29, the
quadratic calculation modulo 5 and the list of 47 reduced residue classes
modulo 112. It also compares 2,000 integer resultants with the modular
calculations. The recurrence reduces $27^rD_r(t)$ to $u+vt$ at a root of
$27T^2+bT+c$ and then takes its quadratic norm. This avoids finite-field
root choices in the integer computation. Both supplementary programs run
automatically in the replay.

## Source correspondence

[SHA256SUMS](SHA256SUMS) contains the original digests of the eleven
certificate programs, the calculator, its regression script and the original
runner. Seven files lost a trailing blank line during import. The driver
restores that line where required and checks the digest before running the
original bytes. The driver and the additional arithmetic checks were written
for this edition.

The original archive manifest had 35 entries. Each was checked before import.
Its SHA-256 digest is
`eeba155e1c68970c33f7461719185a0628fc04220df4fad4cf20801973e4c3ef`.
The normalized verification transcript has SHA-256 digest
`923931c301abaae4dd7ee6e0818d1ef7417f18c3083696aa462ed85f21edfe41`.
