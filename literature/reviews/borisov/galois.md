# Review of the Galois argument for Borisov’s abc-polynomials

[Overview and status of this AI-assisted review](../2026-12-10-borisov.md)

This review concerns the 10 December 2026 draft of *Galois groups of Borisov’s abc-polynomials*, primarily Theorems 1.1 and 1.2 and Sections 2–8. Here $a=b+c$, the positive endpoints are coprime, $n=a-2$ and $f=(bX^a-aX^b+c)/(X-1)^2$.

**Finding.** I found no counterexample or unresolved gap in the deduction from transitivity to alternating containment for $a\ne8$, or in the two exceptional degree-six calculations. The passage to the unrestricted Theorem 1.1 uses the separate irreducibility theorem. This review takes that theorem as an input for $n>148$. The finite checks below establish transitivity independently in the smaller degrees. The review is a mathematical and computational check, without formal proof verification.

## Local fields and the passage to blocks

Over the completed maximal unramified base $K$, fix the local splitting field and an individual block $B$. For each root $\alpha\in B$, the inclusion $I_\alpha\subset I_B$ puts the **same embedded field** $D$ inside $K(\alpha)$. Its degree is the size of the block orbit. Moreover, the roots of $I\alpha$ lying in $B$ are precisely the conjugates of $\alpha$ over $D$. This justifies the comparison of subfields and the use of relative differents even for nonnormal root fields. Write $s$ for the number of blocks and $k$ for their size, so that $n=sk$.

For odd $p$, put $w_i=p^i(p-1)$ and $C_i=K(\mu_{p^i})$. I checked the separation argument modulo $y^2$ at both kinds of orbit. An integral element of the root field has a residue lift in $K$, and raising it to the $p$-th power kills its linear term. At a higher level, $(\xi-1)/y^p\equiv1\pmod{y^2}$ and $e(E/C_i)=p$. Thus $p/y^{w_i}$ is also constant modulo $y^2$. In the comparison of two roots, $v(z)\ge1/p$ follows because $0<v(z)<1/p$ would give $v((1+z)^p-1)=pv(z)<1$, contradicting the exponential equation. These observations justify the linear comparison, including the exclusion of $E=C_{i+1}$.

For descent, a field $D\not\subset C_i$ with $v_p([D:K])<i$ forces $i\ge2$ and gives the two degree-$p$ steps through $D'=DC_{i-1}$. The distance bound for each of the $p-1$ nonidentity embeddings over $D'$ gives $\delta(E/D')\le w_i/p$. In the other step the leading derivative term of an Eisenstein polynomial gives $\delta(D'/C_{i-1})\le w_i/p+p-1$. The resulting upper bound falls short of $2w_i$ by

$$
(p-1)(w_i/p-p)>0.
$$

The exact tower calculation gives $2w_i+\epsilon_\zeta$. This contradiction also explains why a higher orbit cannot join a lower one that retains its full $p$-part on the blocks. For an odd prime $p\mid a$ one has $p\nmid k$. A block orbit of length divisible by $p$ would therefore have to come from a single higher level, forcing $k\mid p-1$. When $a$ has a prime-to-$p$ part greater than one, a first orbit of length $p$ lies in one block and forces $k\ge p$. When $a$ is a power of $p$, one has $\gcd(a-2,p-1)=1$. Both rule out such a block orbit. For composite $a$, the unique orbit of length $p-2$ must then meet every block orbit. Coprimality with the other lengths forces one block.

For wild inertia $P$, normality makes its orbits on a transitive inertia set equisized. Their number divides the prime-to-$p$ index $[I:P]$. Hence their size is the full $p$-part of the inertia orbit length, also at ordinary dyadic centers where a length-four group of roots can split into two pairs. In the tame order bound, telescoping along a prime-to-$p$ cycle is essential. It converts trivial action on the leading residues of the differences into pointwise fixation.

## Prime sums and the reciprocal moments

For prime $a$ and $n>148$, orient the endpoints so that $c$ is even. Write $\beta_B=\prod_{\alpha\in B}\alpha$, $z_B=1/\beta_B$ and $S_j=\sum_B z_B^j$. Both $s$ and $k$ are odd. The nonunit valuations give the denominator bound $c^{jk/b}$ for $S_j$. The sum of the direct block products has positive dyadic valuation because every orbit consisting of all-unit blocks has even length and constant residue. This excludes equality with the odd integer $s$. For $s=3$ and $b,c>k$, the denominator of that sum leaves an odd quotient of $b$ smaller than six divisible by every prime of $b$. Thus $b=3^r$ or $5^r$, with $r\ge3$, and $b>3k/2$. Failure of $S_1=3$ would force $c=2^e$, $e\ge6$, and $k/b\ge1-2/e$, a contradiction.

For $s\ge5$, the variance estimate uses $\prod_B|1-z_B|\ge X$ and $\prod_B|z_B|=X-1$. The two products play different roles. The first gives a lower bound by the arithmetic–geometric mean inequality. The second bounds the sum of squares from above. The four rational comparisons in the draft reproduce $Y>4s/3$ and $X>4s^2$. To make the higher-moment estimate explicit, for $c>2$ one has

$$
1-\frac{(s-2)k}{b}>\frac2s\left(1-\frac{s-2}{2(X-1)}\right),
\qquad a^{2/s}=c^{2/s}Y\ge4Y.
$$

These inequalities give the stated contradiction by concavity. The case $c=2$ uses the strict denominator bound below two. After Newton’s identities and the estimate for the negative block product, the relation $(1-z_B)^s=a/c$ fixes the nonunit count of every block. The final reduction at $q\mid s$ for $c=2$ is valid with multiplicities, since only two reciprocal roots have positive valuation.

## Powers of two

The dyadic descent uses the integral series $L$ with zero constant term. In particular $v(2L(\alpha))>1$, as required for convergence of the dyadic exponential. With $t=v(\alpha'-\alpha)$, the exponential correction in the quotient of the two roots of unity has valuation at least $1+t$ after subtracting one. Since $v(\xi'/\xi-1)\le1$, one gets $t\le1/2$, and the square term then gives exactly $2t$. Hence the relative different over $DJ$ equals $h=\delta(C_i/J)$. Comparing the towers forces $h\le1$, impossible for a ramified quadratic extension in residue characteristic two.

The exclusion of odd $k$ uses both the dichotomy for proper subfields and the separate exclusion of $E_2$ from the cyclotomic tower. For even $k$ the smallest participating level in a block orbit of length $2^j$ is $j+1$. Its block field is $C_{j+1}$, and every participating level contributes $2^i(i-j)+1$ to the ordered difference valuation. This accounts for the square on each unordered difference in $V$. At an odd endpoint prime let $t$ count the nonunits and $h_B$ count those in $B$, after reversal if necessary. The mixed contribution is $-r(k-\sum_Bh_B^2/t)$. The sign agrees with the denominator of $V$. The archimedean comparison, the binary weight estimate and the rational estimates in Section 6 give contradictory bounds for $W$ throughout $a\ge2^{20}$.

## Classification and finite checks

I checked the alternatives used in Section 7 against [Guralnick–Perkinson, Theorem 2.17](https://arxiv.org/pdf/math/0503015#page=10), [Müller, Theorem 3.3](https://www.numdam.org/item/ASNSP_2013_5_12_2_369_0.pdf#page=6) and [Jones, Theorems 1.1–1.2](https://arxiv.org/pdf/1209.5169#page=1). In particular the unequal cycle lengths $b,c-2$ with $1<c-2<n/2$ exclude the infinite projective cases in Müller’s list. The product alternatives require $m\mid c-2$ when $n=m^2$. For composite $c$, a nontrivial coordinate projection of wild inertia forces the tame power to fix an entire slice pointwise, leaving only that coordinate available for its action. This validates the subsequent contradiction with cycle lengths. For the three small offsets the one-fixed-point and full-cycle cases match Jones’s hypotheses.

Both supplied programs, `small_check.py` and `power_two.py`, passed. Two additional computations gave the following independent checks.

- **Good-prime factorizations.** With python-flint 0.9.0, exact division of the original trinomial modulo each prime and dense factorization reproduced all 3,422 isolated prime cycles, 29 auxiliary reductions and both sextic cycle types. Across 11,092 distinct triples $(a,b,\ell)$, intersecting the subset sums of the factor degrees ruled out every proper factor of degree at most $n/2$ in all 3,428 representatives. Each transitivity certificate uses at most seven primes, all at most 283. The degree-one case requires none.
- **Dyadic enumeration.** Testing all 4,852,110 eligible triples $(u,c,s)$ for $3\le u<20$ without the bound $s^2<4a$ left exactly the same eleven candidates. The check used only $(t+p-2)\mid k\gcd(t,p-2)$ in place of the stronger divisor condition when $g=1$ and $t>k$. Each survivor satisfies the exact integer inequality
  $$
  \prod_{p^r\parallel b}p^{\lfloor bL_b(p,3,r)\rfloor}>c\,6^{a-2}.
  $$
  Hence $W>\log6>1.49$, contradicting the three-block bound without rounding a logarithm in the lower estimate.

To repeat these supplementary checks, run the following commands in `scripts/borisov_complete`. Each row of the resulting transitivity file gives $a,b$ followed by the retained primes.

```sh
python3 -B abc-galois-dense.py small_witnesses.txt abc-galois-frobenius.txt
python3 -B -S abc-galois-dyadic.py
```
