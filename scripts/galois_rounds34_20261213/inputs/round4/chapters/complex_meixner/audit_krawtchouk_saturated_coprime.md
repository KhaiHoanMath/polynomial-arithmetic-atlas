# Independent audit: saturated Krawtchouk appendix

Audited file: /tmp/atlas-round4/qfamilies/krawtchouk_saturated_coprime_appendix.tex, including the added all-degree nongrid corollary.

Verdict: PASS. No mathematical blocker was found.

## Initial group and normal closure

The saturated highest form is the displayed truncated exponential, with distinct nonzero roots. The norm identity is exact: the root product is (n!/A^n) p^(n-j)(p-1)^j, with no remaining (-1)^n. At p=0 and p=1, single shifted roots vanish to orders n-j and j. Their pure coordinate rotations, all conjugates, and gcd(j,n-j)=1 give every coordinate rotation for every m. Thus the initial group really is the full wreath product.

The fixed field of the total-rotation kernel is C(p)(Z), Z^m=U, of degree m because gcd(m,j,n-j)=1. The inertia groups used to generate H all fix Z, since U is a local unit. Their seed projections generate S_n because the seed is unramified at 0,1,infinity. Commutators with coordinate rotations give every e_i-e_j. Hence H equals the total-rotation kernel, not merely a subgroup of it. This correctly excludes a residual norm/sign coupling.

## Exact intersections

A degree-e subfield of the norm cover can lie in the direct power cover only if e divides j, because the power cover is unramified at p=1. Coprimality then identifies it with C(p)(p^(1/e)), and containment is equivalent to e dividing r. Thus J=gcd(m,j,r)=gcd(m,j,r(n-j)).

For the transformed cover, the identity U=(n!/A^n)c^(n-j)/(c-1)^n is correct. Unramifiedness at c=1 requires e dividing n, and coprimality identifies the subfield with C(c)(c^(1/e)). Containment is equivalent to e dividing r, so J=gcd(m,n,r)=gcd(m,n,r(n-j)). Necessity and sufficiency are both proved.

## Constants, action, and endpoints

The direct scalar n!(-1)^j D^(n-j)/A^n and transformed scalar n!D^(n-j)/A^n agree exactly with the stated R_0. All exponents in R_0 are integers. The product normalization gives the sole sum congruence. The known geometric degree attains the group upper bound, and adjoining the contained cyclotomic and radical constants attains the arithmetic upper bound. Therefore the exact constants and every permitted semilinear action follow. The augmentation rotations and seed transitivity prove irreducibility.

At j=0, the transformed extra D^n is a J-th power in the coefficient field because J divides n. At j=n, the alternate (-1)^n is the J-th power of (-1)^(n/J). The uniform endpoint table consequently gives the same constant field and character as the distinguished-shift theorem, with the stated new normalization.

## All-degree nongrid corollary and prime cutoff

The added nongrid result for every saturated N=n>=2 is valid. For n>=5, the main manuscript's no-ratio argument applies to the admissible shape a=-n. Odd n excludes the only possible diagonal radical at infinity. In even degree the necessary central shift is B=n/2, which is an integer in the excluded grid. The explicit small-degree certificates cover n=2,3,4. Every nongrid radical field is unramified at p=0, so both power covers are disjoint from it. Thus the full wreath group and exact cyclotomic constants hold in every saturated degree.

Primality makes every interior grid shift coprime to n. The endpoint table, coprime-grid theorem, and all-degree nongrid corollary therefore exhaust every complex shift at every saturated prime cutoff. The remaining exclusion for noncoprime interior shifts at composite saturated degree is accurately stated.
