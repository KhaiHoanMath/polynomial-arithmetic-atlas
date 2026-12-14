# Independent review: reciprocal factors and trace lifting for Lanneau–Thiffeault polynomials

Reviewed 14 December 2026. This is an auxiliary structural result for the full
coprime parameter range, not an unrestricted factorization classification.

Let
\[
L_{a,b}(X)=X^{2b}-X^{b+a}-X^b-X^{b-a}+1,
\qquad 0<a<b,\quad\gcd(a,b)=1.
\]

## 1. Exact published theorem and applicability

The publisher's PDF of Filaseta–Solan, *An extension of a theorem of
Ljunggren*, Math. Scand. 84 (1999), 5–10, was opened and its Theorem 2 on
printed page 7 checked visually:

<https://journals.msp.org/mscand/article/download/968/967/999>.

The theorem applies to a five-term polynomial with strictly decreasing
positive interior exponents, arbitrary coefficient signs, and absolute
coefficient sum 25 for the product with its reciprocal. Its conclusion is
that every integral factorization has a reciprocal factor. The definition
of reciprocal on printed page 6 allows either sign in the reciprocal
identity. No positivity assumption is present in Theorem 2.

Set \(n=2b,m=b+a,p=b,q=b-a\) and choose the three interior signs negative
and the constant sign positive. The strict exponent inequalities hold.
Also \(L^*=L\), where \(f^*(X)=X^{\deg f}f(1/X)\), so the needed product
is exactly \(L^2\).

Write \(L=A-B\), where
\(A=1+X^{2b}\) and \(B=X^{b-a}+X^b+X^{b+a}\). In \(L^2\), the negative
contributions occur at
\[
b-a,b,b+a,3b-a,3b,3b+a,
\]
and the positive contributions at
\[
0,2b-2a,2b-a,2b,2b+a,2b+2a,4b.
\]
Reflection about \(2b\) reduces all possible opposite-sign collisions to
comparisons of \(b-a,b,b+a\) against \(2b-2a,2b-a\). Under \(0<a<b\),
these occur only for \(b=2a\) or \(b=3a\). Thus, outside those two ratios,
there is no cancellation and
\(\|L^2\|_1=(2+3)^2=25\).

For an integral factorization \(L=gh\), suppose \(g\) is not reciprocal
in either sign. The cited theorem makes \(h^*=\epsilon h\),
\(\epsilon\in\{1,-1\}\). Then
\(gh=L=L^*=g^*h^*=\epsilon g^*h\), and cancellation gives
\(g=\epsilon g^*\), a contradiction. Gauss's lemma therefore proves that
every monic rational irreducible factor is reciprocal up to sign.

## 2. Exceptional ratios and signs

Coprimality reduces the excluded ratios to \((a,b)=(1,2),(1,3)\).
Their trace polynomials are
\[
Y^2-Y-3,\qquad Y^3-4Y-1.
\]
The first is irreducible by discriminant 13. The second is irreducible by
the rational-root test. Each has a real root in \((-2,2)\): for the
quadratic use \((-2,-1)\), and for the cubic the sign-change intervals
\((-2,-1),(-1,0),(2,3)\) also establish total reality.

Choose such a real root \(y\) of the relevant irreducible trace polynomial.
The field \(\mathbb Q(y)\) in this embedding is real, while each root of
\(X^2-yX+1\) is nonreal. Hence the quadratic is irreducible over this
field. A lifted root therefore has degree twice the trace degree, proving
irreducibility of the degree-four or degree-six polynomial. Total reality
of the entire trace field is more than this step requires; one real trace
root in \((-2,2)\) suffices.

Finally \(L(1)=-1\). At \(-1\), the values are 1 when both \(a,b\) are
odd, 3 when \(a\) is odd and \(b\) is even, and 5 when \(a\) is even and
\(b\) is odd. Thus no factor is \(X-1\) or \(X+1\). An anti-reciprocal
factor vanishes at 1, and a strictly reciprocal factor of odd degree
vanishes at \(-1\). Consequently every monic irreducible factor of \(L\)
is strictly reciprocal and has even degree.

## 3. Complete preservation of irreducible factors under trace lifting

Define \(S_0(Y)=2,S_1(Y)=Y\), and
\(S_{j+1}(Y)=YS_j(Y)-S_{j-1}(Y)\). Then
\(S_j(X+X^{-1})=X^j+X^{-j}\). Let
\[
Q_{a,b}(Y)=S_b(Y)-S_a(Y)-1
=\prod_i q_i(Y)^{e_i}
\]
be its monic irreducible factorization over \(\mathbb Q\), and put
\(d_i=\deg q_i\). Gauss's lemma gives \(q_i\in\mathbb Z[Y]\).
The exact identity is
\[
L_{a,b}(X)=X^bQ_{a,b}(X+X^{-1})
=\prod_i\left[X^{d_i}q_i(X+X^{-1})\right]^{e_i}.
\]
Every displayed bracket is monic integral of degree \(2d_i\) and constant
term 1. The exponent balance is \(\sum_i e_i d_i=b\).

To prove a bracket irreducible, let a monic irreducible polynomial \(h\)
divide it. Then \(h\mid L\), so the preceding theorem gives
\(\deg h=2r\) and \(h^*=h\). If
\(h=\sum_{j=0}^{2r}a_jX^j\), its reciprocal symmetry gives
\[
X^{-r}h(X)
=a_r+\sum_{k=1}^{r}a_{r+k}(X^k+X^{-k})
=H(X+X^{-1}),
\]
where
\(H(Y)=a_r+\sum_{k=1}^{r}a_{r+k}S_k(Y)\) is monic integral of degree
\(r\).

Choose a root \(\alpha\ne0\) of \(h\). The number
\(y=\alpha+\alpha^{-1}\) is a common root of \(H\) and \(q_i\).
Irreducibility of \(q_i\) gives \(q_i\mid H\). Divisibility of \(h\)
into the bracket gives \(r\le d_i\). Since \(q_i\mid H\), also
\(d_i\le r\). Hence \(H=q_i\), and \(h\) is the entire bracket.

Thus the displayed identity is the complete irreducible factorization of
\(L\) once the factors \(q_i\) are known. Distinct \(q_i\) have distinct
lifts, and their exponents are preserved. In particular, \(L\) is
irreducible over \(\mathbb Q\) if and only if its trace polynomial \(Q\)
is irreducible. No real-rootedness assumption is used in this general
corollary.

## 4. Status boundary

This transfer rule does not determine the factors of \(Q_{a,b}\) for
unbounded coprime \(a,b\). It does not prove that the noncyclotomic residual
of \(L_{a,b}\) is always irreducible. It is appropriate as a full-scope
auxiliary theorem in the report, while the original catalogue row retains
its Partial status.
