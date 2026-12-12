# q-Racah under rational composition

<span id="q-racah-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(\alpha,\beta,\gamma,\delta\) algebraically independent over \(k\). The base \(q\) is either an additional independent parameter or a fixed element of \(k^\times\) such that \(q^j\ne1\) for \(1\le j\le n\). Thus a root of unity of order \(\ell\) is allowed in degrees \(n<\ell\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the products
\[
\begin{aligned}
(u;q)_j&=\prod_{i=0}^{j-1}(1-uq^i),\\
D_j(u)&=(uq^j;q)_{n-j},\qquad
r_j=\frac{(q^{-n};q)_j}{(q;q)_j}.
\end{aligned}
\]

Retain all four parameters in the rational continuation, without imposing a finite-lattice identity. Put
\[
\begin{aligned}
A&=\alpha q,\qquad B=\gamma q,\qquad T=\gamma\delta q,\\
D&=(\gamma q)(\beta\delta q),\qquad C=\alpha\beta q^{n+1}.
\end{aligned}
\]
The paired upper parameters \(q^{-x},Tq^x\) have sum \(Y\) and product \(T\). Multiplying the \(q\)-Racah polynomial by \((A;q)_n(B;q)_n(D/B;q)_n\) gives
\[
\begin{aligned}
F_n(Y)&=\sum_{j=0}^n r_jq^j(C;q)_j D_j(A)R_jP_j^*(Y),\\
R_j&=D_j(B)D_j(D/B),\\
P_j^*(Y)&=\prod_{i=0}^{j-1}(1-Yq^i+Tq^{2i}).
\end{aligned}
\]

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

The variables \(A,B,D,T\) are independent, with
\[
\begin{aligned}
\alpha&=A/q,&\quad \gamma&=B/q,\\
\beta&=D/(Tq),& \delta&=T/B.
\end{aligned}
\]
Thus \(C=ADq^{n-1}/T\). With \(Z=B+D/B\), one obtains
\[
R_j=\prod_{i=j}^{n-1}(1-Zq^i+Dq^{2i}).
\]
Removing the leading factors in \(A,Z,Y\) gives the [second Newton pencil](newton-pencil-composition-groups.html#pencils) with
\[
\begin{aligned}
a_i&=q^{-i},\qquad b_i=q^{-i}+Dq^i,\\
c_i&=q^{-i}+Tq^i,\\
\lambda_j&=(-1)^j q^{n(n-1)-\binom j2+j}r_j(C;q)_j .
\end{aligned}
\]
Independence of \(D,T\) gives distinct nodes within each list, and \((C;q)_j\) has \(A\)-degree \(j\) with no zero at the required \(A=q^{-l}\).

The [second-coordinate theorem](newton-pencil-composition-groups.html#separate-rational-changes) already allows the quadratic change. Its ramification divisor also gives a direct check. At \(A=q^{1-n}\) only the top term remains, including along \(Z^2-4D=0\). Its simple spectral roots all vary with \(T\), so generically they avoid the fixed branch values and \(G(\infty)\). Thus the [quadratic descent test](newton-pencil-composition-groups.html#quadratic-descent) preserves the whole group on passing from \(Z\) to \(B\).

For the [monomial criterion](newton-pencil-composition-groups.html#torus-inertia), the nongrid and grid divisors have \(A,D,T,q\) units. A transposition for \(n\ge2\) can be taken near \(A=q^{1-n}\) with \(Z\) large. Generically the quadratic change is unramified there and \(B\) is a unit at every required divisor, by \(B^2-ZB+D=0\). All original parameters are therefore units by the inverse formulas.

## The multiplicative lattice

To recover the variable \(X=q^{-x}\), use \(G_T(X)=X+T/X\). Since this map depends on \(T\), first treat \(T\) as part of the coefficient field. The discriminant \(Y^2-4T\) has simple zeros, so both map groups are \(C_2\), with no extra constants over \(k(T)\). In the quadratic descent at \(A=q^{1-n}\), the discriminant evaluated at a spectral node is
\[
(q^{-i}+Tq^i)^2-4T=(q^{-i}-Tq^i)^2\ne0.
\]
Hence both branch values are avoided and descent remains valid. The geometric group over the larger algebraically closed constants \(\overline{k(T)}\) reaches the full upper bound. Consequently
\[
X^n F_n(X+T/X)
\]
is irreducible of degree \(2n\) over the original independent parameter field. Both groups are \(C_2\wr S_n\), with constants \(k\). The two members of a pair have product \(T\).

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (3.2.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=68). See also [DLMF 18.28.19](https://dlmf.nist.gov/18.28.E19). The [earlier proof of composition irreducibility](q-racah-hypergeometric-rational-compositions.html) uses denominator reversal.
