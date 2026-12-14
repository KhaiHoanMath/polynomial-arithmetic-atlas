# Factored quadratic Newton groups

The complete report is `newton_quadratic_joint_groups.pdf`, with source
`newton_quadratic_joint_groups.tex`. It proves the joint geometric and
arithmetic Galois groups of

\[
(AX^{2d}+Bt^m)^2-CX^{2d},\quad A,B,C\in\mathbb Q^\times,
\quad d,m\ge1.
\]

It includes the exact constant field, a closed formula for its degree,
every root permutation, the rational irreducible-factor criterion,
and all signed and small-degree boundaries. The correspondence to the
Atlas `newton-fixed-data-polynomial-compositions` entry is stated
explicitly. Its broader arbitrary-map scope is not claimed solved.

`audit_newton_joint_groups.py` independently calculates 168 finite
permutation groups using Schreier--Sims and 15 constant fields using
exact primitive elements and minimal polynomials. Its complete passing
output is `audit_newton_joint_groups.json`. These checks are diagnostic;
the report contains the unbounded proofs.

The Newton chapter and these checks were authored by the agent assigned
to the Meixner component, then handed to the parent researcher for a
separate mathematical audit. The proof is an independent derivation
from the proposed formula, rather than a literature priority claim.
