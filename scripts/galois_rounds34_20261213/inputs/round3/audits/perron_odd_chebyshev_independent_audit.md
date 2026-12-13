# Independent audit: odd-index first-kind coefficient-two powers

13 December 2026. This audit concerns raw odd n>=5, so residual degree d=n-[3|n]>=3. The n=1 and n=3 boundaries require separate arguments.

## 1. Exact reduction and private valuations

Write F_n=D_n-2D_(n-1), R_n=F_n/(Y-1)^delta, delta=[3|n]. In characteristic two, for odd n,

    D_n(Y)=Y H_n(Y)^2,

where H_n is monic separable, degree (n-1)/2, with H_n(0) nonzero. Indeed D_n(z+z^(-1))=z^n+z^(-n), and the n-th roots of unity in characteristic two are distinct. Pairing z with z^(-1), the nontrivial pairs yield distinct nonzero values of Y; z=1 yields Y=0. The value Y=1 occurs exactly when 3 divides n.

Consequently R_n modulo two is Y H_n^2 when delta=0, and Y(Y+1)(H_n/(Y+1))^2 when delta=1. Thus every residue multiplicity is at most two. Over a sufficiently large unramified extension of Q_2, Hensel factors all have degree one or two. Their splitting compositum therefore has ramification index a power of two. The unique root with residue zero has valuation exactly two: the other roots are units, and v_2(product roots)=v_2(4)=2. Removing Y-1 does not affect this fact. Transitivity supplies a private valuation for each root. After adjoining any roots of unity, the ramification index at two remains a power of two. Hence every odd-primary Kummer relation is zero, including higher odd prime powers.

A useful precision: when 3 divides n there are TWO simple residues, zero and one. Only zero has positive valuation. This does not interfere with the argument.

## 2. Exact discriminant valuation

The formula is

    v_2(disc R_n)=n-1-2 delta.

The simple residual roots at zero, and at one if delta=1, have unit derivative. For a root alpha with nonzero residue different from one, the identities for D_n give

    (alpha^2-4) F_n'(alpha)
       = 2 ((2n-1)alpha-(5n-4)) D_(n-1)(alpha).

The denominator, the linear bracket, and D_(n-1)(alpha) are all units. For the last assertion use the parametrization by an n-th root z: D_(n-1)(z+z^-1) reduces to z+z^-1. Thus F_n'(alpha), and R_n'(alpha), have valuation one. There are n-1 such roots if delta=0 and n-3 if delta=1. Summing derivative valuations proves the formula. The sign-epsilon version follows by Y -> -Y.

Do not claim the raw discriminant has valuation n-1 in the removable-root case. In fact F_n'(1)=-2(n-1) when n is an odd multiple of three, and its valuation can exceed one. Removing that root also makes the other root of residue one simple.

The valuation is even, so the squarefree part d0 of the discriminant is odd. Its positive fundamental discriminant D has v_2(D)=0 or 2.

## 3. Dyadic relations and maximal extraction

Let L be the totally real natural S_d splitting field, E=L(zeta_m). Complex conjugation is central in Gal(E/Q). A real element of L that is a square in E has all of its Galois conjugates of the same sign: a square root is real or purely imaginary, and centrality preserves this alternative. For d>=3, every root ratio has positive and negative conjugates, because both root signs occur and S_d is doubly transitive. Thus no root ratio is a square in E.

Apply a transposition to a relation modulo 2^k. Subtracting the two vectors gives a power of one root ratio. Since E contains mu_(2^k), a nonsquare has order exactly 2^k in E*/E*^(2^k). Therefore every dyadic relation vector is constant. Together with Section 1, every relation vector modulo m is constant.

The only remaining class is c=product roots, c=+4 or -4. No eighth root beta of either c can belong to E: beta*conjugate(beta)=sqrt(2), while central conjugation makes every conjugate of beta*conjugate(beta) strictly positive. The two conjugates of sqrt(2) have opposite signs.

For c=4, a square root is 2; a fourth root is sqrt(2). The latter belongs to E exactly when 8 divides m. Indeed the maximal abelian subfield is Q(sqrt(Delta),zeta_m), and the conductors of Q(sqrt(2)) and Q(sqrt(2Delta)) both have 2-part eight, because d0 is odd. Thus kappa is 1 for odd m, 2 for even m not divisible by eight, and 4 for m divisible by eight.

For c=-4, a square root is 2i and a fourth root is 1+i. If 4 divides m, kappa=4. If m is odd, kappa=1. If m is 2 modulo 4, kappa=2 exactly when i belongs to E. This is equivalent to the conductor of Q(sqrt(-Delta)) dividing m (the direct conductor four cannot divide m in this case); otherwise kappa=1.

## 4. Arithmetic action checks

The discriminant condition is sgn(pi)=chi_D(u) if D divides m.

The norm condition is zeta_kappa^(sum v)=tau(beta)/beta, where beta^kappa=c. This gives:

* c=4, kappa=2: sum v=0 modulo two.
* c=4, kappa=4: i^(sum v)=chi_8(u).
* c=-4, kappa=4: i^(sum v)=(1+i^u)/(1+i). Thus sum v=0 modulo four if u=1 modulo four, and sum v=3 modulo four if u=3 modulo four.
* c=-4, kappa=2 with m=2 modulo four: (-1)^(sum v)=sgn(pi) chi_B(u), B=disc Q(sqrt(-Delta)).

The fourth-root character for -4 must NOT be simplified to (1-u)/2 modulo four: that expression depends on u modulo eight, whereas 1+i only depends on u modulo four.

Kummer duality then gives kernel order m^d/kappa. Together with the seed/cyclotomic degree d! phi(m)/2^[D|m], this gives the advertised exact group order and makes the displayed subgroup equal to the Galois group by degree comparison. The action is transitive because a rotation in one coordinate can be compensated in another coordinate; hence the power polynomial is irreducible. Irreducibility can also be read from Capelli: odd powers are ruled out by the norm's valuation two, squares and the -4 exceptional form by the mixed real signs.

## 5. Audit conclusion

The route is mathematically sound within the stated degree scope, assuming the retained seed S_d theorem and mixed-real-sign assertion. The exact discriminant argument above closes the conductor simplification without extrapolating from numerical checks. The low-degree boundary remains separate.
