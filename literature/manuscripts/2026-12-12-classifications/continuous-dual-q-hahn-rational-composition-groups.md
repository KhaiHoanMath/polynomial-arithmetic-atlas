# Continuous dual q-Hahn under rational composition

<span id="continuous-dual-q-hahn-rational-composition-groups-theorem"></span>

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

Put \(A=ab,\ B=ac\). With \(Y=\cos\theta\), the continuous dual \(q\)-Hahn polynomial multiplied by \(a^n\) is
\[
\begin{aligned}
F_n(Y)&=\sum_{j=0}^n r_j q^j D_j(A)D_j(B)P_j^*(Y),\\
P_j^*(Y)&=\prod_{i=0}^{j-1}(1-2aYq^i+a^2 q^{2i}).
\end{aligned}
\]
The polynomial formula follows from pairing the factors with upper parameters \(ae^{\mathrm i\theta},ae^{-\mathrm i\theta}\).

## The composition and its groups

Take any fixed \(G=U/V\in k(X)\) of degree \(e\ge1\), with \(\gcd(U,V)=1\), independent of \(\mathbf t\). The substitution is in the polynomial coordinate \(Y=\cos\theta\). For each admissible \(n\ge1\),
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

The independent coordinates \(a,A,B\) recover \(b=A/a,\ c=B/a\). Each spectral factor has leading coefficient \(-2aq^i\). Removing this and the factors \(-q^i\) from the lower parameters gives the [second Newton pencil](newton-pencil-composition-groups.html#pencils) with
\[
\begin{aligned}
a_i=b_i&=q^{-i},\qquad c_i=\frac{aq^i+a^{-1}q^{-i}}2,\\
\lambda_j&=(-2a)^j q^{n(n-1)-\binom j2+j}r_j .
\end{aligned}
\]
Every coefficient is nonzero and the spectral nodes are pairwise distinct by independence of \(a\) and distinctness of the powers \(q^i\). The polynomial expression involves only \(Y\), so no angular extension is needed.

The inverse formulas for \(a,b,c\) are Laurent monomials. Since all denominator nodes are nonzero, the [monomial criterion](newton-pencil-composition-groups.html#torus-inertia) applies. The scalar in \(\lambda_j\) follows from the [geometric grid calculation](newton-pencil-composition-groups.html#q-coefficients) with the spectral leading factors just identified.

## The reciprocal polynomial

For \(G=(X+X^{-1})/2\), the equation \(X^2-2YX+1=0\) has discriminant \(4(Y^2-1)\). Its two simple zeros give geometric and arithmetic groups \(C_2\). Thus the reciprocal polynomial
\[
X^n F_n\!\left(\frac{X+X^{-1}}{2}\right)
\]
is irreducible of degree \(2n\), with both groups \(C_2\wr S_n\) and constants \(k\). The action allows every permutation of the reciprocal pairs and independent exchanges within each pair.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (3.3.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=70). The [earlier proof of composition irreducibility](continuous-dual-q-hahn-hypergeometric-rational-compositions.html) uses denominator reversal.

For the factorization at exceptional bases see the [separate root-of-unity analysis](continuous-dual-q-hahn-askey-wilson-complex-bases.html).
