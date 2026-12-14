# Complete local Newton polygons {#rudin-shapiro-local}

We reproduce the all-level local argument. This section uses the defining recurrence and elementary properties of Newton polygons, but no global irreducibility result.

## Weighted Gauss valuations

Use the coordinate \(X=1+Y\). For \(t>0\), define
\[
w_t\left(\sum_j c_jY^j\right)
=\min_j\{v_2(c_j)+jt\},\qquad v_2(2)=1.
\tag{N1}
\]
As usual, \(v_2(0)=+\infty\). The function \(w_t\) is multiplicative and satisfies the ultrametric inequality; it extends to the rational function field by subtraction of valuations. Its value as a function of \(t\) is the lower envelope of the coefficient lines, equivalently the support function of the lower Newton polygon.

For \(0<t<1\), the involution \(X\mapsto-1/X\) sends
\[
Y\longmapsto-\frac{Y+2}{1+Y}.
\tag{N2}
\]
The image of \(Y\) has weight \(t\), and its denominator is a unit of weight zero. Substitution therefore cannot lower the weight of a polynomial. Applying the same argument to the inverse substitution proves equality. By the reciprocal identity for \(P_k,Q_k\),
\[
w_t(P_k(1+Y))=w_t(Q_k(1+Y))\qquad(0<t<1).
\tag{N3}
\]
At odd levels the factors \(X+1=Y+2\) and \(X-1=Y\) each have weight \(t\) on this interval.

Define
\[
h_m(t)=\min_{0\le j\le m}\{m-j+(4^j-1)t\},
\qquad b_m(t)=h_m(2t).
\tag{N4}
\]

**Theorem N (exact polygons).** For every \(m\ge0\),
\[
w_t(P_{2m}(1+Y))=h_m(t),\qquad
w_t\left(\frac{P_{2m+1}(1+Y)}{Y+2}\right)=b_m(t)
\quad(t>0).
\tag{N5}
\]
Consequently the complete lower Newton vertices are
\[
(4^j-1,m-j)\quad(0\le j\le m)
\tag{N6}
\]
in the even case, and
\[
(2(4^j-1),m-j)\quad(0\le j\le m)
\tag{N7}
\]
for the odd residual.

### Proof on the interval \(0<t<1\)

The initial case \(m=0\) is \(P_0=1\) and \(P_1/(X+1)=1\). Direct evaluation of the defining recurrence at \(X=\pm1\) gives
\[
P_{2m}(1)=P_{2m}(-1)=2^m,\qquad
P_{2m+1}(1)=2^{m+1},\qquad P_{2m+1}(-1)=0.
\tag{N8}
\]
Thus all the odd residuals used in the induction are integral polynomials.

The recurrence also gives the exact identity
\[
P_{k+2}=2P_k+(X^{2^{k+1}}-1)Q_{k+1}.
\tag{N9}
\]
If \(L\) is a positive power of two, every nonleading coefficient of \((1+Y)^L-1\) is even. It follows that
\[
w_t(X^L-1)=Lt\quad\left(0<t\le\frac1L\right),
\qquad
w_t(X^L-1)\ge1\quad\left(t\ge\frac1L\right).
\tag{N10}
\]
At \(t=1/L\), the leading monomial has weight one, whereas every other nonzero term has greater weight, so the first equality includes that endpoint.

Suppose the assertions are known through \(P_{2m-1}\), and put \(M=4^{m-1}\). To obtain \(P_{2m}\), apply (N9) with exponent \(2M\). On \(0<t\le1/(2M)\), the last vertices of the earlier polygons are active. The two summands in (N9) have weights
\[
1+(M-1)t,\qquad (4M-1)t.
\tag{N11}
\]
Their weights agree only at \(t=1/(3M)\). Away from that point the smaller weight determines the sum. On \(1/(2M)\le t<1\), the second summand has weight at least
\[
1+t+h_{m-1}(2t)>1+h_{m-1}(t),
\tag{N12}
\]
because \(h_{m-1}\) is nondecreasing. The first summand therefore determines the weight on that remaining interval. Together these comparisons give \(h_m(t)\). Equality at the isolated switch follows by continuity of the two piecewise linear functions.

Next apply (N9) to obtain \(P_{2m+1}\), with exponent \(4M\), and divide by \(X+1\). The two summands have weights
\[
1+b_{m-1}(t),\qquad w_t(X^{4M}-1)-t+h_m(t).
\tag{N13}
\]
On \(0<t\le1/(4M)\), their weights are respectively
\[
1+2(M-1)t,\qquad(8M-2)t,
\tag{N14}
\]
which agree only at \(t=1/(6M)\). On \(1/(4M)\le t<1\), the second weight is at least \(1-t+h_m(t)\), and
\[
h_m(t)>t+h_{m-1}(2t).
\tag{N15}
\]
For completeness, compare the \(j=0\) line \(m\) on the left with \(t+m-1\) on the right; the difference is \(1-t>0\). For \(j\ge1\), compare the \(j\)-th line on the left with the \((j-1)\)-st line on the right; the difference is \(2\cdot4^{j-1}t>0\). Each line on the left therefore exceeds the minimum on the right, which proves (N15). The first summand in (N13) determines the weight on the remaining interval. The resulting envelope is \(b_m(t)\), again including its switch by continuity. This finishes the simultaneous induction on \(0<t<1\).

### Recovering every root and the complete local factorization

Near \(t=0\), the envelopes in (N5) are given by their leading terms, of degrees \(4^m-1\) and \(2(4^m-1)\). For \(t<1\) sufficiently close to one, each envelope is the constant \(m\), attained uniquely by its constant coefficient. Indeed a term of positive degree cannot have a constant affine weight on an interval. Once the constant coefficient is uniquely lowest, increasing \(t\) preserves that property. This proves (N5) for all \(t>0\) and shows that (N6)–(N7) account for the entire polygons.

Each side has height one. In the even case its width is \(3\cdot4^j\); in the odd residual its width is \(6\cdot4^j\). Newton's theorem gives exactly that number of roots of valuation
\[
v_2(\alpha-1)=\frac1{3\cdot4^j}
\quad\hbox{or}\quad
v_2(\alpha-1)=\frac1{6\cdot4^j},
\qquad 0\le j<m,
\tag{N16}
\]
respectively. A root of valuation \(1/d\) generates a finite extension of \(\mathbb Q_2\) with ramification index divisible by \(d\); hence its minimal polynomial has degree at least \(d\). All conjugates have the same valuation. Since the side supplies only \(d\) roots counting multiplicity, it is exactly one irreducible degree-\(d\) factor, occurring once. This proves the complete local factor-degree assertions (M8)–(M9), including separability.

At \(Y=-2\), the odd residual has its uniquely lowest constant term: the preceding argument applies at weight one. It therefore does not vanish there. The removed root \(X=-1\) is simple, and its valuation after shifting is \(v_2(-1-1)=1\). This also verifies directly that no root was lost when dividing by \(X+1\). The reciprocal relation transfers every corresponding conclusion to \(Q_k\).
