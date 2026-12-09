# Independent hostile audit: complete Gauss–Radau arithmetic

Reviewed `hypergeometric/radau/radau-proposed-proof.md` and the complete HTML against Nguyen-Dang, *Arithmetic of Jacobi polynomials*, arXiv:2611.35364v1, Lemmas 2.2–2.7 and §5.6. The primary discriminant formula was also opened directly at https://dlmf.nist.gov/18.16.E19 (Jacobi formula, added in DLMF 1.2.0). No mathematical gap found in the all-degree proof. The checks below are independent derivations, not reliance on the source's eventual theorem.

## Local projective estimate

For the normalization J_n(T)=P_n^(0,1)(2T+1), the constant coefficient is one, so it is primitive at every prime. Its second-kind constant is exactly −1. The moment denominator (j+1)(j+2) has at most one p-divisible factor, including at p=2, and j≤2n−1 gives the sharper available bound floor(log_p(2n+1)); the draft's S=2n+2 is therefore safe.

For a nonintegral root z=1/b, the polynomial q(t)=J_n(t)/(1−bt) is integral coefficientwise by q_j=J_j+bq_(j−1). Orthogonality for t^jJ_n, j=0,…,n−1, gives I(q)=b^n I(t^nq). If Vhat(b)=b^(n−1)V_n(1/b), then Vhat(b)=−b^nI(q)=−b^(2n)I(t^nq). Reversing the root identity gives (1+b)Jhat_n′(b)Vhat(b)=b^(2n−1), up to the harmless constant sign. Hence v(Jhat_n′(b))≤L_p−v(b). This is exactly the projective row sum by Gauss multiplicativity. There is no missing factor of n or omitted infinity class.

## Exclusion of odd p>m+1

The endpoint exception p=n+1 is genuinely Eisenstein after translating J_n at T=−1: reduction is (T+1)^n, the constant after translation is ±p, and the leading coefficient is a unit. All other primes in the range have n+1<2p and p∤n+1. Writing n=εp+j yields j+1<p. Lucas's congruence is also independently obtained from the Christoffel identity (X+1)P_n^(0,1)(X)=P_n(X)+P_(n+1)(X) and the Legendre congruence P_(p+j)≡X^pP_j. Thus the draft's reduction is correct.

The reduced f_j has degree<p, so a multiple root of multiplicity 2,…,p−1 away from ±1 contradicts the lowest nonzero term in its differential equation. Its endpoints are units. The only possible multiple projective residue classes are consequently 0 and infinity. For p>m+1, constant and leading valuations are at most one. In odd degree, the extra numerator 2m+1 can contribute only at p=2m+1, where the central binomial has valuation zero. This is the potentially delicate case, and it is handled correctly.

For primitive rational factors, each factor's total positive root valuation and total negative root valuation are integers. A total of at most one therefore prevents either exceptional residue class from being shared by two factors. It would be incorrect to use individual root valuations as integers; the draft instead uses the integral factor sums, as required. All cross-factor distances vanish.

## Energy and binary cancellation

Direct differentiation gives E′=(-2+4X)f′² and minimum at X=1/2. On [0,1/2], the negative sign reverses the comparison correctly:

E′/E ≥ (-2+4X)/(1−X²).

Its integral is −log3−2log(3/4)=log(16/27). Combining this with the two exact central values gives sqrt(n(n+2))|f_n(0)|>sqrt(m) in both parities. For odd degree the needed numerical inequality is precisely (2m+1)²>4m(m+1). Hence the derivative bound 4sqrt(m)/(3sqrt3)>3sqrt(m)/4 is valid.

The derivative resultant formula has the correct power u^(e−d). The affine substitution contributes +de to v_2 of the shifted resultant, so after contents are removed,

v_2(R)≤e c_F+d c_G−de+dL_2.

Because f_n(1)=1, primitive normalization κ is a power of two and c_F+c_G=log_2κ. Thus the binary contents cancel exactly. Endpoint products give u>2^c_F; their use is legitimate because all roots are nonzero and lie strictly between −1 and 1. The Chebyshev–Hadamard scaling gives V_F≤d^d2^(−(d−1)(d−2)). After d≤m, the natural denominator constant is 32/3, so replacing it by 11 weakens the lower bound safely. The remaining −L_2 log2 cancels the identical term in the upper bound for the odd resultant.

The criterion n log2>Ψ_(m+1)(2n+2)+log(11sqrt m) and its integer form 4^n>121m Z_n² are correct.

## Infinite cutoff, finite logic, and groups

For m≥100, S≤4(m+1), so the hypotheses B≥9 and S≤5B of the prime-power grouping lemma hold. Dividing the error terms by m makes them decreasing. The rational comparisons at m=100 are strict and have the right direction: 708/25<200/7. Thus n≥200 has no asymptotic gap. The listed exceptional degrees below 200 number 55, leaving 143 exact-inequality cases. The full-factor certificate procedure proves irreducibility: degree preservation and squarefreeness ensure each rational factor degree is a subset sum at every prime. I did not duplicate the already independently replayed finite-field computations.

For a prime satisfying (2n+1)/3<p≤n−3, j=n−p has 2j+1<p. The residual small factor is separable, degree j, and nonzero at zero; the leading coefficient of f_n has valuation 2−1−1=0, and its constant coefficient has valuation one. The local degree-p factor is Eisenstein, giving inertia an element of order p, hence a single p-cycle because n<2p. The block-size argument is valid even for wild inertia. Jordan applies with at least three fixed points.

The discriminant valuation is exactly p: the four contributions are p−2n+2, p−1, p−2, and 2n+1−2p. There are no other multiples of p or p² in their base intervals. Hence the discriminant is nonsquare and the group is S_n. Nagura supplies the required prime for every n≥38; the upper endpoint comparison only requires n≥17, so it is safe here. The remaining explicit prime and Frobenius cases have the correct group-theoretic logic. A single quadratic factor with all others odd gives a transposition after an odd power; a 1+(n−1) factor pattern gives double transitivity once irreducibility is known.

**Recommendation:** mathematically suitable for publication as the unrefereed Atlas completion of the specific Radau parameter pair, with source attribution and exact finite certificates retained. No independent general-method novelty is implied. No correction to the proof was required by this audit.
