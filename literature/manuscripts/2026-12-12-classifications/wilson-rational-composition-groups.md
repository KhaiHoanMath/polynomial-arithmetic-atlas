# Wilson under rational composition

<span id="wilson-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(a,b,c,d\) algebraically independent over \(k\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the rising factorial \((u)_j=\prod_{i=0}^{j-1}(u+i)\) and put \(D_j(u)=(u+j)_{n-j}\).

Set \(A=a+b,\ B=a+c,\ D=2a+c+d\), so \(D-B=a+d\). With \(C=n+a+b+c+d-1\), the Wilson polynomial is
\[
\begin{aligned}
F_n(Y)&=W_n(Y;a,b,c,d)\\
&=\sum_{j=0}^n\frac{(-n)_j(C)_j}{j!}D_j(A)R_j P_j(Y),\\
R_j&=D_j(B)D_j(D-B),\\
P_j(Y)&=\prod_{i=0}^{j-1}\bigl(Y+(a+i)^2\bigr).
\end{aligned}
\]
The paired factors \((a+\mathrm i x)_j(a-\mathrm i x)_j\) give \(P_j(x^2)\), so the polynomial in \(Y\) needs no square root of \(-1\).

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

The independent variables \(a,D,A,B\) give \(b=A-a,\ c=B-a,\ d=D-B-a\). Over \(k(a,D)\) put \(S=B(D-B)\). Then
\[
\begin{aligned}
R_j&=\prod_{i=j}^{n-1}\bigl(S+i(D+i)\bigr),\\
C&=n+A+D-2a-1.
\end{aligned}
\]
This is the [second pencil](newton-pencil-composition-groups.html#pencils) in \(A,S\). Its three node lists are \(-i,-i(D+i),-(a+i)^2\), each with pairwise distinct entries. The coefficient \((-n)_j(C)_j/j!\) has \(A\)-degree \(j\) and does not vanish at \(A=-l\) because \(D\) is independent.

The [second-coordinate theorem](newton-pencil-composition-groups.html#separate-rational-changes) already allows the quadratic change. Its ramification divisor also gives a direct check. The original \(B\)-field is obtained by adjoining \(\sqrt{D^2-4S}\). Along \(S=D^2/4\) specialize further to \(A=1-n\). Only the top term remains, a nonzero multiple of \(P_n(Y)\). Its roots are distinct nonconstant functions of \(a\), hence avoid every finite branch value of \(G\) and \(G(\infty)\) when finite. The [quadratic descent test](newton-pencil-composition-groups.html#quadratic-descent) gives the same full groups over the original field.

For the [monomial assertion](newton-pencil-composition-groups.html#torus-inertia), the zeros of \(b,c,d\) map to \(A=a\) or \(S=a(D-a)\). A nongrid prime cannot be one of these lines. Every grid divisor \(A=-l\) avoids them generically, as does a transposition near \(A=1-n\) with \(S\) large. The quadratic change is unramified at the required divisors. Their inertia groups survive in the original parameter field with all four coordinates units.

## Returning to the unsquared variable

For \(G=X^2\) the equation \(X^2=Y\) gives arithmetic and geometric groups \(C_2\), with no new constants. The polynomial \(F_n(X^2)\) is therefore irreducible of degree \(2n\). Its two groups are \(C_2\wr S_n\), acting by independent sign changes within the pairs and all permutations of the pairs.

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (1.1.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=26). See also [DLMF 18.26.1](https://dlmf.nist.gov/18.26.E1). The [earlier proof of composition irreducibility](wilson-hypergeometric-rational-compositions.html) uses denominator reversal.
