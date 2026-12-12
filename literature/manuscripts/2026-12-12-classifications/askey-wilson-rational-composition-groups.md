# Askey–Wilson under rational composition

<span id="askey-wilson-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(a,b,c,d\) algebraically independent over \(k\). The base \(q\) is either an additional independent parameter or a fixed element of \(k^\times\) such that \(q^j\ne1\) for \(1\le j\le n\). Thus a root of unity of order \(\ell\) is allowed in degrees \(n<\ell\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the products
\[
\begin{aligned}
(u;q)_j&=\prod_{i=0}^{j-1}(1-uq^i),\\
D_j(u)&=(uq^j;q)_{n-j},\qquad
r_j=\frac{(q^{-n};q)_j}{(q;q)_j}.
\end{aligned}
\]

Put \(A=ab\), \(B=ac\), \(D=(ac)(ad)\) and \(C=abcdq^{n-1}\). The Askey–Wilson polynomial multiplied by \(a^n\) is
\[
\begin{aligned}
F_n(Y)&=\sum_{j=0}^n r_j q^j(C;q)_j D_j(A) R_j P_j^*(Y),\\
R_j&=D_j(B)D_j(D/B),\\
P_j^*(Y)&=\prod_{i=0}^{j-1}(1-2aYq^i+a^2q^{2i}).
\end{aligned}
\]
The spectral coordinate \(Y=\cos\theta\) comes from pairing \(ae^{\mathrm i\theta}\) and \(ae^{-\mathrm i\theta}\).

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

Use independent \(a,A,B,D\). Then
\[
\begin{aligned}
b&=A/a,&\quad c&=B/a,\\
d&=D/(aB),& C&=ADq^{n-1}/a^2.
\end{aligned}
\]
Set \(Z=B+D/B\). The paired lower parameters give
\[
R_j=\prod_{i=j}^{n-1}(1-Zq^i+Dq^{2i}).
\]
Taking out leading factors in \(A,Z,Y\) gives the [second Newton pencil](newton-pencil-composition-groups.html#pencils) with
\[
\begin{aligned}
a_i&=q^{-i},\qquad b_i=q^{-i}+Dq^i,\\
c_i&=(aq^i+a^{-1}q^{-i})/2,\\
\lambda_j&=(-2a)^j q^{n(n-1)-\binom j2+j}r_j(C;q)_j .
\end{aligned}
\]
Independence of \(a,D\) gives distinct entries in each list. The polynomial \((C;q)_j\) has \(A\)-degree \(j\) and is nonzero at every \(A=q^{-l}\), since \(D\) is independent.

The [second-coordinate theorem](newton-pencil-composition-groups.html#separate-rational-changes) already allows the quadratic change. Its ramification divisor also gives a direct check. The change back to \(B\) has discriminant \(Z^2-4D\). At \(A=q^{1-n}\) only the top term survives, giving the distinct spectral nodes even on the discriminant locus. They vary with \(a\), so generically they avoid every fixed branch value of \(G\) and \(G(\infty)\). The [quadratic descent test](newton-pencil-composition-groups.html#quadratic-descent) preserves the two groups over the original parameter field.

The [monomial criterion](newton-pencil-composition-groups.html#torus-inertia) now applies. At the nongrid and grid divisors, and at a transposition near \(A=q^{1-n}\) with \(Z\) large for \(n\ge2\), the coordinates \(A,D,a,q\) are units. At their generic points the quadratic change is unramified and \(B\) is a unit because \(B(D/B)=D\) and \(B+D/B=Z\) is finite. The displayed inverse formulas give units in all original coordinates.

## The reciprocal polynomial {#the-reciprocal-polynomial}

For \(G=(X+X^{-1})/2\), the equation \(X^2-2YX+1=0\) has discriminant \(4(Y^2-1)\). Its two simple zeros give geometric and arithmetic groups \(C_2\). Thus the reciprocal polynomial
\[
X^n F_n\!\left(\frac{X+X^{-1}}{2}\right)
\]
is irreducible of degree \(2n\), with both groups \(C_2\wr S_n\) and constants \(k\). The action allows every permutation of the reciprocal pairs and independent exchanges within each pair.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (3.1.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=65). See also [DLMF 18.28.1](https://dlmf.nist.gov/18.28.E1). The [earlier proof of composition irreducibility](askey-wilson-hypergeometric-rational-compositions.html) uses denominator reversal.

The [exceptional-base theorem](askey-wilson-askey-wilson-complex-bases.html) treats periodic factors outside the present degree restriction.
