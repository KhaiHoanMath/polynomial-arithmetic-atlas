# A totally real extension of the Newman composition argument

Research supplement, 15 December 2026 in the user's timezone. This records a complete consequence of Filaseta's autocorrelation method, with a trace argument for extension of the coefficient field. It makes no claim of historical priority and does not assert completion of a new original catalogue row.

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

For a nonzero algebraic integer \(a\in L\), each conjugate is real, and the arithmetic–geometric mean inequality gives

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

Reference: Michael Filaseta, *On the factorization of polynomials with small Euclidean norm*, in *Number Theory in Progress*, Vol. 1 (1999), 143–163, DOI [10.1515/9783110285581.143](https://doi.org/10.1515/9783110285581.143); [author's full text](https://people.math.sc.edu/filaseta/papers/factorpaper.pdf).

There is also an earlier extension-field precedent for trinomials. A. Schinzel, *On the product of the conjugates outside the unit circle of an algebraic number*, *Acta Arithmetica* **24** (1973), 385–399, **Corollary 2 on printed page 387**, proves that the nonconstant remainder of \(X^n+\varepsilon X^m+\eta\), after its largest cyclotomic factor is removed, is irreducible over every totally real or CM field \(K\), with \(n>m>0\) and \(\varepsilon,\eta\in\{1,-1\}\). Its exception is precisely \(\sqrt5\in K\) and the form \(X^{2m}\pm X^m-1\), which splits into the two golden-ratio binomials. [Primary journal scan](https://matwbn.icm.edu.pl/ksiazki/aa/aa24/aa2445.pdf). Thus the totally real assertion for Newman trinomials already has a classical antecedent. This note proves the general Newman-factor statement and makes no priority claim.

The theorem does not say that a reciprocal irreducible factor remains irreducible under substitution or under totally real extension. For example, \(X^2+3X+1\) is reciprocal and splits over the totally real field \(\mathbb Q(\sqrt5)\); this example illustrates the field-theoretic distinction, without asserting that this particular polynomial is a Newman factor. No unit-circle hypothesis is used in the theorem or its proof.
