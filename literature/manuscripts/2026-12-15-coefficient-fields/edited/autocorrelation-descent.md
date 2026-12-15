## The shared autocorrelation descent method {#acd-overview}

This guide explains the common algebra behind three factor-preservation theorems. Their coefficient hypotheses differ, and those differences determine the field over which the conclusion holds. The complete family results and their dedicated proofs are linked first.

### Read the family result before the common method {#acd-reading-guide}

| Family or direction | Start here | Further proof |
| --- | --- | --- |
| Rudin–Shapiro, every level and input power | [Factorization over the three coefficient fields](rudin-shapiro-fields.html) | [Rational base theorem](rudin-shapiro-rational-proof.html), [Gaussian classification](rudin-shapiro-gaussian.html), and [root-field arithmetic](rudin-shapiro-arithmetic.html) |
| Dyadic Littlewood polynomials | [Nonreciprocal factors over totally real fields](littlewood-totally-real-factors.html) | Characteristic-two support, trace equality, the length-seven boundary, and the simultaneous probability corollary |
| Newman polynomials of arbitrary degree and support | [Rational nonreciprocal factors over totally real and CM fields](newman-cm-factors.html) | The common-phase argument and the consequence over \(\mathbb Q^{\mathrm{tr}}(i)\) |
| Prime-power phase alphabets | [Hermitian factor preservation over a field with a stable prime](prime-power-phase-cm.html) | The residue-field involution and the precise coefficient-extension boundary |

The common method transports information about already identified irreducible factors. A family-specific base factorization, such as the rational Rudin–Shapiro theorem, supplies the input for that family.

### Reversal, autocorrelation, and an integral factor swap {#acd-factor-swap}

Let \(K\) be totally real with the identity involution, or CM with its canonical complex conjugation. For a polynomial with nonzero endpoints, define

\[
U^\dagger(X)=X^{\deg U}\overline{U(1/X)}.
\]

This is ordinary reversal \(U^*\) in the totally real case. It satisfies
\((UV)^\dagger=U^\dagger V^\dagger\) and
\((U^\dagger)^\dagger=U\).
The coefficient of \(X^{\deg U}\) in \(UU^\dagger\) is
\(\sum_j u_j\bar u_j\); its other coefficients record the corresponding shifted coefficient products. A polynomial \(G\) with \(GG^\dagger=FF^\dagger\) is called an integral autocorrelation mate when its coefficients are algebraic integers.

Suppose \(F\in\mathcal O_K[X]\) is monic with unit constant coefficient, and a monic polynomial \(V\in K[X]\) divides \(F(X^r)\). Both \(V\) and \(F(X^r)/V\) have algebraic-integer coefficients and unit constant terms. Indeed, their coefficients are symmetric functions of integral roots, and their constant terms multiply to a unit. The factor swap

\[
G=\frac{F(X^r)}{V}\,V^\dagger
\tag{ACD1}
\]

is therefore integral and satisfies

\[
GG^\dagger=F(X^r)F^\dagger(X^r).
\tag{ACD2}
\]

Thus a hypothetical factor produces a mate to which a coefficient-rigidity theorem can be applied. In the three settings below, a leading sign or root of unity can be divided out without changing \(FF^\dagger\), so monic normalization is available.

### The three distinct sources of rigidity {#acd-hypotheses}

For each alphabet below, put \(N=\sum_j f_j\bar f_j\). This is the number of nonzero coefficients of \(F\), although only the dense phase and Littlewood cases have \(\deg F=N-1\). If \(G\) satisfies (ACD2), its central coefficient gives \(\sum_jg_j\bar g_j=N\). For \(a\in\mathcal O_K\setminus\{0\}\) and \(d=[K:\mathbb Q]\),

\[
\frac1d\operatorname{Tr}_{K/\mathbb Q}(a\bar a)
=\frac1d\sum_{\sigma:K\hookrightarrow\mathbb C}|\sigma(a)|^2
\ge\left|\operatorname{Norm}_{K/\mathbb Q}(a)\right|^{2/d}
\ge1.
\tag{ACD3}
\]

Consequently \(G\) has at most \(N\) nonzero coefficients. The next step depends on the input.

| Input and coefficient fields | Additional argument | Exact mate conclusion |
| --- | --- | --- |
| \(F\in\mathbb Z[X]\) Littlewood of length \(2^k\); target \(K\) any totally real field | Reduction at any prime above two and the characteristic-two support lemma force all \(N\) grid positions to survive | \(G=H(X^r)\), where \(H\) is a rational Littlewood polynomial and \(HH^*=FF^*\) |
| \(F\in\mathbb Z[X]\) Newman, \(F(0)=1\); target \(K\) any totally real or CM field | Evaluation at one and equality in Cauchy's inequality force all nonzero coefficients of \(G\) to equal one common scalar; positivity then forces the exponent grid | \(G=uH(X^r)\), where \(H\) is rational Newman, \(u\bar u=1\), and \(HH^*=FF^*\) |
| \(F\in K[X]\) dense of length \(p^k\), with coefficients roots of unity of \(p\)-power order; \(K\) totally real or CM with a conjugation-stable prime \(\mathfrak p\) above \(p\) | Reduction at \(\mathfrak p\) is compatible with its induced residue-field involution; the finite-field support theorem forces all \(N\) grid positions | \(G=H(X^r)\), with \(H\in\mathcal O_K[X]\), \(HH^\dagger=FF^\dagger\), and root-of-unity coefficients in one coset of the full \(p\)-primary roots of unity of \(K\) |

In the first and third cases, the lower support bound makes (ACD3) an equality for every surviving coefficient. All its conjugates then have modulus one. This gives rational signs in a totally real field and roots of unity in a CM field. The [Littlewood proof](littlewood-totally-real-factors.html#lwtr-support) and the [phase proof](prime-power-phase-cm.html#prime-power-phase-cm-support) supply their respective support lemmas in full.

In the Newman case, \(F(1)=N\) and (ACD2) give
\(|G(1)|^2=N^2\). If \(s\) is the support size, Cauchy's inequality gives \(N^2\le sN\), while (ACD3) gives \(s\le N\). Equality forces one common coefficient \(u\). Removing \(u\) produces a polynomial with coefficients zero and one; its autocorrelation has no cancellations, so each support exponent is divisible by \(r\). This [common-phase argument](newman-cm-factors.html#nwcm-common-phase) uses no prime ideal.

For the phase theorem, the condition \(\bar{\mathfrak p}=\mathfrak p\) makes conjugation descend to one residue field. The induced involution may be nontrivial. This hypothesis belongs to that reduction argument; it is not a condition in the Newman theorem.

### A common reduced-denominator proposition {#acd-denominator-proposition}

**Proposition ACD.** Let \(B\subseteq K\) be number fields with compatible involutions, with \(B\) stable under the involution of \(K\). Let \(F\in\mathcal O_B[X]\) be monic with unit constant coefficient. Fix \(r\ge1\), and assume that every integral mate in (ACD2) has the form

\[
G=uH(X^r),\qquad u\in K^\times,\qquad H\in B[X].
\tag{ACD4}
\]

If \(A\in B[X]\) is a nonconstant irreducible factor of \(F\) and \(A^\dagger\) is not proportional to \(A\), then \(A(X^r)\) is irreducible over \(K\).

**Proof.** Normalize \(A\) to be monic, and suppose that a proper nonconstant monic \(V\in K[X]\) divides \(A(X^r)\). The integral factor swap (ACD1) and (ACD4) give

\[
\frac{V^\dagger}{V}
=u\,\frac{H(X^r)}{F(X^r)}.
\tag{ACD5}
\]

Irreducibility and non-Hermitian reciprocity imply \(\gcd(A,A^\dagger)=1\) over \(B\). Their Bézout identity persists over \(K\) and after substitution. As \(V\mid A(X^r)\) and \(V^\dagger\mid A^\dagger(X^r)\), the left side of (ACD5) is reduced.

Write \(H(T)/F(T)=b(T)/c(T)\) in lowest terms over \(B\), with \(c\) monic. A Bézout identity shows that \(b(X^r)\) and \(c(X^r)\) remain coprime over \(K\); multiplication by the nonzero scalar \(u\) does not change this. Uniqueness of the monic reduced denominator in \(K(X)\) gives \(V=c(X^r)\).

The divisibility \(c(X^r)\mid A(X^r)\) implies \(c\mid A\): substitute into the remainder identity for division of \(A\) by \(c\), and a nonzero remainder would have smaller degree than its divisor. Since \(V\) is proper and nonconstant, \(0<\deg c<\deg A\), contradicting irreducibility over \(B\). \(\square\)

For Littlewood and Newman factors, take \(B=\mathbb Q\), with the target fields \(K\) specified in the table. For the phase theorem, take \(B=K\); its factors must already be irreducible over that coefficient field. Additional coefficient-extension statements require the separate hypotheses in the [phase extension section](prime-power-phase-cm.html#prime-power-phase-cm-extension).

### What the method supplies to a family {#acd-family-boundary}

Once a family proof identifies its eligible base factors, the proposition treats every input power simultaneously. For Rudin–Shapiro, the [rational base theorem](rudin-shapiro-rational-proof.html) and [Gaussian classification](rudin-shapiro-gaussian.html) provide those factors over their respective fields. The exceptional Gaussian splitting at level three illustrates why the starting coefficient field must be specified.

The method proves irreducibility preservation and, in the dedicated notes, exact mate classifications. A complete splitting-field Galois group requires additional information. Root-field linear disjointness in the Littlewood and Newman theorems has the precise single-root meaning proved there.

Filaseta's [*On the factorization of polynomials with small Euclidean norm*](https://people.math.sc.edu/filaseta/papers/factorpaper.pdf), Theorem 3 and Lemma 3, is a substantive predecessor for the autocorrelation and positivity mechanism. The dedicated notes also credit Schinzel's earlier totally real and CM trinomial theorem and the classical Hasse derivative criterion. No historical priority is inferred from this common presentation.

**Acknowledgement.** This work was prepared with the support of the Morningside Center of Mathematics, Chinese Academy of Sciences. Research and verification were assisted by AI.
