# q-Hahn polynomials at fixed cutoff under every rational composition

<span id="q-hahn-fixed-cutoff-groups-theorem"></span>

## The family and the result

Let \(k\) have characteristic zero and fix \(q\in k^\times\). Write
\[
 (z;q)_j=\prod_{i=0}^{j-1}(1-zq^i).
\]
Take \(1\le n\le N\) and \(B=q^{-N}\). The exact conditions needed are
\[
 q^i\ne1\quad(1\le i\le n),\qquad (B;q)_n\ne0.
\]
They always hold when \(q\) is not a root of unity. At a root of unity both tests are required. For instance a primitive fifth root is admissible when \(n=3,N=4\). At \(n=3,N=5\) the factor \(1-q^{-5}\) vanishes.

Following [DLMF 18.27.3](https://dlmf.nist.gov/18.27.E3), use
\[
 Q_n(Y;\alpha,\beta,N;q)
 ={}_3\phi_2(q^{-n},\alpha\beta q^{n+1},Y;\alpha q,q^{-N};q,q).
\]
Here \(Y\) is the polynomial coordinate, taking values \(q^{-x}\) on the lattice. Take independent variables \(T_1,T_2\) and allow all pairs
\[
 \alpha=\eta_1 T_1^{m_{11}}T_2^{m_{12}},\qquad
 \beta=\eta_2 T_1^{m_{21}}T_2^{m_{22}},\qquad
 \eta_i\in k^\times,\quad M=(m_{ij})\in\operatorname{Mat}_2(\mathbb Z),
 \quad\det M\ne0.
\]
This includes the two original independent shapes.

**Theorem.** For every fixed nonconstant rational function \(G=U/V\in k(X)\) of degree \(e\) in lowest terms, \(V^n Q_n(G;\alpha,\beta,N;q)\) has degree \(ne\) and is irreducible over \(\overline{k}(T_1,T_2)\). With \(H,H_{\rm ar},K\) the geometric group, arithmetic group and constant field of the Galois closure of \(G\), its groups over \(\overline{k}(T_1,T_2)\) and \(k(T_1,T_2)\) are
\[
 H\wr S_n,\qquad
 \bigl\{((h_i),\sigma)\in H_{\rm ar}^{n}\rtimes S_n:
 h_1|_K=\cdots=h_n|_K\bigr\}.
\]
The exact constant field is \(K\). In particular all affine powers \(G=v+\eta X^d\) with \(d\ge1\), \(v\in k\) and \(\eta\in k^\times\) give \(C_d\wr S_n\) geometrically and \(C_d^n\rtimes(S_n\times\operatorname{Gal}(k(\zeta_d)/k))\) arithmetically. The degree-zero member is \(1\).

## The terminating series as a Newton expansion {#q-newton-series}

Allow any fixed \(B\in k\) satisfying the same tests and put \(A=\alpha q\), \(C=\alpha\beta q^{n+1}\). Define
\[
 \mathcal H_n(Y)=
 \frac{(A;q)_n}{(-1)^nq^{n(n-1)/2}}\,
 {}_3\phi_2(q^{-n},C,Y;A,B;q,q).
\]
Using \((z;q)_j=(-1)^j q^{j(j-1)/2}\prod_{i<j}(z-q^{-i})\) and
\[
 \frac{(q^{-n};q)_j q^j}{(q;q)_j}
 =(-1)^j q^{-nj+j(j+1)/2}
 \frac{(q;q)_n}{(q;q)_j(q;q)_{n-j}},
\]
one obtains
\[
 \begin{aligned}
 \mathcal H_n(Y)
 &=\sum_{j=0}^n\lambda_j
 \prod_{i=j}^{n-1}(A-q^{-i})
 \prod_{i=0}^{j-1}(C-q^{-i})(Y-q^{-i}),\\
 \lambda_j&=\frac{q^{j(j-n)}(q;q)_n}
 {(B;q)_j(q;q)_j(q;q)_{n-j}}.
 \end{aligned}
\]
The lists \(a_i=b_i=c_i=q^{-i}\) are internally distinct and nonzero. Every \(\lambda_j\) is nonzero.

## Three bases and the shape substitution

The [three Newton bases theorem](three-newton-bases-composition-groups.html#three-bases) now gives the full result for independent \(A,C\). Its [monomial extension](three-newton-bases-composition-groups.html#newton-coordinates) applies in every positive degree, including \(n=1\), by nonvanishing of the grid. The passage from \((\alpha,\beta)\) to \((A,C)\) is itself monomial with exponent matrix \(\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\) of determinant one. Composing with \(M\) retains nonzero determinant. This proves the theorem. The spectral map can have nontrivial monodromy unramified at infinity, as explained in the [single finite root argument](three-newton-bases-composition-groups.html#one-finite-root).

## Rational first shape and a separate power {#rational-first-shape}

For the same full theorem, including every rational \(G\), one may also take
\[
 A=R(T_1),\qquad C=\eta(T_1)T_2^b,
 \qquad R\in k(T_1)\setminus k,\quad
 \eta\in k(T_1)^\times,\quad b\in\mathbb Z\setminus\{0\}.
\]
Indeed zero avoids the whole grid \(q^{-i}\). The [rational first parameter theorem](three-newton-bases-composition-groups.html#moving-multiplier) therefore applies with \(z=0\). Equivalently \(\alpha\) may be any nonconstant rational function of \(T_1\), with \(\beta\) any nonzero rational multiple over \(k(T_1)\) of \(T_2^b\).

For affine spectral powers \(G=v+\gamma X^d\) there is a direct check. The [degree-drop proof](three-newton-bases-composition-groups.html#degree-drops) uses only nonvanishing identities in \(k(A)\) and inertia above \(C=q^{-h}\), \(0\le h<n\). These identities persist under \(A=R(T_1)\), and the second substitution is unramified over every such nonzero value. The symmetric base group persists. At \(C=q^{1-n}\) one root has a simple pole. None of the finite roots equals \(v\), by the nonzero degree-\(n\) leading term in \(A\) of the evaluation at \(v\). The valuation vector of \((Y_i-v)/\gamma\) is \((-1,0,\ldots,0)\), including the single-coordinate case \(n=1\). The [radical block argument](native-parameter-cover-method.html#radical-blocks) proves the affine-power assertion.

The [earlier fixed-cutoff proof](q-hahn-fixed-cutoff-hahn-rational-compositions.html) established irreducibility for independent shapes. For a varying cutoff coordinate see the [generic \(q\)-Hahn theorem](q-hahn-rational-composition-groups.html).
