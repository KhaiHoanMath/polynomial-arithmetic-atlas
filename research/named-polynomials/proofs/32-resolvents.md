# Classical resolvents and root transformations


## The Fano plane in a pair of Gassmann septics {#proof-resolvents--the-fano-plane-in-a-pair-of-gassmann-septics}


Consider
\[
f=X^7-7X+3,\qquad g=X^7+14X^4-42X^2-21X+9.
\]
Both are irreducible over $\mathbb Q$. Their common splitting group is $\mathrm{GL}_3(\mathbb F_2)$, acting on the seven points for $f$ and the seven lines for $g$. The two degree-seven root fields are the classical example of arithmetically equivalent nonisomorphic fields recorded by [Kammeyer–Kionke, example following Theorem 1](https://doi.org/10.1017/S0013091524000579).

Here is a small exact certificate of the two actions. If $\alpha_0,\ldots,\alpha_6$ are the roots of $f$, form the monic polynomial $P$ whose 35 roots are their unordered triple sums. One can calculate $P$ using the operator on $\bigwedge^3\mathbb Q^7$ that applies the companion matrix of $f$ to each factor in turn and adds the three results. Diagonalizing the companion matrix proves the formula for its eigenvalues. The included 35-dimensional integer calculation gives $g\mid P$. At the split prime $1879$ the seven roots of $f$, in order, reduce to
\[
194,\ 508,\ 968,\ 996,\ 1472,\ 1581,\ 1797.
\]
All 35 triple sums are distinct in this residue field. The seven triples whose sums are zeros of $g$ are
\[
013,\quad024,\quad056,\quad126,\quad145,\quad235,\quad346.
\]
Each pair of labels belongs to exactly one triple. Distinct reduction means that every sum identifies a unique triple also in characteristic zero, so these triples give a Galois-invariant Fano plane. Its automorphism group is $\mathrm{GL}_3(\mathbb F_2)$ of order $168$: identify its points with the nonzero vectors and its lines with $\{u,v,u+v\}$. A line-preserving permutation fixes the addition table on adjoining $0$.

The squarefree factor degrees of $f$ modulo $2,13,17$ are $(7),(1,2,4),(1,3,3)$, respectively. Thus the group contains elements of orders $7,4,3$. A normal Sylow $7$-subgroup would put it inside a group of order $21$: multiplication by a generator of $\mathbb F_8^\times$ has centralizer of order seven in $\mathrm{GL}_3(\mathbb F_2)$, and its conjugate powers have exponents $1,2,4$. The Sylow count therefore equals eight. Its normalizer in our group has order $7$ or $21$. The former would give order $56$, incompatible with the element of order three. Hence the group is all of $\mathrm{GL}_3(\mathbb F_2)$. Its action on lines is faithful and transitive. This proves both assertions for $g$, including equality of the two splitting fields.


## Ferrari's cubic and Dummit's sextic {#proof-resolvents--ferrari-s-cubic-and-dummit-s-sextic}


For a monic separable quartic $X^4+aX^3+bX^2+cX+d$ in characteristic zero, its classical cubic resolvent is
\[
R(T)=T^3-bT^2+(ac-4d)T+4bd-a^2d-c^2.
\]
Each root is $\alpha_i\alpha_j+\alpha_k\alpha_l$ for a partition into pairs. The differences of these values are products of differences of distinct quartic roots. The cubic is separable and its rational irreducible factors correspond exactly to the orbits on the three partitions. Its splitting group is the image of the quartic group under $S_4\to S_3$, whose kernel is the Klein four group of double transpositions. For four independent coefficients the generic group of the quartic is $S_4$, so its resolvent is irreducible with group $S_3$. [K. Conrad, *Galois groups of cubics and quartics in all characteristics*, Theorems 1.1–1.2](https://kconrad.math.uconn.edu/blurbs/galoistheory/cubicquarticallchar.pdf)

For the general quintic the stabilizer of a Sylow $5$-subgroup in $S_5$ is the affine group $\mathrm{AGL}_1(\mathbb F_5)$ of order $20$. Dummit constructs an explicit resolvent of degree six associated with its cosets. The generic splitting group is $S_5$ in its transitive action on the six Sylow subgroups. This action is faithful: its kernel is normal, contained in the order-$20$ stabilizer, and $S_5$ has no nontrivial such normal subgroup. For an irreducible quintic over $\mathbb Q$, Dummit's Theorem 1 gives the exact solvability criterion that this sextic have a rational root. Its use as a root test applies even when the specialized degree-five group is smaller than the generic group. [Dummit, *Math. Comp.* 57 (1991), 387–401, Theorem 1 and the sextic on pp. 388–389](https://doi.org/10.1090/S0025-5718-1991-1079014-X)


## Dedekind's cubic {#proof-resolvents--dedekind-s-cubic}


Dedekind's common-index-divisor example is $X^3+X^2-2X+8$. A rational root of a monic integral polynomial would be an integral divisor of $8$. None of $\pm1,\pm2,\pm4,\pm8$ gives zero. The cubic is therefore irreducible, and its discriminant $-2012=-4\cdot503$ is negative. The only transitive cubic group containing an odd permutation is $S_3$. The discriminant here is the polynomial discriminant. [A. W. Knapp, *Advanced Algebra*, 2nd ed., discussion of Dedekind's common index divisor, p. 287](https://www.math.stonybrook.edu/~aknapp/download/a2-alg-inside.pdf)


## Composed sums and products {#proof-resolvents--composed-sums-and-products}


Let $f,g$ be monic polynomials of positive degrees $m,n$ over $\mathbb F_q$. Form the polynomial with all root sums $\alpha_i+\beta_j$, or with all root products $\alpha_i\beta_j$, counting multiplicity. In the product case assume both constant terms are nonzero. The result is irreducible precisely when both inputs are irreducible and $\gcd(m,n)=1$. Its group in this case is the regular cyclic group $C_{mn}$. [Brawley–Carlitz, *Discrete Math.* 65 (1987), Theorem 2](https://doi.org/10.1016/0012-365X(87)90135-X)

A factorization of either input partitions the pairs into Frobenius-invariant subsets and gives a factorization of the result. For irreducible inputs every candidate root belongs to $\mathbb F_{q^{\mathrm{lcm}(m,n)}}$, so degree $mn$ requires coprimality. Conversely, suppose $m,n$ are coprime and a power $\sigma$ of Frobenius fixes $\alpha+\beta$. Then $\sigma\alpha-\alpha=\beta-\sigma\beta=t$ belongs to the intersection of the root fields, namely $\mathbb F_q$. Iterating $m$ and $n$ times gives $mt=nt=0$, hence $t=0$. The same calculation for products uses $t=\sigma\alpha/\alpha=\beta/\sigma\beta$ and gives $t^m=t^n=1$. Thus a power of Frobenius fixing a composed root fixes both entries. Its least positive exponent is $mn$. For arbitrary inputs the group is still cyclic of order the least common multiple of the degrees of the distinct irreducible factors of the result.

Over two independent generic coefficient fields in characteristic zero, the same two constructions occur as the characteristic polynomials of a Kronecker sum or product. Take independent indeterminates $u_1,\ldots,u_m,v_1,\ldots,v_n$ and use as ground field the symmetric functions separately in the two sets. The full extension has group $S_m\times S_n$. The $mn$ sums are distinct, as are the $mn$ products. Their permutation action is the transitive and faithful Cartesian action, so each polynomial is irreducible with group $S_m\times S_n$. The matrix interpretation follows by applying the two operators to tensor eigenvectors. [K. Schäcke, *On the Kronecker product*, Theorems 2.3 and 2.5](https://www.math.uwaterloo.ca/~hwolkowi/henry/reports/kronthesisschaecke04.pdf)


## Dandelin–Graeffe root squaring {#proof-resolvents--dandelin-graeffe-root-squaring}


For a monic irreducible $f$ of degree $n$ in characteristic zero, the $k$th Graeffe transform is $\prod_i(X-\alpha_i^{2^k})$. Galois acts transitively on the distinct powers. If one power has $e$ inverse images among the roots, each does, and the transform is the $e$th power of the minimal polynomial of $\alpha_1^{2^k}$. Thus the transform is irreducible exactly when its $n$ powers are distinct. For nonzero roots this means no ratio of two distinct roots is a $2^k$th root of unity. Its splitting group is the original group modulo the subgroup fixing all the powers. With independent generic coefficients there are no collisions and the group is $S_n$. For $f=X^2-2$ and $k=1$ the transform is $(X-2)^2$, which illustrates why the multiplicity clause matters. [*Graeffe’s Root-Squaring Method*, basic Graeffe process](https://www.sciencedirect.com/science/article/abs/pii/B9780444527301000023)


## One-parameter pencils of Ore polynomials {#proof-resolvents--one-parameter-pencils-of-ore-polynomials}


Let $q$ be a prime power, $t$ transcendental, and $L(X)=\sum_{i=0}^n a_iX^{q^i}$ a monic polynomial with $a_i\in\mathbb F_q$. Its nonzero roots at level $t$ satisfy $L(X)/X=t$. This residual is irreducible of degree $q^n-1$ for every choice of coefficients: the rational function $L(X)/X$ of a transcendental $X$ has that degree, and its derivative is nonzero. The full additive polynomial $L(X)-tX$ has the additional root zero.

Suppose first $n$ is an odd prime. The arithmetic group over $\mathbb F_q(t)$ is $\mathrm{GL}_n(q)$ as soon as there is a nonzero intermediate coefficient $a_i$, $0<i<n$. Gow and McGuire proved this in odd characteristic. Müller settled the conjecture in even characteristic and gave a proof valid for all $q$. The linear coefficient is absorbed by translating $t$. If all intermediate coefficients vanish, the group is $\mathbb F_{q^n}^{\times}\rtimes\operatorname{Gal}(\mathbb F_{q^n}/\mathbb F_q)$: writing $u^{q^n-1}=t-a_0$, all roots of the residual are $u\mathbb F_{q^n}^{\times}$. The ratio of roots gives the constants, and $X^{q^n-1}-(t-a_0)$ remains Eisenstein over their rational function field. This last description holds in every dimension $n\ge1$. [Gow–McGuire, Theorem 2 and §2](https://arxiv.org/pdf/2207.14113) · [Müller, *J. Number Theory* 259 (2024), 238–241, Theorem 1 and Proposition 2](https://doi.org/10.1016/j.jnt.2024.01.016) · [Author version, pp. 1–2, including the translation](https://arxiv.org/pdf/2311.14953)

There are two useful consequences over other base fields. Set $e=\gcd(\{n\}\cup\{i:0<i<n,\ a_i\ne0\})$, $Q=q^e$, and $h=n/e$. If some intermediate coefficient is nonzero and $h$ is an odd prime, the same polynomial is $Q$-linearized of $Q$-degree $h$. Over $\mathbb F_Q(t)$ Müller gives $\mathrm{GL}_h(Q)$. Its geometric group already equals this group. Indeed the quotient by the geometric group is cyclic, so the geometric group contains the commutator $\mathrm{SL}_h(Q)$. At infinity there is one place of the rational function cover with tame ramification index $Q^h-1$. A generator of inertia therefore acts as one cycle on all nonzero vectors. Such a linear transformation is multiplication by a primitive element of $\mathbb F_{Q^h}$ in a suitable basis, and its determinant, the field norm of that element, generates $\mathbb F_Q^\times$. This gives the full geometric group. In the pure-power case the same geometric calculation gives the cyclic group $\mathbb F_{q^n}^\times$.

The same full geometric group holds for reduced rank $h=2$ with a nonzero intermediate coefficient $a$. After translating $t$, the projective polynomial is $Y^{Q+1}+aY-t$. Choose $b^Q=-a$. Its fiber at zero is $Y(Y-b)^Q$, so geometric inertia has an orbit of size $Q$ and its order is divisible by $Q$. As the projective group is a quotient of the linear group, the latter contains a full Sylow subgroup for the characteristic. In $\mathrm{GL}_2(Q)$ this has order $Q$ and, in suitable coordinates, is the full upper unitriangular group. The Singer cycle at infinity acts transitively on lines. Conjugating gives a Sylow subgroup fixing a different line; in coordinates adapted to those two lines the two subgroups are the full upper and lower unitriangular groups. They generate $\mathrm{SL}_2(Q)$, and the Singer determinant gives $\mathrm{GL}_2(Q)$. The descent and projective descriptions that follow now hold for every prime $h$. In the pure-power case the projective line set over $\mathbb F_{q^n}$ has just one element.

Over $\mathbb F_q(t)$ the splitting field contains $\mathbb F_Q$: multiply any nonzero root by every scalar in $\mathbb F_Q$, and take ratios of the resulting roots. The action over the smaller constants is semilinear on the same $h$-space. Its kernel on $\mathbb F_Q$ is the full linear group just found, and restriction to the constants is surjective because the splitting field is normal. The arithmetic group is exactly $\mathrm{GL}_h(Q)\rtimes\operatorname{Gal}(\mathbb F_Q/\mathbb F_q)$ in this semilinear action. Passing from nonzero roots $x$ to $x^{Q-1}$ gives the irreducible projective polynomial
\[
 \sum_{j=1}^{h} a_{ej}\,Y^{(Q^j-1)/(Q-1)}+a_0-t .
\]
The fibers are the $Q$-lines. The action kernel consists precisely of scalar matrices: fixing each coordinate line and each line spanned by $e_i+ce_j$ forces the matrix to be scalar and the field automorphism to fix every $c\in\mathbb F_Q$. The geometric and arithmetic groups are respectively $\mathrm{PGL}_h(Q)$ and its extension by the same group of constant-field automorphisms.

Finally take another independent parameter $s$. The inhomogeneous equation $L(X)-tX=s$ has irreducible polynomial of degree $q^n$ and its roots form a translate of the full vector space $V$ of homogeneous roots. Over the homogeneous splitting field $K$ the equation defines the rational polynomial map $X\mapsto L(X)-tX$ of degree $q^n$. Thus $[K(X):K(s)]=q^n$ and translations by $V$ realize all its automorphisms. Each automorphism of $K$ over the original rational function field extends by fixing the transcendental $X$. Differences of affine roots recover $K$, proving that the arithmetic group on the affine roots is $V\rtimes G$, where $G$ is the homogeneous arithmetic group above. The same argument after extending constants gives the geometric affine group.
