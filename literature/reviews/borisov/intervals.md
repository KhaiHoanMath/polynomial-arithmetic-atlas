# Audit of the irreducibility certificates for Borisov’s abc-polynomials

[Overview and status of this AI-assisted review](../2026-12-10-borisov.md)

**10 December 2026.** Both finite enumerations left zero candidates. The two Arb searches at 160 and 224 bits excluded every terminal box and produced byte-for-byte matches to the supplied reports. The full dyadic search matched its report except for elapsed time. A separate implementation of the exclusion rules accepted every leaf using both dyadic arithmetic and 192-bit Arb. The rational boundary checks and all 46 strict comparisons for the large range and its transitions passed. I found no missing range or incorrect rounding direction in the tests of Sections 8–11 and Appendix A of `borisov_abc_irreducibility.tex`.

The certificate concerns $(bX^{b+c}-(b+c)X^b+c)/(X-1)^2$ for coprime positive integers $b,c$ with $a=b+c\ge3$. Its conclusions use the mathematical lemmas in Sections 2–7, including the local packet theorem, the exact discriminant identity and the denominator argument. The review checks the implementation of their consequences. It does not constitute a formal proof of those lemmas.

## Exhaustion of the finite range

Reversal permits $b<c$. The finite ranges are $b=1$, $3\le a<1000$ and $2\le b<c$, $a\le14000$. Direct counting by greatest common divisors confirmed the count of 29,777,769 pairs obtained from the totient formula. The initial count includes pairs that the mathematical prefilters eliminate together.

For a smaller factor of degree $d\le (a-2)/2$ and leading coefficient $u$, the local count at $p^r\parallel b$ is $c\,v_p(u)/r\le d<c$. Thus $v_p(u)<r$. When $b>1$, the obstruction to monic factors gives $u>1$, so some exponent $r$ must have a prime divisor in common with $c$ and hence outside $b$. Both prefilters in `verification/finite.py` follow. Neither is applied at $b=1$.

I checked all 34,546 packet sets for $2\le T\le14000$ and $p\mid T$ by a separate calculation. Put $m=T/p^r$. After removing the optional packet $p-2$ and dividing the other weights by $p$, the initial possible sums are $0,\ldots,m-1$. At level $i\ge1$, add zero through $m$ copies of $(p-1)p^{i-1}$. Before this addition the maximum is $mp^{i-1}-1$. For $m\ge p-1$ the translated intervals have no gaps, by induction. For $m<p-1$ the translates are disjoint and multiplication of the corresponding geometric sums gives coefficients in $\{0,1\}$. Restoring the factor $p$ and the optional packet gives precisely the computed bitsets, including the binary case.

| Stage of the bitset calculation | Retained |
|---|---:|
| Pairs after the degree test at $a$ and the exponent tests | 1,158,926 |
| Leading coefficients after the local tests at $b$ | 19,275 |
| Endpoint choices after the local tests at $c$ | 731 |
| Endpoint and parity choices after three congruences | 35 |
| Complete degree tuples | 0 |

The scalar check in `independent_finite.py` enumerates divisors $u>1$ of $b/\operatorname{rad}(b)$ for $b>1$. The least common multiple of the reduced denominators of $v_p(u)/r$ must divide $c$. Writing $c$ as a multiple of it reduces the permitted degrees to the intersection of the local intervals of length $b-2$ with the smaller-degree bound. At $b=1$ the program treats every $2\le c\le998$ separately. The residue test $p\mid k(k+2)$ for the unit count $k$ follows because only the packet $p-2$ can have nonzero size modulo $p$. At $a=p^r$ with $r\ge2$ the large packet at the sole center cannot belong to the smaller factor, giving $d\le a/p-2$. The possible binary split at a different center does not arise here.

The scalar stages retained 1,079,929 leading assignments, 88,592 degree assignments, 119 after the first three congruences and local tests at $c$, 51 after the complementary congruence and 17 after the prime-power degree bound. All 17 failed an annular inequality for one of the two factors.

## Exhaustion of the interval range

For $b\ge2$, the remaining finite interval is $9.5\le N=\log a\le1000$. The certified inequalities $\log14000>9.5$ and $\log2>11/16$ ensure overlap with the integer range and coverage of $t=-\log(b/a)$ in each slab ending at $N_1$, where $11/16\le t\le N_1$. Also $0\le x=d/a\le1/2$. Both endpoints $u,v$ of the smaller factor are at least two and coprime. The finite endpoint grid overlaps the two continuous regions at 35.

| Region | Initial boxes | Interior cuts | Excluded leaves | Maximum depth |
|---|---:|---:|---:|---:|
| 698 ordered coprime pairs with $2\le u,v\le35$ | 155,654 | 58,407 | 214,061 | 21 |
| $u\ge35$ | 340 | 14,443 | 14,783 | 20 |
| $v\ge35$ | 340 | 27,758 | 28,098 | 20 |
| Total | 156,334 | 100,608 | 256,942 | 21 |

I separately parsed the stream on the common integer grid obtained by scaling all coordinates by $2^{36}$. Every cut was strictly interior, both closed children were traversed, and the last record ended exactly at the last leaf. There were 45,050 cuts in $N$, 25,702 in $t$ and 29,856 in $x$. The regenerated uncompressed stream matched the supplied stream exactly. The forest identity gives $2\cdot256942-156334=357550$ nodes. The proof of coverage comes from the complete grids and the two-child subdivision at each cut.

## Checks on the exclusions

- **Radii and degrees.** Both implementations certify a positive residual at each proposed upper radius. The reciprocal formula evaluates the residual divided by the positive number $\beta=b/a$. Bounds on $x$ use both factors, with $y=1-x-2/a$ enclosed by reversing the bounds on $x$ and $1/a$. The reduction of the smaller factor’s admissible degree uses necessary conditions only.
- **Fixed endpoints.** The two trace upper bounds use, respectively, the number of interior roots and the secant of a convex hyperbolic sine expression. If the normalized bound is below one, the first denominator can lie on either endpoint. The code removes the primes of $uv$ from each candidate $\ell|K'|$ and takes the larger surviving upper budget across alternatives. A remainder of one is impossible since every prime of $a$ is outside $uv$. The code takes ceilings at lower endpoints for exponent lower bounds and floors at upper endpoints for upper bounds.
- **Prime sums.** The primary solver charges the exact decreasing rates in increasing prime order, bounding each assigned mass and rate from above. Every trial integer $n\ge0$ gives the valid upper bound $nq+wp^{1-n}/(p^2-1)$. The replay uses a different bound, charging a pivot rate to the whole budget and adding positive excesses at eligible smaller primes. Thus neither a floating-point minimizer nor agreement of the two numerical upper estimates is required.
- **Continuous endpoints.** Concavity gives independent endpoint minima for each degree variable. The identity $\max(\min_i G_i,\min_j H_j)=\min_{i,j}\max(G_i,H_j)$ and affinity of the nonunit estimate in $\beta$ justify all eight endpoint triples. For each triple the solver minimizes three functions over the endpoint rectangle, namely the two quadratic expressions and their pointwise mean. The largest of the three lower bounds is valid uniformly. The replay may stop on the first sufficient bound for that triple. Each individual minimum uses a certified derivative sign, the unrestricted vertex, or a weaker linear bound obtained by dropping a nonnegative quadratic term. Rounding of the shared degree and budget arguments is explicitly checked upwards.
- **Arithmetic.** The dyadic checker uses directed integer quotients and shifts, a 128-bit mantissa target, and 192-bit series calculations. The logarithm remainder after degree 121 is at most $18/(8\cdot123\cdot3^{123})$, and the exponential remainder through degree 30 on $[0,1/16]$ is at most $16/(15\cdot16^{31}\cdot31!)$. Both are below one series grid unit. Additional tests compared 6,097 dyadic inputs against 4,608-bit Arb enclosures and 10,000 interval pairs against exact rational operations. These sample checks supplement the directed-rounding argument.

## Reproduction

Run the following check in `scripts/borisov_complete/companion` with CPython 3.12 and assertions enabled. All 23 entries in the supplied manifest passed before the runs. The standard-library verifier copies the sources and cut stream into a temporary directory. Saved numerical reports never serve as premises.

```sh
python -B -S check.py
```

For additional checks in a writable copy, the first command below uses only the standard library. The remaining commands used CPython 3.12.16 and `python-flint==0.9.0` linked against FLINT 3.6.0. Some commands regenerate reports in place.

```sh
python -B -S dyadic/check_dyadic.py
python -B verification/verify.py --precision 160 --out run_160.json
python -B verification/verify.py --precision 224 --out run_224.json
python -B replay/generate.py
python -B replay/replay.py --arb
```

The additional script `abc_certificate_extras.py` reproduces the independent packet, pair, partition and arithmetic checks. Run `python -B -S abc_certificate_extras.py PATH_TO_COMPANION` from its own directory. To include the 4,608-bit comparison, use `python -B abc_certificate_extras.py PATH_TO_COMPANION --arb` with the optional package installed. The additional script checks the partition structure. The companion replay supplies the proof at each leaf.
