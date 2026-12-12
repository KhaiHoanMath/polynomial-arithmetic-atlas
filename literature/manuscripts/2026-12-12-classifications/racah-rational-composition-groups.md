# Racah under rational composition

<span id="racah-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(\alpha,\beta,\gamma,\delta\) algebraically independent over \(k\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the rising factorial \((u)_j=\prod_{i=0}^{j-1}(u+i)\) and put \(D_j(u)=(u+j)_{n-j}\).

Use the rational continuation in all parameters, without imposing an integral cutoff. Set
\[
\begin{aligned}
A&=\alpha+1,\qquad B=\gamma+1,\\
T&=\gamma+\delta+1,\qquad D=B+\beta+\delta+1,\\
C&=n+\alpha+\beta+1.
\end{aligned}
\]
Multiplying \(R_n(Y;\alpha,\beta,\gamma,\delta)\) by \((A)_n(B)_n(D-B)_n\) gives
\[
\begin{aligned}
F_n(Y)&=\sum_{j=0}^n\binom nj(C)_j D_j(A)R_j^*P_j(Y),\\
R_j^*&=D_j(B)D_j(D-B),\\
P_j(Y)&=\prod_{i=0}^{j-1}\bigl(Y-i(i+T)\bigr).
\end{aligned}
\]
Indeed \((-x)_j(x+T)_j=(-1)^jP_j(x(x+T))\).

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

The inverse change is
\[
\begin{aligned}
\alpha&=A-1,&\qquad \gamma&=B-1,\\
\beta&=D-T-1,& \delta&=T-B.
\end{aligned}
\]
Put \(S=B(D-B)\). Then \(R_j^*=\prod_{i=j}^{n-1}(S+i(D+i))\) and \(C=n+A+D-T-1\). Over \(k(T,D)\) this is the [second pencil](newton-pencil-composition-groups.html#pencils) in \(A,S\) with node lists \(-i,-i(D+i),i(i+T)\). The independence of \(T,D\) ensures distinct entries and gives \((C)_j\ne0\) at \(A=-l\). Its degree in \(A\) is \(j\).

The [second-coordinate theorem](newton-pencil-composition-groups.html#separate-rational-changes) already allows the quadratic change. Its ramification divisor also gives a direct check. Consider the divisor \(S=D^2/4\). At \(A=1-n\) only the top term remains, giving simple roots \(i(i+T)\). These avoid every fixed finite value except possibly zero. For that value the full evaluation on the divisor is
\[
F_n(0)=(A)_n\prod_{i=0}^{n-1}(D/2+i)^2\ne0
\]
at the generic point. Thus the composed roots are simple and the degree is unchanged there, even when zero is a branch value or equals \(G(\infty)\). The [quadratic descent test](newton-pencil-composition-groups.html#quadratic-descent) proves the full statement over the original field.

For the [monomial assertion](newton-pencil-composition-groups.html#torus-inertia), at generic \(T,D\) the zeros of the original parameters project to \(A=1,\ S=D-1\) or \(S=T(D-T)\). Nongrid evaluations are irreducible of positive degree in both variables. Every grid divisor \(A=-l\) and a transposition near \(A=1-n\) with \(S\) large also avoid these lines generically. The quadratic change is unramified at the required divisors.

## The original quadratic lattice

Here \(G_T(X)=X(X+T)\) depends on \(T\). Hold \(T\) in the coefficient field while applying the pencil theorem. The discriminant \(T^2+4Y\) has a simple zero, so this map has arithmetic and geometric groups \(C_2\) over \(k(T)\) and no extra constants. In the quadratic descent the only finite branch value to check is \(-T^2/4\). At \(A=1-n\) the difference from the node \(i(i+T)\) is \(-(T/2+i)^2\ne0\). Thus descent is still valid. The geometric calculation over \(\overline{k(T)}\) already reaches the full upper bound for a quadratic map. Therefore
\[
F_n(X(X+T))
\]
is irreducible of degree \(2n\) over the original independent parameter field, with arithmetic and geometric groups \(C_2\wr S_n\) and constants \(k\). The two roots in each block are exchanged by \(X\mapsto-T-X\).

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (1.2.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=28). See also [DLMF 18.26.3](https://dlmf.nist.gov/18.26.E3). The [earlier proof of composition irreducibility](racah-hypergeometric-rational-compositions.html) uses denominator reversal.
