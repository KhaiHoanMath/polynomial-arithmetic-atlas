# Independent audit: complex Meixner and Krawtchouk continuation

Auditor: arithmetic_families agent. Date: 13 December 2026.
Source reviewed: `/tmp/atlas-round4/complex_meixner/complex_meixner_krawtchouk.tex` (read through the seed, branch, certificates, radical descent, and arithmetic-power proofs).

## Verdict

**The stated seed and power results are proved in the manuscript. I found no substantive gap in the reviewed arguments.** In particular the uniform double-transitivity proof, the negative-shape/Krawtchouk simple-collision construction, and the degree-four/five certificate implications are valid. Scope is correctly limited: the all-complex-shape result beyond degree five is double transitivity, not an assertion of a full symmetric group.

## Uniform double transitivity

The affine curve is smooth by the parameter ODE away from p=0,1 and by the simple endpoint fibers there. The top homogeneous form has distinct nonzero slopes by the Laguerre ODE and admissibility; hence every branch has a simple pole of p and Y at infinity. The bounded-pole lemma is valid: a minimum-degree polynomial representative of degree e>s would have its top binary form vanish at all n distinct infinity points; either e<n makes that impossible, or division by the squarefree top form lowers the representative degree.

For an orbit of a root stabilizer, its sum therefore has the form A Y+B p+C. The transported orbit matrix has zero diagonal and constant positive row and column sum. At p=0, exactly the root labeled n−1 has nonzero first derivative, because y_i−i has order at least n−i and the total trace derivative is −n(a+n−1)≠0. Differentiating the orbit identity makes all off-diagonal entries of one column equal. They cannot all be zero because its column sum is positive. Thus the orbit contains every other root. This proves double transitivity uniformly for every admissible complex shape; no classification of finite groups is being smuggled into the argument.

## Negative shapes and every Krawtchouk cutoff

The substitution a=1−n−γ and p=−q gives the claimed positive-coefficient-in-falling-factorials sum. At nonnegative integers the value is positive. The parameter equation has R_qq=nγR/[q(1+q)] at a critical point, so it is disconjugate on q>0: two zeros force an impossible signed extremum, and a multiple zero contradicts ODE uniqueness. This establishes positivity in the forbidden intervals.

On the top allowed interval, every summand of H has strictly positive second logarithmic derivative. The logarithm of the sum is strictly convex, including the nonnegative variance term. Endpoint divergence produces a unique minimum, and its monotonicity and limiting values give a unique q_* with minimum one. At that point R_YY>0 and R_q>0, so the collision is exactly double and has simple ramification.

The downward propagation inequality is correct. With y in the lower allowed interval, y+1 lies in a forbidden interval, so R(y+1,q_*)>0. The bracket is strictly greater than

    2 − (n−3−γ)/(nγ),

when the numerator is positive, and is positive immediately otherwise. The hypothesis γ≥(n−3)/(2n+1), together with the strict q_*<1/(nγ), therefore gives a negative point in each lower allowed interval. Two roots in every such interval, plus the exact top double root and (for odd n) one negative root, exhaust degree n. There is no remaining degree for another collision, real or complex. Krawtchouk has γ=N−n+1≥1, so all N≥n are included.

## Quartic and quintic exact certificates

I independently reconstructed Q_n from its finite sum, recomputed its full discriminant in Y, compared it with each supplied D_n(a,p(p−1)), recomputed the index-one subresultant, and checked both its supplied factorization and the integer Bezout identity for its primitive coefficients. The checks pass in both degrees. The audit script and machine-readable result are `audit_meixner_certificates.py` and `audit_meixner_certificates.json` in this directory; the input artifacts were not modified.

The implication is valid: admissibility keeps the discriminant degree constant, so determinantal subresultants specialize correctly. Since the index-one subresultant is not the zero polynomial at any admissible shape, gcd(D,D′) has degree at most one. Thus D has at least d_n−2 simple roots. At most one is the critical u-value −1/4; every other simple root gives two simple p-discriminant zeros. The asserted lower counts six and fourteen are correct. Smoothness of the monic cover then makes each such zero a unique index-two ramification point, supplying a transposition.

## Power and arithmetic arguments also checked

The rational radical-twist obstruction uses the trace of a root in the smooth plane-curve field correctly. The finite-pole trace lemma, the radical-sum nonvanishing argument using a prime in (M/2,M], and the final degree/singularity argument have the required hypotheses. The degree-two exception is separately handled.

The central-extension descent for n=4, ℓ=2 genuinely uses the simple branch: its inertia lift fixes the radicals in both fixed blocks, giving equal fixed-block signs and hence commuting lifts of disjoint transpositions. The remaining Coxeter relations and point-stabilizer character argument are consistent.

Direct and transformed parameter powers have the stated disjointness at the endpoints. The character argument under a direct power is valid because double transitivity makes every ordered-pair radical character equal, and multiplication through a third index forces it to be trivial. The degree-two direct-power calculation uses independent valuations of t and z and is valid. The norm divisibility conditions give the table's J. The upper/lower group-order argument proves exactly the claimed constant field, and the zero-sum translations establish irreducibility.

## Minor exposition suggestions, not gaps

- In the minimum argument for H, one could explicitly say that strict pointwise monotonicity gives strict monotonicity of the minimum by evaluating at the minimizer for the larger q; local uniform endpoint divergence gives continuity.
- In the subresultant paragraph, emphasize that the specialized leading coefficient of D is nonzero, as already proved by the distinct infinity slopes. This makes specialization of fixed-degree determinantal subresultants immediate.
- Preserve the distinction between function-field probability parameters and arithmetic numerical specializations in the final summary; the manuscript already does this correctly.
