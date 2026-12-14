# Lanneau–Thiffeault reciprocity and trace correspondence for all positive parameter pairs

For every pair of integers \(0<a<b\), this chapter proves reciprocity of every rational irreducible factor and an exact factorization correspondence with a trace polynomial of half the degree. The argument has no coprimality assumption. It applies the published results of Filaseta–Solan and Banerjee–Kundu; no historical-priority claim is made.

## 1. A power-substitution lemma

**Lemma.** Let \(f\in\mathbb Q[X]\) be monic and irreducible, and suppose
that it has a complex root of absolute value one. For every integer
\(m\ge1\), each monic irreducible factor \(h\) of \(f(X^m)\) has a root
of absolute value one and satisfies
\[
h^*(X)=\epsilon h(X),\qquad
h^*(X)=X^{\deg h}h(X^{-1}),\qquad \epsilon\in\{1,-1\}.
\]

This is the statement of Banerjee–Kundu, Theorem 1, cited below. The
following field-embedding argument proves the form needed here directly.

**Proof.** Choose a root \(\beta\) of \(h\), and put \(\gamma=\beta^m\).
Then \(f(\gamma)=0\). Let \(\zeta\) be a root of \(f\) with
\(|\zeta|=1\). Irreducibility of \(f\) gives a rational embedding
\[
\sigma:\mathbb Q(\gamma)\longrightarrow\mathbb C,
\qquad \sigma(\gamma)=\zeta.
\]
Extend it to an embedding
\(\widetilde\sigma:\mathbb Q(\beta)\to\mathbb C\). Such an extension
exists because applying \(\sigma\) to the minimal polynomial of
\(\beta\) over \(\mathbb Q(\gamma)\) gives a polynomial having a root
in \(\mathbb C\); evaluation at that root defines the extension.
If \(\beta'=\widetilde\sigma(\beta)\), then
\((\beta')^m=\zeta\), so \(|\beta'|=1\), and \(h(\beta')=0\).

The coefficients of \(h\) are real, so
\(h(\overline{\beta'})=h(1/\beta')=0\). Consequently
\(h^*(\beta')=0\). Since \(f(0)\ne0\), also \(h(0)\ne0\), and
\(h^*\) has the same degree as \(h\). Irreducibility therefore gives
\(h^*=c h\) for a nonzero rational \(c\). Applying the reciprocal
operation again gives \(h=c^2h\), hence \(c=\pm1\). This proves the
lemma, including possible degree-one factors. \(\square\)

## 2. Reciprocity for every \(0<a<b\)

Define
\[
L_{a,b}(X)=X^{2b}-X^{b+a}-X^b-X^{b-a}+1.
\]

**Theorem.** For every pair of integers \(0<a<b\), each monic rational
irreducible factor of \(L_{a,b}\) is self-reciprocal and has even degree.

**Proof for the nonexceptional ratios.** Filaseta–Solan, Theorem 2, applies
to
\[
f=X^n+\epsilon_1X^u+\epsilon_2X^v+\epsilon_3X^w+\epsilon_4,
\quad n>u>v>w>0,\quad \epsilon_j\in\{1,-1\},
\]
when the absolute coefficient sum of \(ff^*\) is 25. It says that any
integral factorization has at least one factor reciprocal up to sign.

For \(L=L_{a,b}\), use
\((n,u,v,w)=(2b,b+a,b,b-a)\) and signs \((-1,-1,-1,1)\).
All strict exponent inequalities hold, regardless of \(\gcd(a,b)\), and
\(L^*=L\). In \(L^2\), the negative contributions occur at
\[
b-a,b,b+a,3b-a,3b,3b+a,
\]
while the positive contributions occur at
\[
0,2b-2a,2b-a,2b,2b+a,2b+2a,4b.
\]
Reflection about \(2b\) reduces opposite-sign collisions to comparisons
of \(b-a,b,b+a\) with \(2b-2a,2b-a\). The only allowed ratios are
\(b=2a\) and \(b=3a\). Otherwise the positive contributions have total
mass 13, the negative contributions have total absolute mass 12, and
\(\|L^2\|_1=25\).

Let a monic irreducible \(g\) divide \(L\), with integral cofactor
\(h\), as supplied by Gauss's lemma. If \(g\) were not reciprocal up
to sign, the cited theorem would give \(h^*=\epsilon h\). Then
\(gh=L=L^*=\epsilon g^*h\), implying \(g=\epsilon g^*\), a
contradiction. Thus every irreducible factor is reciprocal up to sign
outside the two exceptional ratios.

**Proof for the exceptional ratios.** For every positive integer \(a\),
\[
L_{a,2a}(X)=L_{1,2}(X^a),\qquad
L_{a,3a}(X)=L_{1,3}(X^a).
\]
The base polynomials are irreducible and each has a root on the unit
circle. Here is a direct verification. Their trace polynomials are
\[
q_2(Y)=Y^2-Y-3,\qquad q_3(Y)=Y^3-4Y-1,
\]
with
\(L_{1,j}(X)=X^j q_j(X+X^{-1})\) for \(j=2,3\).
The quadratic is irreducible by its nonsquare discriminant 13. The cubic
is irreducible by the rational-root test, since neither 1 nor \(-1\) is
a root. Both have a real root \(y\in(-2,-1)\), as their values at the
endpoints have opposite signs.

For either such root, \(K=\mathbb Q(y)\) is a real subfield of
\(\mathbb C\), and \(X^2-yX+1\) has two nonreal conjugate roots of
absolute value one. It is therefore irreducible over \(K\). If
\(\alpha\) is one of its roots, then
\(y=\alpha+\alpha^{-1}\) and
\[
[\mathbb Q(\alpha):\mathbb Q]
=2[\mathbb Q(y):\mathbb Q]=2\deg q_j.
\]
This is the degree of \(L_{1,j}\), proving its irreducibility and the
required unit-circle property. The power-substitution lemma now proves
reciprocity up to sign of every irreducible factor in both exceptional
ratios, for every \(a\).

**Removing the sign and odd degrees.** For all \(0<a<b\),
\(L_{a,b}(1)=-1\), and
\[
L_{a,b}(-1)=
\begin{cases}
-1,&a,b\text{ both even},\\
1,&a,b\text{ both odd},\\
3,&a\text{ odd},\ b\text{ even},\\
5,&a\text{ even},\ b\text{ odd}.
\end{cases}
\]
In particular, neither \(X-1\) nor \(X+1\) divides \(L\).
An anti-reciprocal polynomial vanishes at 1; a self-reciprocal polynomial
of odd degree vanishes at \(-1\). Thus every irreducible factor is
self-reciprocal of even degree. \(\square\)

## 3. Exact trace-factor correspondence without coprimality

Define \(S_0(Y)=2\), \(S_1(Y)=Y\), and
\(S_{j+1}(Y)=YS_j(Y)-S_{j-1}(Y)\). Then
\(S_j(X+X^{-1})=X^j+X^{-j}\). Put
\[
Q_{a,b}(Y)=S_b(Y)-S_a(Y)-1.
\]
It is monic integral of degree \(b\), and
\(L_{a,b}(X)=X^b Q_{a,b}(X+X^{-1})\).

**Corollary.** For all integers \(0<a<b\), if
\[
Q_{a,b}(Y)=\prod_i q_i(Y)^{e_i}
\]
is its monic irreducible factorization over \(\mathbb Q\), with
\(d_i=\deg q_i\), then
\[
L_{a,b}(X)=
\prod_i\left[X^{d_i}q_i(X+X^{-1})\right]^{e_i}
\]
is its complete monic irreducible factorization over \(\mathbb Q\).
Distinct factors and their multiplicities are preserved. Consequently
\(L_{a,b}\) is irreducible if and only if \(Q_{a,b}\) is irreducible.

**Proof.** Gauss's lemma makes all \(q_i\) integral. Their lifts are monic
integral polynomials of degree \(2d_i\) with constant term 1. Since
\(\sum_i e_i d_i=b\), the asserted product is first an exact polynomial
identity.

Choose a monic irreducible factor \(h\) of one lift. Since \(h\mid L\),
the theorem gives \(\deg h=2r\) and \(h^*=h\). Write
\(h(X)=\sum_{j=0}^{2r}c_jX^j\). Reciprocity gives the unique expression
\[
X^{-r}h(X)
=c_r+\sum_{k=1}^{r}c_{r+k}(X^k+X^{-k})
=H(X+X^{-1}),
\]
where
\[
H(Y)=c_r+\sum_{k=1}^{r}c_{r+k}S_k(Y)
\]
is monic integral of degree \(r\). Uniqueness follows because a nonzero
polynomial of degree \(r\) in \(X+X^{-1}\) has a nonzero Laurent
coefficient at exponent \(r\).

For a root \(\alpha\ne0\) of \(h\), the number
\(\alpha+\alpha^{-1}\) is a common root of \(H\) and \(q_i\).
Hence \(q_i\mid H\). On the other hand, divisibility of \(h\) into the
lift gives \(r\le d_i\). Thus \(H=q_i\), and \(h\) is the entire
lift. Every lift is therefore irreducible. The unique trace expression
shows that distinct \(q_i\) have distinct lifts, so all exponents remain
exactly \(e_i\). No assumption about real-rootedness of \(Q\) was used.
\(\square\)

## 4. Splitting fields and the remaining group calculation

Let \(y_1,\ldots,y_s\) be the distinct roots of \(Q_{a,b}\), and let \(E\) be its splitting field over \(\mathbb Q\). Since \(L_{a,b}(\pm1)\ne0\), none of the \(y_i\) equals \(2\) or \(-2\). The splitting field \(F\) of \(L_{a,b}\) is exactly
\[
F=E\bigl(\sqrt{y_1^2-4},\ldots,\sqrt{y_s^2-4}\bigr).
\]
Indeed, the two roots lying above \(y_i\) solve \(X^2-y_iX+1=0\), and conversely their sum recovers \(y_i\). Let \(V\) be the subgroup generated by the squareclasses of \(y_i^2-4\) in \(E^\times/E^{\times2}\). Quadratic Kummer theory gives
\[
\operatorname{Gal}(F/E)\simeq\operatorname{Hom}(V,\{1,-1\}),
\qquad [F:E]=2^{\dim_{\mathbb F_2}V},
\]
and the exact sequence
\[
1\longrightarrow\operatorname{Hom}(V,\{1,-1\})
\longrightarrow\operatorname{Gal}(F/\mathbb Q)
\longrightarrow\operatorname{Gal}(E/\mathbb Q)
\longrightarrow1.
\]
The full group permutes the trace roots and may invert individual reciprocal pairs. No splitting of this exact sequence is asserted. Determining all trace groups and their squareclass relations remains necessary to obtain a uniform exact-group classification. See Milne, *Fields and Galois Theory*, Theorem 5.30, applied with exponent two.

## 5. The coprime boundary and examples

The earlier [coprime-family chapter](lanneau-thiffeault-arithmetic.html) gives the possible cyclotomic orders \(6,10,12\), squarefreeness, and exact finite factorization and group certificates in its stated range. That three-order list is specific to coprime parameters. For example,
\[
L_{3,18}(X)=L_{1,6}(X^3),\qquad
\Phi_6(X)\mid L_{1,6}(X),\qquad
\Phi_{18}(X)=\Phi_6(X^3)\mid L_{3,18}(X).
\]
Thus the enlarged parameter scope cannot inherit the old cyclotomic list without a power-substitution correction. The factorization and Galois claims from the coprime chapter retain their own scope.

For a concrete trace correspondence, exact factorization gives
\[
Q_{1,6}(Y)=(Y-1)(Y^5+Y^4-5Y^3-5Y^2+4Y+3).
\]
Its two irreducible trace factors lift to
\[
\begin{aligned}
L_{1,6}(X)={}&(X^2-X+1)\\
&{}\cdot(X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1).
\end{aligned}
\]
The general theorem proves that both displayed lifts are irreducible. The necessity of a special hypothesis is seen from the unrelated irreducible trace polynomial \(Y-5/2\): its reciprocal lift \(X^2-\tfrac52X+1=(X-2)(X-\tfrac12)\) is reducible.

## 6. Attribution and the remaining classification problem

The general power-substitution lemma is already published as
Banerjee–Kundu, Theorem 1. The generic-ratio reciprocity argument uses the
published signed theorem of Filaseta–Solan. This note records their
application and the trace correspondence without claiming historical
priority.

The result does **not** determine the factors \(q_i\) for arbitrary
\(a,b\), nor prove that the noncyclotomic residual is always irreducible.
Factoring the lower-degree trace polynomial remains a substantive
unclassified problem. The original Atlas row consequently retains its
**Partial** status. Removing the coprimality restriction enlarges the
scope of the auxiliary structural theorem; it is not a full factorization
classification.

### Primary references

1. Michael Filaseta and Ikhalfani Solan, *An extension of a theorem of
   Ljunggren*, **Mathematica Scandinavica 84** (1999), 5–10, Theorem 2
   (printed p. 7); the reciprocal convention appears on p. 6.
   [Publisher PDF](https://journals.msp.org/mscand/article/download/968/967/999).
2. Pradipto Banerjee and Amit Kundu, *Factorization of composition of
   reciprocal polynomials with monomials*, **Journal of Number Theory
   256** (March 2024), 79–96, Theorem 1.
   [DOI](https://doi.org/10.1016/j.jnt.2023.09.001);
   [publisher abstract and theorem statements](https://www.sciencedirect.com/science/article/abs/pii/S0022314X23001907).

3. J. S. Milne, *Fields and Galois Theory*, version 5.10 (2022), Theorem 5.30. [Author’s course notes](https://www.jmilne.org/math/CourseNotes/FT.pdf).
