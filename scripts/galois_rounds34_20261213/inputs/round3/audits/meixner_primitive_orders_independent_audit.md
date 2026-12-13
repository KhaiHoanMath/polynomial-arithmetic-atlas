# Independent audit: all Al-Salam–Carlitz indices at primitive orders 1–16

Audited source and verifier:

- `/tmp/atlas-round3/qfamilies/primitive_orders_through_16.tex`
- `/tmp/atlas-round3/qfamilies/verify_primitive_orders_through_16.py`

## Mathematical conclusion

No mathematical gap found in the criterion, the lift from modular certificates, the all-index reduction, or the exact arithmetic actions and constants.

An independent full rerun of the supplied verifier passed: all 105 residual cases, 315 explicit Bezout identities, 105 private-branch remainders, degree/leading-coefficient gates, and every aggregate table entry.

The finite range is the primitive root order, not the polynomial index or either power. For a fixed order ell, only the residual degrees 2≤r<ell require certificates; the recurrence then treats every n=m ell+r.

## Degree and specialization safeguards

The norm has degree r and leading coefficient q^[r(r−1)/2]. The discriminant has degree r(r−1) and leading coefficient the square Vandermonde of 1,q,…,q^(r−1). A finite-field element of exact order ell preserves both leading coefficients because r<ell. The chosen primes p satisfy p>ell>r, so p divides neither r nor r(r−1); the derivative degrees are preserved as well.

These checks are essential: squarefreeness after a degree-dropping reduction alone would not certify characteristic-zero squarefreeness. The manuscript and verifier explicitly supply the required checks. Exact order also gives the homomorphism Z[q]/Phi_ell(q)→F_p; the script independently checks Phi_ell(q0)=0. Nonzero modular resultants therefore imply nonzero cyclotomic resultants. The nonzero remainder modulo the monic a^ell+1 proves the claimed nondivisibility directly. Field embeddings then preserve all these nonzero elements for every primitive complex conjugate q.

## Geometric group criterion

The Newton formula is Eisenstein in a at Y=1 because r<ell. The leading homogeneous factorization gives distinct unramified slopes at infinity. A squarefree discriminant gives finite transposition inertia, and these inertia groups normally generate the seed group; no nontrivial unramified cover of P¹ exists. The resulting transitive transposition group is S_r.

Squarefree norm zeros disjoint from the seed discriminant are private simple zeros. They give all r independent radical coordinates for every d. The a=0 fiber consists of the distinct nonzero values q^j, so the full radical splitting field is unramified there and disjoint from every parameter-power cover.

The full root block has cyclic degree ell*d and total ramification at every simple zero of a^ell+1. A nonzero private-branch remainder supplies one such zero at which the residual field is unramified. Every nontrivial subfield of the cyclic block ramifies there, proving the exact direct-product joint group. This argument survives the parameter power because the selected parameter value is nonzero.

## Arithmetic and boundaries

Visible roots of unity supply k(zeta_d) or k(zeta_(ell*d)). The independently proved full geometric degrees attain the common cyclotomic permutation upper bounds, proving the exact constants and every stated arithmetic permutation. When q is in k, its being fixed is already incorporated in Gal(k(zeta_(ell*d))/k).

The r=0, r=1, q=1, and n=0 cases are treated separately and correctly. For r=0,1 the displayed coefficients are independent of q, so the coefficient-field descent is valid. Multiplicities do not affect the splitting group, and the manuscript does not call a repeated or mixed-block original polynomial irreducible.
