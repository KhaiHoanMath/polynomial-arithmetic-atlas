# Independent verification: the full multiplicative Rademacher model

14 December 2026. This proves the whole probabilistic scope of the original catalogue row, subject only to the explicitly cited uniform zero-free theorem as an external preprint result. It does not classify every individual sign realization, which is not the asymptotic assertion in that row.

## External inputs checked

1. Varjú–Xu, *A random polynomial with multiplicative coefficients is almost surely irreducible*, arXiv:2511.04240v2, 13 August 2026, Proposition 4.1, p.13: <https://arxiv.org/pdf/2511.04240>. For either coefficient model, writing R=P_{d+1}/X, every fixed epsilon_0 in (0,1/10) and positive integer ell admit, for all sufficiently large d and odd primes q>d satisfying ell >= epsilon_0^{-1} log(q)/log(d),

       |E r_R(q)-1| < d^(-1/2+epsilon_0),
       E b_R(q) < d^(-1/2+epsilon_0).

   Here r counts distinct roots and b counts roots of multiplicity at least two. These finite-field conclusions are unconditional; the Dedekind-RH assumption in the paper's main theorem enters later at prime averaging.

2. Hu–Tang, *Unconditional irreducibility of characteristic polynomials of symmetric Rademacher matrices*, Hexagon 2611.00927v1, Lemma 3.2, pp.5–6: <https://hexagonmath.org/pdf/2611.00927v1>. If the Dedekind zeta function of K has no nontrivial zero with real part above 1-delta, then

       sum_q W_x(q) P_K(q)
          = 1 + O_delta((log D_K+[K:Q])x^(-delta/2)
                       +[K:Q]x^(-1/2)log x),

   with a constant independent of K, where P_K(q) counts norm-q prime ideals,

       W_x(q) = x^(-1) log(q) w(q/x),
       w(u) = 48(u-1/2)(1-u) 1_[1/2,1](u).

   The weight is nonnegative, at most 3 before normalization, and has integral one. Its prime support is [x/2,x].

3. Cureton–Thorner, Hexagon 2610.00200v2, Theorem 1.1: delta=1/32 is available for all number fields. Use the official version with the separate Lemma 8.1 repair reviewed in `ct-lemma8-review.md`. The new proof below does not claim to prove that external theorem or rebuild its formalization.

## The assertion

Choose independent fair signs f(p) for primes p and f(1)=1. Extend either completely multiplicatively, or multiplicatively on squarefree integers and set f(j)=0 otherwise. Put

    P_N(X)=sum_{j=1}^N f(j)X^j,   R_N=P_N/X.

For every epsilon>0 there is C_epsilon such that both full models satisfy

    P(R_N reducible over Q) <= C_epsilon N^(-1/2+epsilon)

for all N>=2.

## Deterministic prime averaging, including repeated factors

Let F be a monic nonconstant integer polynomial of degree at most d and root radius at most 2. Write F=product_i g_i^{e_i}, with distinct monic irreducible g_i, and let h=product_i g_i. Put k(F)=number of i and Delta=|disc(h)|. The root-distance formula gives

    log Delta <= d(d-1)log 4.

For K_i=Q(alpha_i), alpha_i a root of g_i, the order-index identity and discriminant-of-product identity give

    sum_i [K_i:Q] <= d,
    sum_i log |disc K_i| <= log Delta.

For q not dividing Delta, the total number of distinct roots of F mod q equals sum_i P_Ki(q). For every q both counts lie between 0 and d. Since 0<=w<=3, exceptional primes contribute at most

    (3d/x) sum_{q|Delta} log q <= 3d log Delta/x.

The uniform prime-ideal estimate therefore yields

    Z_F(x):=sum_q W_x(q)r_F(q)
      = k(F)+O(d² x^(-1/64)+d x^(-1/2)log x+d³/x).       (1)

Crucially, Delta is the discriminant of the squarefree part h, so the argument remains valid when F has repeated irreducible factors.

If F has a repeated rational irreducible factor, let g be the product of all distinct factors that occur with exponent at least two. It is monic, nonconstant, degree at most d, and g² divides F over Z. Consequently r_g(q)<=b_F(q) at every prime, including bad primes and those dividing multiplicities. Applying (1) to g gives

    sum_q W_x(q)b_F(q) >= 1-O(d² x^(-1/64)
                              +d x^(-1/2)log x+d³/x).    (2)

This is slightly stronger than restricting attention to proper powers: it controls every repeated-factor realization.

## Choice of scale and conclusion

Take d=N-1, 0<epsilon_0<min(epsilon,1/10), x=d^256, and any fixed integer ell>=256/epsilon_0. For all sufficiently large d every prime in the weight support satisfies the exact hypotheses of Varjú–Xu Proposition 4.1. The uniform error in (1) and (2) is O(d^-2).

R_N has constant coefficient 1 and its nonzero leading coefficient is a sign, even in the squarefree-supported model where its actual degree may be below d. Multiply by that sign to make it monic. Its degree is at most d, it is nonconstant because f(2) is nonzero, and the usual Cauchy bound gives root radius at most 2. This random scalar normalization changes neither roots nor factorization.

For T(x)=sum_q W_x(q), the same prime-ideal estimate for K=Q gives T(x)=1+O(d^-4). Positivity of the weights and the local root estimate imply

    E k(R_N)-1
      <= E Z_RN(x)-1+O(d^-2)
      <= O(d^(-1/2+epsilon_0)).

Since k>=1 is integer, this bounds P(k>=2). On the repeated-factor event, (2) bounds the nonnegative weighted double-root count below by 1/2 for sufficiently large d. Its expectation is at most T(x)d^(-1/2+epsilon_0), so that event has probability O(d^(-1/2+epsilon_0)) too. Every reducible nonconstant polynomial either has at least two distinct factors or has a repeated factor. Adding the two bounds proves the theorem. Enlarge the constant to cover finitely many small N.

## Review verdict

The proof in `research-factorization/root_transfer.md`, sections 1–4, is correct for this application. All quantifiers of the original multiplicative row are retained: both models, every epsilon, and the all-degree asymptotic. The original RH prime range is replaced by the permissible fixed power 256, using the freely chosen ell in the unconditional local proposition. No conclusion about an exact Galois group is obtained. The only material provenance qualification is the explicitly external 2026 zero-free theorem and its separately posted local repair.
