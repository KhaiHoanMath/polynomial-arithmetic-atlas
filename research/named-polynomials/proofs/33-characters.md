# Gauss and Kloosterman sum polynomials


## Primitive Gauss sums of coprime conductor and order {#proof-characters--primitive-gauss-sums-of-coprime-conductor-and-order}


Write $\zeta_n=e^{2\pi i/n}$ and $U_n=(\mathbb Z/n\mathbb Z)^\times$. Let $\chi$ be a primitive Dirichlet character of conductor $N>1$ and order $m$, with $\gcd(N,m)=1$. Extend $\chi$ by zero off the units. Set $\tau(\chi)=\sum_x\chi(x)\zeta_N^x$. The polynomial
\[
\prod_{b\in U_m}\bigl(X^m-\tau(\chi^b)^m\bigr)
\]
is irreducible over $\mathbb Q$, has degree $m\varphi(m)$ and has group $C_m\times U_m$ in its regular action.

Indeed, $(u,b)\in U_N\times U_m$ acts on $\tau(\chi)$ by $\chi(u)^{-b}\tau(\chi^b)$. All these sums are nonzero because the characters are primitive and $|\tau(\chi^b)|=\sqrt N$. Under the subgroup $U_N$, their eigencharacters are $\chi^{-b}$, distinct for distinct $b$. The stabilizer is consequently $\ker\chi\times\{1\}$. The ambient Galois group is abelian, so the field of one root is already its splitting field. [K. Conrad, *Gauss and Jacobi sums on finite fields and $\mathbb Z/m\mathbb Z$*, Definition 3.1 and Theorem 3.12](https://kconrad.math.uconn.edu/blurbs/gradnumthy/Gauss-Jacobi-sums.pdf)


## Primitive Gauss sums of prime-power conductor {#proof-characters--primitive-gauss-sums-of-prime-power-conductor}


For odd $p$, take $N=p^a$, $a\ge2$, and $\chi$ primitive. Define $k\in\mathbb F_p^\times$ by $\chi(1+p^{a-1}t)=\zeta_p^{kt}$. Evaluate the prime-to-$p$ part of $\chi$ at the Teichmüller lift of $-k$ and denote its order by $s$. Then $\mathbb Q(\tau(\chi))=\mathbb Q(\zeta_{p^as})$. In particular, the orbit polynomial is irreducible of degree $\varphi(p^as)$ and its group is $U_{p^as}$. For even $a=2h$ it is exactly $p^{h\varphi(p^as)}\Phi_{p^as}(X/p^h)$.

Here is the calculation. If $a=2h$, sum first over $x=r(1+p^h t)$. Write $\chi(1+p^h t)=\zeta_{p^h}^{ct}$, where $c\equiv k\bmod p$. The inner sum vanishes unless $r\equiv-c\bmod p^h$, and then equals $p^h$. Thus $\tau=p^h\chi(r)\zeta_{p^a}^r$. Since $r$ is a unit and the $p$-part of the order of $\chi(r)$ divides $p^{a-1}$, the root of unity in this expression has exact order $p^a s$.

If $a=2h+1$, sum first over $1+p^{h+1}t$ to obtain $p^h$ times the contributions from the $p$ remaining classes $r\equiv-c\bmod p^h$. Express those representatives as $r_0(1+p^h)^v$, $0\le v<p$. Write $\chi(1+p^h)=\zeta_{p^{h+1}}^{c'}$. Then $c'\equiv c\bmod p^h$: the binomial expansion gives $(1+p^h)^p\equiv1+p^{h+1}\bmod p^{2h+1}$ for odd $p$. Removing $\chi(r_0)\zeta_{p^a}^{r_0}$ leaves a quadratic Gauss sum on $\mathbb F_p$ with exponent $((c'+r_0)/p^h)v+r_0\binom v2$. Its quadratic coefficient is nonzero. Completing the square makes it a rational sign times a $p$th root of unity times the quadratic Gauss sum $\gamma_p$, with $\sigma_t\gamma_p=(t/p)\gamma_p$. Hence $\tau=\pm p^h\gamma_p\xi$ with $\xi$ of exact order $p^as$. An automorphism fixing this product has $\xi^{t-1}=\pm1$, forcing $t\equiv1\bmod p^a$. It then fixes $\gamma_p$ and hence $\xi$ as well. This proves the field formula for odd $a$. [Ostergaard, Pigno and Pinner, *Tamkang J. Math.* 48 (2017), 227–240, Theorem 2.1, equations (18)–(19)](https://doi.org/10.5556/j.tkjm.48.2017.1866)

For primitive characters of conductor $2^a$ the answer is $\mathbb Q(i)$ for $a=2$, one of $\mathbb Q(\sqrt2)$ and $\mathbb Q(\sqrt{-2})$ for $a=3$, and the full $\mathbb Q(\zeta_{2^a})$ for $a\ge4$. At $a=3$, $\tau^2=8\chi(-1)$. For even $a$ use the two-block sum just given, valid also at $2$. For odd $a\ge5$, Theorem 2.1 cited above gives $\tau=\pm2^{(a-1)/2}\sqrt2\,\xi$ with $\xi$ a primitive $2^a$th root. An automorphism fixing it has $t\equiv1\bmod 2^{a-1}$ and therefore fixes $\sqrt2\in\mathbb Q(\zeta_8)$. It must then fix $\xi$.

As an independent check, the accompanying script compares the predicted stabilizers with direct calculation modulo cyclotomic polynomials for 406 primitive characters of prime conductor, 284 of odd composite prime-power conductor, and 63 of $2$-power conductor. Its parallel check of 527 individual Jacobi-sum stabilizers over 47 finite fields uses the exact character sums.


## Classical hyper-Kloosterman sums over a prime field {#proof-characters--classical-hyper-kloosterman-sums-over-a-prime-field}


Use $d$ for the number of variables, so the usual dimension is $d-1$. For $b\in\mathbb F_p^\times$ put
\[
K_d(b)=\sum_{x_1\cdots x_d=b}\zeta_p^{\,x_1+\cdots+x_d}.
\]
For odd $p$ and $d\ge1$ the values at distinct $b$ differ. If $e=\gcd(d,p-1)$ and $h=(p-1)/e$, then the product over all $b$ of $X-K_d(b)$ has exactly $e$ distinct irreducible factors, each of degree $h$ and group $C_h$. All factors have the same splitting field, the unique degree-$h$ subfield of $\mathbb Q(\zeta_p)$. [D. Wan, *Finite Fields Appl.* 1 (1995), 189–203](https://doi.org/10.1006/ffta.1995.1015)

Normalize $v_\pi$ by $v_\pi(\zeta_p-1)=1$ and let $[x]$ denote the Teichmüller lift of $x$. For $1\le j\le p-2$ put $G_j=\sum_{x\ne0}[x]^{-j}\zeta_p^x$. Then $v_\pi(G_j)=j$. In the expansion of $(1+\pi)^x$ with $x$ represented by $1,\dots,p-1$, the coefficient at $\pi^i$ vanishes modulo $p$ for $i<j$, by summing the monomials in $\binom Xi$ against $x^{-j}$. At $i=j$ the coefficient is $-1/j!\bmod p$. Since $v_\pi(p)=p-1>j$, the assertion follows. Multiplicative Fourier inversion gives
\[
(p-1)\bigl(K_d(b)-K_d(c)\bigr)=\sum_{j=1}^{p-2}G_j^d\bigl([b]^j-[c]^j\bigr).
\]
For $b\ne c$ the $j=1$ coefficient is a unit and all subsequent valuations are larger. Thus the difference has valuation exactly $d$. The automorphism $\sigma_a:\zeta_p\mapsto\zeta_p^a$ takes $b$ to $a^db$, giving the stated orbits.

There is a local index consequence. For any irreducible orbit factor $P$ the discriminant has $p$-valuation $dh(h-1)/(p-1)$. Its root field $E$ is totally tamely ramified at $p$ of degree $h$, with discriminant exponent $h-1$. Consequently
\[
v_p\bigl([\mathcal O_E:\mathbb Z[K_d(b)]]\bigr)=\frac{(h-1)(d/e-1)}2.
\]
Only the prime $p$ is addressed by this formula.

For ordinary lifted Kloosterman sums over $\mathbb F_{p^r}$ restrict $b$ to $\mathbb F_p^\times$ and put a field trace in the additive character. Borissov and Borissov prove distinctness for every $p>3$ and every $r\ge1$. Scaling the two summation variables as before gives two irreducible orbit factors of degree $(p-1)/2$, with common splitting field $\mathbb Q(\zeta_p+\zeta_p^{-1})$. [L. Borissov and Y. Borissov, *Cryptogr. Commun.* 17 (2025), 1739–1748, main distinctness theorem](https://doi.org/10.1007/s12095-025-00836-0)


## Inverted Kloosterman sums {#proof-characters--inverted-kloosterman-sums}


Let $q=p^r$ with $p$ odd, $d\ge2$, and $b\in\mathbb F_q^\times$. Write $\psi(y)=\zeta_p^{\operatorname{Tr}(y)}$. The inverted sum is
\[
I_d(b)=\sum_{\substack{x_1\cdots x_d=b\\ x_1+\cdots+x_d\ne0}}
       \psi\bigl(1/(x_1+\cdots+x_d)\bigr).
\]
Two symmetries govern the arithmetic: $I_d(b^p)=I_d(b)$ and $\sigma_a I_d(b)=I_d(a^{-d}b)$ for $a\in\mathbb F_p^\times$. Lin and Wan proved that its degree for $q=p$ is $(p-1)/\gcd(d,p-1)$. [Lin–Wan, *Finite Fields Appl.* 99 (2024), 102477, Theorem 1.2 and §2](https://doi.org/10.1016/j.ffa.2024.102477)

Here is a prime-field proof giving also the exact valuation of each difference. For general $q$ put $N=q-1$, $\chi_j(x)=[x]^{-j}$ and $G_j=\sum_{x\ne0}\chi_j(x)\psi(x)$. For $1\le j<N$ the multiplicative Fourier coefficients of $I_d$ are
\[
M_j(d)=
\begin{cases}
G_j^d G_{-dj}/G_{dj},&dj\not\equiv0\bmod N,\\
G_j^d/q,&dj\equiv0\bmod N.
\end{cases}
\]
Indices on $G$ are understood modulo $N$. Indeed, restrict the tuple sum to fixed nonzero sum $y$ and scale every variable by $y$. Its character coefficient is $\chi_j^d(y)$ times the $d$-variable Jacobi sum at $1$. For nontrivial product character this Jacobi sum equals $G_j^d/G_{dj}$. For trivial product character it equals $-G_j^d/q$: the sum over tuples with total $0$ is $-(q-1)$ times the sum with total $1$, because the unrestricted multiplicative character sum is zero. Taking the additive Fourier coefficient gives the asserted identity. The remaining sum over $y$ contributes $G_{-dj}$, or $-1$ in the trivial case.

Take $q=p$, write $dj=k(p-1)+s$ with $1\le s\le p-1$, and use the preceding elementary Gauss valuation. Then
\[
v_\pi(M_j(d))=(k+1)(p-1)-s .
\]
Different $j$ give different valuations: within a block they decrease strictly, and different blocks have disjoint value ranges. Thus for $b\ne c$ the valuation of $I_d(b)-I_d(c)$ is the minimum of these numbers for $j$ with $b^j\ne c^j$. The set contains $j=1$ and cancellation at the minimum is impossible. The $p-1$ values are therefore pairwise distinct; their product polynomial has $\gcd(d,p-1)$ distinct irreducible factors, each with the cyclic splitting group of order $(p-1)/\gcd(d,p-1)$.

For proper extensions one recent result uses a different range of parameters. Kyselov's October 2026 preprint gives distinctness up to Frobenius when $r=2$, $d\mid p-1$, $p>2d+1$, and $p$ does not divide $2(d+1)^d-\binom{2d}{d}^2$. Its second theorem gives the same conclusion for $d=3$, $2\le r\le5$, $p\equiv1\bmod3$, $p>3r+1$. In these ranges, if the minimal polynomial of $b$ is $T^s+c_1T^{s-1}+\cdots+c_s$ and $g_b=\gcd\{i:c_i\ne0\}$, the cyclic group order is $(p-1)/\gcd(p-1,dg_b)$. Indeed $tb$ is conjugate to $b$ precisely when $t^i=1$ for every nonzero coefficient $c_i$. The manuscript attribution applies to the distinctness premise. [D. Kyselov, arXiv:2610.25443v1, equations (1.1), (1.4), Theorems 1.1–1.2, §6](https://arxiv.org/abs/2610.25443v1)


## What happens when the dimension grows? {#proof-characters--what-happens-when-the-dimension-grows}


Keep the odd prime $p$ and $q=p^r$ fixed and let the number $d$ of variables grow. Write $A_d(b)$ for either the classical sum $K_d(b)$ with the absolute trace in its additive character or the inverted sum $I_d(b)$.

**Authored deductions — Khai-Hoan Nguyen-Dang.** The eventual distinctness theorem and finite eventual comparison procedure below are proved in these notes. Earlier prime-field degree theorems, Gauss-sum formulas and conditional orbit formulas retain their cited attribution. Historical priority for these additions is not certified.

**Theorem.** Let $2\le r\le7$. For each fixed odd $p$ and all sufficiently large $d$, two nonzero parameters give the same value precisely when they are conjugate under Frobenius. This holds for each of the two sums. For a parameter $b$, let $h_b$ be the order of the subgroup of $\mathbb F_p^\times$ which preserves its Frobenius orbit under multiplication. The irreducible orbit factor of $A_d(b)$ has cyclic group of order
\[
 (p-1)/\gcd(p-1,dh_b).
\]
Indeed the cyclotomic action on the parameter is by $d$th powers (or inverse $d$th powers); its stabilizer is the inverse image of this subgroup. For $r=2$, $h_b=2$ for trace-zero parameters and $h_b=1$ otherwise. The quadratic-extension proof also gives an effective threshold. For $r=3$, $h_b=3$ if $b\notin\mathbb F_p$ and $b^3\in\mathbb F_p$, and $h_b=1$ otherwise. The higher-degree cases are proved below. A classical conditional degree formula already appears in [Kononen–Rinta-aho–Väänänen, Theorem 2](https://arxiv.org/pdf/1107.0188).

**Separation by digit weight.** Let $N=q-1$, $L=\mathbb Q(\zeta_{pN})$, and $M=pN$. The roots of unity in $L$ have order dividing $M$, since $M$ is even. Fix a residue class of $d$ modulo $M$. For a pair $b,c$ the difference $N(A_d(b)-A_d(c))$ is
\[
\sum_{1\le j<N} u_j G_j^d \bigl([b]^j-[c]^j\bigr)
\]
with nonzero $u_j$ constant on the residue class. For the classical sum $u_j=1$, and the inverted coefficients were given above. The term $j=0$ cancels. Stickelberger's valuation theorem gives $v_\pi(G_j)=s_p(j)$, the sum of the $r$ base-$p$ digits of $j$. [Lin–Wan, §2, Gauss-sum expansion and Stickelberger valuation](https://doi.org/10.1016/j.ffa.2024.102477)

If infinitely many differences vanish on this residue class, the Skolem–Mahler–Lech theorem gives an infinite arithmetic progression on which they all vanish. Indeed, with $d=d_0+kM$ the displayed expression is a linear recurrence over a number field. On that progression, group together the terms having the same exponential base. A Vandermonde matrix in successive indices shows that every grouped coefficient is zero. Equal bases require equal $p$-adic valuations. Therefore the contribution of *each digit weight* must vanish identically on the progression. This is the sole use of the zero-set theorem. [Classical Skolem–Mahler–Lech theorem, Bell, *J. London Math. Soc.* 73 (2006), introduction](https://doi.org/10.1112/S002461070602268X)

For weight one the indices are $1,p,\ldots,p^{r-1}$. Their $G_j$ and $u_j$ agree, by Frobenius invariance of $\psi$. This contribution can vanish only if
\[
T(b)=T(c),\qquad T(b)=\sum_{i=0}^{r-1}[b]^{p^i}.
\]
The sum here is in characteristic zero. In the quadratic case it is a sum of two complex roots of unity. A nonzero sum determines the unordered pair: their midpoint is known and the chord of the unit circle through that midpoint is perpendicular to the radius. A sum equal to $2z$ with $|z|=1$ gives the repeated point $z$. Thus $T(b)=T(c)\ne0$ implies Frobenius conjugacy. If $T(b)=T(c)=0$, then $[b]^p=-[b]$ and $[c]^p=-[c]$. In this case the weight-two contribution to the difference is
\[
\bigl([b]^2-[c]^2\bigr)\bigl(2M_2(d)-M_{p+1}(d)\bigr),
\]
where $M_j(d)=G_j^d$ for classical sums. There are exactly three indices $2,2p,p+1$. In the classical case both terms inside the parentheses before their multiplicities have absolute value $q^{d/2}$. In the inverted case each modulus belongs to $\{q^{d/2},q^{d/2-1}\}$ by the Fourier formula. Their ratio cannot be $2$, since $q=p^2\ge9$. Thus if $b^2\ne c^2$, this contribution is nonzero for *every* $d$, contradicting its vanishing along the progression. The surviving pairs are precisely Frobenius conjugates. There are finitely many pairs and residue classes, proving the quadratic assertion. Scaling the parameter by $a^d$ (classical) or $a^{-d}$ (inverted) now gives the degree formula.

For $r=3$ one can recover both the sum and product of the three Teichmüller lifts, which also gives full distinctness up to Frobenius. Put $s=p^2+p+1$ and $m=s/\gcd(3,s)$. Then $m$ is odd and coprime to $3(p-1)$; if $p\equiv1\bmod3$, $s$ is divisible by $3$ exactly once. We claim that $G_j/G_s$ is not a root of unity for any $j\ne s$ with $1\le j<N$. Only digit weight three needs attention. Apart from $s$ itself, its possible indices are cyclic rotations of $3$, $2+p$, or $1+2p$ in base $p$, with the first pattern omitted for $p=3$. There are at most nine. Each is coprime to $m$: the last two have greatest common divisor with $p^3-1$ dividing $9$, and $3\nmid m$.

Since $\gcd(m,N/m)=1$, choose $u\in U_N$ freely on the factor $m$ and equal to $1$ on $N/m$. These choices fix $s$ modulo $N$ and move any of the other weight-three indices to at least $\varphi(m)>9$ distinct indices. The inequality is direct for $p=3,5,7,11,13$, with $m=13,31,19,133,61$ respectively. For $p\ge17$ use $\varphi(m)\ge\sqrt m$ for odd $m$ and $m\ge(p^2+p+1)/3>100$. Thus some $uj$ has digit weight other than three. The automorphism of $\mathbb Q(\zeta_{pN})$ that raises $\zeta_N$ to its $u$th power and fixes $\zeta_p$ sends $G_j/G_s$ to $G_{uj}/G_s$. Its valuation is nonzero, proving the claim.

Consequently in the Vandermonde argument the index $s$ always occurs alone. Persistent equality forces $[b]^s=[c]^s$. We have obtained both the sum $T$ and the product $P$ of the triple $[b],[b]^p,[b]^{p^2}$. Since these complex numbers have modulus one, their second elementary symmetric function is $P\overline T$. Their monic cubic is determined, so $c$ is Frobenius conjugate to $b$. Conversely conjugacy always gives equality. The stabilizing scalars for a nonzero parameter are the identity, except when its three conjugates form $b\mu_3$, in which case there are three. The latter case is equivalent to $b\notin\mathbb F_p$ and $b^3\in\mathbb F_p$: if $p\equiv2\bmod3$, the cube map on $\mathbb F_{p^3}^\times$ is bijective, so no such $b$ exists. This proves both the cubic-extension distinctness and the claimed cyclic group order.

**Quartic extensions.** The same eventual distinctness holds for every odd $p$ over $\mathbb F_{p^4}$, for both families. If $P_b(Z)=Z^s+c_1Z^{s-1}+\cdots+c_s$ is the minimal polynomial of $b$ over $\mathbb F_p$, the resulting orbit group has order $(p-1)/\gcd(p-1,dg_b)$, where $g_b=\gcd\{i:c_i\ne0\}$.

To prove it, suppose equality at $b,c$ persists on a progression. Put $x_i=[b]^{p^i}$ for $0\le i<4$ and use cyclic indices. Write $T=\sum x_i$, $B=x_0x_2+x_1x_3$ and $A=\sum_{i=0}^3 x_ix_{i+1}$. Weight one gives equality of $T$ at the two parameters. Weight two consists of the orbits represented by $2,1+p,1+p^2$. We first show that the last orbit, corresponding to $B$, cannot share an exponential base with either of the others on any progression.

Take $u=2p^2-1$, a unit modulo $N=p^4-1$. It is prime to $p^2-1$, and a common prime factor with $p^2+1$ would be $3$, which never divides $p^2+1$. It fixes $1+p^2$ modulo $N$. For $p\ge5$ the base-$p$ digit sums of both $2u$ and $(1+p)u$, reduced modulo $N$, are $2p$. For $p=3$ they are respectively $4$ and $6$. These are all different from two. The cyclotomic automorphism with exponent $u$ therefore shows by valuation that neither Gauss-sum ratio is a root of unity. The separated orbit gives equality of $B$ on our progression.

The full weight-two contribution at $b$ is $M_2(T^2-2A-2B)+M_{1+p}A+M_{1+p^2}B$, using $M_j=G_j^d$ for classical sums. As in degree two, $M_{1+p}\ne2M_2$ by their complex absolute values. Thus $A$ and the second elementary symmetric function $e_2=A+B$ also agree. Write $P=\prod x_i$. The identities $B=P\overline B$ and $e_2=P\overline{e_2}$ determine $P$ if either quantity is nonzero. The third elementary symmetric function is $P\overline T$. Hence the four roots are recovered from their monic polynomial.

It remains to distinguish quadruples for which $B=e_2=0$. Since $A=(x_0+x_2)(x_1+x_3)=0$, applying Frobenius if necessary gives both $x_2=-x_0$ and $x_3=-x_1$. Now $B=0$ gives $x_1=\pm i x_0$. The resulting set is $z\mu_4$. Frobenius has order four on its elements; a map on the exponents of the form $j\mapsto-j+a$ has order at most two, so $p\equiv1\bmod4$. Therefore $x_i=z\eta^i$ with $\eta=i$ or $-i$.

For an index $j$ of digit weight four, let $j_t$ be its base-$p$ digits. Its contribution is $z^4 M_j\eta^{\sum t j_t}$. The phase is unchanged by cyclically rotating the digits because their sum is four. Thus the coefficient $U_\eta$ of $z^4$ in the weight-four sum is, modulo $4$ at any prime above $2$, the sum of the contributions from orbits of length one or two. The fixed digit string $(1,1,1,1)$ gives $-M_{1+p+p^2+p^3}$. The only length-two orbit is $(2,0,2,0)$ and its rotation, each with phase $1$. All $M_j$ are units at $2$. Consequently $U_i$ and $U_{-i}$ are units and are congruent modulo $4$. Equality of the weight-four sums for $z\mu_4$ and $w\mu_4$ forces $z^4/w^4\equiv1\bmod4$. A root of unity with this congruence is $1$: odd-order roots inject under reduction at $2$, and any nontrivial $2$-power root $\xi$ has $v_2(1-\xi)\le1$. Thus $z^4=w^4$ and the two sets coincide. This proves eventual distinctness up to Frobenius. The scaling criterion from the minimal polynomial of $b$ gives the order for every parameter, including those in proper subfields.


### Extension degree five {#proof-characters--extension-degree-five}


Fix an odd prime $p$, let $N=p^5-1$, and put $s=N/(p-1)$. For both the classical and inverted sums over $\mathbb F_{p^5}$, all sufficiently large $d$ distinguish parameters up to Frobenius. The orbit polynomial has cyclic splitting group of order $(p-1)/\gcd(p-1,dh_b)$, where $h_b=5$ if $p\equiv1\pmod 5$, $b\notin\mathbb F_p$ and $b^5\in\mathbb F_p$, and $h_b=1$ otherwise.

Write $w(j)$ for the sum of the five base-$p$ digits of the representative $0\le j<N$. For $u\in U_N$ the automorphism fixing $\zeta_p$ and raising $\zeta_N$ to the $u$th power sends $G_j$ to $G_{uj}$. Thus $w(uj)\ne w(uj')$ for any such $u$ prevents $G_j/G_{j'}$ from being a root of unity, by Stickelberger. In the recurrence argument above, the two indices must then occur in separate groups on every progression.

Let $x_i=[b]^{p^i}$, with subscripts modulo five. The sum $e_1=\sum_i x_i$ is already determined. Weight two consists of the three Frobenius orbits represented by $2,1+p,1+p^2$. For $j=1,2$ put
\[
 u_j=1-p^j+p^{2j}-p^{3j}+p^{4j}\pmod N.
\]
This odd integer satisfies $u_j(1+p^j)\equiv2\pmod N$, so it is a unit. Its signed digits, in cyclic steps of size $j$, are $(1,-1,1,-1,1)$. Doubling this vector produces a negative entry. Adding to it its shift by $\pm2j$ also produces a negative entry, since the two negative positions differ by $2j$. These are the shifts for the other pair orbit, up to rotation. Both signed sums have total two and entries at most $2\le p-1$. Cyclic borrowing at a negative position adds $p$ there and subtracts one at the next position. It terminates and strictly increases the digit sum: a borrow can be propagated to a positive digit since the raw total is positive, and it never creates an overflow. Consequently $u_j$ takes the chosen pair orbit to weight two, and both other orbits to larger weight. Their Gauss sums are pairwise separated. Each pair orbit therefore determines its sum of pair products, and adding the two gives $e_2$.

It remains to recover the product $P=\prod_i x_i=[b]^s$. We show that $G_s$ is separate from every other weight-five Gauss sum. If $p\ge11$, take $u=2p^k-1$ for a $k\in\{1,2,3,4\}$ for which it is a unit. A prime dividing both $2p^k-1$ and $N$ divides $2^5-1=31$. Modulo $31$ the order of $p$ then divides five. If the order is one, all four choices work; if it is five, at most one choice fails. As $u\equiv1\pmod{p-1}$, it fixes $s$. Any other weight-five digit vector $D$ has both a zero and a positive entry. A nontrivial cyclic shift cannot preserve its support because five is prime. Hence $2\operatorname{shift}^k D-D$ has a negative entry and all entries are at most $10\le p-1$. Cyclic borrowing raises its weight above five. For the three smaller primes the following exact check gives the same separation. Begin with the weight-five indices other than $s$, retain only those with $w(uj)=5$ at each listed multiplier $u$, and use residues modulo $N$. Each multiplier is a unit congruent to $1$ modulo $p-1$.

| $p$ | Initial indices | Successive multipliers | Surviving counts |
|:--|--:|:--|:--|
| 3 | 50 | 5, 7 | 10, 0 |
| 5 | 120 | 137 | 0 |
| 7 | 125 | 19 | 0 |

The single index $s$ gives equality of $P$ for parameters whose values agree on a progression. For five unit-modulus numbers their other elementary symmetric functions are $e_3=P\overline{e_2}$ and $e_4=P\overline{e_1}$. The complete monic polynomial of their lifts is determined; two such parameters are therefore Frobenius conjugate. Outside finitely many dimensions this works for all pairs. Finally, a nontrivial scalar preserving a Frobenius orbit must act as a five-cycle and the orbit is $b\mu_5$. This gives the condition on $h_b$ and the asserted group order by the scaling action.


### Extension degree six {#proof-characters--extension-degree-six}


For every odd prime the classical and inverted sums over $\mathbb F_{p^6}$ eventually distinguish parameters up to Frobenius. Consequently each orbit polynomial has cyclic splitting group of order $(p-1)/\gcd(p-1,dg_b)$, where $g_b$ is the greatest common divisor of the positive indices of nonzero coefficients of the minimal polynomial of $b$ over $\mathbb F_p$, as above.

Put $N=p^6-1$, $s=N/(p-1)$ and $B=N/(p^2-1)$. We separate index $2$ from the mixed weight-two indices, index $3$ from the mixed weight-three indices when $p>3$, and the norm index $s$ from all other weight-six indices when $p\ge7$. The first two separations give the second and third power sums of the Teichmüller lifts. In characteristic three the third power sum already equals the first.

Use $F(X)=X^5+2X^4-X-1$ and $H(X)=2X^5+X^2-X-1$. Both yield units at $p$, since in $\mathbb Z[X]/(X^6-1)$
\[
F(X)(3X^4-X^3+4X^2+X+1)=8,\qquad H(X)(X^5+3X^3+X^2+4X-1)=8
\]
and both values are odd. They fix the norm index because $F(1)=H(1)=1$. In order, apply $F(p)$ and $H(p)$ to the digit strings, retaining those whose weight still matches that of the indicated index after multiplication. The table gives the initial and successive counts. In its last row omit $s,2B,2pB$ from the initial set. The last two are handled separately below.

| Indices being separated | $p=3$ | $p=5$ | $p=7,11$ | All $p\ge13$ |
|:--|:--|:--|:--|:--|
| Pure weight two | $15,15,0$ | $15,0,0$ | $15,0,0$ | $15,0,0$ |
| Pure weight three | Frobenius | $50,18,0$ | $50,6,0$ | $50,6,0$ |
| Norm apart from two indices | See below | See below | $459,6,0$ | $459,6,0$ |

The last column requires only the calculation at $13$. Before borrowing, each resulting signed digit has absolute value at most twice its total weight, hence at most twelve. For $p\ge13$ all borrows are zero or one; starting at a positive signed digit, their locations depend only on the signed digits. The final weight equals the original weight plus $p-1$ times the number of borrows. The script `verify_weight_packets.py` implements the enumeration by forming every weakly increasing list of $t$ positions among the six and omitting invalid digits or members of the specified orbit.

For $p\ge7$, reduce the remaining distinction to two-digit arithmetic. Write $m=(p+1)/2$. As $u$ ranges over units modulo $p^2-1$ that are $1\pmod{p-1}$, the number of distinct residues $2u$ is
\[
m\prod_{\substack{\ell\mid m\\ \ell\ \mathrm{odd\ prime}}}(1-1/\ell)\ge4.
\]
Indeed, write $u=1+(p-1)t$. Distinct $2u$ correspond to $t\bmod m$. For each odd prime dividing $m$ one residue for $t$ modulo that prime is forbidden. The product is at least $\varphi(m)$, which is at least four for $m\ge4$ except $m=4,6$, in which cases the product itself equals four. Only $2,2p,p+1$ have two-digit weight two. Therefore some $2u$ has weight different from two. Lift $u$ to a unit modulo $N$, using the surjectivity of reduction of units onto the units of a divisor. It still fixes $s$. The six digits of $2Bu\bmod N$ repeat three copies of the two-digit word of $2u\bmod (p^2-1)$, so its weight differs from six. This separates the entire orbit of $2B$ from $s$.

Thus a progression of equalities gives three equal power sums and equal products $P$ for $p\ge7$. Newton's identities recover $e_1,e_2,e_3$, and $e_{6-j}=P\overline{e_j}$ gives the remaining coefficients. For $p=3,5$, reduction of the three power sums already distinguishes all Frobenius orbits. Here is a finite certificate. In the ring of $N$th cyclotomic integers send $\zeta_N$ to $z$ in $\mathbb F_L$ for the following prime $L$ and element of exact order $N$.

| $p$ | $L$ | $z$ | Frobenius orbits | Distinct triples of reduced power sums |
|--:|--:|--:|--:|--:|
| 3 | 8009 | 949 | 129 | 129 |
| 5 | 156241 | 12432 | 2634 | 2634 |

For the least representative $k$ of each multiplication-by-$p$ orbit modulo $N$, the triple is $(\sum_{i=0}^5 z^{tkp^i})_{t=1,2,3}\bmod L$. Primality, exact order, enumeration and pairwise distinctness are all checked in the script. Equality in characteristic zero would imply equality after this reduction. This proves the assertion also at the two small primes.


### Extension degree seven {#proof-characters--extension-degree-seven}


The same eventual distinction up to Frobenius holds over $\mathbb F_{p^7}$ for every odd prime. The cyclic splitting-group order is $(p-1)/\gcd(p-1,dh_b)$, with $h_b=7$ if $p\equiv1\pmod7$, $b\notin\mathbb F_p$, and $b^7\in\mathbb F_p$, and $h_b=1$ otherwise.

We recover the first three power sums of the seven Teichmüller lifts and their product. Let $N=p^7-1$, $s=N/(p-1)$, and write $w$ for the digit sum in base $p$. An index $t\in\{2,3\}$ is *pure* if its digits are zero except for one digit $t$. We shall separate the pure orbit from all other digit strings of weight $t$, and the norm index $s$ from all other digit strings of weight seven. As before, a unit $u\bmod N$ with $w(ua)\ne w(ub)$ separates $G_a$ and $G_b$ on every progression.

Put $F(X)=X^6+X^4-1$ and $H(X)=2-X+X^2-X^6$. Both give units modulo $N$ upon evaluating at $p$, and $F(p^j)$ also does so. Indeed, in $\mathbb Z[X]/(X^7-1)$ we have
\[
 F(X)(X^5+X^2+X-1)=2,\qquad H(X)(X^6+X^5+X^4-X^2+2)=4.
\]
The evaluated factors $F$ and $H$ are odd. For the norm use $F(p^j)$ with $j=1,2,3,4$, in that order, and in characteristic three finish with the unit $5$. All these units are $1\pmod{p-1}$ and therefore fix $s$. For the pure orbit at $t=2$ use $F(p)$. At $t=3$ use $F(p),H(p)$ if $p\ge7$, or $F(p),7$ if $p=5$. When $p=3$, the third power sum equals the first by Frobenius.

Here are the finite digit calculations. A row starts with all strings of the indicated weight outside the chosen orbit. At each multiplier $u$ retain only indices with $w(uj)=w(ut)$, taking $t=s$ for the norm. The numbers are the successive sizes of this set.

| Indices being separated | $p=3$ | $p=5$ | $p=7$ | All $p\ge11$ |
|:--|:--|:--|:--|:--|
| Weight two | $21,0$ | $21,0$ | $21,0$ | $21,0$ |
| Weight three | Frobenius | $77,7,0$ | $77,7,0$ | $77,7,0$ |
| Norm | $392,126,14,14,14,0$ | $1519,112,21,14,0$ | $1708,84,14,14,0$ | $1715,84,14,14,0$ |

The last column requires one calculation, at $p=11$. Multiplication by a listed polynomial before base-$p$ carries gives a cyclic convolution of its integer coefficients with the digit vector. For the norm multipliers all coefficients are $0,1,-1$, so every resulting signed digit has absolute value at most seven. For $H$ at weight three it is at most six. When $p\ge11$ each outgoing borrow is therefore zero or one, independent of $p$: at a position with signed entry $a$ and incoming borrow $e$, the outgoing borrow is one precisely when $a-e<0$. There is a positive signed entry, as the raw digit sum is positive. Starting after such an entry fixes the cyclic borrow sequence. The final weight is the original weight plus $p-1$ times the number of borrows. Thus equality of the compared weights is independent of $p$. To reproduce any column, enumerate the weakly increasing position lists of the given length from $\{0,\ldots,6\}$, exclude digit counts $\ge p$, form $j$ by summing $p^i$ over these lists, and apply the stated multipliers. The elementary script `verify_weight_packets.py` checks every count and both polynomial identities at the chosen primes.

On a progression of coincidences, the first three power sums and product $P$ are now equal for both parameters. Newton’s identities determine $e_1,e_2,e_3$. The other elementary symmetric functions are given by $e_{7-j}=P\overline{e_j}$ for $j=1,2,3$, since every lift has complex absolute value one. Their monic polynomials are equal, so the parameters are Frobenius conjugate. The group-order assertion follows as in degree five.

**A finite description for arbitrary extension degree.** The argument also gives an eventual classification at every fixed $q$. In any residue class modulo $M$, choose its first representative $d_0\ge2$. For each $b,c$ compare the values for just the $N-1$ dimensions $d_0+kM$, $0\le k<N-1$. If all agree, they agree throughout this class by the Vandermonde argument. If some comparison differs, equality is possible only finitely often: distinct bases among the $G_j^M$ have quotients which are not roots of unity. Along a further progression the same bases therefore stay distinct. This gives the eventual equality relation by finitely many exact algebraic computations, even without an effective bound on the last exceptional dimension. Taking $c=a^{\pm d_0}b$ gives the eventual stabilizer and hence the cyclic Galois group of each orbit polynomial.

A useful effective range holds in every extension degree. If $\operatorname{Tr}(b)\ne0$ and $d>2r(p-1)$, the inverted orbit factor already has its maximal degree $(p-1)/\gcd(d,p-1)$. Indeed $v_\pi(M_j(d))$ lies between $d\,s_p(j)-r(p-1)$ and $d\,s_p(j)+r(p-1)$. When $t\ne1$, $T(b)(1-[t])$ is a unit, so the weight-one contribution survives and has strictly smaller valuation than every term of weight at least two. This also separates two parameters of distinct absolute trace in the stated range. For classical sums the same reasoning, with $M_j=G_j^d$, works in every positive dimension.


### An effective bound in the quadratic extension {#proof-characters--an-effective-bound-in-the-quadratic-extension}


In the quadratic-field theorem one can compute a threshold for each fixed $p$. We keep $q=p^2$, $N=q-1$, and write $u_j=M_j(d)/G_j^d$ for the inverted sum and $u_j=1$ for the classical sum. On each residue class of $d$ modulo $N$, the $u_j$ are fixed algebraic numbers. In our normalization $|v_\pi(u_j)|\le 2(p-1)$.

Suppose first that $T(b)\ne T(c)$. The algebraic integer $W=T(b)-T(c)$ belongs to $\mathbb Q(\zeta_N)$, and every conjugate has absolute value at most $4$. The residue degree at $p$ is two and the field is unramified there. Thus
\[
v_\pi(W)\le (p-1)\left\lfloor \frac{\varphi(N)\log 4}{2\log p}\right\rfloor.
\]
The weight-one term has valuation at most $d+2(p-1)+v_\pi(W)$. All higher terms have valuation at least $2d-2(p-1)$.

For different Frobenius orbits with $T(b)=T(c)$, the chord argument above gives $[b]^p=-[b]$ and $[c]^p=-[c]$. Then $[b]^2-[c]^2$ is a unit at $p$. Dividing the weight-two contribution by this unit leaves
\[
G_{p+1}^d u_{p+1}(\beta\alpha^d-1),\qquad
\alpha=G_2/G_{p+1},\quad \beta=2u_2/u_{p+1}.
\]
The absolute values of the Gauss sums are $\sqrt q$, and $|u_j|$ is $1$ or $1/q$. Hence $|\beta\alpha^d|$ is $2$, $2q$ or $2/q$, none equal to one. If $\beta$ is not a local unit, the valuation of $\beta\alpha^d-1$ is bounded directly. Otherwise Yu’s theorem on $p$-adic logarithms gives an effective constant $C_{p,\alpha,\beta}$ such that $v_\pi(\beta\alpha^d-1)\le C_{p,\alpha,\beta}\log(2+d)$. The weight-two term therefore has valuation at most $2d+2(p-1)+C_{p,\alpha,\beta}\log(2+d)$. All higher terms have valuation at least $3d-2(p-1)$. Taking the maximum over the finitely many residue classes gives an effective threshold. All its inputs are explicit cyclotomic numbers. A cutoff can be obtained by increasing $d$ until the strict inequality holds and the upper bound grows more slowly than the lower bound. [K. Yu, *Forum Math.* 19 (2007), 187–280, p. 190](https://doi.org/10.1515/FORUM.2007.009) · [Y. Bugeaud, *Estimates for linear forms in logarithms*, §2, Theorem G, p. 6](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf)


### Every dimension over the fields of four, nine and twenty-five elements {#proof-characters--every-dimension-over-the-fields-of-four-nine-and-twenty-five-elements}


For $d\ge2$, all parameters in $\mathbb F_{25}^{\times}$ give different classical and inverted sums up to Frobenius. Over $\mathbb F_9$, take $\theta^2=-1$. The following table gives every additional coincidence, writing one representative for each Frobenius orbit.

| Field | Sum and number of variables | Distinct orbits with the same value |
|:--|:--|:--|
| $\mathbb F_9$ | Classical, $d=2$ | $-1,\;-1+\theta$ |
| $\mathbb F_9$ | Inverted, $d=3$ | $1,\;1+\theta$ and $-1,\;-1+\theta$ |

For both fields the orbit-degree formula $(p-1)/\gcd(p-1,dh_b)$ holds for every $d\ge2$, even in the exceptional rows. At $p=3,d=2$ the values are rational. At $p=3,d=3$ the two exceptional inverted values are $-6+9\zeta_3$ and $-15-9\zeta_3$, a pair of quadratic conjugates.

Here is a short certificate for the reduction to a finite computation. The weight-one bound just proved separates unequal Teichmüller traces when $d>12$ for $p=3$ and $d>28$ for $p=5$. In $\mathbb F_9$ the nonzero trace-zero elements are one Frobenius orbit. For $p=5$ let $\theta^2=2$, set $g=2+\theta$ and identify $[g]=\zeta_{24}$. Directly expanding the 24 terms of each Gauss sum in $\mathbb Q(\zeta_{120})$ gives $G_2/G_6=\zeta_{24}^{18}$. The verifier checks the identity by polynomial reduction modulo $\Phi_{120}$. Write this root of unity as $\rho$. The number $25(2\rho^d u_2-u_6)$ is a nonzero algebraic integer: for a nontrivial product character, $q u_j$ is a root of unity times $G_{-dj}^2$, while in the other inverted case it is $1$. For the classical sum it is $q$. Every conjugate has absolute value at most $75$. The number field $\mathbb Q(\zeta_{120})$ has degree $32$ and residue degree $2$ at $5$. Its norm therefore gives
\[
v_\pi\bigl(25(2\rho^d u_2-u_6)\bigr)\le\left\lfloor\frac{32\log75}{2\log5}\right\rfloor=42 .
\]
The weight-two term has valuation at most $2d+42-8$. For $d>42$ this is less than $3d-8$, the lower bound for every higher term. Thus it suffices to compare exact values through $d=12$ and $42$, respectively.

For the finite verification fix a generator $g$ and count tuples of product $g^k$ with sum $1$ or $0$. The count for a nonzero sum $y$ is the count for sum $1$ at product $g^k/y^d$. Appending one coordinate and summing over its value gives an integer recurrence on these two arrays. Grouping the resulting counts according to $\operatorname{Tr}(y)$ or $\operatorname{Tr}(1/y)$ gives the value as a polynomial in $\zeta_p$. Reduce modulo $\Phi_p$ before comparing. The archive gives the recurrence, a direct tuple check for small inputs, and the full orbit and degree comparisons in `verify_kloosterman.py` and `kloosterman-checks.json`.

For $\mathbb F_4$ let $\omega$ generate the multiplicative group. Both nontrivial Gauss sums are $2$ since $\operatorname{Tr}(1)=0$ and $\operatorname{Tr}(\omega)=\operatorname{Tr}(\omega^2)=1$. Fourier inversion gives $K_d(1)-K_d(\omega)=2^d$. The inverted difference is $2^d$ when $3\nmid d$ and $2^{d-2}$ when $3\mid d$. Thus the two Frobenius orbits give distinct rational values for every $d\ge1$.


## Jacobi-sum factors for Fermat curves {#proof-characters--jacobi-sum-factors-for-fermat-curves}


Let $\ell$ be an odd prime, $q=p^r\equiv1\bmod\ell$, and let $\chi$ have exact order $\ell$ on $\mathbb F_q^\times$. For $1\le k\le\ell-2$ put $J_k=\sum_x\chi(x)\chi^k(1-x)$. The degree of $J_k$ and its splitting group can be found using integers smaller than $\ell$, without summing over $\mathbb F_q$. For $u\in U_\ell$ put
\[
e_k(u)=\#\{0\le i<r:\langle up^i\rangle_\ell+\langle kup^i\rangle_\ell>\ell\},
\qquad H_k=\{v\in U_\ell:e_k(vu)=e_k(u)\ \text{for all }u\}.
\]
Angle brackets denote least positive residues. The product $\prod_{u\in U_\ell}(X-\sigma_u J_k)$ is the $|H_k|$th power of one irreducible polynomial. Its splitting field is $\mathbb Q(\zeta_\ell)^{H_k}$ and its group is cyclic of order $(\ell-1)/|H_k|$.

To prove this, write $J_k=G(\chi)G(\chi^k)/G(\chi^{1+k})$. The $p$-adic Gauss valuations, at the primes above $p$, give the factors of its ideal. With a consistent choice of character and prime labels these valuations are $e_k(u)$. Indeed the base-$p$ digit sum of $a(q-1)/\ell$, divided by $p-1$, equals $\sum_{i=0}^{r-1}\langle p^i a\rangle_\ell/\ell$ for $a\in U_\ell$. This follows by multiplying the successive residues by $p$ and recording the integer carries. Applying the identity to $a=u,ku,(k+1)u$ gives the formula. There are no other prime factors since $J_k\overline J_k=q$. Thus $H_k$ stabilizes the ideal.

An ideal-stabilizing automorphism sends $J_k$ to a unit times $J_k$. Every complex conjugate of this unit has modulus one, so the unit is a root of unity. With $\lambda=1-\zeta_\ell$ we have $J_k\equiv-1\bmod\lambda^2$. Indeed the constant term of the linear expansion of the character values is $q-2\equiv-1\bmod\lambda^2$. The sum of the exponents of $\chi(x)\chi^k(1-x)$ over $x\ne0,1$ is divisible by $\ell$: both products of the arguments equal the product of all units in the finite field, an element of order at most two. Only the root of unity $1\in\mu_{2\ell}$ is $1\bmod\lambda^2$. The ideal stabilizer therefore fixes $J_k$ itself. [Fité–González–Lario, *Canad. J. Math.* 68 (2016), §2, particularly Theorem 2.3, Lemma 2.7 and the Jacobi-sum characters](https://doi.org/10.4153/CJM-2015-028-x)

If $p\equiv1\bmod\ell$, Lemma 2.7 gives $|H_k|=3$ precisely when $k$ has order three modulo $\ell$; otherwise it is $1$. In the exceptional case the exponents $1,k,-1-k$ are cyclically permuted by $k$ and the Gauss product for $J_k$ is symmetric in these three characters. If $p$ has even order modulo $\ell$, the residues in the carry count pair with their negatives; precisely one of each pair has a carry. In this case every $J_k$ is rational.

For the smooth Fermat curve $X^\ell+Y^\ell=Z^\ell$ over this same $\mathbb F_q$, the Frobenius polynomial is the product over $1\le k\le\ell-2$ of these orbit products with roots $-\sigma_u J_k$. The sign corresponds to the definition of $J_k$ without an initial minus sign. Character orthogonality on the affine equation gives the trace formula $\#C(\mathbb F_q)=q+1+\sum_{a,b\ne0,\ a+b\ne0}J(\chi^a,\chi^b)$, with indices modulo $\ell$. Counting over all extensions and using the Davenport–Hasse lift formula $J(\chi^a\circ N,\chi^b\circ N)=(-1)^{m-1}J(\chi^a,\chi^b)^m$ for an extension of degree $m$ recovers the stated Frobenius eigenvalues. Its group is cyclic of order the least common multiple of the orbit degrees. The full polynomial is reducible for $\ell>3$; at $\ell=3$ it is irreducible precisely when $p\equiv1\bmod3$. [Fité–González–Lario, §2](https://doi.org/10.4153/CJM-2015-028-x) · [K. Conrad, *L-functions for Gauss and Jacobi sums*, Hasse–Davenport lifting](https://kconrad.math.uconn.edu/blurbs/gradnumthy/LfunctionGaussJacobi.pdf)


## Koblitz's genus-three zeta polynomial {#proof-characters--koblitz-s-genus-three-zeta-polynomial}


For $y^2+y=x^7$ over $\mathbb F_2$, Koblitz gives the irreducible Frobenius polynomial $X^6-2X^3+8$. Its group over $\mathbb Q$ is $S_3\times C_2$. Let $a=1+\sqrt{-7}$, $K=\mathbb Q(\sqrt{-7},\zeta_3)$, and $\alpha^3=a$. The two cubic radicands are $a,\overline a$, with product $8$, so $K(\alpha)$ contains every root, including $2/\alpha$. Conversely the splitting field contains both $\sqrt{-7}$ and $\zeta_3$ by cubing roots and taking quotients. In $\mathbb Q(\sqrt{-7})$, the integer $w=(1+\sqrt{-7})/2$ has norm $2$, and $2=w\overline w$ with distinct primes. Thus $a=2w$ has valuations $2,1$ at these primes and is not a cube. A quadratic extension cannot contain a root of this irreducible cubic, so $[K(\alpha):K]=3$. The involutions on $\sqrt{-7}$ and $\zeta_3$ lift by sending $\alpha$ respectively to $2/\alpha$ and to $\alpha$. They commute and both invert the order-three automorphism $\alpha\mapsto\zeta_3\alpha$. Their product is central, giving the asserted group. The element $\alpha$ itself generates a sextic field, since $\sqrt{-7}=\alpha^3-1$. [N. Koblitz, *Canad. Math. Bull.* 34 (1991), 229–235, Example 4](https://doi.org/10.4153/CMB-1991-037-6)
