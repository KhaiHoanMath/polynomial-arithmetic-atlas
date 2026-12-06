# Brioschi’s quintic

Let
$$B_c(X)=X^5-10cX^3+45c^2X-c^2.$$
This is Brioschi’s one-parameter form of the quintic. Doyle and McMullen describe its relation to the icosahedron in [§5 and the Appendix](https://people.math.harvard.edu/~ctm/papers/home/text/papers/icos/icos.pdf). The proofs and refinements in this chapter are written by **Khai-Hoan Nguyen-Dang**.

**Earlier work and scope.** The integer-parameter conclusion below is already a consequence of Michele Elia’s published nonsolvability result: a reducible quintic has only factors of degree at most four, hence a solvable splitting group; among the nonsolvable transitive quintic groups, the nonsquare discriminant excludes $A_5$. The argument below is an independent proof. The rational stratification, height counts and denominator bounds are supplied with proofs, but their historical priority is not certified. [M. Elia, *Solvable Brioschi quintics over* $\mathbb Q$, *JP J. Algebra Number Theory Appl.* 6(1) (2006), 117–127, publisher abstract](https://www.pphmj.com/abstract/412.htm) · [Issue contents](https://www.pphmj.com/journals/articles/61.htm). Spearman had already parametrized the solvable resolvents in [*Applicable Algebra in Engineering, Communication and Computing* 13 (2003), 447–452](https://doi.org/10.1007/s00200-002-0108-y). The full texts of these two papers were not available for a complete comparison of the finer statements.

**Theorem.** For every nonzero integer $c$, the polynomial $B_c$ is irreducible over $\mathbb Q$ and has splitting group $S_5$. Over $\mathbb Q(c)$ with $c$ transcendental, the group is $S_5$. Over $\overline{\mathbb Q}(c)$ it is $A_5$.

**The five roots.** Put $J=1728-1/c$ and $h(u)=(5-u)(u^2+20)^2$. For $c\ne0$, the substitutions
$$u=5-X^2/c,\qquad X=1/(u^2+20)$$
give mutually inverse correspondences between the roots of $B_c$ and the solutions of $h(u)=1/c$. Thus the fields and the permutations of the roots agree. The degree-five polynomial map $u\mapsto1728-h(u)$ gives an irreducible equation over $\overline{\mathbb Q}(J)$. Its derivative is $5(u^2+20)(u-2)^2$. Above $J=0,1728,\infty$ its ramification partitions are respectively $(3,1,1)$, $(2,2,1)$ and $(5)$. In particular the geometric group contains a $3$-cycle and a $5$-cycle. Since $B'_c=5(X^2-3c)^2$, evaluation at $X^2=3c$ gives
$$\operatorname{disc}(B_c)=5^5c^8(1728c-1)^2.$$
The geometric group lies in $A_5$. Its Sylow $5$-subgroup cannot be normal: the normalizer of a $5$-cycle subgroup in $S_5$ has order $20$. It consequently has all six Sylow $5$-subgroups of $S_5$, whose cycles generate $A_5$. Over $\mathbb Q(c)$ the discriminant is nonsquare, so the group is $S_5$.


### Excluding factors at integral parameters {#proof-brioschi--excluding-factors-at-integral-parameters}


A rational root would give $u=A/B$ in lowest terms with $B>0$ and
$$c=\frac{B^5}{(5B-A)(A^2+20B^2)^2}.$$
The factor $A^2+20B^2$ is coprime to $B$ and exceeds one. Hence this value cannot be an integer.

Suppose instead that two roots of $h(u)=1/c$ form a rational unordered pair. Write $s$ for their sum and $p$ for their product. Dividing their difference of $h$-values by their difference gives
$$p^2-(3s^2-10s+40)p+s^4-5s^3+40s^2-200s+400=0.$$
The case $s=0$ gives $p=20$ and $h=0$, impossible here. The discriminant of this quadratic in $p$ is $5s^2((s-4)^2+20)$. Put $w=(2p-3s^2+10s-40)/s$. The conic $w^2=5(s-4)^2+100$ has the parametrization
$$s=4+\frac{20t}{5-t^2},\quad w=\frac{10(5+t^2)}{5-t^2},\quad
p=\frac{3s^2-10s+40+sw}{2},\qquad t\in\mathbb P^1(\mathbb Q).$$
It comes from the line through $(4,10)$ of slope $t$ and includes the other point over $s=4$ at $t=\infty$. Reduction of $h(u)$ modulo $u^2-su+p$ now gives
$$\frac1c=\frac{64(t^2-5t-5)^2(3t^2+10t+10)(3t^2+10t+35)^2}{(t^2-5)^5}.$$
Conversely these formulas produce a rational quadratic factor whenever the value is finite and the quintic is separable.

Write $t=A/B$ in coprime integers, allowing $(A,B)=(1,0)$. If $c$ is an integer, every prime divisor of $U=3A^2+10AB+10B^2$ divides $H=A^2-5B^2$. Such a prime cannot divide $B$. Modulo it, $U-3H=5B(2A+5B)$. The prime $2$ is impossible since $H=0$ forces $A,B$ odd and then $U$ is odd. For an odd prime other than $5$, the relations $2A=-5B$ and $A^2=5B^2$ imply $5B^2=0$, also impossible. If $5\mid U$, then $5\mid A$, $5\nmid B$ and $v_5(U)=1$. Thus $U=1$ or $5$. The identity $3U=(3A+5B)^2+5B^2$ excludes both: for $B\ne0$ the only remaining possibility would be $U=5$, $|B|=1$ and a square equal to $10$. At $B=0$ one has $U=3$. This excludes every rational pair. A reducible quintic has a factor of degree at most two, so irreducibility follows.


### The six Sylow subgroups {#proof-brioschi--the-six-sylow-subgroups}


For a separable rational specialization set
$$R_J(v)=(v^2+10v+5)^3-Jv.$$
A transitive group on the five roots is contained in the order-$20$ affine group precisely when $R_J$ has a rational root. Here is a proof of the resolvent identification, which is specific to this family. For the general quintic a different sextic with the same group-theoretic purpose is given by [Dummit, Theorem 1](https://site.uvm.edu/ddummit/files/2021/04/Solving_Solvable_Quintics__Math_Comp_57_no195_1991__pp_387_401.pdf).

The five-root cover induces a degree-six cover by permuting the six Sylow $5$-subgroups. A $3$-cycle fixes none of them, a double transposition fixes two, and a $5$-cycle fixes one. For the middle assertion count incidences: each of the six normalizers in $A_5$ has five involutions, and all fifteen involutions are conjugate. The three branch partitions are therefore $(3,3),(2,2,1,1),(5,1)$. The rational function $(v^2+10v+5)^3/v$ has the same partitions, since
$$(v^2+10v+5)^3-1728v=(v^2+4v-1)^2(v^2+22v+125).$$
These fibers exhaust the ramification by Riemann–Hurwitz.

There is a unique isomorphism of the two geometric covers above the $J$-line. To see this, fix $C=(0\,1\,2\,3\,4)$ and the remaining letter $5$. In a branch triple take $AB=C$ with $A$ of type $(3,3)$ and $B$ of type $(2,2,1,1)$. Conjugating by $C$ uniquely arranges $A(5)=0$. Then $A=(5\,0\,a)(b\,d\,e)$; checking the four choices of $a$ and the two orders of its complementary triple gives just $A=(5\,0\,4)(1\,2\,3)$. The centralizer is trivial, since a power of $C$ commuting with $A$ fixes both $5$ and $A(5)$. The branch-triple correspondence gives the asserted isomorphism, and uniqueness descends it to $\mathbb Q$. See [Sijsling and Voight, §1, pp. 76–78](https://doi.org/10.5802/pmb.5). Over any unramified rational fiber, a rational point on this six-sheeted cover therefore means exactly an invariant Sylow subgroup.

If $c\in\mathbb Z\setminus\{0\}$, such a root $v=A/B$ would have $A\ne0$, $B>0$, $\gcd(A,B)=1$, and
$$c=\frac{-AB^5}{(A^2+4AB-B^2)^2(A^2+22AB+125B^2)}.$$
The first quadratic form is coprime to $AB$. It must equal $1$ or $-1$. Hence $(A+2B)^2\le6B^2$ and $|A|<5B$. The second form equals $(A+11B)^2+4B^2>|A|$ and is coprime to $B$, although it must divide $A$. This contradiction excludes a rational root of $R_J$. The transitive quintic group contains all six Sylow subgroups and contains an odd permutation by its discriminant. This proves the theorem.


### Rational specializations {#proof-brioschi--rational-specializations}


For $c\in\mathbb Q\setminus\{0,1/1728\}$ the preceding argument gives an exact test. A linear factor is equivalent to a value $c=1/h(u)$ with $u\in\mathbb Q$. A rational pair is equivalent to a value of the conic parametrization above. In the absence of both, the group is $S_5$ unless $R_J$ has a rational root, when it is $C_5\rtimes C_4$. Indeed an odd permutation in the affine group on five letters must have a multiplier generating $\mathbb F_5^\times$.

In the remaining cases the factor degrees and ordinary quartic resolvent finish the determination. The derivative $5(X^2-3c)^2$ shows that the quintic has exactly one real root. With factor degrees $2+3$ the group is $C_2\times S_3$: both discriminants are negative, their product has square class $5$, and the two quadratic fields are distinct. Degrees $1+2+2$ give $C_2^2$ by the same independence. For degrees $1+4$, the quartic has discriminant class $5$. An irreducible cubic resolvent gives $S_4$. If the cubic resolvent is reducible, the group is $C_4$ when the quartic splits into two quadratics over $\mathbb Q(\sqrt5)$ and the dihedral group of order eight when it remains irreducible there. This follows by intersecting each transitive quartic group with $A_4$. Finally $B_0=X^5$, and at $c=1/1728$ the factors are $(24X-1)^3(216X^2+27X+1)$ up to a scalar. The latter has splitting field $\mathbb Q(\sqrt{-15})$.

### How often does each rational group occur? {#proof-brioschi--how-often-does-each-rational-group-occur}


For $c=a/b$ in lowest terms, $b>0$, put $H(c)=\max(|a|,b)$. Omit the two singular parameters. For each row other than $S_5$, the number of distinct parameters with $H(c)\le T$ and the indicated group is bounded above and below by positive constants times the stated power of $T$, for all sufficiently large $T$.

| Degrees of the factors | Group on the five roots | One parameter | Number up to height $T$ |
|:--|:--|--:|:--|
| $5$ | $S_5$ | $-1$ | All but $O(T^{2/5})$ |
| $1+4$ | $S_4$ | $1/1296$ | $\asymp T^{2/5}$ |
| $5$ | $C_5\rtimes C_4$ | $4/53$ | $\asymp T^{1/3}$ |
| $2+3$ | $S_2\times S_3$ | $-1/147$ | $\asymp T^{1/5}$ |
| $1+4$ | $D_8$ (order eight) | $1/6728$ | $\asymp T^{2/15}$ |
| $1+4$ | $C_4$ | $161051/400320064$ | $\asymp T^{1/15}$ |
| $1+2+2$ | $C_2^2$ | $-161051/274663872$ | $\asymp T^{1/15}$ |

Here is a proof of the exponents. Write $L$ for the generic splitting field over $\mathbb Q(c)$. For each displayed proper subgroup $U$, in its indicated embedding, let $X_U$ be the smooth projective curve with function field $L^U$. All six subgroups contain an odd permutation. Their covers are geometrically connected because $A_5U=S_5$. Over $\overline{\mathbb Q}$ they have stabilizer $U\cap A_5$. The degree $e=[S_5:U]$ is respectively $5,6,10,15,30,30$ in table order. Over $\overline{\mathbb Q}$ the $A_5$-Galois closure is a genus-zero curve. Indeed its ramification indices are $2,3,5$, and Riemann–Hurwitz gives $2g-2=60(-2+1/2+2/3+4/5)=-2$. Each $X_U$ is geometrically a quotient of this curve, so it too has genus zero. The rational parameter in the first table for each group supplies a rational point on its curve, by the specialization criterion for a fixed coset. Each $X_U$ is therefore a rational projective line over $\mathbb Q$.

A rational map $R:\mathbb P^1\to\mathbb P^1$ of degree $e$ satisfies $H(R(t))\asymp_R H(t)^e$. To see this, take coprime integral homogeneous numerator and denominator of degree $e$. At a primitive integer pair their common divisor is bounded in terms of the resultant. Before cancellation their maximum absolute value is comparable to $H(t)^e$, by compactness and absence of a common zero. Primitive rational pairs of height at most $Y$ number $\asymp Y^2$ by Möbius inversion. Each image point has at most $e$ inverse images. Thus the rational image of $X_U$ has order of growth $T^{2/e}$. In an unramified fiber, a rational point of $X_U$ means that the specialized group lies in a conjugate of $U$. Every group properly contained in $U$ that can occur occurs in the first table with strictly larger cover degree. Its contribution has smaller order. Subtracting these contributions proves the asserted estimates for the *exact* groups. The examples and group actions can be checked with the accompanying rational factorization, quartic resolvent and permutation certificates.

There is also an asymptotic with a positive leading constant for each proper group. Choose an integral homogeneous parametrization $[A:B]$ of $X_U\to\mathbb P^1$ of degree $e$ with coprime forms, and write $M=|\operatorname{Res}(A,B)|$. Let $\mathcal R$ be the region $\max(|A(x,y)|,|B(x,y)|)\le1$. It is bounded and has a piecewise smooth boundary, because the forms have no common projective zero. For a primitive residue pair $a\bmod M$ (its two entries and $M$ are coprime) put $\delta_a=\gcd(A(a),B(a),M)$. At a primitive lift the actual common divisor of the two values is $\delta_a$: the homogeneous resultant identities bound it by $M$. Möbius inversion and planar lattice-point counting now give
\[
 \#\{c:H(c)\le T,\ G_c\sim U\}
   = C_U T^{2/e}+O_U\!\left(T^{1/e}\log(2T)\right),
\]
where $G_c\sim U$ means conjugacy in $S_5$, and
\[
 C_U=\frac{\operatorname{area}(\mathcal R)}
 {2[N_{S_5}(U):U]M^2\zeta(2)}
 \prod_{p\mid M}(1-p^{-2})^{-1}
 \sum_{a\text{ primitive mod }M}\delta_a^{2/e}>0.
\]
Indeed the primitive pairs in residue $a$ lie in $(\delta_aT)^{1/e}\mathcal R$. Inverting their common divisors $k$ involves only $k$ prime to $M$ and yields the Euler product in this expression. The boundary errors sum to $O(T^{1/e}\log(2T))$; the two signs of a primitive pair represent one point. Over an exact $U$ specialization the rational sheets are the cosets fixed by $U$, of which there are $[N_{S_5}(U):U]$. Each proper subgroup $V<U$ has cover degree at least $2e$, so all smaller strata contribute $O(T^{1/e})$ by the preceding estimates.


### Denominators and an explicit solvable sequence {#proof-brioschi--denominators-and-an-explicit-solvable-sequence}


Let $q=\operatorname{den}(c)$. For a rational parameter with a separable quintic, each of the following bounds has an absolute implied constant.
    
- A rational root implies $|c|\ll q^{1/4}$.
- A rational quadratic factor implies $|c|\ll q^{2/3}$.
- A rational root of the sextic resolvent implies $|c|\ll q^2$.

Consequently all but finitely many parameters of any given denominator have group $S_5$. All three exponents are attained by infinite sequences with the indicated factorization.

For the first bound the denominator in the linear parametrization is already reduced and is at least $400 B^4$. For the second take $M=\max(|A|,|B|)$ in the pair parametrization. The two positive forms $3A^2+10AB+10B^2$ and $3A^2+10AB+35B^2$ are each $\gg M^2$. The remaining squared form $(A^2-5AB-5B^2)^2$ is a nonzero integer. Its roots in $A/B$ are irrational. The homogenized numerator and denominator have no common complex projective zero, as direct substitution of $A/B=\pm\sqrt5$ shows. The resultant bound for cancellation gives $q\gg M^6$; the numerator before reduction is $O(M^{10})$. Thus $|c|\ll q^{2/3}$. For the sextic parametrization the squared form $(A^2+4AB-B^2)^2$ is again at least one. The last factor $(A+11B)^2+4B^2$ is $\gg M^2$. Cancellation divides $125$, because the first form is prime to $AB$ and the last is prime to $B$ with $\gcd(A,A^2+22AB+125B^2)\mid125$. The reduced numerator is $O(M^6)$. This gives $q\gg M^2$ and $|c|\ll q^2$.

For the first exponent take $A=5B-1$, $B\equiv1\pmod{11}$, in the linear parametrization. Then $q\asymp B^4$ and $c\asymp B$. These parameters have $c\equiv 1/1296\pmod{11}$. The reduction at $11$ is squarefree with degrees $1,1,3$, so the group contains a $3$-cycle. The only family in the table with both a rational root and such a cycle is $S_4$.

For the second take $u+v\sqrt5=(161+72\sqrt5)^k$ and put $A=u+5v/3$, $B=2v/3$. Then $3\mid v$ and $A^2-5AB-5B^2=1$, so the pair is primitive. As $k$ grows, $A/B\to(5+3\sqrt5)/2$. Consequently the pair parametrization has denominator of order $B^6$ before and after bounded cancellation, and numerator of order $B^{10}$. Thus $|c|\asymp q^{2/3}$. For large $k$ the first bound excludes a rational root, so the group is $S_2\times S_3$.

For the third exponent take positive integers $u_k,b_k$ defined by $u_k+b_k\sqrt5=(9+4\sqrt5)^k$, and put $A=u_k-2b_k$, $B=b_k$. They are coprime and $A^2+4AB-B^2=1$. Use these $A,B$ in the sextic parametrization. Since $A/B\to\sqrt5-2>0$, it gives $q\asymp B^2$ and $|c|\asymp B^4\asymp q^2$. For all sufficiently large $k$, the first two bounds exclude linear and quadratic factors. These quintics are therefore irreducible, and their rational sextic resolvent root forces group $C_5\rtimes C_4$.

The one-parameter form and the solvable sextic have antecedents in [Doyle–McMullen, Appendix, p. 174](https://people.math.harvard.edu/~ctm/papers/home/text/papers/icos/icos.pdf) and [T. Piezas, “Solvable Brioschi Quintics and the j-function”](https://www.oocities.org/titus_piezas/Brioschi_solvable.html). Piezas also recorded his rational solvability formula in a [2006 correspondence](https://groups.google.com/g/sci.math.research/c/D416pANjSV0); his parameter $n$ is $-3v-27$. The same modular function is visible in [Duke and Tóth, §4, equation (12)](https://www.math.ucla.edu/~wdduke/preprints/splitting.pdf). The specialization bounds and the subgroup counts above are supplied with their own proofs. The script accompanying this chapter checks the subgroup indices, genera and Pell identities.
