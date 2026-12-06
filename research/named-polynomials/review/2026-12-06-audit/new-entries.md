# New scoped entries in the 6 December 2026 revision


## Apéry polynomials for ζ(2)

**Field.** $\mathbb Q$

$a_n(X)=\sum_{k=0}^n\binom nk^2\binom{n+k}{k}X^k$, $n\ge1$.

**Irreducibility / Open.** Sun conjectures irreducibility for all $n\ge1$. The companion proves it for every $n=(p-1)p^r$, with any prime $p$ and $r\ge0$, by reciprocal Eisenstein, and for every $1\le n\le60$ by exact modular certificates.

**Group / Partial.** Exactly $S_n$ for every $1\le n\le60$, with independently replayable modular certificates. No all-degree exact classification is asserted.

The universal irreducibility assertion remains an explicit conjecture. The finite Galois conclusion is certified for the stated range. The independent elementary infinite-family proofs do not claim priority; a 2026 research project also reports them. Galois groups of generating series modulo primes are a separate object.

**Sources.**

- [Z.-W. Sun, irreducibility conjecture, OEIS A005258](https://oeis.org/A005258) — Comment dated 21 March 2013; still listed in record retrieved 6 December 2026

## Apéry polynomials for ζ(3)

**Field.** $\mathbb Q$

$A_n(X)=\sum_{k=0}^n\binom nk^2\binom{n+k}{k}^2X^k$, $n\ge1$.

**Irreducibility / Open.** Sun conjectures irreducibility for all $n\ge1$. The companion proves it for every $n=(p-1)p^r$, with $p\equiv3\pmod4$ prime and $r\ge0$, by a Newton-polygon argument, and for every $1\le n\le60$ by exact modular certificates.

**Group / Partial.** Exactly $S_n$ for every $1\le n\le60$, with independently replayable modular certificates. No all-degree exact classification is asserted.

The universal irreducibility assertion remains an explicit conjecture. The finite Galois conclusion is certified for the stated range. The independent elementary infinite-family proofs do not claim priority; a 2026 research project also reports them. Galois groups of generating series modulo primes are a separate object.

**Sources.**

- [Z.-W. Sun, irreducibility conjecture, OEIS A005259](https://oeis.org/A005259) — Comment dated 21 March 2013; still listed in record retrieved 6 December 2026
- [V. J. W. Guo and J. Zeng, Proof of some conjectures of Z.-W. Sun on congruences for Apéry polynomials, J. Number Theory 132(8) (2012), 1731–1740](https://doi.org/10.1016/j.jnt.2012.02.004) — §1 definition; arXiv:1101.0983

## Bannai–Ito polynomials, generic parameters

**Field.** $\mathbb Q(r_1,r_2,\rho_1,\rho_2)$ or the same rational function field over $\overline{\mathbb Q}$

The degree-$n$ monic eigenpolynomial of the standard four-parameter Bannai–Ito Dunkl shift operator, $n\ge1$, as in Tsujimoto–Vinet–Zhedanov (2.11)–(2.13).

**Irreducibility / Proved.** Irreducible in every positive degree over the stated independent-parameter field.

**Group / Proved.** $S_n$, both arithmetically and geometrically.

The proof exhibits a regular little $-1$ Jacobi limit after $r_1=1/h,r_2=0,\rho_1=1/h+\beta/2,\rho_2=\alpha/2$ and variable scaling. The independent-parameter result does not impose a finite-grid truncation condition.

**Sources.**

- [S. Tsujimoto, L. Vinet and A. Zhedanov, Dunkl shift operators and Bannai–Ito polynomials, Adv. Math. 229(4) (2012), 2123–2158](https://doi.org/10.1016/j.aim.2011.12.020) — (2.11)–(2.13), §11; arXiv:1106.3512v2
- [Tsujimoto–Vinet–Zhedanov author preprint](https://arxiv.org/pdf/1106.3512) — (2.11)–(2.13), §11 (regular little -1 limit)
- [V. X. Genest, L. Vinet and A. Zhedanov, The non-symmetric Wilson polynomials are the Bannai–Ito polynomials, Proc. AMS 144 (2016), 5217–5226](https://doi.org/10.1090/proc/13141) — Alias identification; arXiv:1507.02995

## Big −1 Jacobi polynomials, generic parameters

**Field.** $\mathbb Q(\alpha,\beta,c)$ or $\overline{\mathbb Q}(\alpha,\beta,c)$

The degree-$n$ monic big $-1$ Jacobi polynomial, $n\ge1$, defined by Vinet–Zhedanov (2.18)–(2.22).

**Irreducibility / Proved.** Irreducible in every positive degree over the stated independent-parameter field.

**Group / Proved.** $S_n$, both arithmetically and geometrically.

The regular specialization $c=0$ is little $-1$ Jacobi with its two parameters interchanged. The arithmetic group deduction is supplied in the accompanying proof.

**Sources.**

- [L. Vinet and A. Zhedanov, A limit q=-1 for the big q-Jacobi polynomials, Trans. AMS 364(10) (2012), 5491–5507](https://doi.org/10.1090/S0002-9947-2012-05539-5) — (2.18)–(2.22), and the paragraph after (4.9); arXiv:1011.1429v3
- [L. Vinet and A. Zhedanov, A “missing” family of classical orthogonal polynomials, J. Phys. A: Math. Theor. 44(8) (2011), 085201](https://doi.org/10.1088/1751-8113/44/8/085201) — §2, (2.8), (2.12)–(2.16); arXiv:1011.1669v3

## Chihara and generalized Gegenbauer polynomials, generic parameters

**Field.** $\mathbb Q(\alpha,\beta,\gamma)$; at $\gamma=0$, $\mathbb Q(\alpha,\beta)$; the same fields over $\overline{\mathbb Q}$

$C_{2m+\delta}(X;\alpha,\beta,\gamma)/(X-\gamma)^\delta$, $m\ge1$, $\delta\in\{0,1\}$. Its $\gamma=0$ specialization is generalized Gegenbauer, with $X^\delta$ removed.

**Irreducibility / Proved.** The residual is irreducible of degree 2m, both for independent parameters and in the stated generalized Gegenbauer specialization. Odd degree has exactly the forced linear factor and that irreducible residual.

**Group / Proved.** Exactly $C_2\wr S_m$ on the residual roots, both arithmetically and geometrically; the additional root $\gamma$ is fixed in odd degree.

The residual is a monic shifted Jacobi polynomial in X²−γ². A regular Laguerre limit establishes the full paired-root group already at γ=0, which then embeds in the generic Chihara group. The proof does not assert the same group at every rational parameter specialization.

**Sources.**

- [V. X. Genest, L. Vinet and A. Zhedanov, A “Continuous” Limit of the Complementary Bannai–Ito Polynomials: Chihara Polynomials, SIGMA 10 (2014), 038](https://doi.org/10.3842/SIGMA.2014.038) — Definition 3.1, (3.5), §7.1; arXiv:1309.7235
- [Genest–Vinet–Zhedanov published paper](https://sigma-journal.com/2014/038/sigma14-038.pdf) — Definition 3.1 and (3.5); generalized Gegenbauer specialization in §7.1

## Complementary Bannai–Ito polynomials, generic parameters

**Field.** $\mathbb Q(r_1,r_2,\rho_1,\rho_2)$ or the same rational function field over $\overline{\mathbb Q}$

The monic complementary polynomial $C_{2m+\delta}(X)$, $m\ge1$, $\delta=0,1$; remove the forced factor $(X-\rho_2)^\delta$.

**Irreducibility / Proved.** The even-degree polynomial and the odd-degree residual are irreducible of degree 2m. In odd degree the displayed linear factor and that residual are the complete factorization.

**Group / Proved.** $C_2\wr S_m$ on the residual roots, both arithmetically and geometrically. The additional root $\rho_2$ is fixed in odd degree.

The residual is a Wilson polynomial in $-X^2$ after an invertible affine parameter substitution. A regular limit to generic Laguerre in a squared argument proves the full paired-root group.

**Sources.**

- [S. Tsujimoto, L. Vinet and A. Zhedanov, Dunkl shift operators and Bannai–Ito polynomials, Adv. Math. 229(4) (2012), 2123–2158](https://doi.org/10.1016/j.aim.2011.12.020) — §5, (5.18)–(5.20): Wilson representation and odd-degree factor
- [Tsujimoto–Vinet–Zhedanov author preprint](https://arxiv.org/pdf/1106.3512) — (5.18)–(5.20)

## Coxeter–Narayana polynomials of dihedral type

**Field.** $\mathbb Q$

$N_{I_2(m)}(X)=X^2+mX+1$ for every integer $m\ge3$, at Fuss parameter $1$.

**Irreducibility / Proved.** Irreducible for every $m\ge3$, because $(m-1)^2<m^2-4<m^2$.

**Group / Proved.** $C_2$, with splitting field $\mathbb Q(\sqrt{m^2-4})$.

Includes A2=I2(3), B2=I2(4) and G2=I2(6). These identities describe overlaps with named families, not additional independently counted entries.

**Sources.**

- [D. Armstrong, Generalized Noncrossing Partitions and Combinatorics of Coxeter Groups, Memoirs AMS 202 (2009), no. 949](https://arxiv.org/pdf/math/0611106) — Theorem 3.5.6 and Figure 3.4, at Fuss parameter k=1; printed p. 62

## Coxeter–Narayana polynomials of exceptional types

**Field.** $\mathbb Q$

$N_W(X)=\sum_i\operatorname{Nar}(W,i)X^i$ at Fuss parameter $1$, for $W=F_4,E_6,E_7,E_8,H_3,H_4$. Remove $X+1$ for $E_7,H_3$.

**Irreducibility / Proved.** The four even-rank polynomials are irreducible. In types E7 and H3 the displayed linear factor and the remaining factor are both irreducible; these are the complete factorizations.

**Group / Proved.** $C_2\wr S_2$ for $F_4,H_4$; $C_2\wr S_3$ for $E_6,E_7$; $C_2\wr S_4$ for $E_8$; $C_2$ for $H_3$. The rational root is fixed in odd rank.

The published sources supply the coefficient lists. The accompanying proof and exact modular certificates establish the stated arithmetic groups. G2 is covered by the dihedral row at m=6 and is not counted again.

**Sources.**

- [D. I. Panyushev, ad-nilpotent ideals of a Borel subalgebra: generators and duality, Journal of Algebra 274(2) (2004), 822–846](https://doi.org/10.1016/j.jalgebra.2003.09.007) — §6, following (6.2); exceptional Narayana coefficient lists; arXiv:math/0303107 printed p. 21
- [D. Armstrong, Generalized Noncrossing Partitions and Combinatorics of Coxeter Groups, Memoirs AMS 202 (2009), no. 949](https://arxiv.org/pdf/math/0611106) — Theorem 3.5.6 and Figure 3.4, at Fuss parameter k=1; printed p. 62

## Dual −1 Hahn polynomials, generic continued parameters

**Field.** $\mathbb Q(\alpha,\beta,N)$ and $\overline{\mathbb Q}(\alpha,\beta,N)$, with $N$ independent in either continued parity formula

The monic $R_{2m+\delta}(X-1)/\ell(X)^\delta$, $m\ge1$, $\delta=0,1$. The forced factor is $\ell=X-(2N+2-\alpha-\beta)$ in the even-cutoff formula and $\ell=X+\alpha-\beta$ in the odd-cutoff formula.

**Irreducibility / Proved.** The even polynomial and odd-degree residual are irreducible of degree 2m over the stated independent-parameter field. Odd degree has exactly the displayed linear factor and that residual.

**Group / Proved.** $C_2\wr S_m$ on the residual roots, both arithmetically and geometrically; the additional rational root is fixed in odd degree.

The two parity formulas are continued separately in independent N; no parity is assigned to an indeterminate. The residual is a continuous dual Hahn polynomial in a squared argument after invertible affine parameter changes. A regular squared-Laguerre limit proves the full paired-root group. Fixed finite-grid cutoffs are outside this assertion.

**Sources.**

- [S. Tsujimoto, L. Vinet and A. Zhedanov, Dual −1 Hahn polynomials: “Classical” polynomials beyond the Leonard duality, Proc. AMS 141(3) (2013), 959–970](https://doi.org/10.1090/S0002-9939-2012-11469-8) — §3 recurrences; §4 (4.6)–(4.9); arXiv:1108.0132
- [Tsujimoto–Vinet–Zhedanov author preprint](https://arxiv.org/pdf/1108.0132) — §4, (4.6)–(4.9); correct the evident degree label in (4.9) to 2m+1

## Gončarov polynomials, independent nodes

**Field.** $\mathbb Q(z_0,\ldots,z_{n-1})$, or the same rational function field over $\overline{\mathbb Q}$

The monic degree-$n$ polynomial $g_n(X;z_0,\ldots,z_{n-1})$ characterized by $g_n^{(j)}(z_j)=0$ for $0\le j<n$, with all nodes algebraically independent.

**Irreducibility / Proved.** For $n\ge2$, the full polynomial has the forced factor $X-z_0$ and its degree-$(n-1)$ quotient is irreducible. The case $n=1$ is linear.

**Group / Proved.** $S_{n-1}$ on the residual roots, fixing $z_0$, both arithmetically and geometrically; trivial for $n=1,2$.

Two complete companion proofs, independently audited: separation from derivative splitting fields and the rational specialization $g_n=X^n-nX-(z_0^n-nz_0)$. The group result is supplied here, not attributed to Kung–Yan. Numerical node grids are outside this generic assertion; arithmetic-progressions specialize to Abel polynomials.

**Sources.**

- [J. P. S. Kung and C. Yan, Gončarov polynomials and parking functions, J. Combin. Theory A 102(1) (2003), 16–37](https://doi.org/10.1016/S0097-3165(03)00009-8) — §3, pp. 22–24: defining biorthogonality, derivative/shift identities and arithmetic-progression specialization
- [Kung–Yan full author text](https://sites.math.rutgers.edu/~zeilberg/akherim/bz1.pdf) — §3, pp. 22–24
- [Stacks Project: unramified extensions and their closure properties](https://stacks.math.columbia.edu/tag/0EXQ) — Lemma 15.113.8

## Higher-order Euler polynomials, diagonal order and degree

**Field.** $\mathbb Q$

$D_n(X)=E_n^{(n)}(X)$, $n\ge2$, where $(2/(e^t+1))^r e^{Xt}=\sum_nE_n^{(r)}(X)t^n/n!$.

**Irreducibility / Partial.** For even $m$ and an odd prime $p$, $D_{mp}$ is in $p$-Eisenstein form exactly when $p\nmid m(2^m-1)B_m$. In particular $D_{2p}$ and $D_{4p}$ are irreducible for every odd prime $p$. Eisenstein degrees have lower density at least $(\log2)/2$. Every odd $n\ge3$ is reducible.

**Group / Partial.** Reflection $X\mapsto n-X$ pairs the noncentral roots, giving a $C_2\wr S_s$ upper bound on $s$ distinct pairs. The exact groups at $n=2,3$ are $C_2$ and trivial. No all-degree exact group classification was located.

This is distinct from the ordinary order-one Euler family. The theorem is a criterion and density result, not an all-even-degree irreducibility theorem. At degree three, $D_3=X(X-3/2)(X-3)$, so removing the central factor need not leave an irreducible polynomial.

**Sources.**

- [M. Filaseta and T. Luckner, On nth order Euler polynomials of degree n that are Eisenstein, Indagationes Mathematicae 35(1) (2024), 76–86](https://doi.org/10.1016/j.indag.2023.09.001) — Theorems 1–2; arXiv:2305.09227v2, printed p. 2
- [Filaseta–Luckner author preprint, arXiv:2305.09227v2](https://arxiv.org/pdf/2305.09227) — Theorems 1–2 and the odd-degree observation immediately following

## Jacobi–Piñeiro polynomials, generic parameters

**Field.** $\mathbb Q(\alpha_0,\alpha_1,\ldots,\alpha_r)$, or the same rational function field over $\overline{\mathbb Q}$

The monic type II polynomial $P_{\boldsymbol n}^{(\alpha_0,\boldsymbol\alpha)}(X)$ for weights $X^{\alpha_j}(1-X)^{\alpha_0}$ on $[0,1]$, continued by Rodrigues (3.24). Fix $r\ge2$ and $n_j\ge1$; $N=\sum_jn_j$.

**Irreducibility / Proved.** Irreducible in degree N over the stated independent-parameter field.

**Group / Proved.** $S_N$, both arithmetically and geometrically.

Specializing $\alpha_j=a+\sum_{i<j}n_i$ gives the ordinary degree-N Jacobi polynomial with parameters $(\alpha_0,a)$. The monic normalizing denominator becomes $(N+\alpha_0+a+1)_N\ne0$ in the specialized function field.

**Sources.**

- [W. Van Assche and E. Coussement, Some classical multiple orthogonal polynomials, J. Comput. Appl. Math. 127(1–2) (2001), 317–347](https://doi.org/10.1016/S0377-0427(00)00503-3) — §3.1, Rodrigues (3.24); author preprint arXiv:math/0103131, printed p. 9
- [Van Assche–Coussement author preprint](https://arxiv.org/pdf/math/0103131) — §3.1, Rodrigues (3.24); author preprint arXiv:math/0103131, printed p. 9
- [NIST DLMF, Laguerre finite expansion and Jacobi-to-Laguerre limit](https://dlmf.nist.gov/18.5.E12) — 18.5.12; 18.7.21

## Little −1 Jacobi polynomials, generic parameters

**Field.** $\mathbb Q(\alpha,\beta)$ or $\overline{\mathbb Q}(\alpha,\beta)$

The degree-$n$ monic little $-1$ Jacobi polynomial, $n\ge1$, with recurrence (2.8) and eigenoperator (2.14) in Vinet–Zhedanov.

**Irreducibility / Proved.** Irreducible in every positive degree over the stated independent-parameter field.

**Group / Proved.** $S_n$, both arithmetically and geometrically.

The accompanying proof uses a regular generalized Hermite limit to obtain all pair flips, then an n-cycle at $\alpha=-n$ in odd degree or an $(n-1)$-cycle at $\alpha+\beta=-n-2$ in even degree. This is a generic theorem, not a claim about every rational parameter pair.

**Sources.**

- [L. Vinet and A. Zhedanov, A “missing” family of classical orthogonal polynomials, J. Phys. A: Math. Theor. 44(8) (2011), 085201](https://doi.org/10.1088/1751-8113/44/8/085201) — §2, (2.8), (2.12)–(2.16); arXiv:1011.1669v3
- [Vinet–Zhedanov author preprint](https://arxiv.org/pdf/1011.1669) — §2, (2.8), (2.12)–(2.16)

## Multiple Hermite polynomials with independent centers

**Field.** $\mathbb Q(a_1,\ldots,a_r)$, with independent centers

$H_{\boldsymbol n}(X;\boldsymbol a)=e^{-D^2/4}\prod_j(X-a_j)^{n_j}$; $r\ge2$, $n_j\ge1$, $N=\sum_jn_j$, $D=d/dX$. These are monic type II multiple Hermite polynomials.

**Irreducibility / Proved.** Irreducible for every positive multi-index with at least two centers over the stated rational parameter field.

**Group / Partial.** Arithmetic $S_N$ for odd $N$; arithmetic $W_m=C_2\wr S_m$ for two-center index $(m,m)$. If any $n_j=1$, both arithmetic and geometric groups are $S_N$. Other even multi-indices and the remaining geometric groups are not uniformly determined here.

The all-index irreducibility proof uses the heat-operator identity and Hermite specialization. The single-index-one geometric proof uses the rational map $h_N/h_{N-1}$ and its Riccati identity. Balanced indices $(m,m)$ with $m\ge2$ exclude a uniform $S_N$ assertion. No assertion is made for every numerical tuple of centers.

**Sources.**

- [W. Van Assche and E. Coussement, Some classical multiple orthogonal polynomials (2001)](https://doi.org/10.1016/S0377-0427(00)00503-3) — §3.4; the cited paper defines the family, and the group deductions are proved in the companion
- [Van Assche–Coussement, author text](https://arxiv.org/pdf/math/0103131) — §3.4, printed pp. 15–16

## Multiple Laguerre polynomials of the first kind, generic parameters

**Field.** $\mathbb Q(\alpha_1,\ldots,\alpha_r)$, or $\overline{\mathbb Q}(\alpha_1,\ldots,\alpha_r)$

The monic type II polynomial $L_{\boldsymbol n}^{\boldsymbol\alpha}(X)$ for weights $X^{\alpha_j}e^{-X}$, rationally continued by Rodrigues (3.34). Fix $r\ge2$ and $n_j\ge1$; $N=\sum_jn_j$.

**Irreducibility / Proved.** Irreducible in degree N over the stated independent-parameter field.

**Group / Proved.** $S_N$, both arithmetically and geometrically.

Specializing $\alpha_j=a+\sum_{i<j}n_i$ makes the commuting Rodrigues operators telescope to the degree-N ordinary Laguerre operator. The coefficients remain regular even though this specialization is outside the original AT orthogonality conditions.

**Sources.**

- [W. Van Assche and E. Coussement, Some classical multiple orthogonal polynomials, J. Comput. Appl. Math. 127(1–2) (2001), 317–347](https://doi.org/10.1016/S0377-0427(00)00503-3) — §3.2, Rodrigues (3.34); author preprint arXiv:math/0103131, printed p. 13
- [Van Assche–Coussement author preprint](https://arxiv.org/pdf/math/0103131) — §3.2, Rodrigues (3.34); author preprint arXiv:math/0103131, printed p. 13
- [NIST DLMF, Laguerre finite expansion and Jacobi-to-Laguerre limit](https://dlmf.nist.gov/18.5.E12) — 18.5.12; 18.7.21

## Multiple Laguerre polynomials of the second kind, generic parameters

**Field.** $\mathbb Q(\alpha,c_1,\ldots,c_r)$, or the same rational function field over $\overline{\mathbb Q}$

The monic type II polynomial $L_{\boldsymbol n}^{(\alpha,\boldsymbol c)}(X)$ for weights $X^\alpha e^{-c_jX}$, continued by Rodrigues (3.37). Fix $r\ge2$ and $n_j\ge1$; $N=\sum_jn_j$.

**Irreducibility / Proved.** Irreducible in degree N over the stated independent-parameter field.

**Group / Proved.** $S_N$, both arithmetically and geometrically.

The regular specialization $c_1=\cdots=c_r=1$ collapses the Rodrigues operator to $(D-1)^N$ and gives the ordinary degree-N Laguerre polynomial with free parameter $\alpha$. The claim concerns the continued polynomial, not a uniqueness assertion for coalesced orthogonality weights.

**Sources.**

- [W. Van Assche and E. Coussement, Some classical multiple orthogonal polynomials, J. Comput. Appl. Math. 127(1–2) (2001), 317–347](https://doi.org/10.1016/S0377-0427(00)00503-3) — §3.3, Rodrigues (3.37); author preprint arXiv:math/0103131, printed p. 14
- [Van Assche–Coussement author preprint](https://arxiv.org/pdf/math/0103131) — §3.3, Rodrigues (3.37); author preprint arXiv:math/0103131, printed p. 14
- [NIST DLMF, Laguerre finite expansion and Jacobi-to-Laguerre limit](https://dlmf.nist.gov/18.5.E12) — 18.5.12; 18.7.21

## Pollaczek and associated Pollaczek (generic types 2–3)

**Field.** $\mathbb Q(\lambda,a,b)$ or $\overline{\mathbb Q}(\lambda,a,b)$; adjoin independent $c$ for type 3.

Monic $Q_n^{(\lambda)}(X;a,b,c)$ from DLMF §18.35, $n\ge1$. Type 2 has $c=0$ and independent $\lambda,a,b$; type 3 has all four parameters independent.

**Irreducibility / Proved.** Irreducible in every positive degree over both stated constant fields.

**Group / Proved.** $S_n$ arithmetically and geometrically in each stated scope.

The monic recurrence has a regular Laguerre limit at $a=t^{-1}-\lambda$, $b=t^{-1}$, $X=-1+tY$, proving geometric $S_n$; type 3 specializes regularly at $c=0$. These are distinct from Meixner–Pollaczek. No all-specialization or fixed-$\lambda$ type 1 assertion is made.

**Sources.**

- [NIST DLMF, Pollaczek polynomials](https://dlmf.nist.gov/18.35) — (18.35.0_5), (18.35.2_2)–(18.35.2_4)
- [Charris–Ismail–Monsalve, On sieved orthogonal polynomials. X. General blocks of recurrence relations, Pacific J. Math. 163(2) (1994), 237–267](https://msp.org/pjm/1994/163-2/pjm-v163-n2-p03-s.pdf) — §5, (5.35), p. 257

## Riley polynomials of twist knots, variable meridian trace

**Field.** $\mathbb Q(t)$, with meridian trace $t$ independent

$H_0=1$, $H_1=t^2-3-u$, $H_{q+1}=(u^2+(4-t^2)u+2)H_q-H_{q-1}$ for all integers $q$. The catalogue concerns $q\ne0$: degree $d=2q-1$ for $q>0$ and $d=-2q$ for $q<0$.

**Irreducibility / Proved.** Irreducible over $\mathbb Q(t)$ for every nonzero integer $q$, by the published parabolic irreducibility theorem and monic specialization.

**Group / Claimed.** The independently audited companion argument gives arithmetic and geometric $S_d$ for every nonzero integer $q$. The linear trefoil case has $S_1$.

Unpublished companion group result, independently audited; not attributed to the cited published sources. The trace-zero splitting field $\mathbb Q(\zeta_{|4q-1|})^+$ and the parabolic splitting field have no common ramified finite prime, proving that the generic constant field is rational. Yoon uses $u$ as the negative lower-left matrix entry; $\operatorname{tr}(ab)=t^2-2-u$.

**Sources.**

- [S. Yoon, A vanishing identity of adjoint Reidemeister torsions of twist knots, Algebr. Geom. Topol. 22(1) (2022), 227–249](https://doi.org/10.2140/agt.2022.22.227) — §2.2; equations (4)–(6) in the inspected arXiv v2
- [Yoon author preprint, arXiv:2002.12576v2](https://arxiv.org/pdf/2002.12576) — §2.2, pp. 6–7, equations (4)–(6); Chebyshev convention S_0=0, S_1=1
- [J. Hoste and P. D. Shanahan, Trace fields of twist knots](https://doi.org/10.1142/S0218216501001049) — Theorem 1; irreducibility attribution also checked in Le–Palmer following Theorem 2.1
- [K. Le and R. Palmer, Totally geodesic surfaces in twist knot complements, Pacific J. Math. 319 (2022), 153–179](https://doi.org/10.2140/pjm.2022.319.153) — Equation (3), paragraph following Theorem 2.1, and §5.1, Questions 5.1–5.2
- [T. Morifuji, On a conjecture of Dunfield, Friedl and Jackson, C. R. Acad. Sci. Paris I 350 (2012), 921–924](https://doi.org/10.1016/j.crma.2012.10.013) — §2, p. 922, gives exactly the parabolic normalization; Lemma 2.1, p. 923, states irreducibility, degree, and leading coefficient ±1
- [Morifuji published text at Numdam](https://www.numdam.org/item/10.1016/j.crma.2012.10.013.pdf) — pp. 922–923, §2, Lemma 2.1 and Example 2.2
