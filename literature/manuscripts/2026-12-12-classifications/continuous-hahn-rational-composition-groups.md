# Continuous Hahn under rational composition

<span id="continuous-hahn-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero containing \(i\) with \(i^2=-1\). Take \(a,b,c,d\) algebraically independent over \(k\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the rising factorial \((u)_j=\prod_{l=0}^{j-1}(u+l)\) and put \(D_j(u)=(u+j)_{n-j}\).

Take \(A=a+c\), \(B=a+d\) and \(C=n+a+b+c+d-1\). The continuous Hahn polynomial in the usual variable satisfies
\[
\begin{aligned}
F_n(Y)&=n!\,i^{-n}p_n(Y;a,b,c,d)\\
&=\sum_{j=0}^n t_j D_j(A)D_j(B)(a+iY)_j,\\
t_j&=\frac{(-n)_j(C)_j}{j!}.
\end{aligned}
\]
No complex conjugacy conditions are imposed on the parameters.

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

The same conclusions hold after any [dominant monomial substitution](newton-pencil-composition-groups.html#torus-inertia) of the independent parameters \(\mathbf t\).

## Proof

Retain \(a\) and recover \(c=A-a\), \(d=B-a\) and \(b=C-n+1+a-A-B\). The spectral factor is
\[
(a+iY)_j=i^j\prod_{l=0}^{j-1}(Y-i(a+l)).
\]
Apply the [second Newton pencil](newton-pencil-composition-groups.html#pencils) over \(k(a,C)\) with \(a_l=b_l=-l\), \(c_l=i(a+l)\) and \(\lambda_j=i^j(-n)_j(C)_j/j!\). Its coefficients are nonzero and the nodes in each list are distinct.

For the [monomial assertion](newton-pencil-composition-groups.html#torus-inertia) the omitted lines are \(A=a,\ B=a,\ A+B=C-n+1+a\). A nongrid evaluation has a nonzero \(A^nB^n\) term and is irreducible, so cannot be any of these lines. No grid divisor \(A=-l\) is among them, and the transposition near \(A=1-n\) with \(B\) large is also away from all three lines.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (1.4.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=33). For the conjugate-parameter specialization see [DLMF 18.20.9](https://dlmf.nist.gov/18.20.E9). The [earlier proof of composition irreducibility](continuous-hahn-hypergeometric-rational-compositions.html) uses denominator reversal.
