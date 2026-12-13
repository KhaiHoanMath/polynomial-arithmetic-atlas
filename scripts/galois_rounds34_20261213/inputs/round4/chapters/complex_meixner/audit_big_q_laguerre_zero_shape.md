# Independent audit: big q-Laguerre at zero second shape

Auditor: complex_meixner agent. Date: 2026-12-13.

Read the complete big_q_laguerre_zero_shape.tex. No mathematical blocker
was found.

## Nonzero spectral shift

For B nonzero, the radicands (q^j D t^s-B)/A have nonzero simple zeros.
Distinct q^j give disjoint zero sets. Each private valuation therefore
isolates one coordinate in every Kummer relation; all dth-power classes
are independent, yielding C_d^r. The cyclotomic arithmetic upper bound
matches the geometric degree and contained roots of unity, proving the
exact constants and unrestricted common cyclotomic action.

## Zero spectral shift

All blocks are constant multiples of one monomial radicand. The stated
choices satisfy eta_j^g=q^j D/A, so the product over h of each degree-e
factor is precisely the original degree-d binomial after removing A.
Different block constants prevent omitted coincidences. The multiplicities
m_j correctly sum to n for every finite order of q.

When n>=2 and q has order greater than one, two distinct blocks give a
dth root theta of q as their root ratio. If q=1, theta is already in
the cyclotomic field, so the repeated-block case does not falsely add
constants. When n=1, the omitted theta is correctly treated separately.

The claimed field is exactly K(t,beta). The rational parametrization
w=beta^u t^v, with u s_0+v e=1, is correct:

    w^e=eta^u t,   beta=eta^v w^(s_0).

It proves the field is K(w), hence regular over exactly K. This is a
complete constant-field argument even for arbitrary complex q and
arbitrary coefficient subfields k.

The arithmetic action preserves each j-block, as it should since q is
in k. The theta-character contributes (j-1)w_tau, while the single
beta choice contributes v. The condition zeta_g^v=tau(eta)/eta permits
exactly e lifts for each tau and gives the stated order e[K:k].

The factorization over k(t) follows from the full constant-field action
on the roots of Z^g-c_j and transitivity within each geometric degree-e
factor. Thus it includes exceptional binomial factorizations over k,
not merely the generic Kummer case.

## Boundaries

The root-of-unity indexing and multiplicity formula are valid also at
q=1. The statement explicitly concerns the canceled polynomial
continuation there, so it does not evaluate undefined hypergeometric
denominators. Negative parameter powers are transported by the actual
base-field automorphism t -> 1/t.

The complete stated scope is ready for inclusion.
