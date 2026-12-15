## Prime-power phase descent over CM fields {#prime-power-phase-cm-scope}

The polynomial length and coefficient orders in this theorem use the same prime. The theorem describes preservation of individual irreducible factors and Hermitian autocorrelation under every input power. It applies over the stated coefficient field; determining the base factors of an arbitrary polynomial in the alphabet is a separate problem.

### Statement and coefficient-field hypotheses {#prime-power-phase-cm-statement}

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

The prime-power cyclotomic fields are special cases, with the rational case \(\mathbb Q(\zeta_2)=\mathbb Q\) using the identity involution; the details are given below. The residue field in the more general statement need not be \(\mathbb F_p\), and its induced conjugation need not be trivial.

### The finite-field support theorem with an involution {#prime-power-phase-cm-support}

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

### Trace equality and reduction {#prime-power-phase-cm-trace}

For a nonzero algebraic integer \(a\in K\), every embedding satisfies

\[
\tau(a\bar a)=|\tau(a)|^2>0.
\]

This is the defining compatibility of canonical conjugation in a CM field; it also holds in a totally real field with the identity involution. The product of these positive numbers is the positive integer \(\operatorname{Norm}_{K/\mathbb Q}(a)^2\). Hence, with \(d=[K:\mathbb Q]\),

\[
\operatorname{Tr}_{K/\mathbb Q}(a\bar a)\ge d.
\]

If \(G\) is an integral mate, its middle coefficient gives \(\sum_i g_i\bar g_i=N\), and its endpoint product is a root of unity. Its endpoints are thus units, and tracing the middle coefficient bounds its support size by \(N\).

Every \(p\)-power root of unity reduces to one in a residue field of characteristic \(p\). Because \(\mathfrak p\) is stable, conjugation induces an involution \(\sigma\) of \(L=\mathcal O_K/\mathfrak p\). Reduction preserves both endpoint degrees and gives exactly the [finite-field identity](#prime-power-phase-cm-support). Its conclusion forces \(N\) nonzero coefficients at exponents \(0,r,\ldots,rD\), exhausting the trace bound. Thus \(G=H(X^r)\), and cancellation of the input substitution proves the mate identity for \(H\).

Equality in the trace bound forces every surviving coefficient to have all conjugates of modulus one. By Kronecker's theorem each is a root of unity. Since their reductions are the same scalar \(c\), their pairwise ratios belong to the kernel of reduction on the finite group of roots of unity in \(K\). That kernel is the \(p\)-primary subgroup: if a root of unity of order coprime to \(p\) reduced to one, reduction of \(1+X+\cdots+X^{m-1}\) at one would give the nonzero residue of \(m\). Thus every mate's coefficients lie in a common coset of the \(p\)-power roots of unity contained in \(K\).

### Preservation of irreducible and Hermitian-reciprocal factors {#prime-power-phase-cm-factor-consequences}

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

### Scope of the field hypotheses {#prime-power-phase-cm-boundary}

The stability \(\bar{\mathfrak p}=\mathfrak p\) is used essentially in this proof: it makes reduction compatible with the Hermitian reciprocal. When conjugation exchanges two distinct primes, the product involves reductions at different primes, and equality of multiplicities at one no longer follows. No assertion is made here in that case.

The trace argument also explains why arbitrary number fields with arbitrary involutions cannot simply replace the CM or totally real hypothesis: positivity at every embedding is a required input.



### Cyclotomic fields, the Gaussian alphabet, and the rational case {#prime-power-phase-cm-cyclotomic}

Let \(s\ge1\), let \(K=\mathbb Q(\zeta_{p^s})\), and assume that the coefficients of \(F\) lie in \(\mu_{p^s}\). When \(p^s>2\), the field \(K\) is CM. Its ring of integers is \(\mathbb Z[\zeta_{p^s}]\), and it has a unique prime above \(p\), generated by \(1-\zeta_{p^s}\). The residue field is \(\mathbb F_p\), with trivial induced conjugation, and every coefficient of \(F\) reduces to one. Thus all the conclusions above apply at every length \(p^k\) and every exponent \(r\ge1\); the exponents \(s\) and \(k\) are independent.

When \(p=2\) and \(s=1\), the field is \(\mathbb Q\), the ring of integers is \(\mathbb Z\), and the prime is \((2)\). This is the totally real identity-involution case, with alphabet \(\{1,-1\}\). It is included by the theorem without calling \(\mathbb Q\) a CM field.

For odd \(p\), the full group of roots of unity in \(K\) is \(\mu_{2p^s}\). A mate's coefficients lie in one of the two common cosets \(\mu_{p^s}\) and \(-\mu_{p^s}\). For \(p=2\), the full group is already \(\mu_{2^s}\). In particular, \(K=\mathbb Q(i)\), \(p=2\), \(s=2\) gives the Gaussian alphabet \(\{1,-1,i,-i\}\), at every power-of-two length. It supplies the all-input-power step in the [Gaussian Rudin–Shapiro classification](rudin-shapiro-gaussian.html#rudin-shapiro-gaussian-all-powers).

For a general CM field, the conclusion is the common coset of the full \(p\)-primary subgroup of its roots of unity stated above. If the field contains larger \(p\)-power roots than those used in the input coefficients, the proof does not restrict a mate to an arbitrarily smaller chosen alphabet.

### Coefficient extension and its boundary {#prime-power-phase-cm-extension}

The preservation theorem starts with a factor already irreducible over \(K\). It does not assert that a rationally irreducible factor remains irreducible after every CM extension. The exceptional Rudin–Shapiro residual

\[
F_3=(X^3-X^2+X)^2+1
=(X^3-X^2+X+i)(X^3-X^2+X-i)
\]

is an explicit boundary: it is rationally irreducible, but splits over \(\mathbb Q(i)\). Its two Gaussian factors are the factors to which the theorem over \(\mathbb Q(i)\) applies.

A separate extension-field consequence is valid when \(L/K\) is a compatible CM extension, \(L\) has a conjugation-stable prime above \(p\), and every root of unity in \(L\) already belongs to \(K\). An integral mate over \(L\) then has all coefficients in \(K\), by the trace and support theorem. For a non-Hermitian-reciprocal irreducible \(A\in K[X]\), the reduced-denominator argument above descends a hypothetical factor over \(L\) to a proper factor of \(A\) over \(K\). Thus \(A(X^r)\) remains irreducible over \(L\) under these additional hypotheses.

### Sources and attribution {#prime-power-phase-cm-sources}

The proof was supplied by **Khai-Hoan Nguyen-Dang**, *Phase descent over CM fields with a stable prime*, 15 December 2026. This edition keeps the nontrivial residue involution, the common-coset conclusion, and the coefficient-field boundary explicit.

Hasse derivatives and their interpretation of repeated-root multiplicities are classical; see Guy Castagnoli, James L. Massey, Philipp A. Schoeller and Niklaus von Seemann, [*On repeated-root cyclic codes*](https://www.isiweb.ee.ethz.ch/papers/arch/gcasta-mass-inspec-1991-1.pdf), IEEE Transactions on Information Theory **37** (1991), 337–342, Section II. The support equality and reciprocal-product argument needed here are proved in full above. Standard cyclotomic ring-of-integers and ramification facts are recorded in James S. Milne, [*Algebraic Number Theory*](https://www.jmilne.org/math/CourseNotes/ANT.pdf), Chapter 6.

Support of the **Morningside Center of Mathematics, Chinese Academy of Sciences**, is gratefully acknowledged.
