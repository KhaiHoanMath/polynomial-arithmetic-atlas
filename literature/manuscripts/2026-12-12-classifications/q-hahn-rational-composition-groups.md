# q-Hahn under rational composition

<span id="q-hahn-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(\alpha,\beta,B\) algebraically independent over \(k\). The base \(q\) is either an additional independent parameter or a fixed element of \(k^\times\) such that \(q^j\ne1\) for \(1\le j\le n\). Thus a root of unity of order \(\ell\) is allowed in degrees \(n<\ell\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the products
\[
\begin{aligned}
(u;q)_j&=\prod_{i=0}^{j-1}(1-uq^i),\\
D_j(u)&=(uq^j;q)_{n-j},\qquad
r_j=\frac{(q^{-n};q)_j}{(q;q)_j}.
\end{aligned}
\]

Use the independent parameter \(B\) in place of \(q^{-N}\) and set \(A=\alpha q,\ C=\alpha\beta q^{n+1}\). Multiplying the terminating \(q\)-Hahn polynomial by \((A;q)_n(B;q)_n\) gives
\[
\begin{aligned}
F_n(Y)&=\sum_{j=0}^n t_j D_j(A)D_j(B)(Y;q)_j,\\
t_j&=r_j q^j (C;q)_j.
\end{aligned}
\]
The spectral argument is \(Y=q^{-x}\).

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

The inverse formulas
\[
\alpha=A/q,\qquad \beta=C/(Aq^n)
\]
make \(C\) independent of both lower parameters \(A,B\). In particular \((C;q)_j\ne0\). The [geometric grid calculation](newton-pencil-composition-groups.html#q-coefficients) gives the second pencil with
\[
\begin{aligned}
a_i=b_i=c_i&=q^{-i},\\
\lambda_j&=(-1)^j q^{n(n-1)-\binom j2+j}r_j(C;q)_j.
\end{aligned}
\]
Every node list has distinct entries and \(\lambda_j\) is a nonzero constant over \(k(q,C)\). Thus the pencil theorem applies. The inverse formulas are Laurent monomials and no grid value is zero, so the [monomial criterion](newton-pencil-composition-groups.html#torus-inertia) holds in the original coordinates.

The full groups also persist under an arbitrary [nonconstant rational change](newton-pencil-composition-groups.html#separate-rational-changes) of \(B\) alone. Setting \(B\) equal to a constant loses independence and needs a separate argument.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (3.6.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=78). See also [DLMF 18.27.3](https://dlmf.nist.gov/18.27.E3). The [earlier proof of composition irreducibility](denominator-reversal-hypergeometric-rational-compositions.html) uses denominator reversal.

See the [fixed-cutoff theorem](q-hahn-fixed-cutoff-groups.html) for the independent two-shape version at prescribed admissible \(B\).
