# Fourier-coordinate q-Bateman polynomials with powers of the base and argument

<span id="q-bateman-fourier-native-groups-theorem"></span>

## The algebraic coordinate

Let \(k\) have characteristic zero and let \(T\) be transcendental. Put \(q=\eta T^b\) with \(\eta\in k^\times\), \(b\in\mathbb Z\setminus\{0\}\). In [Cohl, Costas-Santos and Wakhare, §3](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923914) the upper parameter \(q^{(1+z)/2}\) is the multiplicative Fourier coordinate. We replace that parameter by an indeterminate \(Y\). With \((z;q)_j=\prod_{i=0}^{j-1}(1-zq^i)\) and \((q)_j=(q;q)_j\),
\[
 \begin{aligned}
 E_n(Y;1,q)&={}_3\phi_2(q^{-n},q^{n+1},Y;q,q;q,q^n)\\
 &=\sum_{j=0}^n b_{n,j}(Y;q)_j,\\
 b_{n,j}&=(-1)^j q^{j(j-1)/2}
 \frac{(q)_{n+j}}{(q)_{n-j}(q)_j^3}.
 \end{aligned}
\]
For all \(n,d\ge1\), \(E_n(X^d;1,q)\) is irreducible of degree \(nd\) over \(\overline{k}(T)\). Its geometric group is \(C_d\wr S_n\). The arithmetic group over \(k(T)\) is \(C_d^n\rtimes(S_n\times\operatorname{Gal}(k(\zeta_d)/k))\), with exact constants \(k(\zeta_d)\). Index zero gives \(1\).

## The finite root in the linear reduction

The [cyclotomic monodromy proof](q-cyclotomic-monodromy.html#exact-coefficients-and-the-base-symmetric-groups) determines the base \(S_n\) using cycles at roots of unity of orders \(n+j\), \(1\le j\le\min(n,4)\), with the discriminant identities there and [Jones, Corollary 1.3](https://arxiv.org/abs/1209.5169) for \(n\ge5\). These parameters are finite and nonzero, so all the supporting cycles persist after \(q=\eta T^b\).

For \(n\ge2\), at a primitive \((n+1)\)-st root every positive-index \(b_{n,j}\) vanishes simply. The reduction is \(1\) and the leading coefficient vanishes simply. At a primitive \((n+2)\)-nd root the terms of index at least two vanish simply in the Newton expansion, and the leading coefficient again has order one. At this second fiber
\[
 b_{n,1}=-\frac{1+q}{q^3(1-q)},\qquad
 Y_0=1+b_{n,1}^{-1}=\frac{q^4-q^3+q+1}{q+1}
\]
is the coefficient and root calculation for the reduced linear polynomial \(1+b_{n,1}(1-Y)\). The denominator is nonzero because \(n+2\ge4\). To see that the numerator \(P(q)\) is nonzero, its reciprocal \(P^*(q)=q^4P(1/q)\) satisfies
\[
 P(q)-P^*(q)=2q(1-q^2),\qquad P(0)=1,\quad P(1)=P(-1)=2.
\]
Thus \(P\) and its reciprocal have no common zero. A root of unity annihilating \(P\) would also annihilate \(P^*\), since the inverse of a root of unity is its complex conjugate.

The [reciprocal cluster argument](native-parameter-cover-method.html#local-cycles) therefore gives the normalized vectors \((-1,\ldots,-1)\) and \((0,-1,\ldots,-1)\) in the splitting field, still unchanged after the base power. Their differences and permutations supply every standard basis vector. At \(n=1\) the root \(2q/(1+q)\) has a simple pole over \(q=-1\). The [radical block criterion](native-parameter-cover-method.html#radical-blocks) proves the theorem.

The [companion calculation in `sparse_q_bateman_wreath_audit.py`](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_groups/q/computations) reproduces the four fixed discriminant identities used in the base group theorem. This proof replaces the valuation at zero in the [independent-base calculation](q-bateman-fourier-power-groups.html) by witnesses unramified under the parameter map. For a free second parameter see [\(q\)-Pasternack](q-pasternack-native-groups.html).
