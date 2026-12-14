# Independent audit: joint Al-Salam–Carlitz root blocks

**Source reviewed:** `factor_research/tutte/carlitz_joint_all_shifts.tex`.
**Reviewer task:** independent skeptical review of the full shifted-block theorem, especially the common shift `B=1`, arithmetic constants, and branch-intersection arguments.
**Date:** 14 December 2026.

## Verdict

The mathematical argument passes this independent review. I found no missing hypothesis or false group/constant-field assertion in the stated scope. The theorem is complete for all spectral shifts and all positive coordinate/parameter powers in the residual-index-one root-of-unity class; at `q=-1`, this includes every index. It does not assert the unproved arbitrary-polynomial-map or higher-residual-index scopes.

The result is substantively stronger than determining the two factor groups separately. At the common shift, both a geometric intersection and a larger joint constant field occur. The proof addresses both effects explicitly.

## The critical checks

### 1. Individual cyclic block and the sum condition

Over `C(z)`, the radicals `(ζ_ell^j z-B)/A` have distinct simple zeros when `B≠0`, so the Kummer kernel is `C_d^ell`. In the boundary `B^ell=1`, intersecting this Kummer field with `C(z,t)`, where `t^N=(z^ell-1)/E`, gives degree exactly `h=gcd(d,N)`:

- The intersection is a cyclic quotient of an exponent-`d` group, hence its degree divides `gcd(d,N)`.
- The product of all radicals exhibits a root of `z^ell-1` of that exact order.

The kernel is therefore the coordinate-sum subgroup. A cyclic permutation of the radical labels fixes their product, so it lifts with the parameter `t` fixed and has order `ell`. This justifies the semidirect-product structure; the text is not assuming it merely from a group order.

The subgroup projects onto every radical coordinate because `ell≥2`. Combined with cyclic block rotation, this proves the full block irreducible even on the boundary. The hypothesis `ell≥2` is essential here and is present.

### 2. The two nonexceptional field intersections

For `B=0`, the full binomial extension is totally ramified at all `ell` seed branch values, while the residual has at most one of these finite branch values. At an unused value every nontrivial quotient of the full cyclic extension remains ramified, so the common field is trivial.

For `B≠0` and `B^ell≠1`, one private-radical inertia generator outside the residual branch locus has normal closure containing the entire `C_d^ell` kernel. A second unused seed branch value then kills the remaining cyclic quotient. This is enough for linear disjointness; the proof does not require all branch loci to be disjoint. Pulling back `a=Dt^s` preserves the required local simple branch behavior because all selected values of `a` are nonzero.

### 3. The shift `B^ell=1`, `B≠1`

The residual branch at `a=B-1` lies outside `a=0` and outside `a^ell=-1`. The argument excluding `(B-1)^ell=-1` is correct: the simultaneous unit-modulus equations force `B=e^{±iπ/3}`, and `B^ell=1` then forces `6|ell`, contradicting the proposed value `-1` for `(B-1)^ell`. Consequently the cyclic residual is totally ramified at a point unramified in the full block, proving trivial intersection.

### 4. The common shift `B=1`

Let `g=gcd(d,s)` and `e=d/g`. The residual splitting field is a rational field with a parameter `u` satisfying, up to constants, `t=u^e` and `theta=u^(s/g)`. This follows from `gcd(e,s/g)=1` and uses no false assumption that the residual polynomial remains irreducible.

Over this field, the parameter exponent of the full block becomes `s*ell*e`. Since `d|s*e`, its Kummer sum modulus is exactly `d`. Hence the joint geometric degree is `ell*d^ell/g`; comparing with the two individual degrees gives the intersection degree `d/h` with `h=gcd(d,s*ell)`.

The two explicit identities force `w=0 mod g` and `sum(v_j)=ell*w mod d`. The allowed permutations have exactly the computed extension degree, so all occur. This determines the actual permutation group, not just its order.

### 5. Dihedral simplification at `ell=2`

The parametrization `v_0=w+x`, `v_1=w-x` is a bijection for every `d`, including even `d`: no division by two is used. Block rotation sends `x` to `-x` and fixes `w`. Therefore the group is `D_(2d) × C_(d/g)` with the manuscript's order convention. The boundary values `d=1,2` are included consistently.

### 6. Joint constants and the extra roots of unity

At `B=1`, the ratio `(product beta_j)/(theta^ell)` is a `d`th root of `(-1)^(ell-1)`. When `ell` is even, the field already contains `mu_d`, so adjoining any root of `X^d+1` recovers all of `mu_(2d)`, including a primitive `2d`th root. The normalization with `kappa=zeta_(2d)` is therefore legitimate even when an initially chosen ratio is not primitive. When `ell` is odd, the ratio can be normalized to `1`.

The residual identity exhibits the root `delta^g=D/A`. All constant fields claimed are Galois: they contain the relevant roots of unity and all conjugates of the displayed radicals.

For each fixed automorphism of the proposed constant field, the two character equations admit exactly `(d/g)*d^(ell-1)*ell` root permutations. This upper bound equals the proved geometric degree times the degree of the constants already exhibited in the splitting field. Equality proves both the exact constant field and the completeness of the arithmetic root action. No unproved regularity assumption is hidden in this count: base extension can only lower the degree, which supplies the required lower bound.

The individual constant `eta` is indeed contained in the joint field through `eta=kappa^(d/h)*delta^(ell*g/h)`. The exponent `ell*g/h` is integral because `h/g=gcd(d/g,ell)`.

### 7. Arithmetic factors of the residual

For an irreducible factor of `Z^g-D/A` with root `delta`, the factor `X^e-delta*t^(s/g)` is irreducible over `k(delta)(t)` by the valuation denominator `e`. Moreover `delta=theta^e/t^(s/g)` belongs to the root field. The tower law therefore gives exactly degree `e*[k(delta):k]`, validating the stated correspondence of irreducible factors over `k(t)`.

### 8. Root-of-unity identity

The recurrence normalization is consistent with the standard monic Al-Salam–Carlitz I family, and type II is obtained by `q→q^(-1)`. The Newton expansion at a primitive root of order `ell` has only its two endpoint Gaussian coefficients. Their sign is `(-1)^ell*q^(ell(ell-1)/2)=-1`, for both parities of `ell`. The recurrence is periodic and its coupling vanishes at each multiple of `ell`, giving the full block identity. The continuation is stated by recurrence, so no singular hypergeometric expression is evaluated.

### 9. The explicit octic–quartic example

For `(ell,d,s)=(2,4,1)`, the individual geometric orders are `16` and `4`, whereas the joint geometric order is `32` and the geometric intersection has degree `2`. The individual constants are `Q(i)`, while the product/root ratio yields `zeta_8` in the joint field. The arithmetic order is `32*[Q(zeta_8):Q]=128`.

Thus the arithmetic intersection of the two original factor fields is only `Q(i)` (degree `32*8/128=2`), while after passing to algebraically closed constants the intersection becomes a nonconstant quadratic field. These apparently different conclusions are compatible: the compositum acquires new constants. The manuscript describes precisely this phenomenon.

## Independent executable checks

The companion `audit_carlitz_joint.py` constructs actual permutations on both root sets and checks their cardinality, faithfulness, and full closure for fourteen arithmetic parameter triples, including the order-128 example and several odd/even root-block orders. It also verifies the dihedral coordinate bijection, the base-change exponent and intersection formulas, the norm signs via resultants, and the branch-separation polynomial gcd through order 128.

The exact counts and source hash are in `audit_carlitz_joint.json`. These finite checks are independent diagnostics of the formulas. The conclusions for unbounded parameters rest on the arguments reviewed above.
