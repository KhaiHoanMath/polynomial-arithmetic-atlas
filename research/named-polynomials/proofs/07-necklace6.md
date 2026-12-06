# Strong irreducibility for three-prime necklace families

Write $P_n(X)=\sum_{d\mid n}\mu(d)X^{n/d}$ and let $R_n$ denote its monic nonzero, noncyclotomic part, with multiplicities. All irreducibility statements in this chapter are over $\mathbf Q$.

**New scoped results in these notes — Khai-Hoan Nguyen-Dang.** The chapter proves the strong-irreducibility theorems stated below and supplies the separate finite Galois certificates. The $6p$ proof specializes the sparse-factor method of supplied manuscript 8, makes its prime bound explicit, and closes the finite gap by exact certificates. The other arguments use the cited support-reconstruction and height theorems. No earlier proof of these exact scoped assertions was located in the cited review as of 6 December 2026; historical priority is not certified. The general necklace residual conjecture and the all-prime symmetric-group questions remain open.

**Theorem.** For every prime $p\ge5$, put $P(U)=U^6-U^3-U^2+U$, $H(U,V)=(P(U)-P(V))/(U-V)$, and $e=1$ if $p\equiv5\pmod6$, $e=0$ otherwise. Then

$$P_{6p}(X)=(X^p-X)\Phi_6(X)^e R_{6p}(X),\qquad R_{6p}(X)=H(X^p,X)/\Phi_6(X)^e.$$

The polynomial $R_{6p}(X^s)$ is irreducible over $\mathbb Q$ for **every** $s\ge1$. Its degree before substitution is $d=5p-2e$. In particular $R_n$ is strongly irreducible whenever $\operatorname{rad}(n)=6p$. For every prime $5\le p\le768$, $\operatorname{Gal}(R_{6p})=S_d$ and the whole $P_{6p}$ has group $S_d\times (\mathbb Z/L\mathbb Z)^\times$, with $L=p-1$ if $e=0$ and $L=\mathrm{lcm}(p-1,6)$ otherwise. The all-prime Galois group remains unknown.


### The reciprocal and cyclotomic factors {#proof-necklace6--the-reciprocal-and-cyclotomic-factors}


The Möbius formula gives $P_{6p}=P(X^p)-P(X)$. Write $H^*(U,V)=(UV)^5 H(U^{-1},V^{-1})$. The script `necklace6_fixed.py` verifies over the integers that

$$\operatorname{Res}_V(H,H^*)=-(U-1)^2(U+1)^2(U^2-U+1)A_8(U)A_{36}(U)$$

with the two remaining factors monic irreducible of the indicated degrees. The power sum of the roots of $A_8$ at exponent 15 is $-90$, and for $A_{36}$ at exponent 5 it is $-196$. Since $90>8(7/6)^{15}$ and $196>36(7/6)^5$, each has a conjugate of modulus greater than $7/6$. If $\alpha,\alpha^{-1}$ are roots of $H(X^p,X)$, by symmetry $\operatorname{Res}_V(H,H^*)(\alpha)=0$. Each conjugate $z$ of $\alpha$ satisfies $P(z^p)=P(z)$. For $|z|>1$, taking absolute values bounds $|z|^{6p}$ by seven terms, each at most $|z|^{3p}$, whence $|z|^{3p}\le7$. But $(7/6)^{15}>7$ and $p\ge5$. This excludes both $A_8,A_{36}$. At $1$ and $-1$ we have $P'(\pm1)\ne0$. If $\zeta$ is primitive of order 6, then $P(\zeta)=P(\overline\zeta)=3$ and $P'(\zeta)=10-11\zeta\ne0$. At $p\equiv1\pmod6$ the diagonal value is $P'(\zeta)$. At $p\equiv-1\pmod6$ the numerator has a simple zero there since cancellation in its derivative would imply $p|P'(\bar\zeta)|=|P'(\zeta)|$. The denominator $\zeta^p-\zeta$ is nonzero. This proves exactly the displayed cyclotomic factorization. In particular, for any $s$ the only simultaneous inverse pairs among the roots of $P_{6p}(X^s)$ are roots of unity, since the $s$th powers of such a pair still form an inverse pair.

For clarity, the last sentence also covers inverse pairs consisting of roots of two different factors: if either root belongs to the factor $X^p-X$ after substitution, it is already a root of unity (or zero, which has no inverse). The noncyclotomic part is nonconstant, monic with constant 1, and all its irreducible factors are nonreciprocal.


### Strong irreducibility at primes $p\ge379$ {#proof-necklace6--strong-irreducibility-at-primes-p-ge379}


Fix $s\ge1$, put $N=s(6p-1)$ and $F=(P(X^{sp})-P(X^s))/X^s$. It has eight different terms with coefficients $\pm1$. Suppose it has at least two nonreciprocal irreducible factors counted with multiplicity. No nonreciprocal irreducible factor occurs together with its reversal, by the preceding argument. Reverse a nonempty proper submultiset of those factors, retaining the leading coefficient and constant term. This gives a monic $G\in\mathbb Z[X]$ of degree $N$ with the same constant term, distinct from $F$ and its monic reversal, and

$$GG^\iota=FF^\iota,\qquad A^\iota(X)=A(X^{-1}).$$

Their constant autocorrelation coefficient shows $\sum G_i^2=8$. Thus $G$ has at most eight nonzero terms, at most six of them interior. We lift this identity to several variables. Multiply all exponents by six. Every exponent of $F(X^6)$ is labeled $b+cN$ where for $d\in\{1,2,3,6\}$ we have

| Term | $b$ | $c$ |
|---|---:|---:|
| $X^{6s(d-1)}$ | $6s(d-1)$ | $0$ |
| $X^{6s(pd-1)}$ | $s(d-6)$ | $d$ |

Every first-coordinate difference is bounded by $B=35s$. Endpoints have labels $(0,0),(0,6)$. Write $z$ for the at most six interior exponents of $G(X^6)$. For each equal positive distance between two ordered support positions of $G(X^6)$, impose equality to one representative of that class. If the signed coefficient of that distance in $GG^\iota$ is nonzero, equate the representative to a corresponding difference of two exponents of $F(X^6)$ (such a difference exists by the identity). This is an integer system $Az=b+Nc$ with $|b_i|\le B$. Matching equations have rows that are directed-edge incidence vectors on support vertices with endpoint columns removed. All comparison equations have rows equal to differences of two such incidences, with $b_i=0$. Moving endpoints into $c$ preserves these descriptions. Distances of $F$ that agree as integers already agree in the two coordinates separately, because $N>2B$.

We show $Az=b$ and $Az=c$ are separately consistent. In a minimal dependent set of $r+1$ rows, $r\le6$, choose $r$ independent columns and take the signed maximal minors $w_i$ as integral dependence coefficients. If the dependent set contains $t$ incidence rows, deleting any of its incidence rows leaves $r-t+1$ differences of incidence rows. By multilinearity, the corresponding minor has absolute value at most $2^{r-t+1}$ since all incidence minors are $0,\pm1$. Thus $|w\cdot b|\le t2^{r-t+1}B\le2^6B$, also when $t=0$. Because $w\cdot b+Nw\cdot c=0$ and $N>2^6\cdot35s$ for $p\ge379$, we get $w\cdot b=w\cdot c=0$. Minimal row dependences span the left kernel over $\mathbb Q$, proving consistency.

Choose rational particular solutions $a,c'$ (free coordinates zero) and a rational basis $k_1,\dots,k_h$ of the kernel with identity matrix in the free coordinates. The known integer support realizes $z=a+Nc'+\sum_j t_j k_j$ with integer $t_j$ equal to its free coordinates. Clear all denominators by an integer $D$. Lift position $z_i$ to the Laurent monomial $U^{D a_i}V^{D c'_i}\prod Z_j^{D k_{ji}}$. Lift positions $b+cN$ of $F(X^6)$ to $U^{Db}V^{Dc}$, including the common endpoints. On $U=X,V=X^N,Z_j=X^{t_j}$ the lifted polynomials specialize to $G(X^{6D}),F(X^{6D})$. Distance identities hold at the level of Laurent monomials. Indeed all equal distances within a $G$ class agree, and every class with nonzero coefficient agrees with the corresponding $F$ class. Different integer distance classes cannot merge upon lifting, by specialization. Each zero-coefficient class still sums to zero. The same argument for $F$ uses $N>2B$. This proves $\widetilde G\widetilde G^\iota=\widetilde F\widetilde F^\iota$ in the Laurent ring, with $\iota$ inverting every variable.

Up to a Laurent monomial, $\widetilde F=P((U^sV)^D)-P(U^{6sD})$. After replacing $V$ by $U^{-s}V$ this equals $P(V^D)-P(U^{6sD})$. Its diagonal factor $V^D-U^{6sD}$ has exactly the cyclotomic factors in $V/U^{6s}$ over $\mathbb Q$, all self-reciprocal up to Laurent units. Its other factor $H(V^D,U^{6sD})$ is absolutely irreducible. To see this, the discriminant of $P(U)-T$ in $U$ is

$$46656T^5+34992T^4+72684T^3+46953T^2-5600T-1116.$$

It is squarefree, verified over $\mathbb Q$ by `necklace6_fixed.py`. The finite branch cycles of the degree-six polynomial $P$ are thus transpositions. They generate the transitive geometric monodromy, since the inertia at infinity is their inverse product. A transitive group generated by transpositions is $S_6$. Its stabilizer of one root is transitive on the five others, so the divided difference $H(U,V)$ is absolutely irreducible. At $V=0$ the polynomial $H(U,0)=(U^2-1)(U^3+U-1)$ has simple nonzero roots. It follows from transverse axis intersection that on the function field of $H=0$ there is a valuation with $(v(U),v(V))=(0,1)$ and by symmetry another with $(1,0)$. Over $\mathbb C$, the two classes of $U,V$ therefore generate a free rank-two subgroup modulo $a$th powers for every $a$. By Kummer theory, adjoining any prescribed roots $U^{1/r},V^{1/t}$ gives degree $rt$: apply first the statement for $a=\mathrm{lcm}(r,t)$. Thus $H(U^r,V^t)$ remains absolutely irreducible on the torus, in particular for powers $6sD,D$. It is not reciprocal up to Laurent units, as its Newton polygon is a nondegenerate triangle (the monomials $1,U^{5r},V^{5t}$ give its vertices).

Unique factorization in the rational Laurent polynomial ring now forces $\widetilde G$ to be a unit times $\widetilde F$ or $\widetilde F^\iota$. Each self-inverse factor has its prescribed multiplicity by comparing its doubled multiplicity in the product, while the single non-self-inverse factor can occur on just one side. Specialization, then comparing the two endpoints and the leading coefficient, forces $G=F$ or its monic reversal. The contradiction proves that precisely one irreducible factor is noncyclotomic, with multiplicity one. Since $s$ was arbitrary, this proves the theorem when $p\ge379$.


### Removing the remaining finite range {#proof-necklace6--removing-the-remaining-finite-range}


Let $m$ be squarefree, $k=\omega(m)\ge2$, and suppose $R_m$ is irreducible, with root $\alpha$. This core is nonreciprocal because $P_m/X$ has degree $m-1$ and its second-largest exponent is at most $m/2-1$, while it has at least four terms. The positive exponent below this midpoint has no reflected partner. All cyclotomic factors are self-reciprocal up to sign. If $\alpha=\beta^r$ in $\mathbb Q(\alpha)$, then $\mathbb Q(\beta)=\mathbb Q(\alpha)$ and $\beta$ is a nonreciprocal algebraic integer. Smyth’s nonreciprocal Mahler-measure bound with $\theta$ the positive root of $x^3-x-1$ gives

$$\theta^r\le M(\beta)^r=M(\alpha)=M(R_m)\le M(P_m)\le 2^{k/2}.$$

The last inequality is Jensen’s inequality with the $L^2$ coefficient norm. Capelli’s composition theorem and the binomial irreducibility criterion therefore reduce strong irreducibility to checking $R_m(X^4)$ and the odd primes $r\le k\log 2/(2\log\theta)$. More explicitly, the only obstructions are $\alpha\in\mathbf Q(\alpha)^r$ for a prime $r$, or $\alpha=-4\beta^4$ with $\beta\in\mathbf Q(\alpha)$. See [N. H. Guersenzvaig, §3, Capelli’s Theorems 1–2, and Corollary 4.5](https://arxiv.org/pdf/1303.5333). This is a general reduction whose bound depends on the number of prime divisors. [Smyth’s survey, equation (15)](https://www.maths.ed.ac.uk/~chris/papers/Smyth240707.pdf)

Here $k=3$ and $\theta>13/10$, so only $r=3$ and the fourth-power test remain. The degree $d$ is odd and the constant term 1, hence $\mathrm N(\alpha)=-1$, excluding squares in $\mathbb Q(\alpha)$. It excludes the other obstruction $\alpha=-4\beta^4$ as well: the norm would give $0=2d+4v_2(\mathrm N(\beta))$, impossible at odd $d$. For every small $p$, the certificate gives a good prime $\ell\equiv1\pmod3$ and a monic factor $h$ of $R_{6p}\bmod\ell$ such that $(-1)^{\deg h}h(0)$ is a noncube in $\mathbb F_\ell$. If $\alpha$ were a cube of a field element, its cube root would be integral, and its reduction above this factor at $\ell$ would make this norm a cube. A good prime ensures that its residue field is $\mathbb F_\ell[X]/h$ (Dedekind’s factorization theorem). This excludes cubes. The included certificates establish the required irreducibility and symmetric group for every prime $5\le p\le768$, covering the remaining gap $p\le373$.

To certify $S_d$, intersect possible rational factor degrees obtained as subset sums of the irreducible modular factor degrees at good primes. An intersection consisting of $0,d$ proves transitivity. A hypothetical block size $b$ divides $d$. Each cycle of length $k$ in a block orbit of length $e$ satisfies $e\mid k$ and has accompanying cycles of lengths divisible by $e$ whose total length is $be-k$. Ruling this out for one cycle at one prime excludes $b$. The certificates exclude all proper block sizes and exhibit a Frobenius element with one prime cycle of length $r\le d-3$ and all other cycles of lengths prime to $r$. A power produces a single $r$-cycle, so Jordan’s theorem gives $A_d$. An odd Frobenius gives $S_d$. Finally a recorded prime $\ell\equiv1\pmod L$ has the discriminant of $R_{6p}$ nonsquare modulo $\ell$. Its Frobenius is trivial on $\mathbb Q(\zeta_L)$ and nontrivial on $\mathbb Q(\sqrt{\mathrm{disc}\, R_{6p}})$. This excludes the unique nontrivial abelian subfield of the $S_d$ extension from the cyclotomic intersection. The two fields are linearly disjoint. No all-prime group conclusion follows from this finite test.


## Strong irreducibility at the three-prime necklace indices $10p,14p,22p$ {#proof-necklace6--strong-irreducibility-at-the-three-prime-necklace-indices-10p-14p-22p}


Let $q\in\{5,7,11\}$, let $p>q$ be prime, and write $P(U)=U^{2q}-U^q-U^2+U$. Put
$$H(U,V)=\frac{P(U)-P(V)}{U-V},\qquad S_q=\{k>2:k\mid q-1\}\cup\{6\},\qquad E=\{k\in S_q:p\not\equiv1\pmod k\}.$$
Then the whole polynomial and its core are given exactly by

$$P_{2qp}(X)=(X^p-X)\prod_{k\in E}\Phi_k(X)\,R_{2qp}(X),\qquad R_{2qp}(X)=\frac{H(X^p,X)}{\prod_{k\in E}\Phi_k(X)}.$$

**Theorem.** $R_{2qp}(X^s)$ is irreducible over $\mathbb Q$ for every $s\ge1$. The conclusion extends to all indices whose radical is $2qp$. For every prime $q<p\le127$ its group is $S_d$ and the whole polynomial has group $S_d\times(\mathbb Z/L\mathbb Z)^\times$, where $d=(2q-1)p-\sum_{k\in E}\varphi(k)$ and $L=\mathrm{lcm}(\{p-1\}\cup E)$. The corresponding cases with $p<q$ are included by exchanging the odd primes, or using the $6p$ theorem. The group at unbounded primes remains unresolved.


### A support criterion from unique reconstruction of rulers {#proof-necklace6--a-support-criterion-from-unique-reconstruction-of-rulers}


Suppose the positive divisors of a squarefree $m$ are marks on a line with all their positive differences distinct. Then the product of the nonreciprocal irreducible factors of $P_m/X$ is one strongly irreducible polynomial, with multiplicity one, provided $\omega(m)\ge2$. In particular the whole noncyclotomic residual $R_m$ is strongly irreducible as soon as $P_m/X$ has no reciprocal noncyclotomic factor.

To prove this, fix an integer $s\ge1$, put $F=P_m(X^s)/X^s$ and write $k=2^{\omega(m)}$. Its $k$ coefficients are $\pm1$ and its $\binom{k}{2}$ positive pair distances remain distinct. If $F$ had at least two nonreciprocal irreducible factors counting multiplicity, reverse a submultiset of them, normalizing the factors to remain monic. At least three distinct polynomials result, since an unordered factor pair $A,A^*$ with total multiplicity $a$ has $a+1$ possible distributions and the choices are independent across reversal orbits. Choose such a $G$ distinct from $F$ and its monic reversal. It has the same endpoints, coefficients in $\mathbb Z$, and $GG^\iota=FF^\iota$, with $\iota:X\mapsto X^{-1}$. The constant coefficient gives $\sum G_i^2=k$, so $G$ has at most $k$ terms. Its autocorrelation has $\binom{k}{2}$ nonzero positive lags. Hence $G$ has exactly $k$ nonzero coefficients, each $\pm1$, and all pair distances distinct with the same distance set as $F$. By the Bekir–Golomb ruler theorem the supports coincide up to translation and reversal: the sole cardinality allowing exceptions is six, while $k$ is a power of two. Align the endpoints and orientations. The products of coefficients at each pair agree, because each lag comes from precisely one pair. Thus the signs agree up to an overall sign, and the monic normalization forces $G$ to be $F$ or its monic reversal. This contradiction proves uniqueness. Existence follows because $F$ has more than two terms and its second-largest exponent is below half its degree. Applying the result at $s=1$ gives one nonreciprocal irreducible $A$. The polynomial $A(X^s)$ cannot have reciprocal roots in pairs, since their $s$th powers would be inverse roots of $A$. Its irreducible factors are consequently all nonreciprocal and uniqueness proves its irreducibility. [Bekir–Golomb, IEEE Transactions on Information Theory 53 (2007), 2864–2867](https://doi.org/10.1109/TIT.2007.899468) · [Postpischil–Gilbert, independent proof at 7–12 marks](https://emis.de/ft/52010).

For $m=2qp$, $q\ge5$ and $p>4q$, the marks are $B\cup pB$ with $B=\{1,2,q,2q\}$. The six differences in $B$ are distinct. Their $p$-multiples cannot equal a difference in $B$, and the mixed differences $pa-b$ ($a,b\in B$) are distinct by reduction modulo $p$. The mixed differences exceed all differences of $B$ and are not multiples of $p$. Thus all 28 positive differences are distinct. The same argument works with any finite positive divisor set $B$ having distinct differences when $p>2\max B$.


### Exact exclusion of reciprocal noncyclotomic factors {#proof-necklace6--exact-exclusion-of-reciprocal-noncyclotomic-factors}


For $q=5,7,11$ form $H^*(U,V)=(UV)^{2q-1}H(U^{-1},V^{-1})$. The resultant $\operatorname{Res}_V(H,H^*)$ has degree $2(2q-1)^2$. The table gives its complete factorization up to a nonzero constant using cyclotomic factors and two remaining irreducibles. Each parenthesized triple $(d,j,t)$ records the latter's degree, power-sum exponent, and power sum.

| $q$ | Cyclotomic factors, with multiplicities | Two noncyclotomic irreducibles |
|---|---|---|
| 5 | $\Phi_1^6\Phi_2^6\Phi_4^5\Phi_6^5$ | $(14,21,65)$ and $(116,7,-332)$ |
| 7 | $\Phi_1^6\Phi_2^6\Phi_3^5\Phi_6^5$ | $(22,35,-133)$ and $(284,9,-876)$ |
| 11 | $\Phi_1^{12}\Phi_2^{12}\Phi_5^{11}\Phi_6^{11}\Phi_{10}^{11}$ | $(32,55,-210)$ and $(716,10,-984)$ |

The script `necklace2q_fixed.py` constructs and factors the integer resultants, checks the power sums by Newton identities, and tests $|t|^{7q}>d^{7q}7^j$ by integer arithmetic. If $z,1/z$ were noncyclotomic roots of $H(X^p,X)$, then $z$ would be a root of one of these noncyclotomic irreducibles. Every conjugate $y$ satisfies $P(y^p)=P(y)$. For $|y|>1$ this bounds $|y|^{2qp}$ by seven terms, each at most $|y|^{qp}$, since $p\ge7$. It would follow that $|t|\le d\,7^{j/(qp)}\le d\,7^{j/(7q)}$, contrary to the exact power-sum bound. This excludes noncyclotomic inverse pairs under every power substitution.

For the listed cyclotomic orders $k$, a primitive root $\zeta$ is a root of $H(X^p,X)$ precisely when $p\not\equiv1\pmod k$. Indeed $P(\zeta)=P(\zeta^p)=0$ for $k\mid q-1$, and for the additional order six use $P(X)=(X^q-X)(X^q+X-1)$. At the diagonal $H=P'$, which is nonzero at these roots, as checked in the script by exact remainder modulo $\Phi_k$. In the off-diagonal case the derivative of the numerator cannot vanish: equality $p\zeta^{p-1}P'(\zeta^p)=P'(\zeta)$ would imply $p^{\varphi(k)}=1$ by taking absolute field norms of these nonzero conjugate values. This proves the factorization with the stated multiplicities.

For $q<p\le4q$, exact difference enumeration gives the following exceptions to the 28-distinct-differences test: $p=7,11,13,19$ at $q=5$, $p=13,19$ at $q=7$, and $p=13,23,31,43$ at $q=11$. At every one of them the modular certificate proves that $R_{2qp}$ is irreducible and exhibits a residue noncube. As in the $6p$ case the odd degree and constant term 1 exclude squares and the exceptional $-4$ fourth powers by the norm. The $k=3$ Mahler bound of the $6p$ proof excludes all fifth and higher prime powers in the root field, so Capelli's theorem yields strong irreducibility. This completes the proof for every $p$. The full symmetric and whole-polynomial group claims at $q<p\le127$ use the same exact modular argument and a prime splitting in the cyclotomic field in each case. The portable verifier checks the whole interval.


## A uniform bound for strong irreducibility of necklace residuals {#proof-necklace6--a-uniform-bound-for-strong-irreducibility-of-necklace-residuals}


For squarefree $m\ge2$, write $P_m(Z)=\sum_{d\mid m}\mu(m/d)Z^d$, and write $R_n$ for the monic product, with multiplicity, of the nonzero noncyclotomic irreducible factors of $P_n$. Call the divisor set $A=\{d:d\mid m\}$ a Golomb ruler if all its positive differences are distinct. Set $k=\omega(m)$ and let $r$ be its smallest prime factor.

**Theorem.** If $A$ is a Golomb ruler and the prime $p$ satisfies
$$p>\max\left(2m,\frac{8(m-1)^2\log_2(2^{k+1}-1)}{m-m/r}\right),$$
then $R_{mp}(X^s)$ is irreducible over $\mathbb Q$ for every positive integer $s$. In particular $p>16(k+1)m$ suffices. When $m=2q$ for a prime $q\ge5$, the sharper sufficient bound is $p>64q$. These statements also apply to every index of radical $mp$, since $P_n(X)=P_{\mathrm{rad}(n)}(X^{n/\mathrm{rad}(n)})$. Starting with a single prime and recursively adjoining primes exceeding the bound gives infinitely many examples with exactly $j$ distinct prime factors for every $j\ge2$. Their Galois groups in general remain undetermined.


### A bound for noncyclotomic inverse pairs {#proof-necklace6--a-bound-for-noncyclotomic-inverse-pairs}


Put $P=P_m$, $H(U,V)=(P(U)-P(V))/(U-V)$ and $H^*(U,V)=(UV)^{m-1}H(1/U,1/V)$. We first prove that $\operatorname{Res}_V(H,H^*)$ is a nonzero polynomial of degree at most $2(m-1)^2$. By Lüroth's theorem $\mathbb C(P(z),P(1/z))=\mathbb C(h(z))$ for a rational function $h$. The first generator has just one pole, at $\infty$, and the second just one pole, at $0$. Viewed as functions of $h$, their polar fibers imply $h^{-1}(h(\infty))=\{\infty\}$ and $h^{-1}(h(0))=\{0\}$. The two values are distinct. After a fractional linear change on the target, $h$ has a unique zero at $0$ and unique pole at $\infty$, so $h=cz^d$. If $d>1$, $P$ would be invariant under $z\mapsto\zeta_d z$, contrary to its nonzero linear coefficient $\mu(m)$. Hence $d=1$.

It follows that the map $z\mapsto(P(z),P(1/z))$ is generically one-to-one. A common component of $H,H^*$ in the torus with nonconstant $U$ would give distinct generic points with both functions equal. The diagonal is excluded by $H(U,U)=P'(U)\ne0$. No vertical or horizontal line is a component of $H$, which is monic separately in both variables. Thus the resultant is nonzero. Both polynomials have bidegrees at most $(m-1,m-1)$, yielding the stated bound.

The identity $P_{mp}(X)=P(X^p)-P(X)$ holds as $p\nmid m$. If both $\alpha$ and $\alpha^{-1}$ are roots and $\alpha$ is not a root of unity, then $\alpha^p\ne\alpha$, and $H(\alpha,\alpha^p)=H^*(\alpha,\alpha^p)=0$. Thus $[\mathbb Q(\alpha):\mathbb Q]\le2(m-1)^2$. The root $\alpha$ is an algebraic unit, since $P_{mp}(X)/X$ is monic with constant $\pm1$. [Dimitrov's Schinzel–Zassenhaus theorem](https://annals.math.princeton.edu/articles/22975), applied to the reversal of its monic minimal polynomial (constant normalized to $1$), gives a conjugate $z$ with
$$|z|\ge 2^{1/(8(m-1)^2)}.$$
In $P(z^p)-P(z)$ there are $M=2^{k+1}$ signed monomials. Since $p>2m$, every term except the leading $z^{mp}$ has degree at most $pm/r$. Thus $|z|^{p(m-m/r)}\le M-1$. The theorem's condition contradicts this. An inverse pair in a power substitution would induce one after taking $s$th powers, so noncyclotomic inverse pairs do not occur at any $s$.

For $m=2q$, $P=z^{2q}-z^q-z^2+z$. Let $t=|z|^{qp}$. The same equation gives
$$t^2\le t+t^{2/q}+t^{1/q}+t^{2/p}+t^{1/p}+t^{2/(pq)}+t^{1/(pq)}.$$
For primes $q\ge5$, $p>4q$, the six exponents after the first term are all less than one half. If $t\ge4$, then $t^2<t+6\sqrt t\le4t\le t^2$, a contradiction. Consequently $t<4$ and $p<16(2q-1)^2/q<64q$. This excludes all noncyclotomic inverse pairs under the sharper bound.


### Uniqueness from signed differences {#proof-necklace6--uniqueness-from-signed-differences}


If $A$ has distinct positive differences, so does $A\cup pA$, the divisor set of $mp$. The internal differences of $pA$ are multiples of $p$ and those of $A$ lie in $(0,m)$. The mixed differences $pb-a$ with $a,b\in A$ have residues $p-a\ge p-m>m$. Two equal mixed differences agree first in $a$ and then in $b$. For $m=2q$, the internal differences of $\{1,2,q,2q\}$ are $1,q-2,q-1,q,2q-2,2q-1$, distinct for $q\ge5$.

Put $F=P_{mp}(X^s)/X^s$. Its support is a translate and dilation of $A\cup pA$, a Golomb ruler with $M$ marks. Every coefficient on the support is $\pm1$. Write $B^\iota(X)=B(X^{-1})$. Suppose $GG^\iota=FF^\iota$ for an integer polynomial $G$ with nonzero constant term. The coefficient at zero in this identity is $M$, so $G$ has at most $M$ terms. The $\binom M2$ positive support differences of $F$ all give nonzero coefficients, so $G$ must have at least $M$ terms. It follows that its support is another Golomb ruler with precisely the same distances and every nonzero coefficient is $\pm1$. The [Bekir–Golomb theorem](https://doi.org/10.1109/TIT.2007.899468) for rulers with $M\ne6$ marks identifies the supports up to translation and reflection. Here $M$ is a power of two. Each distance arises only once, so its signed coefficient gives the product of the signs at its endpoints. These products determine all signs up to global negation. Hence $G$ is $F$ or $F^\iota$ up to a signed Laurent monomial.

If $F$ had at least two nonreciprocal irreducible factors counted with multiplicity, reverse one and leave all the others fixed, taking the monic reversal. Its constant term is $\pm1$ and the signed autocorrelation is unchanged. No nonreciprocal factor occurs along with its own reversal, by the inverse-pair result. The product obtained would therefore be neither $F$ nor its reversal up to a unit, contradicting uniqueness. Finally $F$ itself is nonreciprocal: its first positive support gap is $s(r-1)$ and its last gap is $sp(m-m/r)$, which are unequal. It therefore has exactly one noncyclotomic factor, with multiplicity one. The substituted noncyclotomic residual has no zero or root of unity, and every substituted cyclotomic factor stays cyclotomic. This proves strong irreducibility.
