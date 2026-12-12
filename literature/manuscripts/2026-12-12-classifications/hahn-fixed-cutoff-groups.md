# Hahn polynomials at fixed cutoff under every rational composition

<span id="hahn-fixed-cutoff-groups-theorem"></span>

## Exact scope and result

Let \(k\) have characteristic zero, let \(1\le n\le N\) be integers, and let \(G=U/V\in k(X)\) be a fixed nonconstant rational function of degree \(e\) in lowest terms. Use the [Hahn convention of DLMF 18.20.5](https://dlmf.nist.gov/18.20.E5),
\[
 Q_n(Y;\alpha,\beta,N)={}_3F_2\!\left(
 \begin{matrix}-n,n+\alpha+\beta+1,-Y\\ \alpha+1,-N\end{matrix};1\right).
\]
The shapes \(\alpha,\beta\) may be independent indeterminates. More generally take
\[
 \alpha=s_1+\eta_1 T_1^p T_2^q,\qquad
 \beta=s_2+\eta_2 T_1^r T_2^s,
\]
where \(T_1,T_2\) are independent, the integer exponents satisfy \(ps-qr\ne0\), the multipliers belong to \(k^\times\), and the shifts \(s_1,s_2\in k\) avoid \(-1,\ldots,-n\). The ordinary monomial substitutions have \(s_1=s_2=0\).

**Theorem.** The cleared polynomial \(V^n Q_n(G;\alpha,\beta,N)\) has degree \(ne\) and is irreducible over \(\overline{k}(T_1,T_2)\). If \(H,H_{\rm ar},K\) are the geometric group, arithmetic group and constant field of the Galois closure of \(G\) over \(k(Y)\), the groups are
\[
 \begin{aligned}
 G_{\rm geom}&=H\wr S_n,\\
 G_{\rm ar}&=\bigl\{((h_i),\sigma)\in H_{\rm ar}^{n}\rtimes S_n:
 h_1|_K=\cdots=h_n|_K\bigr\}.
 \end{aligned}
\]
The arithmetic field of definition is \(k(T_1,T_2)\), and its splitting field has exact constants \(K\). For a power \(G(X)=v+\eta X^d\), \(\eta\ne0\), this gives \(C_d\wr S_n\) geometrically and \(C_d^n\rtimes(S_n\times\operatorname{Gal}(k(\zeta_d)/k))\) arithmetically, with constants \(k(\zeta_d)\). At \(n=0\) the polynomial is the unit \(1\).

## From the series to the three bases

The proof works for every fixed \(B\in k\) with \((B)_n\ne0\) in place of \(-N\). Put \(A=\alpha+1\), \(C=n+\alpha+\beta+1\). For independent shapes this change is invertible. Multiplying the terminating series by \((A)_n\) gives
\[
 F(Y)=\sum_{j=0}^n\binom nj
 \frac{(C)_j}{(B)_j}\,
 Y^{\underline j}(A+j)_{n-j},\qquad
 Y^{\underline j}=\prod_{i=0}^{j-1}(Y-i).
\]
The two signs from \((-n)_j\) and \((-Y)_j\) cancel. The [three Newton bases theorem](three-newton-bases-composition-groups.html#three-bases) applies with
\[
 a_i=b_i=-i,\qquad c_i=i,\qquad
 \lambda_j=\frac{\binom nj}{(B)_j}.
\]
Each list is internally distinct. The denominator is nonzero even at \(n=N\) because no factor from \(-N\) through \(-1\) vanishes. The factor \((A)_n\) belongs to the coefficient field and does not change the roots. This proves the assertions for independent shapes, using the [single finite root](three-newton-bases-composition-groups.html#one-finite-root) for maps whose infinity inertia generates only a proper normal subgroup.

## Powers of the original shapes {#original-shapes}

One must check the actual coordinates \(\alpha,\beta\), since translating a parameter changes the ramification of a power substitution. On the line \(\alpha=s_1\), use \(C\) as variable. At \(C=0\), \(A=1+s_1\) and the reduction of \(F\) is the nonzero constant \((1+s_1)_n\). On the line \(\beta=s_2\), one has \(A=C-n-s_2\), so the reduction is \((-n-s_2)_n\ne0\). On either line the leading coefficient \((C)_n/(B)_n\) vanishes simply at \(C=0\). Thus the reversal of the restriction is Eisenstein in \(C\) and the spectral polynomial is separable over \(\overline{k}(C)\). No constant \(v\) can be a root there, since evaluation at \(C=0\) gives the same nonzero constant for every \(v\).

Consequently the entire rational composition has same-degree separable reduction on each of these lines. The [axis inertia test](native-parameter-cover-method.html#axis-inertia) in \((\alpha-s_1,\beta-s_2)\) and the [adjugate argument](native-parameter-cover-method.html#monomial-covers) prove the theorem for the stated substitutions.

There is also an extension with an arbitrary rational first shape. Let
\[
 \alpha=R(T_1),\qquad \beta=s_2+\eta(T_1) T_2^b,
\]
where \(R\in k(T_1)\) is nonconstant, \(s_2\notin\{-1,\ldots,-n\}\) lies in \(k\), \(\eta\in k(T_1)^\times\) and \(b\in\mathbb Z\setminus\{0\}\). The [regularity theorem](three-newton-bases-composition-groups.html#rational-first-coordinate) for \(A=1+R(T_1)\) gives the full group over \(\overline{k}(T_1,C)\). The divisor \(\beta=s_2\) now has \(C=n+1+R(T_1)+s_2\). The preceding separable reduction test on this line persists under the injection \(\overline{k}(\alpha)\hookrightarrow\overline{k}(T_1)\). The cyclic extension in \(T_2\) is totally ramified there, so disjointness gives the same theorem in these coordinates.

## Different coordinates and specializations

For \(n\ge2\) the result also holds for dominant integral monomial substitutions in the different pair \((A,C)\), by the [Newton-coordinate extension](three-newton-bases-composition-groups.html#newton-coordinates), since \(b_1=-1\) and \(b_{n-1}=1-n\) are nonzero. The difference in degree one is genuine. The root is then \(-BA/C\), so squaring both \(A,C\) and taking \(G=X^2\) gives a reducible polynomial over algebraically closed constants.

For example, let \(k=\mathbb Q\), \(n=N=3\), \(G=X+1/X\), \(\alpha=T_1^2 T_2\) and \(\beta=T_1 T_2^2\). The shape determinant is \(3\). The inverse equation \(X^2-YX+1=0\) has discriminant \(Y^2-4\), with two simple zeros. It has geometric and arithmetic group \(C_2\) and constants \(\mathbb Q\). Hence
\[
 X^3 Q_3(X+1/X;T_1^2 T_2,T_1 T_2^2,3)
\]
is an irreducible sextic with group \(C_2\wr S_3\) of order \(48\) over both \(\mathbb Q(T_1,T_2)\) and \(\overline{\mathbb Q}(T_1,T_2)\).

Fixing both shapes numerically can instead change the base polynomial. For example
\[
 Q_3(Y;0,0,3)=-\frac13(2Y-3)(5Y^2-15Y+1).
\]
The [generic Hahn composition theorem](hahn-rational-composition-groups.html) allows an independent cutoff as well as both shapes. With the cutoff variable and both shapes fixed, see the [real orthogonality range](hahn-fixed-shape-irreducibility.html) and the [Iliev–Xu factorization theorem](iliev-xu-hahn-irreducibility.html) for the hypergeometric distribution. The [earlier fixed-cutoff argument](hahn-fixed-cutoff-hahn-rational-compositions.html) proves irreducibility for the independent shapes.
