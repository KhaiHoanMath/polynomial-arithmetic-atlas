# Arithmetic of truncated binomial expansions

Write $P_{n,r}(X)=\sum_{j=0}^r\binom njX^j$ with $n\ge r+2$. All groups below act on the roots over $\mathbb Q$. Dubickas and Šiurys proved irreducibility for $r\le6$. Filaseta and Moy proved eventual symmetric groups in fixed degree $r\ne6$. In degree six, Juillerat and Rouse and, independently, Klahn and Technau proved that the group is $S_6$ outside a finite exceptional set. No effective height for the last exception is supplied by the Faltings argument. The authors conjecture $S_6$ at every $n\ge11$. [Dubickas–Šiurys, 2017](https://doi.org/10.1007/s12044-016-0325-0) · [Filaseta–Moy, Theorem 1 and §4](https://webpages.leeu.edu/rmoy/files/2018/08/truncatedbinomialgaloisgroup.pdf) · [Klahn–Technau, Theorems 1–2 and attribution following Theorem 2](https://arxiv.org/pdf/2304.12658).

**Results of this review.** In degrees $2,3,4,5$ the group is $S_r$ at every admissible index, with one exception. At $(n,r)=(7,4)$ it is dihedral of order eight. In degree six the group is $S_6$ for $8\le n\le 10^{1{,}000{,}000}$, except at $n=8,10$, where it is $\mathrm{PGL}_2(5)$ on six letters. The finite Diophantine steps use PARI/GP with `thueinit(F,1)`, which requests unconditional certification of the complete Thue solution sets. The accompanying programs and exact inputs reproduce the computations. [PARI/GP, functions thue and thueinit](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Polynomials_and_power_series.html#thueinit).


### The discriminant and the local test {#proof-binomial-arithmetic--the-discriminant-and-the-local-test}


From Lemma 3 of Filaseta and Moy,
$$
\operatorname{disc}(P_{n,r})=(-1)^{r(r-1)/2}[n(n-r)]^{r-1}
\left(\frac{(n-1)\cdots(n-r+1)}{r!}\right)^{r-2}.
$$
Their equation (1) gives the absolute value of the coefficient of $X^i$ in $P_{n,r}(X-1)$ as
$$\frac{\prod_{h=0}^{r}(n-h)}{(n-i)\,i!\,(r-i)!}.$$
If a prime $\ell>r$ occurs to exponent $e$ in $n-j$, with $0<j<r$, the coefficient valuations are $e$ except for a zero at $j$. The Newton polygon has horizontal lengths $j,r-j$ and slopes $-e/j,e/(r-j)$. The denominator of each reduced slope divides the ramification index of a local root field, hence the order of the global group. When the slope denominator equals the segment length, that segment gives a single totally ramified factor over $\mathbb Q_\ell$. For $\ell>r$, the splitting field is tame since its group embeds in $S_r$. A generator of tame inertia then cycles all roots of such a factor. These conclusions use $\ell>r$ throughout. [Filaseta–Moy, equation (1), Lemmas 2–3](https://webpages.leeu.edu/rmoy/files/2018/08/truncatedbinomialgaloisgroup.pdf).


### Quartics and quintics {#proof-binomial-arithmetic--quartics-and-quintics}


The negative discriminants and irreducibility give $S_2$ and $S_3$ immediately. For $r=4,5$, apply the local test with $(j,k)=(1,3),(2,3)$ respectively. A prime $\ell>r$ of exponent prime to three in either $n-j$ or $n-k$ forces $3\mid |G|$. In its absence write $n-j=au^3$, $n-k=bv^3$, where $a,b$ are positive cube-free products of primes at most $r$ and $u,v\ge1$. Thus
$$au^3-bv^3=k-j,\qquad \gcd(a,b)\mid k-j.$$
There are 40 ordered coefficient pairs in degree four and 125 in degree five. For $a=b$ the left side, when positive, is at least seven. Otherwise divide by $\gcd(a,b)$, sort the two coefficients, and interchange $(u,v)$ with $(-v,-u)$ when necessary. The resulting 19 and 62 cubic Thue equations are irreducible because the primitive coefficients are distinct cube-free integers. Solving them with certification gives the following exceptional indices. The prime underneath each index supplies an unramified Frobenius of order divisible by three, except at the starred case, where it supplies a transposition.

| Degree | Indices in increasing order | Corresponding primes |
|---|---|---|
| $4$ | $7^*,9,19$ | $11,11,13$ |
| $5$ | $7,8,11,12,18,27,83,6862$ | $19,5,37,17,23,17,5,23$ |

A transitive quartic group with order divisible by three contains $A_4$ (its order is divisible by twelve). The discriminant square class $n(n-4)=(n-2)^2-4$ lies strictly between consecutive squares for $n\ge6$. At $n=7$ the reciprocal quartic is $X^4+7X^3+21X^2+35X+35$. Its pair-partition resolvent is $T(T^2-21T+105)$, so the group stabilizes a partition and lies in a dihedral group of order eight. Transitivity and a transposition exclude both transitive subgroups of order four. This proves the quartic assertion.

In degree five, transitivity gives a 5-cycle. Its Sylow subgroup cannot be normal, since its normalizer in $S_5$ has order twenty, prime to three. Thus all six Sylow 5-subgroups of $S_5$ occur and their cycles generate $A_5$. The only remaining question is the sign of the group.


### A nonsquare discriminant at every quintic index {#proof-binomial-arithmetic--a-nonsquare-discriminant-at-every-quintic-index}


The discriminant formula makes squareness equivalent to
$$(n-1)(n-2)(n-3)(n-4)=30v^2$$
for an integer $v$. Indeed $\binom{n-1}{4}/5$ differs from the left side divided by $30$ by a rational square. Set $z=(n-2)(n-3)-1$ and $s=2n-5$. Then $z^2-30v^2=1$ and $s^2=4z+5$. Positive Pell solutions satisfy $z+v\sqrt{30}=(11+2\sqrt{30})^k$. This is the fundamental norm-one unit since $v=1$ gives no solution and $v=2$ gives $z=11$.

If $k$ is even, its half-power is $U+V\sqrt{30}$. For odd $k$ it is $U\sqrt6+V\sqrt5$, because $(\sqrt6+\sqrt5)^2=11+2\sqrt{30}$. In the two cases put $(a,b)=(1,30),(6,5)$. Conjugation gives
$$aU^2-bV^2=1,\qquad s^2=8aU^2+1,\qquad (s/U)^2+b(V/U)^2=9a.$$
In particular $\gcd(U,V)=1$. Through the respective rational points $(x_0,y_0)=(3,0),(7,1)$ draw the line $x=x_0+(m/l)(y-y_0)$, with $\gcd(m,l)=1$. Its second intersection with $x^2+by^2=9a$ is $(L/D,Y/D)$, where
$$
D=m^2+bl^2,\quad Y=y_0(m^2-bl^2)-2x_0ml,\quad
L=x_0(bl^2-m^2)-2by_0ml .
$$
The direction $l=0$ and the tangent are included by these homogeneous formulas. Since $V/U=Y/D$ is in lowest terms, $U=D/g$, $V=Y/g$, where $g=\gcd(D,Y)>0$. We also have $s=L/g$. The resultant of $D(m,1)$ and $Y(m,1)$ has absolute value $1080$ in both cases. Since $\gcd(D,l)=1$, the homogeneous resultant identity shows $g\mid1080$. For example, reduce $m/l$ modulo $g$, then apply the ordinary Bézout identity for the resultant.

It remains to solve $aD^2-bY^2=g^2$ for the 32 positive divisors of $1080$. The two explicit binary quartics on the left are
$$
m^4-1020m^2l^2+900l^4,\qquad
m^4+140m^3l-870m^2l^2-700ml^3+25l^4.
$$
Both are irreducible over $\mathbb Q$. Certified Thue enumeration, retaining primitive $(m,l)$ with the stated gcd and integral $s$, gives respectively $|s|=3,7$. The exact forms, resultants, all 64 right-hand sides and final assertions are in the quintic discriminant replay. Since $n\ge7$ requires $s\ge9$, no square discriminant occurs. The quintic group is $S_5$ for every $n\ge7$.


### The sextic exception search {#proof-binomial-arithmetic--the-sextic-exception-search}


**Every sextic group contains a 5-cycle.** If a prime exceeding five occurs to an exponent prime to five in $n-1$ or $n-5$, the two-segment polygon gives a 5-cycle. Otherwise $n-1=au^5$, $n-5=bv^5$, with fifth-power-free $a,b$ supported on $2,3,5$. Solve $au^5-bv^5=4$. Start with the $125^2$ coefficient pairs, require $\gcd(a,b)\mid4$, and discard pairs for which the congruence is insoluble at any modulus in the certificate. The retained 362 ordered pairs give 148 primitive forms and 180 right-hand sides. Equal coefficients give no solution with $u,v>0$ and $u>v$. Each remaining primitive form is irreducible since its coefficient ratio is not a fifth power. Certified enumeration leaves
$$n=9,10,11,13,17,21,25,37,41,55,65,101,325.$$
In this order, the primes $13,13,13,23,41,13,17,13,53,31,23,13,37$ each give a squarefree factorization of shape $(1,5)$. The fifth-power equations and witnesses are recorded in the verification files.

**Which cycle shapes force $S_6$?** Let $H=G\cap A_6$. Its 5-cycle and normality in the transitive $G$ imply that $H$ is transitive: its equal-sized orbits must include one of size at least five. The 5-cycle in a point stabilizer makes $H$ doubly transitive. A subgroup of $A_5$ containing a 5-cycle has order $5,10$ or $60$, by the Sylow argument above and the order-ten normalizer in $A_5$. Thus $|H|=30,60$ or $360$. A normal Sylow 5-subgroup would have a unique fixed point, contradicting transitivity. If $|H|=30$, its six Sylow 5-subgroups use 24 nonidentity elements. The Sylow 3-subgroup must then be normal but cannot act transitively, contradicting primitivity.

If $|H|=60$, a point stabilizer is dihedral of order ten. By counting incidences with its five involutions and using that any involution of $A_6$ fixes two points, $H$ has fifteen involutions. It has ten Sylow 3-subgroups: one is impossible by primitivity, and four would give a transitive conjugation action on four letters whose kernel contains an element of order five. That nontrivial normal kernel would itself be transitive on six letters, of order divisible by thirty, leaving image of order at most two. The twenty elements of order three are fixed-point-free as the point stabilizer has order ten. Together with the 24 elements of order five, this exhausts $H$. In particular $H$ has no single 3-cycle or element of type $(2,4)$. The primitive $G$ cannot contain a transposition in this case, since the graph of conjugate transpositions would be connected and generate $S_6$. Type $(1,2,3)$ is excluded by cubing. This leaves the following seven possible shapes in the proper-group case:
$$1^6,\quad1^2 2^2,\quad 2^3,\quad 3^2,\quad 1^2 4,\quad1\,5,\quad6.$$
Any other shape forces $H=A_6$ and hence $G=S_6$, since its discriminant is negative.

**A local reduction to 16 Pell sequences.** If a prime $\ell\ge7$ has odd valuation in $n-2$ or $n-4$, the two slopes at $j=2$ or $4$ have denominators $2,4$. The common tame inertia generator has type $(2,4)$, hence $G=S_6$. Keeping five in the set of small primes is important. At $n=17$, five divides $n-2$ to odd order, yet modulo five the degree-six polynomial is irreducible and unramified. In particular the exclusion of five in the author manuscript’s §4 calculation cannot be inferred from that local test. For the remaining indices write
$$n-2=au^2,\quad n-4=bv^2,\quad a,b\in\{1,2,3,5,6,10,15,30\},\quad \gcd(a,b)\mid2.$$
With $D=ab$, $X=au$ this becomes $X^2-Dv^2=2a$, $a\mid X$. If $D$ is a square, $a=b$ and $a(u-v)(u+v)=2$ has no positive solution. Otherwise write $\epsilon=S+H_0\sqrt D$ for the least norm-one unit greater than one in $\mathbb Z[\sqrt D]$. Multiplication by $\epsilon^{\pm1}$ preserves integrality and $a\mid X$. Every positive solution is uniquely generated by a seed satisfying
$$\sqrt{2a}\le X_0+v_0\sqrt D<\epsilon\sqrt{2a}.$$
This is equivalent to $0\le v_0<H_0\sqrt{2a}$ and $X_0=\sqrt{2a+Dv_0^2}$, $a\mid X_0$. Direct enumeration produces sixteen seeds.

At exponent $j$ let $(X_j,v_j)$ be the coefficients after multiplication by $\epsilon^j$. Then $n_j=X_j^2/a+2\ge\epsilon^{2j}/2+2$. Since $\epsilon>2$, $j>2{,}000{,}000$ implies $n_j>10^{1{,}000{,}000}$. Modulo any prime $q\ge7$ the recurrence is invertible and periodic. All binomial coefficients through degree six depend only on $n_j\bmod q$. For each tested $q$ the certificate records the period and deletes those exponents whose reduction is squarefree of degree six and has one of the four forbidden cycle shapes. Across all sixteen seeds and $0\le j\le2{,}000{,}000$ only $n=8,10$ remain admissible. The largest prime needed is $263$. Four entire infinite sequences are covered by periodic witnesses, so their conclusion holds without any bound on $j$.

A separate Python replay reconstructs all seeds, tests factor degrees by gcds with $X^{q^i}-X$, and verifies every modular elimination, including the four periodic covers. At $n=8,10$ the exceptional group of order $120$ is the projective action of $\mathrm{PGL}_2(5)$, as a direct PARI group calculation also confirms. The unrestricted conjecture beyond the displayed bound and unbounded classes remains open. [Filaseta–Moy, §4](https://webpages.leeu.edu/rmoy/files/2018/08/truncatedbinomialgaloisgroup.pdf) · [Klahn–Technau, p. 2](https://arxiv.org/pdf/2304.12658).
