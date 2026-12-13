# Exact checks for classical polynomial omissions

Run from the repository root with Python 3 and SymPy 1.14:

```sh
python scripts/classical_omissions/run_checks.py
```

The runner executes all ten suites, copies each script into its own isolated temporary directory, and checks
its independently computed report. It needs no network access or local
workspace paths. The same command is required by the validation and publication
workflows.

| Suite | Finite verification scope |
| --- | --- |
| `check_finite_invariant_examples.py` | 75 exact assertions on fixed-determinant, unitriangular, flag and unitary identities and root actions. |
| `check_witt_eliminants.py` | 44 exact Witt quartic identities, trace criteria, factors and cyclic actions. |
| `verify_folding.py` | Five explicit eliminants, five characteristic reductions and 30 finite action-kernel checks. |
| `verify_general_folding_frobenius.py` | Two exact generic-linear-form norm identities in characteristics two and three, including the essential Frobenius twist of auxiliary coefficients. |
| `verify_affine_coxeter.py` | 61 reflection matrices, including 26 twisted affine Cartan models; 914 affine-A reflection words; nine finite-characteristic reductions; transpose and reversed-word checks for the twisted models. |
| `check_round2_combinatorics.py` | 5,231 naturally labelled posets through six vertices; 498 labelled matroids through five elements; 32,768 directed-support/cycle-weight patterns; conjugacy-type sections through size seven; alpha-permanent sections through size eight. |
| `check_redei_q_examples.py` | 504 complete Rédei factorizations; 117 Q-tower checks; 40 branch identities; five binary cubic and six ternary dyadic tower members. |
| `check_orthogonal.py` | 36 exact assertions: isotropic orbit-product and zero-level identities for q=3,5, plus vector/projective orthogonal actions and arithmetic Frobenius actions for q=3,5,9. |
| `check_group_determinants.py` | Ten certificate groups: the universal integral S3 factorization, its characteristic-two and characteristic-three degenerations, the characteristic-two quotient-map rank, four cyclic p-group augmentation powers, the C3/F2 constant extension, and three quaternion regular-matrix examples. |

These computations check the stated finite identities and samples. They are not
a substitute for a proof of an infinite theorem, formal verification, or external
peer review. The full arguments are in
[`content/named-updates/2026-12-13-classical-omissions`](../../content/named-updates/2026-12-13-classical-omissions/).
The adjacent JSON files preserve the finite reports.

The algebra-norm continuation adds `check_norm_algebras.py`: 23 exact integer and characteristic-two checks of Zorn multiplicativity, trace reassociation, Albert and octonion characteristic identities, a transposition section, discriminants and smoothness witnesses. Its infinite all-form theorems are proved in `content/named-updates/2026-12-13-algebra-norms/`.
