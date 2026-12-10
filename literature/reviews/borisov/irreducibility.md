# Proof check for irreducibility, Sections 1–7

[Overview and status of this AI-assisted review](../2026-12-10-borisov.md)

This review concerns the mathematical argument in *Irreducibility of Borisov’s abc-polynomials* dated 10 December 2026. I found no gap in the deductions in Sections 1–7. They prove the two unbounded ranges in the table in Section 1 and supply necessary conditions for the finite and interval arguments. The exclusions in Sections 8–10 require their own verification.

## Factor identities and archimedean estimates

In Theorem 2.2, the product of $bS_a(\alpha)=aS_b(\alpha)$ over the roots of $g$ gives the power $u^{a-b}=u^c$ when passing to resultants. The prime supports of the two resultants are disjoint by the evaluations at roots of unity. This gives the two endpoint norms, also when $b=1$ and $S_b=1$. Substituting $f'(\alpha)=ac S_b(\alpha)/(\alpha(\alpha-1))$ in the derivative product yields
$|\operatorname{Disc}(g)\operatorname{Res}(g,h)|uvg(1)=(abc)^d$,
including the case $d=1$. The small values $b=2,3,4$ in Theorem 2.7 are covered by the degree bound and the real-root count. The argument for a constant term of one follows by reversal.

For Lemma 4.2 the normalized squared Vandermonde determinant is precisely $|\operatorname{Disc}(g)|/(uv)^{d-1}$. Centering the logarithms preserves it. Applying the bound separately to both factors gives (4.4) for a single common resultant. In particular the estimate for the complement uses its actual degree $e=a-2-d$.

## Local estimates and their sharpness

In Lemma 3.1 the coefficients at indices $p^i$ for $1\le i\le r$ have valuation $r-i$. For $T=c$ the other terms of the convolution have valuation at least $r-i+1$. The slopes away from the center $1$ give packet sizes $p,(p-1)p,\ldots$ with one coincidence for $p=2$. At the center $1$ the initial point is $(2,r-v_p(2))$. In particular the first binary packet there is empty. Over the unramified field containing the centers, the valuation of a product of the selected differences from a fixed center is integral. This forces the stated indivisibility of each ordinary packet.

For a binary group of four, the derivative valuation at each root is $r$. Each later packet contributes exactly one, leaving $2$ per root for differences inside the group. Its discriminant valuation is therefore $8$. A split into two pairs gives translated monic quadratics over the unramified field, with both nonleading coefficients divisible by $2$ and constant coefficient of valuation one. Each quadratic discriminant has valuation at least $2$. The cross-resultant valuation is at most $(8-2-2)/2=2$. Thus the graph with two weights $2,2$ is a valid upper bound even in this case.

In Lemma 3.2, when $k>A_{r-1}$, the term $j=r-2$ alone cancels the possible deficit $t-A_{r-2}$. In Proposition 3.3 the paired threshold shifts can only lower the sum by concavity, and the first omitted term pays for the last positive shift when $q>\eta$. The uniform approximation in Proposition 3.4 has error at most $((r-1)+p/(p-1))p^{1-r}/(p+1)$. The alternating cuts attain the finite breakpoints, so sharpness holds for the abstract packet graph. No realizability assertion for polynomial factors is needed.

## Reciprocal coefficient differences

For Proposition 5.1 the coefficient of degree $k$ of the formal logarithm of the normalized quotient is $J_k/(uv)$ because all lower coefficients of the quotient after the constant term vanish. This explains both the sign and the factor $k$ in the moment identity. At $p\mid abc$ outside $uv$, all roots of $g$ are units. The multiplicities outside the residue $1$ are divisible by $p$, including the binary split. At $1$ the possible remaining power of $1-X$ cancels under normalized reversal. The quotient modulo $p$ is consequently in $\mathbb F_p[[X^p]]$, giving $p\mid kJ_k$.

A useful detail in Lemma 5.2 is that a first denominator survives multiplication by a series with integral coefficients and constant term one. At that index the product coefficient differs from the original by an integral sum. For the matched factors $A,C$, replacing one root in a product of $m-j$ roots gains $ct$ in valuation. Normalizing by the constant terms gives the lower bound $(c-j)t$. After reversal it is $(b-j)r/c$, still nonnegative at $j=b$. Integrality at this endpoint suffices. Over the unramified extension containing the unit radicals, the automorphisms of the Eisenstein extension permute each orbit by all $B$th roots of unity since $\gcd(B,R)=1$. Thus $C\in\mathbb Q_p[X^B]$ and $m/B=V/R$.

For Proposition 5.3 the two denominator conditions would force $bc\mid k v_p(c)v_q(b)$, impossible for $c>16$ since $k\le b$. If $k>d/2$, the identity $J_{d-k}=0$ gives $J_k=(u^2-v^2)P$ with $P$ integral. In the small-difference case $0<|P|<\min(u,v)$, and $u^2-v^2$ is coprime to $uv$. Both denominator types would occur. This verifies the additional half-degree bound in Proposition 5.3. The interval calculations only need the weaker bound $k\le\min(b,d)$.

## Numerical checks for Theorems 6.1 and 7.1

In `scripts/borisov_complete`, run `python3 abc_irr_constants.py` with assertions enabled. The independent check uses rational arithmetic throughout. For $1\le z\le2$ it puts $t=(z-1)/(z+1)$ and bounds the remainder after the first twenty terms of the logarithm series by $2t^{41}/(41(1-t^2))$. Powers of two and reciprocals reduce all other logarithm arguments to this range.

The two additive constants in the local upper bounds of Theorem 6.1 are less than $0.998446$ and $0.644264$, respectively. The crossing polynomial and its two endpoint values agree exactly. For (7.6), summing through $1000$ and applying the stated partial summation tail gives the following strict upper bounds.

| $x$ | Upper bound for $H(x)$ |
|---|---:|
| $1/2$ | 0.756194 |
| $0.008$ | 0.221942 |
| $0.0027$ | 0.129057 |

The first point of each affine comparison in Section 7 has a positive margin over the corresponding upper bound.

| Starting $z$ | Lower bound for the margin |
|---|---:|
| 8 | 0.0457 |
| 48 | 0.9577 |
| 3.5 | 0.5355 |
| 2.7 | 0.0176 |

In every row the derivative of the upper bound is $\log(4)/z$ and is already smaller than the affine slope. In the last small-$\beta$ argument the error in the lower bound relative to $M$ is below $0.013189$, and the excess allowed in $xB$ over $L$ is below $0.038269$. The gap $\log(u+1)-\Phi(\log u)$ exceeds $0.19855$ for $2\le u\le6$ and increases for real $u\ge6$ by $u\log u>(u+1)\log4$. These bounds leave room for the rounded constants used in (7.9) and the final contradiction.
