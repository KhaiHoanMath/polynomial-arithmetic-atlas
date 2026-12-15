## Newman factors over totally real and CM fields {#nwcm-factors}

Research note, 15 December 2026. Each rational nonreciprocal irreducible factor of a Newman polynomial remains irreducible after every positive monomial substitution over every totally real or CM number field. The proof extends the autocorrelation and positivity method of Filaseta by a trace estimate and the equality case of the complex Cauchy inequality. It imposes no restriction on the degree, the number of terms, or primes in the coefficient field. No historical priority is claimed.

### Statement and field conventions {#nwcm-statement}

A Newman polynomial is a polynomial \(F\in\mathbb Z[X]\) with coefficients in \(\{0,1\}\) and \(F(0)=1\). In particular, its leading coefficient is one. For any polynomial \(U\) with nonzero constant coefficient, put

\[
U^*(X)=X^{\deg U}U(1/X).
\]

A nonconstant rational irreducible polynomial \(A\) is nonreciprocal if \(A^*\) is not a nonzero scalar multiple of \(A\).

A CM number field is a totally imaginary quadratic extension \(K\) of a totally real field \(K^+\). Its nontrivial \(K^+\)-automorphism is denoted by \(a\mapsto\bar a\). For every embedding \(\sigma:K\hookrightarrow\mathbb C\),

\[
\sigma(\bar a)=\overline{\sigma(a)}.
\tag{NWCM1}
\]

Indeed, complex conjugation fixes the real image of \(K^+\) and is the nontrivial automorphism of its imaginary quadratic extension \(\sigma(K)\). For a totally real field \(K\), we use the same notation with \(\bar a=a\); then (NWCM1) also holds. Define Hermitian reversal by

\[
U^\dagger(X)=X^{\deg U}\overline{U(1/X)}.
\]

It is multiplicative and involutive for polynomials with nonzero endpoints, and \(F^\dagger=F^*\) for rational \(F\).

**Theorem NWCM.** Let \(F\) be a Newman polynomial, and let \(A\in\mathbb Q[X]\) be a nonconstant, nonreciprocal irreducible factor of \(F\). For every integer \(r\ge1\),

\[
A(X^r)\ \text{is irreducible over every totally real or CM number field }K.
\tag{NWCM2}
\]

It is also irreducible over \(\mathbb Q^{\mathrm{tr}}(i)\), and hence over \(\mathbb Q^{\mathrm{tr}}\), where \(\mathbb Q^{\mathrm{tr}}\) denotes the field of all totally real algebraic numbers.

The constant polynomial \(F=1\) has no eligible factor, so its case is vacuous. An arbitrary Newman polynomial need not itself be irreducible; the hypothesis identifies the rational factors to which the theorem applies.

### Trace and equality force one common phase {#nwcm-common-phase}

Let \(\mathcal O_K\) be the ring of integers of one of the fields \(K\) above, put \(D=\deg F\), and let

\[
N=F(1),
\]

the number of nonzero coefficients of \(F\).

**Lemma NWCM-A.** If \(G\in\mathcal O_K[X]\) satisfies

\[
GG^\dagger=F(X^r)F^*(X^r),
\tag{NWCM3}
\]

then there exist a Newman polynomial \(H\in\mathbb Z[X]\) of degree \(D\) and an algebraic integer \(u\in K\) such that

\[
G(X)=uH(X^r),\qquad
u\bar u=1,\qquad HH^*=FF^*.
\tag{NWCM4}
\]

The scalar \(u\) is a root of unity in \(K\); if \(K\) is totally real, \(u\in\{1,-1\}\). Conversely, every such \(H\) and \(u\) gives an integral mate in (NWCM3).

**Proof.** The constant coefficient of (NWCM3) is one. Hence the endpoints of \(G\) are units and \(\deg G=rD\). The central coefficient and evaluation at \(X=1\) give, respectively,

\[
\sum_j g_j\bar g_j=N,\qquad
G(1)\overline{G(1)}=N^2.
\tag{NWCM5}
\]

For each nonzero \(a\in\mathcal O_K\), put \(d=[K:\mathbb Q]\). By (NWCM1) and the arithmetic–geometric mean inequality,

\[
\begin{aligned}
\frac1d\operatorname{Tr}_{K/\mathbb Q}(a\bar a)
&=\frac1d\sum_{\sigma:K\hookrightarrow\mathbb C}|\sigma(a)|^2\\
&\ge
\left|\operatorname{Norm}_{K/\mathbb Q}(a)\right|^{2/d}
\ge1.
\end{aligned}
\tag{NWCM6}
\]

The norm is a nonzero rational integer. If \(s\) coefficients of \(G\) are nonzero, taking traces of the first identity in (NWCM5) gives \(s\le N\).

Fix any embedding \(K\hookrightarrow\mathbb C\) and view the coefficients in that embedding. The second identity in (NWCM5) and the complex Cauchy inequality give the reverse bound:

\[
N^2
=\left|\sum_{g_j\ne0}g_j\right|^2
\le s\sum_j|g_j|^2
=sN.
\tag{NWCM7}
\]

Thus \(s=N\), and equality holds in Cauchy's inequality. Equality for the vectors \((g_j)_{g_j\ne0}\) and \((1)_{g_j\ne0}\) means that all nonzero coefficients are equal. Since the embedding is injective, they equal one element \(u\in\mathcal O_K\). The first identity in (NWCM5) now gives \(u\bar u=1\).

Consequently \(G=uC\), where \(C\in\mathbb Z[X]\) has coefficients in \(\{0,1\}\), and its constant and leading coefficients are both one. Canceling \(u\bar u=1\) in (NWCM3) gives

\[
CC^*=F(X^r)F^*(X^r).
\tag{NWCM8}
\]

Every exponent on the right is divisible by \(r\). If \(X^j\) occurs in \(C\), its product with the constant term one of \(C^*\) contributes positively to the coefficient of \(X^j\) in \(CC^*\). All other contributions are nonnegative. That coefficient cannot vanish, so \(r\mid j\). It follows that \(C=H(X^r)\) for a Newman polynomial \(H\) of degree \(D\). Injectivity of substitution in (NWCM8) gives \(HH^*=FF^*\), establishing (NWCM4).

For completeness, \(u\) is a root of unity. Applying (NWCM1) to \(u\bar u=1\) shows that every rational conjugate of \(u\) has absolute value one. The monic polynomials obtained from the conjugates of \(u^m\), for positive integers \(m\), have integer coefficients, bounded degree, and bounded coefficients. Only finitely many such polynomials exist. Their combined set of roots is finite, so two positive powers of \(u\) coincide. If \(K\) is totally real, the simpler identity \(u^2=1\) already gives \(u=\pm1\).

The converse follows directly by substituting into (NWCM3). \(\square\)

Thus a normalized integral mate with \(G(0)=1\) already has rational coefficients, and every input-power mate is obtained by substitution from a base mate. The argument uses the value at one and positivity of the coefficients after removing the common phase. No prime above two, or above any other rational prime, is chosen.

### A reversed factor has a rational reduced denominator {#nwcm-denominators}

**Proof of Theorem NWCM over a number field.** Normalize \(A\) to be monic. Since it divides the monic integer polynomial \(F\), it lies in \(\mathbb Z[X]\), and its constant coefficient is \(1\) or \(-1\).

Suppose that \(A(X^r)\) has a monic proper nonconstant divisor \(V\in K[X]\). Its coefficients are algebraic integers: they are elementary symmetric functions of a subset of the roots of a monic integer polynomial. The same is true of \(F(X^r)/V\). Both polynomials therefore lie in \(\mathcal O_K[X]\). Their constant coefficients are units, because their product has constant coefficient \(F(0)=1\).

Set

\[
G=\frac{F(X^r)}{V}\,V^\dagger\in\mathcal O_K[X].
\]

The multiplicativity and involutivity of Hermitian reversal show that

\[
GG^\dagger=F(X^r)F^*(X^r).
\]

Lemma NWCM-A gives \(G=uH(X^r)\), with \(H\) a rational Newman polynomial and \(u\ne0\). Hence

\[
\frac{V^\dagger}{V}
=u\,\frac{H(X^r)}{F(X^r)}.
\tag{NWCM9}
\]

Since \(A\) is rationally irreducible and nonreciprocal,

\[
\gcd(A,A^*)=1\quad\text{in }\mathbb Q[X].
\tag{NWCM10}
\]

A rational Bézout identity for these polynomials remains valid over \(K\) and after \(X\mapsto X^r\). Moreover, \(A^\dagger=A^*\), so

\[
V\mid A(X^r),\qquad V^\dagger\mid A^*(X^r).
\]

It follows that \(\gcd(V,V^\dagger)=1\). This step uses rational nonreciprocity and does not assume that \(A\) remains irreducible over \(K\).

Reduce \(H(T)/F(T)\) over \(\mathbb Q\), writing

\[
\frac{H(T)}{F(T)}=\frac{b(T)}{c(T)},\qquad
b,c\in\mathbb Q[T],\qquad
c\ \text{monic},\qquad \gcd(b,c)=1.
\tag{NWCM11}
\]

Substitution preserves coprimality, again by a Bézout identity. Multiplication of the numerator by \(u\in K^\times\) does not affect it. Thus both sides of (NWCM9) are reduced fractions in \(K(X)\), with monic denominators \(V\) and \(c(X^r)\). Uniqueness of the monic reduced denominator forces

\[
V=c(X^r).
\tag{NWCM12}
\]

The divisibility \(c(X^r)\mid A(X^r)\) descends to \(c\mid A\) in \(\mathbb Q[T]\): substitute into the polynomial-division identity \(A=qc+s\), \(\deg s<\deg c\), and compare degrees of a possible nonzero remainder. Since \(V\) is proper and nonconstant, \(0<\deg c<\deg A\). This contradicts the rational irreducibility of \(A\) and proves (NWCM2). \(\square\)

The use of integral coefficients here does not require a unique factorization property for \(\mathcal O_K\). Factorization and reduced denominators are used in \(K[X]\), which is a polynomial ring over a field.

### The union field and root-field consequence {#nwcm-union-field}

Every finite set of elements of \(\mathbb Q^{\mathrm{tr}}(i)\) lies in \(L(i)\) for some finite totally real number field \(L\): write each element as \(a+bi\), with \(a,b\in\mathbb Q^{\mathrm{tr}}\), and take the compositum of the finitely many fields generated by these coefficients. The field \(L(i)\) is CM. A factorization of \(A(X^r)\) over \(\mathbb Q^{\mathrm{tr}}(i)\) would use finitely many coefficients and would therefore occur over such an \(L(i)\), contradicting (NWCM2). This proves the union-field assertion.

If \(\alpha\) is a root of \(A(X^r)\), irreducibility over each of the fields \(K\) in the theorem gives

\[
[K(\alpha):K]=[\mathbb Q(\alpha):\mathbb Q].
\]

Thus \(\mathbb Q(\alpha)\) and \(K\) are linearly disjoint over \(\mathbb Q\). This is a statement about a single root field. It does not identify the Galois group of the splitting field or assert linear disjointness of that splitting field.

### Reciprocal factors require separate analysis {#nwcm-reciprocal-boundary}

The nonreciprocity hypothesis cannot be removed, even within the Newman class. For example,

\[
\Phi_5(X)=X^4+X^3+X^2+X+1
\]

is reciprocal and irreducible over \(\mathbb Q\), as follows from Eisenstein's criterion at five applied to \(\Phi_5(X+1)\). Over the totally real field \(\mathbb Q(\sqrt5)\),

\[
\Phi_5(X)=
\left(X^2+\frac{1+\sqrt5}{2}X+1\right)
\left(X^2+\frac{1-\sqrt5}{2}X+1\right).
\tag{NWCM13}
\]

The theorem supplies a preservation result for the nonreciprocal rational factors of an arbitrary Newman polynomial. Its rational base factorization and the behavior of its reciprocal factors remain distinct tasks. It does not determine a general Galois group for Newman polynomials.

### Primary literature and attribution {#nwcm-literature}

Michael Filaseta, [*On the factorization of polynomials with small Euclidean norm*](https://people.math.sc.edu/filaseta/papers/factorpaper.pdf), in *Number Theory in Progress*, volume 1 (1999), 143–163, [DOI 10.1515/9783110285581.143](https://doi.org/10.1515/9783110285581.143), provides the central methodological predecessor. Theorem 3 states the rational all-input-power result when the Newman polynomial itself is irreducible and nonreciprocal. Lemma 3 and the proof of Theorem 3 use coefficient norm, evaluation at one, and positivity to descend the exponent support of integral autocorrelation mates. The present proof retains that mechanism, adds the trace and common-phase argument over the indicated fields, and uses reduced denominators to treat an individual rational factor.

An earlier coefficient-field theorem already covers the trinomial subclass. A. Schinzel, [*On the product of the conjugates outside the unit circle of an algebraic number*](https://matwbn.icm.edu.pl/ksiazki/aa/aa24/aa2445.pdf), *Acta Arithmetica* **24** (1973), 385–399, [DOI 10.4064/AA-24-4-385-399](https://doi.org/10.4064/AA-24-4-385-399), Corollary 2 on printed page 387, treats

\[
X^n+\varepsilon X^m+\eta,\qquad
n>m>0,\qquad \varepsilon,\eta\in\{1,-1\},
\]

over totally real and CM fields \(K\). After removal of the largest cyclotomic factor, the nonconstant remainder is irreducible, except when \(\sqrt5\in K\) and the trinomial is \(X^{2m}\pm X^m-1\). The exceptional factorization is

\[
X^{2m}+\varepsilon X^m-1
=\left(X^m+\frac{\varepsilon+\sqrt5}{2}\right)
 \left(X^m+\frac{\varepsilon-\sqrt5}{2}\right).
\]

In particular, the coefficient-field assertion for Newman trinomials has this classical antecedent. The original journal scan was checked directly: its general exponents are \(n,m\), and the relation \(n=2m\) belongs to the exception. These precedents prevent a claim that the entire coefficient-field phenomenon originates in the present note.

The proof above is complete for the stated Newman-factor scope. Its lack of a restriction on the coefficient field's primes follows from the trace/Cauchy argument itself and is separate from any prime-power phase-alphabet theorem.

**Acknowledgement.** This work was prepared with the support of the Morningside Center of Mathematics, Chinese Academy of Sciences. Research and verification were assisted by AI. The complete arguments are provided for mathematical scrutiny.
