# Complete factorization probability for random Jacobi matrices

14 December 2026. This note covers the full original bounded scopes of the Atlas rows `one-dimensional-anderson-model-random-jacobi-characteristic-polynomial` and `dyson-random-hopping-jacobi-characteristic-polynomials`. It also proves both stronger statements for the entire logarithmic-tail classes in Bary-Soroker–Garzoni–Sodin. The new steps are a uniform first-moment argument combining finite-field mixing with the 2026 Dedekind zero-free theorem, and a primewise replacement argument for unbounded hopping variables.

The full implications below are proved from the external universal zero-free assertion stated under **Primary inputs**. The unconditional conclusions inherit that preprint dependency. The Atlas records them as **Claimed**, with review status **Source checked**; see [analytic provenance and the review boundary](random-factor-transfer.html#analytic-provenance).

## The complete statements

**Theorem A.** Let the integer random variables \(V_1,V_2,\ldots\) be iid and nonconstant, and suppose that for some \(B_0,\beta>0\),
\[
 \mathbb P(|V_1|\ge t)\le B_0(\log t)^{-\beta}\qquad(t\ge3).
 \tag{T}
\]
This includes every nondegenerate bounded integer law. Let \(J_n\) be the symmetric tridiagonal matrix with diagonal \(V_1,\ldots,V_n\) and adjacent off-diagonal entries one. If \(P_n(X)=\det(XI-J_n)\), there are constants \(c,C>0\), depending only on the fixed distribution, such that for every \(n\ge1\),
\[
 \mathbb P(P_n\text{ reducible in }\mathbb Q[X])\le Ce^{-cn}.
 \tag{A}
\]
The implication from the stated zero-free input is proved below; no Dedekind Riemann-hypothesis assumption is used.

**Theorem D.** Fix \(a\in\mathbb Z\). Let \(W_1,W_2,\ldots\) be iid nonzero integers. Suppose that \(|W_1|\) is nonconstant and satisfies the logarithmic-tail bound (T), with \(V_1\) replaced by \(W_1\). This includes every bounded nondegenerate law of the positive absolute values. Let \(J_n\) be the symmetric tridiagonal matrix with constant diagonal \(a\) and adjacent off-diagonal entries \(W_1,\ldots,W_{n-1}\). Put
\[
 Q_n(Y)=\det((a+Y)I-J_n),\qquad
 F_n(Y)=Y^{-\epsilon_n}Q_n(Y),\quad \epsilon_n=n\bmod2\in\{0,1\}.
\]
Then \(F_n\) is an even monic squarefree integral polynomial of degree \(2\lfloor n/2\rfloor\) with nonzero constant term. For every \(n\ge2\),
\[
 \mathbb P(F_n\text{ reducible in }\mathbb Q[Y])\le Ce^{-cn},
 \tag{D}
\]
where \(c,C>0\) depend only on the law of \(|W_1|\), not on \(a\). In dimension one, \(P_1(X)=X-a\) exactly and \(F_1=1\). Thus the complete factorization, with probability at least \(1-Ce^{-cn}\), is one irreducible factor in even dimension and \((X-a)\) times one irreducible factor in odd dimension \(n\ge3\); the dimension-one polynomial is just its displayed linear factor. No RH assumption remains.

These probability estimates can be vacuous in finitely many small dimensions. In particular \(P_2=(X-a-|W_1|)(X-a+|W_1|)\) in the Dyson model always splits; enlarging \(C\) covers this case. We do not assert a positive probability of irreducibility there. As in the original probabilistic rows, these theorems concern the full laws and all dimensions, not an exact classification of exceptional realized matrices. They make no assertion of a complete exact Galois group.

## Primary inputs and their exact locations

**Zero-free input (external preprint).** Cureton–Thorner, *A quasi-Riemann hypothesis for Dedekind zeta functions*, Hexagon 2610.00200v2, Theorem 1.1: for every number field \(K\), \(\zeta_K(s)\) has no zero in \(\Re s>31/32\). The pole at one is excluded from any finite-value assertion.

https://hexagonmath.org/2610.00200v2

**Uniform prime-ideal average.** Hu–Tang, *Unconditional irreducibility of characteristic polynomials of symmetric Rademacher matrices*, Hexagon 2611.00927v1, Lemma 3.2. Let \(d=[K:\mathbb Q]\), \(D_K=|\operatorname{disc}K|\), and let \(\pi_{K,1}(p)\) count prime ideals of norm \(p\). If \(\zeta_K\) has no zero in \(\Re s>1-\delta\), \(0<\delta\le1/2\), then
\[
 \frac1x\sum_p\pi_{K,1}(p)\log p\,w(p/x)
 =1+O_\delta\bigl((\log D_K+d)x^{-\delta/2}
                  +d x^{-1/2}\log x\bigr),\quad x\ge4,
 \tag{P}
\]
uniformly in the number field. Here
\[
 w(u)=48(u-\tfrac12)(1-u)\mathbf1_{[1/2,1]}(u),
 \quad 0\le w\le3,\quad\int w=1.
\]
We use the general lemma, not their particular Rademacher-matrix theorem. The preceding zero-free theorem permits \(\delta=1/32\), giving the power saving \(x^{-1/64}\).

https://hexagonmath.org/2611.00927v1

**Finite-field mixing.** Bary-Soroker–Garzoni–Sodin, *Irreducibility of the characteristic polynomials of random tridiagonal matrices*, J. Number Theory **280** (2026), 973–998, DOI 10.1016/j.jnt.2025.09.008, latest author version arXiv:2502.17218v3. Anderson uses equation (22), §5, with \(k=1\). Dyson uses the analogous statement explicitly established just after Claim 7.3 in §7; the normalized transfer matrices are (28), and the root-count consequences are (32)–(33). These parts of the argument are unconditional. Equation (15), where Dedekind RH enters the original paper, is replaced here by (P).

https://arxiv.org/html/2502.17218v3

Precisely, there exist constants \(A,b,p_0>0\) and a set \(\mathcal G\) of primes with
\[
 \#\{p\in[y/2,y]:p\notin\mathcal G\}\le A\sqrt y
 \quad(y\ge p_0),                                      \tag{M1}
\]
such that for every \(p\in\mathcal G\), \(p\ge p_0\), \(n\ge A\log p\),
\[
 \left|\mathbb P(P_n(\lambda)=0\bmod p)-\frac1{p+1}\right|
 \le Ae^{-bn}                                           \tag{M2A}
\]
uniformly in \(\lambda\in\mathbb F_p\) for Anderson. For a bounded Dyson absolute-value law the corresponding estimate is
\[
 \left|\mathbb P(Q_n(\lambda)=0\bmod p)-\frac1{p+1}\right|
 \le Ae^{-bn}                                           \tag{M2D}
\]
uniformly in \(\lambda\in\mathbb F_p^\times\). The constants absorb the latter product's one deterministic starting factor and \(n-1\) random factors. The unbounded Dyson argument below applies this same mixing estimate to prime-dependent replacement laws, all of whose values are invertible modulo the selected prime.

For verification of this precise formulation, the sparse exceptional set comes from Breuillard–Gamburd, *Strong uniform expansion in \(\mathrm{SL}(2,p)\)*, Theorem 1.1 and Corollary 1.1:

https://arxiv.org/abs/0911.3022

https://www.imo.universite-paris-saclay.fr/~emmanuel.breuillard/stronguniformexpansionfinal.pdf

Choose two support atoms, each of probability at least \(\alpha>0\). The two transfer matrices generate sets \(S\) satisfying \(\langle S^{-2}S^2\rangle=\mathrm{PSL}_2(p)\) in Anderson (BSGS Lemma 3.1), or \(\langle S^{-3}S^3\rangle=\mathrm{PSL}_2(p)\) in Dyson for \(\lambda\ne0\) (BSGS Claim 7.2). All denominators in Dyson are invertible when \(p\) exceeds the bounded support. Let \(r=2\) or \(3\), and let \(T\) be the probability-convolution operator. The positive symmetric operator \((T^r)^*T^r\) gives at least \(\alpha^{2r}\) mass to each word in the corresponding bounded generating set. Dirichlet-form comparison with uniform expansion gives \(\|T^r\|_{\ell^2_0}\le\sqrt{1-\eta}\), where \(\eta>0\) is independent of \(p,\lambda\). Consequently the total variation distance after \(n\) steps is at most \(Cp^{3/2}e^{-b_0n}\); increasing \(A\) absorbs the polynomial factor when \(n\ge A\log p\). A uniform matrix in \(\mathrm{PSL}_2(p)\) has upper-left entry zero with probability \(1/(p+1)\): the corresponding counts in \(\mathrm{SL}_2(p)\) are \(p(p-1)\) and \(p(p^2-1)\). This proves (M2A)–(M2D) directly from the cited algebraic-generation and expansion results. Neither a joint-prime estimate nor higher-moment expansion is needed.

### Direct check of the two algebraic generation statements

The needed special cases can also be checked directly from the maximal-subgroup classification of \(\mathrm{PSL}_2(\mathbb F_p)\), for primes \(p\ge7\). In the Anderson case, the product of the two transfer matrices, one inverted, is a nontrivial unipotent of order \(p\) fixing only infinity. Its conjugate by the first transfer matrix fixes a finite point. Both belong to \(S^2S^{-2}\). The subgroups normalizing a split or nonsplit torus, and the exceptional groups \(A_4,S_4,A_5\), cannot contain an element of order \(p\). A proper point stabilizer cannot contain the two unipotents with different fixed points. This proves generation.

For Dyson write the projective transfer map as
\[
 f_w(z)=\lambda-w^2/z,
\]
and choose distinct positive atoms \(u,v\). The element
\[
 a=f_u f_v^{-1}:z\longmapsto (u^2/v^2)z+(1-u^2/v^2)\lambda
\]
fixes exactly \(\{\lambda,\infty\}\). Outside the finitely many primes dividing
\(uv\prod_{j=1}^{5}(u^{2j}-v^{2j})\), its order exceeds five. Put \(t=f_u\). All three elements \(a,tat^{-1},t^2at^{-2}\) belong to \(S^3S^{-3}\), by inserting cancelling positive-negative words where necessary. Their respective fixed-point sets are
\[
 \{\infty,\lambda\},\qquad
 \{\lambda,t\lambda\},\qquad
 \{t\lambda,t^2\lambda\}.
\]
Because \(\lambda\ne0\), the point \(t\lambda\) is finite and differs from \(\lambda\), and \(t^2\lambda\ne\lambda\), even when \(t\lambda=0\). Thus there is no common fixed point. Any two-point set invariant under \(a\) must be \(\{\lambda,\infty\}\), since all its other orbits have size greater than five. The conjugate \(tat^{-1}\) fixes \(\lambda\) and fails to fix infinity, so this pair is not invariant under the generated group either. The nonsplit-torus normalizer cannot contain \(a\): its order divides \(p+1\), whereas the order of \(a\) divides \(p-1\) and exceeds two. The exceptional groups have no element of order greater than five. The maximal-subgroup classification therefore forces the full \(\mathrm{PSL}_2(p)\). There are no proper subfield subgroups because \(p\) is prime.

Finally, if \(X=S^r\) and \(x_0\in X\), then
\(x_0^{-1}\langle XX^{-1}\rangle x_0\subseteq\langle X^{-1}X\rangle\).
Consequently generation by \(S^rS^{-r}\) implies generation by \(S^{-r}S^r\), as required for the positive convolution operator above.

## Deterministic spectrum and discriminant bounds

Every real symmetric tridiagonal matrix with nonzero adjacent off-diagonal entries has simple spectrum. Indeed, an eigenvector is uniquely determined by its first coordinate, through the row equations. A zero first coordinate forces the entire vector to vanish. Every eigenspace has dimension at most one, and the spectral theorem identifies this with algebraic multiplicity. This proves squarefreeness for every realized characteristic polynomial, without a probabilistic proper-power argument.

If \(|V_i|\le M\), all Anderson roots belong to \([-R,R]\), with \(R=M+2\). If \(|W_i|\le L\), all centered Dyson roots belong to \([-R,R]\), with \(R=2L\). These are the maximum absolute row-sum bounds. Fix the relevant \(R\ge2\).

The centered Dyson recurrence is
\[
 Q_0=1,\quad Q_1=Y,\quad Q_n=YQ_{n-1}-W_{n-1}^2Q_{n-2}. \tag{1}
\]
It proves parity \(Q_n(-Y)=(-1)^nQ_n(Y)\), and
\[
 Q_{2m}(0)=(-1)^m\prod_{j=1}^mW_{2j-1}^2\ne0.          \tag{2}
\]
For odd dimension, zero is a root by parity and is simple by the preceding spectrum argument. This proves all deterministic assertions about \(F_n\).

For either model let \(F=P_n\) or \(F=F_n\), as appropriate, of positive degree \(d\le n\). Factor it into distinct monic irreducible integral polynomials \(F=\prod_{i=1}^r f_i\). Let \(d_i=\deg f_i\), choose a root \(\theta_i\), and put \(K_i=\mathbb Q(\theta_i)\), \(D_i=|\operatorname{disc}K_i|\). The discriminant-index identity and bounds on differences of roots give
\[
 \sum_i d_i=d\le n,\qquad
 \sum_i\log D_i\le\sum_i d_i(d_i-1)\log(2R)
                \le B_n,
 \quad B_n=n(n-1)\log(2R).                             \tag{3}
\]
Take \(\Delta_n\) to be the discriminant of the **full** characteristic polynomial: \(P_n\) in Anderson and \(Q_n\) in Dyson. Simple spectrum shows \(\Delta_n\ne0\), and
\[
 \log|\Delta_n|\le B_n.                                \tag{4}
\]
When Dyson dimension is odd,
\[
 \operatorname{disc}(YF_n)=\operatorname{disc}(F_n)F_n(0)^2.\tag{5}
\]
Thus the full discriminant automatically includes primes at which the residual acquires a zero root. Omitting this factor would leave a gap: those primes need not be bounded independently of \(n\).

## Arithmetic meaning of the average

Define
\[
 N_n(p)=
 \begin{cases}
 \#\{\lambda\in\mathbb F_p:P_n(\lambda)=0\},&\text{Anderson},\\
 \#\{\lambda\in\mathbb F_p^\times:Q_n(\lambda)=0\},&\text{Dyson}.
 \end{cases}
 \qquad
 Z_n(x)=\frac1x\sum_pN_n(p)\log p\,w(p/x).               \tag{6}
\]
At every prime \(0\le N_n(p)\le n\). If \(p\nmid\Delta_n\), the reductions of the \(f_i\) are squarefree and pairwise coprime, and their indices are prime to \(p\). Dedekind factorization identifies their linear factors with the prime ideals of norm \(p\). In the odd Dyson case (5) also guarantees \(F_n(0)\not\equiv0\pmod p\). In the even Dyson case, \(Q_n\) is even, so a zero at zero modulo \(p\) would have multiplicity at least two, contradicting \(p\nmid\Delta_n\). Thus zero contributes no root of the residual at any prime under consideration. Therefore
\[
 N_n(p)=\sum_i\pi_{K_i,1}(p)\quad(p\nmid\Delta_n).       \tag{7}
\]
Both quantities lie between zero and \(n\) at the remaining primes. Replacing the left side with the right side in (6) therefore incurs error at most
\[
 \frac{3n}{x}\sum_{p\mid\Delta_n}\log p
 \le\frac{3nB_n}{x}.                                   \tag{8}
\]
Apply (P) with \(\delta=1/32\) to every \(K_i\), and use (3). The main terms add to \(r=r(F)\), its rational factor count. Uniformly over all matrix realizations,
\[
 |Z_n(x)-r(F)|\le C\left((B_n+n)x^{-1/64}
             +n x^{-1/2}\log x+\frac{nB_n}{x}\right).   \tag{9}
\]
Only the root fields are used; replacing them by a splitting field would lose the useful polynomial discriminant bound.

## First moment at an exponential prime scale

Sum (M2A) over \(p\) points, or (M2D) over \(p-1\) nonzero points. For good primes with \(n\ge A\log p\), respectively,
\[
 \mathbb EN_n(p)=\frac p{p+1}+O(pe^{-bn}),\qquad
 \mathbb EN_n(p)=\frac{p-1}{p+1}+O(pe^{-bn}).             \tag{10}
\]
In both cases \(|\mathbb EN_n(p)-1|\le C(p^{-1}+pe^{-bn})\).

Fix \(0<\epsilon<\min\{1/(2A),b/2\}\) and put \(x=e^{\epsilon n}\). For sufficiently large \(n\), all primes in the support of \(w(p/x)\), namely \([x/2,x]\), exceed \(p_0\) and satisfy the mixing condition. From (P) applied to \(K=\mathbb Q\),
\[
 S(x):=\frac1x\sum_p\log p\,w(p/x)
       =1+O(x^{-1/64}+x^{-1/2}\log x).                  \tag{11}
\]
The good-prime error from replacing \(\mathbb EN_n(p)\) by one is at most
\[
 C(x^{-1}+xe^{-bn})S(x).
\]
For the exceptional primes use (M1), \(N_n(p)\le n\), and \(w\le3\); their error is at most
\[
 \frac{3(n+1)\log x}{x}A\sqrt x
     \le Cn x^{-1/2}\log x.                             \tag{12}
\]
The logarithm in this exceptional-prime estimate is retained. Combining the preceding estimates gives
\[
 \mathbb EZ_n(x)\le1+C\bigl(x^{-1/64}+xe^{-bn}
                                      +n x^{-1/2}\log x\bigr).
\]
Now take expectations in (9). Since \(B_n=O_R(n^2)\),
\[
 \mathbb Er(F)-1\le C_R\bigl(n^2x^{-1/64}+xe^{-bn}
                          +n x^{-1/2}\log x+n^3/x\bigr)
                   \le C'e^{-cn}.                     \tag{13}
\]
For example, any sufficiently small \(c<\min\{\epsilon/128,(b-\epsilon)/2\}\) works after increasing the prefactor to absorb powers of \(n\).

The positive-degree polynomial \(F\) is squarefree, so
\[
 \mathbf1_{\{F\text{ reducible}\}}\le r(F)-1.
\]
Taking expectations proves (D) and the bounded-law case of (A) for sufficiently large \(n\). A fixed enlargement of \(C\) covers every remaining positive-degree dimension. Anderson dimension one is irreducible; Dyson dimension one has the exact factorization already stated.

## Anderson with the full logarithmic-tail hypothesis

The mixing estimate (M2A) remains valid for every fixed nonconstant integer-valued law, without any support bound. Indeed, choose two fixed distinct atoms of positive probability. The algebraic generation argument excludes only finitely many primes depending on those atoms. Every other integer support value also defines a matrix in \(\mathrm{SL}_2(\mathbb F_p)\). The Dirichlet-form comparison above uses only the two fixed atom probabilities and is unaffected by the other support values. Thus (M1), (M2A), (10), and the upper bound for \(\mathbb EZ_n(x)\) remain valid without modification. This is also precisely the scope of the mixing argument in BSGS.

Continue to use \(x=e^{\epsilon n}\) with the fixed admissible \(\epsilon\) chosen above. Put \(\kappa=\epsilon/128\), and define the height event
\[
 \mathcal H_n=\left\{\max_{1\le j\le n}|V_j|
                     \le \exp(\exp(\kappa n))\right\}.
\]
The hypothesis (T) and a union bound give
\[
 \mathbb P(\mathcal H_n^c)\le C B_0n e^{-\beta\kappa n}.
 \tag{14}
\]
The harmless constant covers integer rounding and the finite initial range. On \(\mathcal H_n\) every root has absolute value at most
\[
 R_n=2+\exp(\exp(\kappa n)),\qquad
 \log(2R_n)=O(e^{\kappa n}).
\]
The uniform estimate (9) is valid on this event with
\(B_n=n(n-1)\log(2R_n)=O(n^2e^{\kappa n})\). Its error is at most
\[
 C\left(n^2e^{\kappa n}e^{-\epsilon n/64}
      +n^2e^{-\epsilon n/2}
      +n^3e^{\kappa n}e^{-\epsilon n}\right)
 =O(e^{-c_1n}),                                       \tag{15}
\]
for some \(c_1>0\); the first exponent is exactly
\(\kappa-\epsilon/64=-\epsilon/128\).

Since \(r(P_n)\le n\) and \(Z_n(x)\ge0\), taking expectations only on the height event avoids any conditional change of the independent coefficient laws:
\[
 \begin{aligned}
 \mathbb E r(P_n)
 &\le \mathbb E\bigl[Z_n(x)\mathbf1_{\mathcal H_n}\bigr]
       +O(e^{-c_1n})+n\mathbb P(\mathcal H_n^c)\\
 &\le \mathbb E Z_n(x)+O(e^{-c_1n})
       +CB_0 n^2e^{-\beta\kappa n}
  =1+O(e^{-c_2n}) .
 \end{aligned}                                        \tag{16}
\]
Simple spectrum still holds for each realization. The inequality
\(\mathbf1_{\{P_n\text{ reducible}\}}\le r(P_n)-1\)
therefore completes (A) for the entire logarithmic-tail class, with a final enlargement of the prefactor for small dimensions.

## Dyson with the full logarithmic-tail hypothesis

Put \(U_j=|W_j|\). The characteristic polynomial depends only on the squares \(W_j^2=U_j^2\), so this replacement leaves it unchanged. Choose two distinct positive support atoms \(u,v\), each of probability at least \(\alpha>0\), and increase \(p_0\) so that these atoms satisfy the algebraic generation conditions at every \(p\ge p_0\). For such a prime define
\[
 U_j^{(p)}=\begin{cases}u,&p\mid U_j,\\ U_j,&p\nmid U_j.\end{cases}
 \tag{17}
\]
For each fixed prime, these are iid integer variables, all prime to \(p\). Their distribution retains mass at least \(\alpha\) at each of the two atoms \(u,v\). It may depend on \(p\), but the proof using \((T^3)^*T^3\) and Dirichlet forms gives exactly the same uniform spectral gap. Indeed, the comparison uses only \(u,v,\alpha\), the prime-independent generating-set size, and the universal good-prime set from uniform expansion. Every remaining support value is invertible modulo \(p\). Thus (M2D) applies uniformly to the modified polynomial \(Q_n^{(p)}\).

Write \(N_n^{(p)}\) for the number of nonzero roots of \(Q_n^{(p)}\) modulo \(p\), and let \(N_n(p)\) be the original nonzero-root count. If no one of the \(n-1\) variables is changed, the two polynomials coincide. Both counts lie in \([0,n]\). With \(a_p=\mathbb P(p\mid U_1)\), the coupling therefore gives
\[
 \bigl|\mathbb EN_n(p)-\mathbb EN_n^{(p)}\bigr|
 \le n(n-1)a_p.                                       \tag{18}
\]
No joint-prime independence is involved: each expectation can be estimated separately and then summed.

Let \(W_x(p)=x^{-1}\log p\,w(p/x)\), so \(S(x)=\sum_pW_x(p)\). For every \(H\ge1\), nonnegativity and the elementary inequality
\(\sum_{p\mid m}\log p\le\log m\), \(m\in\mathbb Z_{>0}\), imply
\[
 \begin{aligned}
 \sum_pW_x(p)a_p
 &=\mathbb E\sum_{p\mid U_1}W_x(p)\\
 &\le\frac{3\log H}{x}+S(x)\mathbb P(U_1>H).
 \end{aligned}                                        \tag{19}
\]
This inequality is uniform even when individual primes have comparatively large divisibility probabilities.

Choose \(x=e^{\epsilon n}\), \(\kappa=\epsilon/128\), and \(H=e^{e^{\kappa n}}\), with \(\epsilon\) small enough for the uniform mixing estimates of the modified laws. The logarithmic tail gives
\[
 \sum_pW_x(p)a_p
 \le 3e^{-(\epsilon-\kappa)n}+CB_0e^{-\beta\kappa n}.
 \tag{20}
\]
The same good-prime and exceptional-prime calculations used in (10)–(12) give
\[
 \sum_pW_x(p)\mathbb EN_n^{(p)}
 \le1+C\bigl(x^{-1/64}+xe^{-bn}+n x^{-1/2}\log x\bigr).
\]
Combine this with (18) and (20). The original smoothed count consequently satisfies
\[
 \mathbb EZ_n(x)\le1+O(e^{-c_3n})                       \tag{21}
\]
for some \(c_3>0\). The factor \(n(n-1)\) in the coupling is absorbed into the exponential bound.

For the original matrix, define \(\mathcal H_n=\{\max_{j<n}U_j\le H\}\). Its complement has probability at most \(CB_0n e^{-\beta\kappa n}\). On this event all centered roots have absolute value at most \(R_n=2H\), so
\(B_n=n(n-1)\log(2R_n)=O(n^2e^{\kappa n})\). Estimate (9), using the full discriminant as established above for both parities, has exponentially small error on \(\mathcal H_n\). It follows that
\[
 \begin{aligned}
 \mathbb E r(F_n)
 &\le\mathbb E\bigl[Z_n(x)\mathbf1_{\mathcal H_n}\bigr]
       +O(e^{-c_4n})+n\mathbb P(\mathcal H_n^c)\\
 &\le1+O(e^{-c_5n}).
 \end{aligned}                                        \tag{22}
\]
Here \(Z_n(x)\ge0\), so no conditioning of a finite-field coefficient law was required. For \(n\ge2\), the residual \(F_n\) is nonconstant and deterministically squarefree. The usual inequality
\(\mathbf1_{\{F_n\text{ reducible}\}}\le r(F_n)-1\)
proves (D) for the entire logarithmic-tail class. The already stated exact treatment of dimensions one and two is unchanged.

## Audit conclusions

* The distributions include the entire original bounded laws, including arbitrary hopping signs; both the Anderson and Dyson theorems additionally cover the full logarithmic-tail classes of the cited paper.
* All dimensions are covered, with the unit residual in Dyson dimension one explicit.
* The probability bound retains the original exponential scale.
* The field degree and discriminant dependence is uniform and explicitly summed.
* Exponentially large primes satisfy the finite-field mixing range and make the fixed zero-free-strip power saving exponentially small in dimension.
* In the unbounded Anderson case, the height cutoff is double exponential, its exceptional probability is exponentially small under the logarithmic tail, and the same first-moment estimate is used without conditioning the finite-field law.
* In the unbounded Dyson case, prime-dependent replacement laws preserve two fixed atoms and give a uniform spectral gap; the average coupling cost is bounded by the divisor-logarithm inequality (19), without any independence assumption across primes.
* Repeated factors are excluded deterministically by the Jacobi spectrum argument.
* The full Dyson discriminant controls primes where zero reappears in the residual reduction.
* The finite-field input is unconditional. The old RH-dependent prime-average step is fully replaced by the stated 2026 zero-free input and the uniform smoothed estimate. The unconditional conclusions retain the external-input review boundary.
* The new result completes the factorization column in the sense already used by the original random-family rows; the exact Galois columns remain partial.
