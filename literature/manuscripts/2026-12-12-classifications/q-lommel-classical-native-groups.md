# Classical q-Lommel polynomials under monomial parameter maps

<span id="q-lommel-classical-native-groups-theorem"></span>

## Definition and exact result

Let \(k\) have characteristic zero, \(T_1,T_2\) be independent and
\[
 c=\eta_1T_1^p T_2^s,\qquad q=\eta_2 T_1^r T_2^t,\qquad
 \eta_i\in k^\times,\quad p,s,r,t\in\mathbb Z,\quad pt-rs\ne0.
\]
The recurrence in [Kim and Stanton, Definition 2.2](https://www.mat.univie.ac.at/~slc/wpapers/lattpath/KimStanton/KimStanton.pdf) is
\[
 P_0=1,\quad P_1=Y,\qquad
 P_{j+1}=YP_j-\frac{cq^{j-1}}{(1-cq^{j-1})(1-cq^j)}P_{j-1},
 \quad j\ge1.
\]
For every \(n=2m+\varepsilon\ge2\), \(\varepsilon\in\{0,1\}\), and every \(d\ge1\), the residual \(P_n(X^d;c,q)/X^{d\varepsilon}\) is irreducible of degree \(2dm\) over \(\overline{k}(T_1,T_2)\). The groups over \(\overline{k}(T_1,T_2)\) and \(k(T_1,T_2)\), respectively, are
\[
 C_{2d}\wr S_m,\qquad
 C_{2d}^m\rtimes(S_m\times\operatorname{Gal}(k(\zeta_{2d})/k)).
\]
The exact constant field is \(k(\zeta_{2d})\). The odd polynomial before division has an additional zero of multiplicity \(d\). The residuals at indices zero and one are units.

## Proof

At \(c=1-u\delta,\ q=1-\delta\), the numerator \(cq^{j-1}\) has constant coefficient one. Since
\[
 1-cq^j=(u+j)\delta+O(\delta^2),
\]
the recurrence coefficient multiplied by \(\delta^2\) has limit \(1/((u+j-1)(u+j))\). The [Lommel limit with powered parameters](q-lommel-native-limit.html) applies for every \(j\ge1\). It realizes the full classical folded group after simultaneous powers of \(c,q\) over the unchanged residue field. The [adjugate argument](native-parameter-cover-method.html#monomial-covers) passes from these powers to the displayed substitutions. This proves the result, extending the [independent-parameter calculation](q-lommel-classical-complete-groups.html).
