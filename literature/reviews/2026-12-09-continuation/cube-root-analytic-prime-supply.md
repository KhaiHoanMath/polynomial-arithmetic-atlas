# Cube-root sections: an explicit prime supply for every n >= 10^9

9 December 2026. Independent derivation of the analytic step requested by the parent and the sparse-polynomial agent. No claim is made here about the remaining finite range; that is handled separately.

## Lemma

Let `n >= 10^9` be an integer. Define

\[
U=\frac{9n}{8},\qquad V=\frac{21n}{16},\qquad
\mathcal P_n=\{p\text{ prime}: U<p\le V,\ p\equiv1\pmod {18}\},
\qquad j_p=\frac{2p+1}{3}.
\]

Then:

1. `P_n` is nonempty, and in fact `|P_n| > 0.0294 n/log n`.
2. Every `j_p` is an integer coprime to six and satisfies
   \(n/2<j_p<n-\sqrt n\).
3. For every factorization `n=mr` with `2<=m<=r`, at least one `p` in `P_n` satisfies `m ∤ j_p` and `r ∤ j_p`.

This gives precisely the index-avoidance hypotheses of the previously audited two-cycle primitivity/alternating-containment criterion for `B_{-1/3,n}`.

## Sources and normalization

The primary prime estimates are Ramaré–Rumely, *Primes in arithmetic progressions*, Mathematics of Computation 65 (1996), 397–425, DOI <https://doi.org/10.1090/S0025-5718-96-00669-2>, Theorems 1 and 2 on printed p. 398 and **Table 1, modulus 18, printed p. 419**. Primary author PDF: <https://ramare-olivier.github.io/Maths/rumely.pdf>; publisher PDF: <https://www.ams.org/mcom/1996-65-213/S0025-5718-96-00669-2/S0025-5718-96-00669-2.pdf>.

Their modulus-18 constant is **0.003228**, not the weaker uniform constant for all moduli through 72. Their estimates use the maximum error over every `1<=y<=x`. This common-upper-endpoint formulation is important when `U<10^10<=V`.

The interval form of Brun–Titchmarsh is Montgomery–Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, Theorem 2, equation (1.10), printed p. 121, DOI <https://doi.org/10.1112/S0025579300004708>. It gives at most `2h/(phi(q) log(h/q))` primes in a reduced residue class modulo `q` in a real interval of length `h>q`.

Write

\[
\theta(x)=\sum_{\substack{p\le x\\p\equiv1\ (18)}}\log p,
\qquad L=\log n.
\]

Here `phi(18)=6`, `V-U=3n/16`, and `L>20.7`.

## 1. Eligible primes

For `V<=10^10`, Ramaré–Rumely's Theorem 2 gives

\[
\theta(V)-\theta(U)
\ge \frac{V-U}{6}-4.144\sqrt V
>\frac n{32}-4.75\sqrt n.
\]

The last inequality follows from `4.144^2*(21/16)<4.75^2`. Since `sqrt(n)>31600`, this is strictly larger than `0.0298n` throughout the asserted range.

For `V>=10^10`, apply Theorem 1 with its single upper endpoint `x=V`, including to `y=U`. The modulus-18 entry in Table 1 gives

\[
\begin{aligned}
\theta(V)-\theta(U)
&\ge \frac{V-U}{6}-\frac{2(0.003228)V}{6}\\
&=\left(\frac1{32}-\frac7{16}\,0.003228\right)n\\
&=0.02983775n>0.0298n.
\end{aligned}
\]

Thus the same lower bound holds on both sides of the threshold, with no intervening gap. Every counted logarithm is at most `log V`, so

\[
|\mathcal P_n|>
\frac{0.0298n}{L+\log(21/16)}
>\frac{0.0298L}{L+0.272}\frac nL
>0.0294\frac nL.
\]

The final rational comparison uses `L>20.7`; the function `L/(L+0.272)` is increasing. In particular the prime set is nonempty.

## 2. The divisibility condition is one reduced residue class

Write `p=1+18t`. Then

\[
j_p=1+12t\equiv1\pmod {12}.
\]

Therefore any divisor `d` sharing a factor with six automatically fails to divide `j_p`.

Suppose instead `gcd(d,6)=1`. The condition `d|j_p` is equivalent to

\[
t\equiv-12^{-1}\pmod d,
\]

so it selects a single residue class for `p` modulo `18d`. This class is reduced: it is congruent to 1 modulo 18, and modulo `d` it satisfies `2p+1=0`, so `p=-2^{-1}` is a unit. Also `phi(18d)=6phi(d)`. These checks justify Brun–Titchmarsh; no unreduced-class estimate is being used.

## 3. Excluding a small divisor m

Let `2<=m<=sqrt(n)` and first assume `gcd(m,6)=1`; otherwise there are no excluded primes. Necessarily `m>=5`.

Set `h=V-U=3n/16` and `q=18m`. Since `h/q=n/(96m)>=sqrt(n)/96>1`, Brun–Titchmarsh applies and gives

\[
\#\{p\in\mathcal P_n:m\mid j_p\}
\le\frac{n}{16\varphi(m)\log(n/(96m))}.
\tag{C1}
\]

For `m=5`, using `log 480<6.18` and `L>=20.7`,

\[
\frac{L}{64(L-\log480)}
<\frac{20.7}{64(20.7-6.18)}<0.0223.
\]

For `7<=m<=100`, one has `phi(m)>=6`. Indeed an odd integer prime to three in this range either has a prime factor at least seven or, if its only prime factor is five, is at least 25. Since `log9600<9.17`,

\[
\frac{L}{16\varphi(m)(L-\log(96m))}
<\frac{20.7}{96(20.7-9.17)}<0.0188.
\]

For `m>100`, the standard elementary bound `phi(m)>=sqrt(m)` holds for odd `m`: on each odd prime power `p^e`, the ratio `phi(p^e)/sqrt(p^e)=p^{e/2-1}(p-1)` exceeds one, and these ratios multiply. Thus `phi(m)>10`; it is an even integer, so `phi(m)>=12`. Since `m<=sqrt(n)` and `log96<4.57`,

\[
\frac{L}{16\varphi(m)\log(n/(96m))}
<\frac{L}{192(L/2-4.57)}
\le\frac{20.7}{192(20.7/2-4.57)}<0.0187.
\]

The rational functions in these comparisons decrease with `L` on the indicated domain. In all cases, the number of primes disqualified by `m` is strictly below `0.0223 n/L`.

## 4. Excluding the complementary large divisor r

Let `r>=sqrt(n)`. If `gcd(r,6)>1`, again no primes are excluded. Otherwise, simply count integers in the single class modulo `18r`:

\[
\#\{p\in\mathcal P_n:r\mid j_p\}
\le\frac{h}{18r}+1
\le\frac{\sqrt n}{96}+1.
\]

After division by `n/L`, the bound is `L/(96sqrt(n))+L/n`. Both terms decrease for `n>=10^9`. At `n=10^9`, use `L<21` and `sqrt(n)>31600` to get

\[
\frac{L}{96\sqrt n}+\frac Ln
<\frac{21}{96\cdot31600}+\frac{21}{10^9}
<0.000007.
\]

Consequently the union of primes disqualified by `m` or `r` has cardinality less than

\[
0.022307\frac nL<0.0294\frac nL<|\mathcal P_n|.
\]

An admissible prime remains for every factorization `n=mr`.

## 5. Index boundaries and the actual Newton polygon

The interval gives

\[
\frac{3n}{4}+\frac13<j_p\le\frac{7n}{8}+\frac13.
\]

In particular `j_p>n/2`. The strict upper bound `j_p<n-sqrt(n)` follows from `n/8-1/3>sqrt(n)`, valid in the whole asserted range; for instance `sqrt(n)<n/31600` makes it immediate. Thus neither index is an endpoint, the shorter cycle is strictly greater than `sqrt(n)`, and both lengths are less than `p`, since `p>9n/8>n`.

For completeness, the translated polynomial has coefficients

\[
(-1)^{k+1}\binom nk/(3k-1),\qquad0\le k\le n,
\]

up to a nonzero rational scalar. At an eligible prime `p`, all binomial multipliers are units. Among the denominators `3k-1`, the unique multiple of `p` is `2p`, occurring at `k=j_p`: because `p=1 mod 3`, a positive multiple `hp` can have residue 2 modulo 3 only when `h=2 mod 3`, and the next candidate `5p` exceeds `3n-1`. Its valuation is exactly one. The two-edge Newton polygon therefore has the same primitive slopes as in the audited half-integral argument and gives the tame inertia cycle type `(j_p)(n-j_p)`.

## Assessment

All constants, CRT hypotheses, strict endpoints, and the transition across `10^10` check out. There is no analytic obstruction at the conservative cutoff `10^9`. The proof depends on the actual modulus-18 row of Ramaré–Rumely and the interval Brun–Titchmarsh bound; replacing their constants indiscriminately can lose the margin. The separate finite bridge must reach at least `10^9` without a missing endpoint.
