# Meixner under rational composition

<span id="meixner-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(\beta,c\) algebraically independent over \(k\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the rising factorial \((u)_j=\prod_{i=0}^{j-1}(u+i)\) and put \(D_j(u)=(u+j)_{n-j}\).

Write \(z=1-1/c\). Clearing the parameter denominator of the Meixner polynomial gives
\[
\begin{aligned}
F_n(Y)&=(\beta)_n M_n(Y;\beta,c)\\
&=\sum_{j=0}^n\binom nj D_j(\beta)Y^{\underline j}z^j,
\end{aligned}
\]
where \(Y^{\underline j}=\prod_{i=0}^{j-1}(Y-i)\). The factor \((\beta)_n\) is a unit in the parameter field.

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

Put \(A=\beta\). The new variables \(A,z\) are independent because \(c=1/(1-z)\). The two numerator factors in the terminating series satisfy
\[
\frac{(-n)_j(-Y)_j}{j!}=\binom nj Y^{\underline j}.
\]
Thus this is [the first Newton pencil](newton-pencil-composition-groups.html#pencils), with \(a_i=-i\), \(c_i=i\) and \(\lambda_j=\binom nj\). All the required coefficients are nonzero. The pencil theorem gives the two groups, including the common arithmetic action on \(K\).

For monomial changes of \(\beta,c\), the only unavailable grid divisor is \(\beta=0\). For \(n\ge2\), the [first grid point argument](newton-pencil-composition-groups.html#first-grid-point) replaces it by \(\beta=-nz\), followed by \(\beta=-1\). For \(n=1\) the simple pole at \(c=1\) supplies the missing inertia. The nongrid evaluations have positive degree in both variables, and the base transposition for \(n\ge2\) occurs near \(\beta=1-n\), with \(z\) small and nonzero. These divisors all have \(\beta,c\) units. The [inertia criterion](newton-pencil-composition-groups.html#torus-inertia) proves the claimed preservation.

## A cubic rational map

Take \(k=\mathbb Q,\ \beta=u^2v,\ c=uv^2\) and \(G=(X^3-1)/(X^3+1)\). The exponent matrix has determinant \(3\), so the substitution is dominant. Solving \(G(X)=Y\) amounts to adjoining cube roots of \((1+Y)/(1-Y)\). Its simple zero gives geometric group \(C_3\) and the splitting field has constants \(\mathbb Q(\zeta_3)\). Hence
\[
(X^3+1)^n M_n\!\left(\frac{X^3-1}{X^3+1};u^2v,uv^2\right)
\]
is irreducible of degree \(3n\). Its geometric group is \(C_3\wr S_n\). The arithmetic group has order \(2\cdot3^n n!\), with complex conjugation inducing inversion simultaneously on all the cyclic coordinates.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (1.9.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=47). See also [DLMF 18.20.7](https://dlmf.nist.gov/18.20.E7). The [earlier proof of composition irreducibility](meixner-hypergeometric-rational-compositions.html) uses denominator reversal.

For \(\beta=1,2\), the [specialization proof](meixner-special.html) and [split fiber at the origin](meixner-round2-orthogonal.html) give arithmetic and geometric groups \(S_n\) for the original polynomial over \(\mathbb Q(c)\). The [fixed-shape classification](meixner-meixner-rational-parameter-powers.html) treats the changed hypotheses for rational substitutions. See also the [native parameter calculation](meixner-native-monomial-groups.html).
