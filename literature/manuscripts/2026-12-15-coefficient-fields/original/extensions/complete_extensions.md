# Scope and proved inputs

This supplement gives three complete coefficient-field results: the Gaussian factorization of every Rudin-Shapiro level and every monomial input power; strong irreducibility of each nonreciprocal rational factor of every Newman polynomial over all totally real number fields; and Hermitian factor descent over CM fields with a conjugation-stable prime.

The Gaussian result uses the complete rational Rudin-Shapiro factorization, exact reciprocal gcd, and prime-power phase theorem proved in the companion manuscript, *Rudin-Shapiro factorization at every level and every input power*, Theorems M and W3. The other two notes include their descent proofs. These results do not assert that every original Partial catalogue entry has been completed. Historical priority is not claimed.

The rational and phase inputs can also be read in the [complete repository manuscript](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/blob/0cdd7c9bf9493394b7c30534754d2999621cec9d/literature/manuscripts/2026-12-14-rudin-shapiro-completion/rudin-shapiro-completion.md). The exact Gaussian checker and independent proof audits accompany the research bundle.

# Complete Gaussian factorization of the Rudin-Shapiro family

Research note, 15 December 2026. This is a complete uniform argument, using the rational irreducibility and reciprocal-gcd theorems already established in the manuscript. It is a coefficient-field extension of the same family, not a completion of another original Partial row. No historical novelty is claimed.

## Statement

Let \(P_0=Q_0=1\) and

\[
P_{k+1}=P_k+X^{2^k}Q_k,\qquad
Q_{k+1}=P_k-X^{2^k}Q_k.
\]

For \(k\ge2\), put \(\epsilon_k=k\bmod2\) and

\[
F_k=\frac{P_k}{(X+1)^{\epsilon_k}},\qquad
G_k=\frac{Q_k}{(X-1)^{\epsilon_k}}.
\]

The completed rational theorem says that \(F_k,G_k\) are irreducible over \(\mathbb Q\), and that the only factors of \(P_k\) common to its ordinary reversal are \((X+1)^{\epsilon_k}\); the matching statement for \(Q_k\) has \((X-1)^{\epsilon_k}\).

**Theorem.** Over \(\mathbb Q(i)\), both \(F_k\) and \(G_k\) are irreducible for every \(k\ge2\) except \(k=3\). At that level,

\[
F_3=(X^3-X^2+X-i)(X^3-X^2+X+i),
\tag{G1}
\]

and these cubic factors are irreducible over \(\mathbb Q(i)\). The complete factorization of \(G_3\) follows by the substitution \(X\mapsto-1/X\) and reversal. Thus the only nontrivial Gaussian splitting of a rational Rudin-Shapiro residual occurs at \(k=3\).

The proof does not require a Gaussian version of the first-discrepancy argument. It uses a norm obstruction at \(-1\), followed by one uniform simple-root obstruction modulo seven.

## 1. Splitting over the Gaussian field forces a polynomial sum of squares

If a monic rational irreducible polynomial \(f\) splits over \(\mathbb Q(i)\), then its factorization has exactly two conjugate irreducible factors of equal degree. If \(f\in\mathbb Z[X]\), the monic factors are integral, hence lie in \(\mathbb Z[i][X]\). Writing one as \(U+iV\), with \(U,V\in\mathbb Z[X]\), gives

\[
f=U^2+V^2.
\tag{G2}
\]

These assertions follow from the degree-two Galois extension: a rational irreducible polynomial has either one irreducible factor or one orbit consisting of two conjugate factors. In particular, an irreducible polynomial of odd degree stays irreducible over \(\mathbb Q(i)\).

For even \(k\), the degree of \(F_k\) is \(2^k-1\), which is odd, so this settles all even levels. For odd \(k\), \(P_k\), and hence \(F_k\), is monic with constant coefficient one. Thus (G2) is a necessary condition for its Gaussian reducibility.

## 2. The exact value at minus one

For \(k=2m+1\), define \(C_m=F_{2m+1}(-1)=P'_{2m+1}(-1)\). The standard recurrence values are

\[
P_{2m}(1)=Q_{2m}(1)=2^m,\qquad
P_{2m+1}(1)=2^{m+1},\qquad Q_{2m+1}(1)=0.
\]

The identity \(Q_k(X)=(-1)^kX^{2^k-1}P_k(-1/X)\) gives \(C_m=-Q'_{2m+1}(1)\). Differentiating the two defining recurrences and combining two successive levels yields

\[
C_0=1,\qquad C_{m+1}=2C_m+2^{3m+3}.
\]

Solving this recurrence gives

\[
F_{2m+1}(-1)=2^m\frac{4^{m+1}-1}{3}.
\tag{G3}
\]

**Arithmetic lemma.** For an integer \(t\ge1\), the integer \((4^t-1)/3\) is a sum of two squares only if \(t\) is a power of two.

**Proof.** Write \(t=2^a u\), with \(u\) odd. If \(u>1\), then \(u\ge3\) and \(M=2^u-1\equiv3\pmod4\). Consequently some prime \(\ell\equiv3\pmod4\) has odd valuation in \(M\). Since \(u\) is odd, \(3\nmid M\). In the exact factorization

\[
4^t-1=(2^u-1)\prod_{j=0}^{a}(2^{u2^j}+1),
\]

each factor in the product is congruent to two modulo \(\ell\). Thus the odd \(\ell\)-valuation is unchanged in \((4^t-1)/3\). A sum of two integer squares has even valuation at every prime congruent to three modulo four: reducing modulo such a prime forces both summands to be divisible by it, and the assertion follows recursively. This is a contradiction. \(\square\)

The converse also holds, although only the necessary direction is needed: for \(t=2^a\), the quotient is the product of \(2^{2^j}+1=(2^{2^{j-1}})^2+1\), for \(1\le j\le a\), and products of sums of two squares are sums of two squares.

Multiplication by \(2^m\) does not alter the odd-prime obstruction. Therefore (G2) and (G3) show that Gaussian reducibility at an odd level is possible only when

\[
m+1=2^a,\qquad k=2^{a+1}-1.
\tag{G4}
\]

The cases \(k=1,3\) are explicit. All remaining possibilities have \(k=2^b-1\), with \(b\ge3\).

## 3. A uniform simple root modulo seven

All quantities in this section are in \(\mathbb F_7\). For \(j\ge0\), define column vectors

\[
v_j=\begin{pmatrix}P_{2j+1}(5)\\Q_{2j+1}(5)\end{pmatrix},
\qquad
w_j=\begin{pmatrix}P'_{2j+1}(5)\\Q'_{2j+1}(5)\end{pmatrix}.
\]

At the odd level \(2j+1\), the multiplier \(5^{2^{2j+1}}\) is four; at the following even level it is two. The derivatives of the corresponding monomials at five both equal \(3\cdot4^j\). Hence direct multiplication of the two recurrence matrices gives

\[
v_{j+1}=Tv_j,\qquad
w_{j+1}=Tw_j+3\cdot4^jUv_j,
\tag{G5}
\]

where

\[
T=\begin{pmatrix}3&3\\6&5\end{pmatrix},\qquad
U=\begin{pmatrix}1&2\\6&0\end{pmatrix},\qquad
v_0=\begin{pmatrix}6\\3\end{pmatrix},\quad
w_0=\begin{pmatrix}1\\6\end{pmatrix}.
\]

Put \(J=\begin{pmatrix}0&1\\0&6\end{pmatrix}\). The identity \(4JT-TJ=3U\) proves by induction that

\[
w_j=4^jJv_j+T^j\begin{pmatrix}5\\2\end{pmatrix}.
\tag{G6}
\]

The small matrix powers are

\[
T^3=\begin{pmatrix}1&5\\3&2\end{pmatrix},\qquad T^4=5I,
\qquad
T^3v_0=\begin{pmatrix}0\\3\end{pmatrix},\quad
T^3\begin{pmatrix}5\\2\end{pmatrix}=\begin{pmatrix}1\\5\end{pmatrix}.
\]

For \(j=4h+3\), equations (G5)-(G6) consequently give the uniform formulas

\[
P_{8h+7}(5)=0,\qquad
P'_{8h+7}(5)=5^h(1+3\cdot4^h).
\tag{G7}
\]

The latter is nonzero unless \(h\equiv2\pmod3\). For a remaining level \(k=2^b-1\), \(b\ge3\), one has \(h=2^{b-3}-1\), whose residue modulo three is zero or one. Thus \(P_k\) has a simple root at five modulo seven. Because \(5+1\ne0\) in \(\mathbb F_7\), the residual \(F_k=P_k/(X+1)\) has the same simple root.

However, (G2) cannot have a simple root in \(\mathbb F_7\). Since minus one is not a square in this field, \(U(5)^2+V(5)^2=0\) forces \(U(5)=V(5)=0\), and differentiation then gives \(f'(5)=0\). This contradiction excludes every level in (G4) except \(k=1,3\).

## 4. The exceptional level and transfer to the companion

Direct expansion proves (G1). The rational irreducibility of \(F_3\), of degree six, implies that the two displayed cubics are irreducible over \(\mathbb Q(i)\): a degree-two scalar extension can produce at most two irreducible factors. The identity relating \(P_k\) and \(Q_k\) transfers all irreducibility and factorization statements to \(G_k\). This proves the theorem for every index.

More explicitly, put

\[
B_\pm=X^3-X^2+X\pm i,
\qquad C_\pm=X^3\pm i(X^2+X+1).
\]

Then \(P_3=(X+1)B_+B_-\) and \(Q_3=-(X-1)C_+C_-\). Thus

\[
G_3=-\bigl(X^3-i(X^2+X+1)\bigr)
\bigl(X^3+i(X^2+X+1)\bigr).
\]

All four displayed cubics are irreducible over \(\mathbb Q(i)\).

## 5. Every monomial input power

The already proved cyclotomic phase-alphabet theorem applies to \(K=\mathbb Q(i)\), \(p=2\), and \(s=2\). It states that every non-Hermitian-reciprocal irreducible factor of a polynomial of length \(2^k\), with coefficients in \(\mu_4\), stays irreducible after every positive monomial input power. All noncyclotomic factors identified above satisfy the non-Hermitian-reciprocal condition: otherwise such a factor would divide both \(P_k\) and \(P_k^\dagger=P_k^*\), or the corresponding pair for \(Q_k\), contradicting the completed reciprocal-gcd theorem. A rational Bezout identity shows that this gcd is unchanged by extending the coefficient field.

Consequently, for every \(r\ge1\) and \(k\ge2\), \(k\ne3\), the complete noncyclotomic part of the Gaussian factorization consists of the single irreducible factor \(F_k(X^r)\), respectively \(G_k(X^r)\). At \(k=3\), it consists of the two irreducible factors

\[
B_+(X^r),\ B_-(X^r),
\qquad\text{respectively}\qquad C_+(X^r),\ C_-(X^r).
\tag{G8}
\]

For odd \(k\), the remaining factors come from \(X^r+1\), respectively \(X^r-1\), with the unit minus sign retained for \(Q_3\). At \(k=1\), those binomials alone give \(P_1(X^r)\) and \(-Q_1(X^r)\); at \(k=0\), both polynomials equal one.

Here is their explicit irreducible factorization over \(\mathbb Q(i)\). If \(4\nmid d\), the ordinary cyclotomic polynomial \(\Phi_d\) stays irreducible. If \(4\mid d\), choose \(\zeta_d=e^{2\pi i/d}\) and put

\[
\Phi_{d,\pm}(X)=
\prod_{\substack{a\in(\mathbb Z/d\mathbb Z)^\times\\a\equiv\pm1\pmod4}}
(X-\zeta_d^a).
\tag{G9}
\]

These two conjugate irreducible polynomials lie in \(\mathbb Q(i)[X]\), and \(\Phi_d=\Phi_{d,+}\Phi_{d,-}\). Thus take the usual products

\[
X^r-1=\prod_{d\mid r}\Phi_d(X),\qquad
X^r+1=\prod_{\substack{d\mid2r\\d\nmid r}}\Phi_d(X),
\tag{G10}
\]

and replace exactly the factors with \(4\mid d\) by their two factors in (G9).

For completeness, \(\mathbb Q(i,\zeta_d)=\mathbb Q(\zeta_{\operatorname{lcm}(4,d)})\), whose degree over \(\mathbb Q(i)\) is \(\varphi(\operatorname{lcm}(4,d))/2\). If \(4\nmid d\), this equals \(\varphi(d)\), proving irreducibility. If \(4\mid d\), it equals \(\varphi(d)/2\). The subgroup fixing \(i=\zeta_d^{d/4}\) consists exactly of units congruent to one modulo four; its two orbits are the displayed sets, proving their irreducibility. All factors in (G8)-(G10) are simple and mutually disjoint, by separability, the nonzero constant coefficients, and the absence of unit-circle roots in the non-Hermitian-reciprocal factors.

## 6. Gaussian autocorrelation mates

For a Gaussian polynomial with nonzero constant coefficient, write \(H^\dagger=X^{\deg H}\overline{H(1/X)}\). Normalize an integral mate \(H\in\mathbb Z[i][X]\), satisfying \(HH^\dagger=P_kP_k^*\), by \(H(0)=1\). This normalization is possible because the endpoint identity forces \(H(0)\) to be a Gaussian unit.

There is one normalized mate at \(k=0,1\), two at every \(k\ge2\), \(k\ne3\), and four at \(k=3\). For a nonexceptional \(k\ge2\), they are

\[
P_k\quad\text{and}\quad (-1)^{k-1}P_k^*.
\]

At \(k=3\), they are \(P_3\), \(P_3^*\), \(R\), and \(\bar R\), where

\[
R=1+iX-iX^2+X^3+X^4-iX^5+iX^6+X^7.
\tag{G11}
\]

Indeed, each non-Hermitian-reciprocal irreducible factor has a distinct partner under Hermitian reversal. There is one such pair at every nonexceptional level, and two at level three. The reciprocal-gcd theorem makes these pairs distinct and disjoint from \(X+1\), whose multiplicity in a mate is forced to be one whenever it occurs. Unique factorization in \(\mathbb Q(i)[X]\) therefore gives two, respectively four, choices after normalizing the constant coefficient. Each choice is integral, since the factors have integral coefficients and unit constant coefficients. Conversely, every integral mate arises from these choices. Direct expansion gives the additional pair in (G11), for example \(\bar R=-i(X+1)B_+B_-^\dagger\).

The phase-alphabet theorem states that every such mate has coefficients in \(\mu_4\), and that for \(P_k(X^r)\) all mates are obtained by replacing \(X\) by \(X^r\) in the base list. This proves the same counts and the explicit list for every positive input power. No finite search is an input to these conclusions.

## Verification boundary

The argument in Sections 1-4 is uniform in the index; its only finite identities are the displayed small matrix multiplications and the explicit exceptional cubic products. The companion standard-library checker verifies these identities exactly and checks recurrence conventions. The rational irreducibility, reciprocal-gcd, and phase-alphabet theorems are the separately proved inputs. This coefficient-field extension does not change the number of original catalogue rows completed.


# A totally real extension of the Newman composition argument

Research supplement, 15 December 2026. This records a complete consequence of Filaseta's autocorrelation method, with a trace argument for extension of the coefficient field. It makes no claim of historical priority and does not assert completion of a new original catalogue row.

## Theorem

Let \(F\in\mathbb Z[X]\) have coefficients in \(\{0,1\}\) and \(F(0)=1\). If \(A\in\mathbb Q[X]\) is an irreducible nonreciprocal factor of \(F\), then

\[
A(X^r)\text{ is irreducible over every totally real number field }L
\qquad(r\ge1).
\]

Consequently it is irreducible over \(\mathbb Q^{\mathrm{tr}}\), the field of all totally real algebraic numbers, for every positive integer \(r\). There is no restriction on the degree or the number of nonzero terms of \(F\).

Here \(U^*(X)=X^{\deg U}U(1/X)\), and an irreducible polynomial is reciprocal when \(U^*\) is a nonzero scalar multiple of \(U\).

## Integral mate descent

Write \(D=\deg F\) and \(N=F(1)\), so \(N\) is the number of nonzero coefficients. Suppose \(G\in\mathcal O_L[X]\), with nonzero constant term, satisfies

\[
GG^*=F(X^r)F^*(X^r).
\tag{N1}
\]

Then \(\deg G=rD\). The middle coefficient and the value at one give

\[
\sum_jg_j^2=N,
\qquad
G(1)^2=N^2.
\tag{N2}
\]

For a nonzero algebraic integer \(a\in L\), each conjugate is real, and the arithmetic-geometric mean inequality gives

\[
\operatorname{Tr}_{L/\mathbb Q}(a^2)
\ge [L:\mathbb Q]\,|\operatorname{Norm}_{L/\mathbb Q}(a)|^{2/[L:\mathbb Q]}
\ge [L:\mathbb Q].
\tag{N3}
\]

If \(s\) coefficients of \(G\) are nonzero, tracing the first identity in (N2) yields \(s\le N\). On the other hand, \(G(1)=\varepsilon N\) for one sign \(\varepsilon\in\{1,-1\}\). In any real embedding of \(L\), Cauchy's inequality gives

\[
N^2=\left(\sum_{g_j\ne0}g_j\right)^2
\le s\sum_jg_j^2=sN.
\tag{N4}
\]

Hence \(s=N\), with equality in Cauchy's inequality. All the nonzero \(g_j\) are equal, and their sum is \(\varepsilon N\), so they all equal \(\varepsilon\). In particular, \(G\) already has rational integer coefficients, and \(\varepsilon G\) is a Newman polynomial.

All exponents occurring in the right side of (N1) are divisible by \(r\). The constant coefficient of \(G^*\) is nonzero and has sign \(\varepsilon\). If \(g_j\ne0\), its product with that constant coefficient makes a positive contribution to the coefficient of \(X^j\) in \(GG^*\). Every other contribution is nonnegative. Therefore that coefficient cannot vanish, and \(r\mid j\). It follows that

\[
G=H(X^r),\qquad H\in\mathbb Z[X],\qquad HH^*=FF^*,
\tag{N5}
\]

where \(H\) is a Newman polynomial or its negative. Conversely every such \(H\) gives an integral mate. Thus the mate bijection holds over every totally real coefficient field, and all of its mates descend to \(\mathbb Z\).

## Factor descent

Normalize \(A\) to be monic. It lies in \(\mathbb Z[X]\), and its constant coefficient is a unit, because it divides the monic polynomial \(F\) with constant coefficient one. Suppose that a monic proper nonconstant \(V\in L[X]\) divides \(A(X^r)\). Its coefficients are algebraic integers: they are elementary symmetric functions of a subset of the roots of the monic integer polynomial \(A(X^r)\), and they lie in \(L\). Its constant term is a unit, since it divides the unit constant term of \(A(X^r)\) in \(\mathcal O_L\).

Set

\[
G=\frac{F(X^r)}{V}\,V^*\in\mathcal O_L[X].
\]

Reversal of a product is multiplicative, so \(GG^*=F(X^r)F^*(X^r)\). By (N5), \(G=H(X^r)\) with \(H\in\mathbb Z[X]\). Thus

\[
\frac{V^*}{V}=\frac{H(X^r)}{F(X^r)}.
\tag{N6}
\]

Because \(A\) is irreducible and nonreciprocal, \(\gcd(A,A^*)=1\). A Bezout identity over \(\mathbb Q\) remains valid after extending scalars to \(L\) and replacing \(X\) by \(X^r\). As \(V\mid A(X^r)\) and \(V^*\mid A^*(X^r)\), it follows that \(\gcd(V,V^*)=1\).

Reduce \(H(Y)/F(Y)=b(Y)/c(Y)\) in \(\mathbb Q(Y)\), with \(c\) monic and \(\gcd(b,c)=1\). The substituted numerator and denominator remain coprime over \(L[X]\). Uniqueness of the monic denominator of a reduced rational function in (N6) gives \(V=c(X^r)\). Since \(V\mid A(X^r)\), one has \(c\mid A\): this follows, for example, by taking a polynomial remainder upon dividing \(A\) by \(c\) and substituting. The polynomial \(c\) is nonconstant and has degree less than \(\deg A\), contrary to irreducibility. This proves the theorem.

A factorization over \(\mathbb Q^{\mathrm{tr}}\) has finitely many coefficients, contained in one finite totally real number field. The assertion for \(\mathbb Q^{\mathrm{tr}}\) therefore follows.

## Scope and attribution

Filaseta's Theorem 3 proves the rational all-input-power result when \(F=A\) is itself irreducible and nonreciprocal; Lemma 3 and its proof supply the Newman mate rigidity, and the proof of Theorem 3 uses positivity to force the exponent grid. The argument above keeps that mechanism and adds the trace estimate (N3), together with reduced denominators to treat an individual irreducible factor of an arbitrary Newman polynomial.

Reference: Michael Filaseta, *On the factorization of polynomials with small Euclidean norm*, in *Number Theory in Progress*, Vol. 1 (1999), 143-163, DOI [10.1515/9783110285581.143](https://doi.org/10.1515/9783110285581.143); [author's full text](https://people.math.sc.edu/filaseta/papers/factorpaper.pdf).

There is also an earlier extension-field precedent for trinomials. A. Schinzel, *On the product of the conjugates outside the unit circle of an algebraic number*, *Acta Arithmetica* **24** (1973), 385-399, **Corollary 2 on printed page 387**, proves that the nonconstant remainder of \(X^n+\varepsilon X^m+\eta\), after its largest cyclotomic factor is removed, is irreducible over every totally real or CM field \(K\), with \(n>m>0\) and \(\varepsilon,\eta\in\{1,-1\}\). Its exception is precisely \(\sqrt5\in K\) and the form \(X^{2m}\pm X^m-1\), which splits into the two golden-ratio binomials. [Primary journal scan](https://matwbn.icm.edu.pl/ksiazki/aa/aa24/aa2445.pdf). Thus the totally real assertion for Newman trinomials already has a classical antecedent. This note proves the general Newman-factor statement and makes no priority claim.

The theorem does not say that a reciprocal irreducible factor remains irreducible under substitution or under totally real extension. For example, \(X^2+3X+1\) is reciprocal and splits over the totally real field \(\mathbb Q(\sqrt5)\); this example illustrates the field-theoretic distinction, without asserting that this particular polynomial is a Newman factor. No unit-circle hypothesis is used in the theorem or its proof.


# Phase descent over CM fields with a stable prime

Research note, 15 December 2026. The results below were proved and independently audited in this session. This standalone note makes no claim of historical novelty and does not promote another original Partial catalogue row.

## The statement

Let \(K\) be a CM field with its canonical complex conjugation \(a\mapsto\bar a\), or a totally real number field with the identity involution. Let \(\mathfrak p\) be a prime of its ring of integers \(\mathcal O_K\), with residue characteristic \(p\), such that \(\bar{\mathfrak p}=\mathfrak p\). Let \(N=p^k\), with \(k\ge0\), put \(D=N-1\), and suppose

\[
F(X)=\sum_{j=0}^{D}\varepsilon_jX^j,
\]

where every \(\varepsilon_j\) is a root of unity in \(K\) of \(p\)-power order. For nonzero constant term, put \(A^\dagger=X^{\deg A}\overline{A(1/X)}\).

Then for every \(r\ge1\), substitution induces a bijection

\[
\{H\in\mathcal O_K[X]:HH^\dagger=FF^\dagger\}
\longrightarrow
\{G\in\mathcal O_K[X]:GG^\dagger=F(X^r)F^\dagger(X^r)\},
\qquad H\longmapsto H(X^r),
\]

with the natural degrees \(D\) and \(rD\) and nonzero constant terms understood. Every mate has exactly the indicated support grid, and each of its nonzero coefficients is a root of unity. In particular, every non-Hermitian-reciprocal irreducible factor of \(F\) over \(K\) remains irreducible after every positive input power, and every Hermitian-reciprocal irreducible factor composes only into Hermitian-reciprocal factors.

The field \(\mathbb Q(\zeta_{p^s})\) is a special case because its unique prime above \(p\) is fixed by conjugation. The residue field in the more general statement need not be \(\mathbb F_p\), and its induced conjugation need not be trivial.

## 1. Finite-field version with an involution

Let \(L\) be a finite field of characteristic \(p\), and let \(\sigma\) be an automorphism of order dividing two. Define \(g^\dagger=X^{\deg g}\sigma(g)(1/X)\). Suppose

\[
gg^\dagger=(X^r-1)^{2D},\qquad
\deg g=rD,\quad g(0)\ne0,\quad\operatorname{wt}(g)\le N.
\]

Its conclusion is

\[
g=c(X^r-1)^D=c\sum_{j=0}^{D}X^{rj},
\qquad c\sigma(c)=1.
\]

The case \(N=1\) is immediate because \(g\) is constant. Assume \(N\ge2\), and write \(r=qm\), where \(q=p^a\) and \(p\nmid m\). Conjugation fixes \(1\), so \(g\) and \(g^\dagger\) have the same multiplicity at \(1\). Their product has multiplicity \(2qD\), so each has exact multiplicity \(qD\).

Let \(R\) be the remainder of \(g\) modulo \(X^{qN}-1=(X-1)^{qN}\). It is nonzero and has the same exact multiplicity \(qD<qN\) at one. Thus

\[
R=(X-1)^{qD}B(X)
=\left(\sum_{j=0}^{N-1}X^{qj}\right)B(X),
\qquad \deg B<q.
\]

The displayed identity uses \((Y-1)^{N-1}=\sum_{j=0}^{N-1}Y^j\) in characteristic \(p\). The translated supports of \(B\) are disjoint, hence \(\operatorname{wt}(R)=N\operatorname{wt}(B)\). Reducing modulo a binomial cannot increase the number of nonzero coefficients. Therefore

\[
N\le N\operatorname{wt}(B)=\operatorname{wt}(R)
\le\operatorname{wt}(g)\le N.
\]

All inequalities are equalities. Consequently \(B\) is a monomial, and the support exponents of \(g\) occupy distinct residue classes modulo \(qN\). The nonzero constant term of \(g\) therefore survives in \(R\), forcing \(B\) to be constant. Every support exponent of \(g\) is divisible by \(q\), with exactly one in each class \(qj\pmod{qN}\). Hence \(g=W(X^q)\), where \(W\) has exactly \(N\) support exponents \(e_j\), indexed so that \(e_j\equiv j\pmod N\) for \(0\le j<N\).

Write \(W(X)=\sum_{j=0}^{N-1}b_jX^{e_j}\), with \(b_j\ne0\). If a nonzero \(\zeta\) had multiplicity at least \(N\), its first \(N\) Hasse derivatives would vanish, giving

\[
\sum_{j=0}^{N-1}b_j\binom{e_j}{i}\zeta^{e_j-i}=0
\qquad(0\le i<N).
\]

Lucas's congruence gives \(\binom{e_j}{i}=\binom ji\) in \(L\), because \(N=p^k\). Multiplying the \(i\)-th equation by \(\zeta^i\) produces the Pascal matrix \((\binom ji)_{0\le i,j<N}\), which is triangular with diagonal entries one. Its invertibility contradicts the nonzero vector \((b_j\zeta^{e_j})_j\). Thus every nonzero root of \(W\) has multiplicity at most \(D\).

Removing the input substitution gives \(WW^\dagger=(X^m-1)^{2D}\). Extend \(\sigma\) to a Frobenius power on an algebraic closure of \(L\). For each \(m\)-th root \(\zeta\), its multiplicity in \(W^\dagger\) equals the multiplicity in \(W\) of \(\sigma^{-1}(\zeta^{-1})\). This is another nonzero \(m\)-th root. Both multiplicities are at most \(D\), and their sum is \(2D\), so both equal \(D\). Since \(\deg W=mD\), it follows that \(W=c(X^m-1)^D\), and hence \(g=c(X^r-1)^D\). The latter power is its own Hermitian reciprocal: \((-1)^D=1\) in characteristic \(p\). Comparing products gives \(c\sigma(c)=1\), completing the finite-field proof.

## 2. Trace equality and reduction

For a nonzero algebraic integer \(a\in K\), every embedding satisfies

\[
\tau(a\bar a)=|\tau(a)|^2>0.
\]

This is the defining compatibility of canonical conjugation in a CM field; it also holds in a totally real field with the identity involution. The product of these positive numbers is the positive integer \(\operatorname{Norm}_{K/\mathbb Q}(a)^2\). Hence, with \(d=[K:\mathbb Q]\),

\[
\operatorname{Tr}_{K/\mathbb Q}(a\bar a)\ge d.
\]

If \(G\) is an integral mate, its middle coefficient gives \(\sum_i g_i\bar g_i=N\), and its endpoint product is a root of unity. Its endpoints are thus units, and tracing the middle coefficient bounds its support size by \(N\).

Every \(p\)-power root of unity reduces to one in a residue field of characteristic \(p\). Because \(\mathfrak p\) is stable, conjugation induces an involution \(\sigma\) of \(L=\mathcal O_K/\mathfrak p\). Reduction preserves both endpoint degrees and gives exactly the finite-field identity in Section 1. Its conclusion forces \(N\) nonzero coefficients at exponents \(0,r,\ldots,rD\), exhausting the trace bound. Thus \(G=H(X^r)\), and cancellation of the input substitution proves the mate identity for \(H\).

Equality in the trace bound forces every surviving coefficient to have all conjugates of modulus one. By Kronecker's theorem each is a root of unity. Since their reductions are the same scalar \(c\), their pairwise ratios belong to the kernel of reduction on the finite group of roots of unity in \(K\). That kernel is the \(p\)-primary subgroup: if a root of unity of order coprime to \(p\) reduced to one, reduction of \(1+X+\cdots+X^{m-1}\) at one would give the nonzero residue of \(m\). Thus every mate's coefficients lie in a common coset of the \(p\)-power roots of unity contained in \(K\).

## 3. Factor consequences

Call \(A\) Hermitian reciprocal if \(A^\dagger\) is a nonzero scalar multiple of \(A\). Normalize \(F\) to be monic by dividing by its leading root of unity. This preserves the phase alphabet and does not change \(FF^\dagger\). Every monic factor of \(F\) or \(F(X^r)\) over \(K\) has coefficients in \(\mathcal O_K\): its coefficients are symmetric functions of algebraic integers, and \(\mathcal O_K\) is integrally closed. Its constant term is a unit because the constant term of the monic polynomial being factored is a unit.

Let \(A\in K[X]\) be a monic irreducible non-Hermitian-reciprocal factor of \(F\). Suppose a proper nonconstant monic \(V\in K[X]\) divides \(A(X^r)\). Reversing this factor inside \(F(X^r)\) gives the integral polynomial

\[
G=\frac{F(X^r)}{V}\,V^\dagger.
\]

Hermitian reversal is multiplicative, and applying it twice returns the original polynomial. Therefore \(GG^\dagger=F(X^r)F^\dagger(X^r)\). By the mate descent, \(G=H(X^r)\) for some \(H\in\mathcal O_K[X]\), and hence

\[
\frac{V^\dagger}{V}=\frac{H(X^r)}{F(X^r)}.
\]

The irreducibility and non-Hermitian reciprocity of \(A\) imply \(\gcd(A,A^\dagger)=1\). Their Bezout identity remains valid after the input substitution. Since \(V\mid A(X^r)\) and \(V^\dagger\mid A^\dagger(X^r)\), the fraction on the left is reduced.

Write \(H(Y)/F(Y)=b(Y)/c(Y)\) in lowest terms over \(K\), with \(c\) monic. The substituted numerator and denominator remain coprime, again by Bezout. Uniqueness of the monic denominator of a reduced rational function now yields \(V=c(X^r)\). Dividing \(A\) by \(c\) and substituting shows \(c\mid A\): the substituted remainder has degree smaller than \(\deg c(X^r)\) and is divisible by \(c(X^r)\), so it is zero. But \(V\) was proper and nonconstant, so \(0<\deg c<\deg A\), contrary to irreducibility. This proves that \(A(X^r)\) is irreducible for every \(r\ge1\).

For reciprocal-factor preservation, let \(C\in K[X]\) be monic, irreducible, Hermitian reciprocal, and a factor of \(F\). Suppose a monic non-Hermitian-reciprocal irreducible factor \(V\) divides \(C(X^r)\). Here \(V\) and \(V^\dagger\) are coprime directly by irreducibility and non-Hermitian reciprocity. Reversing \(V\) inside \(F(X^r)\) and repeating the same reduced-denominator argument gives \(V=c(X^r)\) with \(c\mid C\). Because \(c\) is nonconstant and \(C\) is irreducible, \(c=C\) after monic normalization. This makes \(V=C(X^r)\) Hermitian reciprocal, a contradiction. Thus every irreducible factor of \(C(X^r)\) is Hermitian reciprocal.

All factorizations and reduced fractions in this argument are taken over the field \(K\). No unique factorization property of the ring of integers is required.

## 4. Hypothesis boundary

The stability \(\bar{\mathfrak p}=\mathfrak p\) is used essentially in this proof: it makes reduction compatible with the Hermitian reciprocal. When conjugation exchanges two distinct primes, the product involves reductions at different primes, and equality of multiplicities at one no longer follows. No assertion is made here in that case.

The trace argument also explains why arbitrary number fields with arbitrary involutions cannot simply replace the CM or totally real hypothesis: positivity at every embedding is a required input.

## 5. Irreducibility over totally real extensions

The following consequence was also proved and independently audited in this session.

**Corollary.** Let \(F\in\mathbb Z[X]\) be a Littlewood polynomial of length \(2^k\), and let \(A\in\mathbb Q[X]\) be an irreducible nonreciprocal factor of \(F\). Then \(A(X^r)\) remains irreducible over every totally real number field \(L\), for every \(r\ge1\). Equivalently, it is irreducible over the field of all totally real algebraic numbers.

**Proof.** Use the theorem over \(L\) with the identity involution and any prime above two. The only roots of unity in a totally real field are \(\pm1\), so every integral mate of \(F(X^r)\) is \(H(X^r)\) for a rational Littlewood polynomial \(H\).

Suppose a monic proper nonconstant factor \(V\in L[X]\) divides \(A(X^r)\). It is integral, with unit constant term, and reversing it in \(F(X^r)\) produces an integral mate. Thus

\[
\frac{V^*}{V}=\frac{H(X^r)}{F(X^r)}\in\mathbb Q(X^r).
\]

The nonreciprocity of \(A\) gives \(\gcd(A,A^*)=1\), and Bezout preserves this after both scalar extension and input substitution. Hence \(\gcd(V,V^*)=1\). Reducing \(H(Y)/F(Y)\) over \(\mathbb Q\), and then substituting, shows \(V=u\,c(X^r)\) for some \(u\in L^\times\), with \(c\in\mathbb Q[Y]\) and \(c\mid A\). The factor \(V\) was proper and nonconstant, contradicting the irreducibility of \(A\) over \(\mathbb Q\).

For the final equivalence, a factor over the field of totally real algebraic numbers has only finitely many coefficients. Those coefficients lie in one finite totally real number field, to which the proved assertion applies.

The same argument works for a CM extension \(L/K\) in the phase setting whenever conjugation is compatible, \(L\) has a conjugation-stable prime above \(p\), and every root of unity of \(L\) already belongs to \(K\): mate descent over \(L\) then produces coefficients in \(K\), and the reduced denominator descends to \(K[X]\). This formulation has the same proof and was included in the independent audit; it is not needed for the rational Littlewood specialization.


# Acknowledgement and verification scope

This work was prepared with the support of the Morningside Center of Mathematics, Chinese Academy of Sciences. The research, drafting, and independent checks within this session were assisted by AI. The arguments are written mathematical proofs, accompanied by exact computations of the finite identities. They have not been represented as a Lean formalization or an external human peer review.
