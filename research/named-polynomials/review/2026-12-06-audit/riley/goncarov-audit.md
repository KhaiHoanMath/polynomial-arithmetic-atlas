# Generic Gončarov polynomials: independent audit

**Date:** 6 December 2026. **Verdict:** the proposed theorem is correct. The proof below supplies the missing field identifications explicitly. A second, independent proof uses a rational specialization. These are companion arguments for review; no assertion of publication or priority is made.

## Statement and precise scope

Let $k$ be any field of characteristic zero, let $z_0,\ldots,z_{n-1}$ be algebraically independent over $k$, and let

\[
g_n(X;z_0,\ldots,z_{n-1})=X^n+\cdots
\]

be the unique monic polynomial satisfying

\[
g_n^{(j)}(z_j)=0 \qquad(0\le j<n).
\]

This is the ordinary Gončarov polynomial in the normalization of Kung–Yan, §3, p. 22; their biorthogonality includes the monic normalization $g_n^{(n)}=n!$.

**Theorem.** For $n\ge2$, the residual polynomial

\[
R_n(X)=\frac{g_n(X;z_0,\ldots,z_{n-1})}{X-z_0}
\]

is irreducible over $k(z_0,\ldots,z_{n-1})$ and has Galois group $S_{n-1}$. The same statement holds after replacing $k$ by its algebraic closure. Thus over rational independent nodes the arithmetic and geometric groups are both $S_{n-1}$, fixing the distinguished root $z_0$ of $g_n$.

For $n=1$, $g_1=X-z_0$ and the group is trivial; its residual polynomial is the unit 1 and is not called irreducible. For $n=2$ the residual has degree one and group $S_1$. The whole polynomial $g_n$ is reducible for every $n\ge2$.

The hypothesis of independent nodes is essential. For example, at an arithmetic progression,

\[
g_n(X;a,a+b,\ldots,a+(n-1)b)=(X-a)(X-a-nb)^{n-1}.
\]

The generic theorem does not settle an arbitrary numerical grid.

## Proof I: separation from all derivative splitting fields

Translation of $X$ and all nodes reduces the proof to $z_0=0$; the unused translation parameter is purely transcendental. Put $m=n-1\ge2$ and start instead with independent coefficient variables:

\[
A=k[a_1,\ldots,a_m],\quad K=\operatorname{Frac}(A),\quad
g(X)=X^n+\sum_{r=1}^{m}a_rX^r=Xf(X).
\]

Here $f$ is the general monic polynomial of degree $m$. Write $E$ for its splitting field over $K$, and $M$ for the compositum of the splitting fields of $g',\ldots,g^{(m)}$.

### 1. The node field really is the prescribed rational function field

Choose a root $b_j$ of $g^{(j)}$ in $M$, for each $1\le j\le m$, and put $L=k(b_1,\ldots,b_m)$. The derivative equations give the triangular recursion

\[
a_j=-\binom nj b_j^{\,n-j}
      -\sum_{r=j+1}^{m}\binom rj a_r b_j^{\,r-j}.
\tag{1}
\]

Solving from $j=m$ downwards shows that every $a_j$ lies in $L$. Hence

\[
K\subseteq L\subseteq M.
\]

The extension $L/K$ is finite. Its transcendence degree over $k$ is therefore $m$, so the $m$ elements $b_1,\ldots,b_m$ are algebraically independent. Equation (1) identifies $g$ with the normalized Gončarov polynomial at these nodes. There is no unidentified component.

For an exact description of the parameter map, the algebra

\[
C=A[B_1,\ldots,B_m]\big/\big(g^{(j)}(B_j):1\le j\le m\big)
\]

is finite free of rank $\prod_{j=1}^{m}(n-j)=m!$ over $A$: each equation becomes monic in its separate variable $B_j$ after division by the nonzero scalar $n!/(n-j)!$. Triangular elimination of $a_m,\ldots,a_1$ gives $C\simeq k[B_1,\ldots,B_m]$. Thus the node-to-coefficient map is finite, dominant, and generically of degree $m!$.

### 2. One discriminant divisor has transposition inertia

The general polynomial $f$ has splitting field $E=k(r_1,\ldots,r_m)$, with $a_j$ the appropriate elementary symmetric polynomials in independent variables $r_i$. The fundamental theorem of symmetric polynomials gives

\[
\operatorname{Gal}(E/K)=S_m.
\]

Its discriminant $\Delta=\operatorname{disc}(f)$ is irreducible in $A$. Indeed, in the root ring $k[r_1,\ldots,r_m]$ it is the product of the squares of all differences $r_i-r_j$. A symmetric factor must use the same exponent on each difference; exponent one gives the alternating Vandermonde and is not symmetric in characteristic zero. Hence no proper nonconstant symmetric factor exists.

At the height-one valuation of $K$ defined by $\Delta$, choose the extension defined in the root ring by $r_1-r_2$. Its decomposition group preserves the unordered pair $\{1,2\}$, and its inertia group is exactly

\[
I=\langle(1\,2)\rangle.
\]

To see this without a local model, reduce the root ring modulo $r_1-r_2$. The two indicated roots become equal; all other root variables stay algebraically independent. Among permutations preserving that prime, precisely the identity and $(1\,2)$ act trivially on the residue field.

### 3. The derivative fields are unramified at that divisor

Normalize each derivative to a monic polynomial

\[
q_j(X)=\frac{(n-j)!}{n!}\,g^{(j)}(X)\in A[X].
\]

Its discriminant is a unit in the discrete valuation ring $A_{(\Delta)}$. It suffices to prove that $\Delta$ does not divide that discriminant. For this use the rational specialization

\[
g_*(X)=X(X-1)^2\prod_{\ell=2}^{n-2}(X-\ell).
\tag{2}
\]

The empty product for $n=3$ is 1. Here $f_*=g_*/X$ has a double root, so $\Delta=0$, whereas every positive derivative of $g_*$ has simple roots. In detail, $g_*$ has $n-1$ distinct real roots, exactly one of them double. Its first derivative has one root at that double root and one root in each of the $n-2$ intervening open intervals. These are $n-1$ distinct roots, exhausting its degree. Subsequent derivatives have simple real roots by Rolle's theorem.

Thus every $q_j$ has unit discriminant at $\Delta$. A monic polynomial with unit discriminant defines a finite étale algebra over a discrete valuation ring, and its splitting field is unramified there. The compositum $M$ is consequently unramified at this valuation. This last assertion may also be read directly from Hensel's lemma after passing to a maximal unramified extension. The relevant closure properties are recorded in Stacks, Tag 0EXQ, Lemma 15.113.8.

### 4. The full symmetric group survives adjoining the nodes

The intersection $F=E\cap M$ is Galois over $K$, because both fields are Galois over $K$. Since $M/K$ is unramified at $\Delta$, so is $F/K$. Consequently the inertia transposition in $E/K$ fixes $F$.

The normal subgroup $\operatorname{Gal}(E/F)$ of $S_m$ therefore contains a transposition. All transpositions are conjugate and generate $S_m$, so $\operatorname{Gal}(E/F)=S_m$ and $F=K$. The two Galois extensions $E$ and $M$ are linearly disjoint. Since $L\subseteq M$,

\[
\operatorname{Gal}(EL/L)\simeq S_m.
\]

This is the splitting group of $g/X$ over the node field. Its transitive action proves irreducibility. The proof works for every characteristic-zero field $k$, including algebraically closed $k$, and adding back the translation parameter proves the stated theorem. The already separated cases $n=1,2$ are immediate. ∎

## Proof II: a rational grid with full residual monodromy

This proof is independent of the derivative-field disjointness argument. Specialize

\[
z_1=1,\qquad z_2=\cdots=z_{n-1}=0,
\]

while keeping $z_0$ transcendental. Directly from the defining derivative conditions,

\[
g_n(X)=F(X)-F(z_0),\qquad F(X)=X^n-nX.
\tag{3}
\]

For $n\ge2$, the critical points of $F$ are the $n-1$ roots $\xi$ of $X^{n-1}=1$, all simple. Their critical values are $F(\xi)=-(n-1)\xi$, all distinct. Hence the connected degree-$n$ cover $F:\mathbb P^1_{\mathbb C}\to\mathbb P^1_{\mathbb C}$ has a transposition at each finite branch value. The fundamental group of the complex line minus those values is generated by their small loops, so its transitive monodromy group is generated by transpositions and is $S_n$.

In the splitting field of $F(X)-T$ over $\mathbb C(T)$, adjoining one root gives its point stabilizer $S_{n-1}$. Identify that root with $z_0$, so that $T=F(z_0)$. Therefore

\[
\frac{F(X)-F(z_0)}{X-z_0}
\]

has group $S_{n-1}$ over $\mathbb C(z_0)$. It is separable there. A degree-preserving separable specialization embeds this group in the group of the generic Gončarov residual; the latter is a subgroup of $S_{n-1}$, so equality follows. Arithmetic equality follows because the geometric subgroup is already full. Formula (3) also yields a concrete one-parameter subfamily with the full group, not merely existence of a suitable specialization. ∎

## Additional consequence

For $0\le j<n$ one has, directly from uniqueness,

\[
g_n^{(j)}(X;z_0,\ldots,z_{n-1})
=\frac{n!}{(n-j)!}\,
g_{n-j}(X;z_j,\ldots,z_{n-1}).
\]

Accordingly, for $n-j\ge2$, division of the $j$-th derivative by its forced linear factor $X-z_j$ leaves an irreducible polynomial with arithmetic and geometric group $S_{n-j-1}$. The earlier nodes are purely transcendental extra parameters.

## Verification and provenance

The accompanying program checks the defining derivative conditions, the triangular recurrence, the rational specialization (3), and the derivative-squarefreeness witness (2) in finite explicit ranges. These exact symbolic checks are regression evidence; the all-degree proofs above do not depend on them.

The literature searches used the spellings Gončarov, Goncarov, Goncharov, and Abel–Goncharov together with irreducibility and Galois-group terms. No prior statement of the generic residual theorem was located in this search. That observation does not establish novelty.

**References.**

1. J. P. S. Kung and C. Yan, “Gončarov polynomials and parking functions,” Journal of Combinatorial Theory, Series A **102** (2003), no. 1, 16–37, DOI: <https://doi.org/10.1016/S0097-3165(03)00009-8>. Definition: §3, p. 22. Derivative, integral, and shift identities: p. 23. Arithmetic-progression specialization: p. 24. Full text inspected at <https://sites.math.rutgers.edu/~zeilberg/akherim/bz1.pdf>.
2. The Stacks Project, Tag 03PA, Definition 59.26.3 and its following proof: monic polynomial with invertible derivative defines a standard étale algebra. <https://stacks.math.columbia.edu/tag/03PA>.
3. The Stacks Project, Tag 0EXQ, Lemma 15.113.8: unramified extensions are closed under subextensions, Galois closure and compositum. <https://stacks.math.columbia.edu/tag/0EXQ>.
4. The Stacks Project, Tag 09E3, Definition 15.114.3 and Lemma 15.114.5: inertia and its order in residue characteristic zero. <https://stacks.math.columbia.edu/tag/09E3>.

**Web reference IDs for the parent to reopen before citing:** Kung–Yan full text: turn459636323view0; definition: turn524712906view0; shift/derivative discussion: turn524712906view2. Stacks: turn200109111view2, turn200109111view3, turn200109111view4.
