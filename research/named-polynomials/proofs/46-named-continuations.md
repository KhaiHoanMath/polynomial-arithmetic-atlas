# Chihara, dual Hahn and Pollaczek families

**Contribution in these notes — Khai-Hoan Nguyen-Dang.** We give generic arithmetic and geometric Galois determinations for the named continuations stated below. The primary sources supply their polynomial formulas and recurrences; the group arguments use regular specialization and explicitly checked normalizations. A historical priority claim has not been established.

## Chihara and generalized Gegenbauer polynomials: generic arithmetic {#proof-continued--chihara-and-generalized-gegenbauer-polynomials-generic-arithmetic}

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

Generic Laguerre in a squared argument has geometric group $W_m$: its squares have group $S_m$, and at $\alpha=-1$ the polynomial in the square variable has a simple root at zero and all its other roots are simple and nonzero. Inertia therefore supplies one pair flip. Conjugation by the transitive action on pairs supplies every independent flip. (The generic Laguerre $S_m$ proof is given in the companion note on multiple orthogonality.) The limit is separable over the generic residue field. The usual specialization inclusion gives $W_m$ as a subgroup of the group at $\gamma=0$; the quadratic base change $\beta=t^{-2}$ only shrinks groups and causes no problem. The evenness upper bound now gives equality and irreducibility.

Next, coefficients in (1) are polynomial in $\gamma$, so specialization $\gamma=0$ is regular. Its separable residual has group $W_m$, and the same lower and upper bounds prove equality for independent $\gamma$. In odd degree replace $\alpha$ by $\alpha+1$; this invertible parameter shift changes no argument. The extra root $\gamma$ is distinct from the residual roots generically because $q_m(0;\alpha+1,\beta)\ne0$. Finally, the arithmetic group contains the geometric group and satisfies the same upper bound. $\square$

This statement concerns independent parameters and the explicitly proved $\gamma=0$ subfamily. It does not classify every rational parameter specialization.

**Primary source.** V. X. Genest, L. Vinet and A. Zhedanov, *A “Continuous” Limit of the Complementary Bannai–Ito Polynomials: Chihara Polynomials*, SIGMA **10** (2014), 038, 18 pp. DOI [10.3842/SIGMA.2014.038](https://doi.org/10.3842/SIGMA.2014.038), [published paper](https://sigma-journal.com/2014/038/sigma14-038.pdf), Definition 3.1 and (3.5), p. 6; §7.1, p. 14; arXiv:1309.7235. The source supplies the definitions and the generalized Gegenbauer identification. The Galois argument above is an independent deduction.


## Dual minus-one Hahn polynomials: generic continuation {#proof-continued--dual-minus-one-hahn-polynomials-generic-continuation}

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

**Primary source.** S. Tsujimoto, L. Vinet and A. Zhedanov, *Dual $-1$ Hahn polynomials: “Classical” polynomials beyond the Leonard duality*, Proceedings of the American Mathematical Society **141**(3) (2013), 959–970. DOI [10.1090/S0002-9939-2012-11469-8](https://doi.org/10.1090/S0002-9939-2012-11469-8); [author preprint](https://arxiv.org/pdf/1108.0132), §3, (3.6), (3.7), (3.18), (3.19), and §4, (4.6)–(4.9), author-preprint pp. 7–8. The source gives the recurrence, factorization, and explicit polynomial representation; the Galois theorem is the deduction above.


## Generic Pollaczek and associated Pollaczek polynomials {#proof-continued--generic-pollaczek-and-associated-pollaczek-polynomials}

Let $n\ge1$. The type 2 Pollaczek polynomial has independent parameters $\lambda,a,b$; the type 3, or associated Pollaczek, polynomial has the additional independent parameter $c$. These are the families of DLMF §18.35, distinct from the Meixner–Pollaczek family. We use their monic normalizations $Q_n^{(\lambda)}(X;a,b,c)$.

**Theorem.** The type 2 polynomial is irreducible with Galois group $S_n$ over both $\mathbb Q(\lambda,a,b)$ and $\overline{\mathbb Q}(\lambda,a,b)$. The type 3 polynomial has the same conclusions over the corresponding fields with $c$ adjoined. The statement concerns independent parameters; it does not assert the result for every numerical specialization.

### Proof {#proof-continued--proof}

DLMF (18.35.2_2)–(18.35.2_4), or the original recurrence in Charris–Ismail–Monsalve (5.35), gives
\[
 Q_{j+1}=(X-d_j)Q_j-e_jQ_{j-1},\qquad Q_{-1}=0,\quad Q_0=1,
\]
where
\[
 d_j=-\frac{b}{j+c+\lambda+a},\qquad
 e_j=\frac{(j+c)(j+c+2\lambda-1)}
 {4(j+c+\lambda+a-1)(j+c+\lambda+a)}.
\]
The term $e_0Q_{-1}$ is immaterial. Type 2 is exactly $c=0$, a regular specialization of the monic recurrence over the generic remaining parameters.

For type 2, put
\[
 a=t^{-1}-\lambda,\qquad b=t^{-1},\qquad X=-1+tY,
 \qquad R_j(Y)=t^{-j}Q_j(-1+tY;\lambda,t^{-1}-\lambda,t^{-1},0).
\]
The transformed monic recurrence has coefficients
\[
 \widetilde d_j=\frac{d_j+1}{t}=\frac{j}{1+jt},\qquad
 \widetilde e_j=\frac{e_j}{t^2}
 =\frac{j(j+2\lambda-1)}{4(1+(j-1)t)(1+jt)}.
\]
They are regular at $t=0$, so induction proves the same for every coefficient of every $R_j$. At $t=0$ the recurrence becomes
\[
 R_{j+1}=(Y-j)R_j-\frac{j(j+2\lambda-1)}4R_{j-1}.
\]
Writing $\widehat L_n^{(\alpha)}=(-1)^n n!L_n^{(\alpha)}$ for monic Laguerre, this uniquely identifies the limit as
\[
 R_n(Y)\big|_{t=0}
 =2^{-n}\widehat L_n^{(2\lambda-1)}(2Y+2\lambda).
 \tag{1}
\]
The parameter $2\lambda-1$ is independent, and the affine change of variable is invertible. Generic Laguerre has geometric group $S_n$, as recalled below. The polynomial in (1) is therefore separable with group $S_n$ over $\overline{\mathbb Q}(\lambda)$.

For clarity, the specialization is performed in two regular steps: first restrict to $b=\lambda+a$, then write $b=t^{-1}$ and make the invertible affine change of variable. The discriminant on the restricted family is nonzero because its normalized limit is separable. A separable specialization embeds its Galois group in the generic group: over the ring where the monic coefficients and discriminant are regular units, the finite étale cover ordering the roots pulls back to the specialized base, whose monodromy is a subgroup. Applying this first at $t=0$, then to the parameter restriction, shows that the type 2 geometric group contains $S_n$. It is a subgroup of $S_n$, so equality follows. Specializing the type 3 family regularly at $c=0$ proves the same conclusion there. The arithmetic groups contain their geometric groups and lie in $S_n$, so they also equal $S_n$. Transitivity proves irreducibility. $\square$

### The generic Laguerre fact used in the proof {#proof-continued--the-generic-laguerre-fact-used-in-the-proof}

Over an algebraically closed characteristic-zero constant field, the monic degree-$n$ Laguerre polynomial with independent parameter $\alpha$ has group $S_n$. One short proof uses the identity
\[
 L_n^{(-k)}(X)=(-X)^k\frac{(n-k)!}{n!}L_{n-k}^{(k)}(X)
 \qquad(1\le k\le n).
\]
The nonzero factor has distinct positive roots, and its constant term is nonzero. The constant term of $L_n^{(\alpha)}$ is $(\alpha+1)_n/n!$, which vanishes simply at $\alpha=-k$. Hensel lifting therefore gives an Eisenstein degree-$k$ zero cluster at this divisor; in characteristic zero its inertia is a $k$-cycle fixing the other roots. For $n\ge3$, take $k=n,n-1,2$. The $n$-cycle gives transitivity, the $(n-1)$-cycle makes a point stabilizer transitive on the remaining roots, and the transposition then gives $S_n$. For $n=2$ use $k=2$; degree one is immediate. The polynomial identity follows directly from the terminating Laguerre formula, DLMF (18.5.12), and the root statement is the usual Laguerre orthogonality for $k>-1$.

### Exact sources {#proof-continued--exact-sources}

- NIST Digital Library of Mathematical Functions, [§18.35](https://dlmf.nist.gov/18.35), (18.35.0_5), (18.35.2), (18.35.2_2)–(18.35.2_4), and the paragraph after (18.35.2_5). These identify the three named types, their monic normalization and recurrence, and the associated-family terminology. The type 1 restriction $\lambda=1/2,c=0$ is not part of the independent-parameter theorem above.
- J. A. Charris, M. E. H. Ismail and S. Monsalve, *On sieved orthogonal polynomials. X. General blocks of recurrence relations*, Pacific Journal of Mathematics **163**(2) (1994), 237–267, [publisher PDF](https://msp.org/pjm/1994/163-2/pjm-v163-n2-p03-s.pdf), §5, (5.35), printed p.257. This primary paper states the associated Pollaczek recurrence and identifies $c=0$ with ordinary Pollaczek.
- NIST DLMF, [§18.5, (18.5.12)](https://dlmf.nist.gov/18.5.E12), for the terminating Laguerre formula; [§18.3](https://dlmf.nist.gov/18.3), for Laguerre orthogonality.

The cited sources supply the defining recurrences and identities. The Galois deductions and the coefficientwise regularity verification for (1) are supplied here; no source is credited with an unlocated Galois theorem.
