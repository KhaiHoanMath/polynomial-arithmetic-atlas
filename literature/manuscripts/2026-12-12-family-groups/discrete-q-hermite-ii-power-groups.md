# Discrete q-Hermite II: all residual powers and exact groups

<span id="discrete-q-hermite-ii-power-groups-theorem"></span>

## Normalization and complete theorem

Let \(q\) be transcendental. Use the monic recurrence
\[
p_0=1,\quad p_1=X,\quad
p_{j+1}=Xp_j-q^{1-2j}(1-q^j)p_{j-1}.
\]
This is the Discrete q-Hermite II normalization of the
[three-integer recurrence](q-hermite-integer-power-groups.html), with
\((r,b,s)=(-2,1,1)\). Let \(n=2m+\delta\), \(m\ge1\),
\(\delta\in\{0,1\}\), and \(R_n=p_n/X^\delta\).
For every integer \(u\ge1\), \(R_n(X^u;q)\) is irreducible over
\(\mathbb C(q)\) and \(\mathbb Q(q)\). Put \(N=2u\). Its exact groups are
\[
G_{\rm geom}=C_N^m\rtimes S_m,\qquad
G_{\rm arith}=C_N^m\rtimes
\bigl(S_m\times(\mathbb Z/N\mathbb Z)^\times\bigr).
\]
On labels \((i,j)\), the arithmetic action is
\((i,j)\mapsto(\sigma(i),hj+v_i)\); geometrically \(h=1\).
The constant field is exactly \(\mathbb Q(\zeta_N)\).
The original polynomial has the forced factor \(X^{u\delta}\), which
adds no splitting extension. At \(n=0,1\), the residual is a unit.

## Proof

Substitute the stated triple into the uniform recurrence theorem.
Its signed Hermite specialization proves the folded \(S_m\) action and
the complete sign kernel; the separate regularity argument proves the
geometric statement. Its primitive root-product divisor and joint
Kummer calculation then prove independence at every exponent \(N\),
including primes dividing the recurrence parameters. The attained
geometric degree and the cyclotomic upper bound determine the displayed
arithmetic group and exact constants. All these arguments, together with
the exceptional low-degree conventions, are proved in the
[recurrence chapter](q-hermite-integer-power-groups.html).

The classical normalizations are in
[DLMF §18.27(vii)](https://dlmf.nist.gov/18.27#vii) and
[§18.28(vi)](https://dlmf.nist.gov/18.28#vi).
No assertion here specializes \(q\) to a fixed complex number.
