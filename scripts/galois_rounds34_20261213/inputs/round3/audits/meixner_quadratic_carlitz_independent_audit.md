# Independent audit: quadratic Al-Salam–Carlitz at all bases

Audited source: `/tmp/atlas-round3/qfamilies/quadratic_carlitz_all_bases.tex`.

## Conclusion

No mathematical gap found. The complete geometric tables, exceptional shifts, parameter-power corrections, arithmetic actions, exact constants, and q=±1 boundaries are consistent with the local and field-intersection arguments.

## The B=1 cyclic intersection

At z=0 in the conic field C(z), a(z) has a simple zero, while the two shifted radicands have orders 2 and 0. Thus M_0/C(z) has inertia order r=d/gcd(d,2), and C(z,t)/C(z), t^s=a(z)/D, has degree s and total inertia s. Any common subfield has degree dividing gcd(s,r).

The product radical supplies a^(1/r). For even d=2r, (beta_1 beta_2)^r is a nonzero constant times a; for odd d, Bezout applied to 2 and d extracts a^(1/d). This realizes the unique cyclic common subfield of degree gcd(s,r), so the equality used in the manuscript is justified, not merely bounded. The resulting kernel degree is exactly d²/gcd(d,2s).

## Generic B=q and the cubic-root collision

At an unramified nonzero norm zero, local inertia gives a single-coordinate d-cycle and hence (1,0) in the abelianization C_d × C_2. At a seed branch with nonzero norm, the product radical is unramified; the inertia image is therefore (0,1), independently of labeling phases.

If the nonzero norm zero coincides with a seed branch, the stated identity forces q³=1 with q≠1. The norm still has a simple zero, so a generator of local inertia acts on beta_1 beta_2 by a primitive d-th root. Its abelianization image is (1,1), after selecting a generator; the other seed branch gives (0,1). These still generate the whole abelianization. Every common field with the parameter-power cover is cyclic and unramified away from 0 and infinity, so this excludes every nontrivial intersection.

## Remaining points

- For a generic shift, at least one of the two simple norm zeros is unramified in the quadratic seed because the two repeated spectral values are distinct when q≠−1. Its conjugate private places yield two independent radical coordinates.
- At each exceptional shift, the two zero places have order 2 and both infinity places give simple poles. The first radical has degree d; at the other private zero the second contributes d/gcd(d,2). The norm identity gives the matching upper bound.
- The seed remains quadratic after a=Dt^s because the pulled-back discriminant has 2s distinct nonzero zeros.
- The product constraints recover the stated radical constants. The geometric degree and semilinear permutation upper bound match, excluding any additional constants.
- At q=−1, the cyclic-root table and constants agree with the companion theorem. At q=1, the repeated single block, its gcd(d,s) factorization, and its exact affine arithmetic action are correct.

The manuscript's claims are function-field classifications; it does not overstate the groups of individual numerical specializations.
