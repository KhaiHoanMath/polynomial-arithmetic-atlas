# Weighted bipartite adjacency and random hopping


## An obstruction in even dimension {#proof-graphmon--an-obstruction-in-even-dimension}


Consider the symmetric tridiagonal $2m$-by-$2m$ matrix with constant rational diagonal $a$ and nonzero rational off-diagonal weights $w_1,\ldots,w_{2m-1}$. Subtract $aI$ and let $P_j(X)$ be the monic characteristic polynomial on the first $j$ coordinates. The recurrence
$$
P_0=1,\quad P_1=X,\quad P_j=XP_{j-1}-w_{j-1}^2P_{j-2}
$$
implies $P_{2m}(0)=(-1)^m(w_1w_3\cdots w_{2m-1})^2$. Each root has its negative as a root. All roots are simple because the eigenspace of a tridiagonal real symmetric matrix with nonzero off-diagonal entries is determined by its first coordinate. Choose one root $\lambda_i$ from each pair and compare constant coefficients:
$$
 (\lambda_1\cdots\lambda_m)^2=(w_1w_3\cdots w_{2m-1})^2.
$$
The product of the chosen roots belongs to $\mathbb Q^\times$. Every Galois permutation must preserve it, hence have an even number of sign flips. This proves
$$
 G\le D_m:=\{(\epsilon,\sigma)\in\{\pm1\}^m\rtimes S_m:\prod_i\epsilon_i=1\}.
$$
The group $D_m$ has index two in the full signed permutation group $W_m=C_2\wr S_m$. In particular the full-wreath conjecture stated after Theorem 2 in Bary-Soroker–Garzoni–Sodin v3 fails for every even dimension of this constant-diagonal model. The conditional lower bound in their theorem remains compatible with the obstruction: under the stated Dedekind RH it leaves just $C_2^{m-1}\rtimes A_m$ and $C_2^{m-1}\rtimes S_m$ with probability at least $1-Ce^{-cn}$. Indeed the former has index two in the latter. Their equation (25) gives exactly the determinant identity above. In the distinct odd-dimensional ensemble a rational central root is forced, and this even-dimensional obstruction does not settle the full-wreath conjecture for its residual polynomial. [Theorem 2, conjecture and equation (25)](https://arxiv.org/html/2502.17218v3) · [JNT publication](https://doi.org/10.1016/j.jnt.2025.09.008)

More generally, a balanced rational bipartite adjacency matrix has block form $A=\left(\begin{smallmatrix}0&B\\B^t&0\end{smallmatrix}\right)$ with $B$ square. Its characteristic polynomial is $\det(X^2I-BB^t)$ and $\det(BB^t)=(\det B)^2$. Whenever it has simple nonzero roots the same sign-product restriction applies.


## The variable-weight polynomial of a fixed graph {#proof-graphmon--the-variable-weight-polynomial-of-a-fixed-graph}


Let $G$ be a finite connected simple bipartite graph with at least one edge. Give each edge an algebraically independent variable $w_e$ and form the symmetric adjacency matrix with entry $w_e$ at both ends of the edge. Write $v$ for its number of vertices and $m$ for its maximum matching size. Its characteristic polynomial over $K=\mathbb Q(w_e:e\in E(G))$ is $X^{v-2m}F(X)$ with $F$ even, square-free and $F(0)\ne0$. Its group, acting on the $2m$ roots of $F$, is
$$
 \operatorname{Gal}(F/K)=
 \begin{cases}
 D_m,&v=2m,\\
 W_m,&v>2m .
 \end{cases}
$$
The same result holds over $\mathbb C(w_e:e\in E(G))$. The polynomial $F$ is irreducible apart from the graph consisting of one edge: in the latter case $F=X^2-w^2$ splits into two rational linear factors over $K$. On a weighted path this yields $D_m$ in dimension $2m$ and $W_m$ in dimension $2m+1$ after removal of the central root.

**Proof.** In the block form associated to the two color classes, the generic rank of $B$ is $m$. Every nonzero determinant monomial of a minor uses a matching, and a fixed matching of size $m$ gives a nonzero minor because its monomial cannot cancel. Since $\operatorname{rank}(A)=2\operatorname{rank}(B)$, $X^{v-2m}$ divides the characteristic polynomial. Fix such a matching. At the base point, give its edges distinct positive rational weights $a_1,\ldots,a_m$ and set all other weights to zero. Then $F(X)=\prod_i(X^2-a_i^2)$, proving that the generic residual has distinct, nonzero roots. Negation pairs them everywhere. In the perfect matching case the determinant bound above applies to the rational function field.

The geometric monodromy over the complex parameter space away from the zero set of $F(0)\operatorname{disc}(F)$ is the geometric Galois group. It suffices to construct loops based at the chosen specialization that generate the asserted permutations. All inactive matched edges contribute the fixed eigenvalue pairs $\{a_j,-a_j\}$. We may choose the $a_j$ generic, and avoid the finitely many other parameter values where a moving root meets an inactive one or zero.

If an edge joins two distinct matched pairs of weights $a,b$, vary only its weight $t$. The four relevant vertices form the weighted path with edges $a,t,b$. The moving quartic is
$$
 X^4-(a^2+b^2+t^2)X^2+a^2b^2.
$$
Starting with $x_1=a,x_2=b$, choose the signs of the continued square roots so that $x_1x_2=ab$. Thus $(x_1+x_2)^2=t^2+(a+b)^2$ and $(x_1-x_2)^2=t^2+(a-b)^2$. Each of the two quadratic radicands has simple zeros and their zero sets are disjoint. A small loop around a zero of the second radicand interchanges $x_1,x_2$ and also $-x_1,-x_2$. A loop around a zero of the first sends $(x_1,x_2)$ to $(-x_2,-x_1)$. Their composition changes the signs on exactly these two pairs.

When the matching is perfect, contracting its edges gives a connected graph on the $m$ pair labels. Its edge transpositions generate $S_m$. Its edgewise two-coordinate sign changes generate all even sign changes, since any two vertices are connected by a path and the intermediate coordinates cancel in the product. This proves that the geometric group contains $D_m$, proving equality by the arithmetic upper bound. For $m=1$ the graph has a single edge and the conclusion follows directly.

Suppose some vertices are unmatched. No two unmatched vertices are adjacent, as such an edge could be added to the matching. Besides direct links between contracted pairs, consider two matched pairs adjacent to the same unmatched vertex. Turn on weights $s,t$ from this vertex to those pairs. The two relevant squared root labels are eigenvalues of a Gram matrix
$$
 \begin{pmatrix}a^2+t^2&st\\ st&b^2+s^2\end{pmatrix}.
$$
Its eigenvalue discriminant equals $((t+is)^2+a^2-b^2)((t-is)^2+a^2-b^2)$. First move from $s=t=0$ to a sufficiently small generic nonzero $s$ at $t=0$. With $s$ fixed, the four roots in $t$ of the discriminant are simple and distinct. For $s$ sufficiently small the repeated squared eigenvalue near $t^2=b^2-a^2$ is nonzero and close to $b^2$, hence distinct from all inactive $a_j^2$. A loop around any of these branch points interchanges the two squared root labels. It induces the corresponding transposition on pairs, fixing all other pairs. This argument also works if the unmatched vertex is in the other color class, by transposing the rectangular incidence block.

After contracting matching edges, replace every unmatched vertex by a clique on its matched neighbors. The resulting graph of pair labels is connected: any path between contracted matched pairs can be shortened across single unmatched vertices, since they form an independent set. The preceding two block constructions therefore project the geometric group onto $S_m$. A connected graph has an edge from any unmatched vertex to a matched one here. Activating only that edge, of weight $t$, gives a three-vertex path with its two nonzero moving roots $\pm\sqrt{a_i^2+t^2}$. A loop around $t=ia_i$ interchanges this single pair and fixes all other pairs. At the branch point itself the two moving roots meet the forced zeros, but the loop lies away from the residual discriminant and constant term. Conjugation by the transitive action on pairs gives every individual flip, hence $W_m$. In both cases the geometric and arithmetic groups agree. For $m\ge2$, $D_m$ and $W_m$ act transitively on the signed labels, proving the asserted irreducibility. For a non-perfect matching with $m=1$, the generated single flip gives the same conclusion.

As concrete checks, the four-vertex path with weights $1,1,2$ has characteristic $X^4-6X^2+4$. The sum and difference radicands are $10$ and $2$, giving the full $D_2\simeq C_2^2$ and an irreducible quartic. For the five-vertex path with all weights equal to one the residual polynomial splits. The graph theorem is a statement over a rational function field. A fixed numerical assignment can reduce its group.


### Further consequence for Gaussian edge weights {#proof-graphmon--further-consequence-for-gaussian-edge-weights}


If the joint distribution of the real edge weights has a density, then the weights are algebraically independent over $\mathbb Q$ almost surely, since the union of zero sets of the countably many nonzero rational multivariate polynomials has measure zero. Taking the base field to be generated by the sampled weights therefore gives the same group almost surely. Over $\mathbb R$ the symmetric matrix is diagonalizable with real spectrum and its characteristic polynomial splits completely.

For the five-vertex path with integral weights $1,2,3,4$, removal of $X$ gives $X^4-30X^2+89$. Its squared roots generate $\mathbb Q(\sqrt{34})$. Their individual norms there are $89$, and their product $89$ is a nonsquare in this quadratic field, because $89$ and $34$ represent different rational square classes. The two square classes are independent, and the rational specialization realizes $W_2$ of order eight. This example and the four-vertex example exhibit the different maximal generic groups in adjacent dimensions.


## Random ensembles and deterministic arithmetic {#proof-graphmon--random-ensembles-and-deterministic-arithmetic}



## Fields and sampling {#proof-graphmon--fields-and-sampling}


An individual integer polynomial has a fixed splitting field and a fixed irreducibility status. Each discrete random-matrix and random-polynomial entry specifies the law before giving the probability of such events over $\mathbb Q$. A sample with independent continuously distributed entries typically has transcendental coefficients. For continuous Gaussian rows, take $K$ to be the field generated over $\mathbb Q$ by the sampled variables. Those variables are algebraically independent almost surely: each nonzero rational polynomial has a zero set of Lebesgue measure zero, and there are countably many such polynomials.

For Gaussian Kac polynomials this reduces the problem to a generic polynomial with independent coefficients. Over $\mathbb Q(y_1,\ldots,y_n)$, the elementary symmetric functions generate the invariant field of $S_n$ and $\prod(X-y_i)$ has splitting group exactly $S_n$. The independent leading coefficient makes only a purely transcendental extension after dividing through by it. This proves the asserted almost-sure rational-coefficient-field answer. Over $\mathbb R$ every degree-$n\ge3$ polynomial factors, and its splitting group is either $1$ or $C_2$. [Edelman–Kostlan on Gaussian Kac polynomials](https://math.mit.edu/~edelman/homepage/papers/roots.pdf)

A generic real symmetric matrix and a generic unrestricted square matrix both have characteristic group $S_n$ over their independent entries. To see this, start in complex parameter space at the diagonal matrix with entries $1,\ldots,n$. Vary the two symmetric off-diagonal entries between labels $j,j+1$ together, with parameter $t$. The two moving eigenvalues are $(2j+1\pm\sqrt{1+4t^2})/2$. A loop about $i/2$ swaps just these labels. The adjacent swaps generate $S_n$. Equality with the geometric group forces the arithmetic group to be $S_n$ as well. Algebraic independence of the samples transfers the conclusion to the real Gaussian orthogonal and real Ginibre ensembles, over the sampled-entry field. Over $\mathbb R$, GOE characteristic polynomials split entirely. [Gaussian orthogonal model](https://web.math.princeton.edu/mathlab/jr02spring/plfrmt.pdf)

For an $r$-by-$s$ real matrix $A$ with independent standard Gaussian entries, the real Wishart matrix $AA^t$ has $k=\min(r,s)$ nonzero eigenvalues almost surely. These are the squares of one root from each opposite pair of the weighted complete-bipartite adjacency matrix with incidence block $A$. The geometric group in the bipartite proof projects onto $S_k$ in every case, so the residual characteristic polynomial is irreducible with group $S_k$ over the sampled-entry field. Its nonzero roots are positive real numbers, so the real-base splitting field is $\mathbb R$. [Edelman, Gaussian and Wishart matrices](https://math.mit.edu/~edelman/homepage/papers/Eig.pdf)


## Modulo two for Littlewood polynomials {#proof-graphmon--modulo-two-for-littlewood-polynomials}


Suppose $L(X)$ has degree $n$ and all coefficients are $\pm1$, and change its overall sign to be monic. Set $N=n+1$. For even $n$, over $\mathbb F_2$ it becomes $(X^N-1)/(X-1)$, which is square-free as $N$ is odd. The nontrivial roots are indexed by $j=1,\ldots,N-1$ using a primitive $N$-th root in the algebraic closure. Frobenius at two acts by $j\mapsto2j\bmod N$. With $N=2h+1$, the images of $0,1,\dots,2h$ list the even representatives followed by the odd representatives, with $h(h+1)/2$ inversions. Removing the fixed zero residue preserves the sign. Hence every such polynomial has an odd Galois permutation whenever $n\equiv2,4\pmod8$. Its discriminant is a 2-adic unit and is congruent to $5$ modulo eight for these two classes and to $1$ modulo eight in the other even degrees: the discriminant square root transforms by that same sign under the unramified Frobenius.

All cyclotomic factors in even degree have order $d$ or $2d$ for an odd divisor $d>1$ of $N$. Indeed, $\Phi_{2^bd}$ reduces to $\Phi_d^{2^{b-1}}$ in characteristic two for $b\ge1$ with $d$ odd, whereas the reduction of $L$ is square-free and has no root at one. If $N=p$ is an odd prime, the only possible cyclotomic factors are the full-degree polynomials $\Phi_p$ and $\Phi_{2p}$. For iid fair signs, these account for exactly four sign strings out of $2^p$, two constant and two alternating. Every degree-$p-1$ Littlewood polynomial is irreducible when $2$ has multiplicative order $p-1$ modulo $p$, since its reduction is the irreducible $\Phi_p$. The published special-degree theorem treats a larger sequence probabilistically. [Bary-Soroker–Hokken–Kozma–Poonen](https://doi.org/10.1093/imrn/rnaf326)

Under the published Breuillard–Varjú Dedekind-RH hypothesis, $A_n$ containment with high probability and the odd-Frobenius calculation imply the full group with high probability in the two specified even congruence classes. The index records the conditional and deterministic ingredients individually. The polynomial with a fixed zero coefficient has a different probability law from either fair signs or the Odlyzko–Poonen binary polynomial with both endpoints equal to one. [Breuillard–Varjú](https://doi.org/10.4310/ACTA.2019.v223.n2.a1) · [Kogler v2](https://arxiv.org/abs/2609.26771v2)


## Checking recent statements {#proof-graphmon--checking-recent-statements}


* Kogler's October 2026 v2, Theorem 1.1, claims the binary-model asymptotic $\Pr(\mathrm{reducible})=\sqrt{2/(\pi n)}+O(n^{-1})$ without RH. The statement concerns irreducibility. The known Dedekind-RH conditional result on the group gives alternating-group containment. [Kogler v2](https://arxiv.org/abs/2609.26771v2) · [Breuillard–Varjú](https://doi.org/10.4310/ACTA.2019.v223.n2.a1)
* Blachar–Breuillard–Kozma v1, Corollary 1.2, conditions on nonzero constant term and assumes the fixed law is uniform on more than $e^{12}$ consecutive integers. The broader Theorem 1.1 allows a zero constant and counts zero as a square in its proof. If the constant is zero and the next coefficient vanishes with fixed positive probability, the discriminant vanishes with at least that probability. Taking the constant to be one, or citing the nonzero-conditioned group corollary, avoids this explicit obstruction. [Corollary 1.2 and proof of Theorem 1.1](https://arxiv.org/html/2609.40123v1)
* Hokken–Koukoulopoulos v2, Theorem A, leaves three candidate groups for random reciprocal even-degree polynomials with a fixed uniform interval of at least 35 integers. Hokken's published reciprocal/skew-reciprocal Littlewood count concerns square discriminants in those special ensembles. [Theorem A](https://arxiv.org/abs/2510.18857v2) · [Hokken](https://doi.org/10.1007/s11856-026-2909-4). For fixed even degree at least four and height tending to infinity, Anderson–Bertelli–O’Dorney prove the full-wreath exceptional proportion is of order $(\log H)/H$. [Anderson–Bertelli–O’Dorney](https://doi.org/10.2140/ant.2026.20.603)
* Eberhard treats iid entries of a generally nonsymmetric matrix. Uniform reduction of the entry law modulo a product of four distinct primes gives unconditional high-probability alternating-group containment. Dedekind ERH gives the quantitative general-law statements. In the symmetric fair-sign model, Hu–Tang's November 2026 v1 claims irreducibility, building on the separate Cureton–Thorner zero-free-field claim. The Atlas's characteristic-polynomial general-law deduction for nonsymmetric entries remains logically dependent on that unrefereed claim. [Eberhard](https://doi.org/10.1007/s00493-020-4657-0) · [Hu–Tang](https://hexagonmath.org/2611.00927v1) · [Cureton–Thorner](https://hexagonmath.org/2610.00200v2)
* Anderson–O’Dorney's August 2026 fixed-dimension matrix-box result leaves $O_n(H^{n^2-1/2}\log H)$ exceptions to $S_n$. For prime $n\ge5$, Browning–Gundlach–Sawin v1 claim an improved bound $O_{n,\varepsilon}(H^{n^2-1+\rho_n+\varepsilon})$, where $k$ is least with $k(k+1)\ge2n$ and $\rho_n=0$ if $k>\lfloor n/2\rfloor$, otherwise $1/(k(n-k)+1)$. [Anderson–O’Dorney](https://doi.org/10.1017/S0305004126102126) · [Browning–Gundlach–Sawin §1, Theorem 1.4](https://arxiv.org/html/2610.18226v1)

All prime-ideal estimates involving newly claimed zero-free theorems in the index are either attributed to their sources or identified as prior Atlas deductions. No new analytic extension is needed for any discrete random-family entry.
