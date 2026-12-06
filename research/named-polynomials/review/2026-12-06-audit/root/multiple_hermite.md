# Multiple Hermite polynomials with independent centers

The statements below concern rational function fields in independent parameters. They do not assert irreducibility at every tuple of numerical centers. The family is the monic type II multiple Hermite family for the weights \(e^{-X^2+c_jX}\); see Van Assche–Coussement, *Some classical multiple orthogonal polynomials*, §3.4, printed pp. 15–16, [DOI](https://doi.org/10.1016/S0377-0427(00)00503-3), [author text](https://arxiv.org/pdf/math/0103131).

## Definition and the heat operator

Fix \(r\ge2\), positive integers \(n_1,\ldots,n_r\), and \(N=\sum_jn_j\). Put \(a_j=c_j/2\), and define the finite operator
\[
\mathcal T=\exp(-D^2/4)=\sum_{k\ge0}\frac{(-1)^kD^{2k}}{4^k k!},\qquad D=d/dX.
\]
The sum terminates on every polynomial. The monic multiple Hermite polynomial is
\[
H_{\boldsymbol n}(X;\boldsymbol a)
=\mathcal T\prod_{j=1}^r(X-a_j)^{n_j}.
\tag{1}
\]
For completeness, \(\mathcal T X\mathcal T^{-1}=X-D/2\), so the right side is \(\prod_j(X-a_j-D/2)^{n_j}1\). The raising operators commute, since they differ only by scalar constants. On multiplying by \(e^{-X^2+c_jX}\), the \(j\)-th operator becomes \(-D/2\). Integration by parts therefore gives the required \(n_j\) orthogonality conditions for the \(j\)-th weight at distinct real centers. This identifies (1) with the named family, and (1) extends it polynomially to all parameter values.

Write \(h_s=\mathcal T X^s=2^{-s}H_s^{\mathrm{phys}}(X)\) for the monic physicists' Hermite polynomial. Its residual after removing \(X\) in odd degree is irreducible over \(\mathbb Q\). Its full group on the nonzero roots is \(W_{\lfloor s/2\rfloor}\), by the Hermite chapter of this companion. Also
\[
h_{2k}(0)=(-1)^k\frac{(2k)!}{4^k k!}\ne0,
\qquad h_{2k+1}(0)=0.
\tag{2}
\]

## Irreducibility at every multi-index over the rational parameter field

**Theorem.** For every positive multi-index with at least two entries, \(H_{\boldsymbol n}\) is irreducible over \(\mathbb Q(a_1,\ldots,a_r)\).

Let \(R=\mathbb Q[a_1,\ldots,a_r]\). Since (1) is monic, a factorization over its fraction field has monic factors in the integrally closed ring \(R[X]\). Setting every \(a_j=0\) gives \(h_N\), without lowering the degree of either factor. If \(N\) is even, the irreducibility of \(h_N\) immediately rules this out.

If \(N\) is odd, \(h_N=X(h_N/X)\), with its second factor irreducible and of degree \(N-1\). Since \(N\ge3\), any factorization of (1) must therefore include a monic linear factor, or equivalently a root \(b\in R\). The coefficient of \(X^k\) in (1) has total parameter degree at most \(N-k\). If \(b\) had total degree \(d>1\), its term \(b^N\) would have degree \(Nd\), larger than every other term of \(H_{\boldsymbol n}(b)\). Thus \(d\le1\).

The homogeneous part of total degree \(N\) in \((X,\boldsymbol a)\) is \(\prod_j(X-a_j)^{n_j}\). Hence the degree-one part of \(b\) must equal one of the \(a_j\); a constant root is impossible by the same homogeneous identity. At \(\boldsymbol a=0\), its constant part is a rational root of \(h_N\), and must be zero. The only candidates are therefore \(b=a_j\).

Fix such a candidate. Specialize \(a_j=0\) and every other center to a single variable \(u\). Set \(M=N-n_j\ge1\). Evaluation of (1) at zero becomes
\[
\sum_{k=0}^{M}\binom Mk(-u)^{M-k}h_{n_j+k}(0).
\tag{3}
\]
If \(n_j\) is even, the leading coefficient, at \(k=0\), is nonzero by (2). If \(n_j\) is odd, the first nonzero coefficient is the one at \(k=1\), again by (2). Expression (3) is therefore nonzero. None of the candidates is a root, completing the proof.

## Exact arithmetic groups in odd degree and balanced two-center degree

If \(N=2m+1\) is odd, the specialization at all centers zero is separable and has group \(W_m\) on \(2m\) roots, fixing zero. This embeds into the generic arithmetic group \(G\le S_N\). The irreducibility just proved makes \(G\) transitive. A point stabilizer contains \(W_m\), which acts transitively on the remaining \(N-1\) points, so \(G\) is doubly transitive. It also contains an individual pair flip, a transposition. Conjugating that transposition by the doubly transitive group gives every transposition. Thus
\[
\operatorname{Gal}\bigl(H_{\boldsymbol n}/\mathbb Q(\boldsymbol a)\bigr)=S_N
\quad(N\text{ odd}).
\tag{4}
\]

For \(r=2\) and \(\boldsymbol n=(m,m)\), set \(b=(a_1+a_2)/2\) and \(v=(a_1-a_2)/2\). Translation commutes with \(\mathcal T\), so
\[
H_{m,m}(b+Y)=\mathcal T_Y(Y^2-v^2)^m
\]
is even in \(Y\). Its roots form \(m\) opposite pairs about the rational-function center \(b\), giving the upper bound \(W_m\). Separability and the absence of a central root follow, for example, from the specialization \(v=0\), which gives \(h_{2m}\). This specialization has the full arithmetic group \(W_m\). Consequently
\[
\operatorname{Gal}\bigl(H_{m,m}/\mathbb Q(a_1,a_2)\bigr)=W_m.
\tag{5}
\]
For \(m\ge2\), (5) excludes \(S_{2m}\). This is why a generic full symmetric assertion for all multiple Hermite multi-indices would be false.

## Arithmetic and geometric groups when an index equals one

If at least one \(n_j=1\), both groups are \(S_N\). Specialize every other center to zero and retain its center \(u\). Formula (1) becomes
\[
H_{N-1,1}(X;0,u)=h_N(X)-u h_{N-1}(X).
\]
The Hermite recurrence and derivative identity give, for \(R=h_N/h_{N-1}\),
\[
R'=2R^2-2XR+N.
\tag{6}
\]
The numerator and denominator are coprime, the poles of \(R\) are simple, and infinity is also a simple pole. Thus they are unramified. At a finite critical point with value \(v\), (6) gives
\[
v\ne0,\qquad X=v+\frac{N}{2v},\qquad R''=-2v\ne0.
\]
Each critical point is simple, and its value determines it uniquely. Consequently the connected degree-\(N\) cover defined by \(R\) has exactly one simple ramification point above each branch value. Its monodromy is transitive and generated by transpositions, hence is \(S_N\). This proves the geometric group at the specialized pencil. The specialization preserves degree and separability, so the same full geometric group occurs at the independent centers. The arithmetic group is then also \(S_N\).

For even multi-indices with no entry equal to one outside the balanced two-center case, or for geometric groups outside the one-index-equal-to-one case, the present note makes no uniform exact-group claim. The catalogue therefore records the family group status as **Partial**, while rational-function-field irreducibility is **Proved**. These deductions are supplied in the companion; the multiple-orthogonality literature is used for the definition, not credited with the group results.
