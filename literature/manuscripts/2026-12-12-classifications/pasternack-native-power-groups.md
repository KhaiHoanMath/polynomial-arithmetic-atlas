# Pasternack polynomials with simultaneous powers

<span id="pasternack-native-power-groups-theorem"></span>

## Centered residual and exact groups

For a characteristic-zero field \(k\), a transcendental parameter \(T\), \(\eta\in k^\times\) and \(b\in\mathbb Z\setminus\{0\}\), set \(u=\eta T^b\). In the [Pasternack normalization](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923914),
\[
 F_n^u(X)={}_3F_2\!\left(
 \begin{matrix}-n,n+1,(X+u+1)/2\\1,u+1\end{matrix};1\right).
\]
For \(n=2m+\varepsilon\ge2\), \(\varepsilon\in\{0,1\}\), and \(d\ge1\), put \(r=2d\). Then \(F_n^u(X^d)/X^{d\varepsilon}\) is irreducible of degree \(rm\) over \(\overline{k}(T)\), with geometric and arithmetic groups
\[
 C_r\wr S_m,\qquad C_r^m\rtimes\bigl(S_m\times\operatorname{Gal}(k(\zeta_r)/k)\bigr).
\]
The arithmetic field of definition is \(k(T)\) and the exact constant field is \(k(\zeta_r)\). The odd member before division has precisely the extra factor \(X^d\). The residuals at \(n=0,1\) are units.

## The base group and a place of good reduction

The [all-degree Pasternack proof](pasternack-complete-groups.html) gives the full group for the original free parameter, including the finite cases of the prime-cycle argument. The term of index \(n\) in the series gives the leading factor, so \(F_n^u=(-1)^n\binom{2n}{n}H_n/(2^n(u+1)_n)\), with monic recurrence
\[
 H_0=1,\quad H_1=X,\quad
 H_{j+1}=XH_j-\frac{j^2(u^2-j^2)}{4j^2-1}H_{j-1}.
\]
These are equations over \(\mathbb Q\), so the geometric calculation over \(\mathbb C\) holds over every algebraically closed field of characteristic zero by invariance under algebraically closed extension of constants.

At \(u=0\), put \(K_j(X)=i^{-j}H_j(iX,0)\). Then
\[
 K_{j+1}=XK_j-\frac{j^4}{4j^2-1}K_{j-1}.
\]
The coefficient \(j^4/(4j^2-1)\) is positive. At every root of \(K_j\) the sign of \(K_{j+1}\) is opposite to that of \(K_{j-1}\). Starting with \(1,X\), the alternating signs there and monic behavior at both infinities give strict interlacing and simple real roots by induction. The roots are paired by sign, with a single central root in odd degree. The nonzero roots of \(H_n(X,0)\) are therefore distinct, and their \(d\)-th roots are all simple.

## Disjointness for the full splitting field

Write \(H_n(X,u)=X^\varepsilon Q_m(X^2,u)\). The preceding calculation shows that \(Q_m(X^{2d},u)\) is monic with same-degree separable reduction at \(u=0\). Hence its **entire** geometric splitting field is unramified at zero. The cyclic cover \(u=\eta T^b\) is totally ramified there, so every nontrivial intermediate field ramifies there. The fields are linearly disjoint. This preserves the full geometric group from the [input-power theorem](pasternack-complete-groups.html), with no extra restriction on \(\gcd(b,d)\). The [arithmetic action on radical blocks](native-parameter-cover-method.html#radical-blocks) proves the stated constants and irreducibility.

The original all-degree proof uses [Jones, Corollary 1.3](https://arxiv.org/abs/1209.5169), including its dependence on the classification of finite simple groups. The [finite prime verification in `research_pasternack_fifth.py`](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts) belongs to that base theorem. The passage to powers of \(u\) adds no finite computation.
