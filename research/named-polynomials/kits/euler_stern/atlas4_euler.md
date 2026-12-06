# Euler, Stern and combinatorial polynomials

## Euler polynomials

Use the normalization $2e^{xt}/(e^t+1)=\sum E_n(x)t^n/n!$. The roots at $x=0,1$ for even $n\ge2$ and at $x=1/2$ for odd $n$ are rational. Remove $x(x-1)$ in even degree and $x-1/2$ in odd degree. Put $Y=2x-1$. After multiplication by a nonzero rational scalar, the residual polynomial is $H_n(Y^2)$, of degree $2m$, with $m=(n-2)/2$ for even $n$ and $m=(n-1)/2$ for odd $n$. Galois acts on the pairs $\{Y,-Y\}$, giving an upper bound $C_2\wr S_m$. Brillhart characterized the rational roots and proved that $E_5$ is the only member with a multiple zero. In particular $E_4=x(x-1)(x^2-x-1)$, $E_5=(x-1/2)(x^2-x-1)^2$. Their splitting fields are both $\mathbb Q(\sqrt5)$. [Brillhart, 1969](https://doi.org/10.1515/crll.1969.234.45)

### Prime degrees congruent to three modulo four

Let $\epsilon_j=2^j E_j(1/2)$, with exponential generating function $1/\cosh t$. Its even coefficients are integers by multiplication by $\cosh t$, and its odd coefficients vanish. The involution $x\mapsto1-x$ and the addition formula give
$$
2^p E_p((Y+1)/2)/Y
=\sum_{j=0}^{(p-1)/2}\binom p{2j}\epsilon_{2j}Y^{p-1-2j}.
$$
For odd $p$, telescoping $E_n(x+1)+E_n(x)=2x^n$ for $p$ steps and putting $x=1/2$ gives $\epsilon_n\equiv\sum_{j=0}^{p-1}(-1)^j(2j+1)^n\pmod p$. Here $2^n E_n((Y+1)/2)$ has integer coefficients, which justifies the reduction. At $n=p-1$ the sum is $1-(-1)^{(p-1)/2}$ by Fermat. For $p\equiv3\pmod4$, every nonleading coefficient of the displayed polynomial is divisible by $p$ and its constant term $p\epsilon_{p-1}$ has valuation one. This proves irreducibility by Eisenstein. Its local root field is totally and tamely ramified of degree $p-1$, so the inertia group in the splitting field contains a $(p-1)$-cycle. Its $(p-1)/2$-th power exchanges every opposite pair. The classical literature begins with [Carlitz, 1952](https://doi.org/10.1215/S0012-7094-52-01948-0).

### A splitting field by hand

For $n=6$, the residual polynomial after centering is $Y^4-14Y^2+61$. The two squares are $7\pm2\sqrt{-3}$. Put $K=\mathbb Q(\sqrt{-3})$. Each square class is nontrivial since its rational norm is $61$. Their product is $61$, also nonsquare in $K$: the real subfield of $K$ is $\mathbb Q$. Thus the two classes are independent, adjoining their square roots has degree four over $K$, and the full rational group is $C_2\wr S_2$ of order eight. For $E_7$ one obtains $H_7(Z)=Z^3-21Z^2+175Z-427$, Eisenstein at seven with discriminant $-2^9\cdot7^2\cdot17$. The group on the squares is $S_3$. At $61$, exactly one of the three roots has valuation one and the other two have valuation zero at a prime of the splitting field: $61$ divides $427$ exactly once and is unramified there. Permuting the roots gives independence of all three square classes. The full group is $C_2\wr S_3$.

### What the attached manuscript establishes

The supplied manuscript *Zeros and multiplicative relations of Euler polynomials* asserts the existence, for $n\ge3$ outside degrees four and five, of a simple root occurring in no other Euler polynomial. Its application is to divisibilities and relations between the family members, including $E_4^2E_1=E_5E_2^2$. Its product-of-cyclic-groups formula concerns adjoining distinct radicals $E_{n_i}(x)^{1/k_i}$ to $\mathbb C(x)$. For the rational splitting field of $E_n$ the problem is to permute algebraic numbers after fixing the coefficients. For example, the resulting group for $E_6$ has order eight.

## Stern polynomials

The Klavžar–Milutinović–Petr recurrence is $S_0=0,S_1=1,S_{2n}=XS_n,S_{2n+1}=S_n+S_{n+1}$. It gives $S_n(2)=n$. Altizio's 2025 preprint proves that all $S_n$ with $n\ge1$ have no zero in $|z-2|\le1$ and deduces prime-index irreducibility. For a primitive $S_n=AB$ with integral factors of positive degree, evaluating at $2$ yields $|A(2)|,|B(2)|>1$ by multiplying distances from $2$ to their roots with the absolute value of the leading coefficient. Odd $S_n$ have constant term $1$. The prime index $2$ gives $X$. The supplied *Sharp geometric-sum inequalities on tangent disks and zeros of Stern polynomials* asserts the analogous sufficient prime-value test at every integer $k\ge2$ and a half-plane zero exclusion under a block restriction. Ma's separate 2026 preprint claims the conjectured half-plane exclusion for all indices. [Altizio](https://arxiv.org/abs/2511.03847) · [Ma](https://zenodo.org/records/23639859) · [Dilcher–Kidwai–Tomkins](https://doi.org/10.5486/PMD.2017.7620)

### A complete infinite subfamily

For $k\ge1$, $S_{2^k-1}=G_k=1+X+\cdots+X^{k-1}$ and $S_{2^k+1}=G_k+X$. Induction gives the former, and the latter follows from $S_{2^{k-1}+1}=G_{k-1}+X$ and $S_{2^{k-1}}=X^{k-1}$. For $k\ge4$, $G_k+X$ is irreducible for even $k$. For odd $k$ its full factorization consists of $X+1$ and one irreducible factor. For $k=1,2,3$ the answers are $X+1,2X+1,(X+1)^2$.

Indeed $(X-1)(G_k+X)=P(X)=X^k+X^2-X-1$. If $|z|=1$, then $|z^2-z-1|^2=1+4\sin^2(\arg z)$. For $0<t<1$, Rouché's theorem gives the same number of roots in the open unit disk for $tX^k+X^2-X-1$ and $X^2-X-1$, namely one. Passing to $t\uparrow1$, compact subdisks around the interior zeros show that $P$ has at most one interior zero counted with multiplicity. When $k$ is even, $P(-1)=2>P(0)=-1$. When $k$ is odd and at least five, $P(-1)=0$, $P'(-1)=k-3>0$, so that $P$ is positive just to the right of $-1$ and negative at $0$. The only possible unit roots are $1$ and $-1$ by the displayed identity, and the roots that occur there are simple by differentiation ($P'(1)=k+1$). After removing them, the residual is a monic integral polynomial with constant term of absolute value one, and it has exactly one root of modulus below one. Each nonconstant monic integral factor must have such a root, since the product of its root moduli is one and none are on the circle. This gives the asserted full factorization, without any restriction on primality of $2^k+1$.

The minus-one branch gives the independent factorization $G_k=\prod_{d\mid k,\ d>1}\Phi_d$, with splitting field $\mathbb Q(\zeta_k)$ for $k\ge2$. Schinzel's $S_{2^k-3}$ ($k\ge3$) has reciprocal $X^{k-2}+2(X^{k-3}+\cdots+1)$, which is Eisenstein at $2$. [Schinzel, Lemma 6](https://doi.org/10.5486/PMD.2011.5110)

## Touchard (univariate Bell or Stirling of the second kind) polynomials

$T_n(X)=\sum_k {n\brace k}X^k$ has the simple root zero for $n\ge1$. In $Q_n=T_n/X$, the leading and constant coefficients are one, so the only possible rational root for $n\ge2$ is $-1$ (the value at $1$ is positive). Wilf's conjecture states that $T_2(-1)=0$ is the sole vanishing at $-1$. At most one further index can occur. Campbell’s 2026 preprint proves that each fiber of the integer sequence $T_n(-1)$ is finite. This does not settle Wilf's singleton assertion or classify higher-degree factors. [Amdeberhan–De Angelis–Moll](https://doi.org/10.1007/978-3-642-30979-3_2) · [Campbell, arXiv:2608.00575](https://arxiv.org/abs/2608.00575)

### Exact arithmetic at the index prime

Let $p$ be prime, $a\ge1$ and $h=a+1$. The cyclic group on $p^a$ letters acts by translations on their set partitions, preserving the number of blocks. Every orbit size other than one is divisible by $p$. In a fixed partition the block of $0$ is a subgroup (translation by any of its points preserves it), and the other blocks are its cosets. There is exactly one partition for each block count $p^i$, $0\le i\le a$, and no others fixed. Therefore
$$
T_{p^a}(X)\equiv X+X^p+\cdots+X^{p^a}\pmod p.
$$
The derivative is one. If $L$ is the right side, $L^p-L=X^{p^h}-X$. Its roots are exactly the trace-zero hyperplane in $\mathbb F_{p^h}$. The splitting field is the full $\mathbb F_{p^h}$ unless $p=2,a=1$, when it is $\mathbb F_2$: for $h\ge3$ a proper subfield has dimension at most $h/2<h-1$, and for $h=2,p$ odd a nonzero trace-zero element cannot belong to $\mathbb F_p$. Removing the zero root gives the same field.

For each $d\mid h$ the number of nonzero roots fixed by $p^d$-Frobenius is $N_d=p^d-1$ when $p\mid h/d$, and $N_d=p^{d-1}-1$ otherwise. This follows by restricting the trace to $\mathbb F_{p^d}$ and multiplying its trace by $h/d$. Möbius inversion gives exactly $d^{-1}\sum_{e\mid d}\mu(d/e)N_e$ irreducible factors of degree $d$ over $\mathbb F_p$. Thus $Q_{p^a}$ is irreducible modulo $p$ exactly for $(p,a)=(2,1),(3,1),(2,2)$: its degree $p^a-1$ would have to be at most $a+1$, and these are all the eligible cases. Each of those three degrees satisfies the formula. Since the reduction is separable, it also gives the cycle structure of a Frobenius element over $\mathbb Q$. In particular if $h$ is prime and $p\ne h$, every factor of $Q_{p^a}$ over $\mathbb Q$ has degree divisible by $h$.

## Stirling factorials and the variable-level equation

The signed Stirling polynomial of the first kind is $F_n(X)=\prod_{j=0}^{n-1}(X-j)$. Changing to unsigned coefficients gives a rising factorial and the same rational splitting field. For an indeterminate $T$, the group of $F_n(X)-T$ over $\mathbb C(T)$ or $\mathbb Q(T)$ is $S_n$ when $n$ is odd and $C_2\wr S_{n/2}$ when $n$ is even. It is irreducible in every positive degree since $[K(X):K(F_n(X))]=n$.

For the group, Rolle’s theorem interlaces simple roots of $F_n'$ with those of $F_n$. The identity $F_n(x+1)/F_n(x)=(x+1)/(x-n+1)$ shows that the absolute maxima on the intervals between consecutive roots strictly increase as one moves outward on the right: the absolute ratio exceeds one for $x>(n-2)/2$. Reflection about $c=(n-1)/2$ multiplies values by $(-1)^n$. For odd $n$, all critical values are distinct, and a small loop around each yields one transposition. These finite inertia permutations generate the transitive geometric group, which is therefore $S_n$. For even $n=2m$, write $F_n(c+y)=D_m(y^2)$. The $m-1$ noncentral pairs of critical points have distinct nonzero squared coordinates and distinct values, giving $S_m$ on the squares by the same argument for $D_m$. The central value $D_m(0)$ differs from every other critical value, $D_m'(0)\ne0$, and the inertia there is one transposition inside a single opposite pair. Conjugating by the transitive action on the pairs yields all $2^m$ independent flips. Arithmetic over $\mathbb Q(T)$ preserves the same pairing and contains the geometric group, proving equality. [Morse-polynomial monodromy](https://nyjm.albany.edu/j/2015/21-45p.pdf)

## Narayana polynomials of types A and B

Normalize $N_n(X)=\sum_{k=0}^{n-1}n^{-1}\binom nk\binom n{k+1}X^k$ and $B_n(X)=\sum_{k=0}^{n}\binom nk^2 X^k$. The binomial formula for Jacobi polynomials gives
$$
N_n(X)=\frac{(1-X)^{n-1}}{n} P_{n-1}^{(1,1)}\!\left(\frac{1+X}{1-X}\right),\qquad
B_n(X)=(1-X)^n P_n\!\left(\frac{1+X}{1-X}\right).
$$
Since $P_n'=(n+1)P_{n-1}^{(1,1)}/2$, the arithmetic of type A is precisely the arithmetic of the first derivative of the Legendre polynomial. The rational change of variable has a rational inverse, with no root lost at the pole or at infinity. In each polynomial with odd degree remove $X+1$. Reciprocal pairs are carried to opposite pairs. Nguyen-Dang's 26 November 2026 preprint, Theorems 1.2 and 1.5 and Corollary 1.7, claims irreducibility in every residual positive degree for both families and the full wreath group for all B degrees and all sufficiently large A degrees. The finite certificates below establish both assertions for $n\le60$ independently. [Jacobi preprint](https://arxiv.org/html/2611.35364v1) · [Combinatorial normalizations](https://ajc.maths.uq.edu.au/pdf/95/ajc_v95_p160.pdf)

## Checking the finite rational Galois groups

For a primitive integral polynomial of degree $d$, reduction at a prime retaining its degree and having no repeated factors supplies a Galois element whose cycle lengths are the degrees of the factors. For $d\ge3$, an irreducible reduction yields transitivity, a reduction with degrees $1,d-1$ yields double transitivity, and a reduction with exactly one degree-two factor and all other factors of odd degree yields a transposition (raise Frobenius to the least common multiple of the odd lengths). Double transitivity conjugates it to every transposition. For $d=2$ transitivity already gives $S_2$, and degree one is automatic. In the paired case, apply this test to $H(Z)$ of degree $m$, then exhibit a simple transposition on the roots of $H(Y^2)$. It interchanges the members of one opposite pair, since it commutes with negation. Conjugation gives the entire kernel $C_2^m$, and surjectivity onto $S_m$ yields the full wreath product.

The five CSVs store witness primes using these tests. The standalone Python verifier reconstructs each polynomial independently and checks primality, degree preservation, separability and factor counts via $\gcd(f,X^{p^j}-X)$. It verified 331 rows. For $3\le n\le100$ the residual Euler group is $C_2\wr S_m$ except $n=5$, whose distinct roots generate a quadratic field. For $2\le n\le60$ the Touchard residual has group $S_{n-1}$. For $4\le k\le60$ the Stern residual at $2^k+1$ has group $S_d$, $d=k-1$ when $k$ is even and $k-2$ when $k$ is odd. Both Narayana residual families through $n=60$ have $C_2\wr S_m$, where $2m$ is the residual degree.

## More prime degrees of the Euler family

Suppose that the prime $p$ satisfies $p\equiv1\pmod {12}$ and $p\nmid\epsilon_{p-3}$. The residual $E_p(x)/(x-1/2)$ is irreducible over $\mathbb Q$. Here is a proof combining two different local computations.

For every odd $n\equiv1\pmod4$, write $E_n(x)=(x-1/2)R_n(u)$, $u=x(x-1)$, using reflection. The polynomial $R_n$ is monic integral. To see the integrality and identify its reduction, use $E_j(0)=2(1-2^{j+1})B_{j+1}/(j+1)$ for odd $j$, with $E_{2i}(0)=0$ for $i>0$. Von Staudt–Clausen makes $2(1-2^{j+1})B_{j+1}$ a 2-adic unit. In the addition formula for $E_n$, the identity $(n+1)\binom nj/(j+1)=\binom{n+1}{j+1}$ then gives
$$
 (n+1)E_n(x)\equiv(x+1)^{n+1}+x^{n+1}\pmod2.
$$
Both sides in this congruence have 2-adically integral coefficients. All Euler coefficient denominators are powers of two, directly from the defining generating function. Since $(n+1)/2$ is odd, $2E_n$ is integral and has the same reduction. The primitive factor $2x-1$ divides $2E_n$ in $\mathbb Z[x]$ by Gauss's lemma. Subtracting successive multiples of the monic powers of $x(x-1)$ proves that its quotient $R_n(u)$ has integer coefficients as a polynomial in $u$. Thus $R_n(x(x+1))\equiv(x+1)^{n+1}+x^{n+1}\pmod2$.

In particular $R_n(0)\equiv1$. In $\mathbb F_4$ put $x=\omega$, $\omega^2+\omega+1=0$. Then $x(x+1)=1$ and $R_n(1)\equiv1$ if $3\nmid n+1$. Consequently $R_n$ has no rational root when $n\equiv1\pmod{12}$.

Now center $E_p(x)/(x-1/2)$ by $Y=2x-1$ as above. The coefficient of $Y^2$ is $\binom p3\epsilon_{p-3}$ of exact $p$-adic valuation one. The constant $p\epsilon_{p-1}$ has valuation at least two by the alternating-sum congruence. The other nonleading coefficients have valuation at least one, and the polynomial is monic of degree $p-1$. The lower Newton polygon therefore has a side from $(2,1)$ to $(p-1,0)$. Every irreducible factor over $\mathbb Q_p$ that contributes to this side has degree divisible by $p-3$, the denominator of its slope, so one such factor has degree $p-3$. If the rational polynomial were reducible, a unique rational irreducible factor would have degree at least $p-3$ and the remaining degree would be one or two. Its monic complementary factor is invariant up to sign under $Y\mapsto-Y$. A linear or quadratic factor of this kind supplies a rational value of $Y^2$, and hence a rational root of $R_p(u)$ since $4u=Y^2-1$. This contradicts the calculation modulo two.

The congruence above gives the complete reduction of $R_n(u)$ for $n\equiv1\pmod4$. Write $M=(n+1)/2$ (odd). The transformation $z=(x+1)/x$ sends its zeros to the nontrivial $M$-th roots of unity in characteristic two, and $u=z/(1+z)^2$ identifies exactly $z$ and $z^{-1}$. Each $u$ has multiplicity two, since before squaring, $(x+1)^M+x^M$ has simple roots and the map $x\mapsto x^2+x$ is separable. For each $d\mid M$, $d>1$, put $h_d=\min\{j\ge1:2^j\equiv\pm1\pmod d\}$. The order-$d$ contribution is $\varphi(d)/(2h_d)$ distinct irreducible factors of degree $h_d$, each with multiplicity two. Its splitting field over $\mathbb F_2$ is $\mathbb F_{2^{h_M}}$ for $M>1$.

Ordinary Genocchi polynomials have generating function $2te^{xt}/(e^t+1)$, giving $G_n(x)=nE_{n-1}(x)$ for $n\ge1$. Every factorization and splitting-field assertion in the Euler rows transfers with this shift. [Generating functions](https://doi.org/10.1080/27690911.2022.2159958)

## Stern polynomials at Jacobsthal indices

Put $J_n=(2^n-(-1)^n)/3$. Proposition 3.3 of Dilcher–Kidwai–Tomkins exhibits the distinct roots of $S_{J_n}$ as $-1/(2+\zeta_n^j+\zeta_n^{-j})$, $1\le j\le\lfloor(n-1)/2\rfloor$. For an order $d>2$ dividing $n$, the cyclotomic Galois group acts transitively on these conjugates and the stabilizer in $(\mathbb Z/d\mathbb Z)^\times$ is $\{1,-1\}$. Their rational irreducible factor consequently has degree $\varphi(d)/2$. Conversely the rational fractional-linear function in this formula is invertible, so the $j=1$ root generates $\mathbb Q(\zeta_n+\zeta_n^{-1})$ and all others lie there. Exactly one divisor $d>2$ occurs when $n$ is an odd prime or $n=4$, which classifies irreducibility for $n\ge3$. [Proposition 3.3](https://doi.org/10.5486/PMD.2017.7620)

## Unit perturbations of falling factorials

If $F_n-1=fg$ is a product of two nonconstant integral monic polynomials, $f(j)=-g(j)=\pm1$ at all $n$ integer roots of $F_n$. Thus $f+g$, of degree below $n$, vanishes identically, contradicting the leading coefficients. In a factorization $F_n+1=fg$ one has $f(j)=g(j)=\pm1$ at those $n$ points, forcing $f=g$. For $n\ge5$, evaluation at $x=n-3/2$ gives $F_n(x)=-\tfrac12\prod_{j=1}^{n-1}(j-1/2)<-1$, so $F_n+1$ cannot be a square. Degrees one to three give no square by degree or direct evaluation, and $F_4+1=(x^2-3x+1)^2$. [Westlund](https://doi.org/10.2307/2970062) · [Győry–Hajdu–Tijdeman](https://doi.org/10.1007/s00605-010-0241-9)

## Gaussian binomial, MacMahon and Mahonian polynomials

Write $[j]_X=1+X+\cdots+X^{j-1}$, so that $[n]_X!$ contains $\Phi_d$ with multiplicity $\lfloor n/d\rfloor$ for $2\le d\le n$. The Gaussian binomial exponents consequently equal $\lfloor n/d\rfloor-\lfloor k/d\rfloor-\lfloor(n-k)/d\rfloor\in\{0,1\}$. The factor $\Phi_n$ always occurs when $0<k<n$. In the interior $2\le k\le n-2$, the degree $k(n-k)\ge2(n-2)>\varphi(n)$, using $n\ge4$. At either edge the polynomial reduces to $[n]_X$, irreducible precisely for prime $n$. The Mahonian polynomial is the whole $q$-factorial, irreducible only at $n=2$ for $n\ge2$. [Chen–Hou](https://cfc.nankai.edu.cn/_upload/article/files/c6/e1/a2c52bf04b1896f59003b5993582/1d2d8342-0162-4350-83c4-f37e2aaa9b73.pdf)

The MacMahon $q$-Fuss–Catalan $[bn+1]_X^{-1}\genfrac{[}{]}{0pt}{}{(b+1)n}{n}_X$ subtracts $1$ from the Gaussian exponent of $\Phi_d$ exactly when $d\mid bn+1$, $d>1$. For such $d$, $bn\equiv-1\pmod d$ implies $d\nmid n$, so adding $bn$ and $n$ has a carry modulo $d$ and the exponent being diminished is one. For $n\ge2$ the factor $\Phi_{(b+1)n}$ survives. The total degree $bn(n-1)$ exceeds $\varphi((b+1)n)$ for $n\ge3$, since $b(n-1)\ge b+1$ and $\varphi(N)<N$. For $n=2,b\ge2$, use $\varphi(2b+2)\le b+1<2b$. The sole irreducible member for $n\ge2$ is $(n,b)=(2,1)$, with $C_{2,1}=X^2+1$. For each of these three families, the indicated cyclotomic orders generate the full field $\mathbb Q(\zeta_M)$ with $M$ their least common multiple. [Armstrong–Rhoades–Williams](https://dmtcs.episciences.org/articles/2355/download)

## Euler polynomials at one more than a prime power

For even $n\ge2$, $E_n(x)$ is monic integral and the degree-$n-2$ residual obeys
$$
 \frac{E_n(x)}{x(x-1)}\equiv (x+1)^{n-1}+x^{n-1}\pmod2.
$$
Indeed $n+1$ is odd, and the earlier 2-adic Bernoulli calculation gives the coefficient of $x^{n-2j+1}$, $1\le j\le n/2$, as $\binom{n+1}{2j}\equiv\binom{n/2}j\pmod2$. All other nonleading coefficients vanish. Thus $E_n(x)\equiv x^n+x((x+1)^n+x^n)$, which factors as stated. The transformation $z=(x+1)/x$ identifies the residual roots with all nontrivial $(n-1)$-st roots of unity in characteristic two. They are simple because $n-1$ is odd. For each divisor $d>1$ of $n-1$, the factor degrees contributed are $\operatorname{ord}_d(2)$, each occurring $\varphi(d)/\operatorname{ord}_d(2)$ times.

Now let $n=p^a+1$ for an odd prime $p$. At $p$, the centered Euler polynomial satisfies
$$
 2^n E_n((Y+1)/2)\equiv Y^{p^a+1}-1\pmod p .
$$
Indeed its only surviving even-index binomial coefficients are at $0,n$ by the base-$p$ digits of $p^a+1$. The same alternating-sum formula used above gives $\epsilon_{p^a+1}\equiv\epsilon_2=-1\pmod p$, since these exponents are both positive and congruent modulo $p-1$. Remove $Y^2-1$. For each divisor $d>2$ of $p^a+1$, the exact factor degree is $h_d=\operatorname{ord}_d(p)$, with $\varphi(d)/h_d$ factors. Since $p^a\equiv-1\pmod d$, $a\equiv h_d/2\pmod{h_d}$, giving $v_2(h_d)=1+v_2(a)$. In particular every rational factor degree is a multiple of $2^{1+v_2(a)}$, as well as a multiple of $\operatorname{ord}_p(2)$ by the reduction at two.

* If $a=1$ and $\langle 2,-1\rangle=(\mathbb Z/p\mathbb Z)^\times$, the least common multiple of $2$ and $\operatorname{ord}_p(2)$ is $p-1$, the full residual degree. Hence the residual is irreducible. This criterion includes the case of $2$ primitive modulo $p$ and the case $p\equiv7\pmod8$ with $\operatorname{ord}_p(2)=(p-1)/2$ announced by Brillhart. [Brillhart’s 1970 abstract, 672–380](https://www.ams.org/journals/notices/197001/197001FullIssue.pdf#page=193) · [Brillhart’s 1972 modular paper](https://doi.org/10.4064/aa-21-1-173-181)
* If $a=2$, $p\equiv3\pmod4$ and $2$ generates $(\mathbb Z/p^2\mathbb Z)^\times$, the mod-two factor degrees are exactly $p-1$ and $p(p-1)$. Each is twice an odd integer, while every rational factor degree is divisible by four. Neither can occur separately, proving irreducibility of $E_{p^2+1}(x)/(x(x-1))$.

## Fubini (ordered Bell) polynomials

For $F_n(X)=\sum_{k=0}^n k!{n\brace k}X^k$ and the descent Eulerian polynomial $A_n(t)=\sum_{\pi\in S_n}t^{\mathrm{des}(\pi)}$, summing the series for $\sum_{j\ge0}j^n t^j$ gives
$$
 F_n(X)=X(1+X)^{n-1}A_n\left(\frac X{1+X}\right)\quad(n\ge1).
$$
The rational fractional-linear map is invertible on all roots of $F_n/X$ and $A_n$. In even $n$ remove the forced $2X+1$ corresponding to $t=-1$. The residual family inherits the Eulerian irreducibility results for $n=p,p+1$ with odd prime $p$. The rational splitting fields agree in all degrees. The independent finite certificates give $C_2\wr S_m$, $m=\lfloor(n-1)/2\rfloor$, throughout $3\le n\le64$. This transfers in both directions between the Fubini and ordinary Eulerian families. [Fubini and Eulerian normalizations](https://doi.org/10.1080/09720502.2019.1624063) · [Sharma–Straus](https://doi.org/10.4153/CMB-1974-052-x) · [Heidrich](https://doi.org/10.1016/0022-314X(84)90050-7)

## Further exact finite groups

The rational Galois groups of $S_{2^k-3}$ are $S_{k-2}$ for $3\le k\le60$, and the Fubini residuals have the full signed permutation group for $3\le n\le64$. Let $F_n$ denote the falling factorial again. For the two Schur unit perturbations $F_n\pm1$ with $2\le n\le40$, the group has the same order and action as the generic-level group in every case except $F_4+1$ and $F_6-1$. The former is a square with quadratic splitting field. For the latter, put $Y=X-5/2$, $Z=Y^2$. The centered cubic in $Z$, up to scaling, is $64Z^3-560Z^2+1036Z-289$. Its group is $S_3$ by Frobenius witnesses, and the product of its roots is $(17/8)^2$. The six-root group lies in the even-sign subgroup $C_2^2\rtimes S_3$. The sign kernel is invariant under $S_3$. That action is transitive on the three nonzero even vectors of $\mathbb F_2^3$, so the kernel is zero or all of $C_2^2$. The factor degrees at $5$ are $2,4$, producing an element of order four, impossible in a subgroup mapping injectively to $S_3$. The full group is the even signed permutation group of order 24, isomorphic to $S_4$. The latter isomorphism follows from its faithful action on the four sign vectors of even parity.

## Direct check of Stern's integer prime-value test

The arithmetic implication in the supplied tangent-disks manuscript can be verified for every integral base $b\ge3$ without its finite disk certificates. Write $z=a+iy$, $|z-b|\le1$, $s=|z|$ and $\delta=s-a$. Here $a\ge2$, $|y|\le1$, and $0\le\delta=y^2/(s+a)\le y^2/(2a)$. The disk $D=\{r:|r-a|\le\sqrt{a^2-1}\}$ is invariant under $r\mapsto1/r$, excludes $0,-1$, and contains $z$ because $a^2\ge1+y^2$. It is also invariant under $L(r)=(1+r)/z$. Indeed the disk-containment condition obtained from the image center and radius is
$$
 |1-a(z-1)|\le\sqrt{a^2-1}(s-1).
$$
Squaring reduces this to $Q=2\delta(a^2+a-1)+\delta^2+2-a^2\le0$. If $a\ge5/2$ then $Q\le a+3+1/16-a^2<0$. If $2\le a\le5/2$, the only possible center is $b=3$, and $y^2\le1-(a-3)^2\le2(a-2)$. It follows that $Q\le2(a+1)(a-2)+1/16+2-a^2=a^2-2a-2+1/16<0$ throughout that interval. This proves the inclusion.

The ratio $r_n=S_{n+1}(z)/S_n(z)$ starts at $r_1=z$. Its descendants are $L(r_n)$ and $1/L(1/r_n)$ by the Stern recurrence. Since the invariant disk excludes $0,-1$, induction shows every positive-index $S_n(z)$ is nonzero. For $b=2$ one may invoke the theorem in Altizio’s preprint on its unit disk. Each nonconstant integral factor $H$ of $S_n$ has $|H(b)|>1$ by multiplying its leading coefficient and the distances to its complex zeros. As every $S_n$ is primitive, a prime value $S_n(b)$ therefore proves its irreducibility. This verifies the consequence for $b\ge3$ directly. The base-two step uses Altizio’s theorem. [Altizio](https://arxiv.org/abs/2511.03847)
