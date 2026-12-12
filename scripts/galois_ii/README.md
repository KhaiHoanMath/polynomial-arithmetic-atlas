# Checking the second volume of Galois groups

The [mathematical review](../../literature/reviews/2026-12-12-galois-ii.md)
relates the articles to the [family guides](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/proofs.html).
The manuscripts, programs and raw inventory are repository inputs. GitHub Pages
publishes the proofs and the [interactive review](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/group-audit.html).

## Reproduce the checks

Run from the repository root with Python 3.12 and a C++17 compiler called `g++`.
Use an environment with assertions enabled.

```sh
python -m pip install sympy==1.14.0 python-flint==0.9.0
python -B scripts/render-galois-actions.py
python -B scripts/galois_ii/run_checks.py
```

The renderer checks both volumes. For the second volume it compares the
18 article digests, line allocations, literal editorial changes, TeX labels
and generated text of 29 chapters. Its `--write` option restores those
chapters from the [edition inputs](../../literature/manuscripts/2026-12-12-galois-ii).
Seven additional family arguments have their own HTML sources. The site tests
check all 36 chapters, including every formula count and catalogue destination.

The verification driver reconstructs 24 supplied inputs in a temporary directory,
including the CSV line endings and terminal blank lines, and verifies their
SHA-256 digests. It checks the historical selection of 110 rows against the
658-record snapshot and the public comparison data. It compiles the finite
Gould–Hopper check, compares its full exceptional list with `exceptions.txt`,
runs the supplied Python verifiers and compares the resulting transcript
with [verification.txt](verification.txt). For the original assessments see
[Galois_audit.csv](audit/Galois_audit.csv). Current results come from the
catalogue during each build.

## What the additional programs check

The eighteen programs in [diagnostics](diagnostics) use their own identities,
recurrences or arithmetic tests. The elliptic check also compares the supplied
example code. Several runs check a finite proof step. Others test examples of
a theorem and can detect errors in a proposed formula.

| Program | Calculation |
| --- | --- |
| `check_gould_quadratic.py` | All 79,799 pairs below the analytic cutoff, with a square test and the short-product exceptions |
| `affine_and_basic.py` | Finite-field period and complementary-factor identities, discriminants and real-root counts through degree 15 |
| `affine_scales.py` | Quadratic factors, simple-root identities and the constant field in a cubic example |
| `complete_periods.py` | Block rotations and Frobenius actions for continuous big $q$-Hermite specializations |
| `newton_eliminant.py` | The degree-84 eliminant and 5,920 identities for blocks of the $q$-Pascal matrix |
| `newton_powers.py` | The two small degrees and 138 comparisons with terminating sums |
| `hahn_symmetry.py` | 90 recurrence and symmetry checks and 180 derivatives at the split grid |
| `period_and_elliptic.py` | Cubic norms, good-prime traces, character tables and the mixed level $41\cdot43$ |
| `check_necklace_support.py` | Exceptional small degrees and derivative, reciprocal and discriminant identities |
| `check_quartic_sextic.py` | Factorizations, witnesses for quintic groups and modular cycle types for lifts |
| `chebyshev_stern_jones.py` | Trace identities and separate recomputation of the 168 Stern and 398 Jones certificates |
| `grid_check.py` | Singular lower parameters in both finite-order models |
| `quadratic_tests.py` | The five Newton normalizations and their quadratic restrictions |
| `check_prime_all.py` | Rational norm bounds and 5,760 tests of exponents outside the powers of two |
| `check_sextic_cubes.py` | All 32,760 factorizations for the small cube levels in the odd-power exclusion |
| `independent_sparse.py` | Modular witnesses for the joint kernels at 624 exceptional levels and signs |
| `mixed_levels.py` | The reciprocal identity, 26,242 square tests, both trace estimates and 1,680 lifted complements |
| `discriminants.py` | The two congruence tests through 2,000, with direct derivative resultants through 100 |

The real-root count uses Descartes' rule on disjoint rational intervals.
The two changes of variable $1+t$ and $1/(1+t)$ separate the positive
half-line at one. The separating point is checked independently. Zero
and one sign variation give exact counts. The program also checks the
Sturm counts through degree nine.

## Try the three calculators

Run the examples from this directory.

```sh
python examples/exponential_section.py 3 0 3 3
python examples/exponential_section.py 2 0 3 40
python examples/elliptic_images.py 11 0 -1 1 -10 -20 --at 41 2
python examples/signed_groups.py stern 7
python examples/signed_groups.py jones 7
python examples/signed_groups.py folded 21
```

The exponential-section orders are 324 and 3,072,000. The second case
has the quadratic rotation constraint of discriminant $-20$. The elliptic
example needs the actual conductor and coefficients of a non-CM curve in
a model good away from the conductor. The input hypotheses require separate
verification. The conductor-11 example gives full image at all primes above
37. At $41^2$ the orders of the division and modular actions are
3,892,768,353,600 and 4,747,278,480.

The last three commands use, respectively, the exponent $k$ in $2^k-7$,
the second knot parameter $b$, and the folded degree $n$. For $b=7$ the
degree is five, the folded discriminant is 1,649 and the group on ten
roots has order 1,920. The calculators apply the theorems. They cannot
establish the unbounded statements or the cited mathematical inputs on
their own.
