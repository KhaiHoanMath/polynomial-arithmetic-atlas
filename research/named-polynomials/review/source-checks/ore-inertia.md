# Linearized pencils with nonzero coefficient of the first Frobenius power

Let $Q=p^f$, let $k$ be an algebraically closed field of characteristic $p$, and fix $h\ge2$. For $a_1,\ldots,a_h\in k$ with $a_h=1$ and $a_1\ne0$, put
$$
 D_t(X)=\sum_{i=1}^{h}a_iX^{Q^i}-tX.
$$
The Galois group over $k(t)$ is $\mathrm{GL}_h(Q)$ on the roots. In particular $D_t(X)/X$ is irreducible in every rank. If the coefficients belong to $\mathbb F_Q$, the group over $\mathbb F_Q(t)$ is the same. A fixed additional linear coefficient is absorbed by translating $t$.

The trinomial with just $X^{Q^h},X^Q,tX$ occurs in Abhyankar’s work. Gow–McGuire describe this antecedent in their introduction. Müller’s odd-prime-rank theorem covers other supports as well. The argument below treats arbitrary rank under the condition $a_1\ne0$. [Gow–McGuire, introduction, p. 3 and reference 1](https://arxiv.org/pdf/2207.14113) · [Müller, Theorem 1 and Proposition 2](https://doi.org/10.1016/j.jnt.2024.01.016).

**The local splitting field at zero.** The roots form an $h$-dimensional $\mathbb F_Q$-space $V$ because $D_t$ is additive, $\mathbb F_Q$-linear and separable. Embed $k((t))$ into $K=k((\delta))$ by $t=\sum_{i=1}^h a_i\delta^{Q^i-1}$. Then $\delta$ is a root and the resulting tame extension has degree $Q-1$, since the initial term is $a_1\delta^{Q-1}$.

Put $U(X)=X^Q-\delta^{Q-1}X$. There is a factorization $D_t=E\circ U$, with $E(Y)=\sum_{j=0}^{h-1}e_jY^{Q^j}$. Starting with $e_{h-1}=1$, set
$$
 e_{i-1}=a_i+e_i\delta^{(Q-1)Q^i}\qquad (1\le i<h).
$$
This matches every coefficient except possibly the linear one. Evaluating at the common nonzero root $\delta$ matches that coefficient too. In particular $E(Y)\equiv\sum_{i=1}^h a_iY^{Q^{i-1}}\pmod{\delta^Q}$. Its reduction is separable, with derivative $a_1$. Hensel’s lemma lifts every residue root $b^Q$ uniquely to a root $y=b^Q+O(\delta^Q)$ in $k[[\delta]]$. The corresponding $b$’s form an $(h-1)$-dimensional $\mathbb F_Q$-space.

For such a $y$, write $X=b+\delta z$ in $U(X)=y$. This gives $z^Q-z=b/\delta+c$, where $c\in k[[\delta]]$. An integral translation removes $c$, because the residue field is algebraically closed and $Z^Q-Z-c$ has derivative $-1$. Choose a basis $b_1,\ldots,b_{h-1}$ and use the adjusted equations $z_i^Q-z_i=b_i/\delta$. Their splitting field over $K$ is the local splitting field of $D_t$. Indeed the lifted $y_i$ form a basis of the roots of $E$, and one inverse image of each $y_i$, together with $\mathbb F_Q\delta=\ker U$, gives all of $V$.

The local group acts by translations $z_i\mapsto z_i+c_i$, $c_i\in\mathbb F_Q$. Suppose its subgroup of $\mathbb F_Q^{h-1}$ were proper. Some nonzero $\mathbb F_p$-linear functional $(c_i)\mapsto\operatorname{Tr}_{\mathbb F_Q/\mathbb F_p}(\sum_i\alpha_i c_i)$ would vanish on it. Then
$$
 w=\sum_{i=1}^{h-1}\sum_{j=0}^{f-1}(\alpha_i z_i)^{p^j}
 \quad\text{would belong to }K,\qquad
 w^p-w=\frac{\sum_i\alpha_i b_i}{\delta}.
$$
The numerator is nonzero by independence over $\mathbb F_Q$. A pole of $w^p-w$ in $K$ has order divisible by $p$, which rules out this simple pole. Thus the translations are independent. On $V$ this local group consists of all maps obtained by adding an arbitrary linear map $V/\ell\to\ell$ to the identity, where $\ell=\mathbb F_Q\delta$. It embeds into the geometric Galois group by completion. [Artin–Schreier extensions, Stacks Project, §9.25](https://stacks.math.columbia.edu/tag/09I7).

**Inertia at infinity.** The nonzero roots give the polynomial map $X\mapsto\sum_i a_iX^{Q^i-1}$ of degree $Q^h-1$. Its unique pole is totally and tamely ramified. An inertia generator there is a single cycle on $V\setminus\{0\}$. In particular it moves $\ell$ through every $\mathbb F_Q$-line. Conjugating the local translations therefore supplies every elementary matrix $I+cE_{ij}$, $i\ne j$, in any fixed basis. These generate $\mathrm{SL}_h(Q)$. The same cycle has no nontrivial proper invariant subspace, so it is multiplication by a primitive element of $\mathbb F_{Q^h}$ after a change of basis. Its determinant is the norm of that element and generates $\mathbb F_Q^\times$. The group consequently equals $\mathrm{GL}_h(Q)$, also when $Q=2$. When the coefficients are in $\mathbb F_Q$, arithmetic Galois acts $\mathbb F_Q$-linearly and already contains this geometric group.
