# Dual q-Hahn under rational composition

<span id="dual-q-hahn-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(\gamma,\delta,B\) algebraically independent over \(k\). The base \(q\) is either an additional independent parameter or a fixed element of \(k^\times\) such that \(q^j\ne1\) for \(1\le j\le n\). Thus a root of unity of order \(\ell\) is allowed in degrees \(n<\ell\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the products
\[
\begin{aligned}
(u;q)_j&=\prod_{i=0}^{j-1}(1-uq^i),\\
D_j(u)&=(uq^j;q)_{n-j},\qquad
r_j=\frac{(q^{-n};q)_j}{(q;q)_j}.
\end{aligned}
\]

Write \(A=\gamma q,\ T=\gamma\delta q\) and use \(B\) in place of \(q^{-N}\). The lattice coordinate is \(Y=q^{-x}+Tq^x\). Clearing the two lower parameters in the terminating series gives
\[
\begin{aligned}
F_n(Y)&=\sum_{j=0}^n r_j q^j D_j(A)D_j(B)P_j^*(Y),\\
P_j^*(Y)&=\prod_{i=0}^{j-1}(1-Yq^i+Tq^{2i}).
\end{aligned}
\]
Thus \(F_n\) differs from the dual \(q\)-Hahn polynomial by the unit \((A;q)_n(B;q)_n\).

## The composition and its groups

Take any fixed \(G=U/V\in k(X)\) of degree \(e\ge1\), with \(\gcd(U,V)=1\), independent of \(\mathbf t\). The substitution is in the polynomial coordinate \(Y=q^{-x}+\gamma\delta q^{x+1}\). For each admissible \(n\ge1\),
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

The paired upper parameters give
\[
(1-q^{-x+i})(1-Tq^{x+i})=1-Yq^i+Tq^{2i}.
\]
The coordinates are independent since \(\gamma=A/q,\ \delta=T/A\). Over the field containing \(T,q\), take out the factors \(-q^i\) in each linear factor in \(A,B,Y\). The [second Newton pencil](newton-pencil-composition-groups.html#pencils) has
\[
\begin{aligned}
a_i=b_i&=q^{-i},\qquad c_i=q^{-i}+Tq^i,\\
\lambda_j&=(-1)^j q^{n(n-1)-\binom j2+j}r_j.
\end{aligned}
\]
The spectral nodes have distinct \(T\)-coefficients, and every \(r_j\) is nonzero. This proves the result in the polynomial coordinate \(Y\).

The inverse formulas for \(\gamma,\delta,B\) are Laurent monomials. Since all denominator nodes are nonzero, the [monomial criterion](newton-pencil-composition-groups.html#torus-inertia) applies. The scalar in \(\lambda_j\) follows from the [geometric grid calculation](newton-pencil-composition-groups.html#q-coefficients) with the spectral leading factors just identified.

## The multiplicative lattice

To recover the variable \(X=q^{-x}\), use \(G_T(X)=X+T/X\). Since this map depends on \(T\), first treat \(T\) as part of the coefficient field. The discriminant \(Y^2-4T\) has simple zeros, so both map groups are \(C_2\), with no extra constants over \(k(T)\). The geometric group over the larger algebraically closed constants \(\overline{k(T)}\) reaches the full upper bound. Consequently
\[
X^n F_n(X+T/X)
\]
is irreducible of degree \(2n\) over the original independent parameter field. Both groups are \(C_2\wr S_n\), with constants \(k\). The two members of a pair have product \(T\).

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (3.7.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=80). The [earlier proof of composition irreducibility](dual-q-hahn-hypergeometric-rational-compositions.html) uses denominator reversal.
