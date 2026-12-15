## Dyadic Littlewood factors over totally real fields {#lwtr-factors}

Research note, 15 December 2026. This note proves a uniform coefficient-field and monomial-substitution theorem for each rational nonreciprocal irreducible factor of a Littlewood polynomial of power-of-two length. Its proof is independent of the base factorization of any particular Littlewood family. The final probability statement is a consequence of a published irreducibility estimate; no historical priority is claimed.

### Statement and conventions {#lwtr-statement}

A Littlewood polynomial of length \(N\) is

\[
f(X)=\sum_{j=0}^{N-1}\varepsilon_jX^j,
\qquad \varepsilon_j\in\{1,-1\}.
\]

For a polynomial \(U\) with nonzero constant coefficient, write

\[
U^*(X)=X^{\deg U}U(1/X).
\]

An irreducible polynomial is reciprocal if \(U^*\) is a nonzero scalar multiple of \(U\). Let \(\mathbb Q^{\mathrm{tr}}\) be the field of all totally real algebraic numbers inside a fixed algebraic closure in \(\mathbb C\). Thus every rational conjugate of each of its elements is real.

**Theorem LWTR.** Suppose \(N=2^k\), with \(k\ge1\), and \(A\in\mathbb Q[X]\) is a nonconstant, nonreciprocal irreducible factor of \(f\). Then, for every integer \(r\ge1\),

\[
A(X^r)\ \text{is irreducible over every totally real number field }L,
\tag{LWTR1}
\]

and over \(\mathbb Q^{\mathrm{tr}}\). If \(\alpha\) is any root of \(A(X^r)\), its root field \(\mathbb Q(\alpha)\) is linearly disjoint from every totally real number field over \(\mathbb Q\).

The theorem concerns each eligible rational factor, including when \(f\) has other factors or repeated factors. For length one there is no nonconstant factor to consider. The root-field conclusion does not assert linear disjointness of the entire splitting field.

### A support lemma over any field of characteristic two {#lwtr-support}

For a polynomial \(g\), let \(\operatorname{wt}(g)\) be its number of nonzero coefficients.

**Lemma LWTR-A.** Let \(E\) be any field of characteristic two, let \(N=2^k\), put \(D=N-1\), and let \(r\ge1\). If

\[
\deg g=rD,\qquad g(0)\ne0,\qquad
gg^*=(X^r+1)^{2D},\qquad
\operatorname{wt}(g)\le N,
\tag{LWTR2}
\]

then

\[
g(X)=1+X^r+\cdots+X^{rD}.
\tag{LWTR3}
\]

**Proof.** The case \(N=1\) follows from \(g^2=1\), so assume \(N>1\). Write \(r=qm\), where \(q\) is a power of two and \(m\) is odd. The multiplicity of the root \(1\) in \(X^r+1\) is \(q\). Reversal preserves multiplicity at \(1\); hence the multiplicity of \(1\) in \(g\) is exactly \(qD\).

Reduce \(g\) modulo

\[
X^{qN}+1=(X+1)^{qN}.
\]

The remainder \(R\) is nonzero and still has multiplicity exactly \(qD\) at \(1\), because \(qD<qN\). Since \(\deg R<qN\),

\[
R=(X+1)^{qD}B
  =\left(\sum_{j=0}^{D}X^{qj}\right)B,
\qquad 0\ne B\in E[X],\qquad \deg B<q.
\tag{LWTR4}
\]

Here \((X+1)^D=(X^N+1)/(X+1)=\sum_{j=0}^{D}X^j\) in characteristic two. The translates of the support of \(B\) in (LWTR4) are disjoint. Reduction modulo \(X^{qN}+1\) combines coefficients with the same exponent modulo \(qN\), so it cannot increase weight. Consequently

\[
N\operatorname{wt}(B)=\operatorname{wt}(R)
\le\operatorname{wt}(g)\le N.
\tag{LWTR5}
\]

Thus \(B=cX^b\), with \(c\ne0\), \(0\le b<q\), and all three weights in (LWTR5) equal \(N\). Equality of the weights before and after reduction means that each occupied residue class contains exactly one original term: a collision or a cancellation would strictly reduce the weight. The nonzero constant term of \(g\) therefore survives in \(R\), forcing \(b=0\).

All support exponents of \(g\) are now divisible by \(q\). Write \(g(X)=w(X^q)\). The \(N\) support exponents \(n_j\) of \(w\) may be labeled so that

\[
n_j\equiv j\pmod N\qquad(0\le j<N).
\]

Injectivity of substitution in a polynomial ring gives

\[
ww^*=(X^m+1)^{2D}.
\tag{LWTR6}
\]

We next show that every nonzero root of \(w\), in an algebraic closure of \(E\), has multiplicity at most \(D\). Write \(w=\sum_{j=0}^{N-1}a_jX^{n_j}\), where all \(a_j\ne0\). If \(z\ne0\) had multiplicity at least \(N\), the coefficients of \(T^i\), \(0\le i<N\), in \(w(z+T)\) would vanish:

\[
\sum_{j=0}^{N-1}\binom{n_j}{i}a_jz^{n_j-i}=0
\qquad(0\le i<N).
\tag{LWTR7}
\]

These are the Hasse derivative equations. Since \((1+T)^N=1+T^N\), the coefficient of \(T^i\), for \(i<N\), in \((1+T)^{n_j}\) depends only on \(n_j\bmod N\). Therefore

\[
\binom{n_j}{i}=\binom ji
\quad\text{in }E,\qquad 0\le i,j<N.
\]

Multiplying row \(i\) of (LWTR7) by \(z^i\) yields the upper triangular Pascal matrix \((\binom ji)_{i,j}\), with diagonal entries one, applied to the nonzero vector \((a_jz^{n_j})_j\). This is impossible.

The polynomial \(X^m+1\) is separable because \(m\) is odd. At each of its roots \(z\), (LWTR6) says that the multiplicities in \(w\) and \(w^*\) add to \(2D\). Each is at most \(D\), since the multiplicity in \(w^*\) at \(z\) equals that in \(w\) at \(z^{-1}\). Both multiplicities therefore equal \(D\). There are no other roots, by (LWTR6), so

\[
w=c(X^m+1)^D.
\]

This polynomial is reciprocal, and comparison in (LWTR6) gives \(c^2=1\). In characteristic two, \(c=1\). Substitution and the geometric-sum identity prove (LWTR3). \(\square\)

The Hasse derivative criterion is classical; see Section II of Castagnoli–Massey–Schoeller–von Seemann, [*On repeated-root cyclic codes*](https://www.isiweb.ee.ethz.ch/papers/arch/gcasta-mass-inspec-1991-1.pdf), IEEE Transactions on Information Theory **37** (1991), 337–342. The proof above supplies the additional reciprocal-product and exact-support argument. Its validity over arbitrary characteristic-two fields is essential below, since residue fields need not equal \(\mathbb F_2\).

### Integral autocorrelation mates descend to rational signs {#lwtr-trace}

**Lemma LWTR-B.** Let \(L\) be a totally real number field and \(\mathcal O_L\) its ring of integers. If

\[
G\in\mathcal O_L[X],\qquad
GG^*=f(X^r)f^*(X^r),
\tag{LWTR8}
\]

then

\[
G(X)=H(X^r),\qquad
H\in\mathbb Z[X]\ \text{Littlewood of length }N,\qquad HH^*=ff^*.
\tag{LWTR9}
\]

**Proof.** The constant coefficient in (LWTR8) is \(1\) or \(-1\), so the constant and leading coefficients of \(G\) are units. In particular, \(\deg G=rD\). Comparing central coefficients gives

\[
\sum_j g_j^2=N.
\tag{LWTR10}
\]

Put \(d=[L:\mathbb Q]\). For each nonzero \(a\in\mathcal O_L\), all its conjugates are real, so the arithmetic–geometric mean inequality gives

\[
\frac1d\operatorname{Tr}_{L/\mathbb Q}(a^2)
=\frac1d\sum_{\sigma:L\hookrightarrow\mathbb R}\sigma(a)^2
\ge \left|\operatorname{Norm}_{L/\mathbb Q}(a)\right|^{2/d}
\ge1.
\tag{LWTR11}
\]

The last inequality uses that the norm is a nonzero rational integer. Taking traces in (LWTR10) therefore bounds the number of nonzero coefficients of \(G\) by \(N\).

Choose any prime ideal of \(\mathcal O_L\) above two, and reduce to its residue field \(E\). The endpoints of \(G\) are units, so the reduction \(g\) preserves degree and has nonzero constant coefficient. All coefficients of \(f\) reduce to one. Hence \(g\) satisfies (LWTR2), and Lemma LWTR-A shows that its support consists of exactly

\[
0,r,2r,\ldots,rD.
\]

Those \(N\) surviving coefficients exhaust the bound on the support of \(G\). There are no other nonzero coefficients. Moreover, equality holds in (LWTR11) for each of them: their normalized traces sum to \(N\), and each is at least one. Equality in the arithmetic–geometric mean inequality implies that every real conjugate of each coefficient has square one. Each coefficient itself is consequently \(1\) or \(-1\). This proves \(G=H(X^r)\) with \(H\) Littlewood, and injectivity of substitution gives \(HH^*=ff^*\). \(\square\)

Conversely, every integral Littlewood mate \(H\) with \(HH^*=ff^*\) gives the mate \(H(X^r)\). Thus substitution gives an exact bijection between these integral mates, even after any totally real extension of the coefficient field.

### Reduced denominators prove the factor theorem {#lwtr-denominators}

**Proof of Theorem LWTR.** Multiplication of \(f\) by its leading sign makes it monic without changing \(ff^*\) or any irreducibility question. Normalize \(A\) to be monic as well. Gauss's lemma gives \(A\in\mathbb Z[X]\), and its constant coefficient is a unit because \(f(0)=\pm1\).

Fix a totally real field \(L\), and suppose a monic proper nonconstant polynomial \(V\in L[X]\) divides \(A(X^r)\). Every monic factor of this monic integer polynomial has algebraic-integer coefficients: its coefficients are elementary symmetric functions of algebraic-integer roots. The same applies to \(f(X^r)/V\). Their coefficients lie in \(\mathcal O_L\), and their constant coefficients are units.

Reverse \(V\) inside the factorization of \(f(X^r)\), setting

\[
G=\frac{f(X^r)}{V}\,V^*\in\mathcal O_L[X].
\]

Reversal is multiplicative and involutive for polynomials with nonzero endpoints, so \(GG^*=f(X^r)f^*(X^r)\). Lemma LWTR-B yields \(G=H(X^r)\) for a rational Littlewood polynomial \(H\). Therefore

\[
\frac{V^*}{V}=\frac{H(X^r)}{f(X^r)}.
\tag{LWTR12}
\]

Because \(A\) is rationally irreducible and nonreciprocal, \(\gcd(A,A^*)=1\) in \(\mathbb Q[X]\). A rational Bézout identity remains valid after scalar extension to \(L\) and substitution \(X\mapsto X^r\). Since \(V\mid A(X^r)\) and \(V^*\mid A^*(X^r)\), it follows that \(\gcd(V,V^*)=1\) in \(L[X]\).

Reduce the rational function \(H(T)/f(T)\) over \(\mathbb Q\):

\[
\frac{H(T)}{f(T)}=\frac{b(T)}{c(T)},\qquad
b,c\in\mathbb Q[T],\qquad
c\ \text{monic},\qquad \gcd(b,c)=1.
\]

Again a Bézout identity proves that \(b(X^r)\) and \(c(X^r)\) remain coprime over \(L\). Both sides of (LWTR12) are thus reduced fractions with monic denominators. Uniqueness of that denominator gives

\[
V=c(X^r).
\tag{LWTR13}
\]

Finally, \(c(X^r)\mid A(X^r)\) implies \(c\mid A\) in \(\mathbb Q[T]\). Indeed, divide \(A=qc+s\), with \(\deg s<\deg c\); substitution makes \(s(X^r)\) divisible by \(c(X^r)\), which is possible only if \(s=0\). Properness and nonconstancy of \(V\) give \(0<\deg c<\deg A\), contradicting the rational irreducibility of \(A\).

This proves (LWTR1). A factorization over \(\mathbb Q^{\mathrm{tr}}\) would involve finitely many coefficients. Their compositum is a finite totally real number field, where such a factorization has just been excluded. For a root \(\alpha\), the unchanged degree of its minimal polynomial over \(L\) gives

\[
[L(\alpha):L]=[\mathbb Q(\alpha):\mathbb Q],
\]

which is the degree criterion for linear disjointness. \(\square\)

All factorizations and reduced fractions in this proof are taken in polynomial rings over fields; no unique factorization assumption on \(\mathcal O_L\) is needed. The rational irreducibility of \(A\) is used only after the hypothetical factor has descended, so irreducibility over \(L\) is not assumed in the argument.

### The power-of-two length hypothesis has content {#lwtr-counterexample}

The theorem fails for individual factors if one simply allows arbitrary Littlewood lengths. Set

\[
A=X^3-2X^2+X-1,\qquad B=X^3+X^2-1.
\]

Direct expansion gives

\[
AB=X^6-X^5-X^4-X^3+X^2-X+1,
\tag{LWTR14}
\]

a Littlewood polynomial of length seven. The monic cubic \(A\) has no rational root, since its only possible rational roots are \(1\) and \(-1\), and \(A(1)=-1\), \(A(-1)=-5\). It is irreducible and nonreciprocal. Nevertheless,

\[
A(X^2)=(X^3-X-1)(X^3-X+1).
\tag{LWTR15}
\]

Thus even rational irreducibility after substitution can fail outside the stated length hypothesis.

### A simultaneous probability corollary {#lwtr-probability}

Choose the \(n+1\) coefficients of a degree-\(n\) Littlewood polynomial independently and uniformly from \(\{1,-1\}\).

**Corollary LWTR-C.** There is an absolute constant \(c>0\) such that, for every \(k\ge2\) and \(n=2^k-1\),

\[
\mathbb P\!\left(
f(X^r)\text{ is irreducible over }\mathbb Q^{\mathrm{tr}}
\text{ for every }r\ge1
\right)
\ge 1-n^{-c}.
\tag{LWTR16}
\]

In fact, for these degrees the event inside (LWTR16) is exactly the event that \(f\) is irreducible over \(\mathbb Q\).

**Proof.** Theorem 1.2 of Bary-Soroker–Hokken–Kozma–Poonen, [*Irreducibility of Littlewood polynomials of special degrees*](https://math.mit.edu/~poonen/papers/littlewood.pdf), gives \(\mathbb P(f\text{ irreducible over }\mathbb Q)\ge1-n^{-c}\) for \(n=2^k-1\). Their Remark 1.4 explains the choice of an absolute \(c\) covering the small degrees as well.

Here \(n\) is odd and at least three. An irreducible \(f\) cannot be reciprocal: \(f^*=f\) would force \(f(-1)=0\), and \(f^*=-f\) would force \(f(1)=0\); these are the only possible scalar proportionalities since reversal is an involution. Theorem LWTR, with \(A=f\), therefore proves every assertion in the event simultaneously. Conversely, that event implies rational irreducibility by taking \(r=1\). This proves both claims. \(\square\)

The exponent \(c\) is the unspecified absolute constant from the cited probabilistic theorem. The passage to all input powers and all totally real fields is deterministic, so it requires no union bound and introduces no additional probability loss.

### Attribution and scope {#lwtr-attribution}

The Hasse derivative criterion and the quoted random-polynomial estimate are the external inputs identified above; the support equality, trace descent, and reduced-denominator arguments are supplied in full. Filaseta's [1999 paper, Theorem 3 and Lemma 3](https://people.math.sc.edu/filaseta/papers/factorpaper.pdf), is a substantive predecessor for the autocorrelation and substitution method in the Newman setting. The characteristic-two lemma supplies the support argument for the Littlewood signs considered here.

This theorem preserves irreducibility of already identified nonreciprocal factors. Determining the rational base factorization of an arbitrary Littlewood polynomial, or the Galois group of its splitting field, remains a separate question. Applications to a named family must establish the theorem's base-factor hypotheses for that family.

**Acknowledgement.** This work was prepared with the support of the Morningside Center of Mathematics, Chinese Academy of Sciences. Research and verification were assisted by AI. The complete arguments are provided for mathematical scrutiny.
