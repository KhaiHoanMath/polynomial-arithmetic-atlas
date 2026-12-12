# Even–odd q-Lommel polynomials under monomial parameter maps

<span id="q-lommel-evenodd-native-groups-theorem"></span>

## Definition and result

Let \(k\) have characteristic zero. For independent \(T_1,T_2\) take
\[
 c=\eta_1 T_1^p T_2^s,\qquad q=\eta_2 T_1^r T_2^t,\qquad
 \eta_i\in k^\times,\quad p,s,r,t\in\mathbb Z,\quad pt-rs\ne0.
\]
In [Kim and Stanton, Definition 2.3](https://www.mat.univie.ac.at/~slc/wpapers/lattpath/KimStanton/KimStanton.pdf) the monic recurrence is \(P_0=1,\ P_1=Y,\ P_{j+1}=YP_j-\lambda_jP_{j-1}\) for \(j\ge1\), with
\[
 \begin{aligned}
 \lambda_{2i}&=\frac{cq^{3i-1}}{(1-cq^{2i-1})(1-cq^{2i})} && (i\ge1),\\
 \lambda_{2i+1}&=\frac{q^i}{(1-cq^{2i})(1-cq^{2i+1})} && (i\ge0).
 \end{aligned}
\]
For \(n=2m+\varepsilon\ge2\), \(\varepsilon\in\{0,1\}\), and \(d\ge1\), the residual \(P_n(X^d;c,q)/X^{d\varepsilon}\) is irreducible of degree \(2dm\) over \(\overline{k}(T_1,T_2)\). Its geometric and arithmetic groups are
\[
 C_{2d}\wr S_m,\qquad
 C_{2d}^m\rtimes(S_m\times\operatorname{Gal}(k(\zeta_{2d})/k)).
\]
The arithmetic base is \(k(T_1,T_2)\), and the exact constants are \(k(\zeta_{2d})\). In odd degree the removed factor accounts for all \(d\) copies of the zero root. At \(n=0,1\) the residuals are units.

## Proof

For \(c=1-u\delta,\ q=1-\delta\), the two possible numerators \(cq^{3i-1}\) and \(q^i\) both approach one, including \(\lambda_1\). In both parities the denominator has leading term \((u+j-1)(u+j)\delta^2\). Thus
\[
 \delta^2\lambda_j=\frac1{(u+j-1)(u+j)}+O(\delta).
\]
The [powered Lommel limit](q-lommel-native-limit.html) gives the full group, with \(\delta=T^d\) preserving the input power and with both parameter radicals having unit branches in the same residue field. The [monomial change theorem](native-parameter-cover-method.html#monomial-covers) supplies all displayed maps. The case of [independent parameters](q-lommel-evenodd-complete-groups.html) is recovered with the identity exponent matrix.
