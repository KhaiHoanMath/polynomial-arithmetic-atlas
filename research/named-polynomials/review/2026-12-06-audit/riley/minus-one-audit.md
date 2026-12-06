# Independent audit: minus-one Jacobi and Bannai–Ito families

**Date:** 6 December 2026. **Verdict:** all four generic-family determinations in the coverage draft are correct. This audit checked the source normalizations, the limiting operators and coefficient fields, and both parity-dependent inertia arguments. The conclusions concern independent parameter function fields.

## Little minus-one Jacobi

The recurrence and bidiagonal action match Vinet–Zhedanov (2.8), (2.12)–(2.16). Writing $s=\alpha+\beta$,

\[
\xi_j=-2j,\ \eta_j=2j \quad(j\ {\rm even}),\qquad
\xi_j=2(s+j+1),\ \eta_j=-2(j+\alpha)\quad(j\ {\rm odd}),
\]

gives the coefficient recursion $a_k=\eta_{k+1}a_{k+1}/(\xi_n-\xi_k)$ and hence the stated product formula. Its denominator is generically nonzero.

**Hermite limit.** At $\beta=2/t^2$, the published recurrence coefficients satisfy $b_j=O(t^2)$ and

\[
u_j/t^2\longrightarrow [j+(1-\theta_j)\alpha]/2.
\]

Thus $t^{-n}P_n(tY;\alpha,2/t^2)$ is coefficientwise regular and tends to the monic generalized Hermite polynomial for weight $|Y|^\alpha e^{-Y^2}$. The parameter is $\mu=\alpha/2$, and in degree $2m+\delta$ its nonzero factor is the generic Laguerre polynomial in $Y^2$ with parameter $(\alpha-1)/2+\delta$. Its group is $C_2\wr S_m$: generic Laguerre gives $S_m$ on the squares, while a simple square-root passing through zero at Laguerre parameter $-1$ gives a single pair flip. The odd-degree factor $Y$ is simple, since the residual constant term is nonzero generically. Thus the specialization is separable in both parities.

Although $\beta=2/t^2$ is a quadratic base extension, that creates no gap: the group after this extension embeds in the original group, and the good limit embeds the signed-permutation subgroup in the extended group.

**Odd degree.** At $\alpha=-n$ for odd $n$, every lower coefficient contains exactly the vanishing factor $\eta_n=-2(\alpha+n)$ in its numerator. No denominator vanishes in the residue field $\overline{\mathbb Q}(\beta)$. In particular the constant coefficient has valuation one. The polynomial is Eisenstein; tame inertia acts as an $n$-cycle. This proves transitivity. The embedded $C_2\wr S_m$ fixes one point and is transitive on all other points, giving double transitivity. A single pair flip is a transposition, so conjugation gives $S_n$.

**Even degree.** At $\pi=s+n+2=0$, exactly the denominator with index $j=1$ vanishes:

\[
\xi_n-\xi_1=-2\pi.
\]

The coefficients $a_0,a_1$ have simple poles; all $a_k$ for $k\ge2$ are regular. Their residues are nonzero for independent $\alpha$, and

\[
a_0/a_1=(\alpha+1)/n.
\]

Thus $\pi Y^nP_n(1/Y)$ has unit leading coefficient, constant term $\pi$, and reduction $Y^{n-1}(c_1+c_0Y)$ with $c_0c_1\ne0$. Hensel factorization separates the simple nonzero root. The remaining degree-$n-1$ factor has all lower coefficients divisible by $\pi$ and constant coefficient of valuation one. It is Eisenstein, yielding an $(n-1)$-cycle and one fixed point. The signed-permutation subgroup already gives transitivity and a transposition; the additional cycle gives double transitivity and hence $S_n$. The explicit separate treatment of $n=1,2$ is correct.

## Big minus-one Jacobi

The published coefficients (2.18)–(2.22) are regular at $c=0$. The parameter interchange is essential and correctly recorded:

\[
B_n(X;\alpha,\beta,0)=P_n(X;\beta,\alpha).
\]

It also follows directly from the published differential-reflection operators: the big operator at $c=0$ is the negative of the little operator with the parameters exchanged. The two operators have the same monic eigenpolynomials. The lower bound $S_n$ follows by good specialization, and is already the maximal possible group.

## Bannai–Ito

The canonical operator and eigenvalues match Tsujimoto–Vinet–Zhedanov (2.11)–(2.13). Reflection differences cancel its apparent denominators: $f(X)-f(-X)$ is divisible by $X$, and $f(-X-1)-f(X)$ is divisible by $2X+1$. Its polynomial matrix entries are therefore polynomial in the four parameters.

Under $r_1=1/h,r_2=0,\rho_1=1/h+\beta/2,\rho_2=\alpha/2$, and $X=Y/h$, I independently expanded both multipliers. They are exactly

\[
\frac{Y-1}{2h}-\frac{\alpha+\beta}{4}
+\frac{\alpha}{4Y}+\frac{\alpha\beta h}{8Y},
\qquad
\frac{Y-1}{2h}+\frac14.
\]

Their poles combine into

\[
\frac{Y-1}{2h}\bigl(f(-Y-h)-f(-Y)\bigr),
\]

which is polynomial and regular in $h$ for every polynomial $f$. The remaining $1/Y$ terms multiply $f(Y)-f(-Y)$, so are polynomial as well. At $h=0$, multiplication by $-4$ gives precisely the little minus-one operator.

The scaled eigenvalues are $-2j$ for even $j$ and $2(\alpha+\beta+j+1)$ for odd $j$, independent of $h$ and generically pairwise distinct. Downward triangular solving therefore proves regularity of every normalized eigenpolynomial coefficient, not merely convergence of the operator. The restriction $r_2=0$ is also regular generically because the only coefficient denominators are products of these eigenvalue differences. The specialization lower bound proves $S_n$ for the original independent four-parameter family.

The alias “non-symmetric Wilson polynomials” is correct; its exact published reference is Genest–Vinet–Zhedanov, Proc. Amer. Math. Soc. **144** (2016), 5217–5226, DOI <https://doi.org/10.1090/proc/13141>, arXiv:1507.02995.

## Complementary Bannai–Ito

The affine parameter change

\[
a=\rho_2,\quad b=\rho_1+1,\quad c=\tfrac12-r_1,\quad d=\tfrac12-r_2
\]

is invertible. The terminating hypergeometric expression has parameters $a+X,a-X$ and therefore is Wilson in $-X^2$, as the draft states. Its monic normalization is obtained from the top term:

\[
\kappa_m=\frac{(a+b)_m(a+c)_m(a+d)_m}
 {(m+a+b+c+d-1)_m}.
\]

After $a=0$ and $d\to\infty$, this tends to $(b)_m(c)_m$, and the sum tends to \({}_3F_2(-m,X,-X;b,c;1)\). There is no pole at $a=0$ or at the generic limiting point. With $c=t^{-2},X=Z/t$, multiplication by $t^{2m}$ produces the regular monic limit

\[
(b)_m\,{}_1F_1(-m;b;-Z^2)=m!L_m^{(b-1)}(-Z^2).
\]

The product identity in the draft proves this coefficientwise; all its denominators have nonzero constant term at $t=0$. Over algebraically closed constants, $Z\mapsto iZ$ identifies the limit with Laguerre in a squared argument. Its full signed-permutation group gives the matching lower bound to the evident paired-root upper bound. Arithmetic equality then follows too.

For the odd complementary polynomial, replacing $\rho_2$ by $\rho_2+1$ remains an invertible parameter change, so the same proof applies to the residual. Irreducibility of this degree-$2m$ residual, for $m\ge1$, also proves it cannot have the base-field element $\rho_2$ as a root. Thus the displayed linear factor is generically distinct and the factorization is complete.

**Source typo:** the inspected arXiv v2 page 18 repeats $r_1$ twice in each displayed normalization factor after (5.19), although (5.18) and (5.19) have separate $r_1,r_2$ denominators. This was confirmed in the PDF image, not inferred from extraction. Deriving $\kappa_m$ from the leading hypergeometric term, as above, avoids that apparent typographical error.

## Source records

The full primary papers were inspected at <https://arxiv.org/pdf/1011.1669>, <https://arxiv.org/pdf/1011.1429>, and <https://arxiv.org/pdf/1106.3512>. Their definitions and limits support the identification of the named families. The Galois-group arguments are companion deductions and should retain that provenance.

Parent web references to reopen before citation: little operator turn188049783view0; BI operator/eigenvalues turn513045567view0; BI limits turn188049783view3; big recurrence/interchange turn513045567view2 and turn513045567view3; complementary formula turn188049783view4; normalization-page image turn979606868view0; nonsymmetric-Wilson identification turn227892076search0.
