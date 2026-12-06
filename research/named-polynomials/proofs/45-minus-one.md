# Jacobi and Bannai–Ito minus-one families

**Contribution in these notes — Khai-Hoan Nguyen-Dang.** The arithmetic and geometric Galois determinations below are independent deductions from the published defining identities. The named families, their recurrence and reflection operators, and their classical limits retain the authorship of the cited sources. A historical priority claim for the group determinations has not been established.

Prepared 6 December 2026. All parameters below are algebraically independent. These are function-field results for the continued polynomial formulas, not assertions about every numerical specialization or every finite orthogonality grid. Let \(W_m=C_2\wr S_m\) in its natural action on \(2m\) paired roots.

## Little minus-one Jacobi polynomials {#proof-minus-one--little-minus-one-jacobi-polynomials}

Let \(P_n(X;\alpha,\beta)\) be the monic little \(-1\) Jacobi polynomial of Vinet–Zhedanov, with \(n\ge1\). Then
\[
 \operatorname{Gal}(P_n/\mathbb Q(\alpha,\beta))
 =\operatorname{Gal}(P_n/\overline{\mathbb Q}(\alpha,\beta))=S_n.
\]
In particular, \(P_n\) is irreducible over both fields.

We use the published recurrence and eigenoperator, equations (2.8), (2.12)–(2.16) of the cited paper. Put \(s=\alpha+\beta\) and \(\theta_j=(1+(-1)^j)/2\). The monic recurrence has coefficients
\[
 u_j=\frac{(j+(1-\theta_j)\alpha)(j+\beta+\theta_j\alpha)}{(2j+s)^2},
 \qquad
 b_j=(-1)^j\frac{(2j+1)\alpha+\alpha\beta+\alpha^2+(-1)^j\beta}
 {(2j+s)(2j+s+2)}.
\]
At \(j=0\), cancel the removable factor \(s\), so \(b_0=(\alpha+1)/(s+2)\). Write
\[
 P_{j+1}=(X-b_j)P_j-u_jP_{j-1},\qquad P_{-1}=0,\quad P_0=1.
\]
The eigenoperator \(\mathcal L\) has a bidiagonal monomial action
\[
 \mathcal L X^j=\xi_jX^j+\eta_jX^{j-1},\qquad
 \xi_j=\begin{cases}-2j&j\text{ even},\\2(s+j+1)&j\text{ odd},\end{cases}
 \qquad
 \eta_j=\begin{cases}2j&j\text{ even},\\-2(j+\alpha)&j\text{ odd}.\end{cases}
\]
Thus if \(P_n=\sum_{k=0}^n a_kX^k\), then
\[
 a_n=1,\qquad
 a_k=\frac{\prod_{j=k+1}^n\eta_j}
 {\prod_{j=k}^{n-1}(\xi_n-\xi_j)}\quad(0\le k<n).
 \tag{1}
\]
All these denominators are nonzero in the generic coefficient field.

**A signed-permutation subgroup.** Substitute \(\beta=2/t^2\) and \(X=tY\), and set
\(Q_n(Y)=t^{-n}P_n(tY;\alpha,2/t^2)\). Its recurrence coefficients are \(b_j/t\) and \(u_j/t^2\). They are regular at \(t=0\), and
\[
 \frac{b_j}{t}\longrightarrow0,\qquad
 \frac{u_j}{t^2}\longrightarrow\frac{j+(1-\theta_j)\alpha}{2}.
\]
The limiting polynomial is the monic generalized Dunkl–Hermite polynomial with parameter \(\mu=\alpha/2\). In degree \(n=2m+\delta\), its nonzero factor is proportional to
\[
 L_m^{((\alpha-1)/2+\delta)}(Y^2),\qquad \delta\in\{0,1\}.
\]
This has geometric group \(W_m\): the induced group on squares is the generic Laguerre \(S_m\), and at Laguerre parameter \(-1\) one simple root of the polynomial in the square variable passes through zero, giving a single pair flip. Its conjugates give the full \(C_2^m\). The specialization is separable (including the simple zero root in odd degree), so \(W_m\) embeds in the original geometric group. The quadratic parameter base change \(\beta=2/t^2\) is harmless: its group is already a subgroup of the group over the original field. In odd degree, this embedded \(W_m\) fixes one root and is transitive on all the other \(2m\) roots.

**Odd degree.** Suppose \(n\ge3\) is odd. At \(\alpha=-n\), with \(\beta\) free, equation (1) shows that every coefficient \(a_k\), \(k<n\), is divisible by \(\alpha+n\), and \(a_0\) is divisible exactly once. Indeed only the numerator factor \(\eta_n\) vanishes, and no denominator vanishes generically in \(\beta\). Thus the polynomial is Eisenstein at this parameter divisor. Local geometric inertia gives an \(n\)-cycle, so the group is transitive. Its embedded \(W_m\) lies in a point stabilizer and is transitive on the other roots, so the group is doubly transitive. It contains a transposition (one pair flip in \(W_m\)); double transitivity conjugates that transposition to every transposition. Hence the group is \(S_n\).

**Even degree.** Suppose \(n\ge4\) is even. The subgroup \(W_{n/2}\) already makes the group transitive and supplies a transposition. At the parameter divisor
\[
 t=s+n+2=0
\]
(with \(\alpha\) free), precisely the denominator factor \(\xi_n-\xi_1=-2t\) in (1) vanishes. Consequently \(a_0,a_1\) have simple poles with nonzero residues, and \(a_k\) for \(k\ge2\) are regular. The reciprocal polynomial
\[
 F(Y)=tY^nP_n(1/Y)
\]
has unit leading coefficient and reduction \(Y^{n-1}(c_1+c_0Y)\), with \(c_0c_1\ne0\). Its constant term is exactly \(t\). Hensel lifting separates the root \(-c_1/c_0\) from the zero cluster; the cluster factor is Eisenstein of degree \(n-1\). Local geometric inertia is therefore an \((n-1)\)-cycle fixing the remaining root. A transitive group containing such a cycle is doubly transitive; its transposition again gives \(S_n\).

For \(n=2\), the embedded \(W_1=C_2=S_2\) already proves the result; \(n=1\) is linear. This proves the geometric assertions in every degree. The arithmetic group contains the geometric group and lies in \(S_n\), so it is the same.

## Big minus-one Jacobi polynomials {#proof-minus-one--big-minus-one-jacobi-polynomials}

Let \(B_n(X;\alpha,\beta,c)\) be the monic big \(-1\) Jacobi polynomial. The recurrence coefficients in Vinet–Zhedanov, equations (2.18)–(2.22), are polynomial in \(c\), with denominators depending only on \(\alpha+\beta\). Thus specialization at \(c=0\) is regular. It gives
\[
 B_n(X;\alpha,\beta,0)=P_n(X;\beta,\alpha).
\]
The interchange of \(\alpha\) and \(\beta\) matters: at \(c=0\), the published weight becomes
\((1+X)|X|^\beta(1-X^2)^{(\alpha-1)/2}\). Since the specialized generic little \(-1\) polynomial is separable with group \(S_n\), the big family is irreducible with arithmetic and geometric group \(S_n\) over the fields with independent \(\alpha,\beta,c\).

## Bannai–Ito polynomials {#proof-minus-one--bannaiito-polynomials}

Use the standard four-parameter monic Bannai–Ito polynomial \(T_n(X;r_1,r_2,\rho_1,\rho_2)\) of Tsujimoto–Vinet–Zhedanov. It is the monic eigenpolynomial of
\[
 \mathcal B f(X)
 =\frac{(X-\rho_1)(X-\rho_2)}{2X}[f(X)-f(-X)]
 +\frac{(X-r_1+1/2)(X-r_2+1/2)}{2X+1}[f(-X-1)-f(X)],
\]
with eigenvalue \(n/2\) for even \(n\) and
\(r_1+r_2-\rho_1-\rho_2-(n+1)/2\) for odd \(n\). These are the primary paper's (2.11)–(2.13). Its action on polynomials has polynomial parameter coefficients; the apparent denominators cancel against the corresponding reflection differences.

Specialize
\[
 r_1=1/h,\quad r_2=0,\quad
 \rho_1=1/h+\beta/2,\quad\rho_2=\alpha/2,
 \qquad X=Y/h,
\]
and normalize to the monic polynomial \(h^nT_n(Y/h)\). In these coordinates the two rational multipliers of the operator are
\[
 \frac{Y-1}{2h}-\frac{\alpha+\beta}{4}
       +\frac{\alpha}{4Y}+\frac{\alpha\beta h}{8Y},
 \qquad
 \frac{Y-1}{2h}+\frac14.
\]
The two terms with a pole in \(h\) combine into
\[
 \frac{Y-1}{2}\,
 \frac{f(-Y-h)-f(-Y)}{h},
\]
which is coefficientwise regular on every polynomial. Multiplying the operator by \(-4\) and setting \(h=0\) gives exactly
\[
 2(1-Y)\frac{d}{dY}R
 +(\alpha+\beta+1-\alpha/Y)(I-R),
\]
the little \(-1\) Jacobi operator. Its diagonal eigenvalues are independent of \(h\) and pairwise different over \(\mathbb Q(\alpha,\beta)\). Solving the triangular eigenvector equations from the leading coefficient down therefore proves regularity of every normalized coefficient at \(h=0\), and identifies the limit with \(P_n(Y;\alpha,\beta)\).

This is the regular operator limit in §11, (11.1)–(11.6), pp. 31–32 of the author preprint, specialized explicitly so that no limiting-group assertion is assumed. The initial restriction \(r_2=0\) also has no generic pole: coefficient denominators come only from the nonzero eigenvalue differences. Since the limit has group \(S_n\), generic Bannai–Ito is irreducible with arithmetic and geometric group \(S_n\) over the four-parameter fields.

## Complementary Bannai–Ito polynomials {#proof-minus-one--complementary-bannaiito-polynomials}

The complementary family has a different symmetry. In the notation of Tsujimoto–Vinet–Zhedanov, (5.18)–(5.20),
\[
 C_{2m}(X)=U_m(X^2),\qquad
 C_{2m+1}(X)=(X-\rho_2)V_m(X^2),
\]
where \(U_m,V_m\) are monic Wilson polynomials in the square variable; \(V_m\) is obtained from \(U_m\) by replacing \(\rho_2\) by \(\rho_2+1\). More precisely, \(U_m(X^2)\) is proportional to
\[
 {}_4F_3\!\left(\begin{matrix}
 -m,\ m+a+b+c+d-1,\ a+X,\ a-X\\
 a+b,\ a+c,\ a+d
 \end{matrix};1\right),
 \tag{2}
\]
under the invertible affine substitution
\[
 a=\rho_2,\quad b=\rho_1+1,\quad
 c=\tfrac12-r_1,\quad d=\tfrac12-r_2.
\]
Thus (2) is the degree-\(2m\) polynomial obtained by evaluating Wilson in \(-X^2\). The parameter shift for \(V_m\) is invertible as well. Its monic prefactor is obtained directly from the top hypergeometric term:
\[
 \kappa_m=\frac{(a+b)_m(a+c)_m(a+d)_m}{(m+a+b+c+d-1)_m}.
\]
This also avoids the repeated \(r_1\) in the normalization display following (5.19) of the inspected preprint, where the two distinct factors must involve \(r_1\) and \(r_2\).

**Generic Wilson in a squared argument has group \(W_m\).** The evenness of (2) gives this upper bound. For the matching lower bound, specialize \(a=0\), let \(d\to\infty\), and retain free \(b,c\). The terminating sum becomes
\[
 {}_3F_2\!\left(\begin{matrix}-m,X,-X\\b,c\end{matrix};1\right).
\]
Its leading coefficient in \(X\) is \(1/((b)_m(c)_m)\), so its monic normalization is regular at this limit. Next put \(c=t^{-2}\), \(X=Z/t\), and multiply the monic polynomial by \(t^{2m}\). Term by term,
\[
 \frac{(Z/t)_k(-Z/t)_k}{(t^{-2})_k}
 =\frac{\prod_{j=0}^{k-1}(j^2t^2-Z^2)}
 {\prod_{j=0}^{k-1}(1+jt^2)}
 \longrightarrow(-Z^2)^k,
\]
while \(t^{2m}(t^{-2})_m\to1\). The limiting monic polynomial is
\[
 (b)_m\,{}_1F_1(-m;b;-Z^2)=m!L_m^{(b-1)}(-Z^2).
\]
Every displayed denominator is a unit at the relevant generic limit. Over algebraically closed constants, the change \(Z\mapsto iZ\) identifies this with generic Laguerre in a squared argument, whose group is \(W_m\). These regular separable specializations give the lower bound \(W_m\), proving equality. Arithmetic equality follows from the same paired-root upper bound.

It follows, for \(m\ge1\), that \(C_{2m}\) and \(C_{2m+1}/(X-\rho_2)\) are irreducible of degree \(2m\), with arithmetic and geometric group \(W_m\) over the four independent parameters. In odd degree the additional rational root \(\rho_2\) is fixed and does not coincide generically with a residual root. This is the complete generic factorization.

## Primary references and scope {#proof-minus-one--primary-references-and-scope}

1. L. Vinet and A. Zhedanov, *A “missing” family of classical orthogonal polynomials*, Journal of Physics A: Mathematical and Theoretical **44**(8) (2011), 085201. DOI [10.1088/1751-8113/44/8/085201](https://doi.org/10.1088/1751-8113/44/8/085201). [Author preprint](https://arxiv.org/pdf/1011.1669), §2, (2.8), (2.12)–(2.16), author-preprint pp. 4–5, for the little \(-1\) recurrence and eigenoperator.
2. L. Vinet and A. Zhedanov, *A limit \(q=-1\) for the big \(q\)-Jacobi polynomials*, Transactions of the American Mathematical Society **364**(10) (2012), 5491–5507. DOI [10.1090/S0002-9947-2012-05539-5](https://doi.org/10.1090/S0002-9947-2012-05539-5). [Author preprint](https://arxiv.org/pdf/1011.1429), (2.18)–(2.22), author-preprint p. 4, and the paragraph after (4.9), p. 10, for the regular \(c=0\) specialization and parameter interchange.
3. S. Tsujimoto, L. Vinet and A. Zhedanov, *Dunkl shift operators and Bannai–Ito polynomials*, Advances in Mathematics **229**(4) (2012), 2123–2158. DOI [10.1016/j.aim.2011.12.020](https://doi.org/10.1016/j.aim.2011.12.020). [Author preprint](https://arxiv.org/pdf/1106.3512), (2.11)–(2.13), author-preprint p. 6; §11, pp. 31–32; and (5.18)–(5.20), pp. 18–19, for the Bannai–Ito eigenoperator, its limits, and the complementary Wilson representation.

The cited papers define the named families and supply the identities used here. The Galois arguments in this note are independent deductions from those identities and the stated local and specialization arguments; they are not attributed as theorems of those papers.
