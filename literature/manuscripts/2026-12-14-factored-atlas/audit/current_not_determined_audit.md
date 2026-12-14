# Audit of current “Not determined” catalogue records

Snapshot: 14 December 2026; repository commit `684a27f6a021f1de66c8d5445e5537216de23592`.

The catalogue has 839 scoped records. Exactly 28 have Galois status “Not determined”: 27 with proved irreducibility/factorization and one probability entry with partial irreducibility. Statuses were checked by replaying the 582 ordered source manifests and independently by running the actual HTML updater with only mathematical typesetting replaced by the identity. The two selections agree.

| Outcome | Count |
|---|---:|
| Irreducible in stated scope | 11 |
| Factorization criterion | 12 |
| Factored as specified | 4 |
| Probability or sampled field | 1 |

“Factored as specified” is a factorization conclusion, while “Factorization criterion” can include irreducible and reducible instances. Neither label by itself asserts that the full joint splitting field is unknown in every smaller subcase. The current Galois statements below retain all already completed subscopes.

## Complete factorization entries

### Big q-Laguerre at zero second shape

Stable ID: `big-q-laguerre-zero-shape-rational-factorization`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-big-q-laguerre-zero-shape-rational-factorization).

Basic hypergeometric polynomials Big q-Laguerre at zero second shape Fix \(q\in\mathbb C^\times\) not a root of unity. Consider \(P_n(G;a^m,0;q)\), \(n,m\ge1\), for fixed nonconstant rational \(G=U/V\) in lowest terms. Base field \(\mathbb C(a)\)

Irreducibility / factorization Proved Up to a coefficient-field unit, the cleared polynomial is \(\prod_{j=1}^n(U-q^ja^mV)\). If \(e\) is the gcd of all divisor orders of \(G\) on \(\mathbb P^1\), and \(d=\gcd(m,e)\), it has exactly \(nd\) distinct irreducible factors, each of degree \(\deg G/d\), all with multiplicity one.

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### Krawtchouk at fixed cutoff under both coordinate powers

Stable ID: `krawtchouk-fixed-cutoff-coordinate-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-krawtchouk-fixed-cutoff-coordinate-powers).

Orthogonal polynomials Krawtchouk at fixed cutoff under both coordinate powers \(K_n(AX^a+B;p^b,N)\), with fixed integers \(N\ge n\ge1\), fixed \(A\in\mathbb C^\times\), \(B\in\mathbb C\), and \(a,b\ge1\). Base field \(\mathbb C(p)\)

Irreducibility / factorization Proved Irreducible for every \(n\ge2\), and also for \(n=1\) when \(B\ne0\). At \(n=1,B=0\), a nonzero scalar multiple is \(Np^b-AX^a\), which is irreducible exactly when \(\gcd(a,b)=1\), and otherwise has exactly \(\gcd(a,b)\) irreducible binomial factors over \(\mathbb C\).

Galois group Not determined The full Galois group in this expanded scope is not determined by the present proof. Every asserted irreducible univariate factor has a transitive root action; earlier group formulas retain their original hypotheses.

### Meixner at every fixed shape under polynomial composition

Stable ID: `meixner-fixed-shape-polynomial-compositions`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-meixner-fixed-shape-polynomial-compositions).

Orthogonal polynomials Meixner at every fixed shape under polynomial composition \(Q_n(Y;p;a)=\sum_{k=0}^n\binom nkY^{\underline k}(a+k)_{n-k}p^{n-k}\), with fixed \(a\in\mathbb C\), \(n\ge1\), and fixed nonconstant \(G\in\mathbb C[X]\). Base field \(\mathbb C(p)\)

Irreducibility / factorization Proved If \((a)_n\ne0\), then \(Q_n(G;p;a)\) is irreducible of degree \(n\deg G\). If \(a=-j\), \(0\le j<n\), its exact factorization is \(\prod_{r=0}^{j}(G-r)\,Q_{n-j-1}(G-j-1;p;j+2)\); factor each parameter-free term over \(\mathbb C\), and omit the residual when its index is zero. Every positive-index residual is irreducible.

Galois group Not determined The full Galois group in this expanded scope is not determined by the present proof. Every asserted irreducible univariate factor has a transitive root action; earlier group formulas retain their original hypotheses.

### Meixner at every fixed shape under both coordinate powers

Stable ID: `meixner-fixed-shape-coordinate-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-meixner-fixed-shape-coordinate-powers).

Orthogonal polynomials Meixner at every fixed shape under both coordinate powers Let \(m_n(Y;\beta,c)\) be the monic Meixner polynomial. Consider \(m_n(AX^a+B;\beta,c^b)\), with fixed \(\beta,B\in\mathbb C\), \(A\ne0\), \(n,a,b\ge1\). Base field \(\mathbb C(c)\)

Irreducibility / factorization Proved If \((\beta)_n\ne0\), the polynomial is irreducible of degree \(na\). At \(\beta=-j\), \(0\le j<n\), the complete factorization is \(\prod_{r=0}^{j}(AX^a+B-r)\,m_{n-j-1}(AX^a+B-j-1;j+2,c^b)\). The last factor is irreducible when its index is positive; each grid factor is factored over \(\mathbb C\) with its usual multiplicity.

Galois group Not determined The full Galois group in this expanded scope is not determined by the present proof. Every asserted irreducible univariate factor has a transitive root action; earlier group formulas retain their original hypotheses.

## Factorization-criterion entries

### Affine q-Krawtchouk under rational composition and native parameter powers

Stable ID: `affine-q-krawtchouk-rational-compositions-and-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-affine-q-krawtchouk-rational-compositions-and-powers).

Basic hypergeometric polynomials Affine q-Krawtchouk under rational composition and native parameter powers Fix \(q\in\mathbb C^\times\) not a root of unity. Fix integers \(N\ge n\ge1\). Evaluate the standard polynomial at fixed nonconstant rational \(G\) and at \(p^m\), \(m\ge1\), clearing spectral denominators. Base field \(\mathbb C(p)\)

Irreducibility / factorization Proved Irreducible of degree \(n\deg G\) for every \(n\ge4\). Every smaller-degree exception is obtained from q-Meixner by \(q\mapsto q^{-1}\), \(B=q^{N+1}\), \(G\mapsto q^NG\), and native parameter \(A=-p^m\).

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### Al-Salam–Carlitz I and II at every defined complex base

Stable ID: `al-salam-carlitz-fixed-complex-base-polynomial-compositions`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-al-salam-carlitz-fixed-complex-base-polynomial-compositions).

Basic hypergeometric polynomials Al-Salam–Carlitz I and II at every defined complex base \(U_n(G;a,q)\) and \(V_n(G;a,q)=U_n(G;a,q^{-1})\), with independent \(a\) and nonconstant polynomial \(G\); type I is defined at every \(q\in\mathbb C\), type II at \(q\ne0\). Base field \(\mathbb C(a)\)

Irreducibility / factorization Proved Irreducible for every \(n\ge1\) if \(q\ne0\) and q is not a root of unity. If \(q\) has order \(\ell\), write \(n=m\ell+r\), \(0\le r<\ell\). For both types the exact factorization is the corresponding residual times \((G^\ell-a^\ell-1)^m\), with every nonconstant displayed factor irreducible. At \(q=0\), type I has \(U_1=G-a-1\), and for \(n\ge2\), \(U_n=G^{n-2}(G-1)(G-a)\). The moving factor \(G-a\) is irreducible; factor the other terms over \(\mathbb C\).

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### Al-Salam–Carlitz I and II under rational composition and parameter powers

Stable ID: `al-salam-carlitz-fixed-base-rational-compositions-and-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-al-salam-carlitz-fixed-base-rational-compositions-and-powers).

Basic hypergeometric polynomials Al-Salam–Carlitz I and II under rational composition and parameter powers Standard monic \(U_n^{(a^m)}(G;q)\) or \(V_n^{(a^m)}(G;q)=U_n^{(a^m)}(G;q^{-1})\), with fixed nonzero \(q\) not a root of unity, fixed nonconstant rational \(G\), and \(m\ge1\). Clear spectral denominators. Base field \(\mathbb C(a)\)

Irreducibility / factorization Proved Irreducible of degree \(n\deg G\) for every \(n\ge4\). In degree three, reducibility occurs precisely on the explicit exceptional base locus and when \(G\) factors through its degree-three rational parametrization; the residual square test gives two or three factors. Every cubic factor is stable under all parameter powers. In degree two, the displayed conic discriminant square test is complete and the factor count is unchanged by powers. Degree one is the binomial gcd criterion for the divisor orders of \(G-1\).

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### Alternative q-Charlier at every nonzero base

Stable ID: `alternative-q-charlier-fixed-complex-base-polynomial-compositions`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-alternative-q-charlier-fixed-complex-base-polynomial-compositions).

Basic hypergeometric polynomials Alternative q-Charlier at every nonzero base The canceled alternative q-Charlier polynomial \(K_n(G;a;q)\), with fixed \(q\ne0\), independent \(a\), and nonconstant polynomial \(G\in\mathbb C[X]\). Base field \(\mathbb C(a)\)

Irreducibility / factorization Proved Irreducible for every \(n\ge1\) if \(q\) is not a root of unity. If \(q\) has order \(\ell\), write \(n=m\ell+r\), \(0\le r<\ell\). The complete factorization is \((1-(1-(-a)^\ell)G^\ell)^mK_r(G;a;q)\), with every nonconstant factor irreducible. At a root of unity it is irreducible exactly when \(n\le\ell\).

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### Big q-Laguerre at nonzero fixed second shape

Stable ID: `big-q-laguerre-fixed-shape-rational-compositions-and-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-big-q-laguerre-fixed-shape-rational-compositions-and-powers).

Basic hypergeometric polynomials Big q-Laguerre at nonzero fixed second shape Fix \(q\in\mathbb C^\times\) not a root of unity. Fix \(b\ne0\) with \((bq;q)_n\ne0\); consider \(P_n(G;a^m,b;q)\), with independent \(a\), fixed nonconstant rational \(G\), and \(m\ge1\). Base field \(\mathbb C(a)\)

Irreducibility / factorization Proved Irreducible of degree \(n\deg G\) for every \(n\ge4\). For every smaller degree, the complete q-Meixner classification applies with \(q_{*}=q^{-1}\), \(B_{*}=b^{-1}\), \(G_{*}=G/(bq)\), and parameter \(-a^m\), including all cubic and quadratic exceptions.

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### Krawtchouk at fixed cutoff under rational composition and transformed parameter powers

Stable ID: `krawtchouk-fixed-cutoff-rational-compositions-and-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-krawtchouk-fixed-cutoff-rational-compositions-and-powers).

Orthogonal polynomials Krawtchouk at fixed cutoff under rational composition and transformed parameter powers Classical \(K_n(Y;\pi,N)\), with fixed integers \(N\ge n\ge1\), rational nonconstant \(G\in\mathbb C(X)\), and the coordinate \(c=\pi/(\pi-1)\). Apply \(c\mapsto c^m\), \(m\ge1\). Base field \(\mathbb C(c)=\mathbb C(\pi)\) before the stated power substitution

Irreducibility / factorization Proved For \(n\ge3\), every cleared composition is irreducible of degree \(n\deg G\). At \(n=2\), reducibility is equivalent to \(G(G-N)\) being a square and gives two factors for every \(m\). At \(n=1\), use the divisor-order gcd of \(G/(G-N)\).

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### Newton polynomials with fixed data under arbitrary polynomial composition

Stable ID: `newton-fixed-data-polynomial-compositions`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-newton-fixed-data-polynomial-compositions).

Algebra and arithmetic Newton polynomials with fixed data under arbitrary polynomial composition \(F(T,Y)=\sum_{j=0}^n\gamma_jN_j(Y)T^{n-j}\), \(N_j(Y)=\prod_{i<j}(Y-c_i)\), with fixed distinct complex nodes and fixed coefficients satisfying only \(\gamma_0\gamma_1\gamma_n\ne0\). Evaluate \(F(T^m,G(X))\), where \(m\ge1\) and \(G\in\mathbb C[X]\) is nonconstant. Base field \(\mathbb C(T)\)

Irreducibility / factorization Proved Irreducible of degree \(n\deg G\) for every \(n\ge3\). At \(n=2\), reducible exactly when \(\gamma_1^2=4\gamma_0\gamma_2\) and \(G-c_0\) is a square; there are exactly two irreducible factors of degree \(\deg G\), for every \(m\). At \(n=1\), let \(e\) be the gcd of the zero multiplicities of \(G-c_0\): there are exactly \(\gcd(m,e)\) irreducible factors, of equal degree \(\deg G/\gcd(m,e)\).

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### Meixner at fixed shape under rational composition and parameter powers

Stable ID: `meixner-fixed-shape-rational-compositions-and-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-meixner-fixed-shape-rational-compositions-and-powers).

Orthogonal polynomials Meixner at fixed shape under rational composition and parameter powers \(\mathcal M_{n,a}(Y,c)=(a)_nc^nM_n(Y;a,c)\), with fixed \(a\in\mathbb C\), \((a)_n\ne0\), fixed nonconstant rational \(G=U/V\), and \(c\mapsto c^m\), \(m\ge1\). Base field \(\mathbb C(c)\)

Irreducibility / factorization Proved For \(n\ge3\), \(V^n\mathcal M_{n,a}(G,c^m)\) is irreducible of degree \(n\deg G\). At \(n=2\), reducibility is equivalent to \(G(G+a)\in\mathbb C(X)^2\), and gives exactly two irreducible factors of degree \(\deg G\) for every \(m\). At \(n=1\), the factor count is \(\gcd(m,e)\), where \(e\) is the gcd of the divisor orders of \(G/(G+a)\).

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### q-Charlier under rational composition and parameter powers

Stable ID: `q-charlier-fixed-base-rational-compositions-and-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-q-charlier-fixed-base-rational-compositions-and-powers).

Basic hypergeometric polynomials q-Charlier under rational composition and parameter powers \(\mathcal C_{n,q}(Y,A)=A^nC_n(Y;A;q)\), with fixed nonzero \(q\) not a root of unity; evaluate \(V^n\mathcal C_{n,q}(U/V,A^m)\), with fixed nonconstant \(G=U/V\), \(m\ge1\). Base field \(\mathbb C(A)\)

Irreducibility / factorization Proved Irreducible of degree \(n\deg G\) for every \(n\ge4\). The degree-three exception is exactly \(P(q)=0\) together with factorization of \(G\) through the displayed rational spectral map; the residual square test gives two or three factors, all stable under every parameter power. The degree-two conic criterion is power-stable except at \(q=-1/3\), where the explicit classical Charlier quadratic rule applies. Degree one is the divisor-order gcd rule for \(G-1\).

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### q-Laguerre under rational composition and multiplicative shape powers

Stable ID: `q-laguerre-fixed-base-rational-compositions-and-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-q-laguerre-fixed-base-rational-compositions-and-powers).

Basic hypergeometric polynomials q-Laguerre under rational composition and multiplicative shape powers Fix \(q\in\mathbb C^\times\) not a root of unity. Use the independent multiplicative coordinate \(t=q^{-\alpha}\). The canceled normalization satisfies \(\mathcal L_{n,q}(Y,t)=\mathcal C_{n,q}(-Y,-t)\). Substitute fixed nonconstant rational \(G\) and \(t\mapsto t^m\), \(m\ge1\). Base field \(\mathbb C(t)\)

Irreducibility / factorization Proved Irreducible of degree \(n\deg G\) for every \(n\ge4\). The complete lower-degree classification is that of q-Charlier with spectral map \(-G\) and parameter \(-t^m\): the cubic locus is \(P(q)=0\), the exceptional quadratic base is \(q=-1/3\), and degree one is the binomial gcd rule.

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### q-Meixner at fixed shape under rational composition and parameter powers

Stable ID: `q-meixner-fixed-shape-rational-compositions-and-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-q-meixner-fixed-shape-rational-compositions-and-powers).

Basic hypergeometric polynomials q-Meixner at fixed shape under rational composition and parameter powers Fix \(q\in\mathbb C^\times\) not a root of unity. Fix \(B\in\mathbb C\) with \((Bq;q)_n\ne0\). For fixed nonconstant \(G=U/V\), consider \(V^n\mathcal M_{n,q,B}(G,A^m)\), where \(\mathcal M_{n,q,B}(Y,A)=A^nM_n(Y;B,A;q)\) and \(m\ge1\). Base field \(\mathbb C(A)\)

Irreducibility / factorization Proved Every \(n\ge4\) is irreducible of degree \(n\deg G\). In degree three, reducibility is equivalent to the displayed polynomial \(\Sigma(q,B)\) vanishing and \(G\) factoring through its explicit rational map; the residual discriminant gives two or three factors, each stable under all powers. At \(n=2\), the conic discriminant square test is complete; powers preserve the factor count unless \(B=(3q+1)/(q^2(1-q))\), where the full classical quadratic rule applies. Degree one uses the divisor-order gcd of \(G-1\).

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### Quantum q-Krawtchouk under rational composition and native parameter powers

Stable ID: `quantum-q-krawtchouk-rational-compositions-and-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-quantum-q-krawtchouk-rational-compositions-and-powers).

Basic hypergeometric polynomials Quantum q-Krawtchouk under rational composition and native parameter powers Fix \(q\in\mathbb C^\times\) not a root of unity. Fix integers \(N\ge n\ge1\). Evaluate the standard polynomial at fixed nonconstant rational \(G\) and at \(p^m\), \(m\ge1\), clearing spectral denominators. Base field \(\mathbb C(p)\)

Irreducibility / factorization Proved Irreducible of degree \(n\deg G\) for every \(n\ge4\). All smaller-degree exceptions and exact factor counts are precisely those of the q-Meixner theorem with \(B=q^{-N-1}\), \(A=-p^{-m}\).

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

## Other proved entries with undetermined broad scope

### Affine q-Krawtchouk at fixed base and cutoff under coordinate powers

Stable ID: `affine-q-krawtchouk-fixed-cutoff-coordinate-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-affine-q-krawtchouk-fixed-cutoff-coordinate-powers).

Basic hypergeometric polynomials Affine q-Krawtchouk at fixed base and cutoff under coordinate powers \(K_n^{\mathrm{aff}}(AX^r+B;DP^s,N;q)\), with fixed \(q\in\mathbb C^\times\) not a root of unity, \(A,D\ne0\), \(r,s\ge1\), fixed integers \(1\le n\le N\), and \(B\ne q^{-N}\). Base field \(\mathbb C(P)\)

Irreducibility / factorization Proved Irreducible of degree \(nr\) in \(X\) for every displayed choice, after removal of parameter-only scalars. Both coordinate-power exponents are arbitrary and independent.

Galois group Not determined The full Galois group in this expanded scope is not determined by the present proof. Every asserted irreducible univariate factor has a transitive root action; earlier group formulas retain their original hypotheses.

### Al-Salam–Carlitz I at fixed base under coordinate powers

Stable ID: `al-salam-carlitz-i-fixed-base-coordinate-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-al-salam-carlitz-i-fixed-base-coordinate-powers).

Basic hypergeometric polynomials Al-Salam–Carlitz I at fixed base under coordinate powers \(U_n^{(DC^s)}(AX^r+B;q)\), with fixed \(q\in\mathbb C^\times\) not a root of unity, \(A,D\ne0\), \(n,r,s\ge1\), the standard monic Al-Salam–Carlitz I normalization, and \(B\ne1\). Base field \(\mathbb C(C)\)

Irreducibility / factorization Proved Irreducible of degree \(nr\) in \(X\) for every displayed choice, after removal of parameter-only scalars. Both coordinate-power exponents are arbitrary and independent.

Galois group Not determined The full Galois group in this expanded scope is not determined by the present proof. Every asserted irreducible univariate factor has a transitive root action; earlier group formulas retain their original hypotheses.

### Al-Salam–Carlitz II at fixed base under coordinate powers

Stable ID: `al-salam-carlitz-ii-fixed-base-coordinate-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-al-salam-carlitz-ii-fixed-base-coordinate-powers).

Basic hypergeometric polynomials Al-Salam–Carlitz II at fixed base under coordinate powers \(V_n^{(DC^s)}(AX^r+B;q)\), with fixed \(q\in\mathbb C^\times\) not a root of unity, \(A,D\ne0\), \(n,r,s\ge1\), the standard monic Al-Salam–Carlitz II normalization, and \(B\ne1\). Base field \(\mathbb C(C)\)

Irreducibility / factorization Proved Irreducible of degree \(nr\) in \(X\) for every displayed choice, after removal of parameter-only scalars. Both coordinate-power exponents are arbitrary and independent.

Galois group Not determined The full Galois group in this expanded scope is not determined by the present proof. Every asserted irreducible univariate factor has a transitive root action; earlier group formulas retain their original hypotheses.

### Continuous dual Hahn in fifty-seven fixed-sum bands

Stable ID: `continuous-dual-hahn-fifty-seven-fixed-sums`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-continuous-dual-hahn-fifty-seven-fixed-sums).

Orthogonal polynomials Continuous dual Hahn in fifty-seven fixed-sum bands Fix \(a,c\in\mathbb Q\) with \(a+c\in2\mathcal A\) and \(|a-c|\le1\), and any nonconstant \(G\in\mathbb C[X]\). Consider \(S_n(G(X);a,b,c)\), with \(n\ge1\) and \(b\) independent. Base field \(\mathbb C(b)\)

Irreducibility / factorization Proved Irreducible of degree \(n\deg G\) for every stated pair, degree and polynomial substitution.

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### Krawtchouk at every fixed cutoff under polynomial composition

Stable ID: `krawtchouk-fixed-cutoff-polynomial-compositions`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-krawtchouk-fixed-cutoff-polynomial-compositions).

Orthogonal polynomials Krawtchouk at every fixed cutoff under polynomial composition \(Q_n(G(X);p;-N)\), equivalently a nonzero parameter multiple of \(K_n(G(X);p,N)\), with fixed integers \(1\le n\le N\) and fixed nonconstant \(G\in\mathbb C[X]\). Base field \(\mathbb C(p)\)

Irreducibility / factorization Proved Irreducible of degree \(n\deg G\) for every fixed cutoff \(N\) and every \(1\le n\le N\). This includes the endpoint \(n=N\).

Galois group Not determined The full Galois group in this expanded scope is not determined by the present proof. Every asserted irreducible univariate factor has a transitive root action; earlier group formulas retain their original hypotheses.

### Newton polynomials with fixed data under arbitrary rational composition

Stable ID: `newton-fixed-data-rational-compositions`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-newton-fixed-data-rational-compositions).

Algebra and arithmetic Newton polynomials with fixed data under arbitrary rational composition \(F(T,Y)=\sum_{j=0}^n\gamma_jN_j(Y)T^{n-j}\), \(N_j(Y)=\prod_{i<j}(Y-c_i)\), with fixed distinct complex nodes and fixed coefficients satisfying only \(\gamma_0\gamma_1\gamma_n\ne0\). Let \(G=U/V\in\mathbb C(X)\) be nonconstant in lowest terms, and \(m\ge1\). Base field \(\mathbb C(T)\)

Irreducibility / factorization Proved For every \(n\ge5\), the cleared polynomial \(V^nF(T^m,U/V)\) is irreducible of degree \(n\max(\deg U,\deg V)\). The same conclusion holds at \(n=4\) if \(\gamma_2\gamma_3=0\).

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

### Weighted divisor operator polynomials

Stable ID: `weighted-divisor-operator-polynomials`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-weighted-divisor-operator-polynomials).

Fekete, necklace and Fermat families Weighted divisor operator polynomials Let \(t\ge1\), let \(q_1,\ldots,q_t\ge2\) be pairwise coprime integers, and let \(|a_i|\ge2\) be pairwise coprime squarefree integers. Put \(q_I=\prod_{i\in I}q_i\), \(a_I=\prod_{i\in I}a_i\), \(M=\prod_iq_i\), and \(F(X)=\sum_{I\subseteq\{1,\ldots,t\}}(-1)^{t-|I|}a_I X^{q_I-1}\). Base field \(\mathbb Q\)

Irreducibility / factorization Proved For every permitted set of steps and signed weights, \(F(X^u)\) is irreducible over \(\mathbb Q\) for every integer \(u\ge1\). It has degree \(u(M-1)\), constant coefficient \((-1)^t\), and leading coefficient \(\prod_i a_i\). The steps may be composite and need not be squarefree.

Galois group Not determined A uniform Galois-group classification for these independent steps and weights is not established here. The theorem proves strong irreducibility; the signed-operator generic-level groups require their separate coefficient and squarefreeness hypotheses.

### Necklace, residuals at indices with separated prime factors

Stable ID: `necklace-residuals-at-indices-with-separated-prime-factors`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-necklace-residuals-at-indices-with-separated-prime-factors).

Fekete, necklace and Fermat families Necklace, residuals at indices with separated prime factors Squarefree \(m\ge2\) \(k=\omega(m)\) \(p>16(k+1)m\) Base field \(\mathbb Q\)

Irreducibility / factorization Proved The core \(R_{mp}(X^s)\) \(s\)

Galois group Not determined No general splitting-group formula is established by this criterion.

### q-Meixner at fixed base and shape under coordinate powers

Stable ID: `q-meixner-fixed-shape-coordinate-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-q-meixner-fixed-shape-coordinate-powers).

Basic hypergeometric polynomials q-Meixner at fixed base and shape under coordinate powers \(M_n(AX^r+B;b,DC^s;q)\), with fixed \(q\in\mathbb C^\times\) not a root of unity, \(A,D\ne0\), \(n,r,s\ge1\), fixed \(b\in\mathbb C\) with \(bq^j\ne1\) for \(1\le j\le n\), and \(B\ne1\). Base field \(\mathbb C(C)\)

Irreducibility / factorization Proved Irreducible of degree \(nr\) in \(X\) for every displayed choice, after removal of parameter-only scalars. Both coordinate-power exponents are arbitrary and independent.

Galois group Not determined The full Galois group in this expanded scope is not determined by the present proof. Every asserted irreducible univariate factor has a transitive root action; earlier group formulas retain their original hypotheses.

### Quantum q-Krawtchouk at fixed base and cutoff under coordinate powers

Stable ID: `quantum-q-krawtchouk-fixed-cutoff-coordinate-powers`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-quantum-q-krawtchouk-fixed-cutoff-coordinate-powers).

Basic hypergeometric polynomials Quantum q-Krawtchouk at fixed base and cutoff under coordinate powers \(K_n^{\mathrm{qtm}}(AX^r+B;DP^s,N;q)\), with fixed \(q\in\mathbb C^\times\) not a root of unity, \(A,D\ne0\), \(r,s\ge1\), fixed integers \(1\le n\le N\), and \(B\ne1\). Base field \(\mathbb C(P)\)

Irreducibility / factorization Proved Irreducible of degree \(nr\) in \(X\) for every displayed choice, after removal of parameter-only scalars. Both coordinate-power exponents are arbitrary and independent.

Galois group Not determined The full Galois group in this expanded scope is not determined by the present proof. Every asserted irreducible univariate factor has a transitive root action; earlier group formulas retain their original hypotheses.

### Wilson in fifty-seven fixed-sum bands

Stable ID: `wilson-fifty-seven-fixed-sums`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-wilson-fifty-seven-fixed-sums).

Orthogonal polynomials Wilson in fifty-seven fixed-sum bands Fix \(a,c\in\mathbb Q\) with \(a+c\in2\mathcal A\) and \(|a-c|\le1\), and any nonconstant \(G\in\mathbb C[X]\). Consider \(W_n(G(X);a,b,c,d)\), with \(n\ge1\) and \(b,d\) independent. Base field \(\mathbb C(b,d)\)

Irreducibility / factorization Proved Irreducible of degree \(n\deg G\) for every stated pair, degree and polynomial substitution.

Galois group Not determined The full group on the composed roots is not determined here. Each asserted irreducible factor has a transitive root action; generic base-polynomial group formulas keep their original fields and hypotheses.

## Excluded probability entry

### Random multiplicative Rademacher polynomials

Stable ID: `random-multiplicative-rademacher-polynomials`. [Catalogue record](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-random-multiplicative-rademacher-polynomials).

Random ensembles and matrices Random multiplicative Rademacher polynomials \(P_d(X)=\sum_{j=1}^df(j)X^j\) \(f\) Base field \(\mathbb Q\)

Irreducibility / factorization Partial Under Dedekind RH, \(P_d/X\) \(\ge1-O_\varepsilon(d^{-1/2+\varepsilon})\)

Galois group Not determined Transitivity follows on the irreducible event. A general asymptotic group determination was not identified in this review.
