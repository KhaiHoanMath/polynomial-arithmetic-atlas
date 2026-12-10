# Exact checks for selected polynomial families

Khai-Hoan Nguyen-Dang · 10 December 2026

This directory contains the finite calculations accompanying the selected-family proof chapters in `content/named-updates/2026-12-10-selected`. The programs verify explicit integer inequalities, polynomial identities, finite-field certificates, and exhaustive finite ranges. The uniform mathematical conclusions also require the written reductions and the published results cited in those chapters. These programs are not a formalization of the complete proofs in a theorem prover.

## Running the complete verification

Use a 64-bit environment with Python 3.12, `python-flint==0.9.0`, and a C++17 compiler available as `g++`. Run the following commands from the repository root, with Python assertions enabled:

```sh
python -m pip install python-flint==0.9.0
python -B scripts/selected_families/src/verify.py
```

The driver compiles four C++ programs in a temporary directory, executes each compiled program, and runs nineteen Python check programs. It compares the complete middle-derivative sieve output with `src/deriv.txt`. It stops on a nonzero exit status, a failed assertion, or that output mismatch. A successful complete run ends with:

```text
All checks completed.
```

There are **23 check-program executions** and **4 compilation steps**, or **27 successful driver commands** in total. Compilation is not counted as an additional mathematical check. The large prime-gap and congruence sieves can take several minutes, depending on the machine. The verifier makes no network requests.

Both the pull-request validation workflow and the Pages publication workflow run the complete driver. Pages deployment depends on the selected-family verification job succeeding.

## Verification map

| Family or step | Programs | Finite content |
|---|---|---|
| Gutkin and order-two Gegenbauer | `gutkin.py`, `trace_checks.py`, `neighbors.py`, `mersenne.py`, `quartic.py` | Factor bounds, rational intervals, local arithmetic reductions, trace-group certificates, the Mersenne boundary case, and the exceptional degree-eight action. |
| Boros–Moll | `check_boros.py` | The finite irreducibility and group inputs below the uniform range, together with exact coefficient and inequality checks. |
| Gould–Hopper | `gh_orders.py`, `gh_gaps.cpp`, `gh_small.cpp` | Prime-interval coverage, small-order cycle conditions, and the prime criteria used for radical relations. |
| Middle derivatives | `derivative_bounds.py`, `derivative_sieve.cpp`, `derivative_last.py` | Rational bounds for the infinite range; the finite sieve; comparison with all 420 remaining pairs; exact Frobenius factor-degree certificates for those pairs. |
| Second derivatives | `second_pairs.py`, `second_small.py`, `second_smooth.py` | Two-block determinant bounds, the finite group range, and the smooth-neighbor enumeration. |
| Terminating Bateman | `check_bateman.py`, `check_bateman_two.py` | Low-degree cases and coefficient identities for the stated power-of-two degree sequences. |
| Windmill | `check_windmill.py`, `windmill_wild.cpp` | Exact discriminants and examples, followed by all 1,368,123,236 finite wild-parameter pairs in the nonsquare proof. |
| Prime-degree Perron | `check_perron.py` | Coprime denominator pairs, the pure-power cases, the exceptional modulus, and the degree-17 finite-field factorization. |
| Odd-prime-degree Mignotte | `check_mignotte.py`, `check_mignotte_pure_powers.py` | Coprime denominator pairs and an independent check of both pure-power signs for every prime exponent below 65,000. |
| Formula consistency | `formula_checks.py` | Exact discriminants and consistency of the displayed formulas with the parameter utility. This is supplementary to the other proof inputs. |

The files `src/deriv.txt` and `src/trace_primes.txt` contain finite certificate data used by the verifiers. The program `src/groups.py` evaluates the stated group formulas for particular inputs. It is a utility, not a proof of those formulas, and the driver does not count it as a check program.

## Perron and Mignotte dependencies

The revised main proofs use Laurent's explicit two-logarithm estimate to obtain the bounds (p<30000) and (p<65000), respectively. They then apply Bartolomé–Mihăilescu, Theorem 1.2(A), to the pure-power equations with (|Z|>1). The chapters check the coefficient hypotheses and the exponent-three exception explicitly. The (|Z|=1) cases have separate modular certificates; the Mignotte certificates are supplied by `check_mignotte_pure_powers.py`.

The published finite class-group calculations incorporated in that theorem are a cited dependency. These programs do not reproduce them. The group-theoretic classification inputs and the published explicit prime-distribution estimates are likewise stated in the proof chapters, rather than treated as computational outputs of this directory.

## Recorded result and optional comparison

`verification-results.json` records the complete run of the repository copy, with the check-program counts, source hashes, representative coverage counts, and the scope of the result. It contains no claim that finite calculations alone establish the general theorems.

The optional file `optional/pari_crosscheck.gp` supplies low-degree comparisons using PARI/GP and its standard Galois data package. **It was not rerun in this revision's verification pass** and is not part of the required driver or the recorded pass count.

`render_manuscript.py` converts the revised manuscript into the website's proof-chapter inputs. Rendering is separate from mathematical verification and is not counted among the nineteen Python checks.
