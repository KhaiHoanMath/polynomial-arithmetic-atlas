# Independent audit: all complex Laguerre shapes

**Verdict: PASS.** I found no substantive mathematical gap in the corrected supplement `/tmp/atlas-round4/classical_pencils/laguerre_all_shapes.tex`, read together with its precursor `/tmp/atlas-round4/classical_pencils/classical_pencils.tex`. The two exceptional quadratic boundaries have different geometric behavior and different arithmetic constants; both distinctions are handled correctly.

Audit date: 13 December 2026. Auditor: arithmetic-families agent, independently of the supplement's author. This is a proof audit; the finite computations below support the audit but do not replace the uniform arguments.

## 1. Extension to a multiple numerator

The infinity argument in the precursor uses coprimality of `P,Q`, squarefreeness of `Q`, and their degrees. It does not require squarefreeness of `P`. It therefore still gives the full wreath group when `Q(B) != 0`, and the sum-zero subgroup when `Q(B)=0`.

Let `N` be the normal closure of inertia over all nonzero finite parameter values. Its seed projection is all `S_n`: the quotient is unramified at infinity and could branch only at zero, which is impossible for a nontrivial characteristic-zero cover of the projective line. When `Q(B) != 0`, commutators of lifts of seed permutations with coordinate rotations generate the augmentation module `V_0` inside `N`.

In the generic shift case, modulo `V_0` the ambient group is `C_d x S_n`. Inertia at the nonzero norm zero has full cyclic-sum image. Commutators with `{0} x S_n` give `{0} x A_n`; an odd inertia element at an additional branch value away from the norm zero has sum zero and supplies the remaining sign. This correctly excludes a norm-sign coupling. Such a coupling really can occur in degree two, so the additional branch hypothesis is essential.

If `P(B)=0`, all nonzero finite inertia has zero sum, and `N=V_0 semidirect S_n`. The only power-base intersection is the stated norm-cover intersection of degree `gcd(d,b)`.

If `Q(B)=0` and `n>=3`, the identity `[V_0,S_n]=V_0` is valid over every `Z/dZ`: choose three distinct indices and commute `e_i-e_k` with `(i j)`. Thus `N` is the whole sum-zero group. This argument deliberately excludes degree two, where it would be false for even `d`.

The arithmetic reconstruction by contained constants and matching upper and lower orders remains valid in all three allowed cases.

## 2. Truncated-exponential seed at alpha=-n

The monic identities `P(Y)=Y^n` and `Q(Y)=(n-1)! sum_(j=0)^(n-1) Y^j/j!` are correct. The relation `Q'=Q-Y^(n-1)` proves that `Q` is squarefree and coprime to `P`. All poles of `P/Q`, including infinity, are simple.

For `C=nQ-YQ'`, the identity `C'=C-Q` is particularly useful. A zero of `C` is nonzero and is not a zero of `Q`, so `C'=-Q !=0` there. The additional identity `C=(n-Y)Q+Y^n` gives the exact critical-value formula `R(Y)=Y-n`. Hence the `n-1` nonzero finite critical values are distinct and simple. They are nonzero because `C(n)=n^n`.

Their inertia normal-generates the seed group by the one-branch impossibility. Transitivity plus generation by transpositions proves `S_n`, with no specialization argument needed. For `n>=3`, two distinct nonzero transposition branches guarantee the extra branch required in the generic-shift case. For `n=2`, the only nonzero branch is `-4`, and `B^2/(B+1)=-4` gives exactly `B=-2`; the separate denominator-zero value is `B=-1`.

## 3. Quadratic denominator-zero boundary B=-1

The polynomial is

`F=(A X^d-1)^2-A D t^b X^d`.

Before the power base change, the geometric group is dihedral of order `2d`. The inertia at each seed branch `0,-4` is a reflection; their product is a rotation generator. The normal closure of the reflection at `-4` is the whole group for odd `d`, and has index two for even `d`. In the latter case its quadratic quotient is explicitly `sqrt(T/A)`, because suitable radical roots satisfy `(theta_1^(d/2)+theta_2^(d/2))^2=T/A`.

Consequently the index drops exactly when **both d and b are even**. When at least one is odd, the geometric group remains transitive of order `2d`. The exact arithmetic constants are `k(zeta_d,eta)`, `eta^d=A^(-2)`; the product relation and full geometric order leave no further constant extension.

For `d=2e,b=2r`, the two displayed factors

`A X^(2e)-1 +/- A gamma t^r X^e`, with `gamma^2=D/A`,

multiply to `F`. Each is geometrically irreducible of degree `d`, and their splitting fields coincide geometrically under `X -> zeta_d X`. The joint geometric group is `C_e semidirect C_2`, of order `d`, with two orbits of size `d`. The full polynomial is irreducible over `k(t)` precisely when `gamma` is not in `k`, since then constant-field automorphisms exchange these two geometric factors.

The exact constants

`K=k(zeta_d,delta,gamma)`, `delta^e=-1/A`, `gamma^2=D/A`,

are all contained in the splitting field. The arithmetic action constraints in the manuscript are correct:

`zeta_d^(v_1+v_2)=tau(delta)/delta`, and `(-1)^v_1=(-1)^v_2=tau(gamma)/gamma`.

Since `delta^e` belongs to `k`, its phase quotient is in `mu_e`; hence the first constraint already forces equal parities. For each `tau`, there are exactly `e` choices for `v_1`, one for `v_2`, and two block permutations, giving `d` lifts. The upper bound `d[K:k]` equals the geometric order times the degree of the contained constants. Thus both the exact constant field and occurrence of all specified lifts are proved.

For `A=D=1,d=b=2`, the two quadratics `X^2 +/- tX-1` share the quadratic splitting field `k(t)(sqrt(t^2+4))`, so their joint group is `C_2`, as predicted.

## 4. Quadratic norm-sign boundary B=-2

Here

`F=(A X^d-2)^2-Dt^b(A X^d-1)`.

Before the parameter power, the full wreath group has order `2d^2`. At the only nonzero finite branch `T=-4`, setting `z=T+4` gives `A^2 X^(2d)-AzX^d+z`, Eisenstein over `C((z))`. Its inertia is a `2d`-cycle. Modulo the augmentation subgroup its image is a generator `(1,1)` of a subgroup of `C_d x C_2`; its normal closure contains the augmentation subgroup. The quotient by that closure is trivial for odd `d` and quadratic for even `d`.

The explicit quadratic quotient for even `d` is `sqrt(T)`. With the manuscript's notation,

`s^2=T(T+4)`, `delta^d=(T+4)/A^2`, and `(s/(A delta^(d/2)))^2=T`.

Thus the index-two group occurs exactly when both `d,b` are even. Its defining character is the product of the norm parity and the seed permutation sign:

`(-1)^(v_1+v_2) sign(pi)=1`.

This subgroup has order `d^2` and is transitive: sum-zero rotations are transitive inside either block, and an odd-sum block exchange connects them. The polynomial remains geometrically irreducible in this boundary, unlike the preceding boundary.

For even-even powers, the exact constants are

`K=k(zeta_d,gamma)`, `gamma^2=D`.

The constant `gamma=s/(A delta^(d/2) t^(b/2))` is explicitly contained. Applying an automorphism yields precisely

`(-1)^(v_1+v_2) sign(pi)=tau(gamma)/gamma`.

For every constant automorphism the right-hand side fixes one index-two coset in the wreath group, of size `d^2`. This gives an upper bound `d^2[K:k]`, matched by the known geometric order and contained constants. Thus no unaccounted constant (in particular no `sqrt(A)`) remains. When at least one power is odd, the full geometric order similarly forces the exact constants `k(zeta_d)`.

For `A=D=1,d=b=2`, the group of `X^4-(t^2+4)X^2+t^2+4` is `C_4`, consistent with the actual order-four normal closure of the local 4-cycle.

## 5. Other negative integral shapes and joint constants

The monic identity `L_j^(-m)(Y)=Y^m L_(j-m)^(m)(Y)` holds for `j>=m`, with the manuscript's monic normalization. It produces exactly the stated fixed factor and positive-shape moving factor. The two are coprime over `k(t)` because the moving factor's value at `Y=0` is a nonzero polynomial in `t`.

The fixed splitting field is `k` when `B=0`, otherwise `k(zeta_d,rho)` with `rho^d=-B/A`. A splitting field over `k(t)` is regular over its exact constant field in characteristic zero, so the moving field is linearly disjoint from every further constant extension over those constants. This proves that the joint constants are exactly `K_mov K_fix` and that every compatible pair in the displayed arithmetic fiber product occurs. The fixed-root affine action and multiplicity `m` are correctly included. The remaining degree-one moving case is covered by the precursor's separate rule.

These cases exhaust all complex shapes without omitting either quadratic exception.

## 6. Independent exact checks

The script `/tmp/atlas-round4/arithmetic/audit_laguerre_boundaries.py` wrote `/tmp/atlas-round4/arithmetic/audit_laguerre_boundaries.json` with status **PASS**. It checks:

- The truncated seed identities, squarefreeness/discriminant, derivative relation, and critical-value relation for 12 indices `n=2,...,13`.
- Both required negative-shape identities in 66 degree/shape cases `2<=n<=12`, `1<=m<=n-1`.
- The explicit algebraic identities for the two quadratic boundaries.
- Exact permutation normal closures for both boundary groups for every `d=1,...,16`, including their orders, transitivity or two-orbit decomposition, and the cyclic `C_4` norm-sign case at `d=2`.

The uniform proof is independent of this finite range. No outstanding corrections remain from this audit.
