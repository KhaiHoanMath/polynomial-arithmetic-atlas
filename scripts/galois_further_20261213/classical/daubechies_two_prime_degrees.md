# Daubechies polynomials in every odd degree with at most two prime divisors

**Status.** Explicit complete extension of `daubechies_smooth_and_rough_degrees.md`, supplied 13 December 2026. The references [BMOR], [RS], [MV], [KKL], and [J] are the primary sources listed there. The statement is over \(\mathbb Q\), in the natural action on the roots.

**Theorem.** For every odd integer \(n\geq3\) with \(\omega(n)\leq2\),
\[
D_n(X)=P_{n+1}(X)=\sum_{j=0}^n\binom{n+j}{j}X^j
\]
is irreducible and has Galois group \(S_n\).

Thus the conclusion holds for every \(n=p^a q^b\), where \(p,q\) are any odd primes and \(a,b\) are arbitrary nonnegative integers with \(n>1\). This includes repeated primes and prime powers. There are no exceptional degrees.

We use the complete bounded-radical theorem and Lemma 2.1 of the companion note. In particular it suffices, except for the already settled small degrees, to produce a prime \(r\) such that
\[
n+4\leq r\leq2n-2,
\qquad \gcd(n,r-1)=1.
\tag{1}
\]
More than two suitable primes in \((n,2n]\) suffice, since \(n+2\) and \(2n-1\) are the only primes that can be lost on restricting to the smaller interval.

## 1. The case of least prime divisor at least 17

Assume \(n\geq841\), write \(L=\log n\), and suppose \(P^-(n)\geq17\). By [RS, Corollary 3, equation (3.8)], there are more than \(3n/(5L)\) primes in \((n,2n]\).

For each prime divisor \(p\leq\sqrt n\), [MV, Theorem 2, equation (1.10)] bounds the number of primes \(r\in(n,2n]\) with \(r\equiv1\pmod p\) by
\[
\frac{4n}{(p-1)L}\leq\frac n{4L}.
\]
If all prime divisors are at most \(\sqrt n\), there are at most two such sets, so their union has fewer than \(n/(2L)\) primes. If one prime divisor exceeds \(\sqrt n\), there is at most one other prime divisor. The large divisor contributes fewer than \(\sqrt n+1<n/(4L)\) candidates, by inequality (4.4) of the companion note, and the other contributes fewer than \(n/(4L)\). Thus the same bound holds.

In either case more than
\[
\left(\frac35-\frac12\right)\frac nL
=\frac n{10L}>2
\]
primes satisfy \(\gcd(n,r-1)=1\). The last inequality follows from \(n/L>120\) for \(n\geq841\). This proves (1). Every smaller odd degree has radical less than 1200 and is already settled.

The companion theorem already covers all odd prime powers. We may therefore assume below that
\[
n=p^a q^b,\qquad a,b\geq1,\qquad
p\in\{3,5,7,11,13\},\qquad q>p\text{ prime}.
\tag{2}
\]
If \(q<17\), the radical is at most \(11\cdot13=143\), so the bounded-radical theorem applies. Henceforth assume \(q\geq17\) and put \(Q=pq\).

## 2. Counting in a residue class modulo the smaller prime

Suppose \(n\geq50p^2\), and set \(L=\log n>6\). [BMOR, Corollary 1.6], applied at \(n\) and \(2n\), yields
\[
\begin{aligned}
\pi(2n;p,-1)-\pi(n;p,-1)
&>\frac{n}{(p-1)L}
\left(\frac{2L}{L+\log2}-1-\frac5{2L}\right)\\
&>\frac{25}{84}\frac{n}{(p-1)L}.
\end{aligned}
\tag{3}
\]
For the second inequality use \(\log2<1\) and the increasing function
\[
1-\frac2{L+1}-\frac5{2L},
\]
whose value at \(L=6\) is \(25/84\). Every prime counted in (3) already avoids the residue 1 modulo \(p\), because \(p\) is odd. It remains to discard primes that are 1 modulo \(q\).

The simultaneous congruences
\[
r\equiv-1\pmod p,\qquad r\equiv1\pmod q
\tag{4}
\]
form one reduced residue class modulo \(Q\). We shall bound this intersection, rather than discard all primes that are 1 modulo \(q\).

### 2.1 All degrees \(n\geq Q^2\)

Here \(n\geq Q^2\geq17^2p^2>50p^2\), so (3) applies. Since \(Q\leq\sqrt n\), [MV] applied to the class (4) bounds its primes in \((n,2n]\) by
\[
\frac{2n}{(p-1)(q-1)\log(n/Q)}
\leq\frac{4n}{(p-1)(q-1)L}
\leq\frac14\frac n{(p-1)L}.
\tag{5}
\]
Subtracting (5) from (3) leaves more than
\[
\left(\frac{25}{84}-\frac14\right)\frac n{(p-1)L}
=\frac1{21}\frac n{(p-1)L}>2
\tag{6}
\]
good primes. To verify the last inequality, note that \(Q\geq51\) and \(\log Q<Q/6\): the function \(\log x/x\) decreases for \(x>e\), and \(\log51<4<51/6\). Since \(x/\log x\) increases for \(x>e\),
\[
\frac nL\geq\frac{Q^2}{2\log Q}>3Q\geq51p>42(p-1).
\]
This proves (1) in the entire range \(n\geq Q^2\), for every prime \(q\geq17\).

### 2.2 Degrees \(n<Q^2\) when \(q\geq653\)

Because \(p\leq13\), we have \(n\geq pq\geq653p>50p^2\), so (3) again applies. The number of integers, hence of primes, in the class (4) within \((n,2n]\) is at most
\[
\frac nQ+1\leq\frac{2n}Q,
\tag{7}
\]
since \(n\geq Q\).

For \(q\geq653\), one has
\[
q>32\log(13q).
\tag{8}
\]
Indeed it holds at 653 because \(\log8489<10\) and \(653>320\); its left side minus its right side has positive derivative \(1-32/q\) thereafter. As \(n<Q^2\) and \(p\leq13\),
\[
L<2\log Q\leq2\log(13q)<q/16.
\]
Consequently \(Q=pq>16(p-1)L\), and the weaker version of (3) with constant \(1/4\) gives more than
\[
\frac{n}{4(p-1)L}>\frac{4n}{Q}
\]
primes in the class \(-1\pmod p\). After subtracting (7), more than \(2n/Q\geq2\) good primes remain. This proves (1).

## 3. The remaining finite bridge

The only parameters not covered by the preceding arguments satisfy
\[
p\in\{3,5,7,11,13\},\quad
17\leq q<653\text{ prime},\quad
a,b\geq1,\quad n=p^aq^b<(pq)^2.
\tag{9}
\]
There are 560 possible supports \(pq\), and exactly 3143 degrees in (9). The largest degree is 18,478,967. The file `daubechies_two_prime_witnesses.json` supplies a prime satisfying (1) for every one; the largest witness is 18,478,973. No exceptions occur in this bridge.

The independent standard-library verifier `verify_daubechies_two_prime_degrees.py` first enumerates all primes \(17\leq q<653\) by an exact sieve. For each \(p,q\), it enumerates all positive exponent pairs under the exact bound \(p^aq^b<(pq)^2\), checks there are no duplicate degrees, and compares the resulting set with the witness certificate. Each witness prime is verified by exact trial division, and both inequalities and the gcd in (1) are checked as integer statements. Thus (9) is an exhaustive finite proof step, not a sampled numerical test.

The elementary endpoint estimates can also be certified with rational arithmetic: a finite positive partial sum of the exponential series gives \(e^4>51\), while \(e>5/2\) and \((5/2)^{10}>8489\) give \(\log8489<10\). The verifier checks these inequalities exactly.

All parameters in (2) have now been covered. Together with Section 1 and the prime-power case, this proves the theorem. \(\square\)

## 4. Combined statement and remaining scope

Combining this extension with the companion theorem gives the exact group \(S_n\) whenever \(n\geq3\) is odd and at least one of the following holds:
\[
\boxed{\omega(n)\leq2,\qquad
\operatorname{rad}(n)\leq1200,\qquad
P^-(n)\geq12\omega(n)+1.}
\]
The unrestricted Daubechies group question remains partial. The contribution here completes the whole two-prime-support family, with both primes and both exponents unrestricted, and supplies two further independent infinite classes. The full proof rests on the published inputs and the complete finite certificates specified in the two notes; it does not claim historical priority.
