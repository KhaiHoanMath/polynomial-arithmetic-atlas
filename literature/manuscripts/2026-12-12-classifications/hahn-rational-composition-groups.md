# Hahn under rational composition

<span id="hahn-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(\alpha,\beta,N\) algebraically independent over \(k\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the rising factorial \((u)_j=\prod_{i=0}^{j-1}(u+i)\) and put \(D_j(u)=(u+j)_{n-j}\).

Here \(N\) varies independently of both shapes. Put
\[
\begin{aligned}
A&=\alpha+1,\qquad B=-N,\\
C&=n+\alpha+\beta+1.
\end{aligned}
\]
The Hahn polynomial multiplied by the unit \((A)_n(B)_n\) becomes
\[
F_n(Y)=\sum_{j=0}^n\binom nj(C)_j D_j(A)D_j(B)Y^{\underline j},
\]
where \(Y^{\underline j}=\prod_{i=0}^{j-1}(Y-i)\).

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

The inverse change is \(\alpha=A-1,\ \beta=C-n-A,\ N=-B\). Over \(k(C)\) the [second Newton pencil](newton-pencil-composition-groups.html#pencils) has \(a_i=b_i=-i\), \(c_i=i\) and \(\lambda_j=\binom nj(C)_j\). The coefficient is nonzero since \(C\) is independent. This proves the two group statements and the constant field.

For the [monomial assertion](newton-pencil-composition-groups.html#torus-inertia), the excluded lines are \(A=1,\ A=C-n,\ B=0\). The nongrid evaluation primes and every grid divisor \(A=-l\) avoid these lines generically. The transposition near \(A=1-n\) with \(B\) large also avoids them. Thus the required inertia groups occur with \(\alpha,\beta,N\) all units.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (1.5.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=35). See also [DLMF 18.20.5](https://dlmf.nist.gov/18.20.E5). The [earlier proof of composition irreducibility](hahn-hypergeometric-rational-compositions.html) uses denominator reversal.

See the distinct results at [fixed cutoff](hahn-fixed-cutoff-groups.html) and at [fixed shapes](hahn-fixed-shape-irreducibility.html).
