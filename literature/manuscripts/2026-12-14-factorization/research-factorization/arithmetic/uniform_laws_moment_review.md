# Uniform varying laws and a finite-positive-moment extension

**Independent review, 14 December 2026. Verdict: both strengthenings are valid.**

This note strengthens the elementary concentration step and verifies its
use with Breuillard–Varju, Theorem 5, and the fixed Dedekind zero-free
half-plane. It supplements `kac_littlewood_complete_probability_proof.md`.

## 1. Uniform statement for laws that vary with the degree

Fix `B>0` and `0<eta<1`. For each `n`, let `mu_n` be any integer-valued
probability law satisfying
\[
\operatorname{supp}\mu_n\subseteq[-n^B,n^B],
\qquad \max_a\mu_n(a)\le1-\eta.
\tag{U1}
\]
Let `A_1,...,A_(n-1)` be independent with common law `mu_n`. Let `A_0`
be independent of them, nonzero almost surely, with any law supported
in the same interval. Put
\[
P_n(X)=X^n+\sum_{j=0}^{n-1}A_jX^j.
\]
No relation between the laws at different degrees is assumed.

For each fixed integer `R>=1`, define `U_R` to be the roots of unity of
rational degree less than `R`. Then, uniformly over all these laws,
\[
0\le\Pr(P_n\text{ reducible over }\mathbb Q)
-\Pr(\exists\zeta\in U_R:P_n(\zeta)=0)
\ll_{\eta,B,R}n^{-R/2}
\tag{U2}
\]
for `n>=max(R,2)`, after enlarging the constant to cover the finite initial
range. In particular
\[
\Pr(P_n\text{ irreducible})=1-O_{\eta,B}(n^{-1/2}),
\]
and
\[
\Pr(P_n\text{ reducible})
=\Pr(P_n(1)P_n(-1)=0)+O_{\eta,B}(n^{-1}).
\]

## 2. A uniform concentration lemma from quantiles and Sperner

**Lemma.** For any integer law `mu` with `max_a mu(a)<=1-eta`, and any
independent `Z_1,...,Z_r` with that common law,
\[
\sup_z\Pr(Z_1+\cdots+Z_r=z)
\le\frac{C_\eta}{\sqrt{r+1}}.
\tag{AC}
\]
No moment or support-size hypothesis is needed for this lemma.

Let `Q:(0,1)->Z` be a nondecreasing quantile function for `mu`. Sample
`U` uniformly on `(0,1/2)` and an independent fair bit `E`. The variable
\[
Z=Q(U+E/2)
\]
has law `mu`. Conditional on `U`, it is a fair choice between
`Q(U)` and `Q(U+1/2)`.

Call this pair active if its two values differ. If an atom has mass
`p>1/2`, the set of `u` for which both `u` and `u+1/2` lie in its quantile
interval has length `p-1/2`; there can be only one such atom. If no atom
has mass greater than one half, every pair is active outside a null set.
Thus the active probability is exactly
\[
\theta=\min\{1,2(1-\max_a\mu(a))\}
\ge\min\{1,2\eta\}=:\theta_0>0.
\tag{Pair}
\]

Use independent copies of this construction for all `r` variables.
Condition on all quantile pairs. If `K` of the pairs are active, the sum
has the form
\[
c+\sum_{j=1}^K w_j E_j,
\qquad w_j\in\mathbb Z_{>0},
\]
with independent fair bits `E_j`. The subsets producing any prescribed
sum form an antichain: strict inclusion strictly increases the sum of
the positive weights. Sperner's theorem therefore bounds its probability
by
\[
2^{-K}\binom K{\lfloor K/2\rfloor}
\le C(K+1)^{-1/2}.
\]
Unconditionally, `K` is binomial with parameters `r,theta`. On
`K>=theta_0 r/2`, the last bound is `O_eta((r+1)^(-1/2))`; the
complement has probability at most `exp(-c_eta r)` by the binomial
Chernoff bound. This proves (AC). Adding independent endpoint variables
or deterministic shifts cannot increase the maximum atom.

The argument is uniform in `mu`; it does not select two atoms whose
masses might tend to zero. This is the essential improvement over a
fixed-two-atom mixture proof.

## 3. Uniform analytic and cyclotomic inputs

Choose
\[
\tau=\min\{\eta/2,1/(2B)\}>0.
\]
Then
\[
\sum_a\mu_n(a)^2\le\max_a\mu_n(a)
\le1-\eta<1-\tau,
\qquad n^B\le n^{1/\tau}.
\]
Theorem 5 of Breuillard–Varju has constants depending on `tau,alpha,beta`,
not separately on the coefficient law. Apply it with `alpha=5,beta=4`.
The fixed half-plane `Re(s)>31/32` contains its required zero-free disk
for all sufficiently large `n`, uniformly over all possible root fields.
Consequently the exceptional probability for a single multiplicity-one
noncyclotomic irreducible core is
\[
O_{\eta,B}(\exp(-c_{\eta,B}(\log n)^2)).
\tag{Core}
\]

The cyclotomic-tail proof in the companion note is uniform after replacing
its concentration constant by `C_eta` from (AC). Specifically, for
`m<=n/4`, residue-class sums and the uniqueness of a remainder give
\[
\Pr(\Phi_m\mid P_n)
\le\bigl(C_\eta\sqrt{m/n}\bigr)^{\varphi(m)}.
\]
For every `r=phi(m)<=n`, conditioning on the high coefficients instead
gives
\[
\Pr(\Phi_m\mid P_n)\le(1-\eta)^{r-1}.
\]
Both estimates are independent of the endpoint law. The elementary
bound `m<=2 phi(m)^2` and the three-range summation therefore yield
\[
\Pr(\exists m:\varphi(m)\ge R,\ \Phi_m\mid P_n)
\ll_{\eta,R}n^{-R/2}.
\tag{UTail}
\]
Combining (Core) and (UTail) proves (U2), exactly as in the fixed-law
case. A fixed positive `eta` is necessary for this deduction: no uniform
assertion is made when the coefficient law approaches a point mass.

## 4. Fixed laws with some finite positive moment

Let `mu` now be any fixed nondegenerate integer probability law such that
\[
M_s=\mathbb E_\mu|A|^s<\infty
\]
for at least one `s>0`. Its support may be infinite, and its variance or
even its first absolute moment need not exist. Use the monic iid model,
conditioned on `A_0!=0`, and put `q_0=1-mu(0)>0`.

For every fixed `R`, choose `B>0` with
\[
Bs>R/2+2,
\tag{Bchoice}
\]
and truncate at `H=n^B`. For the interior coefficients use
\[
\mu_n=\mathcal L(A\mid |A|\le H).
\]
For the constant coefficient use the independently conditioned law
\[
\nu_n=\mathcal L(A\mid0<|A|\le H).
\]
These laws are well defined for all sufficiently large `n`.

Let `p_*=max_a mu(a)<1` and `delta_n=Pr(|A|>n^B)`. Since `delta_n->0`,
\[
\max_a\mu_n(a)\le\frac{p_*}{1-\delta_n}
\le\frac{1+p_*}{2}=1-\eta
\]
for all sufficiently large `n`, with fixed `eta=(1-p_*)/2>0`.
The bounded model therefore satisfies (U2).

The original and truncated product laws can be coupled so that their
polynomials differ with probability at most
\[
\left(n-1+q_0^{-1}\right)\delta_n
\le\left(n-1+q_0^{-1}\right)M_s n^{-Bs}
=O_\mu(n^{1-Bs}).
\tag{TV}
\]
The factor `q_0^-1` accounts exactly for truncating the constant term
after the original nonzero conditioning. Interior coefficients are not
affected by that conditioning. Equivalently, truncate all coefficients
and then condition the endpoint; the same conditional law results.

For any event, its probabilities under the two models differ by at most
(TV). Apply this once to reducibility and once to the low-degree
cyclotomic event. By (Bchoice), both changes are smaller than the desired
`n^-R/2` error. Thus, for the original unbounded law,
\[
0\le\Pr_\mu(P_n\text{ reducible})
-\Pr_\mu(\exists\zeta\in U_R:P_n(\zeta)=0)
\ll_{\mu,s,R} n^{-R/2}.
\tag{Moment}
\]
As before, the nonnegativity follows from the fact that all factors in
the low-degree event are proper when `n>=R`.

This proves the all-orders formula, the `O(n^-1/2)` irreducibility rate,
and the `O(n^-1)` error after the two rational roots for every fixed
nondegenerate integer law with some finite positive moment. The cutoff
exponent `B` is allowed to depend on the requested accuracy `R`; no
single cutoff is being required to give every error order simultaneously.

No conclusion for arbitrary tails is asserted. Without a positive moment
or a suitable substitute controlling `n Pr(|A|>n^B)`, the truncation
estimate used here need not decay.

## 5. Sources and scope of the review

The analytic source and the precise Breuillard–Varju theorem are cited
in the companion note. The quantile-pair identity, antichain argument,
uniformity of the cyclotomic estimates, conditioning, and total-variation
bound were independently checked here. No extra exact computation is
needed: the arguments are uniform and elementary after the stated
analytic input.
