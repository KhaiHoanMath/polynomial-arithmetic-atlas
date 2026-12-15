# Independent audit of prime-power phase dilation

Audit date: 15 December 2026 in the user's timezone.

Audited source: `research/round3/sparse/prime_phase_dilation.md`, including the extension to the alphabet \(\mu_{p^s}\) over \(K=\mathbb Q(\zeta_{p^s})\).

**Conclusion.** The support theorem, integral Hermitian mate bijection, and strong irreducibility of every non-Hermitian-reciprocal irreducible factor are correct. The extension from \(s=1\) to every \(s\ge1\) is valid. No mathematical blocker was found. The proof does not require unique factorization in the ring of integers. The details checked below also yield a reciprocal-factor preservation statement parallel to the binary theorem.

## 1. Characteristic-\(p\) support theorem

Let \(N=p^k\), \(D=N-1\), and write \(r=qm\), where \(q=p^a\) and \(p\nmid m\). For a polynomial with nonzero endpoints, ordinary reversal preserves its multiplicity at \(1\). Consequently,

\[
GG^*=(X^r-1)^{2D}
\quad\Longrightarrow\quad
\operatorname{ord}_{X=1}G=qD.
\]

This is an equality of integer multiplicities, including in characteristic two; it does not divide a field element by two.

The remainder of \(G\) modulo \(X^{qN}-1=(X-1)^{qN}\) is nonzero, has multiplicity exactly \(qD\) at \(1\), and therefore has the form

\[
R=(X-1)^{qD}B
=\left(\sum_{j=0}^{D}X^{qj}\right)B,
\qquad \deg B<q.
\]

The identity holds for odd \(p\) as well: \((Y-1)^{N-1}=(Y^N-1)/(Y-1)=\sum_{j=0}^{N-1}Y^j\) in characteristic \(p\). The translates of \(B\) occupy disjoint blocks, so \(\operatorname{wt}(R)=N\operatorname{wt}(B)\). Reduction modulo \(X^{qN}-1\) cannot increase support size. The assumed weight bound thus forces \(B=cX^b\), and all weight inequalities are equalities.

Equality of support sizes has the needed strong consequence: no two terms of \(G\) have the same residue modulo \(qN\), since any such collision would strictly decrease the number of occupied residue classes even if their coefficients did not cancel. Hence the constant term of \(G\) survives in the remainder, forcing \(b=0\). Every exponent of \(G\) is divisible by \(q\), and after writing \(G=W(X^q)\), the support exponents of \(W\) occupy all residue classes modulo \(N\) exactly once.

For an exponent \(e_j\equiv j\pmod N\) and \(0\le i<N\), the equality

\[
\binom{e_j}{i}=\binom ji\quad\text{in characteristic }p
\]

follows by comparing coefficients below degree \(N\) in \((1+T)^{e_j}=(1+T)^j(1+T^N)^{(e_j-j)/N}\). If a nonzero root of \(W\) had multiplicity at least \(N\), its first \(N\) Hasse derivative equations would give an invertible Pascal matrix multiplied by invertible diagonal matrices, contradicting the nonzero coefficients. Thus each nonzero root of \(W\) has multiplicity at most \(D\).

The relation \(WW^*=(X^m-1)^{2D}\) now forces multiplicity exactly \(D\) at every root of \(X^m-1\), since the multiplicities at a reciprocal pair add to \(2D\), and each summand is at most \(D\). This includes self-reciprocal roots. There are no other roots. Therefore \(W=c(X^m-1)^D\), and comparison of products gives \(c^2=1\). The case \(k=0\) is immediate and causes no exception.

## 2. Trace and reduction over \(\mathbb Q(\zeta_{p^s})\)

Write \(d=[K:\mathbb Q]=\varphi(p^s)\), and let \(\mathcal O_K=\mathbb Z[\zeta_{p^s}]\). Complex conjugation commutes with every embedding of \(K\), so for nonzero \(a\in\mathcal O_K\), the \(d\) conjugates of \(a\bar a\) are positive real numbers. Their product is \(\operatorname{Norm}_{K/\mathbb Q}(a)^2\), a positive integer. Consequently

\[
\operatorname{Tr}_{K/\mathbb Q}(a\bar a)\ge d.
\]

The middle coefficient of the Hermitian autocorrelation identity is \(\sum_i g_i\bar g_i=N\). Taking its trace bounds the support of an integral mate by \(N\). The endpoint product is a root of unity, so both endpoint coefficients are algebraic-integer units. They therefore remain nonzero modulo the prime \((1-\zeta_{p^s})\), and the degree does not drop upon reduction.

That prime has residue field \(\mathbb F_p\); every coefficient of the original phase polynomial reduces to one, and conjugation acts trivially on the residue field. Thus the characteristic-\(p\) support theorem applies exactly as stated, giving \(N\) nonzero reduced coefficients at exponents \(0,r,\ldots,r(N-1)\). Since the integral mate has at most \(N\) nonzero coefficients, it has exactly this support and descends under \(X\mapsto X^r\).

There is no missing equality condition in the trace step. Each of the \(N\) surviving coefficients has trace at least \(d\), and the total is \(Nd\), so each attains equality. The arithmetic-geometric mean equality then forces all of its conjugates to have modulus one, and Kronecker's theorem makes it a root of unity. For odd \(p\), the roots of unity in \(K\) are \(\mu_{2p^s}\); their two cosets \(\mu_{p^s}\) and \(-\mu_{p^s}\) reduce respectively to \(1\) and \(-1\). The constant reduced coefficient supplied by the support theorem therefore makes the coset uniform. For \(p=2\), all roots of unity in \(K\) lie in \(\mu_{2^s}\), including \(s=1\).

## 3. Reduced-denominator proof of strong irreducibility

Normalize the phase polynomial \(F\) to be monic by a root-of-unity scalar. This leaves \(FF^\dagger\) unchanged. Its monic factors over \(K\) lie in \(\mathcal O_K[X]\), since their coefficients are integral over \(\mathcal O_K\) and \(\mathcal O_K\) is integrally closed. Their constant terms are units, because their product is the unit \(F(0)\).

Let \(A\) be a monic irreducible factor with \(A^\dagger\) not proportional to \(A\), and suppose a proper nonconstant factor \(V\) divides \(A(X^r)\). Every monic factor of \(F(X^r)\), including \(V\), is integral with unit constant term. Replacing \(V\) by \(V^\dagger\) gives the integral mate

\[
G=\frac{F(X^r)}{V}V^\dagger,
\qquad GG^\dagger=F(X^r)F^\dagger(X^r).
\]

The mate descent theorem gives \(G=H(X^r)\). Irreducibility and nonreciprocity imply \(\gcd(A,A^\dagger)=1\). A Bezout identity remains a Bezout identity after substitution, so \(\gcd(V,V^\dagger)=1\). Hence

\[
\frac{V^\dagger}{V}=\frac{H(X^r)}{F(X^r)}
\]

is in lowest terms on the left. Write \(H(Y)/F(Y)=b(Y)/c(Y)\) in lowest terms over \(K\). Again Bezout shows that \(b(X^r)\) and \(c(X^r)\) remain coprime. Uniqueness of reduced fractions implies \(V\) is a nonzero scalar times \(c(X^r)\).

Since \(c(X^r)\mid A(X^r)\), polynomial division of \(A\) by \(c\), followed by substitution, proves \(c\mid A\). The proper nonconstant factor \(V\) gives \(0<\deg c<\deg A\), contradicting irreducibility. Every step occurs in the field polynomial ring \(K[X]\); unique factorization of \(\mathcal O_K\) is irrelevant.

## 4. Additional consequence: preservation of reciprocal factors

The same descent proof gives the following companion statement.

**Corollary.** If \(C\) is an irreducible factor of \(F\) that is Hermitian reciprocal up to a scalar, then every irreducible factor of \(C(X^r)\) is Hermitian reciprocal up to a scalar, for every \(r\ge1\).

Indeed, suppose a monic non-Hermitian-reciprocal irreducible factor \(V\) divides \(C(X^r)\). Its Hermitian reversal is coprime to \(V\), so reversing \(V\) in \(F(X^r)\) and applying mate descent yields \(V=u\,c(X^r)\), with \(u\in K^\times\) and \(c\mid C\). Since \(V\) is nonconstant, irreducibility of \(C\) forces \(c\) to be a scalar multiple of \(C\). Thus \(V\) is proportional to \(C(X^r)\), which is Hermitian reciprocal, a contradiction.

This corollary requires no counting of phase mates or quotient by scalar phases, so it avoids any ambiguity associated with the finite root-of-unity scalar group. Together with strong irreducibility of the nonreciprocal factors, it extends both factor conclusions of the binary Littlewood theorem to all prime-power phase alphabets at matching prime-power lengths.

## 5. Scope and presentation

The theorem classifies the effect of every input substitution on individual irreducible factors; it does not classify the original factors of an arbitrary phase polynomial. It therefore supplies a general method and complete composition theorem, but does not by itself complete an additional original Partial catalogue row. Historical priority still requires a literature audit. The proof can be presented uniformly for \(K=\mathbb Q(\zeta_{p^s})\) from the outset, with \(s=1\) and the binary Littlewood result as special cases.
