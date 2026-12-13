# Audit and correction: all-complex Laguerre pencils

Auditor: complex_meixner agent. Date: 2026-12-13.

## Genuine blocker in the first version

The proposition removing numerator squarefreeness contains an invalid group
inference in its generic-shift case. Having V_0 in N, surjecting to S_n, and
surjecting to the sum quotient does not force N to be the whole wreath
product: a diagonal relation between sum parity and permutation sign can
remain.

Concrete counterexample to the stated proposition and the subsequent
n=2,B!=-1 corollary:

    n=2, alpha=-2, B=-2, A=D=1, d=b=2.

The polynomial is

    X^4-(t^2+4)X^2+t^2+4.

Its seed discriminant is t^2(t^2+4), while the product of the two
radicands is t^2+4, which becomes a square in the seed field. The geometric
group is C_4, not the predicted C_2 wr S_2 of order eight.

## Complete missing quadratic table

For n=2, alpha=-2, B=-2, write T=D t^b. The polynomial is

    F=(A X^d-2)^2-T(A X^d-1).

Before parameter powers its group is the full C_d wr S_2. The only nonzero
finite branch is T=-4, whose inertia is a 2d-cycle: near T=-4 the polynomial
in X is Eisenstein, since its constant term has valuation one and every
nonleading coefficient vanishes.

In the wreath abelianization C_d x C_2, this inertia maps to (1,1).
Its normal closure contains V_0 by commutators with individual coordinate
rotations. Consequently its quotient is trivial for odd d, and is C_2
for even d. The latter quotient is represented by sqrt(T).

Therefore:

- If d or b is odd, the geometric group remains the full wreath product
  of order 2d^2. Exact constants are k(zeta_d), with the unrestricted
  semilinear wreath action.
- If both d,b are even, the geometric group is the index-two subgroup

      {(v_1,v_2;pi): (-1)^(v_1+v_2) sign(pi)=1},

  of order d^2. It is transitive on all 2d roots, hence the polynomial
  remains geometrically irreducible.

In the even-even case exact constants are

    K=k(zeta_d,gamma), gamma^2=D.

All arithmetic actions are

    (i,j) -> (pi(i),u j+v_i)

subject to

    (-1)^(v_1+v_2) sign(pi)=tau(gamma)/gamma.

To prove the constant is contained, choose the seed difference
s=y_1-y_2 with s^2=T(T+4), and delta=beta_1 beta_2 with
delta^d=(T+4)/A^2. Then

    w=s/(A delta^(d/2)),  w^2=T,
    gamma=w/t^(b/2).

The relation gives the arithmetic upper bound d^2[K:k], equal to
the geometric lower bound times the contained constants. This proves
the entire action and exactness. For d=b=2,D=1 the subgroup is C_4.

## Repair sufficient for the all-Laguerre theorem

When Q(B)!=0 and P(B)!=0, it suffices to have a nonzero finite seed
branch value different from T_B=P(B)/Q(B) with odd inertia.
At that branch the product radical is unramified, so N/V_0 contains
(0,odd permutation); normal closure gives the sign direction independently.
Together with the full sum inertia at T_B, and the commutator subgroup,
this rules out the diagonal parity obstruction.

For alpha=-n,n>=3 there are n-1>=2 distinct nonzero simple-transposition
branches. At least one is different from the single norm zero T_B.
Thus the intended Laguerre conclusion holds in all degrees n>=3
after this repair.

More generally, in the generic-shift case the only possible exception
is: d even and seed discriminant squareclass c*T*(T-T_B). Then an even
parameter power gives precisely the parity/sign intersection above.
The polynomial norm has only one nonzero zero, so no other cyclic
character of the wreath abelianization can be canceled by the sign
character.

## Parts independently checked and found sound

1. The P(B)=0 row of the multiple-numerator proposition is correct:
   the norm cover is ramified only at 0,infinity, so N lies in ker(sum);
   V_0 inclusion and surjection to S_n then do imply equality.
2. The Q(B)=0,n>=3 row is correct: [V_0,S_n]=V_0 follows using
   three distinct indices over every Z/dZ.
3. The alpha=-n seed formula Q_n=(n-1)!sum(Y^j/j!) is correct.
   Q_n'=Q_n-Y^(n-1) proves squarefreeness. The Wronskian argument
   gives simple nonzero critical points, and T=Y-n makes their values
   distinct and nonzero. The nonzero transpositions generate S_n.
4. The n=2,alpha=-2,B=-1 dihedral intersection boundary is correct,
   including its even-even factorization, the equal geometric splitting
   fields, constants k(zeta_d,delta,gamma), and both arithmetic parity
   conditions. Here delta^(d/2)=-1/A and gamma^2=D/A.
5. The negative-integral factor identity in monic normalization is correct:
   L_j^(-m)=Y^m L_(j-m)^(m). The moving factor and fixed factor are coprime.
   The stated constant compositum fiber product gives the full arithmetic
   splitting group, including a reducible degree-one moving factor.

After adding the B=-2 boundary and repairing the generic-shift argument,
the all-complex Laguerre classification is complete.
# Re-audit of the incorporated repair

The revised manuscript was read again after the parity/sign correction was incorporated. The proposition now has the necessary extra odd-inertia hypothesis in the generic-shift row. Modulo the augmentation subgroup, that inertia separates the sign quotient from the norm quotient. The P(B)=0 row and the Q(B)=0, n>=3 row remain valid without that extra hypothesis.

The new B=-2 quadratic section is correct. The inertia at T=-4 is a 2d-cycle, its image in C_d times C_2 is a generator with coordinates (1,1), and its normal closure has quotient of order gcd(d,2). The displayed function s/(A delta^(d/2)) squares to T, so the even-even base change gives precisely the parity/sign kernel. The constant gamma has square D, without an extra A factor. The subgroup is transitive and the arithmetic constraint has exactly the asserted number of lifts. The C_4 example is a correct independent diagnostic.

I found no remaining blocker in the repaired all-shape Laguerre chapter.

