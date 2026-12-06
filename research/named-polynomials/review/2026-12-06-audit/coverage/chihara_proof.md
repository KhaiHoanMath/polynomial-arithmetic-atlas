# Chihara and generalized Gegenbauer polynomials: generic arithmetic

Let $m\ge1$, $\delta\in\{0,1\}$, and let all displayed parameters be algebraically independent unless the specialization $\gamma=0$ is stated. Write $W_m=C_2\wr S_m$ in its action on $2m$ roots. The monic shifted Jacobi polynomial used below is
\[
 q_m(Z;\alpha,\beta)
 =(-1)^m\frac{(\alpha+1)_m}{(m+\alpha+\beta+1)_m}
 {}_2F_1(-m,m+\alpha+\beta+1;\alpha+1;Z).
\]
Genest–Vinet–Zhedanov, Definition 3.1 and (3.5), give the monic Chihara polynomials as
\[
 C_{2m+\delta}(X;\alpha,\beta,\gamma)
 =(X-\gamma)^\delta q_m(X^2-\gamma^2;\alpha+\delta,\beta).
 \tag{1}
\]
At $\gamma=0$ these are the generalized Gegenbauer polynomials of their §7.1. The monic normalization in the display ensures that the formula continues rationally beyond the real orthogonality range.

**Theorem.** Over $\mathbb Q(\alpha,\beta,\gamma)$, and also over the same rational function field with algebraically closed constants, the degree-$2m$ residual in (1) is irreducible with group $W_m$. The same result holds at $\gamma=0$ over $\mathbb Q(\alpha,\beta)$ and geometrically. Thus odd degree has exactly the displayed linear factor and one irreducible residual. In even degree the whole polynomial is irreducible.

**Proof.** Every residual is even, so its group is a subgroup of $W_m$. First set $\gamma=0$ and put $\beta=t^{-2}$. The coefficient of $Y^{2j}$ in
\[
 t^{-2m}q_m(t^2Y^2;\alpha,1/t^2)
\]
is
\[
 \frac{(-1)^{m+j}\binom mj(\alpha+j+1)_{m-j}}
 {\displaystyle\prod_{\ell=j}^{m-1}
 [1+t^2(m+\alpha+1+\ell)]}.
\]
This proves coefficientwise regularity at $t=0$ and identifies the limiting polynomial as
$(-1)^m m!L_m^{(\alpha)}(Y^2)$.

Generic Laguerre in a squared argument has geometric group $W_m$: its squares have group $S_m$, and at $\alpha=-1$ one simple square-root becomes zero while all other square-roots stay distinct and nonzero. Inertia therefore supplies one pair flip. Conjugation by the transitive action on pairs supplies every independent flip. (The generic Laguerre $S_m$ proof is given in the companion note on multiple orthogonality.) The limit is separable over the generic residue field. The usual specialization inclusion gives $W_m$ as a subgroup of the group at $\gamma=0$; the quadratic base change $\beta=t^{-2}$ only shrinks groups and causes no problem. The evenness upper bound now gives equality and irreducibility.

Next, coefficients in (1) are polynomial in $\gamma$, so specialization $\gamma=0$ is regular. Its separable residual has group $W_m$, and the same lower and upper bounds prove equality for independent $\gamma$. In odd degree replace $\alpha$ by $\alpha+1$; this invertible parameter shift changes no argument. The extra root $\gamma$ is distinct from the residual roots generically because $q_m(0;\alpha+1,\beta)\ne0$. Finally, the arithmetic group contains the geometric group and satisfies the same upper bound. $\square$

This statement concerns independent parameters and the explicitly proved $\gamma=0$ subfamily. It does not classify every rational parameter specialization.

**Primary source.** V. X. Genest, L. Vinet and A. Zhedanov, *A “Continuous” Limit of the Complementary Bannai–Ito Polynomials: Chihara Polynomials*, SIGMA **10** (2014), 038, 18 pp. DOI [10.3842/SIGMA.2014.038](https://doi.org/10.3842/SIGMA.2014.038), [published paper](https://sigma-journal.com/2014/038/sigma14-038.pdf), Definition 3.1, (3.5), §7.1; arXiv:1309.7235. The source supplies the definitions and the generalized Gegenbauer identification. The Galois argument above is an independent deduction.
