# Quantum q-Krawtchouk under rational composition

<span id="quantum-q-krawtchouk-rational-composition-groups-theorem"></span>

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

Use the formal cutoff coordinate \(B\) in place of \(q^{-N}\), and write \(A=B,\ z=pq^{n+1}\). The quantum polynomial with lower parameter cleared is
\[
F_n(Y)=\sum_{j=0}^n r_jD_j(A)(Y;q)_j z^j .
\]
Here \(Y=q^{-x}\). The free argument \(pq^{n+1}\) identifies the quantum version of the family.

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
The cutoff is the single lower parameter of the quantum series. Its independent coordinates \(A,z\) recover \(B=A\) and \(p=zq^{-n-1}\). Thus the two pencil parameters are independent and the coefficients are nonzero. Distinctness and nonvanishing of the nodes give both the pencil theorem and the [monomial criterion](newton-pencil-composition-groups.html#torus-inertia) in the original coordinates.

The occurrence of \(p\) only in the series argument gives an extra conclusion. The full groups persist under any [nonconstant rational change](newton-pencil-composition-groups.html#separate-rational-changes) of \(p\) alone. The cutoff coordinate \(B\) remains independent in this assertion.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (3.14.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=98). The [earlier proof of composition irreducibility](denominator-reversal-hypergeometric-rational-compositions.html) uses denominator reversal.

The case of an actual integer cutoff is addressed in the [fixed-cutoff classification](quantum-q-krawtchouk-rational-classification.html).
