# Dual minus-one Hahn polynomials: generic continuation

The dual $-1$ Hahn family has two published formulas, according to the parity of the finite-grid cutoff. Fix one of these formulas, and continue its coefficients in the cutoff $N$. In this note $\alpha,\beta,N$ are independent variables; in particular, no parity is assigned to an indeterminate. The labels **even branch** and **odd branch** identify which rational formula is continued. This is the same independent-cutoff convention used for generic dual Hahn polynomials.

Let $R_n(X)$ be the monic polynomial in the chosen branch, and use the shifted variable $X$ so that the source's polynomial is $R_n(X-1)$. For $n=2m+\delta$, $m\ge1$, $\delta\in\{0,1\}$, its forced factor is $\ell(X)^\delta$, where
\[
 \ell(X)=\begin{cases}
 X-(2N+2-\alpha-\beta),&\text{even branch},\\
 X+\alpha-\beta,&\text{odd branch}.
 \end{cases}
\]
The residual is the monic normalization of
\[
 {}_3F_2\!\left(\begin{matrix}-m,a+X/4,a-X/4\\b,c\end{matrix};1\right),
 \tag{1}
\]
with the following parameters, read from Tsujimoto–Vinet–Zhedanov, §4, (4.6)–(4.9):

| Branch | Degree | $a$ | $b$ | $c$ |
|---|---|---|---|---|
| Even | $2m$ | $(2-\alpha-\beta)/4$ | $-N/2$ | $1-\alpha/2$ |
| Even | $2m+1$ | $(2-\alpha-\beta)/4$ | $1-N/2$ | $1-\alpha/2$ |
| Odd | $2m$ | $(\alpha+\beta+2)/4$ | $(1-N)/2$ | $(\alpha+1)/2$ |
| Odd | $2m+1$ | $(\alpha+\beta+2)/4$ | $(1-N)/2$ | $(\alpha+3)/2$ |

Each map from $(\alpha,\beta,N)$ to $(a,b,c)$ is invertible affine. The monic prefactor in (1) is $16^m(b)_m(c)_m$. The preprint's (4.9) has the evident degree-label typo $R_{2m}$ on its left side: its right side has degree $2m+1$. The odd-degree recurrence verifies the formula with $R_{2m+1}$.

**Theorem.** For either continued branch, the even polynomial and the odd-degree residual are irreducible of degree $2m$ over $\mathbb Q(\alpha,\beta,N)$, and their arithmetic and geometric Galois groups are $W_m=C_2\wr S_m$. The odd-degree linear factor is fixed, and the displayed factorization is complete.

**Proof.** Rescale $X$ by $4$; this does not change irreducibility or the root action. Formula (1) becomes
\[
 H_m(Z)=(b)_m(c)_m
 {}_3F_2(-m,a+Z,a-Z;b,c;1),
\]
which is monic and even of degree $2m$. Its group is therefore contained in $W_m$. The independent parameters $a,b,c$ may be used in place of $\alpha,\beta,N$.

Specialize $a=0$, which is regular, and put $c=t^{-2}$, $Z=Y/t$. Normalize by $t^{2m}$. In its finite hypergeometric sum,
\[
 \frac{(Y/t)_k(-Y/t)_k}{(t^{-2})_k}
 =\frac{\prod_{j=0}^{k-1}(j^2t^2-Y^2)}
 {\prod_{j=0}^{k-1}(1+jt^2)},
 \qquad t^{2m}(t^{-2})_m\longrightarrow1.
\]
All denominators are units at $t=0$, and the limiting monic polynomial is
\[
 (b)_m\,{}_1F_1(-m;b;-Y^2)=m!L_m^{(b-1)}(-Y^2).
\]
It is separable with geometric group $W_m$, by the generic squared-Laguerre theorem. Specialization and the quadratic parameter base change give a subgroup $W_m$ of the original geometric group, hence equality with its evenness upper bound. This also proves irreducibility. The arithmetic group contains the geometric group and has the same upper bound. In odd degree the residual cannot have the additional rational root, since it is irreducible of degree at least two. $\square$

This theorem concerns the generic continuation. It makes no uniform claim after $N$ is fixed to an integer: the finite-grid boundary polynomial of degree $N+1$ is a product of its rational grid factors, so a universal fixed-cutoff irreducibility assertion would be false.

**Primary source.** S. Tsujimoto, L. Vinet and A. Zhedanov, *Dual $-1$ Hahn polynomials: “Classical” polynomials beyond the Leonard duality*, Proceedings of the American Mathematical Society **141**(3) (2013), 959–970. DOI [10.1090/S0002-9939-2012-11469-8](https://doi.org/10.1090/S0002-9939-2012-11469-8); [author preprint](https://arxiv.org/pdf/1108.0132), §3, (3.6), (3.7), (3.18), (3.19), and §4, (4.6)–(4.9). The source gives the recurrence, factorization, and explicit polynomial representation; the Galois theorem is the deduction above.
