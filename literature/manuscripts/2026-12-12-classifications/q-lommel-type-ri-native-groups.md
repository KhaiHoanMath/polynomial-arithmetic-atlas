# Type R-I q-Lommel polynomials under monomial parameter maps

<span id="q-lommel-type-ri-native-groups-theorem"></span>

## Recurrence and theorem

Let \(k\) have characteristic zero. For independent \(T_1,T_2\), put
\[
 c=\eta_1 T_1^p T_2^s,\qquad q=\eta_2 T_1^r T_2^t,\qquad
 \eta_i\in k^\times,\quad p,s,r,t\in\mathbb Z,\quad pt-rs\ne0.
\]
Use [Kim and Stanton, Definition 2.4](https://www.mat.univie.ac.at/~slc/wpapers/lattpath/KimStanton/KimStanton.pdf), in the form
\[
 \begin{aligned}
 r_{-1}&=0,\quad r_0=1,\qquad
 r_{j+1}=(Y-b_j)r_j-Ya_jr_{j-1},\\
 b_j&=\frac{q^j}{1-cq^j},\qquad
 a_j=\frac{cq^{2j-1}}{(1-cq^{j-1})(1-cq^j)}.
 \end{aligned}
\]
The coefficient \(a_0\) is unused. Every \(r_n(X^d;c,q)\), \(n,d\ge1\), is irreducible of degree \(nd\) over \(\overline{k}(T_1,T_2)\). Its geometric and arithmetic groups over the corresponding function fields are
\[
 C_d\wr S_n,\qquad C_d^n\rtimes(S_n\times\operatorname{Gal}(k(\zeta_d)/k)).
\]
The exact constant field is \(k(\zeta_d)\). The index-zero polynomial is \(1\) and the first positive case is \(X^d-1/(1-c)\).

## A geometric sum after powering the parameter

Write \(\Omega=\overline{k}\). For an independent \(B\), put
\[
 f_n(Z)=Z+\cdots+Z^n,\qquad
 F_n(Z,B)=B^{-n}\left(f_n(BZ)-\frac{B}{1-B}\right).
\]
The [geometric-sum calculation in the original type R-I proof](q-lommel-type-ri-complete-groups.html) gives the group \(W=C_d\wr S_n\) for \(F_n(X^d,B)\) over \(\Omega(B)\). There \(f_n\) has simple critical points with distinct values, and the valuation vectors \((0,-1,\ldots,-1)\) and \((1,\ldots,1)\) of the roots of \(F_n(Z,B)\) span the full lattice together with their permutations.

We claim that the full group persists under \(B=A^a\) for every \(a\ge1\). The intersection of the splitting field with \(\Omega(A)\) gives a cyclic quotient of \(W\). Its characters factor through the sum of the \(n\) cyclic coordinates and, for \(n\ge2\), the sign of the block permutation. Indeed conjugation identifies the images of all coordinate rotations in any abelian quotient, and the abelianization of \(S_n\) is \(C_2\) for \(n\ge2\). The sum character corresponds to the radical of the product of the folded roots
\[
 \prod_i\alpha_i=(-1)^{n+1}\frac{B^{1-n}}{1-B},
 \qquad F_n(\alpha_i,B)=0.
\]
This product has a simple pole at \(B=1\), so the radical of order \(d\) has full cyclic degree \(d\).

For \(n\ge2\), at a critical point \(z\) one has
\[
 z^n(n+1-nz)=1,\qquad f_n(z)=\frac{nz}{n+1-nz}.
\]
This value is neither zero nor \(-1\). Thus the corresponding point \(B=f_n(z)/(1+f_n(z))\) is finite, nonzero and distinct from \(1\). The base group has transposition inertia there. The product radical is unramified there, so every character with a nontrivial sign component ramifies there. The power cover \(B=A^a\) is unramified there. With sign excluded, any nontrivial remaining character ramifies at \(B=1\), where the power cover is again unramified. This also excludes all nontrivial characters for \(n=1\), when there is no sign component. A nontrivial cyclic intersection would have a nontrivial character, so the intersection is trivial. The claim follows, even when \(a\) and \(d\) have common prime factors.

## The specialization preserving all three powers

To prove the result with \(c=C^a,\ q=Q^b\), choose independent \(A,T\) and set
\[
 Q=T^{ad},\qquad C=A T^{bd(1-n)}.
\]
Then \(q=T^{abd},\ c=A^a q^{1-n}\). This is a finite extension of parameter fields. Put \(B=A^a\) and
\[
 R_j(Z)=q^{-j(n-1)} r_j(q^{n-1}Z;Bq^{1-n},q).
\]
The recurrence becomes \(R_{j+1}=(Z-B_j)R_j-ZA_jR_{j-1}\), where
\[
 B_j=\frac1{q^{n-1-j}-B},\qquad
 A_j=\frac{B}{(q^{n-j}-B)(q^{n-1-j}-B)}.
\]
All these coefficients are regular at \(T=0\) for \(0\le j\le n-1\). For \(j<n-1\) their values are \(-1/B,1/B\), respectively. The resulting recurrence gives \(R_j(Z)|_{T=0}=B^{-j}\sum_{i=0}^j(BZ)^i\) through \(j=n-1\). The last pair of coefficients is \(1/(1-B),-1/(1-B)\), giving \(R_n(Z)|_{T=0}=F_n(Z,B)\).

Since \(q^{n-1}=T^{abd(n-1)}\) is a \(d\)-th power, \(R_n(X^d)\) differs from the desired polynomial after extension only by scalar changes. It has a same-degree separable reduction with group \(W\) by the preceding calculation. The [specialization principle](native-parameter-cover-method.html#local-cycles) attains the full geometric upper bound. The [radical block formula](native-parameter-cover-method.html#radical-blocks) gives the arithmetic conclusion, and the [monomial change theorem](native-parameter-cover-method.html#monomial-covers) finishes the proof.
