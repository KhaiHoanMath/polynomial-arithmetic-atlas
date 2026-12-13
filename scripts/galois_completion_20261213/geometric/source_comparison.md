# Source comparison: continuous big q-Hermite at zero base

Checked 13 December 2026.

## What was already present

The classical recurrence is Koekoek--Swarttouw (1998), §3.18,
equation (3.18.4), printed page 104. It is also equation (13) in
Floreanini--LeTourneux--Vinet (1995). Both primary documents were opened
and the recurrence inspected. They fix the normalization; no Galois
classification is attributed to them.

The retained Atlas proof
`content/named-updates/2026-12-12-galois-ii/continuous-big-q-hermite-exceptional-bases.html`
already establishes

\[
 P_n(Y;a,0)=R_n(Y)-aR_{n-1}(Y),\qquad
 \operatorname{Mon}(R_n/R_{n-1})=S_n.
\]

For a general fixed rational map G, that proof identifies the zero-base
answer as `Mon((R_n/R_{n-1}) composed with G)`. This is a description in
terms of a further monodromy problem, not the explicit root action for
every translated power and every parameter power supplied here.
The earlier root-of-unity complete-period theorem concerns a different
Chebyshev block, `D_l(Y)-t^(b l)`, and does not cover the zero-base pencil.

## What this note additionally proves

For every n >= 2, every positive d and b, and every complex B, the note
determines the full group of

\[
 R_n(B+X^d)-t^bR_{n-1}(B+X^d).
\]

The kernel is exactly the rotation vectors whose total sum is zero modulo
d, gcd(d,b), or 1, according as B is a zero of R_(n-1), a zero of R_n,
or neither. Infinity valuations prove all relations before parameter
substitution; a cyclic eigenvector calculation proves the exact relation
subgroup after substitution. No unknown radical rank remains in the answer.

For every rational B, the note also supplies the complete arithmetic
permutation action, including its possible twist, and the exact cyclotomic
constant field. The exceptional rational shifts are precisely the relevant
occurrences of 0, 1, and -1; the signs are given by congruences in n.
The n = 1 boundary has a complete cyclotomic factorization.

The standard external input is Kummer duality, checked in Lenstra's
*Galois Groups of Radical Extensions*, Theorem 1.1. The specific
multiplicative relation subgroups are proved directly here.

## Review and limits

Two independent readings checked the branch calculation, singleton and pair
valuation patterns, saturation of the relation subgroup, cyclic descent
when b shares factors with d, the rational sign table, the constant-field
degree comparison, and n = 1 and n = 2 boundaries. No substantive gap was
found in those readings.

The exact checker passed 30 derivative identities, 30 Riccati identities,
11 squarefree branch-discriminant cases, 240 exceptional-shift/sign cases,
160 arithmetic permutation-group order and action checks, 256 binomial
factorization identities, and seven independent specialization Galois groups.
These are finite diagnostics; the all-index theorem follows from its proof.

One diagnostic records a specialization drop: at n = 3, d = b = 2, B = 0,
t = 1 gives group order 24, while the generic arithmetic order is 48;
t = 2 has order 48. This illustrates the function-field scope.

The work does not settle arbitrary nonzero exceptional bases, every rational
spectral map, or every rational numerical specialization. It adds a complete
stated family, without a historical-priority or exhaustive-search claim.

## Primary links inspected

- https://tudelft.roelofkoekoek.nl/documents/as98.pdf
- https://arxiv.org/pdf/math/9504217v1
- https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf

Primary documents were inspected through web retrieval; the existing Atlas
proof was read from the current Git checkout.
