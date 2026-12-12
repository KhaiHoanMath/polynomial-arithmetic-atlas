# Big q-Jacobi polynomials with a fixed third shape

<span id="big-q-jacobi-fixed-third-groups-theorem"></span>

## Every rational composition

Let \(k\) have characteristic zero, fix \(c\in k,\ q\in k^\times\) and assume
\[
 n\ge1,\qquad q^j\ne1\ (1\le j\le n),\qquad(cq;q)_n\ne0,
 \qquad (z;q)_n=\prod_{i=0}^{n-1}(1-zq^i).
\]
The value \(c=0\) is allowed. The [DLMF 18.27.5 normalization](https://dlmf.nist.gov/18.27.E5) is
\[
 P_n(Y;a,b,c;q)={}_3\phi_2(q^{-n},abq^{n+1},Y;aq,cq;q,q).
\]
Let \(G=U/V\in k(X)\) be any fixed nonconstant rational function of degree \(e\) in lowest terms. Let \(a,b\) be independent, or more generally
\[
 a=\eta_1 T_1^p T_2^s,\qquad b=\eta_2 T_1^r T_2^t,\qquad
 p,s,r,t\in\mathbb Z,\quad pt-rs\ne0,\quad \eta_i\in k^\times,
\]
with \(T_1,T_2\) independent.

**Theorem.** The polynomial \(V^nP_n(G;a,b,c;q)\) is irreducible over \(\overline{k}(T_1,T_2)\) and has degree \(ne\). Write \(H,H_{\rm ar},K\) for the two monodromy groups and the exact constant field of the Galois closure of \(G\) over \(k(Y)\). The geometric group is \(H\wr S_n\). The arithmetic group over \(k(T_1,T_2)\) is
\[
 \bigl\{((h_i),\sigma)\in H_{\rm ar}^{n}\rtimes S_n:
    h_1|_K=\cdots=h_n|_K\bigr\}
\]
and the exact constant field is \(K\). The index-zero polynomial is \(1\).

## Proof

The denominator shape \(B=cq\) is fixed. Set \(A=aq\) and \(C=abq^{n+1}\). After multiplication by \((A;q)_n/((-1)^n q^{n(n-1)/2})\), the polynomial in \(Y\) has exactly the [terminating Newton expansion](q-hahn-fixed-cutoff-groups.html#q-newton-series) with
\[
 a_i=b_i=c_i=q^{-i},\qquad
 \lambda_j=\frac{q^{j(j-n)}(q;q)_n}
 {(cq;q)_j(q;q)_j(q;q)_{n-j}}.
\]
Here \(c_i\) denotes a spectral node, independent of the fixed shape \(c\). The hypotheses give distinct nonzero nodes and nonzero coefficients. The [three-bases theorem](three-newton-bases-composition-groups.html#three-bases) therefore applies. Its [monomial extension](three-newton-bases-composition-groups.html#newton-coordinates) handles this whole range, since replacing \((a,b)\) by \((aq,abq^{n+1})\) preserves the determinant \(pt-rs\). This proof does not require an integer cutoff representing \(cq\).

## A rational first shape

There is a further substitution valid for every fixed rational \(G\). One may set \(A=R(T_1)\) and \(C=\eta(T_1)T_2^h\), where \(R\in k(T_1)\) is nonconstant, \(\eta\in k(T_1)^\times\) and \(h\in\mathbb Z\setminus\{0\}\). Equivalently
\[
 a=\frac{R(T_1)}q,\qquad b=\frac{\eta(T_1)T_2^h}{q^n R(T_1)}.
\]
The [rational first parameter theorem](three-newton-bases-composition-groups.html#moving-multiplier) applies, since zero avoids every \(q^{-i}\). In particular, for \(G=v+\gamma X^d\), \(v\in k,\ \gamma\in k^\times,\ d\ge1\), one obtains geometric group \(C_d\wr S_n\), arithmetic group \(C_d^n\rtimes(S_n\times\operatorname{Gal}(k(\zeta_d)/k))\) and constants \(k(\zeta_d)\). The [simple-pole calculation](q-hahn-fixed-cutoff-groups.html#rational-first-shape) also proves this special case directly.

For the theorem with all three shape parameters independent see [generic big \(q\)-Jacobi compositions](big-q-jacobi-rational-composition-groups.html).
