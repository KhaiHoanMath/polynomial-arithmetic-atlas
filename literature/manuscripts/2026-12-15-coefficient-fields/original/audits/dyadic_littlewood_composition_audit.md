# Composition and reciprocal factors of dyadic-length Littlewood polynomials

Research supplement, 15 December 2026 (Asia/Shanghai).

This note independently verifies the binary support argument supplied by the sparse-completion researcher and gives its complete factorization consequence. It concerns all Littlewood polynomials of length a power of two, rather than only Rudin–Shapiro polynomials. No conclusion here changes the status of any of the 53 original unresolved catalogue rows.

For a polynomial \(A\) with nonzero constant coefficient, write
\[
A^*(X)=X^{\deg A}A(X^{-1}).
\]
For a monic integral polynomial with constant coefficient \(\pm1\), write
\[
\tau(A)=A^*/A(0).
\]
Thus \(\tau\) is a multiplicative involution on such polynomials, preserving monicity. An irreducible polynomial is called reciprocal precisely when \(\tau(A)=A\).

## 1. Binary support lemma

Let \(N=2^k\ge2\), \(D=N-1\), and \(r\ge1\). Suppose that a polynomial \(g\in\mathbb F_2[X]\), with nonzero constant coefficient, satisfies
\[
gg^*=(X^r+1)^{2D},\qquad \operatorname{wt}(g)\le N,
\tag{B1}
\]
where weight denotes the number of nonzero coefficients. Then
\[
g=(X^r+1)^D=1+X^r+\cdots+X^{rD}.
\tag{B2}
\]

### Odd substitution exponent

Assume first that \(r\) is odd. The multiplicity of \(1\) in \(gg^*\) is \(2D\), since \(X^r+1\) has a simple root at \(1\). Reversal preserves this multiplicity, so the multiplicity of \(1\) in \(g\) is exactly \(D\). Consequently the remainder of \(g\) modulo
\[
X^N+1=(X+1)^N
\]
is exactly
\[
(X+1)^{N-1}=1+X+\cdots+X^{N-1}.
\tag{B3}
\]
Reduction modulo \(X^N+1\) cannot increase weight. The remainder has weight \(N\), whereas \(g\) has weight at most \(N\). Hence \(g\) has exactly \(N\) monomials, and their exponents \(n_0,\ldots,n_{N-1}\) form a complete residue system modulo \(N\).

Every nonzero root of \(g\) has multiplicity at most \(D\). To see this, suppose that \(\zeta\ne0\) had multiplicity at least \(N\). The first \(N\) Hasse derivatives would give
\[
\sum_{j=0}^{N-1}\binom{n_j}{i}\zeta^{n_j-i}=0
\qquad(0\le i<N).
\tag{B4}
\]
Multiplication of row \(i\) by \(\zeta^i\) changes the coefficient matrix to
\[
\left(\binom{n_j}{i}\right)_{0\le i,j<N}
\operatorname{diag}(\zeta^{n_0},\ldots,\zeta^{n_{N-1}}).
\]
In characteristic two, the coefficients \(\binom{n_j}{i}\), for \(i<N\), depend only on \(n_j\bmod N\). This follows directly from
\((1+T)^N=1+T^N\), or from Lucas's theorem. After permuting columns, the first matrix is the Pascal matrix \((\binom ji)_{0\le i,j<N}\), which is upper triangular with diagonal entries one. Both matrices are invertible. Thus (B4) would assert that an invertible matrix annihilates the nonzero all-one column vector, a contradiction.

For every root \(\zeta\) of \(X^r+1\), equation (B1) now says that the multiplicities of \(\zeta\) in \(g\) and \(g^*\) add to \(2D\), and both multiplicities are at most \(D\). Both are therefore \(D\). There are no other roots, by (B1). This proves (B2).

### Even substitution exponent

Write \(r=2^a m\), with \(m\) odd, and put \(b=2^a\). The multiplicity of \(1\) in \(g\) is \(bD\). Its remainder modulo
\[
X^{bN}+1=(X+1)^{bN}
\]
is consequently of the form
\[
\bigl(1+X^b+\cdots+X^{bD}\bigr)B(X),
\qquad 0\ne B\in\mathbb F_2[X],\quad \deg B<b.
\tag{B5}
\]
The displayed blocks have disjoint supports, so this remainder has weight \(N\operatorname{wt}(B)\). Therefore \(B\) is a monomial and both \(g\) and its remainder have weight exactly \(N\). Equality of weights shows that reduction caused no collisions or cancellations. In particular the constant monomial of \(g\) survives as a constant monomial in the remainder. Hence \(B=1\).

It follows further that every exponent in the support of \(g\) is congruent modulo \(bN\) to a multiple of \(b\), and hence is itself divisible by \(b\). Write \(g(X)=h(X^b)\). Substitution in (B1), and injectivity of the substitution homomorphism, give
\[
hh^*=(X^m+1)^{2D},\qquad \operatorname{wt}(h)=N.
\]
The odd case applies to \(h\), proving (B2) in full.

## 2. Integer autocorrelation descent

Let
\[
f(X)=\sum_{j=0}^{N-1}\varepsilon_jX^j,\qquad
\varepsilon_j\in\{-1,1\},\quad N=2^k,
\]
and let \(r\ge1\). Every \(G\in\mathbb Z[X]\) satisfying
\[
GG^*=f(X^r)f^*(X^r)
\tag{A1}
\]
has the form
\[
G(X)=H(X^r),\qquad HH^*=ff^*.
\tag{A2}
\]
Moreover \(H\) is itself a Littlewood polynomial of length \(N\).

Indeed, the constant term in (A1) gives \(G(0)\operatorname{lc}(G)=\pm1\), so both coefficients are \(\pm1\). Degree comparison gives \(\deg G=rD\). The central coefficient in (A1) gives
\[
\sum_i G_i^2=N.
\tag{A3}
\]
Reduction modulo two therefore gives a polynomial \(g\) of weight at most \(N\), with constant and leading coefficient one, and
\[
gg^*=
\bigl(1+X^r+\cdots+X^{rD}\bigr)^2
=(X^r+1)^{2D}.
\]
The binary lemma forces exactly the \(N\) coefficients at exponents \(0,r,\ldots,rD\) to be odd. By (A3), each is \(\pm1\), and all other coefficients vanish. This gives (A2); cancelling the injective substitution proves \(HH^*=ff^*\).

Conversely, every base mate \(H\) gives a mate \(H(X^r)\). Thus substitution is a bijection between integer autocorrelation mates, and also between monic integer autocorrelation mates.

## 3. Exact count of monic mates

Let \(f\in\mathbb Z[X]\) be monic with constant coefficient \(\pm1\). Factor it over \(\mathbb Q\) into monic integral irreducibles; all their constant coefficients are \(\pm1\). For every two-element orbit \(\mathcal O=\{A,\tau(A)\}\), let
\[
e_{\mathcal O}=v_A(f)+v_{\tau(A)}(f)>0.
\]
Then the number of monic integral polynomials \(H\) satisfying \(HH^*=ff^*\) is
\[
M(f)=\prod_{\mathcal O}(e_{\mathcal O}+1).
\tag{F1}
\]
One-element reciprocal orbits make no contribution to this product.

For a two-element orbit, the multiplicities in \(H\) may be \(j,e_{\mathcal O}-j\), for any \(0\le j\le e_{\mathcal O}\). For a one-element orbit, the multiplicity in \(H\) is forced to equal that in \(f\). These choices exhaust unique factorization. The constants cause no sign restriction: \(A(0)=\tau(A)(0)\in\{\pm1\}\), so every choice has the same constant term as \(f\). Thus each solution of \(H\tau(H)=f\tau(f)\) also satisfies the original identity \(HH^*=ff^*\). This proves (F1).

## 4. Uniform factorization consequence

**Theorem.** Let \(f\) be a Littlewood polynomial of length \(2^k\). Then:

1. Every nonreciprocal irreducible factor \(A\) of \(f\) is strongly irreducible: \(A(X^r)\) is irreducible over \(\mathbb Q\) for every integer \(r\ge1\).
2. If \(C\) is a reciprocal irreducible factor of \(f\), then every irreducible factor of \(C(X^r)\) is reciprocal, for every integer \(r\ge1\).

Multiply \(f\) by \(-1\) if necessary to make it monic. This has no effect on its autocorrelation or factors. Fix \(r\). Distinct irreducible base factors remain coprime after substitution: a common zero \(\beta\) would make \(\beta^r\) a common zero of the two base factors. Each substituted irreducible base factor is square-free, because the original factor is separable and none of its roots is zero.

For a nonreciprocal orbit \(\mathcal O=\{A,\tau(A)\}\), factor
\[
A(X^r)=B_1\cdots B_t.
\]
No \(B_i\) is reciprocal, and no two \(B_i\) are reciprocal to one another. Otherwise one would obtain a common factor of \(A(X^r)\) and \(\tau(A)(X^r)\), contradicting their coprimality. Thus this base orbit gives exactly \(t\) distinct two-element reciprocal orbits after substitution, each of total multiplicity \(e_{\mathcal O}\). Its contribution to (F1) becomes \((e_{\mathcal O}+1)^t\).

For a reciprocal base factor \(C\), its substituted factors form reciprocal orbits. Each new two-element orbit contributes \(2v_C(f)+1>1\) to (F1); each one-element orbit contributes one. None overlaps a factor arising from another base irreducible.

Autocorrelation descent gives
\[
M(f(X^r))=M(f).
\]
The count on the left is the count on the right multiplied by
\[
\prod_{\mathcal O}(e_{\mathcal O}+1)^{t_{\mathcal O}-1}
\prod_{C}\bigl(2v_C(f)+1\bigr)^{u_C},
\tag{F2}
\]
where \(u_C\) is the number of new two-element orbits arising from \(C(X^r)\). Every factor in (F2) is a positive integer, and each base is greater than one. Equality forces all \(t_{\mathcal O}=1\) and all \(u_C=0\). These are precisely the two conclusions.

## 5. Scope and limitations

The theorem does not assert that an arbitrary Littlewood polynomial of dyadic length is irreducible, nor does it identify its base irreducible factors. It asserts a complete, uniform restriction on their behavior under every monomial substitution once those base factors are known. In particular, it applies to the nonreciprocal irreducible residuals in the completed Rudin–Shapiro family and removes any restriction to powers of two in the substitution exponent.

The factor-count argument handles repeated base factors, negative constant coefficients, anti-reciprocal degree-one factors, and the case when both members of a nonreciprocal pair already divide \(f\). Its conclusion about reciprocal factors cannot be replaced by a statement of strong irreducibility for them: cyclotomic base factors supply immediate counterexamples.

## 6. Further consequences

If \(k\ge2\), a Littlewood polynomial of degree \(2^k-1\) is irreducible if and only if it is strongly irreducible. Indeed, an irreducible polynomial of odd degree greater than one cannot be reciprocal: the reciprocal involution on its roots has a fixed root, necessarily \(1\) or \(-1\). The theorem therefore applies whenever the base polynomial is irreducible.

In particular, the dyadic case of the probability theorem of Bary-Soroker–Hokken–Kozma–Poonen gives an absolute \(c>0\) such that a uniformly sampled Littlewood polynomial \(f\) of degree \(n=2^k-1\), \(k\ge2\), satisfies
\[
\mathbb P\bigl(f(X^r)\text{ is irreducible over }\mathbb Q
                  \text{ for every }r\ge1\bigr)\ge1-n^{-c}.
\]
The simultaneous event here is exactly the base irreducibility event. This is a corollary of the cited probability theorem and the deterministic composition theorem above; it is not an all-degree probability theorem.

## 7. Literature search record

The closest primary predecessor located is:

* Michael Filaseta, *On the factorization of polynomials with small Euclidean norm*, in *Number Theory in Progress*, volume 1, de Gruyter, Berlin, 1999, 143–163. DOI: <https://doi.org/10.1515/9783110285581.143>. Author manuscript: <https://people.math.sc.edu/filaseta/papers/factorpaper.pdf>.

Theorem 3, on manuscript page 4, states that an irreducible nonreciprocal polynomial with coefficients in \(\{0,1\}\) and constant coefficient one remains irreducible under every substitution \(X\mapsto X^r\). Its proof on manuscript pages 18–19 uses the same broad mechanism of integer autocorrelation mates and descent of support. Lemma 3 on pages 11–12 uses coefficient norm and evaluation at one to force every normalized mate of a Newman polynomial to have coefficients in \(\{0,1\}\). Positivity then forces all support exponents of a mate of \(f(X^r)\) to be divisible by \(r\). The present binary/Hasse argument supplies the corresponding support descent for dyadic-length Littlewood polynomials, where that positivity argument is unavailable. The individual-factor count in Section 4 likewise extends directly to the Newman setting, using Filaseta's support descent in place of Section 1.

The following primary source is related through its use of the collapse \(f\bmod2=(X+1)^{2^k-1}\). Its theorem concerns the probability of base irreducibility:

* Lior Bary-Soroker, David Hokken, Gady Kozma, and Bjorn Poonen, *Irreducibility of Littlewood polynomials of special degrees*, International Mathematics Research Notices (2025), article rnaf326. Author manuscript: <https://math.mit.edu/~poonen/papers/littlewood.pdf>. Version of record: <https://doi.org/10.1093/imrn/rnaf326>.

The four-page author manuscript was read in full. Its dyadic argument uses a translated 2-adic Newton polygon and a separate random-polynomial factor-degree estimate. It does not assert the deterministic uniform substitution theorem proved here.

Searches for combinations of “Littlewood”, “strongly irreducible”, “hereditarily irreducible”, “composition”, “nonreciprocal”, “autocorrelation”, and substitutions \(f(X^r)\) did not locate a source asserting this exact dyadic-length theorem. This is a limited search report, not a priority claim. The established Newman theorem must be acknowledged as a substantive predecessor.
