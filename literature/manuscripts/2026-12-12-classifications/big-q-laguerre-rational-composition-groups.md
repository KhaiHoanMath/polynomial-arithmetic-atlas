# Big q-Laguerre under rational composition

<span id="big-q-laguerre-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(a,b\) algebraically independent over \(k\). The base \(q\) is either an additional independent parameter or a fixed element of \(k^\times\) such that \(q^j\ne1\) for \(1\le j\le n\). Thus a root of unity of order \(\ell\) is allowed in degrees \(n<\ell\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the products
\[
\begin{aligned}
(u;q)_j&=\prod_{i=0}^{j-1}(1-uq^i),\\
D_j(u)&=(uq^j;q)_{n-j},\qquad
r_j=\frac{(q^{-n};q)_j}{(q;q)_j}.
\end{aligned}
\]

Set \(A=aq,\ B=bq\). Both lower parameters vary, and the upper parameter zero contributes the factor \((0;q)_j=1\). Thus
\[
\begin{aligned}
F_n(Y)&=(A;q)_n(B;q)_n P_n(Y;a,b;q)\\
&=\sum_{j=0}^n r_j q^j D_j(A)D_j(B)(Y;q)_j .
\end{aligned}
\]

## The composition and its groups

Take any fixed \(G=U/V\in k(X)\) of degree \(e\ge1\), with \(\gcd(U,V)=1\), independent of \(\mathbf t\). The substitution is in the polynomial coordinate \(Y=x\). For each admissible \(n\ge1\),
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

The inverse formulas are \(a=A/q,\ b=B/q\). Because the upper parameter is zero, the [geometric grid calculation](newton-pencil-composition-groups.html#q-coefficients) with \(C=0\) gives the second Newton pencil with
\[
\begin{aligned}
a_i=b_i=c_i&=q^{-i},\\
\lambda_j&=(-1)^j q^{n(n-1)-\binom j2+j}r_j.
\end{aligned}
\]
The distinct power nodes and nonzero scalar coefficients give the full groups. The inverse formulas are Laurent monomials and no node is zero, so the [monomial criterion](newton-pencil-composition-groups.html#torus-inertia) applies.

The defining sum is unchanged by interchanging \(a,b\). Either one may therefore play the role of the second variable. The [separate changes theorem](newton-pencil-composition-groups.html#separate-rational-changes) allows every nonconstant rational change of one shape with the other independent and unchanged.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (3.11.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=93). The [earlier proof of composition irreducibility](denominator-reversal-hypergeometric-rational-compositions.html) uses denominator reversal.

The [fixed-parameter classification](big-q-laguerre-q-laguerre-rational-compositions.html) treats the distinct case in which a shape is prescribed.
