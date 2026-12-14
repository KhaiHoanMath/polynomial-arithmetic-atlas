# Independent audit of the existing odd-prime-power Daubechies theorem

## Verdict

The proof in the existing Atlas chapter is correct, including its analytic estimates and finite bridge. It establishes
\[
\operatorname{Gal}\!\left(\sum_{j=0}^{p^a}\binom{p^a+j}{j}X^j/\mathbb Q\right)=S_{p^a}
\]
for **every odd prime \(p\) and every \(a\geq1\)**. There is no unresolved prime search or exponent threshold in this assertion.

Combining it with the independently audited dyadic theorem in *daubechies_dyadic.md* therefore gives the following complete corollary:
\[
\boxed{\operatorname{Gal}(D_{p^a}/\mathbb Q)=S_{p^a}
\quad\text{for every prime }p,\ a\geq1.}
\]
Every polynomial in this corollary is irreducible over \(\mathbb Q\). Degree one may be adjoined separately with the trivial group. The all-degree Daubechies entry still requires the status Partial.

## Material inspected

The source proof was read in full:

- atlas/scripts/galois_further_20261213/classical/daubechies_smooth_and_rough_degrees.md;
- the published-style HTML in atlas/content/named-updates/2026-12-13-galois-further-completions/daubechies-odd-degree-classes.html;
- the full exact verifier verify_daubechies_degree_classes.py;
- the witness and exceptional factor files read by that verifier.

The following primary statements were independently opened and checked on 14 December 2026:

1. Khanduja–Khassa–Laishram, Theorem 1.1, [author full text](https://arxiv.org/pdf/1306.0758).
2. Jones, Corollary 1.3, [author full text](https://arxiv.org/pdf/1209.5169).
3. Bennett–Martin–O'Bryant–Rechnitzer, Corollary 1.6, printed p. 433, [published paper](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf).
4. Rosser–Schoenfeld, Corollary 3, equation (3.8), printed p. 69, [scan of original paper](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf).
5. Montgomery–Vaughan, Theorem 2, equation (1.10), printed p. 121, [published paper on author's site](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf).

In particular, BMOR's modulus and endpoint hypotheses are exactly \(Q\leq1200\), \(x\geq50Q^2\); the interval Brun–Titchmarsh bound has the required numerator \(2y\), denominator \(\varphi(k)\log(y/k)\), and hypothesis \(y>k\). The Rosser–Schoenfeld bound is valid throughout the conservative range \(x\geq20\) used here. These are unconditional published estimates; finite calculations within the published theorems do not constitute unproved analytic assumptions.

## Local and permutation-group argument

For a prime \(q\) satisfying
\[
n+4\leq q\leq2n-2,\qquad \gcd(n,q-1)=1,
\]
the shifted truncated binomial polynomial has Newton polygon
\[
(0,1),\ (r,0),\ (n,1),
\quad r=2n+1-q,\quad \ell=q-n-1.
\]
The two edges give irreducible totally ramified factors of degrees \(r,\ell\), each tame because both degrees are smaller than the residue characteristic \(q\). Their common normal closure is tame. A generator of cyclic inertia acts as an \(r\)-cycle and an \(\ell\)-cycle simultaneously.

The equation \(\gcd(r,\ell)=\gcd(n,q-1)=1\) allows powers to isolate each individual cycle. The longer cycle has length \(c>n/2\), with \(\gcd(c,n)=1\), and fixes at least three points. Its support is a union of blocks in any block system: a block containing a fixed point is setwise invariant under the cycle and cannot contain any moved point without containing all \(c\) moved points. Consequently a putative nontrivial block size divides both \(c\) and \(n\), which is impossible. Jones's corollary then gives \(A_n\), and the original two-cycle permutation is odd because \(n\) is odd. Thus the group is \(S_n\).

This argument proves the claimed group without an unstated primitivity assumption.

## Bounded-radical range

The application of BMOR is correct. With \(x=n+3\), \(y=7x/4\), and \(L=\log x\geq6\), the elementary inequality
\[
\frac74L^2>(L+5/2)(L+1)
\]
compares BMOR's lower bound at \(y\) with its upper bound at \(x\). It yields a prime \(q\equiv-1\bmod Q\) in \(n+3<q\leq7(n+3)/4\leq2n-2\). Since \(Q\) is odd, this prime has \(\gcd(n,q-1)=1\).

The finite remainder is exactly
\[
\{n\geq3:\ n\ \text{odd},\ \operatorname{rad}(n)\leq1200,\
n+3<50\operatorname{rad}(n)^2\}.
\]
The verifier reconstructs this set by enumerating every exponent vector on every odd squarefree support \(Q\leq1200\), rather than trusting a supplied list. The bound \(n\leq50Q^2-4\) is exactly equivalent to the strict inequality above.

The verifier was rerun successfully. It checked:

- 485 squarefree supports;
- all 6,453 remaining degrees;
- 6,449 prime witnesses by exact trial division, including every interval and gcd condition;
- the four remaining degrees \(3,5,9,21\);
- seven distinct squarefree reductions and fourteen distinct irreducible finite-field factors for those exceptions.

The Frobenius factors are checked by the exact Rabin irreducibility criterion, their products are checked against the original polynomial, and squarefreeness and nonvanishing leading coefficient are checked. Thus the certified cycle types are legitimate unramified Frobenius types. Their \((n-1)\)-cycle yields double transitivity; their isolated transposition then yields \(S_n\).

## Rough-degree range

For \(n\geq841\), the bad primes in \((n,2n]\) are those congruent to 1 modulo some prime dividing \(n\). The estimate
\[
\#\{q\in(n,2n]:q\equiv1\bmod\ell\}
<\frac{4n}{(\ell-1)\log n}
\]
is a valid consequence of Brun–Titchmarsh when \(\ell\leq\sqrt n\). Under \(P^-(n)\geq12\omega(n)+1\), summing these estimates gives the claimed upper bounds.

There can be at most one prime divisor \(\ell>\sqrt n\). Its progression contributes fewer than \(\sqrt n+1<n/(4\log n)\) bad candidates. The calculus proof of the latter inequality has the correct derivative and endpoint \(n=841\). The resulting count exceeds two good primes in all cases. At most the two endpoints \(n+2\) and \(2n-1\) can lie outside the desired witness interval, because \(n\) is odd. Thus one valid witness always remains.

Every odd \(n<841\) has radical below 1200 and is already covered by the bounded-radical proof. Hence the temporary size bound leaves no cases open.

## Deduction for all odd prime powers

For \(n=p^a\), one has \(\operatorname{rad}(n)=P^-(n)=p\) and \(\omega(n)=1\).

- The four primes \(p=3,5,7,11\) are in the bounded-radical range for every exponent.
- Every prime \(p\geq13\) satisfies \(P^-(n)\geq12\omega(n)+1\) for every exponent.

This proves the complete odd-prime-power theorem. Together with the new dyadic proof, the all-prime-power corollary is safe to state. The independent review did not need the later two-prime-degree extension or its additional analytic bounds.

## Reproduction

From the repository directory, run:
\[
\texttt{python scripts/galois\_further\_20261213/classical/verify\_daubechies\_degree\_classes.py}.
\]
The execution returned PASS, with the counts recorded above. This is a finite proof component; the infinite ranges are justified by the written analytic and group-theoretic arguments.

