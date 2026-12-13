# Independent audit of the third-kind power manuscript

Audited file: /tmp/atlas-round4/arithmetic/V_all_powers.tex.

The new fractional-trace and small-house arguments in Sections 2–3 pass this independent audit. I found no mathematical blocker. The argument uses the seed theorem and its prime-to-three local inertia calculation, which I checked for consistency with the recalled proof but did not rederive from the discriminant-bound literature in this audit.

## Fractional-trace identity

The recurrence at it gives E_j(it)=i^j a_j(t), with positive a_j, and the displayed identity for P_n(it) is exact. The sum of principal arctangents is the continuous argument of P_n(it)/i^n. The factor t-r_(n-1)+3i stays in the upper half-plane; both arguments tend to zero at infinity, so there is no unaccounted multiple of 2 pi.

The bound r_j<=1/t makes the upper argument strictly smaller than that of (t+i)(t+2i). The Mellin integral has the correct positive factor 2s cos(pi s/2)/pi and is absolutely convergent for 0<s<1. It therefore proves positivity and the upper bound 1+2^s.

The interval [r_2,r_3] is invariant under x -> 1/(t+x): r_2<r_3<r_1, and its left image is at least r_2. Thus every r_j for j>=2 is at least r_2, proving T_n(s)>=T_3(s) for n>=3.

For the cubic, the identities abc=3 and a+b=c(1+ab) are correct. The derivative of [log cosh(Vs)-log cosh(Us)]/s has the stated strictly positive numerator. Its value at s=1 is -log c. The resulting inequality is exactly a^s+b^s-c^s>3^s. This proves the full strict interval 3^s<T_n(s)<1+2^s<2*3^s.

## House and positive lattice point

At the sole root lambda>2, the recurrence gives lambda=3-E_(n-2)(lambda)/E_(n-1)(lambda). The positive ratio is at least 1/lambda, hence lambda<=(3+sqrt(5))/2<8/3. The other roots are in (-2,2). The principal 2 by 2 minor with diagonal 1,0 proves a negative root for n>=3.

The positive lattice construction is correct, including the boundary ell=5. In fact it always gives rk+t=ell exactly. For r<=(ell-1)/2, primality makes the remainder t positive, and convexity bounds k+t by (ell+2)/2; integrality and odd ell improve this to (ell+1)/2. Both k,t are strictly between zero and ell.

## Rational radical twists

The normalization to alpha=A w^ell with positive ell-power-free integer A is valid for odd ell. At primes different from three, alpha is a unit and the root-field ramification indices one or two are coprime to ell. Hence all those prime exponents of A vanish and A=3^r.

For r=0, w is integral. Its trace is an integer strictly between zero and three, while Frobenius gives Tr(w)=Tr(w^ell)=3 modulo ell. This excludes every odd prime ell, including ell=3. The trace congruence remains valid in ramified fields: the integral difference lies in ell times the ring of integers of a normal closure, whose intersection with the rational integers is ell Z.

For r=1, gamma=3w is integral. Every conjugate gamma_i satisfies gamma_i^ell=3^(ell-1) alpha_i, so gamma_i lies in every prime above three. The rational integer Tr(gamma) consequently belongs to a prime above three and is divisible by three. Thus Tr(w) is integral. This does not incorrectly require gamma itself to be divisible by three in the full ring of integers. The strict trace interval gives 1<Tr(w)<2, a contradiction.

For r>=2 and ell=3, gamma=3w has gamma^3=3alpha and house strictly below two. For ell>=5, the positive lattice point gives an element gamma=3^((rk+t)/ell)w^k in the root field, with gamma^ell=3^t alpha^k. Its integrality follows at all finite valuations. Its house is strictly below 3^((k+t)/ell)<=3^(3/5)<2; the last numerical comparison is equivalent to 27<32.

The element gamma is nonrational: a rational gamma would force a positive power of alpha to be rational, incompatible with one conjugate of absolute value greater than two and all others of absolute value less than two. Maximality of S_(n-1) in S_n implies that this nonrational element generates the root field. Kronecker applied to the integral polynomial formed from the quadratics X^2-gamma_i X+1 puts gamma in a real cyclotomic field. Every subfield of an abelian Galois extension is Galois, contradicting the non-Galois S_n root field for n>=4.

All cases of the new odd radical obstruction are therefore complete. Reflection is harmless because odd powers absorb the sign.

## Scope of this audit

Sections 2–3 were checked line by line. The later Kummer reconstruction was also read and is consistent with the obstruction: odd real-root descent, Hilbert 90, the mixed-sign square obstruction, diagonal relations, and the norm-character action all fit together. The separate cyclic-cubic certificate and the retained global seed-discriminant estimates remain the subjects of the other manuscripts and audits.
