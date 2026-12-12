# Dual Hahn under rational composition

<span id="dual-hahn-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(\gamma,\delta,N\) algebraically independent over \(k\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the rising factorial \((u)_j=\prod_{i=0}^{j-1}(u+i)\) and put \(D_j(u)=(u+j)_{n-j}\).

Use \(A=\gamma+1,\ B=-N,\ T=\gamma+\delta+1\) and \(Y=x(x+T)\). For the dual Hahn polynomial take
\[
\begin{aligned}
F_n(Y)&=(A)_n(B)_n R_n(Y;\gamma,\delta,N)\\
&=\sum_{j=0}^n\binom nj D_j(A)D_j(B)P_j(Y),\\
P_j(Y)&=\prod_{i=0}^{j-1}\bigl(Y-i(i+T)\bigr).
\end{aligned}
\]
The cutoff and both shapes vary freely.

## The composition and its groups

Take any fixed \(G=U/V\in k(X)\) of degree \(e\ge1\), with \(\gcd(U,V)=1\), independent of \(\mathbf t\). The substitution is in the polynomial coordinate \(Y=x(x+\gamma+\delta+1)\). For each admissible \(n\ge1\),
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

Indeed
\[
(-x)_j(x+T)_j=(-1)^jP_j(Y),
\]
so the signs cancel against those of \((-n)_j\). The independent coordinates \(A,B,T\) recover \(\gamma=A-1,\ \delta=T-A,\ N=-B\). Over \(k(T)\), the [second pencil](newton-pencil-composition-groups.html#pencils) has \(a_i=b_i=-i,\ c_i=i(i+T)\), and \(\lambda_j=\binom nj\). The difference of two spectral nodes is \((i-l)(i+l+T)\), nonzero for \(i\ne l\). The indeterminate for the composition is \(Y\). The natural quadratic in \(x\) depends on \(T\) and requires the separate argument below.

For the [monomial assertion](newton-pencil-composition-groups.html#torus-inertia) the axis conditions are \(A=1,\ A=T,\ B=0\). The nongrid primes are neither horizontal nor vertical. Each grid divisor \(A=-l\) and a transposition divisor near \(A=1-n\), \(B=\infty\) meet the complement of these axes. This gives the criterion in \(\gamma,\delta,N\).

## The original quadratic lattice

Here \(G_T(X)=X(X+T)\) depends on \(T\). Hold \(T\) in the coefficient field while applying the pencil theorem. The discriminant \(T^2+4Y\) has a simple zero, so this map has arithmetic and geometric groups \(C_2\) over \(k(T)\) and no extra constants. The geometric calculation over \(\overline{k(T)}\) already reaches the full upper bound for a quadratic map. Therefore
\[
F_n(X(X+T))
\]
is irreducible of degree \(2n\) over the original independent parameter field, with arithmetic and geometric groups \(C_2\wr S_n\) and constants \(k\). The two roots in each block are exchanged by \(X\mapsto-T-X\).

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (1.6.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=36). See also [DLMF 18.26.4](https://dlmf.nist.gov/18.26.E4). The [earlier proof of composition irreducibility](dual-hahn-hypergeometric-rational-compositions.html) uses denominator reversal.
