# Affine q-Krawtchouk under rational composition

<span id="affine-q-krawtchouk-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(p,B\) algebraically independent over \(k\). The base \(q\) is either an additional independent parameter or a fixed element of \(k^\times\) such that \(q^j\ne1\) for \(1\le j\le n\). Thus a root of unity of order \(\ell\) is allowed in degrees \(n<\ell\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the products
\[
\begin{aligned}
(u;q)_j&=\prod_{i=0}^{j-1}(1-uq^i),\\
D_j(u)&=(uq^j;q)_{n-j},\qquad
r_j=\frac{(q^{-n};q)_j}{(q;q)_j}.
\end{aligned}
\]

Take the cutoff coordinate \(B\) in place of \(q^{-N}\) and put \(A=pq\). The affine polynomial multiplied by \((A;q)_n(B;q)_n\) is
\[
F_n(Y)=\sum_{j=0}^n r_j q^j D_j(A)D_j(B)(Y;q)_j.
\]
The upper parameter zero contributes \((0;q)_j=1\). The variable \(Y=q^{-x}\) appears as a separate upper parameter.

## The composition and its groups

Take any fixed \(G=U/V\in k(X)\) of degree \(e\ge1\), with \(\gcd(U,V)=1\), independent of \(\mathbf t\). The substitution is in the polynomial coordinate \(Y=q^{-x}\). For each admissible \(n\ge1\),
\[
V(X)^n F_n(G(X))
\]
is irreducible of degree \(ne\) over both \(k(\mathbf t)\) and \(\bar k(\mathbf t)\). The index-zero polynomial is a unit.

Let \(H_{\rm ar}\) and \(H\) be the arithmetic and geometric groups of \(U(X)-YV(X)\) over \(k(Y)\) and \(\bar k(Y)\). Let \(K\) be the exact constant field of its arithmetic splitting field. Then the composition has groups
\[
\begin{aligned}
\mathcal G_{\rm geom}&=H^n\rtimes S_n,\\
\mathcal G_{\rm ar}&=J_n\rtimes S_n,\\
J_n&=\{(h_i)\in H_{\rm ar}^n:h_1|_K=\cdots=h_n|_K\}.
\end{aligned}
\]
The inverse images of individual roots of \(F_n\) form \(n\) blocks of size \(e\). The exact constant field is \(K\). For the original polynomial, \(G=X\) and both groups are \(S_n\).

The same conclusions hold after any [dominant monomial substitution](newton-pencil-composition-groups.html#torus-inertia) of the independent parameters \(\mathbf t\). A varying \(q\) may be among the transformed coordinates.

## Proof

In the [geometric grid calculation](newton-pencil-composition-groups.html#q-coefficients) put \(C=0\). This gives the second Newton pencil with
\[
\begin{aligned}
a_i=b_i=c_i&=q^{-i},\\
\lambda_j&=(-1)^j q^{n(n-1)-\binom j2+j}r_j.
\end{aligned}
\]
All coefficients are nonzero. The lower parameters are independent and recover \(p=A/q\) as well as the unchanged cutoff \(B\). Hence the pencil theorem applies. Since \(q^{-i}\ne0\) and the inverse formulas are Laurent monomials, the [monomial criterion](newton-pencil-composition-groups.html#torus-inertia) holds.

In addition, the formula is symmetric in the lower parameters \(A,B\). Using the [second-coordinate assertion](newton-pencil-composition-groups.html#separate-rational-changes), one can make any nonconstant rational change of **either** \(p\) or \(B\), leaving the other independent and unchanged. The full groups persist.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (3.16.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=102). The [earlier proof of composition irreducibility](denominator-reversal-hypergeometric-rational-compositions.html) uses denominator reversal.

See also the [fixed-cutoff classification](affine-q-krawtchouk-rational-classification.html).
