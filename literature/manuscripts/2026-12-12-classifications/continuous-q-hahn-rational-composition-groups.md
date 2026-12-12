# Continuous q-Hahn under rational composition

<span id="continuous-q-hahn-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(a,b,c,d\) algebraically independent over \(k\). The angular multiplier \(z\) is either a nonzero element of \(k\) or an independent parameter. The base \(q\) is either an additional independent parameter or a fixed element of \(k^\times\) such that \(q^j\ne1\) for \(1\le j\le n\). Thus a root of unity of order \(\ell\) is allowed in degrees \(n<\ell\). Write \(\mathbf t\) for the tuple of all independent parameters.

For the angular notation write \(z=e^{\mathrm i\phi}\), \(Y=\cos(\theta+\phi)\). Algebraically, \(z\) is a multiplicative parameter and \(Y\) is the polynomial argument. Let
\[
\begin{aligned}
A&=abz^2,\qquad B=ac,\qquad L=ad,\\
C&=abcdq^{n-1},\\
D_j(v)&=\prod_{i=j}^{n-1}(1-vq^i),\\
P_j^*(Y)&=\prod_{i=0}^{j-1}(1-2azYq^i+a^2z^2q^{2i}).
\end{aligned}
\]
With \((v;q)_j=\prod_{i=0}^{j-1}(1-vq^i)\), put
\[
\begin{aligned}
r_j&=\frac{(q^{-n};q)_j}{(q;q)_j},\\
R_j&=D_j(B)D_j(L),\\
F_n(Y)&=\sum_{j=0}^n r_jq^j(C;q)_j D_j(A)R_jP_j^*(Y).
\end{aligned}
\]
This is \((az)^n\) times the continuous \(q\)-Hahn polynomial. The formula is rational in the parameters for every allowed \(z\).

## The composition and its groups

Take any fixed \(G=U/V\in k(X)\) of degree \(e\ge1\), with \(\gcd(U,V)=1\), independent of \(\mathbf t\). The substitution is in the polynomial coordinate \(Y=\cos(\theta+\phi)\). For each admissible \(n\ge1\),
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

Set
\[
a'=az,\quad b'=bz,\quad c'=c/z,\quad d'=d/z .
\]
Then \(a'b'=A,\ a'c'=B,\ a'd'=L\) and \(a'b'c'd'=abcd\). The product \(P_j^*(Y)\) is the corresponding Askey–Wilson spectral factor with parameter \(a'\). Thus the displayed finite sum equals the [normalized Askey–Wilson polynomial](askey-wilson-rational-composition-groups.html) in exactly the same \(Y\), and \(G\) remains independent of the family parameters.

When \(z\) is fixed the change is an automorphism of the four-parameter field. When \(z\) is independent, retain it as an extra coordinate to obtain a birational map. Adjoining this extra variable preserves both splitting groups and the constant field.

The parameter change is itself monomial with an integral monomial inverse, retaining \(z\) when independent. A dominant monomial change followed by projection onto the independent Askey–Wilson parameters is still dominant. The [Askey–Wilson theorem](askey-wilson-rational-composition-groups.html) therefore proves the simultaneous monomial assertion.

## The reciprocal polynomial

The angular change preserves the inverse pair \(X,X^{-1}\) corresponding to \(Y=(X+X^{-1})/2\). The [Askey–Wilson calculation](askey-wilson-rational-composition-groups.html#the-reciprocal-polynomial) therefore gives the same two groups for the polynomial
\[
X^n F_n\!\left(\frac{X+X^{-1}}{2}\right).
\]
It is irreducible of degree \(2n\), with both groups \(C_2\wr S_n\) and constants \(k\), for every permitted choice of the angular multiplier.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (3.4.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=73) and [§4.4, printed p. 124](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=126). The [earlier proof of composition irreducibility](continuous-q-hahn-hypergeometric-rational-compositions.html) uses denominator reversal.

See the [exceptional-base calculation](continuous-q-hahn-askey-wilson-complex-bases.html) for the scope of the periodic factors.
