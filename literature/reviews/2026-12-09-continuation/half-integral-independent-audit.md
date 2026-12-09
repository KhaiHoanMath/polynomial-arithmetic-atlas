# Independent audit: three complete half-integral Taylor families

Date: 9 December 2026. Reviewer: the hypergeometric research agent, independently of the authoring agent. This records mathematical and computational checks, not human peer review or certification of the entirety of any cited preprint.

## Scope and conclusion

I reviewed `sparse/taylor-new/half-integral-complete.html`, its manifest, and `check_half_integral_complete.py`. The proposed theorem is that

\[
B_{a/2,n}(x)=\sum_{j=0}^{n}\frac{(a/2)_j}{j!}x^j
\]

is irreducible over the rationals for every integer `n >= 1` and each `a` in `{-1,3,5}`. Its group is `S_n` for `a=-1`. For `a=3,5`, its group is `A_n` precisely when

\[
n=2a r(r+1),\qquad r\ge1,
\]

and is `S_n` in every other degree. The convention in degree one is the trivial group `S_1`.

**No mathematical blocker was found.** In particular, the two positive parameters do have alternating exceptions: the first are degrees 12 and 20, respectively. A blanket assertion that every group is symmetric would be false. The chapter correctly preserves those exceptions.

The irreducibility for the two positive parameters is already covered by Wei's Theorem D(i), not a new Atlas irreducibility result. The all-degree group conclusions use the source's uniform large-degree argument together with the explicit finite bridges. Historical priority requires a separate literature comparison; this audit does not establish it.

## 1. Affine identity and local fields

For the parameters under discussion, all the denominators and scaling constants in

\[
B_{s,n}(1-y)=\frac{(s+1)_n}{n!}\sum_{j=0}^{n}(-1)^j\frac{s}{s+j}\binom njy^j
\]

are nonzero. Expanding the left-hand side and using the finite binomial sum proves the identity coefficient by coefficient. At `s=a/2`, the translated coefficients are `(-1)^j a binom(n,j)/(a+2j)`.

If `p>n` is an odd prime with the indicated denominator index `j=(p-a)/2`, the binomial factors are units. The unique denominator divisible by `p` contributes valuation `-1`; all other coefficients have valuation zero. For `a=-1`, the denominators range from `-1` to `2n-1`, so the assertion is immediate. For `a=3,5` in the stated large-degree range, `a+2n<3p`; the denominators are odd, excluding the intermediate multiple `2p`. The small positive-parameter cases are checked separately.

When `0<j<n`, the two Newton edges have endpoint valuation difference one and horizontal lengths `j` and `n-j`. Each edge therefore supplies one irreducible local factor of its full horizontal length, and the corresponding root field is totally ramified of that degree. Both lengths are less than `p`, so these extensions, their conjugates, and their normal closure are tame. A generator of tame inertia consequently acts with exactly the two cycles `(j)(n-j)`. This does not, by itself, isolate either cycle; the chapter invokes coprimality where isolation is needed.

When `j=n`, the one edge has primitive slope denominator `n` and proves local, hence rational, irreducibility.

## 2. Irreducibility in every degree

Ramanujan's primary text, *A proof of Bertrand's postulate*, Journal of the Indian Mathematical Society XI (1919), 181–182, §2 on p. 182, states the lower bounds two primes for `x>=11` and three for `x>=17` on `pi(x)-pi(x/2)`. I opened the primary transcription at <https://ramanujan.sirinudi.org/Volumes/published/ram24.html> and checked the exact thresholds.

For `a=-1,n>=6`, two primes in `(n,2n)` give two distinct indices strictly above `n/2`. An endpoint index yields local irreducibility. Otherwise the two permitted proper-factor-degree sets `{j,n-j}` are disjoint. Degrees two through four have the stated single-edge primes; degree five has the displayed irreducible reduction modulo 13. Degree one is immediate.

For `a=3,5,n>=9`, three primes in `(n,2n)` give three distinct interior indices. A fixed proper factor degree can occur in `{j,n-j}` for at most two distinct indices, so the three restrictions exclude all proper factors. The claim does not require the indices all to exceed half the degree.

For positive parameters and `n<a`, reversal is Eisenstein at `a`: the constant coefficient before reversal is a unit and all the other coefficients are divisible by `a`, with the last having exact valuation one. For `a=3,n=3`, the asserted translated cubic is `35x^3+135x^2+189x+105`, Eisenstein at 3. The remaining small-degree local tables cover every degree through eight and have incompatible factor-degree sets where no single edge suffices.

## 3. The group-theoretic inputs

For a transitive group with a two-cycle element of coprime lengths, taking powers isolates each cycle. A cycle of length `j>n/2` forces its support to be a union of blocks: a block containing a fixed point and a moved point would be invariant and contain the entire long orbit, exceeding its allowed size. Thus a nontrivial block size would divide both `n` and `j`, a contradiction.

After primitivity, a supported cycle of length `k=n-j<n/2` gives the required alternating containment. The exact classical source is Levingston–Taylor, *The theorem of Marggraff on primitive permutation groups which contain a cycle*, Bulletin of the Australian Mathematical Society 15 (1976), 125–128, Theorem A on p. 125, DOI <https://doi.org/10.1017/S0004972700036832>. I opened the Cambridge primary PDF and checked its statement: a primitive group containing a supported `k`-cycle is `(n-k+1)`-transitive. Here this is at least `(k+1)`-transitivity. Conjugate cycles sharing `k-1` consecutive entries have a quotient which is a 3-cycle; conjugacy then supplies all 3-cycles. The case `k=2` is included.

For the second criterion, a two-cycle element has either one or two orbits on a block system. In the two-orbit case the block size divides the two point-orbit lengths. In the one-orbit case the number of blocks divides them. The divisor-avoidance condition on every factorization `n=mr` therefore proves primitivity without assuming coprime cycle lengths.

I checked Müller's Theorem 3.3, pp. 374–375, against the local primary text `research-2026-12-09-continuation/muller_two_cycles.txt`. With `n>64` and `sqrt(n)<k<n/2`, its affine possibilities, its almost simple nonalternating possibilities, and its small sporadic degrees are excluded. In the remaining product-action cases, `n=r^2` and both cycle lengths are divisible by `r`. If the group falls into such a case for one witness, its product socle keeps it in that type for the other witnesses; it cannot switch to affine or almost simple type. The witness avoiding `r` excludes it. The chapter explicitly discloses the classification-of-finite-simple-groups dependence.

## 4. The infinite prime-selection estimate

I rechecked the specialization of Nguyen-Dang's Taylor preprint, Appendix A.2, Lemma A.3, for the three odd numerators. The residue classes modulo 12 are respectively `1,1,7`. They make `(p-a)/2` coprime to six. A divisor sharing a prime with `a` cannot divide this index, since that would force the large prime `p` to divide `a`. For divisors coprime to `6a`, the imposed class modulo `12m` is reduced, so the application of Brun–Titchmarsh is legitimate.

Ramaré–Rumely's explicit prime estimates on `(3n/2,7n/4]` give more than `0.0547 n/log(n)` eligible primes for `n>=10^6`. I checked both the square-root-error and relative-error ranges, including their transition. For a factorization `n=mr`, `m<=r`, the small-divisor Brun–Titchmarsh estimates are strictly below `0.0541 n/log(n)` in the worst listed range. The large-divisor residue count contributes less than `0.00031 n/log(n)`. Their sum is below the eligible-prime lower bound. The elementary inequalities used to cover `m=5`, `7<=m<=100`, and `m>100` are valid at `log(n)>=log(10^6)` and improve thereafter.

The resulting cycle indices satisfy the strict inequalities required by the group criterion. No eventual assertion is being used without an explicit starting degree.

## 5. Finite bridges and exceptional groups

All 48 interval rows were checked by the standalone verifier. The conditions at each row's left and right endpoints imply `n/2<j<n-sqrt(n)` throughout the row, since `n-sqrt(n)` is increasing here. The indices are pairwise coprime, so any two nontrivial divisors can disqualify at most two of the three witnesses.

The square-root table has `v=p_min`. At the endpoint `n=v`, its first prime is indeed invalid. The separate argument is essential and correct: the degree is prime, hence the irreducible action is primitive, while the second prime gives coprime cycle lengths and a supported short cycle. There are 16 such repairs. The positive-parameter tables use the strict condition `p_min>v` and need no repair. Their final endpoints exceed the analytic cutoff, so there is no omitted degree.

For degrees five through 64, all ordinary local witnesses have the required coprime lengths and a short length at least two. The exceptions are resolved by squarefree modular factorizations, checked by exact multiplication and Rabin's criterion. In degree six, the `(1,5)` element gives double transitivity and the `(1,2,3)` element has a power which is a single transposition. Thus the possible projective degree-six exception is explicitly excluded. In degrees eight, fourteen, fifteen, eighteen, and twenty where used, the isolated prime cycles exceed half the degree and have at least three fixed points, proving primitivity and allowing Jordan's theorem. Quartic and cubic groups have the stated direct cycle/discriminant arguments.

## 6. Exact alternating/symmetric distinction

The first-order identity

\[
(1-x)B'_{s,n}(x)-sB_{s,n}(x)=-(n+s)b_nx^n,
\qquad b_n=(s)_n/n!,
\]

proves separability and gives, by multiplication at the roots,

\[
\operatorname{Disc}(B_{s,n})=(-1)^{n(n-1)/2}s(n+s)^{n-1}b_n^{n-2}.
\]

I rederived the constant and signs. For even `n=2m`, its square class is `(-1)^m a(a+2n)`. At `a=-1`, it is either negative or congruent to 3 modulo 8 after removal of the sign, so it is never a square. For prime `a=3,5`, a square is possible only when `4|n`, and `a(a+2n)` is a square exactly when `a+2n=a(2r+1)^2`, giving `n=2ar(r+1)`. Conversely this formula automatically makes `4|n`. In odd degree, the interior two-cycle inertia element is odd; all small odd cases are covered separately. The resulting group classification is exact.

## 7. Replayed computation and editorial notes

The standard-library checker completed successfully in approximately 0.07 seconds in this environment. Its output records 48 interval rows; 16 endpoint repairs; 170 ordinary small local witnesses; 16 small positive-parameter irreducibility cases; 6,374 exact coefficient valuations; 18 modular factorizations; 1,850 affine-identity coefficient checks; and 37 independently computed Sylvester discriminants. I inspected the finite-field arithmetic, Rabin irreducibility checks, squarefreeness checks, interval coverage logic, and fraction-free determinant code. This computation verifies the finite inputs and identities; it is not used as evidence for an unbounded assertion.

One small header correction was reported: the sentence saying every row has `v=p_min` must be restricted to the square-root rows. Parent has corrected the chapter's final checker filename to `check_half_integral_complete.py`. No shared repository file was modified in this audit.
