# Independent audit of the multiple orthogonal additions

**Date:** 6 December 2026. **Draft reviewed:** the three independent-parameter statements in the coverage agent's multiple orthogonal proof note. **Verdict:** all three Galois-group deductions are valid in their stated generic scopes. No change of parameter scope or monic normalization is required.

## Published normalizations

I independently inspected Van Assche–Coussement, *Some classical multiple orthogonal polynomials*, arXiv:math/0103131, equations (3.24), (3.34), and (3.37), on printed pp. 9, 13, and 14. They agree with the draft. In particular, the Jacobi–Piñeiro prefactor really is

\[
(-1)^N\prod_j(N+\alpha_0+\alpha_j+1)_{n_j},
\]

not a product with $n_j$ replacing $N$ in the starting terms. The ordinary Jacobi family in this paper is monic on $[0,1]$, and its Jacobi-to-Laguerre limit appears directly as equation (1.12), printed p. 3.

## The specialization argument

The root-ordering cover argument applies to all the stated specializations. After inverting the leading normalization and discriminant, the parameter spaces are smooth open subsets of affine space. An ordering of the roots gives a finite étale $S_N$-torsor, possibly disconnected. A connected component is a torsor for its stabilizer, the generic splitting group. Pulling this component back along an integral parameter specialization gives a finite étale torsor for the same group; the stabilizer of a connected component of the pullback is the specialized splitting group. Therefore the specialized group embeds in the original group.

This use of arbitrary codimension is legitimate. It does not presume that the specialized weights still define a perfect multiple-orthogonality system. It requires only regular coefficients, preservation of degree, and a nonzero specialized discriminant; all are checked.

## Generic Laguerre group

The proposed local proof of $S_N$ is sound. At $a=-k$, the monic Laguerre polynomial factors as $X^k$ times a polynomial with simple nonzero roots. In the completed local ring at $a=-k$, Hensel's lemma separates these factors. The cluster factor has all nonleading coefficients divisible by $a+k$, and its constant term has valuation one because the full constant term does and the other factor has unit constant term. It is therefore Eisenstein of degree $k$.

With algebraically closed characteristic-zero constants, the local extension is tame and its inertia acts as a $k$-cycle on the cluster, fixing the other roots. The cases $k=N,N-1,2$ give a transitive group, a point stabilizer transitive on its remaining points, and a transposition. Hence the group is doubly transitive and contains every transposition by conjugation. The cases $N=1,2$ are immediate. No assertion about all numerical Laguerre parameters is used.

## Multiple Laguerre of the first kind

The identity

\[
X^{-b}D^kX^{k+b}=(E+b+1)_k,\qquad E=XD,
\]

holds on every monomial and hence as a differential operator. The factors commute because they are polynomials in $E$. At $\alpha_j=a+\sum_{i<j}n_i$, the factors form one consecutive product $(E+a+1)_N$.

Regularity is especially transparent after conjugating by $e^{-X}$. Each linear factor $E+c$ acts on a polynomial factor $P$ by

\[
P\longmapsto XP'+(c-X)P.
\]

Starting from 1, this produces a degree-$N$ polynomial with polynomial parameter coefficients and leading coefficient $(-1)^N$. The specialized polynomial is the monic ordinary Laguerre polynomial. Thus all required specialization hypotheses hold.

## Jacobi–Piñeiro

There is no hidden division by $\alpha_i-\alpha_j$. To see this directly, put $b=\alpha_0$ and apply the $N$ linear factors $E+c$ to $(1-X)^{N+b}$. After $k$ factors write the result as

\[
(1-X)^{N+b-k}P_k(X),\qquad P_0=1.
\]

The next factor gives the polynomial recursion

\[
P_{k+1}=X(1-X)P_k'
 \bigl(c(1-X)-X(N+b-k)\bigr)P_k.
\tag{1}
\]

If $P_k$ has degree $k$, its leading coefficient is multiplied by $-(N+b+c)$. Thus the output after dividing by $(1-X)^b$ has polynomial coefficients and exactly the published leading coefficient

\[
(-1)^N\prod_j(N+b+\alpha_j+1)_{n_j}.
\]

At the staggered specialization this becomes $(-1)^N(N+b+a+1)_N$, a nonzero element of $\mathbb Q(a,b)$. The normalized polynomial is exactly the ordinary monic Jacobi polynomial for the weight $X^a(1-X)^b$, so its degree and separability are preserved.

For an entirely explicit check on the subsequent Jacobi-to-Laguerre limit, let $J_N^{(b,a)}$ denote that monic shifted Jacobi polynomial and put $s=1/b$. Then

\[
s^{-N}J_N^{(1/s,a)}(sX)
=\sum_{j=0}^{N}
\frac{(-1)^{N+j}\binom Nj(a+j+1)_{N-j}}
 {\displaystyle\prod_{\ell=j}^{N-1}
        (1+s(N+a+1+\ell))}\,X^j.
\tag{2}
\]

Every denominator in (2) is a unit at $s=0$, and the limit is precisely $(-1)^N N!L_N^{(a)}(X)$. This verifies coefficientwise regularity and the monic normalization, without relying on an informal analytic limit.

## Multiple Laguerre of the second kind

Write the commuting differential-operator product as

\[
\prod_j(D-c_j)^{n_j}=\sum_{k=0}^{N}b_kD^k.
\]

After applying it to $X^{N+\alpha}$ and dividing by $X^\alpha$, the coefficient of $X^{N-k}$ is

\[
b_k(N+\alpha)(N+\alpha-1)\cdots(N+\alpha-k+1).
\]

The leading coefficient is $b_0=(-1)^N\prod_jc_j^{n_j}$. This proves precisely the stated denominator bound. Setting all $c_j=1$ is regular and gives the monic ordinary Laguerre polynomial. Coalescence of the measures therefore creates no gap in the argument.

## Editorial points

- The three group conclusions are supplied companion deductions. Van Assche–Coussement should be cited for the definitions and Rodrigues identities, not as authors of these Galois-group results.
- “Generic parameters” should remain in the row names and fields; these arguments do not establish all numerical specializations.
- In the accompanying generalized Dunkl–Hermite alias discussion, the irreducible residual statement requires $m\ge1$. Degree one has constant residual 1.

## Sources inspected and check files

W. Van Assche and E. Coussement, *Some classical multiple orthogonal polynomials*, J. Comput. Appl. Math. **127** (2001), 317–347, DOI <https://doi.org/10.1016/S0377-0427(00)00503-3>; full author text <https://arxiv.org/pdf/math/0103131>. DLMF equations [18.5.12](https://dlmf.nist.gov/18.5.E12) and [18.7.21](https://dlmf.nist.gov/18.7.E21).

The independent certificate program checks the Rodrigues collapses against SymPy's ordinary Jacobi and Laguerre polynomials for several multi-indices, verifies the Jacobi leading coefficient symbolically, and checks formula (2). Its finite checks support normalization only; the proof is uniform in all fixed positive multi-indices.

Parent web references to reopen: full Van Assche–Coussement text turn605998329view0; targeted formulas turn746133826view0, turn746133826view1, turn746133826view2; DLMF limit turn746133826view3.
