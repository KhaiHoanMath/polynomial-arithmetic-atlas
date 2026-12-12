# q-Pasternack polynomials under monomial parameter maps

<span id="q-pasternack-native-groups-theorem"></span>

## The free shape

Let \(k\) have characteristic zero and \(T_1,T_2\) be independent variables. Take
\[
 A=\eta_1 T_1^p T_2^s,\qquad q=\eta_2 T_1^r T_2^t,\qquad
 \eta_i\in k^\times,\quad p,s,r,t\in\mathbb Z,\quad pt-rs\ne0.
\]
The [Pasternack series of Cohl, Costas-Santos and Wakhare, §3](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=923914) uses \(q^{(1+z+m)/2}\) and \(q^m\). Replacing them by the independent coordinate \(Y\) and shape \(A\), respectively, gives
\[
 E_n(Y;A,q)={}_3\phi_2(q^{-n},q^{n+1},Y;q,Aq;q,q^n).
\]
For all \(n,d\ge1\), \(E_n(X^d;A,q)\) is irreducible of degree \(nd\) over \(\overline{k}(T_1,T_2)\). Its geometric group is \(C_d\wr S_n\). The arithmetic group over \(k(T_1,T_2)\) is \(C_d^n\rtimes(S_n\times\operatorname{Gal}(k(\zeta_d)/k))\) and the exact constant field is \(k(\zeta_d)\). Index zero gives \(1\).

## Specialization of the powered shape

First take \(A=C^a,\ q=Q^b\) for independent \(C,Q\) and \(a,b\ge1\). At \(C=1\), every denominator \((C^aQ^b;Q^b)_j\) is a unit, since its reduction is \(\prod_{i=1}^j(1-Q^{bi})\). The leading coefficient stays nonzero by the coefficient formula for the [Fourier-coordinate \(q\)-Bateman family](q-bateman-fourier-native-groups.html). The specialization is precisely \(E_n(X^d;1,Q^b)\), separable of degree \(nd\) and with the full wreath group by that theorem. The [specialization principle](native-parameter-cover-method.html#local-cycles) proves the same group for \(E_n(X^d;C^a,Q^b)\), since the \(n\) blocks of \(d\) roots bound its geometric group from above.

The [arithmetic block action](native-parameter-cover-method.html#radical-blocks) and [monomial change theorem](native-parameter-cover-method.html#monomial-covers) give the asserted constants and all the displayed maps. This extends the [independent-shape proof](q-pasternack-power-groups.html). The separate Bateman theorem treats \(A=1\) directly. Other fixed numerical shapes need their own analysis.
