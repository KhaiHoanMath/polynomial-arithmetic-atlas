# Main theorem and proof strategy {#rudin-shapiro-theorem}

## Abstract

We determine the factorization over \(\mathbb Q\) of every polynomial in the two classical Rudin–Shapiro sequences. At even levels the polynomials are irreducible. At odd levels each has its familiar linear factor and one irreducible complementary factor. The proof combines an integral autocorrelation rigidity theorem with a comparison of two explicitly determined \(2\)-adic Newton polygons. The rigidity argument is uniform: four coefficient equations and an elementary property of the binary coefficient sequence exclude every nontrivial change of signs. A divided-difference estimate then separates the root valuations of the polynomial from those of its reciprocal projection. Every argument needed for the complete result is included below. Exact finite checks accompany the proof as reproducible verification of the identities, not as a substitute for the infinite argument.

The reciprocal-gcd theorem also answers the unit-circle zero question posed as Problem 2.13 by Erdélyi [E20]: there are no unit-circle zeros at even levels, and exactly the forced simple zero at odd levels. A further dilation argument gives complete factorization in every dyadic input tower.

## The complete family

Define
\[
P_0(X)=Q_0(X)=1,\qquad
P_{k+1}(X)=P_k(X)+X^{2^k}Q_k(X),\qquad
Q_{k+1}(X)=P_k(X)-X^{2^k}Q_k(X).
\tag{M1}
\]
For \(k\ge0\), put \(\epsilon_k=0\) when \(k\) is even and \(\epsilon_k=1\) when \(k\) is odd. Set
\[
F_k(X)=\frac{P_k(X)}{(X+1)^{\epsilon_k}},\qquad
G_k(X)=\frac{Q_k(X)}{(X-1)^{\epsilon_k}}.
\tag{M2}
\]

**Theorem M (complete rational factorization).** The quotients in (M2) belong to \(\mathbb Z[X]\). For every \(k\ge2\), both \(F_k\) and \(G_k\) are irreducible over \(\mathbb Q\). Their common degree is
\[
d_k=2^k-1-\epsilon_k.
\tag{M3}
\]
For odd \(k\), the removed linear factor is simple. Thus (M2) is the complete factorization, up to nonzero rational constants. At \(k=0\) both polynomials are units, and at \(k=1\) they are \(1+X\) and \(1-X\).

No restriction on the size of \(k\) occurs. In particular, the theorem completes the entire original catalogue record `rudinshapiro-polynomials`, whose previous rational irreducibility certificates stopped at level \(10\). It does not determine the Galois group at every level; that separate column retains its earlier stated range.

For example,
\[
P_2(X)=1+X+X^2-X^3,
\qquad
P_3(X)=(X+1)\bigl((X^3-X^2+X)^2+1\bigr).
\tag{M4}
\]
The cubic and the sextic displayed in (M4) are irreducible, as are the degree \(15\), \(30\), \(63\), \(126\), and all subsequent residual polynomials.

## Two uniform ingredients

For a polynomial \(A\) of degree \(d\) with nonzero constant coefficient, write
\[
A^*(X)=X^dA(1/X)
\tag{M5}
\]
for its ordinary reversal. The proof establishes the following statements independently.

**Integral autocorrelation rigidity.** If \(H\in\mathbb Z[X]\) has degree \(2^k-1\) and
\[
HH^*=P_kP_k^*,
\tag{M6}
\]
then \(H\) is one of \(P_k,-P_k,P_k^*,-P_k^*\). Reversal of rational factors consequently shows that \(P_k\), for \(k\ge2\), has exactly one nonreciprocal irreducible factor, with multiplicity one.

**Exact reciprocal gcd.** With monic greatest common divisors,
\[
\gcd_{\mathbb Q_2[X]}(P_k,P_k^*)=
\begin{cases}
1,&k\text{ even},\\
X+1,&k\text{ odd}.
\end{cases}
\tag{M7}
\]
The same formula holds over \(\mathbb Q\). Every reciprocal factor must divide this gcd, so the two statements together give Theorem M.

The reciprocal-gcd proof includes the full local factorization pattern. At level \(2m\), the irreducible factor degrees over \(\mathbb Q_2\) are
\[
3,12,\ldots,3\cdot4^{m-1}.
\tag{M8}
\]
At level \(2m+1\), the residual factor degrees over \(\mathbb Q_2\) are
\[
6,24,\ldots,6\cdot4^{m-1}.
\tag{M9}
\]
These local patterns alone allow proper sums of degrees. It is the additional autocorrelation rigidity and reciprocal separation that establish rational irreducibility.

## Relation to the literature and scope of the note

The recurrence, binary coefficient formula, and reciprocal relation are classical; see Brillhart–Carlitz [BC70] and Brillhart [B73]. Brillhart–Lomont–Morton [BLM76] studied cyclotomic properties and recurrence relations at roots of unity. The autocorrelation coefficients have an extensive analytic literature; [ACDES19] gives a modern treatment. The present proof concerns uniqueness from the entire finite autocorrelation and rational factorization. We do not infer a global factorization theorem from numerical data or claim historical priority merely from a literature search.

Parity and reflection arguments have classical antecedents in Golay-pair theory; see Borwein–Ferguson [BF04], Proposition 2.1, which credits Golay. Saffari–Shapiro [SS03] announced a stronger classification of binary complementary sequences, but explicitly deferred its proof. Xue–Wang [XW23] later proved the corresponding array classification while still describing the sequence classification as open. Our argument proves the required uniqueness directly for the fixed Rudin–Shapiro sequence and does not invoke the global sequence-classification assertion. Multivariate irreducibility before a monomial substitution would not, by itself, prove the univariate rational irreducibility needed here.

The all-level local polygons were already established in the atlas. Their complete proof is reproduced here to make the argument self-contained. The two additional steps in this note are the uniform sign-product rigidity argument and the reciprocal projection comparison. Neither invokes the desired irreducibility statement or a lower-level irreducibility hypothesis.

**Acknowledgement.** This work was prepared with the support of the Morningside Center of Mathematics, Chinese Academy of Sciences. The research and verification were assisted by AI. The included proof and exact checks are available for mathematical scrutiny; this note does not represent a Lean formalization or an external human peer review.
