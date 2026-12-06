# Classical recurrence and number-field families

Throughout, a Galois group means the group of the full splitting field over the displayed base field. A linear polynomial is irreducible; constant members are excluded. Write $U_n=(\mathbf Z/n\mathbf Z)^\times$, $z_n=\exp(2\pi i/n)$ and $K_n^+=\mathbf Q(z_n+z_n^{-1})$.


## Fibonacci, Pell, Lucas and their Jacobsthal counterparts {#proof-classics--fibonacci-pell-lucas-and-their-jacobsthal-counterparts}


The quadratic characteristic equation of the Fibonacci recurrence gives the distinct roots $i(z_{2n}^j+z_{2n}^{-j})$, $1\le j<n$, by taking the ratio of its two characteristic roots to be an $n$th root of unity. The repeated characteristic root does not give a zero in characteristic zero. For odd $n$, the fields $\mathbf Q(i)$ and $\mathbf Q(z_{2n})=\mathbf Q(z_n)$ have trivial intersection. An automorphism fixing the first root with $i$ fixed must send $z_{2n}$ to $z_{2n}^{\pm1}$. An automorphism negating $i$ could fix the product only by sending $z_{2n}$ to $z_{2n}^{n\pm1}$; both exponents are even and are not units. It follows that the first root generates $\mathbf Q(i)K_n^+$, and all the other roots already lie there. The degree is $\varphi(n)$. Thus for odd prime $n$ its degree equals $n-1$. For composite $n$ a proper divisor $d>1$ supplies the proper divisor $F_d\mid F_n$, by inclusion of these distinct root sets. This also proves the even-index assertion about irreducibility, together with $F_2=X$.

For even $n\ge6$, all roots lie in $\mathbf Q(z_{2n})$, since $i=z_{2n}^{n/2}$. An automorphism fixing the first root again has exponent congruent to $\pm1$ if it fixes $i$, or to $n\pm1$ if it negates $i$. In the first case only exponent $1$ fixes $i$. In the second case the automorphism negates the root at $j=2$, which is nonzero for $n\ge6$. The stabilizer of all roots is therefore trivial. For $n=4$ the polynomial is $X(X^2+2)$.

For Lucas the same computation gives $i(z_{4n}^j+z_{4n}^{-j})$ for odd $j$, $1\le j<2n$. An exponent that fixes the first root is $1$ or $2n-1$ when $n$ is even, and $1$ or $2n+1$ when $n$ is odd. Each fixes every odd-index root. The splitting field has degree $\varphi(4n)/2$. The first root thus has degree $n$ precisely when $n$ is a power of two. Rational rescaling of the variable transfers both results to the Pell and Pell–Lucas normalizations. For odd $n$, the element $2n+1$ fixes $z_n$, proving that the Lucas splitting field is $\mathbf Q(z_n)$.

For Jacobsthal let $u,v$ be roots of $Y^2-Y-2X$. Setting $z=u/v$, $u+v=1$ gives $X=-1/[2(2+z+z^{-1})]$. The distinct-parameter conditions are $z^n=1$, $z\ne\pm1$ for $J_n$, and $z^n=-1$, $z\ne-1$ for $j_n$. The repeated-root point $X=-1/8$ is not a zero of either sequence. Ratios $z,z^{-1}$ give the same root, and only these do so. Primitive ratios of any fixed order $d>2$ therefore give one irreducible factor of degree $\varphi(d)/2$. The largest permitted order $d=n$ or $2n$ generates the full real cyclotomic splitting field. For the ordinary sequence the number of factors is the number of $d\mid n$ with $d>2$, which is one precisely for an odd prime or $4$. For the Lucas variant write $n=2^a u$ with $u$ odd. The permitted orders are $2^{a+1}e$ for $e\mid u$, discarding order 2. There is one precisely for a power of two or an odd prime.

The normalization of the Jacobsthal polynomials is that of [Horadam](https://www.fq.math.ca/Scanned/35-2/horadam.pdf). For Fibonacci/Lucas see [Bergum–Hoggatt](https://www.fq.math.ca/Scanned/12-1/bergum.pdf) and [Chen–Guo–Hong 2026](https://arxiv.org/abs/2606.08024).


## Lehmer’s Salem polynomial and the plastic constant {#proof-classics--lehmer-s-salem-polynomial-and-the-plastic-constant}


Put $g(y)=y^5+y^4-5y^3-5y^2+4y+3$. Lehmer’s polynomial is $x^5g(x+x^{-1})$. Modulo 2 the quintic is irreducible; modulo 5 it is squarefree with factor degrees 2 and 3. For example modulo 2 its residues at 0 and 1 are 1 and there is no factor $y^2+y+1$, and direct factor division gives the stated fifth-degree result. The corresponding group is transitive of prime degree, hence primitive, and contains a transposition (cube the element of type $(2,3)$). A primitive group with a transposition is symmetric, because the graph formed by the conjugates of the transposition has its connected components as blocks. Thus $\operatorname{Gal}(g)=S_5$.

The signs of $g$ at $-2,-3/2,-1,0,1,2,3$ are respectively $-,+,-,+,-,-,+$. Consequently four roots belong to $(-2,2)$ and the fifth is greater than 2. Complex conjugation swaps four of the five reciprocal pairs of roots of Lehmer’s polynomial. Conjugating by the group projecting onto $S_5$ gives all vectors of weight four in $\mathbf F_2^5$. They span its even subspace (their pairwise sums give all weight-two vectors). Conversely $\prod_j(y_j^2-4)=g(2)g(-2)=1$ implies that every Galois action swaps an even number of pairs: choose one square root of each $y_j^2-4$ and use that their product is $\pm1$. The upper and lower bounds agree and give $C_2^4\rtimes S_5$ with its natural action. It is transitive on the ten roots, proving irreducibility. For the broader Salem theory see [Christopoulos–McKee](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/galois-theory-of-salem-polynomials/44CA319D739B51FD5EC394A81B70478E).

The Padovan and Perrin characteristic polynomial $x^3-x-1$ has neither possible integral root $1,-1$, and its discriminant is $-23$. Hence the splitting-field group is $S_3$.


## The simplest fields {#proof-classics--the-simplest-fields}


The simplest cubic has discriminant $(t^2+3t+9)^2$. A rational root must be $\pm1$, but the respective values are $-2t-3$ and 1. Thus it gives a cyclic cubic for every integral $t$.

The simplest quartic has $f_t(x)/x^2=y^2-ty-4$, $y=x-1/x$. The transformation $x\mapsto(x-1)/(x+1)$ cyclically permutes the four distinct roots; its square is $x\mapsto-1/x$. Thus the whole splitting field is generated by a single root and the group is a subgroup of a regular $C_4$. If this subgroup were proper it would fix $y$. The quadratic for $y$ splits exactly when $t^2+16$ is a square; factoring the difference of squares gives $t=0,\pm3$. The direct quadratic factorizations give $\mathbf Q(\sqrt2)$ when $t=0$ and $\mathbf Q(\sqrt5)$ when $t=\pm3$.

For the simplest sextic in the integer normalization $F_t(x)=x^6-2tx^5-5(t+3)x^4-20x^3+5tx^2+2(t+3)x+1$, [Hoshi, §2](https://doi.org/10.7169/facm/2012.47.1.3) describes the six roots as a single orbit of $(x-1)/(x+2)$. They generate a cyclic field. The cubic quotient is Shanks’ irreducible cubic, while the quadratic subfield is generated by $\sqrt{t^2+3t+9}$. This is rational only when $t=-8,-3,0,5$, as $(2t+3)^2+27=4u^2$ reduces to factoring 27. Therefore the group orders are 3 and 6 as stated. The simplest quintic result is Schoof–Washington’s theorem with hypotheses as recorded in [Spearman–Williams, §1](https://emis.muni.cz/journals/JTNB/2004-1/SpearmanWilliams.pdf).


## Mignotte’s root-separation family {#proof-classics--mignotte-s-root-separation-family}


For $n\ge3$ let $F_{n,a}=x^n-2(ax-1)^2$. Every integral specialization is Eisenstein at 2. The generic polynomial is monic, so a nontrivial factorization over $\mathbf Q(t)$ would give monic factors over the integrally closed ring $\mathbf Q[t]$, and specialization at zero contradicts Eisenstein.

If $n=2d+1$ is odd and $t$ is indeterminate, write $y=(tx-1)/x^d$ so that $x=2y^2$. Then
$$t=1/(2y^2)+2^{d-1}y^{n-2}.$$
This is a degree-$n$ rational map. Its finite ramification points satisfy $y^n=1/(2^{d-1}(n-2))$ and are simple, with distinct branch values $n/[2(n-2)y^2]$ since $n$ is odd. Complex geometric monodromy is transitive and generated by the loops about the finite branch values (the loop about infinity is their inverse product). Each produces a transposition, so the group is $S_n$. This already forces the arithmetic group.

For $n=2m$ the two factors over $\mathbf Q(\sqrt2,t)$ are $x^m\mp\sqrt2(tx-1)$. They give degree-$m$ maps $t=x^{-1}\pm x^{m-1}/\sqrt2$, each with $m$ simple finite branch values satisfying $t^m=\pm m^m/[(m-1)^{m-1}\sqrt2]$. The two sets of finite branch values are disjoint. The finite loops therefore generate independent $S_m$ groups on the two components. The arithmetic group preserves the partition into two components and, by irreducibility, interchanges them. It follows that it is the full wreath product $(S_m\times S_m)\rtimes C_2$.

For $n=3$, the discriminant $4(8a^3-27)$ has a nonsquare odd part $5\pmod8$, which gives $S_3$.

For $n=4$ the splitting field over $K=\mathbf Q(\sqrt2)$ is obtained by adjoining the quadratic discriminants $\sqrt{2a^2+4\sqrt2}$ and $\sqrt{2a^2-4\sqrt2}$. The two defining quadratics over $K$ are irreducible: a root determines $\sqrt2$ up to sign as $x^2/(ax-1)$, and its degree over $\mathbf Q$ is 4. The product of discriminants is $4(a^4-8)$. The integer $a^4-8$ is never a square in $\mathbf Q$, by its sign at $|a|\le1$, direct inspection at 2 and the interval $((a^2-1)^2,a^4)$ for $|a|\ge3$. A rational nonsquare becomes a square in $K$ only if it is twice a rational square. For $a^4-8=2v^2$, $v$ is integral, $a=2u$ is even, and $2u^4-1=(v/2)^2$. [Ljunggren’s theorem, proof by Tzanakis](https://users.math.uoc.gr/~tzanakis/Papers/LjunggrenEq.pdf) gives $|u|=1,13$. In the exceptional cases the two square classes over $K$ agree, so the transitive quartic group has order 4. Its discriminant $256(a^4-8)$ is a rational nonsquare, excluding the regular Klein four. Otherwise the classes are independent and the order is 8, giving the dihedral group.

For $n=5$ and $a\ge2$, the signs at $0,1/a,1,+\infty$ are $-,+,-,+$. Descartes’ rule gives at most three positive roots and the quintic is strictly negative on the negative reals. Thus exactly one conjugate pair is nonreal and complex conjugation is a transposition. The irreducible prime-degree group is primitive, hence is $S_5$.

For $n=6$ the factors over $K$ are $x^3\mp\sqrt2(ax-1)$, irreducible by the same degree argument as for the quartic. Their discriminants are $-54\pm8\sqrt2a^3$. For $|a|\ge2$ they have opposite signs in a real embedding, so the product is negative; each individual discriminant also has a negative real conjugate. For $|a|=1$ each is negative and their product is $4\cdot697=4\cdot17\cdot41$, a nonsquare in $K$. Thus the cubic splitting fields over $K$ are $S_3$ extensions with distinct quadratic subfields for all $a\ne0$. They are disjoint because a common nontrivial Galois quotient would contain the unique quadratic subextension in both. Over $\mathbf Q$ the blocks interchange, giving the full wreath group. At $a=0$ the primitive sixth root of unity and the positive real sixth root of 2 generate a field of degree 12, with dihedral group.


## Ramanujan polynomials {#proof-classics--ramanujan-polynomials}


[Murty–Smyth–Wang, Theorem 6.1](https://www.maths.ed.ac.uk/~chris/papers/msw10.pdf) identifies the roots of unity for each positive $k$. At $k=1$ normalization gives $x^4-5x^2+1$, for which $(x+x^{-1})^2=7$ and $(x-x^{-1})^2=3$. Its positive root greater than 1 equals $(\sqrt7+\sqrt3)/2$. The four sign choices give the four roots in a single Galois orbit, so the polynomial is irreducible and the group is $C_2\times C_2$.

For the prime-index Cauchy–Mirimanoff and related even-index families, see the separate proof and prime-certificate table.


## The multinacci group claim in October 2026 {#proof-classics--the-multinacci-group-claim-in-october-2026}


Martin's published theorem gives $S_d$ for even $d$ and for prime $d$. Garmi, [arXiv:2610.22764v3, Corollary 1.3](https://arxiv.org/abs/2610.22764v3), claims that $x^{N-1}+\cdots+x^k-x^{k-1}-\cdots-1$ has group $S_{N-1}$ whenever $N>8$ and $\gcd(N,k)=1$. Taking $N=d+1$ and $k=d$ gives exactly the multinacci polynomial for every $d\ge8$. Together these statements cover all $d\ge2$. The accompanying independent odd-prime inertia proof verifies the multinacci theorem in every degree. The broader Garmi result is recorded as a preprint.

For the uniform Mignotte results at coprime parameters, see the companion proof using odd-prime inertia and the dyadic different. For the finite Ramanujan groups, see the separate trace-polynomial proof and certificate table.


## Rational binomials in every degree {#proof-classics--rational-binomials-in-every-degree}


Let $n\ge2$ and $a\in\mathbf Q^\times$. Write $d=\gcd(n,\{v_p(|a|)\}_p)$, with $d=n$ when $|a|=1$, and put $m=n/d$, $w=|a|^{1/d}\in\mathbf Q_{>0}$ and $s=[a<0]$. The Vahlen–Capelli criterion says that $X^n-a$ is irreducible if and only if $a$ is not a $p$th power in $\mathbf Q$ for any prime $p\mid n$ and, when $4\mid n$, $a\notin-4\mathbf Q^4$. See [Koley–Reddy, Irreducibility of $x^n-a$](https://arxiv.org/abs/2006.03787). A description of the splitting groups for irreducible binomials appears in [E. T. Jacobson and W. Y. Vélez, Manuscripta Mathematica 67 (1990), 271–284](https://doi.org/10.1007/BF02568433). The following finite affine formula includes reducible cases as well.

List the pairs $(u,j)\in(\mathbf Z/2n\mathbf Z)^\times\times\mathbf Z/m\mathbf Z$. Impose one restriction precisely when $m$ is even and the fundamental discriminant $D$ of $\mathbf Q(\sqrt w)$ divides $2n$: in this case keep exactly the pairs with $(-1)^j=\chi_D(u)$, where $\chi_D$ is the quadratic Kronecker character. The permutation group on all $n$ roots is exactly the set of affine maps on $\mathbf Z/n\mathbf Z$
$$i\longmapsto ui+s(u-1)/2+dj.$$
Use any odd integer lift of $u$; the formula is independent of that lift. Taking the set of maps removes any duplicates in their affine representations. When $m=1$ there is no quadratic restriction.

To verify this, let $z=\zeta_{2n}$, $B=\mathbf Q(z)$, and $\beta=w^{1/m}>0$. The field $M=B(\beta)$ is Galois over $\mathbf Q$ and contains all the roots, which are $z^{2i+s}\beta$. Over $B$ its Galois group acts by $\beta\mapsto\zeta_m^j\beta$, giving a subgroup of $C_m$ of some order $h$. Its generator multiplies $\beta$ by a primitive $h$th root of unity, so $\beta^h=w^{1/(m/h)}\in B$. For each $k\mid m$, the real radical field $\mathbf Q(w^{1/k})$ has degree $k$. Indeed the norm of the positive radical in a field of degree $r$ gives $k\mid r v_p(w)$ for all $p$, whence $k\mid r$ by the definition of $d$. If $k>2$ this real field has nonreal conjugates and so cannot be a subfield of an abelian extension of $\mathbf Q$. Thus $h=m$, except when $m$ is even and $\sqrt w\in B$, in which case $h=m/2$. The latter containment is equivalent to conductor divisibility $D\mid 2n$. Every $u\in\operatorname{Gal}(B/\mathbf Q)$ has exactly $h$ lifts. In the exceptional case their action on $\beta^{m/2}=\sqrt w$ prescribes the parity of $j$ as above. The number of allowed pairs now gives exactly the number of elements of $\operatorname{Gal}(M/\mathbf Q)$. Restriction to the roots proves the formula, including for $a<0$.

For the famous Eisenstein examples $X^n-2$, the formula simplifies to the full group $i\mapsto ui+j$, $u\in(\mathbf Z/n\mathbf Z)^\times$, unless $8\mid n$. When $8\mid n$ the condition is $(-1)^j=(2/u)$, and the group has order $n\varphi(n)/2$. This follows by taking $B=\mathbf Q(\zeta_n)$ directly for the positive radicand. In particular this determines all specializations $a=0$ in the Mignotte family $X^n-2(aX-1)^2$.
