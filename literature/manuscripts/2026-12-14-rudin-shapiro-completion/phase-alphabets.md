# Prime-power phase alphabets {#prime-power-phase-alphabets}

The support argument extends to a prime-power alphabet over its cyclotomic field. The length and alphabet use the same prime, but their exponents are independent. The resulting theorem concerns every non-Hermitian-reciprocal irreducible factor; it does not assert that every polynomial in the alphabet is irreducible.

## A weight theorem in prime characteristic {#prime-characteristic-weight}

For a polynomial with nonzero constant term, continue to write \(g^*(X)=X^{\deg g}g(X^{-1})\). Weight means the number of nonzero coefficients.

**Lemma W1.** Let \(E\) be any field of characteristic \(p>0\), let \(N=p^k\), \(D=N-1\), and let \(r\ge1\). Suppose
\[
g\in E[X],\qquad \deg g=rD,\qquad g(0)\ne0,\qquad
gg^*=(X^r-1)^{2D},\qquad \operatorname{wt}(g)\le N.
\tag{W1}
\]
Then
\[
g=c\sum_{j=0}^{D}X^{rj}=c(X^r-1)^D,
\qquad c^2=1.
\tag{W2}
\]

**Proof.** If \(N=1\), the assertion is immediate. Otherwise write \(r=qm\), where \(q=p^a\) and \(p\nmid m\). Reversal preserves the multiplicity of the root \(1\); (W1) therefore gives that multiplicity as exactly \(qD\) in \(g\). Since \(qN\) is a power of \(p\), the nonzero remainder \(R\) of \(g\) modulo \(X^{qN}-1=(X-1)^{qN}\) has the form
\[
R=(X-1)^{qD}B
 =\left(\sum_{j=0}^{D}X^{qj}\right)B,
\qquad 0\ne B\in E[X],\quad \deg B<q.
\tag{W3}
\]
The identity for the geometric sum follows from
\((X-1)^{N-1}=(X^N-1)/(X-1)\) in characteristic \(p\).
The translates of \(B\) in (W3) have disjoint supports, so
\[
N\operatorname{wt}(B)=\operatorname{wt}(R)
\le\operatorname{wt}(g)\le N.
\]
It follows that \(B=cX^b\), with \(0\le b<q\), and that both weights equal \(N\). Equality of the weights before and after reduction means there was exactly one original term in every occupied residue class modulo \(qN\). As the constant term of \(g\) is nonzero, this gives \(b=0\). Thus every exponent of \(g\) is divisible by \(q\), and
\[
g(X)=w(X^q),\qquad
ww^*=(X^m-1)^{2D}.
\tag{W4}
\]
The \(N\) exponents in the support of \(w\) occupy each residue class modulo \(N\) exactly once.

Every nonzero root of \(w\) has multiplicity at most \(D\). Indeed, label its support exponents \(n_j\) so that \(n_j\equiv j\pmod N\), and its nonzero coefficients \(a_j\). A root \(z\ne0\) of multiplicity at least \(N\) would satisfy
\[
\sum_{j=0}^{N-1}\binom{n_j}{i}a_jz^{n_j-i}=0
\qquad (0\le i<N).
\tag{W5}
\]
These are the first \(N\) Hasse derivative equations. The coefficient of \(T^i\), for \(i<N\), in \((1+T)^{n_j}\) depends only on \(n_j\bmod N\), since \((1+T)^N=1+T^N\). Hence \(\binom{n_j}{i}=\binom ji\) in \(E\). Multiplying row \(i\) of (W5) by \(z^i\) gives the invertible upper triangular Pascal matrix applied to the nonzero vector \((a_jz^{n_j})_j\), a contradiction.

Since \(X^m-1\) is separable, (W4) says that the multiplicities at each pair \(z,z^{-1}\) add to \(2D\). Each is at most \(D\), so both equal \(D\). All roots are among these roots of unity, by (W4). Consequently \(w=c(X^m-1)^D\). Its reciprocal equals itself up to the same scalar: for odd \(p\), \(D\) is even; for \(p=2\), signs coincide. Comparison in (W4) gives \(c^2=1\), proving (W2). \(\square\)

The Hasse derivative interpretation of repeated-root multiplicities is classical; see [CMSS91, Section II]. Here the precise support conclusion also uses the reciprocal-product identity and the equality case of the weight bound. Mere divisibility by a power of \(X^r-1\) is insufficient.

## Integral Hermitian autocorrelation descent {#cyclotomic-phase-descent}

Let \(s\ge1\), put \(K=\mathbb Q(\zeta_{p^s})\), and write \(\mathcal O_K=\mathbb Z[\zeta_{p^s}]\). For a polynomial with nonzero endpoints define
\[
H^\dagger(X)=X^{\deg H}\overline{H(X^{-1})},
\]
where the bar denotes complex conjugation. Let \(\mu_{p^s}\) be the group of \(p^s\)-th roots of unity in \(K\).

**Theorem W2 (descent over a cyclotomic field).** Let \(N=p^k\), with \(k\ge0\), and
\[
F(X)=\sum_{j=0}^{N-1}\epsilon_jX^j,
\qquad \epsilon_j\in\mu_{p^s}.
\]
For every \(r\ge1\), each \(G\in\mathcal O_K[X]\) satisfying
\[
GG^\dagger=F(X^r)F^\dagger(X^r)
\tag{W6}
\]
has the form \(G(X)=H(X^r)\), where
\(HH^\dagger=FF^\dagger\). Every coefficient of \(H\) is a root of unity. Thus substitution induces a bijection of the integral Hermitian autocorrelation mates at the two lengths.

**Proof.** The constant coefficient of (W6) is a root of unity. The constant and leading coefficients of \(G\) are therefore units in \(\mathcal O_K\); in particular \(\deg G=r(N-1)\). Its central coefficient gives
\[
\sum_i g_i\overline{g_i}=N.
\tag{W7}
\]
For any nonzero \(a\in\mathcal O_K\), put \(d=[K:\mathbb Q]\). Every embedding of this abelian extension commutes with complex conjugation. The arithmetic-geometric mean inequality gives
\[
\frac{1}{d}\operatorname{Tr}_{K/\mathbb Q}(a\bar a)
 =\frac{1}{d}\sum_{\sigma:K\hookrightarrow\mathbb C}|\sigma(a)|^2
 \ge |N_{K/\mathbb Q}(a)|^{2/d}\ge1.
\tag{W8}
\]
Taking the trace of (W7) proves that \(G\) has at most \(N\) nonzero coefficients.

The prime ideal \(\mathfrak p=(1-\zeta_{p^s})\) has residue field \(\mathbb F_p\). All coefficients of \(F\) reduce to one. Conjugation induces the identity on this residue field. Since the endpoints of \(G\) are units, reduction preserves both degree and nonzero constant term. Its reduction \(g\) therefore satisfies (W1). Lemma W1 shows that it has exactly the \(N\) nonzero coefficients at positions \(0,r,\ldots,r(N-1)\). These already exhaust the bound on the number of nonzero coefficients of \(G\). Thus \(G=H(X^r)\); injectivity of substitution proves the required identity for \(H\).

There are exactly \(N\) terms in (W7), so equality holds in (W8) for each coefficient. Every conjugate of each coefficient has modulus one. Such an algebraic integer is a root of unity: the monic polynomials whose roots are the conjugates of its successive powers have integral coefficients, bounded degree, and bounded coefficients. Only finitely many such polynomials exist, so the powers belong to a finite set of roots and two powers coincide. This also supplies a direct proof of the needed form of Kronecker's theorem.

Conversely, a mate \(H\) gives the mate \(H(X^r)\), and substitution is injective. This proves the bijection. \(\square\)

For odd \(p\), the roots of unity in \(K\) are \(\mu_{2p^s}\). The common reduction \(c\), with \(c^2=1\), implies that all coefficients of a mate lie in the same coset \(\mu_{p^s}\) or \(-\mu_{p^s}\). For \(p=2\), all roots of unity in \(K\) already lie in \(\mu_{2^s}\). In particular the theorem applies to the Gaussian alphabet \(\{1,-1,i,-i\}\), at every power-of-two length. The prime-power cyclotomic ring and residue-field facts used here are standard; see [M20, the cyclotomic extensions chapter].

## Strong factors over the coefficient field {#cyclotomic-phase-strong-factors}

An irreducible \(A\in K[X]\) is **Hermitian reciprocal** if \(A^\dagger\) is a nonzero scalar multiple of \(A\).

**Theorem W3.** For every \(F\) in Theorem W2, each non-Hermitian-reciprocal irreducible factor \(A\) of \(F\) has \(A(X^r)\) irreducible over \(K\) for every integer \(r\ge1\). If an irreducible factor \(C\) of \(F\) is Hermitian reciprocal, then every irreducible factor of \(C(X^r)\) is Hermitian reciprocal, for every \(r\ge1\).

**Proof.** Normalize \(F\) to be monic by multiplying by a root of unity, and take \(A\) monic. All monic factors belong to \(\mathcal O_K[X]\): their coefficients are integral over \(\mathcal O_K\) and lie in \(K\), and \(\mathcal O_K\) is integrally closed. Their constant terms are units, since their product is the unit constant term of \(F\).

Suppose \(A(X^r)=UV\) is a proper factorization with \(U,V\) monic. These factors, and \(F(X^r)/V\), are integral. Reversing \(V\) gives
\[
G=\frac{F(X^r)}{V}\,V^\dagger,
\qquad GG^\dagger=F(X^r)F^\dagger(X^r).
\]
By Theorem W2, \(G=H(X^r)\), so
\[
\frac{V^\dagger}{V}=\frac{H(X^r)}{F(X^r)}\in K(X^r).
\tag{W9}
\]
As \(A\) is irreducible and not Hermitian reciprocal, \(A\) and \(A^\dagger\) are coprime. A Bézout identity remains an identity after substitution. Since \(V\mid A(X^r)\) and \(V^\dagger\mid A^\dagger(X^r)\), the fraction on the left of (W9) is reduced.

Write \(H(T)/F(T)=b(T)/c(T)\) in lowest terms. The same Bézout argument shows that \(b(X^r)\) and \(c(X^r)\) remain coprime. Uniqueness of a reduced fraction in \(K(X)\) forces \(V\) to be a scalar multiple of \(c(X^r)\). The divisibility \(c(X^r)\mid A(X^r)\) descends to \(c\mid A\): divide \(A\) by \(c\) in \(K[T]\) and substitute; a nonzero remainder would still have degree less than \(c(X^r)\). But the proper factor \(V\) gives \(0<\deg c<\deg A\), contradicting irreducibility.

For the second assertion, suppose a monic non-Hermitian-reciprocal irreducible factor \(V\) divides \(C(X^r)\). Then \(V\) and \(V^\dagger\) are coprime. The same reversal and reduced-denominator argument gives \(V=u\,c(X^r)\), with \(u\in K^\times\) and \(c\mid C\). Irreducibility of \(C\) forces \(c\) to be proportional to \(C\), so \(V\) is proportional to \(C(X^r)\), which is Hermitian reciprocal. This contradiction proves the second assertion. \(\square\)

No unique factorization property of \(\mathcal O_K\) is assumed. Factorization and reduced fractions are used only in the polynomial ring over the field \(K\). These statements give a general preservation theorem; the base factorization of an arbitrary polynomial in the indicated alphabet remains a separate problem.

## Irreducibility over all totally real fields {#totally-real-strong-factors}

Let \(\mathbb Q^{\mathrm{tr}}\) denote the field of all totally real algebraic numbers inside a fixed algebraic closure of \(\mathbb Q\) in \(\mathbb C\). It consists of algebraic numbers all of whose rational conjugates are real. It is smaller than the field of all real algebraic numbers.

**Theorem W4.** Let \(f\in\mathbb Z[X]\) be a Littlewood polynomial of length \(2^k\). If \(A\in\mathbb Q[X]\) is a nonreciprocal irreducible factor of \(f\), then
\[
A(X^r)\text{ is irreducible over }\mathbb Q^{\mathrm{tr}}
\qquad\text{for every integer }r\ge1.
\tag{W10}
\]
Equivalently, it is irreducible over every totally real number field. In particular, its root field is linearly disjoint from every totally real number field over \(\mathbb Q\).

**Proof.** Fix a totally real number field \(L\) and use ordinary reversal. First we prove a stronger assertion about coefficients: every \(G\in\mathcal O_L[X]\) satisfying
\[
GG^*=f(X^r)f^*(X^r)
\tag{W11}
\]
is \(H(X^r)\) for a Littlewood polynomial \(H\in\mathbb Z[X]\).

The endpoints of \(G\) are units, and the central coefficient gives \(\sum_i g_i^2=2^k\). If \(d=[L:\mathbb Q]\), every nonzero \(a\in\mathcal O_L\) satisfies
\[
\frac{1}{d}\operatorname{Tr}_{L/\mathbb Q}(a^2)
=\frac{1}{d}\sum_{\sigma:L\hookrightarrow\mathbb R}\sigma(a)^2
\ge |N_{L/\mathbb Q}(a)|^{2/d}\ge1.
\tag{W12}
\]
Therefore \(G\) has at most \(2^k\) nonzero coefficients. Reduce at any prime of \(L\) above two. Its residue field may be larger than \(\mathbb F_2\), but Lemma W1 applies over every field of characteristic two. It forces precisely the support \(0,r,\ldots,r(2^k-1)\). All inequalities in (W12) must consequently be equalities for the surviving coefficients. Every real conjugate of each coefficient is then \(1\) or \(-1\); applying the identity embedding shows that the coefficient itself is \(1\) or \(-1\). Thus \(G=H(X^r)\) with \(H\in\mathbb Z[X]\), as asserted.

Normalize \(f\) and \(A\) to be monic, and suppose that a proper nonconstant monic factor \(V\in L[X]\) divides \(A(X^r)\). It is integral, and reversing it inside \(f(X^r)\) gives the mate
\[
G=\frac{f(X^r)}{V}V^*=H(X^r),\qquad H\in\mathbb Z[X].
\]
The rational polynomials \(A,A^*\) are coprime. Their Bézout identity persists after both scalar extension and substitution, so \(V,V^*\) are coprime in \(L[X]\). Write \(H(T)/f(T)=b(T)/c(T)\) in lowest terms over \(\mathbb Q\). The substituted fraction remains reduced even over \(L\). Comparing it with \(V^*/V\), uniqueness of reduced denominators gives
\[
V=u\,c(X^r),\qquad u\in L^\times,
\qquad c\in\mathbb Q[X].
\]
Polynomial division descends \(c(X^r)\mid A(X^r)\) to \(c\mid A\). Since \(V\) is proper and nonconstant, \(0<\deg c<\deg A\), contradicting the original irreducibility over \(\mathbb Q\). This proves irreducibility over every \(L\).

A factorization over \(\mathbb Q^{\mathrm{tr}}\) uses finitely many coefficients, which lie in one finite totally real field. Such a factorization is therefore impossible too. Finally, the unchanged degree of the minimal polynomial after any finite totally real scalar extension is precisely linear disjointness of its root field and that extension. This conclusion concerns the root field; it does not assert linear disjointness of the entire splitting field. \(\square\)

**Corollary W5 (complete Rudin–Shapiro factorization over the totally real field).** For every \(k\ge2\) and \(r\ge1\), both \(F_k(X^r)\) and \(G_k(X^r)\) are irreducible over \(\mathbb Q^{\mathrm{tr}}\). For even \(k\), these are the whole polynomials. For odd \(k\), their remaining factors over this field are exactly the linear and quadratic factors in
\[
\begin{aligned}
X^r+1
&=(X+1)^{\epsilon_r}
\prod_{j=0}^{\lfloor r/2\rfloor-1}
 \left(X^2-2\cos\frac{(2j+1)\pi}{r}\,X+1\right),\\
X^r-1
&=(X-1)(X+1)^{1-\epsilon_r}
\prod_{j=1}^{\lfloor(r-1)/2\rfloor}
 \left(X^2-2\cos\frac{2j\pi}{r}\,X+1\right),
\end{aligned}
\tag{W13}
\]
where \(\epsilon_r=r\bmod2\) and an empty product is one. At \(k=1\), these products alone give \(P_1(X^r)\) and \(-Q_1(X^r)\); at \(k=0\), both polynomials are units.

**Proof.** Apply Theorem W4 to the nonreciprocal irreducible residuals already established in Theorem M. The displayed products group each nonreal root of unity with its complex conjugate. Their coefficients are totally real, since they are sums of inverse roots of unity. Every displayed angle is strictly between zero and \(\pi\), so each quadratic has negative discriminant at the identity embedding and is irreducible over the real field \(\mathbb Q^{\mathrm{tr}}\). These factors are simple and disjoint from the residuals, as proved for the rational factorization. This gives the complete factorization in this larger coefficient field. \(\square\)
