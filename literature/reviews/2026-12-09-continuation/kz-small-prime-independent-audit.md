# Independent hostile audit: Kaneko–Zagier small-prime resultant bound

Scope: Nguyen-Dang, *Arithmetic of Jacobi polynomials*, arXiv:2611.35364v1, §4.3, Proposition4.6 (printed pp.24–26), with the adjoining endpoint optimization in Proposition4.7 (pp.26–27). Parameters are α=λ/3, β=μ/2, λ,μ∈{−1,1}, c=α+β, δ=(μ+1)/2. No mathematical gap found. No new computations are needed for this audit; each delicate step below was rederived symbolically.

## Endpoint root balls and derivative recurrence

At2 use z=t and endpoint parameter b=α; at3 use z=1−t and b=β. The monic coefficient is

(-1)^(n−j) binom(n,j) (b+j+1)_(n−j)/(n+c+j+1)_(n−j).

Here b is p-adically integral and every denominator factor has valuation−1, since v_p(c)=−1. Thus its coefficient valuation is at least n−j, forcing every root to satisfy v_p(z)≥1. This conclusion is uniform in the four parameter pairs.

The m-th differentiated Jacobi equation has coefficients σ, τ+mσ′ and Λ+mτ′+binom(m,2)σ″. Its last coefficient is exactly (n−m)(n+m+c+1). After putting u_j=z^(j−1)P^(j)(z)/P′(z), it gives the displayed recurrenceu_(m+2)=−a_m u_(m+1)−b_m u_m. The b_m coefficient gains at least r−1, where r=v_p(z). The a_m coefficient is integral; it gains h=min(1,r−1) whenm is even at2, or whenm≡1−δ(mod3) at3.

Those are exactly the steps where floor((m+2)/2) or floor((m+2+δ)/3) increases relative to the previous index. The second recurrence term gains enough for every step. Thus

v_2(u_j)≥floor(j/2)h,
v_3(u_j)≥floor((j+δ)/3)h.

The initial valuesu_0=0,u_1=1 satisfy both assertions; no exceptional initial index is missing.

## Taylor comparison and excess distance

Legendre's formula converts the required factorial estimate to

(1−s_p(j))/(p−1)+h(s−1)/p≤0,
wherej=pq+s, 0≤s<p.

It holds for s=0,1 immediately, and for s≥2 froms_p(j)≥s andh≤1. Therefore every nonconstant term in the Taylor quotient has strictly positive valuation ifv_p((w−z)/z)>1/(p−1)−h/p. Such a quotient cannot vanish. For equal endpoint valuationsr this yields the claimed weaker bound

v_p(w−z)−r ≤1/p+(p/(p−1)−r)_+/p.

For different valuations the excess is zero. At3, replacing the sharper bound by this weaker expression is safe also on the interval3/2<r<2; it does not reverse an inequality.

## Exact coefficient deficits

At2 the monic coefficient valuation is

2(n−j)+s_2(j)−s_2(n)+v_2 binom(n+α,n−j).

The generalized binomial is2-integral because n+α∈Z_2. The residual heightΨ(j) is therefore at least−s_2(n), andΨ(n)=0.

For3, direct factorial calculation after the endpoint reflection gives

v_3(c_j)=n−j+v_3((2n+δ)!)-v_3((2j+δ)!)-v_3((n−j)!).

Indeed, the numerator product of2h+μ forj<h≤n is the quotient of(2n+δ)!/(2^n n!) and(2j+δ)!/(2^j j!), and the remaining factorials cancel. Legendre's formula now gives exactly

v_3(c_j)=3(n−j)/2 + [s_3(2j+δ)+s_3(n−j)−s_3(2n+δ)]/2.

Thus the residual height is at least−s_3(2n+δ)/2 and is zero atj=n. The source's factor1/2 is correct.

IfW is the lower convex hull after subtracting the baselineρ(n−j), its segment slope isρ−r for roots of valuationr on that segment. Hence the total positive deficit is∫(W′)_+=W(n)−minW, not its negative. Convexity andW(n)=0 give the bounds s_2(n) ands_3(2n+δ)/2, respectively. This justifies the Newton-polygon step with its stated sign and coefficient.

## Cross-factor sum and endpoint optimization

The integral primitive factors have unit leading coefficients at2 and3. Their cross-resultant valuation is therefore the sum of the cross-root differences. The minimum-valuation contribution is at most both eD_(p,A) andkD_(p,B). Summing the excess bound using each root ofB giveske/p plusk/p times its endpoint deficit, bounded by the deficit for all roots. This proves precisely

v_2R≤min(eD_(2,A),kD_(2,B))+ke/2+(k/2)s_2(n),
v_3R≤min(eD_(3,A),kD_(3,B))+ke/3+(k/6)s_3(2n+δ).

No bound onk is required here. For Proposition4.7, after assumingk≤n/2, write x=k/n, U=D_(2,A)log2/k andV=D_(3,A)log3/k. The exact identity for each prime is

min(eD_A,kD_B)logp/(kn)=min(U,T_p)−xU.

The Hölder estimate on roots in(0,1) givesa^(1/k)≥e^U+e^V. The two-variable function used in the source decreases below U=T_2 and increases above it, and similarly inV; the coefficient1−2x is nonnegative. The minimum at(T_2,T_3) is therefore correct. Combining it with the derivative product and the[0,1] Chebyshev–Hadamard bound reproduces the finite resultant inequality and both digit-sum error terms. Unknown distribution of endpoint valuations between the factors introduces no unestimated error.

**Verdict:** Proposition4.6 and the exact optimization in Proposition4.7 are valid as stated for all four Kaneko–Zagier parameter pairs and all positive degrees, with the factorization hypotheses shown in the source. This audit supports their use in the complete finite/infinite irreducibility proof; the AppendixB arithmetic and the separate Galois argument are independently handled elsewhere.
