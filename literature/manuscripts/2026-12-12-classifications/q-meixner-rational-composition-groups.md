# q-Meixner under rational composition

<span id="q-meixner-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(b,c\) algebraically independent over \(k\). The base \(q\) is either an additional independent parameter or a fixed element of \(k^\times\) such that \(q^j\ne1\) for \(1\le j\le n\). Thus a root of unity of order \(\ell\) is allowed in degrees \(n<\ell\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the products
\[
\begin{aligned}
(u;q)_j&=\prod_{i=0}^{j-1}(1-uq^i),\\
D_j(u)&=(uq^j;q)_{n-j},\qquad
r_j=\frac{(q^{-n};q)_j}{(q;q)_j}.
\end{aligned}
\]

Let \(A=bq,\ z=-q^{n+1}/c\). The polynomial argument is \(Y=q^{-x}\). Clearing the factor depending only on the lower parameter gives
\[
\begin{aligned}
F_n(Y)&=(A;q)_n M_n(Y;b,c;q)\\
&=\sum_{j=0}^n r_j D_j(A)(Y;q)_j z^j .
\end{aligned}
\]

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

The [geometric grid calculation](newton-pencil-composition-groups.html#q-coefficients) identifies the first Newton pencil with
\[
a_i=c_i=q^{-i},\qquad
\lambda_j=(-1)^n q^{\binom n2}r_j.
\]
The factor \(D_j(A)\) contributes the tail of the denominator grid, while \((Y;q)_j\) contributes the first \(j\) spectral nodes. The change is invertible since \(b=A/q,\ c=-q^{n+1}/z\). All coefficients are nonzero and all nodes in either list are distinct. The pencil theorem proves the asserted groups. Its [monomial criterion](newton-pencil-composition-groups.html#torus-inertia) applies because the nodes are nonzero and \(b,c\) are Laurent monomials up to scalars.

An additional consequence of [separate changes](newton-pencil-composition-groups.html#separate-rational-changes) is that \(c\) alone can be replaced by **any** nonconstant rational function of a new independent variable. This changes only \(z\). It preserves the full composition group, even if the function of that variable is ramified over some of the \(q\)-grid values.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (3.13.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=97). The [earlier proof of composition irreducibility](denominator-reversal-hypergeometric-rational-compositions.html) uses denominator reversal.

The [fixed-shape theorem](q-meixner-q-meixner-krawtchouk-rational-compositions.html) keeps \(b\) fixed and has different exceptional cases.
