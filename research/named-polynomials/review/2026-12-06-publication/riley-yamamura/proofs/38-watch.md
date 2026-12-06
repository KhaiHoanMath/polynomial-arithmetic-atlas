# Yamamura’s logarithmic sections

**Khai-Hoan Nguyen-Dang · 6 December 2026**

For $n\ge1$, put $F_n(X)=1+\sum_{j=1}^n X^j/j$ over $\mathbb Q$. All $F_n$ are irreducible and their groups contain $A_n$. Yamamura conjectured that the group is $S_n$ for every $n\ge1$. Cullinan and Gajek-Leonard prove this for $n\not\equiv1\pmod4$, odd powers of primes, and $n=mq$ for each fixed $m$ and sufficiently large primes $q$. They cover every prime $q$ for $m=3,5,7$. Their introduction attributes the irreducibility and alternating-group containment to Shokri, Shaffaf and Taleb. [Cullinan–Gajek-Leonard, *Integers* 25 (2025), A39, §1, Theorems 1 and 3, §5, Proposition 2](https://math.colgate.edu/~integers/z39/z39.pdf) · [Shokri–Shaffaf–Taleb (2019)](https://doi.org/10.1142/S1793042119500623)

**Contribution of these notes.** We prove a quantitative density-one theorem: at most $O(\sqrt x)$ degrees $n\le x$ can have group smaller than $S_n$, with a power saving among nonsquares. We also prove that, for every fixed finite set $S$ of primes, the discriminant tests at these primes miss $\gg_S\sqrt x$ symmetric examples at square degrees, and settle every prime cofactor at $m=9,11,13,15,21$. The finite certificates cover every degree through $10^9$ and every square degree through $10^{16}$. These are results of the present notes by Khai-Hoan Nguyen-Dang; the preceding irreducibility and alternating-containment theorems are published inputs. No earlier quantitative density-one result for this logarithmic family was located in the primary sources reviewed on 6 December 2026. The all-degree conjecture remains open.


## Local tests for the discriminant {#proof-watch--local-tests-for-the-discriminant}


Write $D_n=\operatorname{disc}(F_n)$. Since $F'_n=(X^n-1)/(X-1)$ and the leading coefficient of $F_n$ is $1/n$, the resultant formula gives

$$D_n=(-1)^{n(n-1)/2}n\prod_{\zeta^n=1,\ \zeta\ne1}F_n(\zeta).$$

For $n\ge2$, a nonsquare $D_n$ forces $S_n$. For the local tests in this section assume $n\equiv1\pmod4$, so the displayed sign is positive. If $p\nmid n$, the roots $\zeta$ reduce bijectively to the $n$th roots in $\overline{\mathbb F}_p$. The product of all nontrivial $n$th roots is 1 because $n$ is odd. [Cullinan–Gajek-Leonard, equations (1)–(2), p. 2](https://math.colgate.edu/~integers/z39/z39.pdf)

**An odd-prime test.** Suppose $p\le n$ is odd with $p\nmid n$. Set $P=p^{\lfloor\log_p n\rfloor}$, $t=\lfloor n/P\rfloor<p$, $G_n=(X^n-1)/(X-1)$, and $H_t(X)=\sum_{h=1}^t X^{h-1}/h$ over $\mathbb F_p$. After multiplication by $P$, precisely the terms of $F_n$ of degrees $hP$ survive modulo $p$. Thus $P F_n(\zeta)\equiv\zeta^P H_t(\zeta^P)$. Raising roots to the $P$th power permutes the $n$th roots. Consequently

$$P^{n-1}D_n\equiv n\operatorname{Res}(G_n,H_t)\pmod p.$$

The left scaling is a rational square. A nonzero nonsquare residue therefore certifies $S_n$. Two cases simplify the computation.

- For $n/2<p<n$, $H_t=1$. The test is $(n/p)=-1$ in Legendre-symbol notation.
- Whenever $p\ge5$ and $2P\le n<3P$, one has $H_t=1+X/2$. The upper-third prime test is the special case $P=p$. Its product over the nontrivial roots is $(2^n+1)/(3\cdot2^{n-1})$, by evaluating $X^n-1$ at $-2$ and removing the factor $3$. Thus $(3n(2^n+1)/p)=-1$ suffices.

**A dyadic test.** Suppose $n\ge9$, let $N=2^{\lfloor\log_2n\rfloor}$, and set $j=\lfloor4n/N\rfloor$. Then $N^{n-1}D_n$ is an odd 2-adic integer and

| $j$ | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- |
| $N^{n-1}D_n\pmod8$ | $3n$ | $7n$ | $n$ | $5n$ |

Any entry that differs from $1\pmod8$ gives $S_n$. To prove the formula, write $T=\mu_n\setminus\{1\}$ in the integers of an unramified extension of $\mathbb Q_2$. On $T$,

$$NF_n(X)X^{-N}\equiv1+2U(X)+4V(X)\pmod8,$$

where $U=X^{-N/2}+\mathbf1_{n\ge3N/2} X^{N/2}/3$ and $V=\sum_{1\le h\le j,\ h\text{ odd}}X^{(h-4)N/4}/h$. This just lists the denominators $k\le n$ for which $v_2(N/k)<3$; the original constant contributes $0\pmod8$. Write $\operatorname{Tr}U=\sum_{\zeta\in T}U(\zeta)$ and $e_2(U)=\sum_{\{\zeta,\xi\}\subset T}U(\zeta)U(\xi)$. Expanding the product gives

$$N^{n-1}D_n/n\equiv1+2\operatorname{Tr}U+4\bigl(\operatorname{Tr}V+e_2(U)\bigr)\pmod8.$$

Each displayed monomial has nonzero exponent of absolute value less than $n$, hence trace $-1$. Thus $\operatorname{Tr}U=-1$ or $-4/3$, and the parity of $\operatorname{Tr}V$ is the number of odd $h\le j$. To see $e_2(U)\equiv1\pmod2$, put $A(\zeta)=\zeta^{N/2}$, $B=A^{-1}$. Both sets of values permute $T$, so $e_2(A)=e_2(B)=1$ by the coefficients of $G_n$. In the two-term case reduce modulo 2 and use

$$e_2(A+B)=e_2(A)+e_2(B)+(\operatorname{Tr}A)(\operatorname{Tr}B)-\operatorname{Tr}(AB)\equiv1\pmod2,$$

since $\operatorname{Tr}(AB)=n-1$. Substitution gives the four residues in the table.


## How many degrees can remain? {#proof-watch--how-many-degrees-can-remain}


**Theorem (Khai-Hoan Nguyen-Dang).** Let $E(x)$ count the integers $1\le n\le x$ for which $\operatorname{Gal}(F_n/\mathbb Q)\ne S_n$, and let $E_{\rm ns}(x)$ count the nonsquare integers in that set. There is an absolute $0<\eta<1/2$ such that
$$
 E_{\rm ns}(x)\ll x^{1/2-\eta},\qquad
 E(x)\le \frac{1-\sqrt{6/7}}{2(1-2^{-1/2})}\sqrt{x}+O(x^{1/2-\eta}).
$$
The coefficient of $\sqrt{x}$ is about $0.126633$. These are upper bounds; they do not assert the existence of exceptional degrees. In particular the proportion of symmetric groups tends to one. The proof separates nonsquare degrees from square degrees and uses no numerical verification of the conjecture. Nguyen-Dang formulated this density question explicitly in October 2026. [Nguyen-Dang, v3, p. 46, “The logarithmic discriminant”](https://hexagonmath.org/pdf/2610.00527v3)

**Proof for nonsquare degrees.** By the published theorem, every exceptional degree satisfies $n\equiv1\pmod4$. Write $n=ds^2\equiv1\pmod4$ with $d>1$ squarefree. Then $d\equiv1\pmod4$. The Jacobi symbol $\chi_d=(\cdot/d)$ is the primitive quadratic character of conductor $d$. If the group is smaller than $S_n$, the one-term prime test and quadratic reciprocity give
$$\chi_d(p)=(d/p)=(n/p)=1\qquad(n/2<p<n).$$
For $X\le n\le3X/2$ use the prime interval $I=(3X/4,X)$. For $3X/2<n\le2X$ use $I=(X,3X/2)$. In either case $I\subset(n/2,n)$ and its length $h$ is comparable to $X$.

We first exclude all $1<d<Q=X^\theta$ for a sufficiently small absolute $\theta>0$. Let $y$ be the upper endpoint of $I$, and put $\psi(y,\chi)=\sum_{m<y}\chi(m)\Lambda(m)$. Gallagher's prime number theorem bounds the sum over primitive characters of conductors below $Q$ of the absolute increments of their corrected $\widetilde\psi$ by
$$a_1\Delta h\exp(-a_2\log y/\log Q),\qquad 0<\Delta\le1.$$
For the trivial character the correction is $-y$. For the possible exceptional real character it is $+y^\beta/\beta$ with $0<\beta<1$; the remaining characters have zero correction. Choose $\theta$ small enough that $Q^{a_0}<y/Q<h<y$ and $a_1\exp(-a_2/\theta)<1/8$. The remaining hypothesis $\log y\le(\log Q)^2$ holds for large $X$. The ordinary increment of $\psi$ is then at least $7h/8$. The increment for any real nonprincipal character of conductor below $Q$ is at most $h/8$, since removing the possible exceptional correction decreases it. If all primes in $I$ had $\chi_d(p)=1$, the two increments would differ only on proper prime powers or an endpoint, contributing $O(\sqrt X\log^2 X)$. This is impossible. [P. X. Gallagher, *Invent. Math.* 11 (1970), 329–339, Theorem 7, p. 337](https://doi.org/10.1007/BF01403187) · [Y. Motohashi, *Lectures on Sieve Methods and Prime Number Theory*, §6.2, Theorem 17, p. 154](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr72.pdf)

There are $K\gg X/\log X$ primes in either $I$. The quadratic large sieve, with coefficients equal to their indicator, gives
$$
 \sum_{d\le2X}^{*}\left|\sum_{p\in I}(p/d)\right|^2
 \ll_\epsilon X^{1+2\epsilon}K ,
$$
where the star restricts to odd squarefree integers. Each remaining exceptional kernel contributes $K^2$. Hence there are $O_\epsilon(X^{2\epsilon}\log X)$ such kernels, each at least $Q$ and each giving at most $\sqrt{2X/Q}$ possible $s$. Their total contribution is therefore $O_\epsilon(X^{1/2-\theta/2+2\epsilon}\log X)$. Taking $\epsilon=\theta/16$ and absorbing the logarithm gives $O(X^{1/2-\theta/4})$. Summing over dyadic $X$ proves the first bound with $\eta=\theta/4$. In particular every fixed nonsquare square class has at most finitely many possible exceptions. [D. R. Heath-Brown, “A mean value estimate for real character sums,” *Acta Arith.* 72 (1995), 235–275, Theorem 1, p. 237](https://doi.org/10.4064/aa-72-3-235-275) · [Journal PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf)

**Square indices.** Even squares already have group $S_n$. Every odd square satisfies $n\equiv1\pmod8$. Of the four dyadic residues only the third can be one. With $n=s^2$, a surviving odd $s$ must therefore lie in one of the intervals
$$[A 2^{j/2},B2^{j/2}),\qquad A=\sqrt{3/2},\quad B=\sqrt{7/4}.$$
Up to $T=\sqrt x$ the number of odd integers in this union is half its total length with error $O(\log x)$. The ratio of that length to $T$ increases on each selected interval and decreases in the intervening gap. At $T=B2^{j/2}$ its value is at most $(1-A/B)/(1-2^{-1/2})$ by geometric summation. Combining this count with the nonsquare estimate proves the second bound.

The same windows give a degree-uniform assertion on geometric sequences. Fix any odd square $m$ and any odd integer $b>1$. Among $n=m b^{2a}$ the dyadic test alone proves $S_n$ for a set of exponents $a$ of natural density $1-\log_2(7/6)=0.777607\ldots$. Indeed $\log_2m+2a\log_2 b$ is equidistributed modulo one, since $\log_2 b$ is irrational. The excluded arc runs from $\log_2(3/2)$ to $\log_2(7/4)$. [H. Weyl, *Math. Ann.* 77 (1916), 313–352](https://doi.org/10.1007/BF01475864)

**Proposition (Khai-Hoan Nguyen-Dang; finite sets of places).** For every finite set $S$ of primes there are $\gg_S\sqrt x$ square degrees $n\le x$ with group $S_n$ for which $D_n$ is a square in every $\mathbb Q_p$, $p\in S$. Thus no fixed finite list of nonsquare-discriminant tests can certify all the symmetric examples in this family. For example at $n=49$ the two-adic unit is $1$ modulo eight, and the odd-prime test gives a square unit at three. The prime $19$ detects the full group because $3n(2^n+1)\equiv-1\pmod {19}$.

For each odd $p\in S$ put $L_p=\mathrm{lcm}(1,\ldots,p-2)$. Impose $s\equiv1\pmod M$, where $M$ is an even common multiple of $p(p^{L_p}-1)$ for these $p$, and let $n=s^2$. For $n\ge p$ the local polynomial $H_t$ has degree at most $p-2$ and nonzero constant term. All its roots lie in $\mathbb F_{p^{L_p}}^\times$, so $\alpha^n=\alpha$ at each root. Hence $G_n(\alpha)=1$ if $\alpha\ne1$, and $G_n(1)=n\equiv1\pmod p$. The leading coefficient of $H_t$ raised to $n-1$ is also one. The odd-prime resultant formula now gives $P^{n-1}D_n\equiv1\pmod p$, including the constant case $H_1=1$. Hensel's lemma gives a $p$-adic square at each listed odd prime. The binary window $3\cdot2^{j-1}\le n<7\cdot2^{j-2}$ gives a square in $\mathbb Q_2$ as well.

To exhibit a prime that detects $S_n$, choose an odd prime $q>\max(S\cup\{3\})$ coprime to $M$. Since $2^q-1\equiv7\pmod {12}$, the Jacobi symbol $(3/(2^q-1))$ is $-1$. Some prime $p\mid2^q-1$ therefore satisfies $(3/p)=-1$. The order of $2$ modulo $p$ is $q$ and is odd, so $(2/p)=1$. Also $p>q$ and $p\notin S$. Add the compatible conditions $q\mid s$, $s\equiv1\pmod p$. If $2p^h\le n<3p^h$, then $t=2$ in the odd-prime test and $2^n\equiv1\pmod p$. The test has character $(6n/p)=(6/p)=-1$, proving $S_n$.

There are integers $h$ with bounded gaps for which $0.60\cdot2^j<p^h<0.70\cdot2^j$ for some integer $j$. Indeed $\log_2p$ is irrational, and its multiples return to every open arc of the unit circle with bounded gaps, by density and compactness. For these $h$ the whole binary window lies in $[2p^h,3p^h)$. The interval of square roots has length comparable to $p^{h/2}$ and contains the requisite proportion of the fixed congruence class of $s$. The bounded gaps let us choose such a window below $x$ with $p^h\gg_S x$, proving the stated lower bound.


## Prime cofactors and a finite certificate {#proof-watch--prime-cofactors-and-a-finite-certificate}


For fixed $m$ put $G_m=(X^m-1)/(X-1)$, $C_m=1/m+\sum_{h=1}^{m-1}X^h/h$, $X(m)=\operatorname{Res}(G_m,C_m)$ and $Y(m)=\sum_{h=1}^m1/h$. If $q>m$ is prime, $n=mq\equiv1\pmod4$, and $q$ divides neither numerator, the valuation calculation in Cullinan–Gajek-Leonard, Theorem 5, gives $v_q(D_n)$ odd. We use the union of the two sets of prime divisors, as required in their proof on p. 8. This leaves a finite check of prime divisors and primes $q\le m$. [Published computation, §§4–5, especially pp. 8 and 10–11](https://math.colgate.edu/~integers/z39/z39.pdf)

For $m=9$, the five remaining $q$ with $9q\equiv1\pmod4$ are $5,37,229,7129,98481394090065580021$. The dyadic residues are respectively $3,3,7,5,5$. This includes the large exceptions discussed on p. 11 of the paper. For $m=11,13,15$ the same process leaves respectively $7,5,7$ candidate primes. Every candidate is settled by the dyadic test except $m=15,q=7$. At $n=105$, $p=23$ the odd-prime resultant has square class $7$ modulo $23$, a nonresidue. At $m=21$ there are eleven candidates. Nine have dyadic witnesses. The remaining two are $q=5$, already treated at degree 105, and $q=2911359469846237082261$, for which the local resultant has square class $6$ modulo $17$. The accompanying JSON records the exact factors and each witness. The verifier recomputes the rational resultants and verifies each local test. A recursive primality certificate for every listed factor supplies a unit of exact order $p-1$ modulo $p$, and multiplying the certified primes recovers each numerator.

**Square degrees with a varying prime factor.** Let $m$ be an odd square, let $p>m$ be an odd prime, and put $n=mr$ with $r=p^{2a}$, $a\ge1$. When $X(m)$ and $Y(m)$ are units at $p$,
$$
 \left(\frac{r^{n-2}D_n}{p}\right)=\left(\frac{mX(m)}p\right).
$$
Here a Legendre symbol of a rational $p$-adic unit means its residue character. In fact $rF_n(X)\equiv\sum_{h=1}^{m}X^{hr}/h\pmod p$. The reduction of $G_n$ has multiplicity $r-1$ at $1$ and multiplicity $r$ at each other $m$th root of unity. Raising these other roots to the $r$th power permutes them. Since $D_n=n\operatorname{Res}(G_n,F_n)$, this gives
$$
 r^{n-2}D_n\equiv mY(m)^{r-1}X(m)^r\pmod p.
$$
The factor $r^{n-2}$ is a square. Thus, if $mX(m)$ is a rational nonsquare, the primes $p$ for which its quadratic character is $-1$ certify $S_{mp^{2a}}$ for every $a\ge1$. These primes have relative natural density $1/2$, by the prime number theorem in arithmetic progressions, and excluding the finitely many divisors of $X(m)Y(m)$ leaves that density unchanged. At $m=9$, for example, $X(9)\equiv-1\pmod{11}$. This proves $S_{9\cdot11^{2a}}$ for every $a\ge1$.

This conclusion applies to all 49,999,999 odd squares $9\le m\le10^{16}$. Indeed $m X(m)=m\operatorname{Res}(G_m,F_m-1)$. Every odd-prime unit test above gives the same normalized residue for this number and for $D_m$, because its normalization kills the subtracted constant modulo $p$. The dyadic normalization kills it modulo eight for $m\ge9$. The square-degree check below provides such a unit for every odd square in this range except $25$. Here $7^{24}\cdot25X(25)\equiv5\pmod7$, a nonsquare. The universal conjecture for square degrees remains open.

The exhaustive computation for $1\le n\le10^9$ gives 750,000,003 degrees by the published results (including $1,5,25$), 192,108,862 by the dyadic test, 57,887,255 by the one-term prime test, and 3,880 by the two-term test. For unit checks at small degrees the independent rational resultants for $n=9,13,\ldots,185$ agree with all 45 dyadic residues and 996 odd-prime character values. The companion programs give reproducible certificates for these finite assertions. The density estimate and fixed-square-class statement do not rely on the computation.

Two further programs verify every positive square degree through $10^{16}$. Among the 100,000,000 squares, the published theorem handles the 50,000,000 even squares and degree one. The dyadic test handles 38,757,941 odd squares and the two-term test handles 11,242,057. The unit at $p=7$ handles $25$. The first program searches primes upward from $n/3$ with FLINT, and the independent replay searches downward from $n/2$ with Euler's criterion and twelve strong-prime bases. Both cover the entire range. [Sorenson–Webster, *Math. Comp.* 86 (2017), Theorem 1.1 for the primality bound](https://doi.org/10.1090/mcom/3134)
