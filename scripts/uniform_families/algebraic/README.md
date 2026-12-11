# Exact algebraic certificates for the uniform-family reports

These programs accompany the Newton, classical orthogonal, fixed-base q,
Hahn and matrix-pencil chapters dated 11 December 2026. They verify exact
identities and the finite elimination certificates used in the proofs.
The uniform conclusions also depend on the geometric, valuation and
group-theoretic arguments in the chapters; checking a finite range of
indices is not offered as a proof of an unbounded theorem.

## Requirements and execution

Use Python 3 and SymPy. The audit was run with the versions recorded in
`verification-results.json`. There is no network dependency, external
dataset, Sage or proprietary computer-algebra dependency. The Charlier
rational and signed-Hermite verifiers use only the Python standard library.

From the repository root, run an individual certificate with, for example:

```sh
python scripts/uniform_families/algebraic/audit_qmeixner_quartic.py
python scripts/uniform_families/algebraic/verify_newton_q_independent.py
```

To run all programs in this directory:

```sh
for program in scripts/uniform_families/algebraic/*.py; do
  python "$program" || exit 1
done
```

Each program raises an exception if an assertion fails and reports its
successful checks on standard output. Some also write a compact JSON result
beside the program. The fixed-complex-base verifier is the longest program:
it took about 94 seconds in the recorded audit. Its formal expansions and
root-of-unity identities are exact, not floating-point approximations.

## Certificates by purpose

| Programs | What they verify |
| --- | --- |
| `verify_charlier_rational.py`, `verify_hermite_input.py` | Charlier discriminants, cubic and trace identities; the exact small cases needed by the signed-Hermite group argument. |
| `verify_meixner_newton_identities.py` | Meixner/Newton normalization, singular-shape shifts and exact low-degree identities. |
| `verify_rational_parameter_powers.py` | Classical Charlier/Laguerre rational parameter-power exceptions, factors and divisor-order identities. |
| `verify_q_asc_charlier.py`, `verify_q_meixner_rational.py` | Projective Newton normalizations, cubic formulas, discriminants and named-family relations. |
| `audit_asc_quartic.py` | The quartic Al-Salam–Carlitz discriminant-square obstruction and exact polynomial coprimality. |
| `audit_qmeixner_cubic.py`, `audit_qmeixner_quartic.py` | Exact elimination identities and finite-field coprimality obstructions for q-Meixner. The integer-evaluation reconstructions include explicit degree bounds. |
| `verify_q_meixner_residual_audit.py` | Residual quadratic norm identities and the exceptional genus-four obstruction to another square root. |
| `verify_six_q_normalizations.py`, `verify_q_laguerre_transfers.py` | The six fixed-base q normalizations and the exact big q-Laguerre/q-Laguerre transfers, including the zero second-shape product. |
| `verify_fixed_base_q_families.py`, `verify_askey_wilson_tower.py` | Canceled root-of-unity blocks, zero-base continuations, distinct Laurent correction orders, specialization identities and the explicit rational-map obstruction for continuous big q-Hermite. |
| `verify_fixed_shape_hahn.py` | Monic singular-shape and zero-shape factorizations for Hahn, q-Hahn, little q-Jacobi and continuous Hahn. |
| `verify_balanced_continuous_dual_hahn.py`, `verify_positive_pencil_fixed_sum_hahn.py` | Matrix recurrence, Laguerre slope, commutator, exceptional degree-two/three calculations and Wilson limit. |
| `verify_newton_q_independent.py` | An independent reconstruction of 20 checks from the manuscript, including the sharp universal Newton quartic, q-cubic loci, both quartic elimination obstructions and the genus-four residual discriminant. |

## Provenance and recorded outcome

`input-manifest.json` records the relative source locations and SHA-256
hashes of the 17 programs recovered from the supplied source archives. They
were replayed successfully before being copied here without modification.
The eighteenth program, `verify_newton_q_independent.py`, was reconstructed
independently from the manuscript equations before the corresponding source
audit programs were inspected. It also passed.

`verification-results.json` records those 18 successful executions. Counts
reported by different programs can overlap and should not be added as if
they were distinct mathematical theorems. The file also records strict
KaTeX and anchor validation of the 16 assigned catalogue manifests.

The mathematical scope requires the displayed coefficient fields. A free
shape parameter stays free; a fixed q is distinguished from a generic q;
polynomial and rational spectral substitutions have different theorems;
and the coordinate used for a parameter power is explicitly specified.
These certificates do not justify replacing an irreducibility result by
an unproved full Galois-group formula for its compositions.
