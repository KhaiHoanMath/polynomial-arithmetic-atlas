# Division points, periodic points and finite-field trinomials


## Primitive elliptic division polynomials over finite fields {#proof-moduli--primitive-elliptic-division-polynomials-over-finite-fields}


Let $E/\mathbb F_Q$ have characteristic $p$, and let $N\ge2$ be prime to $p$. Define $D_{E,N}(X)$ as the monic polynomial whose roots are the distinct $x(P)$ for points $P$ of exact order $N$. Its roots correspond to primitive columns of $(\mathbb Z/N)^2$ modulo simultaneous negation. Write $A$ for the action of Frobenius on $E[N]$, and $t=Q+1-\#E(\mathbb F_Q)$. Its characteristic polynomial is $T^2-tT+Q$ modulo $N$.

**Criterion.** The polynomial $D_{E,N}$ is irreducible exactly in the following cases.

| Index | Condition |
|---|---|
| A prime $\ell$ | $T^2-tT+Q$ is primitive over $\mathbb F_\ell$. This means that either root generates $\mathbb F_{\ell^2}^{\times}$. |
| $4$ | $t$ is odd and $Q\equiv3\pmod4$. |
| $6$ | $\gcd(t,6)=1$ and $Q\equiv5\pmod6$. |

For every index its splitting group is cyclic of order $\min\{j\ge1:A^j=I\text{ or }-I\}$. Indeed, an element fixing the sign classes of $e_1,e_2,e_1+e_2$ is a common sign on the whole module. Irreducibility requires Frobenius to be a single cycle.

At a prime $\ell$, an invariant line prevents transitivity. In the nonsplit case Frobenius acts by multiplication by $\alpha\in\mathbb F_{\ell^2}^{\times}$. For odd $\ell$, the quotient of this cyclic group by $\{\pm1\}$ has even order. A generator of the quotient therefore lifts only to generators of the full group: a generator exponent is coprime to $(\ell^2-1)/2$, hence also to $\ell^2-1$. At $\ell=2$ there is no sign identification.

Transitivity descends to each divisor of $N$ because primitive columns lift, by the Chinese remainder theorem and reduction at prime powers. At level $4$ transitivity at $2$ forces $t$ odd. For a primitive $v$, the columns $v,Av$ form a basis since they do so modulo $2$. Thus primitive vectors form a torsor under the units of $(\mathbb Z/4)[A]$: an element of the ring is a unit exactly when its reduction in $\mathbb F_4$ is nonzero. There are $12$ units. Modulo sign there are six. Cayley–Hamilton gives $A^3=(t^2-Q)A-tQI$ modulo $4$. Its class is nontrivial precisely when $Q\equiv3\pmod4$. Since $A$ already has order three modulo $2$, this is precisely the order-six case. At $2\ell$, for an odd prime $\ell$, the signed columns are a product of the three nonzero columns modulo $2$ and the signed columns modulo $\ell$. Transitivity requires both factors to be cycles of coprime lengths $3$ and $(\ell^2-1)/2$. This forces $\ell=3$. A primitive quadratic over $\mathbb F_3$ has nonzero trace and determinant $-1$, and these two conditions suffice: its roots lie in $\mathbb F_9$ and have fourth power $-1$.

For odd $\ell$, transitivity at $\ell^2$ is impossible. Reduction of $A^{\ell^2-1}$ is the identity modulo $\ell$, so the order upstairs divides $\ell(\ell^2-1)$, less than the number $\ell^2(\ell^2-1)/2$ of signed columns. At $8$ the order divides $12$, whereas there are $24$ signed columns. At distinct odd primes $\ell,r$, the order divides $\mathrm{lcm}(\ell^2-1,r^2-1)\le(\ell^2-1)(r^2-1)/8$, less than the required product divided by two. Finally, at $4\ell$ transitivity at $4$ forces $A^3$ modulo $4$ to be an involution, hence $A^6=I$ modulo $4$. The joint order is at most $\mathrm{lcm}(6,\ell^2-1)\le3(\ell^2-1)$, whereas there are $6(\ell^2-1)$ signed columns. These obstructions exhaust the remaining indices.

For the complete factorization pattern, write $A_d$ for reduction modulo $d$ and take the kernel size on the trivial module at $d=1$ to be one. The number of roots fixed by the $j$th power of Frobenius is
$$
F_j=\tfrac12\sum_{d\mid N}\mu(N/d)\bigl(\#\ker(A_d^j-I)+\#\ker(A_d^j+I)\bigr).
$$
Möbius inversion first restricts the kernels to points of exact order $N$. For $N>2$ the signs give disjoint possibilities and each sign class has two representatives. At $N=2$ the two summands coincide and every sign class has one representative. A second inversion gives $j^{-1}\sum_{e\mid j}\mu(j/e)F_e$ factors of degree $j$. For example $y^2=x^3+2$ over $\mathbb F_7$ has trace $-1$ and an irreducible sextic at level four. The curve $y^2=x^3+2x+1$ over $\mathbb F_5$ has trace $-1$ and an irreducible degree-twelve polynomial at level six. An independent check constructed and factored 6,452 division polynomials using the Weierstrass recurrences.

[]{#proof-moduli--division-at-characteristic-power-levels}For the prime-power characteristic index $N=p^a$, define the polynomial again using distinct geometric points. A supersingular curve has no such points, giving the constant $1$. For an ordinary curve $E[p^a](\overline{\mathbb F}_Q)$ is cyclic, and Frobenius acts by a unit $u\bmod p^a$. This unit is the reduction of the unique $p$-adic unit root of $T^2-tT+Q$: Cayley–Hamilton holds on the étale Tate module and the other root has positive valuation. On generators modulo sign, multiplication by $u$ has cycles of length $\mathrm{ord}_{(\mathbb Z/p^a)^\times/\{\pm1\}}(u)$. The polynomial is irreducible exactly when this length is the size of the quotient. Its cyclic splitting group always has this order.

[]{#proof-moduli--division-at-mixed-torsion-levels}For mixed index $N=p^a m$, $a\ge1$, $m>1$ and $p\nmid m$, the ordinary geometric torsion is the product of the cyclic characteristic-part module and $E[m]$. Write $X$ and $Y$ for their respective sets of generators or primitive columns, and $r=|X/\{\pm1\}|$, $s=|Y/\{\pm1\}|$. The root set is $(X\times Y)/\{\pm1\}$ with one simultaneous sign. Its group is cyclic of the least order $j$ for which the unit $u^j$ and the matrix $A_m^j$ are the same scalar sign in their respective modules. Indeed the projected kernel on both modules consists only of scalar signs, and independent signs fix all pairs exactly when the two signs agree wherever they are distinct.

Here is a complete irreducibility test. First require transitivity on both signed factors, already decided above, and $\gcd(r,s)=1$. These conditions are necessary and sufficient for transitivity on $(X/\{\pm1\})\times(Y/\{\pm1\})$. If $p^a=2$ or $m=2$ this is the required root set and the test ends. Otherwise the latter product has two lifts per element to the simultaneous-sign quotient. Write $u^r=\epsilon$ and $A_m^s=\delta I$, with $\epsilon,\delta\in\{1,-1\}$. After $rs$ steps the two components have signs $\epsilon^s,\delta^r$. The lifts form a single cycle precisely if these signs differ. For supersingular $E$ and $a\ge1$ there are no geometric points of order $N$. For 142 ordinary curves in characteristics 5, 7 and 11, direct factorization of the ordinary division polynomials after discarding repeated and lower-order roots verified this criterion at 456 mixed levels.

**Sources.** Sutherland, *Elliptic Curves*, lectures 6–8 (torsion and Frobenius); Miret, Sadornil, Tena and Valera, corrected prime-index factorization. The all-index criteria, fixed-point formula and finite computations are deductions here. [MIT lectures](https://math.mit.edu/classes/18.783/2025/) · [Prime-index factorization](https://doi.org/10.3792/pjaa.99.011)


## Division in the Legendre family {#proof-moduli--division-in-the-legendre-family}


Put $E_\lambda:y^2=x(x-1)(x-\lambda)$, with $\lambda$ transcendental. For $N\ge3$ set $H_N=\mathrm{GL}_2(\mathbb Z/N)$ at odd $N$ and $H_N=\{A\in\mathrm{GL}_2(\mathbb Z/N):A\equiv I\pmod2\}$ at even $N$. The arithmetic splitting group of $D_{E_\lambda,N}$ over $\mathbb Q(\lambda)$ is $H_N/\{\pm I\}$. Over $\overline{\mathbb Q}(\lambda)$ replace $H_N$ by its determinant-one subgroup.

Indeed, the two geometric monodromies are elementary unipotents with off-diagonal entries $2$ and $-2$. Together with $-I$ they generate the principal congruence subgroup $\Gamma(2)$; the sign acts trivially on $x$-coordinates. Reduction of $\mathrm{SL}_2(\mathbb Z)$ onto $\mathrm{SL}_2(\mathbb Z/\mathrm{lcm}(2,N))$ gives the asserted geometric image modulo sign. The three rational two-torsion points force trivial reduction modulo $2$ at even $N$. The Weil pairing identifies the determinant with the cyclotomic character, whose image over $\mathbb Q(\lambda)$ is $(\mathbb Z/N)^\times$. Together these bounds give the arithmetic group.

Write $J_2(N)=N^2\prod_{\ell\mid N}(1-\ell^{-2})$. At odd $N$ the group is transitive on primitive columns, so the polynomial is irreducible of degree $J_2(N)/2$. At even $N$ the three nonzero classes modulo $2$ index three irreducible factors of degree $J_2(N)/6$. Transitivity on each follows by completing two columns of the same parity to determinant-one bases of the same parity: adding the first column to the second interchanges the two possible completions modulo $2$.

One can also read the group of an individual factor. Carry its parity class to $e_1$ by a change of basis. For $4\mid N$, normalize a pointwise stabilizer by $Ae_1=e_1$, so $A=\left(\begin{smallmatrix}1&b\\0&d\end{smallmatrix}\right)$ with $b$ even. From $A(e_1+2e_2)=\pm(e_1+2e_2)$ the sign is positive by the first coordinate modulo four. Thus $2b=2(d-1)=0$ modulo $N$. Conversely these conditions fix every column with even second coordinate. They give a kernel of order four over $\mathbb Q(\lambda)$, and of order two geometrically; quotient the corresponding group above by that kernel. When $N=2m$ with $m>1$ odd, every one of the three blocks realizes all primitive columns modulo $m$ up to sign and its action is faithful. For example at $N=4$ the three quadratic factors are $(X-e_i)^2-(e_i-e_j)(e_i-e_k)$ for $\{e_i,e_j,e_k\}=\{0,1,\lambda\}$. The full splitting groups are $C_2^3$ arithmetically and $C_2^2$ geometrically.

**Source.** Corvaja, Tsimerman and Zannier, §2.1, printed p. 10, paragraph immediately following equation (2.1), for the two integral monodromy matrices. The orbit, arithmetic image and individual factor calculations above use those matrices. [Primary source](https://doi.org/10.5802/aif.3783)


## Drinfeld and Carlitz division {#proof-moduli--drinfeld-and-carlitz-division}


Let $A=\mathbb F_q[T]$, and let $T,a_1,\ldots,a_{r-1}$ be algebraically independent over a field $k\supseteq\mathbb F_q$. The generic rank-$r$ Drinfeld module is specified by
$$\psi_T(X)=TX+a_1X^q+\cdots+a_{r-1}X^{q^{r-1}}+X^{q^r}.$$
For nonconstant monic $M$, its $M$-torsion is $(A/M)^r$ and its full Galois group over $k(T,a_1,\ldots,a_{r-1})$ is $\mathrm{GL}_r(A/M)$, by Breuer's Theorem 6. The monic polynomial of points with annihilator exactly $(M)$ is irreducible: locally at each prime divisor of $M$, a primitive vector has a unit coordinate and extends to a basis. The Chinese remainder theorem assembles those bases. Its degree is $|M|^r\prod_{P\mid M}(1-|P|^{-r})$, with $|M|=q^{\deg M}$. Its splitting group is the same full linear group, since its roots include a basis. The unreduced division polynomial $\psi_M$ also contains the zero root and the roots of every smaller exact level dividing $M$.

[]{#proof-moduli--drinfeld-division-over-finite-fields}Over a finite field of definition of characteristic prime to $M$ in the sense of $A$-characteristic, the same module carries one Frobenius $F$, so the splitting group of the exact-level polynomial is the cyclic group $\langle F\rangle$. For $r\ge2$ it is irreducible exactly when $M=P$ is irreducible and the characteristic polynomial of $F$ over $A/P$ is primitive of degree $r$. At a prime, a single orbit on nonzero vectors excludes every proper invariant subspace and hence forces multiplication by a generator in $\mathbb F_{|P|^r}^\times$. At $P^2$, transitivity would descend to $P$. Its lifted order then divides $p(|P|^r-1)$, where $p$ is the rational characteristic, while there are $|P|^r(|P|^r-1)$ exact-level points. At two different primes $P,R$, the two required orbit lengths $q^{r\deg P}-1$ and $q^{r\deg R}-1$ share $q^r-1>1$. Their product cannot be one orbit. These two obstructions exhaust composite levels. This criterion is conditional on the given Frobenius; it asserts no existence of a module with a prescribed characteristic polynomial.

Rank one gives a different answer. For the Carlitz module and a monic irreducible $P\nmid M$, Frobenius on $M$-torsion after reduction is multiplication by $P\bmod M$, since $C_P(X)\equiv X^{|P|}\pmod P$. Every factor of the Carlitz cyclotomic polynomial reduced at $P$ has degree $\operatorname{ord}_{(A/M)^\times}(P)$ and the splitting group is cyclic of that order. In particular it is irreducible exactly when $P$ generates the unit group. This follows directly from the regular action on the generators of the torsion module.

**Sources.** Breuer, Theorem 6 and §2; Hayes, *Explicit class field theory for rational function fields*, §2 (Carlitz action). The finite-field irreducibility obstruction at composite levels is a deduction here. [Breuer](https://doi.org/10.1016/j.jnt.2015.08.021) · [Hayes](https://doi.org/10.1090/S0002-9947-1974-0330106-6)


## Bluher trinomials {#proof-moduli--bluher-trinomials}

**Exposition and deductions in these notes — Khai-Hoan Nguyen-Dang.** The splitting-field construction and semilinear root action are due to Bluher. The invariant-theoretic proof below makes the constant fields explicit, and then derives an exact irreducible-parameter count. No historical-priority claim is made for these statements. Bluher's later account gives the root action in all characteristics in §3, Theorems 3.1–3.2, and attributes it to her 2004 paper. [Bluher 2004](https://doi.org/10.1016/j.ffa.2003.08.004) · [Bluher 2022, §3, Theorems 3.1–3.2, pp. 8–9 of the author manuscript](https://arxiv.org/pdf/1610.05853).

Fix powers $q=p^k$ and $s=p^h$ of the same prime, with $h,k\ge1$. Put $d=\gcd(h,k)$, $e=k/d$, and $G=\mathrm{PGL}_2(\mathbb F_q)$. For transcendental $b$, the trinomial
$$F_b(X)=X^{q+1}-bX+b$$
is irreducible over $\mathbb F_s(b)$. Its arithmetic and geometric groups on the $q+1$ roots are respectively
$$
G\rtimes\operatorname{Gal}(\mathbb F_q/\mathbb F_{p^d})
\quad\text{and}\quad G.
$$
The cyclic quotient of order $e$ acts by field automorphisms on the projective line $\mathbb P^1(\mathbb F_q)$.

To construct the splitting field, let $u$ be transcendental, set $w=u^q-u$, $L=1+w^{q-1}$ and $x=L/(L-1)$. Then
$$
B(u)=\frac{(u^{q^2}-u)^{q+1}}{(u^q-u)^{q^2+1}}
     =\frac{x^{q+1}}{x-1}.
$$
The first expression is $G$-invariant. Indeed, for $a(u)=(\alpha u+\beta)/(\gamma u+\delta)$ over $\mathbb F_q$,
$$
a(u)^{q^j}-a(u)=
\frac{\det(a)(u^{q^j}-u)}{(\gamma u+\delta)^{q^j+1}},
$$
and the determinant and denominator factors cancel in $B$. After cancellation $\deg B=q(q^2-1)=|G|$, so $B$ generates the invariant field. The affine subgroup $H\le G$ fixes $x$, and $\deg x=q(q-1)=|H|$, so $x$ generates its fixed field. Therefore the $q+1$ roots $x(au)$ are indexed by the left cosets $Ha$, equivalently by $a^{-1}\infty\in\mathbb P^1(\mathbb F_q)$.

This projective action is faithful, giving the geometric splitting field. Over $\mathbb F_s(B)$ the full splitting field is
$$\mathbb F_{p^{\operatorname{lcm}(h,k)}}(u).$$
Its automorphisms include $G$ and all automorphisms of the displayed constant field over $\mathbb F_s$, fixing $u$. Their combined action on the roots is faithful: a semilinear transformation fixing $0,1,\infty$ has trivial fractional-linear part, and fixing the remaining points forces its field automorphism to be trivial. The resulting transitive group proves both the arithmetic formula and irreducibility.

For $b\in\mathbb F_s^\times$, the specialized polynomial is separable, since $F_b-XF_b'=b$. Every point fixed by a nonidentity element of $G$ lies in $\mathbb P^1(\mathbb F_{q^2})$. These are exactly the zeros and poles of $B$, so the fiber $B(u)=b$ is a free $G$-orbit of size $|G|$. Choose $u$ in the fiber and let $g\in G$ be the unique element satisfying $u^s=g(u)$. Frobenius acts on the roots as
$$
\tau:\mathbb P^1(\mathbb F_q)\longrightarrow\mathbb P^1(\mathbb F_q),
\qquad v\longmapsto g^{-1}(v^s).
$$
Indeed, $(x(au))^s=x(a^{(s)}gu)$, which gives the displayed action on the labels $a^{-1}\infty$. Its cycle lengths are exactly the irreducible factor degrees. The splitting group over the finite field is the cyclic group generated by $\tau$, of order the least common multiple of those lengths. In particular, irreducibility is equivalent to $\tau$ being a $(q+1)$-cycle. No divisibility relation between $h$ and $k$ is required.

[]{#proof-moduli--how-many-parameters-are-irreducible}**Exact number of irreducible parameters.** Put $n=q+1$. Call $\epsilon\in\{1,-1\}$ admissible if
$$
\epsilon s\equiv1\pmod\ell\quad\text{for every prime }\ell\mid n,
\qquad
\epsilon s\equiv1\pmod4\quad\text{if }4\mid n.
$$
Then the number of $b\in\mathbb F_s^\times$ for which $F_b$ is irreducible is
$$
I(q,s)=\frac{\varphi(n)}{2n}
\sum_{\epsilon\ \mathrm{admissible}}(s-\epsilon).
$$
When $k\mid h$, this is
$$I(q,s)=\frac{\varphi(q+1)}{2(q+1)}\bigl(s-(-1)^{h/k}\bigr).$$

To prove the count, first suppose that $\tau=g^{-1}\mathrm{Frob}_s$ is an $n$-cycle on $\mathbb P^1(\mathbb F_q)$. Its $e$th power acts there as an element $a\in G$ of order $n/\gcd(e,n)>2$: indeed $q+1>2k\ge2e$. It has no rational fixed point, and hence has a unique fixed pair $\{\beta,\beta^q\}$ in $\mathbb F_{q^2}\setminus\mathbb F_q$. On the algebraic closure write $\tau^e=a\mathrm{Frob}_{s^e}$. Since $he$ is divisible by $k$, $\mathrm{Frob}_{s^e}$ commutes with $\tau$ and with $G$. Thus $\tau$ commutes with $a$ and preserves its fixed pair. There are $(q^2-q)/2=|G|/(2n)$ possible pairs.

Use $y=(u-\beta)/(u-\beta^q)$. The pair becomes $\{0,\infty\}$, the rational projective line becomes $\mu_n$, and $q$-Frobenius becomes $y\mapsto y^{-q}$. The semilinear maps with field part $\mathrm{Frob}_s$ preserving this pair are exactly
$$y\longmapsto c y^{\epsilon s},\qquad c\in\mu_n,\quad\epsilon\in\{1,-1\}.$$
The condition $c\in\mu_n$ is precisely commutation with $y\mapsto y^{-q}$. Dividing by the original $s$-Frobenius gives a fractional-linear transformation commuting with $q$-Frobenius, hence defined over $\mathbb F_q$.

After choosing a generator of $\mu_n$, these maps are $i\mapsto\epsilon s i+b_0$ on $\mathbb Z/n$. The full-period criterion gives an $n$-cycle exactly when $\gcd(b_0,n)=1$ and $\epsilon$ is admissible. Sufficiency is Hull–Dobell's Theorem 1. Necessity follows by reducing modulo each prime divisor of $n$: a multiplier different from one has a fixed point, whereas a translation is transitive only when its increment is nonzero. At modulus four a multiplier congruent to minus one has order at most two. Each pair therefore supplies $\varphi(n)$ maps for each admissible sign. [Hull–Dobell, Theorem 1, p. 233](https://doi.org/10.1137/1004061).

Each such map has $s+1$ fixed geometric points. For positive sign these are $0,\infty$ and the $s-1$ solutions of $y^{s-1}=c^{-1}$; for negative sign they are the $s+1$ solutions of $y^{s+1}=c$. The only possible fixed points in $\mathbb P^1(\mathbb F_{q^2})$ are the two members of the distinguished pair, because $\tau^{2e}$ acts there as $a^2\ne1$. Both are fixed for positive sign and neither for negative sign. Thus exactly $s-\epsilon$ fixed points yield finite nonzero values of $B$.

There is no overcount of maps: the distinguished pair is uniquely recovered from $\tau^e$. Moreover, a point outside $\mathbb P^1(\mathbb F_{q^2})$ determines its unique $g$ and hence its unique $\tau$. Every qualifying parameter has exactly $|G|$ lifts in its free fiber. Multiplying the preceding counts and dividing by $|G|$ proves the formula.

[]{#proof-moduli--when-irreducible-parameters-exist}**When do irreducible parameters exist?** The formula implies the concise criterion
$$I(p^k,p^h)>0\quad\Longleftrightarrow\quad k\mid h\ \text{or}\ p^k=8.$$
For $k=1$ there is nothing to prove. For $k>1$ and $(p,k)\ne(2,3)$, the primitive-prime-divisor theorem supplies a prime $\ell$ with $\operatorname{ord}_\ell(p)=2k$. It divides $p^k+1$. An admissible sign would give $p^h\equiv\pm1\pmod\ell$, forcing $k\mid h$. The formula in the divisible case is positive. In the exceptional case $q=8$, the modulus is $9$, so exactly the sign $\epsilon=(-1)^h$ is admissible and
$$I(8,2^h)=\frac{2^h-(-1)^h}{3}>0.$$
This is an application of the classical primitive-divisor theorem, not a new claim about that theorem. [Birkhoff–Vandiver, Theorem V, p. 177](https://doi.org/10.2307/2007263) · [Zsigmondy, 1892](https://doi.org/10.1007/BF01692444).

The archived finite-field comparison tests all 12,158 nonzero parameters in 123 choices of field and exponent against the count. These computations check examples; the preceding proof establishes the formula for all positive $h,k$.

**Sources and scope.** Bluher, *On $x^{q+1}+ax+b$*, Finite Fields and Their Applications **10** (2004), 285–305, establishes the splitting-field framework and rational-root counts. The semilinear root action is stated explicitly again in her *A New Identity of Dickson Polynomials*, Finite Fields and Their Applications **80** (2022), 102012, §3, Theorems 3.1–3.2; that section permits both even and odd characteristic. Jia, Li, Sun and Yue, *Irreducible factorizations of polynomials $x^{p^k+1}-bx+b$ over a finite field*, Finite Fields and Their Applications **110** (2026), 102740, assumes $k\mid h$ and supplies explicit complete factorizations in the cases with a ground-field root. Its rational-root conditions must not be presented as irreducibility conditions in the cases with no rational root. Hull and Dobell's full-period theorem supplies the affine-cycle input to the count. [Bluher 2004](https://doi.org/10.1016/j.ffa.2003.08.004) · [Bluher 2022](https://doi.org/10.1016/j.ffa.2022.102012) · [Jia et al., Proposition 2.3 and §3](https://doi.org/10.1016/j.ffa.2025.102740) · [Hull–Dobell, Theorem 1](https://doi.org/10.1137/1004061).


## Generic unicritical dynatomic and multiplier polynomials {#proof-moduli--generic-unicritical-dynatomic-and-multiplier-polynomials}


Write $f(X)=X^d+c$ with $c$ transcendental and $d\ge2$. The generic periodic points of exact period $n$ form $r=\nu/n$ cycles, where $\nu=\sum_{j\mid n}\mu(n/j)d^j$. The periodic dynatomic polynomial is irreducible and its group is $C_n\wr S_r$ over either $\overline{\mathbb Q}(c)$ or $\mathbb Q(c)$. The geometric theorem gives all permutations commuting with $f$ on these cycles. This is already the arithmetic upper bound, since $f$ is defined over the ground field.

For preperiod $m\ge1$ the generalized dynatomic polynomial is
$$Q_{m,n}(X)=\frac{\Phi_{d,n}(f^m(X))}{\Phi_{d,n}(f^{m-1}(X))}.$$
Over $\overline{\mathbb Q}(c)$ it has $d-1$ irreducible factors indexed by nontrivial $d$th roots $\zeta$. Their roots satisfy $\zeta^{-1}f^{m-1}(X)$ periodic of exact period $n$, since the $d$ preimages of $f(z)$ are the $\zeta z$. Gao proves their geometric irreducibility. The arithmetic action on labels groups these factors by the exact order $j>1$ dividing $d$. Consequently the rational factors have degrees $\varphi(j)d^{m-1}\nu$, and the full polynomial is irreducible over $\mathbb Q(c)$ exactly for prime $d$.

The splitting field of the top level contains the earlier levels by forward iteration and contains $\mu_d$ by taking ratios of two preimages of the same point (including its periodic predecessor when needed). The geometric group consists of the automorphisms of the graph of levels $0$ through $m$ commuting with $f$ and the rotations $z\mapsto\zeta z$ on their fibers. The arithmetic group permits one common change $\zeta\mapsto\zeta^a$, $a\in(\mathbb Z/d)^\times$, throughout the graph. This describes the entire group: the additional quotient has order at most $\varphi(d)$ by the geometric characterization and it realizes every cyclotomic automorphism on the constants. Its order is
$$\varphi(d)\,n^r r!\,d^{\nu(d^{m-1}-1)}.$$
Indeed the first level is determined by the periodic vertices once a primitive $d$th root is fixed. At each nonperiodic vertex of level $1$ through $m-1$, choosing the image of one child determines the images of its $d$ siblings, giving $d$ choices at each of $\nu(d^{m-1}-1)$ vertices.

The period-$n$ multiplier polynomial $M_{d,n}(Y)$ has one root $(f^n)'(z)$ per cycle. Its degree is $r$, it is irreducible, and its group is $S_r$. To verify that the $r$ generic multipliers are distinct, recall that the full $S_r$ acts on cycles, so a coincidence between any pair forces all multipliers equal. The polynomial $f_c^n(0)$ in $c$ is monic of degree $d^{n-1}$ and squarefree, since its derivative is $1$ modulo any prime divisor of $d$. Some root $c_0$ gives exact period $n$ to $0$: the sum of the degrees $d^{j-1}$ for proper divisors $j$ of $n$ is smaller than $d^{n-1}$. At $c_0$ the only cycle with multiplier zero contains the unique critical point. Its $n$ vertices are simple zeros of $f^n(X)-X$ because its derivative there is $-1$. In the defining identity $M_{d,n}(Y)^n=\operatorname{Res}_X(\Phi_{d,n}(X),Y-(f^n)'(X))$ this contributes a simple zero to $M_{d,n}$. For $r>1$ this excludes equal generic multipliers. The case $r=1$ is linear. The periodic group therefore induces the full symmetric group on the multiplier roots.

**Sources.** Gao, Corollary 4.2, Theorems 4.3 and 6.2, and Proposition 6.1 for the geometric dynatomic curves and groups. Huguin, Proposition 10, for the multiplier resultant. The rational descent, group order and multiplier argument are deductions here. [Gao](https://doi.org/10.4064/fm91-12-2015) · [Huguin](https://doi.org/10.1090/ecgd/359)


## Morton–Vivaldi parabolic-parameter polynomials {#proof-moduli--morton-vivaldi-parabolic-parameter-polynomials}


For $f_c(X)=X^2+c$, let $\delta_m(Y,c)$ be the period-$m$ cycle multiplier polynomial. For $k\ge2$ Morton and Vivaldi set $\Delta_{km,m}(c)=\operatorname{Res}_Y(\Phi_k(Y),\delta_m(Y,c))$, where $\Phi_k$ is cyclotomic. At $k=1$ one instead divides $\delta_m(1,c)$ by the lower-period contributions. Use $C=4c$ and $K=\mathbb Q(\zeta_k)$. For $k\ge2$, a root determines its multiplier in $K$; its conjugates are therefore grouped by the $\varphi(k)$ primitive multipliers. Koizumi et al. prove this in Lemma 2.5.

For $m=1$, a fixed point of multiplier $z$ has parameter $C=2z-z^2$. This is injective on roots of unity, since equality for distinct $z,w$ would give $z+w=2$, forcing $z=w=1$. For $m=2$, the multiplier is $4(c+1)$, giving $C=z-4$. Thus in both cases the group is $(\mathbb Z/k)^\times$ in its regular action. On the diagonal $\Delta_{1,1}$ is linear and $\Delta_{2,2}$ is constant.

For period three let $H_{3,z}(T)=T^3-T^2+7T+1-z$. Lemma 2.9 of Koizumi et al. gives an equivariant bijection from the roots of $\Phi_k(T^3-T^2+7T+1)$ to the parameter roots via $C=-T^2-7$. Their Theorem 1.2 proves irreducibility over $\mathbb Q$ for all $k$ and even over $\mathbb Q(\zeta_\ell)$ for $\gcd(k,\ell)=1$. For $k\ge2$, each fiber is therefore an irreducible cubic over $K$, by the tower law since $z=T^3-T^2+7T+1$. Its discriminant is
$$D_3(z)=-27z^2+176z-1472.$$
For $k=1$ the diagonal parameter is $C=-7$.

For period four the normalization in Remark 2.10 of the same paper gives
$$\begin{aligned}
 H_{4,z}(T)&=T^6+2T^5+4T^4+6T^3+(z-5)T^2-8T-16,\\
 C&=-T^2-3-4/T.
\end{aligned}$$
For $k\ge2$ this gives a Galois-equivariant bijection between all the fiber roots and parameter roots. Indeed the normalized curve maps onto the multiplier curve at every finite $(z,C)$ here, since its only omitted points $T=0,\infty$ are poles. The parameter polynomial has $6\varphi(k)$ distinct roots by the bijection and degree formula in Koizumi et al., equations (1.6) and (2.2), with separability as in their Proposition 2.3. There are at most $6\varphi(k)$ values of $T$, forcing bijectivity. The discriminant is $2^{10}D_4(z)$, with
$$D_4(z)=16z^6-619z^5+23722z^4-366579z^3+2799652z^2-12598144z+60081152.$$
At $z=1$ the sextic is $(T+2)(T^2+4)(T^3-2)$. The first two factors yield the lower-period parameter factors $C+5$ and $C^2-2C+5$. The remaining one gives $\Delta_{4,4}(C/4)=C^3+9C^2+27C+135$ up to a unit. Its roots have $C+3=-3\sqrt[3]{4}$ and conjugates, so its group is $S_3$.

[]{#proof-moduli--an-exact-group-criterion}**An exact group criterion.** Write $U=(\mathbb Z/k)^\times$. Suppose that each fiber $H_{m,\zeta_k^a}$, $a\in U$, has group $S_d$ over $K$, with $d=3$ or $6$. Suppose also that the classes of $D_m(\zeta_k^a)$ are independent in $K^\times/K^{\times2}$. Then
$$
\operatorname{Gal}(\Delta_{km,m}/\mathbb Q)=S_d^{\varphi(k)}\rtimes U,
$$
where $U$ permutes its own elements by multiplication. In fact, over $K$ the group projects onto each copy of $S_d$. Its sign map onto $C_2^{\varphi(k)}$ is surjective, since the fiber discriminants generate a multiquadratic extension of that degree. A subdirect product with these signs must be the full product. To see this, argue by induction on the number of factors. A proper subdirect product of the first full product and the last $S_d$ would identify a nontrivial quotient on the two sides by Goursat's lemma. Every nontrivial quotient of $S_3$ or $S_6$ has the sign group as a quotient. The identification would therefore express the last sign as a product of earlier signs. This contradicts their independence. Over $\mathbb Q$, $K$ is contained in the splitting field and $U$ acts regularly on the multiplier blocks. The group lies in the displayed semidirect product and already has its full order.

[]{#proof-moduli--every-power-of-two-in-period-three}**Every power of two in period three.** For $k=2^a$, $a\ge1$, let $R=\prod_{u\in U}D_3(\zeta_k^u)\in\mathbb Z$. Reduction modulo $3$ gives $D_3(Z)\equiv1-Z$, hence $R\equiv\Phi_k(1)=2\pmod3$. Also $D_3(Z)\equiv Z^2\pmod2$, so $R$ is odd. For $k>2$ it is positive because its factors occur in nonreal-conjugate pairs (nonvanishing follows from the congruence modulo three). It is a nonsquare in $K$: a positive odd rational integer becoming square in a $2$-power cyclotomic field must be a rational square, since its only possible quadratic subfields are among $\mathbb Q(i),\mathbb Q(\sqrt2),\mathbb Q(\sqrt{-2})$. At $k=2$, $K=\mathbb Q$ and the congruence modulo three suffices.

A relation between the conjugate square classes would give a nonzero $U$-invariant subspace in the regular module $\mathbb F_2[U]$ consisting of relations. Any nonzero finite module for a $2$-group in characteristic two contains a nonzero invariant: act on its odd number of nonzero vectors and count orbits modulo two. The only nonzero invariant in the regular module is the sum of all basis vectors. Its image is the nonsquare $R$, a contradiction. Thus the classes are independent. The cubic fibers are irreducible, and their nonsquare discriminants force group $S_3$. The criterion proves the exact group at every power of two.

[]{#proof-moduli--seven-further-infinite-towers}**Seven further infinite towers.** The same full period-three group holds for every $k=2^a m\ge2$, $a\ge0$, with $m\mid255=3\cdot5\cdot17$. The cases $a=0$ are among the finite certificates below. At $a\ge1$ the group $U$ is still a $2$-group. Put $P_0=D_3$, and if $P_i(X)=E(X^2)+XO(X^2)$ set $P_{i+1}(X)=E(X)^2-XO(X)^2$. For $i=a-1$ the rational norm equals $\operatorname{Res}(\Phi_{2m},P_i)$: the $2^i$th power map takes primitive $k$th roots onto primitive $2m$th roots, with every $2^i$th root in each fiber primitive of order $k$. A modular recurrence gives the following certificates; the periods apply after the indicated initial segment.

| Odd part $m$ | Primes detecting a nonsquare norm | Initial steps | Common character period |
|---:|---|---:|---:|
| 3 | 7, 11 | 2 | 1 |
| 5 | 13, 79, 19 | 5 | 12 |
| 15 | 13, 29 | 2 | 3 |
| 17 | 13, 19, 7 | 4 | 3 |
| 51 | 13, 19 | 4 | 3 |
| 85 | 13, 73, 19 | 4 | 18 |
| 255 | 13, 29 | 4 | 3 |

For each index at least one listed prime gives a quadratic nonresidue. The same recurrence modulo the prime divisors of $m$ gives a nonzero norm in every case except $m=5$, $a=1$, already certified at $k=10$. The norm is odd since $D_3(X)\equiv X^2\pmod2$, and positive by conjugation. If its square root belonged to $K$, its quadratic subfield could ramify only at primes dividing $2m$. Its positive, odd, coprime-to-$m$ squarefree part would then be $1$. This contradicts the detected nonresidue. Consequently the norm remains nonsquare in $K$, proving independence and the asserted groups. The small residue lists and the complete recurrence are included with the finite certificates.

[]{#proof-moduli--finite-certificates-in-periods-three-and-four}**Finite certificates in periods three and four.** For every $2\le k\le1000$, both groups are the displayed full groups. Here are the checks needed to reproduce each finite proof. For $p\equiv1\pmod k$ and a residue $z$ of exact order $k$, map $\zeta_k\mapsto z^b$ for every $b\in U$. Evaluate the vector of quadratic characters of $D_m(z^{ab})$ over $a\in U$, taking only places where none vanish. Replace nonsquare by $1$ and square by $0$. Gaussian elimination of these rows over $\mathbb F_2$ gives rank $\varphi(k)$ for every listed $k$ and each period. This certifies independence: a square relation in $K$ would reduce to a square at every such place, giving a vector annihilated by all the rows. For example at period four and $k=3$, the two discriminants modulo $13$ at $z=3,9$ are $4,7$, one square and one nonsquare. Interchanging the roots gives the other character row. The witnesses $(p,z)=(7,4),(13,9),(19,7)$ give cycle types $(5,1),(6),(3,2,1)$ and therefore the full group $S_6^2\rtimes C_2$. At period three and $k=2$, $D_3(-1)=-1675$ is a nonsquare modulo three, proving the group $S_3$.

For period four we also certify the full group of each individual sextic independently of the preprint. At unramified split primes the single fiber has squarefree factorization patterns $(6)$, $(5,1)$, and either $(3,2,1)$ or $(2,1,1,1,1)$. The corresponding Frobenius elements imply transitivity, primitivity and a transposition, respectively. A $5$-cycle rules out both systems of nontrivial blocks in degree six. A primitive group with a transposition is symmetric, since the graph of its conjugate transpositions is connected. All conjugate sextics have the same group. The files accompanying the catalogue give the exact primes, residues and ranks for each period. Their independent replay requires only integer arithmetic; for the sextic cycles it uses $\gcd(H,T^{p^j}-T)$ in degrees $1$ through $6$.

[]{#proof-moduli--published-and-claimed-ranges}**Published and claimed ranges.** In 2025 Koizumi et al. proved irreducibility at every multiplier order in period three and in infinite subfamilies of higher periods. Their Theorem 1.4 gives the following precise implication. If $k\ge2$, $p\nmid k$ is prime and $\Delta_{mk,m}(C/4)$ is irreducible modulo $p$, then $\Delta_{mkp^e,m}$ is irreducible over $\mathbb Q$ for every $e\ge1$. In a preprint deposited 25 August 2026, Dongsheng Wei claims that every period-four delta factor is irreducible, that every associated sextic for primitive multiplier $z\ne1$ contains $A_6$ in its splitting group over $\mathbb Q(z)$, and that each fixed higher quadratic period has at most finitely many exceptional multiplier orders. The general conjecture quantifies over all orders and all periods.

[Koizumi, Murakami, Sano and Takehira, Theorems 1.2 and 1.4, §2](https://doi.org/10.4064/aa241008-26-9) · [Full text with normalization formulas](https://arxiv.org/html/2408.04850v2) · [Wei, 2026 preprint, Theorems 1.1–1.4 and Corollary 1.5](https://doi.org/10.5281/zenodo.22093057)


### An infinite family of full period-four groups {#proof-moduli--an-infinite-family-of-full-period-four-groups}


For all sufficiently large $k$ whose odd part divides $255$, the full group in period four is $S_6^{\varphi(k)}\rtimes(\mathbb Z/k)^\times$. This assertion has no effective threshold here. The following proof uses a published cyclotomic specialization theorem.

First the splitting field of $H_{4,z}$ is a regular $S_6$-extension of $\mathbb Q(z)$. The degree-six rational multiplier map from the $T$-line has connected source, poles of orders four and two, and six distinct simple finite branch points. Indeed $D_4$ is squarefree (its reduction modulo $5$ is squarefree, verified by Euclidean division), and its nonzero constant term excludes $z=0$ as a branch point. At a simple zero of the discriminant the local inertia is a transposition. The geometric monodromy is generated by those transpositions since the loop at infinity is their inverse product. A transitive group generated by transpositions is symmetric. After any power substitution $z=w^b$, $b\ge1$, the geometric group stays $S_6$: a nontrivial intersection with the cyclic power cover would be an abelian quotient of $S_6$, hence the sign quadratic, which ramifies at the zeros of $D_4$, away from $0,\infty$.

Choose a primitive element for the generic splitting field, clearing denominators so its minimal polynomial over $\mathbb Q(z)$ is monic over $\mathbb Q[z]$. It remains irreducible after every power substitution even over $\overline{\mathbb Q}(w)$. Ferretti–Zannier, Proposition 3.1, applied in one variable, gives irreducibility over $\mathbb Q^{\rm ab}$ at all but finitely many roots of unity. Away from the finitely many poles or collisions in specializing its expression in the six roots, the specialized primitive element is in the specialized splitting field. Its degree $720$ proves full $S_6$ for those sextics. In particular every individual fiber has group $S_6$ over $K$ for all sufficiently large orders. Wei’s 2026 preprint also states this eventual individual-fiber result. Transitivity in each fiber and the transitive cyclotomic action on the fibers also give irreducibility of the full period-four delta factor at every sufficiently large order, with no restriction on its odd part.

It remains to prove simultaneous independence for every $k=2^j$, $j\ge1$. Put $R=\prod_{a\in U}D_4(\zeta_k^a)$, positive at $k>2$ by conjugation. For $k\ge8$ the $2$-adic valuation of $R$ is exactly two. At the unique place of $K$ over two, $1-\zeta_k$ has valuation one, $2$ has valuation $\varphi(k)>2$, and $D_4(Z)\equiv Z^3(Z+1)^2\pmod2$. Hence $D_4(\zeta_k)$ has valuation two, and the residue degree there is one. As in period three, a positive rational integer of even $2$-adic valuation can become a square in $K$ only if it is already a rational square. For $k=2,4$ the same implication for positive integers follows from $K=\mathbb Q$ or $\mathbb Q(i)$.

To prove $R$ nonsquare for all $j$, six small odd primes suffice. Start modulo $p$ with $P_0=D_4/16$; this scaling changes all norms by squares. For $P_i(Z)=E_i(Z^2)+ZO_i(Z^2)$ form $P_{i+1}(Z)=E_i(Z)^2-ZO_i(Z)^2$. Then $P_i(-1)$ is the product of $D_4(\xi)/16$ over $\xi^{2^i}=-1$. Use $i=j-1$. The following table gives the preperiod and period of the coefficient tuples and the period of the quadratic characters thereafter.

| $p$ | Tuple preperiod | Tuple period | Character period |
|---|---:|---:|---:|
| 7 | 2 | 6 | 1 |
| 13 | 2 | 60 | 60 |
| 31 | 1 | 20 | 20 |
| 73 | 4 | 180 | 180 |
| 379 | 0 | 36 | 36 |
| 991 | 6 | 60 | 60 |

For each $i=0,\ldots,185$, at least one of the six values $P_i(-1)$ has quadratic character $-1$; from $i=6$ this pattern repeats every $180$ steps. The companion provides the prime witness for each residue and a short integer-arithmetic check which reproduces the tuples, their first repetitions and all characters. This proves $R$ nonsquare at every power of two. Our regular-module argument therefore proves independence for all of them, and the generic specialization theorem proves the full product group for all sufficiently large powers of two. If one invokes Wei's preprint Theorem 1.3, every sextic fiber contains $A_6$, so independence forces full $S_6$ per fiber and the product formula holds at **every** power of two. The finite group certificates through $k=1000$ are independent of that preprint.

For the seven additional odd parts $m\mid255$, $m>1$, the same argument uses $\operatorname{Res}(\Phi_{2m},P_{a-1})$ at $k=2^a m$, $a\ge1$. Here $P_0=D_4/16$ is used modulo odd primes only. The unscaled norm is odd: in characteristic two a primitive $k$th root reduces to a root of order $m>1$, and $D_4(Z)\equiv Z^3(Z+1)^2$ is nonzero there. The modular recurrences give the following covering certificates.

| $m$ | Primes detecting a nonsquare norm | Initial steps | Common character period |
|---:|---|---:|---:|
| 3 | 17, 227, 11, 83, 379, 31, 761, 73, 509 | 5 | 2,520 |
| 5 | 3 | 2 | 1 |
| 15 | 379, 1481, 11 | 3 | 36 |
| 17 | 7, 83, 13, 991 | 6 | 60 |
| 51 | 379, 1481, 11, 137 | 5 | 72 |
| 85 | 991, 73, 1481, 83, 11, 31 | 6 | 180 |
| 255 | 7, 13, 31, 991 | 6 | 60 |

The only nontrivial common factor of the norm with $m$ occurs for $m=17$, $a=4$, i.e. $k=272$, whose square classes are independently certified by the split-prime test. The positive, odd, coprime norms in the other cases remain nonsquares in $K$ by the same ramification argument as in period three. This proves the unrestricted sign independence in all eight towers. The sextic product formula is unconditional for all sufficiently large $k$ in these towers and for every $2\le k\le1000$. Combining the independent signs with Wei's preprint Theorem 1.3 makes the product formula valid for every $k\ge2$ in all eight towers.

[Ferretti and Zannier, Proposition 3.1](https://doi.org/10.2422/2036-2145.2007.3.05)


## Lattès dynatomic polynomials {#proof-moduli--lattes-dynatomic-polynomials}


Let $E:y^2=x^3+Ax+B$ over $F=\mathbb Q(A,B)$, with $A,B$ independent. For $d\ge2$, the multiplication Lattès map $L_d$ satisfies $L_d(x(P))=x([d]P)$. Its monic finite period-$n$ polynomial has roots of exact period $n$, omitting infinity in period one. These are the formal-period points too: the multiplier is $\pm d^n$ away from the branch locus of $x$, and $d^{2n}$ at a periodic branch point, as follows by using $x$ as the quotient by $\{\pm1\}$.

For $N\ge2$ define $o_N^\pm(d)$ as the least $j\ge1$ with $d^j\equiv\pm1\pmod N$, where it exists. Then the distinct irreducible factors are precisely the primitive division polynomials $D_{E,N}$ for $o_N^\pm(d)=n$. Indeed $x([d]^nP)=x(P)$ says $[d^n]P=\pm P$. Consequently $N$ divides $d^n-1$ or $d^n+1$ and the first such exponent gives the period. For the generic cubic each $D_{E,N}$ is irreducible with group $\mathrm{GL}_2(\mathbb Z/N)/\{\pm I\}$. To see the image, order the three roots of the generic cubic. Their splitting field is a rational field in $u=e_2-e_1$ and $\lambda=(e_3-e_1)/u$ with Galois group $S_3$ over $F$. In the coordinate $(x-e_1)/u$ the curve is a quadratic twist of the Legendre family, which induces the same action modulo sign. The Legendre calculation above gives the complete odd-level image. At even level the $x$-torsion field contains the three two-torsion abscissae, and the available $S_3$ on them fills the missing reduction modulo two.

The full finite period polynomial is irreducible exactly for $(d,n)=(2,1)$ and $(2,2)$; the factors there have levels $3$ and $5$ respectively. For $n=1$, both $d-1$ and $d+1$ are active as soon as $d\ge3$. For $n\ge2$ the larger level $d^n+1$ is always active. The smaller level $d^n-1$ exceeds $d^{n-1}+1$ except at $(2,2)$ and is therefore active in all other cases. Direct examination of the divisors gives the asserted two exceptions.

Let $M$ be the least common multiple of all active levels. The splitting group of the full polynomial over $F$ is
$$\mathrm{GL}_2(\mathbb Z/M)\Big/\{uI:u\equiv\pm1\pmod N\text{ for every active }N\}.$$
Indeed each individual root action has kernel a common sign modulo its level. The congruences for every active level imply scalarity modulo their least common multiple. With algebraically closed constants one intersects the numerator and denominator with $\mathrm{SL}_2(\mathbb Z/M)$.

[Milnor, *On Lattès maps*, §§3–5](https://people.math.harvard.edu/~demarco/Math295/Milnor_Lattes.pdf) · [Legendre monodromy](https://doi.org/10.5802/aif.3783)


## Three Weber polynomials {#proof-moduli--three-weber-polynomials}


[]{#proof-moduli--the-generic-weber-modular-equation}**The generic Weber modular equation.** For transcendental $J$, the polynomial
$$W(X)=(X^{24}-16)^3-JX^{24}$$
is irreducible over both $\mathbb Q(J)$ and $\overline{\mathbb Q}(J)$. Indeed the rational function $(X^{24}-16)^3/X^{24}$ has degree $72$. Here is a concrete description of the arithmetic group on the $72$ roots. Write $\zeta=\zeta_{24}$, $a\in(\mathbb Z/24)^\times$, $b_i\in\mathbb Z/24$ and $\pi\in S_3$. On pairs $(i,j)\in\{1,2,3\}\times\mathbb Z/24$ the full group acts by
$$(i,j)\longmapsto(\pi(i),aj+b_i),\qquad
b_1\equiv b_2\equiv b_3\pmod3,\quad \zeta^{b_1+b_2+b_3}=\left(\frac{2}{a}\right).$$
Here $(2/a)=1$ for $a\equiv\pm1\pmod8$ and $-1$ otherwise. The order is $9,216$. Geometrically one imposes $a=1$, giving $(C_{24}\times C_8)\rtimes S_3$ of order $1,152$.

To prove this, set $U=X^{24}$. The three roots of $(U-16)^3-JU$ are
$$U_1=\frac{16}{\lambda(1-\lambda)},\qquad
U_2=\frac{-16\lambda^2}{1-\lambda},\qquad
U_3=\frac{-16(1-\lambda)^2}{\lambda},$$
where $J=256(1-\lambda+\lambda^2)^3/(\lambda^2(1-\lambda)^2)$. The six anharmonic transformations of $\lambda$ permute the three roots faithfully, proving that their splitting field over $\mathbb Q(J)$ is $\mathbb Q(\lambda)$. Their product is $2^{12}$. The splitting field of this degree-$72$ polynomial contains $\zeta$ by taking ratios of roots above the same $U_i$. Choose $r_i^{24}=U_i$ with $r_1r_2r_3=\sqrt2$ and $r_2^8=-\lambda r_1^8$. This is possible since $(U_2/U_1)=(-\lambda)^3$; change the phase of $r_2$ and then determine $r_3$. It gives $r_3^8=(\lambda-1)r_1^8$.

Over $\mathbb Q(\zeta,\lambda)$ the three Kummer classes generate a group of order at least $192$. Indeed the first two valuation vectors at $\lambda=0,1$ are $(-1,-1)$ and $(2,-1)$; their integer lattice has elementary divisors $1,3$ and hence image of order $24\cdot8$ modulo $24$. For the upper bound, send $r_i\mapsto\zeta^{b_i}r_{\pi(i)}$ and $\zeta\mapsto\zeta^a$. Put $(s_1,s_2,s_3)=(1,-\lambda,\lambda-1)$. Then $U_j/U_i=(s_j/s_i)^3$. The permutation $\pi$ induces $\lambda\mapsto-s_{\pi(2)}/s_{\pi(1)}$ on the rational splitting field; this equality follows either from the anharmonic transformations or by taking cubes of rational functions, where the only rational cube root of unity is $1$. Thus $s_i$ goes to $s_{\pi(i)}/s_{\pi(1)}$. Applying the automorphism to $r_i^8=s_i r_1^8$ forces all $b_i$ congruent modulo three. Applying it to the product $\sqrt2$ forces the displayed sign, since $\sqrt2=\zeta^3+\zeta^{-3}$. For fixed $a,\pi$ there are exactly $192$ allowed shift triples. The lower bound and the base degree $[\mathbb Q(\zeta,\lambda):\mathbb Q(J)]=8\cdot6$ give equality. The same proof over algebraically closed constants gives the geometric group and its splitting over $S_3$ by taking zero shifts.

[]{#proof-moduli--weber-singular-moduli}**Weber singular moduli.** For a negative quadratic-order discriminant $D\equiv1\pmod8$ with $3\nmid D$, use Yui and Zagier's normalized principal-class invariant $f_D$ and Weber polynomial $W_D$. If $j_D$ is the principal singular modulus, their §1 Proposition gives $f_D\in\mathbb Q(j_D)$, and $j_D=(f_D^{24}-16)^3/f_D^{24}$ gives the reverse inclusion. Thus $W_D$ has class-number degree and the same splitting field as the Hilbert class polynomial of the order. Let $C=\mathrm{Pic}(\mathcal O_D)$. Over $K=\mathbb Q(\sqrt D)$ the group is $C$ acting regularly. Over $\mathbb Q$ it is the permutation group generated by translations of $C$ and inversion, namely $C\rtimes C_2$ if $C$ has an element of order greater than two and $C$ otherwise. The proof uses the principal invariant and does not need a choice of signs for every class representative.

[]{#proof-moduli--weber-values-of-division-points}**Weber values of division points.** Let $H$ be the Hilbert class field of an imaginary quadratic $K$ and $\mathfrak m$ a proper nonzero ideal of $\mathcal O_K$. On the CM curve with complex period lattice $\mathcal O_K$, use the normalized Weber function $h$ of Jung, Koo and Shin. It identifies exactly the orbits of the curve's automorphism units. The monic polynomial of the distinct $h(P)$ for generators of the $\mathcal O_K$-module $E[\mathfrak m]$ is irreducible over $H$. Its splitting field is the ray class field $K_{\mathfrak m}$ and its group acts regularly as $(\mathcal O_K/\mathfrak m)^\times/\operatorname{im}(\mathcal O_K^\times)$. Indeed Proposition 3.1(ii) states that any one such value generates $K_{\mathfrak m}$ over $H$ and that all are conjugate. The ray class exact sequence gives this relative group, including levels at which some units coincide modulo $\mathfrak m$.

[Yui and Zagier, §1, Proposition and Weber equation](https://doi.org/10.1090/S0025-5718-97-00854-5) · [Jung, Koo and Shin, Proposition 3.1(ii)](https://doi.org/10.1515/math-2022-0502)


## The Hesse pencil and the Hessian map {#proof-moduli--the-hesse-pencil-and-the-hessian-map}


The Hesse pencil $x^3+y^3+z^3-3txyz=0$ has
$$j(t)=27t^3(t^3+8)^3/(t^3-1)^3.$$
The generic parameter polynomial obtained by clearing the denominator of $j(X)-J$ is irreducible of degree $12$. Its deck transformations include $X\mapsto\omega X$ for $\omega^3=1$, $\omega\ne1$, and $X\mapsto(X+2)/(X-1)$, as one checks by substitution. They act on the four poles $\infty,1,\omega,\omega^2$ as a 3-cycle and a double transposition. These generate $A_4$; the degree bound gives exactly that geometric group in its regular action. The splitting field over $\mathbb Q(J)$ is $\mathbb Q(\omega,t)$, since both $t$ and $\omega t$ are roots. Complex conjugation acts on the poles as a transposition, inducing the outer automorphism, so the arithmetic group is $S_4$ in a degree-$12$ action.

The Hessian of the pencil induces two rational maps, each of degree three. On the Hesse parameter it is $L(t)=(4-t^3)/(3t^2)$. On the normalized invariant $z=j/1728$ it is $H(z)=(4-z)^3/(27z^2)$. Both finite exact-period polynomials are reducible over $\mathbb Q$ for **every** period. We give the irreducible blocks and the exact group as an explicit action on a finite module.

Put $K=\mathbb Q(\omega)$, $O=\mathbb Z[\omega]$, $\alpha=1+2\omega$ and $E:y^2=x^3-1$. Its CM multiplication by $\alpha$, up to the sign that disappears under $x$, induces $L$ on $x$ and $H$ on $x^3$. The degree-three endomorphism and the quotient maps are given in Mula–Pintore–Taufer, Theorem 3.19; the normalizations above also follow from $H(x^3)=L(x)^3$. The two quotient groups on torsion are $V=\{\pm1\}$ for $L$ and $V=O^\times=\mu_6$ for $H$. Thus an ideal $\mathfrak a\ne O$ contributes exactly when it divides some $(\alpha^n-v)$, $v\in V$, and $n$ is the **first** positive exponent with this property. Take the least common multiple $\mathfrak M$ of the contributing ideals. Periodic vertices are simple: a local coordinate at a point with stabilizer of order $e$ on the torus is the $e$th power of a uniformizer, so the complex multiplier of an $n$-cycle has absolute value $|\alpha|^{en}>1$.

Form the finite set $S$ of elements of $\mathfrak M^{-1}/O$ whose annihilator is a contributing ideal, modulo multiplication by $V$. For $H$, let $U=(O/\mathfrak M)^\times$. For $L$, let $U$ be the image in $(O/\mathfrak M)^\times$ of those units modulo $\mathrm{lcm}((2),\mathfrak M)$ congruent to $1$ modulo $2$. Then the exact splitting group over $\mathbb Q$ is the subgroup of $\mathrm{Sym}(S)$ generated by
$$[w]\longmapsto[uw]\quad(u\in U),\qquad [w]\longmapsto[\overline w].$$
This is a finite presentation by explicit permutations for each $n$; their orbits are the irreducible factors. Over $K$ omit conjugation. For $H$ each ideal contributes one irreducible factor over $K$ of degree $|(O/\mathfrak a)^\times/\mathrm{im}(\mu_6)|$; over $\mathbb Q$ one combines conjugate ideals.

Indeed $K$ has class number one, and $x^3$ is a rational multiple of the normalized Weber function on this rational model. CM reciprocity gives the entire unit action modulo $\mu_6$ at each level simultaneously, by applying it at the common multiple. For the quotient by $\{\pm1\}$ use the level $B=\mathrm{lcm}((2),\mathfrak M)$. All three nonzero two-torsion points are $K$-rational, with abscissae $1,\omega,\omega^2$. The actual torsion image is contained in $U_1=\ker((O/B)^\times\to(O/2)^\times)$, and maps onto $(O/B)^\times/\mathrm{im}(\mu_6)$ by the same Weber theorem. Reduction maps $\mu_6$ onto $(O/2)^\times\simeq\mathbb F_4^\times$ with kernel $\{\pm1\}$. Hence $U_1$ modulo signs is the entire image on $x$-coordinates. For conjugation, use a complex period lattice homothetic to $O$; the homothety can be chosen so that $1/2$ maps to the real two-torsion point. Conjugation then acts on this lattice by ordinary conjugation times a unit equal to $1$ modulo $2$, hence a sign. Both quotients discard that sign.

To prove reducibility for $H$ when $n\ge3$, all six ideals $(\alpha^n-u)$, $u\in\mu_6$, have first exponent $n$. Indeed $3^{n/2}-1>3^{(n-1)/2}+1$ at $n\ge3$, so none of their norms can divide the smaller norm of any earlier candidate. There are at least two different norms: for real $\alpha^n$ take $u=1,-1$; for imaginary $\alpha^n$ take $u=\omega,\bar\omega$. Ideals of different norms cannot be conjugate. At $n=1$ the fixed polynomial has factors $z-1$ and $7z^2+4z+16$. At $n=2$ the exact-period polynomial has factors $z^2-20z-8$ and $13z^4-52z^3+1536z^2-1024z+256$, by direct substitution.

For $L$, the ideal $(\alpha^n-1)$ is divisible by $2$. It contributes at $n\ge3$ by the same norm bound and at $n=2$ because it is $(4)$. For each such even ideal its primitive generators carry three nonzero residue labels at $2$. More explicitly, fix a generator of the principal ideal $\mathfrak a=(a)$ and label $w=b/a$ by $b\bmod2$. The $K$-action fixes each label and the signs have trivial reduction modulo $2$. Thus this subset has at least three $K$-orbits. A rational orbit can combine at most two $K$-orbits, proving rational reducibility. At $n=1$, $L(t)=t$ is $t^3=1$. Independent rational factorizations verify the ideal-orbit degrees on both maps for all $n\le6$, accounting for 2,082 exact-period roots.

[Kettinger, §§2–3](https://doi.org/10.1016/j.jaca.2026.100043) · [Mula, Pintore and Taufer, Theorem 3.19 and Corollary 3.20](https://doi.org/10.1090/mcom/4277) · [Jung, Koo and Shin, Proposition 3.1(ii)](https://doi.org/10.1515/math-2022-0502)


## Klein's tetrahedral and octahedral equations {#proof-moduli--klein-s-tetrahedral-and-octahedral-equations}


Write $A=X^{12}-33X^8-33X^4+1$, $B=X(X^4-1)$ and $C=X^8+14X^4+1$. The tetrahedral equation $A-tB^2$ and the octahedral equation $C^3-tB^4$ are irreducible over $\mathbb Q(t)$ and $\overline{\mathbb Q}(t)$, of degrees $12$ and $24$. Both assertions follow from the degrees of the rational functions $A/B^2$ and $C^3/B^4$.

For the tetrahedral function the maps $X\mapsto-X$, $X\mapsto1/X$ and $T:X\mapsto(X+i)/(X-i)$ preserve its value by substitution. The first two generate a Klein four group; conjugation by $T$ of order three cycles its three involutions, giving $A_4$. For the octahedral function the symmetries $X\mapsto iX$ and $X\mapsto(X+1)/(X-1)$ preserve its value. The orbit of zero is all six poles $0,\infty,\pm1,\pm i$, and its stabilizer contains the four rotations $X\mapsto i^a X$. The resulting group has order $24$ by the degree bound. The six poles are the vertices of a regular octahedron on the Riemann sphere; both fractional linear maps are rotations, and the rotation group acts faithfully on the four pairs of opposite faces as $S_4$. Both geometric actions are regular.

The respective splitting fields over $\mathbb Q(t)$ are $\mathbb Q(i,X)$. In the tetrahedral case one recovers $i=X(T(X)-1)/(T(X)+1)$; in the octahedral case one recovers it from $iX$ and $X$. In the first case conjugation fixes each element of the rational Klein four. An automorphism of $A_4$ with this property is inner by an element of that four group: its image in $\mathrm{Aut}(A_4)\cong S_4$ lies in the centralizer of the four group, which is itself. In the second case every automorphism of $S_4$ is inner. The conjugating element in either centerless group has square one because complex conjugation has order two. Composing the field conjugation with that inner element gives a central involution outside the geometric group. The arithmetic groups are therefore $A_4\times C_2$ and $S_4\times C_2$. The Hesse pencil above gives a different rational form of the tetrahedral cover and has arithmetic group $S_4$.

[Klein invariants and their relation, binary tetrahedral and octahedral cases](https://www.claudiastadlmayr.com/documents/Bern-Singularities-of-Algebraic-Surfaces-complete-2026.pdf) · [Gow and McGuire, explicit fixed-field equations](https://arxiv.org/abs/2109.06693)
