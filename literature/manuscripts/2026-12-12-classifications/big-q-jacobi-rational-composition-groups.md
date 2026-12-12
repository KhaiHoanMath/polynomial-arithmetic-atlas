# Big q-Jacobi under rational composition

<span id="big-q-jacobi-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(a,b,c\) algebraically independent over \(k\). The base \(q\) is either an additional independent parameter or a fixed element of \(k^\times\) such that \(q^j\ne1\) for \(1\le j\le n\). Thus a root of unity of order \(\ell\) is allowed in degrees \(n<\ell\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the products
\[
\begin{aligned}
(u;q)_j&=\prod_{i=0}^{j-1}(1-uq^i),\\
D_j(u)&=(uq^j;q)_{n-j},\qquad
r_j=\frac{(q^{-n};q)_j}{(q;q)_j}.
\end{aligned}
\]

Put \(A=aq,\ B=cq,\ C=abq^{n+1}\). The polynomial with its parameter denominators cleared is
\[
\begin{aligned}
F_n(Y)&=(A;q)_n(B;q)_n P_n(Y;a,b,c;q)\\
&=\sum_{j=0}^n t_j D_j(A)D_j(B)(Y;q)_j,\\
t_j&=r_j q^j(C;q)_j.
\end{aligned}
\]
The polynomial variable enters as an upper parameter of the series.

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

One recovers
\[
a=A/q,\qquad c=B/q,\qquad b=C/(Aq^n).
\]
Thus \(C\) is independent of \(A,B\), and \((C;q)_j\ne0\). By the [geometric grid calculation](newton-pencil-composition-groups.html#q-coefficients), all three lists are \(q^{-i}\) and the coefficient in the second Newton pencil is
\[
\lambda_j=(-1)^j q^{n(n-1)-\binom j2+j}r_j(C;q)_j.
\]
The nodes are distinct within each list, and every coefficient is a nonzero constant over \(k(q,C)\). The pencil theorem gives the full groups. The [monomial criterion](newton-pencil-composition-groups.html#torus-inertia) follows from the displayed Laurent monomials and the nonzero nodes.

Here the third parameter enters only through the second coordinate \(B=cq\). The full groups therefore also survive every [nonconstant rational change](newton-pencil-composition-groups.html#separate-rational-changes) of \(c\) alone. A fixed value of \(c\) needs a separate argument.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (3.5.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=75). See also [DLMF 18.27.5](https://dlmf.nist.gov/18.27.E5). The [earlier proof of composition irreducibility](denominator-reversal-hypergeometric-rational-compositions.html) uses denominator reversal.

The [fixed third parameter theorem](big-q-jacobi-fixed-third-groups.html) treats prescribed admissible \(c\).
