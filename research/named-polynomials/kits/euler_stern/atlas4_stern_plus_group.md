# The Galois groups at Stern indices $2^k+1$

For $k\ge4$ put $F=X^k+X^2-X-1$. For even $k$ set $f=F/(X-1)$ and $d=k-1$. For odd $k$ set $f=F/(X^2-1)$ and $d=k-2$. The unit-circle argument in the Euler/Stern notes proves that $f$ is monic irreducible of odd degree $d$. It is the whole Stern polynomial at even $k$ and its unique nonrational-linear residual at odd $k$.

For every $k\ge4$, the Galois group of $f$ contains $A_d$. Thus it equals $S_d$ if $\operatorname{disc}(f)$ is a nonsquare, and $A_d$ otherwise. It is $S_d$ whenever $k\equiv0,1,2,4,5,7\pmod8$. For the two remaining classes the following integer square test determines the group at each individual index, and finite certificates already give $S_d$ through $k=60$.

**Inertia.** In every prime characteristic the nonzero polynomial
$$
 kF-XF'=(k-2)X^2-(k-1)X-k
$$
has degree at most two. Hence $\deg\gcd(\bar F,\bar F')\le2$. The sum of the excess multiplicities $(e-1)$ over all multiple roots in an algebraic closure of the residue field is at most two, also in wild characteristic. The same bound holds for the monic divisor $\bar f$ of $\bar F$. At a prime of the splitting field, inertia fixes a root of $f$ whose residue is a simple root of $\bar f$: each root is integral and that residue contains just one root. Therefore every inertia element moves at most four distinct roots. This includes the possible patterns of two coincident pairs and of one triple.

Let $L$ be the splitting field. Its finite-prime inertia groups generate $G=\operatorname{Gal}(L/\mathbb Q)$, since the normal subgroup they generate has quotient field unramified at every finite prime, and Minkowski excludes any such extension of $\mathbb Q$ of degree greater than one. In any nontrivial block system of a transitive action of odd degree, each block has size at least three. An element moving any block then moves at least six points, because at least two disjoint blocks must be moved. Each inertia group consequently fixes every block, impossible since they generate the transitive group. Hence $G$ is primitive.

Take a nonidentity inertia element. If its support has size at most four, it yields a transposition, a 3-cycle or a double transposition (a 4-cycle has square a double transposition). For degree $d\ge9$, a primitive group with any of these contains $A_d$, by Jordan's cycle theorem and the degree-at-least-nine double-transposition theorem recorded in Dixon–Mortimer, Example 3.3.1. Degrees $3,5,7$ follow directly from the supplied Frobenius witnesses. [Dixon–Mortimer application](https://web.mat.bham.ac.uk/D.A.Craven/docs/papers/minactive1704.pdf#page=10) · [Cameron–Wanless](https://webspace.maths.qmul.ac.uk/p.j.cameron/preprints/cw.pdf#page=22)

**The real place.** The Rouché argument gives exactly one root in $(-1,0)$ and excludes all other open-unit-disk roots. The original Stern polynomial has positive coefficients. For even $k$, $F(x)>0$ for $x<-1$. For odd $k\ge5$, $F'(x)=k|x|^{k-1}-2|x|-1>0$ for $x\le-1$ and $F(-1)=0$, excluding further roots there. Hence exactly one root of $f$ is real. Complex conjugation has $(d-1)/2$ transpositions and is odd when $k\equiv0,1\pmod4$.

**The prime two, even $k\equiv2\pmod4$.** Write $k=2m$ with $m$ odd. Since $F=(X-1)f$ and $f(1)=k+1$ is odd, the discriminants of $F$ and $f$ agree modulo eight. Over the complex roots $\alpha_i$ of $F$, put $r_i=\alpha_i+m\alpha_i^{k-1}$. As $\alpha_i^{k-1}=-\alpha_i+1+\alpha_i^{-1}$, one has $\sum r_i=m(k-1)$, using $\sum\alpha_i=0$ and $\sum\alpha_i^{-1}=-1$. Modulo two, $r_i\equiv1+\alpha_i^{-1}$ since $m$ is odd. The elementary symmetric function $e_2(\alpha_i^{-1})$ is the quadratic coefficient of $F$ divided by its constant, hence $-1$. It follows that $e_2(r_i)\equiv\binom k2+(k-1)(-1)-1\equiv1\pmod2$. As $F'(\alpha_i)=2r_i-1$ and $k$ is even,
$$
 \operatorname{Res}(F,F')\equiv1-2m(k-1)+4\equiv1+2m\pmod8.
$$
Here $(-1)^{k(k-1)/2}=-1$, so $\operatorname{disc}(f)\equiv-1-2m\pmod8$. In particular it is $5$ modulo eight for $k\equiv2\pmod8$.

**The prime two, odd $k\equiv3\pmod4$.** Put $k=2m+1$ with $m$ odd, so $d=2m-1$. Exact division gives $f=1+X(1+X^2+\cdots+X^{2m-2})$. Set $P=1+X+\cdots+X^{m-1}$ and $f_0=1+XP^2$, which has the same square-free mod-two reduction as $f$. The reduction is square-free because its derivative is $\bar P^2$, coprime to $1+X\bar P^2$. For two monic polynomials with identical square-free reduction at two, their Frobenius permutations have the same sign. That sign determines whether their odd discriminants are $1$ or $5$ modulo eight: the square root of the discriminant defines either a split or an unramified quadratic extension of $\mathbb Q_2$. Hence it suffices to find $\operatorname{disc}(f_0)\pmod8$. If $f_0$ is square-free modulo two it is square-free over $\mathbb Q$ as well.

For roots $\alpha$ of $f_0$, put $r(\alpha)=\alpha P'(\alpha)/P(\alpha)$. These are algebraic integers, since $P(\alpha)$ is a unit. The norm of $P(\alpha)^2$ over the full root list is one. Consequently $\operatorname{Res}(f_0,f_0')=\prod_\alpha(1+2r(\alpha))$. Write $B$ for the roots of $P$ and $h=m-1$ for their count. At every $\beta\in B$, $f_0(\beta)=1$, $f_0'(\beta)=0$ and $f_0''(\beta)=2\beta P'(\beta)^2$. The identities for the logarithmic derivative give
$$
 \sum_{\alpha}\frac1{\alpha-\beta}=0,\qquad
 \sum_{\alpha}\frac1{(\alpha-\beta)^2}=-2\beta P'(\beta)^2 .
$$
Writing $r(\alpha)=\sum_{\beta\in B}\alpha/(\alpha-\beta)$ gives $\sum_\alpha r(\alpha)=dh$. The mixed sum $\sum_\alpha \alpha^2/((\alpha-\beta)(\alpha-\gamma))$ equals $d$ for $\beta\ne\gamma$ by partial fractions, while its diagonal value is $d-2\beta^3 P'(\beta)^2$. Therefore
$$
 e_2(r)=\binom d2 h^2+\sum_{\beta\in B}\beta^3P'(\beta)^2 .
$$
In characteristic two the roots of $P$ are the nontrivial $m$-th roots of unity, all simple. Since $m$ is odd, $P'(\beta)=\beta^{-1}/(\beta+1)$ there. The summand $\beta/(\beta+1)^2$ is unchanged under inversion, and the roots pair freely under $\beta\mapsto\beta^{-1}$. Thus $e_2(r)\equiv0\pmod2$. The discriminant sign is positive since $m$ is odd, and
$$
 \operatorname{disc}(f)\equiv\operatorname{disc}(f_0)
 \equiv1+2d(m-1)\pmod8.
$$
The value is $5$ for $k\equiv7\pmod8$, establishing the sixth full-symmetric congruence class.

**Exact test in all degrees.** Let $u,v$ be the two roots of $H=(k-2)X^2-(k-1)X-k$ and define
$$
 D_k=(-1)^{k(k-1)/2+1}(k-2)^k F(u)F(v).
$$
This is the nonzero integer $\operatorname{disc}(F)$. Indeed at any root $\alpha$ of $F$, $F'(\alpha)=-H(\alpha)/\alpha$, and $\prod\alpha=(-1)^{k+1}$. Hence $\operatorname{Res}(F,F')=-\operatorname{Res}(F,H)=-(k-2)^kF(u)F(v)$. Removing $X-1$ or $X^2-1$ preserves the rational square class of the discriminant, since the latter auxiliary discriminant is $4$. The group is therefore $A_d$ exactly when $D_k$ is a square in $\mathbb Z$, and $S_d$ otherwise. The test has only a quadratic-field norm and integer square test and does not require Galois-group computation. Whether $D_k$ is ever a square for $k\ge4$ remains a separate Diophantine question.

**Natural density one.** At an odd prime $\ell\mid k-1$, the polynomial $H$ becomes $-(X^2+1)$. For $k\equiv3\pmod4$, the product $F(i)F(-i)$ in characteristic $\ell$ is $8$, since $F(i)=-2(1+i)$. The sign and leading-coefficient terms in $D_k$ give $D_k\equiv-8\pmod\ell$. Similarly, for $k\equiv2\pmod4$, $F(i)=-3-i$ and $D_k\equiv10\pmod\ell$. Thus a prime divisor $\ell$ of $k-1$ with $(-2/\ell)=-1$, respectively $(10/\ell)=-1$, proves that $G=S_d$. Here $i$ may lie in $\mathbb F_{\ell^2}$ and the parentheses denote Legendre symbols.

In each of the two parity cases, the reciprocal sum over the indicated quadratic-nonresidue primes diverges by Dirichlet's theorem on primes in arithmetic progressions (in its reciprocal-sum form). For any finite set of such odd primes, the proportion of $k$ in a fixed residue class modulo eight which avoids $k\equiv1\pmod\ell$ for every prime in the set tends to $\prod_\ell(1-1/\ell)$, by the Chinese remainder theorem. Letting the finite set grow shows that the avoidance set has upper density zero. Together with the archimedean and dyadic criteria this proves that the set of indices $k$ with full symmetric group has natural density one. This is an assertion about the deterministic Stern subsequence.

For an integer evaluation of the square test set $c=k-2$, $b=k$, $a=k-1$ and $w=cu$. Then $w^2=aw+bc$ and
$$
 c^kF(u)=w^k+c^{k-2}w+2c^{k-1}.
$$
Compute this as $A+Bw$ by repeated squaring and use
$$
 D_k=(-1)^{k(k-1)/2+1}(A^2+aAB-bcB^2)/c^k .
$$
The discriminant is an integer, so the division is exact. The companion script implements this test, as well as odd-prime nonsquare witnesses that give independent finite certificates for individual symmetric groups.

The finite sweep gives $S_d$ for all $4\le k\le1{,}000{,}000$. It uses the real criterion for 499,999 exponents, the dyadic criterion for 249,999, and an odd-prime nonsquare witness at a prime at most 251 for 249,999. For modular evaluation at an odd prime $p$, the exponent may be reduced modulo $p(p^2-1)$ using a positive representative at least four. The coefficients of $H$ depend only on $k\bmod p$, and all its nonzero roots in $\mathbb F_{p^2}$ have order dividing $p^2-1$. If the quadratic has a repeated root, $(a+\epsilon)^k=a^k+ka^{k-1}\epsilon$ for $\epsilon^2=0$, which makes the reduction equally valid in the nonseparable quotient ring. The independent verifier checks actual exponents via the Lucas sums $L_j=w^j+{w'}^j$ of the two critical parameters, using $c^k F(u)F(v)=(-k)^k+(2L_k-kL_{k-1})/c+5c^{k-2}$ when $c$ is nonzero in the residue field. If $c=0$ there, direct resultant evaluation gives $F(-2)=(-2)^k+5$.
