# Continuous dual Hahn under rational composition

<span id="continuous-dual-hahn-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(a,b,c\) algebraically independent over \(k\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the rising factorial \((u)_j=\prod_{i=0}^{j-1}(u+i)\) and put \(D_j(u)=(u+j)_{n-j}\).

For \(A=a+b,\ B=a+c\) the continuous dual Hahn polynomial has the finite expression
\[
\begin{aligned}
F_n(Y)&=S_n(Y;a,b,c)\\
&=\sum_{j=0}^n\frac{(-n)_j}{j!}D_j(A)D_j(B)P_j(Y),\\
P_j(Y)&=\prod_{i=0}^{j-1}\bigl(Y+(a+i)^2\bigr).
\end{aligned}
\]
Here \(S_n(Y;a,b,c)\) denotes the polynomial, while \(S_n\) in a group formula denotes the symmetric group.

## The composition and its groups

Take any fixed \(G=U/V\in k(X)\) of degree \(e\ge1\), with \(\gcd(U,V)=1\), independent of \(\mathbf t\). The substitution is in the polynomial coordinate \(Y=x^2\). For each admissible \(n\ge1\),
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

The pair of numerator factors satisfies
\[
(a+\mathrm i x)_j(a-\mathrm i x)_j=P_j(x^2).
\]
The right side is defined over the original parameter field. The inverse parameter change is \(b=A-a,\ c=B-a\). Over \(k(a)\) use the [second pencil](newton-pencil-composition-groups.html#pencils) with \(a_i=b_i=-i,\ c_i=-(a+i)^2\) and \(\lambda_j=(-n)_j/j!\). Distinct spectral indices \(i,l\) have nonzero difference \((l-i)(2a+i+l)\). The group theorem applies in the squared coordinate \(Y\).

For the [monomial assertion](newton-pencil-composition-groups.html#torus-inertia) only \(A=a,\ B=a\) are excluded at generic \(a\). Each nongrid evaluation has positive degree in both independent coordinates. Every grid divisor \(A=-l\) and a transposition near \(A=1-n\) with \(B\) large also meet the complement of both lines.

## Returning to the unsquared variable

For \(G=X^2\) the equation \(X^2=Y\) gives arithmetic and geometric groups \(C_2\), with no new constants. The polynomial \(F_n(X^2)\) is therefore irreducible of degree \(2n\). Its two groups are \(C_2\wr S_n\), acting by independent sign changes within the pairs and all permutations of the pairs.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (1.3.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=31). See also [DLMF 18.26.2](https://dlmf.nist.gov/18.26.E2). The [earlier proof of composition irreducibility](continuous-dual-hahn-hypergeometric-rational-compositions.html) uses denominator reversal.
