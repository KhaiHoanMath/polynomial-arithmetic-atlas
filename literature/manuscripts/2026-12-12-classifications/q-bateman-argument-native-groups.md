# Terminating q-Bateman polynomials with powers of the base and argument

<span id="q-bateman-argument-native-groups-theorem"></span>

## The terminating series

Let \(k\) have characteristic zero, let \(T\) be transcendental and put \(q=\eta T^b\) with \(\eta\in k^\times\) and \(b\in\mathbb Z\setminus\{0\}\). Use \((q)_j=\prod_{i=1}^j(1-q^i)\). In [Cohl, Costas-Santos and Wakhare, §3](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923914) the argument-coordinate family is
\[
 \begin{aligned}
 Z_n(Y;q)&={}_2\phi_2(q^{-n},q^{n+1};q,q;q,q^nY)\\
 &=\sum_{j=0}^n q^{j(j-1)}
 \frac{(q)_{n+j}}{(q)_{n-j}(q)_j^3}Y^j .
 \end{aligned}
\]
For every \(n,d\ge1\), \(Z_n(X^d;q)\) is irreducible of degree \(nd\) over \(\overline{k}(T)\). Its geometric and arithmetic groups over the respective parameter fields are
\[
 C_d\wr S_n,\qquad C_d^n\rtimes(S_n\times\operatorname{Gal}(k(\zeta_d)/k)).
\]
The arithmetic constants are exactly \(k(\zeta_d)\). The degree-zero member is \(1\).

## Cycles and valuations away from zero and infinity

The [cyclotomic monodromy proof](q-cyclotomic-monodromy.html#exact-coefficients-and-the-base-symmetric-groups) gives the full \(S_n\) using only roots of unity of orders \(n+j\), \(1\le j\le\min(n,4)\). The \(n\)-cycle and \((n-1)\)-cycle give double transitivity for \(n\ge3\). The remaining argument uses the exact low-degree discriminant identities there and, for \(n\ge5\), [Jones, Corollary 1.3](https://arxiv.org/abs/1209.5169), with its classification dependence. Since the parameter map is unramified at every preimage of these finite nonzero values, the same cycles prove \(S_n\) after substitution.

For \(n\ge2\), at a primitive \((n+1)\)-st root every coefficient of positive index vanishes simply. The constant term is one. At a primitive \((n+2)\)-nd root the reduction is linear with nonzero root, and all coefficients of higher degree vanish simply. Thus the [reciprocal cluster calculation](native-parameter-cover-method.html#local-cycles) gives normalized valuation vectors
\[
 (-1,-1,\ldots,-1),\qquad (0,-1,\ldots,-1)
\]
in the base splitting field. Both witnesses survive \(q=\eta T^b\) without valuation scaling. Their difference and its permutations span \(\mathbb Z^n\). At \(n=1\) the root \((q-1)/(q+1)\) has a simple pole at each preimage of \(q=-1\). The [radical block criterion](native-parameter-cover-method.html#radical-blocks) proves every assertion.

The [exact discriminant calculation in `sparse_q_bateman_wreath_audit.py`](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_groups/q/computations) checks the four fixed identities used in the group argument. The [original argument-coordinate proof](q-bateman-argument-power-groups.html) uses an additional valuation at infinity. The two finite parameters above suffice for the powered base. The [Fourier-coordinate family](q-bateman-fourier-native-groups.html) has a different linear reduction.
