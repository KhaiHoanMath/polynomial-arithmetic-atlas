# Independent audit: cubic Al-Salam–Carlitz coordinate powers

Audited source: `/tmp/atlas-round3/qfamilies/cubic_carlitz_coordinate_powers.tex`.

## Conclusion

The central-kernel obstruction at q=−1/2, the full higher-exponent Kummer calculation, parameter-power preservation, and exact arithmetic constants are sound. The joint full-block/residual-quadratic theorem is also sound. One branch-location typo was identified and sent to the author: in the q=−1 boundary proof, the first cyclic factor branches at a=±i, not a=±1. Taking a=i gives the required private branch point immediately; the theorem itself is unchanged.

## Central kernel at q=−1/2

The norm cube places the cubic-radical kernel in the augmentation plane of F_3³. The simple poles of all three roots at infinity force the nonzero diagonal line into the kernel. Since the augmentation plane has dimension two, the only smaller possible kernel is exactly that line, and it is central.

The six finite seed branch points have transposition inertia, while all radical functions are units there. At a=−1 their private zero orders are three, so cube extraction is locally unramified. Thus every finite inertia in the full cover is an involution.

If the kernel were central of order three, choose two finite inertia involutions with distinct transposition images. Their product cube lies in the central kernel; conjugation by either involution inverts it. It is therefore trivial. These involutions form an S_3 complement, giving a direct product C_3 × S_3. Each transposition coset has exactly one involution, so every finite inertia lies in this normal complement. The quotient by the complement would be a nontrivial degree-three cover of P¹ branched only at infinity, contradicting Riemann–Hurwitz. Hence the full augmentation plane occurs and the radical degree is nine.

## All d

The private order-three zero places force d | 3e_i for every Kummer relation coordinate. If d=3m, write e_i=m u_i. Then (product alpha_i^{u_i})^m being a (3m)-th power is equivalent to product alpha_i^{u_i} being a cube: the residual m-th root of unity has a cube root in the constant field. The cubic relation module therefore determines the entire relation module for every d divisible by three, including higher powers of three. Its order is exactly three and its generator is diagonal.

The norm cube has the explicit cube root −(a+1)/(2A) in the coefficient field. It imposes no additional arithmetic constant. Visible roots of unity and the matching geometric permutation order justify the exact field k(zeta_d).

## Other checks

- The cubic seed proof correctly uses the nonsquare discriminant criterion after Eisenstein irreducibility. The exceptional square-obstruction defect leaves only q=−1/2, where the displayed discriminant is squarefree.
- Away from q=−1/2 and the root-of-unity degenerations, a=−1 gives a private simple zero at an unramified seed fiber, producing the entire independent radical kernel.
- The zero fiber a=0 has roots 1,q,q², distinct and nonzero in the nondegenerate cases. All full splitting fields are unramified there, so arbitrary parameter powers are disjoint.
- For the joint theorem at n=mℓ+2, the proposed private branch points a=−1 for odd ℓ and a=r, r²=q, for even ℓ have nonzero quadratic norm and discriminant. The cyclic full block is totally ramified there. Every nontrivial cyclic common subfield is therefore excluded.
- The shared cyclotomic field k(zeta_(ℓd)) contains the quadratic block's k(zeta_d); the geometric product degree gives the exact common cyclotomic arithmetic action.

All claims are function-field statements. The distinction between irreducible factors, repeated factors, and the joint splitting group is maintained correctly.
