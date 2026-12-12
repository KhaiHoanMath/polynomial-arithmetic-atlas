# Jack: complete rank-two coordinate-power groups

<span id="jack-rank-two-power-groups-theorem"></span>

## Complete family statement

Let \(P_\lambda\) be the monic Jack polynomial in two variables,
\(\lambda=(n+s,s)\), \(n,s\ge0\), and let \(a,b\ge1\). The parameter \(\alpha\) and \(Y\) are independent; the fields are \(\mathbb Q(\alpha,Y)\) and \(\mathbb C(\alpha,Y)\).
Put \(\epsilon=n\bmod2\), \(m=\lfloor n/2\rfloor\), and
\(R_n(U,V)=P_{(n,0)}(U,V)/(U+V)^\epsilon\). Then
\[
P_\lambda(X^a,Y^b)=X^{as}Y^{bs}(X^a+Y^b)^\epsilon R_n(X^a,Y^b).
\]
The residual is a unit for \(n=0,1\), and otherwise is irreducible over
both displayed fields. For \(g=\gcd(a,2b)\), \(e=a/g\), its groups are
\[
G_{\rm geom}=(C_a^m\times C_e)\rtimes(C_2^m\rtimes S_m),\qquad
G_{\rm arith}=G_{\rm geom}\rtimes(\mathbb Z/a\mathbb Z)^\times,
\]
and its constant field is exactly \(\mathbb Q(\zeta_a)\). In additive
coordinates \((u_1,\ldots,u_m,v)\), a flip in pair \(i\) changes \(u_i\)
to \(gv-u_i\), pair permutations permute the \(u_i\), and a cyclotomic
unit multiplies all rotation coordinates. This specifies the semidirect
actions, including \(a=1,2\).

For odd \(n\), put \(g_0=\gcd(a,b)\), \(h_0=a/g_0\), and
\(M=\operatorname{lcm}(a,2g_0)\). The whole polynomial has constants
\(\mathbb Q(\zeta_M)\), geometric order \(a^m h_0 2^m m!\), and arithmetic
order \(a^m h_0 2^m m!\varphi(M)\). Its complete root action and every
irreducible binomial factor are specified by
[formulas (R4)–(R5)](reciprocal-coordinate-power-groups.html#the-full-polynomial-at-odd-gap).
The [reciprocal-power theorem](reciprocal-coordinate-power-groups.html)
proves these formulas from the base group and isolating valuation.
The following argument verifies both inputs for this family.

## Base monodromy and regularity

Use the one-row symmetric normalization
\[
 J_n(T;\beta)=\sum_{k=0}^n
 \frac{(\beta)_k(\beta)_{n-k}}{k!(n-k)!}T^k.
\]
Multiplication by any nonzero rational function of \(\beta\) does not affect roots. The generating function gives
\[
 J_n(T;\beta)=T^{n/2}C_n^{\beta}\!\left(\frac{T+1}{2\sqrt T}\right).
\]
For \(n=2m+\delta\), \(\delta\in\{0,1\}\), remove the forced factor \((T+1)^\delta\). By the classical quadratic transformation, the residual is, up to a parameter scalar,
\[
 T^m P_m^{(\delta-1/2,\,\beta-1/2)}
 \!\left(-\frac{T+T^{-1}}2\right).
\]
This identity can alternatively be verified directly from the terminating hypergeometric coefficients.

Set \(A=\delta-1/2\) and \(B=\beta-1/2\). At \(B=-j\), \(1\le j\le m\), the negative-integral Jacobi parameter identity gives
\[
 P_m^{(A,-j)}(w)=c_{m,j,A}(w+1)^j P_{m-j}^{(A,j)}(w),\qquad c_{m,j,A}\ne0.
\]
The complementary Jacobi polynomial has only simple roots in \((-1,1)\), since \(A>-1\) and \(j>-1\). None is an endpoint. Furthermore
\[
 P_m^{(A,B)}(-1)=(-1)^m\binom{m+B}{m}
\]
vanishes simply in \(B\) at \(B=-j\). Hence the Newton polygon at \((w,B)=(-1,-j)\) has one edge of width \(j\) and height \(1\), and the local inertia is one \(j\)-cycle on the endpoint cluster, fixing all other folded roots.

Because
\[
 w+1=-\frac{(T-1)^2}{2T},
\]
the unfurled residual has a single \(2j\)-cycle at \(T=1\) and no other ramification there. The folded group contains cycles of every length \(1,\ldots,m\). For \(m\ge3\), the \(m\)-cycle supplies transitivity, the \((m-1)\)-cycle makes the action doubly transitive, and the 2-cycle forces \(S_m\). The cases \(m=1,2\) are immediate. The \(j=1\) inertia is a sign change in exactly one reciprocal pair. Conjugating yields \(C_2^m\), so again the geometric and arithmetic groups equal \(W_m\) and the arithmetic splitting field is regular over \(\mathbb Q\).


## The isolating divisor and the power lift

For Jack put $z=1/\alpha$ and clear the monic scalar:
\[
S_n(T,1;z)=\sum_{k=0}^n\frac{(z)_k(z)_{n-k}}{k!(n-k)!}T^k.
\]
At $z_0=1-n$, both endpoint coefficients vanish simply and the coefficients of $T$ and $T^{n-1}$ are nonzero. The limiting polynomial, up to a nonzero scalar, is
\[
T\,{}_2F_1(2-n,1-n;2;T).
\]
With $N=n-2$, Pfaff's identity expresses the nonzero factor as a nonzero constant times
\[
(1-T)^N P_N^{(1,1)}\!\left(\frac{1+T}{1-T}\right).
\]
The Jacobi polynomial has $N$ distinct roots in $(-1,1)$; their inverse images are distinct negative roots in $T$, none zero or infinite. For odd $n$ exactly the root $T=-1$ is removed. Thus the remaining roots are distinct and the splitting field is unramified at $z_0$, with one valuation-one zero, its reciprocal pole, and all other roots units. This proves [the isolating valuation (R6)](reciprocal-coordinate-power-groups.html#a-reciprocal-kummer-lemma).


Apply the reciprocal-power theorem to finish every exponent and both parities.

## Sources and scope

The polynomial normalizations are the one-row formulas of I. G. Macdonald,
*Symmetric Functions and Hall Polynomials*, second edition, Chapters III
and VI. The Jacobi and Chebyshev identities used in the proof are classical:
[DLMF §18.5](https://dlmf.nist.gov/18.5),
[§18.7](https://dlmf.nist.gov/18.7), and
[§18.9](https://dlmf.nist.gov/18.9).
The monodromy, isolating-divisor and power-group arguments are supplied
here. No conclusion is asserted for all fixed numerical deformation parameters.
