# Every monomial input power {#rudin-shapiro-dyadic}

The complete factorization persists under every substitution \(X\mapsto X^r\), with \(r\ge1\). The proof comes from a general theorem about Littlewood polynomials whose length is a power of two. Every nonreciprocal irreducible factor of such a polynomial remains irreducible under every monomial substitution. No finite computation enters the proof.

There is a classical precedent for this argument. Filaseta [F99, Theorem 3] proved that every irreducible nonreciprocal Newman polynomial remains irreducible under all monomial substitutions. His proof uses integer autocorrelation mates, their coefficient norms, and positivity to descend their supports. The binary argument below supplies support descent for dyadic-length Littlewood polynomials, whose coefficients may have either sign.

For a polynomial \(A\) with nonzero constant coefficient, write
\[
A^*(X)=X^{\deg A}A(X^{-1}).
\]
For a monic integral polynomial with constant coefficient \(\pm1\), write
\[
\tau(A)=A^*/A(0).
\]
Thus \(\tau\) is a multiplicative involution preserving monicity. An irreducible polynomial is called reciprocal precisely when its monic associate satisfies \(\tau(A)=A\). A nonconstant polynomial \(A\in\mathbb Q[X]\) is **strongly irreducible** if \(A(X^r)\) is irreducible over \(\mathbb Q\) for every integer \(r\ge1\).

## Autocorrelation under every input power {#rudin-shapiro-input-powers}

**Binary support lemma.** Let \(N=2^k\ge2\), \(D=N-1\), and \(r\ge1\). Suppose that a polynomial \(g\in\mathbb F_2[X]\), with nonzero constant coefficient, satisfies
\[
gg^*=(X^r+1)^{2D},\qquad \operatorname{wt}(g)\le N,
\tag{D1}
\]
where weight denotes the number of nonzero coefficients. Then
\[
g=(X^r+1)^D=1+X^r+\cdots+X^{rD}.
\tag{D2}
\]

### Proof of the binary support lemma

Assume first that \(r\) is odd. The multiplicity of \(1\) in \(gg^*\) is \(2D\), since \(X^r+1\) has a simple root at \(1\). Reversal preserves this multiplicity, so the multiplicity of \(1\) in \(g\) is exactly \(D\). Consequently the remainder of \(g\) modulo
\[
X^N+1=(X+1)^N
\]
is exactly
\[
(X+1)^{N-1}=1+X+\cdots+X^{N-1}.
\tag{D3}
\]
Reduction modulo \(X^N+1\) cannot increase weight. The remainder has weight \(N\), whereas \(g\) has weight at most \(N\). Hence \(g\) has exactly \(N\) monomials, and their exponents \(n_0,\ldots,n_{N-1}\) form a complete residue system modulo \(N\).

Every nonzero root of \(g\) has multiplicity at most \(D\). To see this, suppose that \(\zeta\ne0\) had multiplicity at least \(N\). The first \(N\) Hasse derivatives would give
\[
\sum_{j=0}^{N-1}\binom{n_j}{i}\zeta^{n_j-i}=0
\qquad(0\le i<N).
\tag{D4}
\]
Multiplication of row \(i\) by \(\zeta^i\) changes the coefficient matrix to
\[
\left(\binom{n_j}{i}\right)_{0\le i,j<N}
\operatorname{diag}(\zeta^{n_0},\ldots,\zeta^{n_{N-1}}).
\]
In characteristic two, the coefficients \(\binom{n_j}{i}\), for \(i<N\), depend only on \(n_j\bmod N\). This follows directly from
\((1+T)^N=1+T^N\), or from Lucas's theorem. After permuting columns, the first matrix is the Pascal matrix \((\binom ji)_{0\le i,j<N}\), which is upper triangular with diagonal entries one. Both matrices are invertible. Thus (D4) would assert that an invertible matrix annihilates the nonzero all-one column vector, a contradiction.

For every root \(\zeta\) of \(X^r+1\), equation (D1) now says that the multiplicities of \(\zeta\) in \(g\) and \(g^*\) add to \(2D\). Both are at most \(D\), the second because it equals the multiplicity of \(\zeta^{-1}\) in \(g\). Both are therefore \(D\). There are no other roots, by (D1). This proves (D2) for odd \(r\).

For general \(r\), write \(r=2^a m\), with \(m\) odd, and put \(b=2^a\). The multiplicity of \(1\) in \(g\) is \(bD\). Its remainder modulo
\[
X^{bN}+1=(X+1)^{bN}
\]
is consequently of the form
\[
\bigl(1+X^b+\cdots+X^{bD}\bigr)B(X),
\qquad 0\ne B\in\mathbb F_2[X],\quad \deg B<b.
\tag{D5}
\]
The displayed blocks have disjoint supports, so this remainder has weight \(N\operatorname{wt}(B)\). Therefore \(B\) is a monomial and both \(g\) and its remainder have weight exactly \(N\). Equality of weights shows that reduction caused no collisions or cancellations. In particular the constant monomial of \(g\) survives as a constant monomial in the remainder. Hence \(B=1\).

It follows further that every exponent in the support of \(g\) is congruent modulo \(bN\) to a multiple of \(b\), and hence is itself divisible by \(b\). Write \(g(X)=h(X^b)\). Substitution in (D1), and injectivity of the substitution homomorphism, give
\[
hh^*=(X^m+1)^{2D},\qquad \operatorname{wt}(h)=N.
\]
The odd case applies to \(h\), proving (D2) in full. \(\square\)

**Theorem D1 (integer autocorrelation descent).**

Let
\[
f(X)=\sum_{j=0}^{N-1}\varepsilon_jX^j,\qquad
\varepsilon_j\in\{-1,1\},\quad N=2^k,\quad k\ge0,
\]
and let \(r\ge1\). Every \(G\in\mathbb Z[X]\) satisfying
\[
GG^*=f(X^r)f^*(X^r)
\tag{D6}
\]
has the form
\[
G(X)=H(X^r),\qquad HH^*=ff^*.
\tag{D7}
\]
Moreover \(H\) is itself a Littlewood polynomial of length \(N\).

**Proof.** The case \(N=1\) is immediate. Suppose \(N\ge2\), and put \(D=N-1\). The constant term in (D6) gives \(G(0)\operatorname{lc}(G)=\pm1\), so both coefficients are \(\pm1\). Degree comparison gives \(\deg G=rD\). The central coefficient in (D6) gives
\[
\sum_i G_i^2=N.
\tag{D8}
\]
Reduction modulo two therefore gives a polynomial \(g\) of weight at most \(N\), with constant and leading coefficient one, and
\[
gg^*=
\bigl(1+X^r+\cdots+X^{rD}\bigr)^2
=(X^r+1)^{2D}.
\]
The binary lemma forces exactly the \(N\) coefficients at exponents \(0,r,\ldots,rD\) to be odd. By (D8), each is \(\pm1\), and all other coefficients vanish. This gives (D7); cancelling the injective substitution proves \(HH^*=ff^*\).

Conversely, every base mate \(H\) gives a mate \(H(X^r)\). Thus substitution is a bijection between integer autocorrelation mates, and also between monic integer autocorrelation mates. \(\square\)

## Strong irreducibility of individual factors {#rudin-shapiro-strong-factors}

Let \(f\in\mathbb Z[X]\) be monic with constant coefficient \(\pm1\). Factor it over \(\mathbb Q\) into monic integral irreducibles; all their constant coefficients are \(\pm1\). For every two-element orbit \(\mathcal O=\{A,\tau(A)\}\) represented among these factors, let
\[
e_{\mathcal O}=v_A(f)+v_{\tau(A)}(f)>0.
\]
Then the number of monic integral polynomials \(H\) satisfying \(HH^*=ff^*\) is
\[
M(f)=\prod_{\mathcal O}(e_{\mathcal O}+1).
\tag{D9}
\]
One-element reciprocal orbits make no contribution to this product.

For a two-element orbit, the multiplicities in \(H\) may be \(j,e_{\mathcal O}-j\), for any \(0\le j\le e_{\mathcal O}\). For a one-element orbit, the multiplicity in \(H\) is forced to equal that in \(f\). These choices exhaust unique factorization. The constants cause no sign restriction: \(A(0)=\tau(A)(0)\in\{\pm1\}\), so every choice has the same constant term as \(f\). Thus each solution of \(H\tau(H)=f\tau(f)\) also satisfies the original identity \(HH^*=ff^*\). This proves (D9).

**Theorem D2 (strong factors of dyadic-length Littlewood polynomials).** Let \(f\) be a Littlewood polynomial of length \(2^k\), with \(k\ge0\). Then:

1. Every nonreciprocal irreducible factor \(A\) of \(f\) is strongly irreducible: \(A(X^r)\) is irreducible over \(\mathbb Q\) for every integer \(r\ge1\).
2. If \(C\) is a reciprocal irreducible factor of \(f\), then every irreducible factor of \(C(X^r)\) is reciprocal, for every integer \(r\ge1\).

**Proof.** Multiply \(f\) by \(-1\) if necessary to make it monic. This has no effect on its autocorrelation or factors. Fix \(r\). Distinct irreducible base factors remain coprime after substitution: a common zero \(\beta\) would make \(\beta^r\) a common zero of the two base factors. Each substituted irreducible base factor is square-free, because the original factor is separable and none of its roots is zero.

For a nonreciprocal orbit \(\mathcal O=\{A,\tau(A)\}\), factor
\[
A(X^r)=B_1\cdots B_t.
\]
No \(B_i\) is reciprocal, and no two \(B_i\) are reciprocal to one another. Otherwise one would obtain a common factor of \(A(X^r)\) and \(\tau(A)(X^r)\), contradicting their coprimality. Thus this base orbit gives exactly \(t\) distinct two-element reciprocal orbits after substitution, each of total multiplicity \(e_{\mathcal O}\). Its contribution to (D9) becomes \((e_{\mathcal O}+1)^t\).

For a reciprocal base factor \(C\), its substituted factors form reciprocal orbits. Each new two-element orbit contributes \(2v_C(f)+1>1\) to (D9); each one-element orbit contributes one. None overlaps a factor arising from another base irreducible.

Autocorrelation descent gives
\[
M(f(X^r))=M(f).
\]
The count on the left is the count on the right multiplied by
\[
\prod_{\mathcal O}(e_{\mathcal O}+1)^{t_{\mathcal O}-1}
\prod_{C}\bigl(2v_C(f)+1\bigr)^{u_C},
\tag{D10}
\]
where \(u_C\) is the number of new two-element orbits arising from \(C(X^r)\). Every factor in (D10) is a positive integer, and each base is greater than one. Equality forces all \(t_{\mathcal O}=1\) and all \(u_C=0\). These are precisely the two conclusions. \(\square\)

## Complete Rudin–Shapiro factorizations {#rudin-shapiro-full-dilations}

Retain the recurrences
\[
P_0=Q_0=1,\qquad
P_{k+1}=P_k+X^{2^k}Q_k,\qquad
Q_{k+1}=P_k-X^{2^k}Q_k.
\]
Put \(\epsilon_k=0\) for even \(k\) and \(\epsilon_k=1\) for odd \(k\), and retain
\[
F_k=\frac{P_k}{(X+1)^{\epsilon_k}},\qquad
G_k=\frac{Q_k}{(X-1)^{\epsilon_k}}.
\tag{D11}
\]
The preceding base factorization proof shows that, for \(k\ge2\), both residuals are nonreciprocal irreducible factors of Littlewood polynomials of length \(2^k\). Theorem D2 applies to each of them.

For \(r\ge1\), define the explicit cyclotomic products
\[
C_r^+(X)=\prod_{\substack{d\mid2r\\d\nmid r}}\Phi_d(X)=X^r+1,
\qquad
C_r^-(X)=\prod_{d\mid r}\Phi_d(X)=X^r-1.
\tag{D12}
\]

**Theorem D3 (complete factorization for every level and input power).** For every pair of integers \(k\ge2\) and \(r\ge1\), the polynomials \(F_k(X^r)\) and \(G_k(X^r)\) are irreducible over \(\mathbb Q\). The complete factorizations, up to signs of irreducible factors, are
\[
P_k(X^r)=\bigl(C_r^+(X)\bigr)^{\epsilon_k}F_k(X^r),
\qquad
Q_k(X^r)=\bigl(C_r^-(X)\bigr)^{\epsilon_k}G_k(X^r).
\tag{D13}
\]
Every cyclotomic factor present in (D13) and every residual factor occurs with multiplicity one. At the remaining levels,
\[
P_1(X^r)=C_r^+(X),\qquad Q_1(X^r)=-C_r^-(X),
\qquad P_0(X^r)=Q_0(X^r)=1.
\tag{D14}
\]

**Proof.** Strong irreducibility follows from Theorem D2 and the base factorization. The identities follow from (D11)–(D12). The roots of \(X^r\pm1\) are simple in characteristic zero. When \(k\) is odd, the first residual takes the nonzero value \(F_k(-1)\) at every root of \(X^r+1\); the second takes the nonzero value \(G_k(1)\) at every root of \(X^r-1\). These base values are nonzero because the forced base linear factors are simple. Thus the cyclotomic and residual factors are disjoint. The residuals remain nonreciprocal under substitution, so an irreducible residual cannot itself be cyclotomic. The formulas at \(k=0,1\) follow directly from the recurrence. \(\square\)

For \(r=2^j\), (D12) specializes to
\[
C_{2^j}^+=\Phi_{2^{j+1}},\qquad
C_{2^j}^-=\prod_{i=0}^{j}\Phi_{2^i},
\tag{D15}
\]
recovering every dyadic tower, with \(\Phi_{2^0}=\Phi_1=X-1\). Theorem D3 includes every odd exponent and every product of odd and even exponents.

The reciprocal gcds have equally explicit forms for all \(r\):
\[
\gcd(P_k(X^r),P_k^*(X^r))=(X^r+1)^{\epsilon_k},
\qquad
\gcd(Q_k(X^r),Q_k^*(X^r))=(X^r-1)^{\epsilon_k}.
\tag{D16}
\]
Here gcds are monic. Reversal commutes with substitution, and a Bézout identity for the coprime base quotients remains a Bézout identity after substitution. Thus (D16) follows directly from the base reciprocal gcds, without a separate cyclotomic-root argument.

## A probabilistic corollary {#rudin-shapiro-littlewood-probability}

For \(k\ge2\), an irreducible Littlewood polynomial of degree \(2^k-1\) is necessarily nonreciprocal: a reciprocal polynomial of odd degree has a root at \(1\) or \(-1\). By Theorem D2, irreducibility and strong irreducibility are therefore equivalent in this class.

Bary-Soroker, Hokken, Kozma, and Poonen [BSHKP25, Theorem 1.2] prove that for \(n=2^k-1\), a uniformly sampled Littlewood polynomial is irreducible with probability at least \(1-n^{-c}\), for an absolute constant \(c>0\). Combining their theorem with the equivalence just proved gives
\[
\mathbb P\!\left(f(X^r)\text{ is irreducible over }\mathbb Q
                \text{ for every integer }r\ge1\right)
\ge1-(2^k-1)^{-c}.
\tag{D17}
\]
The quantifier over \(r\) is simultaneous. This is a consequence of the cited random-polynomial theorem and the deterministic factor theorem above, in the stated dyadic sequence of degrees.

## Why the length hypothesis matters {#littlewood-length-boundary}

The hypothesis that the length is a power of two cannot be deleted from Theorem D2. Set
\[
A=X^3-2X^2+X-1,\qquad B=X^3+X^2-1.
\]
Their product is the length-seven Littlewood polynomial
\[
F=AB=X^6-X^5-X^4-X^3+X^2-X+1.
\tag{D18}
\]
The rational-root test proves that \(A\) is irreducible, and its coefficients show that it is nonreciprocal. Nevertheless
\[
A(X^2)=(X^3-X-1)(X^3-X+1).
\tag{D19}
\]
Thus an individual nonreciprocal irreducible factor of a Littlewood polynomial of unrestricted length need not be strongly irreducible.

There is also an exact failure of autocorrelation descent. Put \(U=X^3-X-1\) and \(V=X^3-X+1\). Reversing \(V\) in \(F(X^2)=UVB(X^2)\) gives
\[
G=UV^*B(X^2)=1+X-X^2-X^3-X^6-X^{11}+X^{12}.
\tag{D20}
\]
Then \(GG^*=F(X^2)F^*(X^2)\) and \(\sum_iG_i^2=7\), but \(G\notin\mathbb Z[X^2]\). All these identities follow by multiplication. This example concerns a factor of a reducible Littlewood polynomial; it does not disprove strong irreducibility of every irreducible whole Littlewood polynomial of arbitrary length.
