# Macdonald: complete rank-two coordinate-power groups

<span id="macdonald-rank-two-power-groups-theorem"></span>

## Complete family statement

Let \(P_\lambda\) be the monic Macdonald polynomial in two variables,
\(\lambda=(n+s,s)\), \(n,s\ge0\), and let \(a,b\ge1\). The parameters \(q,t,Y\) are independent; the fields are \(\mathbb Q(q,t,Y)\) and \(\mathbb C(q,t,Y)\).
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
The following regular specialization transfers the already complete Hall–Littlewood theorem, including every coordinate power.

## Base monodromy and regularity

The one-row Macdonald coefficients are proportional to
\[
 \frac{(t;q)_k(t;q)_{n-k}}{(q;q)_k(q;q)_{n-k}}.
\]
At \(q=0\), dividing by the endpoint coefficient \(1-t\) gives precisely \(F_n(T;t)=T^n+1+(1-t)(T+\cdots+T^{n-1})\) in the [Hall–Littlewood note](hall-littlewood-rank-two-power-groups.html): endpoint coefficients \(1\), internal coefficients \(1-t\). The forced odd factor \(T+1\) also specializes regularly. Therefore every separable Hall--Littlewood splitting group specializes from the corresponding Macdonald group. The reciprocal upper bound gives equality \(W_m\) for the ordinary residual. The same specialization supplies lower bounds for every powered residual and for the full odd polynomial, once their Hall--Littlewood groups are proved; the evident pairing/Kummer upper bounds then yield equality. This bypasses a separate Macdonald divisor calculation.


## Sources and scope

The polynomial normalizations are the one-row formulas of I. G. Macdonald,
*Symmetric Functions and Hall Polynomials*, second edition, Chapters III
and VI. The Jacobi and Chebyshev identities used in the proof are classical:
[DLMF §18.5](https://dlmf.nist.gov/18.5),
[§18.7](https://dlmf.nist.gov/18.7), and
[§18.9](https://dlmf.nist.gov/18.9).
The monodromy, isolating-divisor and power-group arguments are supplied
here. No conclusion is asserted for all fixed numerical deformation parameters.
