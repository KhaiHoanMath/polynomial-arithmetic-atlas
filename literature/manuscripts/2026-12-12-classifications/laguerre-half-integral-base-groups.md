# An independent check of the original half-integral Laguerre groups

## 1. Scope and attribution {#laguerre-half-integral-base-groups-theorem}

The [all-power theorem](laguerre-half-integral-groups.html)
uses the following group on the roots before taking radicals.
Let
\[
\alpha=\frac a2=u+\frac12,\qquad
a\in\{-35,-33,\ldots,91\},\qquad n\ge5.
\]
Put \(f_{n,a}(Y)=(-1)^n n!L_n^{(a/2)}(Y)\), so that \(f_{n,a}\)
is monic. Its Galois group over \(\mathbb Q\) is
\[
G_{n,a}=\begin{cases}
A_n,&(a,n)\in\mathcal A,\\
S_n,&(a,n)\notin\mathcal A,
\end{cases}\tag{1}
\]
where the complete exceptional set is
\[
\begin{split}
\mathcal A=\{&(-35,32),(-33,32),(-27,24),(-27,25),\\
&(-25,24),(-25,25),(-19,16),(-17,16),\\
&(-11,8),(-11,9),(-9,8),(-9,9)\}.
\end{split}\tag{2}
\]

**This base-group classification is already published.** For
\(-18\le u\le-2\), it is Theorem 1 of Shanta Laishram, Saranya G. Nair,
and T. N. Shorey, *On the Galois group of generalised Laguerre polynomials
II*, [arXiv:1901.01066](https://arxiv.org/pdf/1901.01066).
For \(-1\le u\le45\), it is Theorem 2 of the same authors,
*Irreducibility of extensions of Laguerre polynomials*,
[arXiv:1901.01072](https://arxiv.org/pdf/1901.01072).
The latter theorem's single reducible exception \((u,n)=(10,3)\)
is outside the range \(n\ge5\) considered in this baseline record.
The negative-band paper explicitly invokes the irreducibility theorem of
Nair and Shorey for \(-18\le u\le-2\). The positive-band paper includes
the required irreducibility statement as well.

Thus (1) may be used directly as a literature input. The calculations below
provide an independent uniform verification of the base groups, using only
published irreducibility, elementary local arguments, explicit prime bounds,
and exact finite-field certificates. For \(d>1\) the
[power theorem](laguerre-half-integral-groups.html) uses (1) to determine
the new action on the roots of \(L_n^{(a/2)}(X^d)\).

## 2. Integral normalization and discriminant

The polynomial
\[
g_{n,a}(Y)=2^n f_{n,a}(Y/2)
=\sum_{k=0}^n(-1)^{n-k}\binom nk
\prod_{j=k+1}^n(a+2j)Y^k\tag{3}
\]
is monic integral and has the same splitting field as \(f_{n,a}\).
Schur's discriminant formula gives
\[
\operatorname{disc}(g_{n,a})=
2^{n(n-1)/2}\prod_{j=2}^n j^j(a+2j)^{j-1}.\tag{4}
\]
This is nonzero because \(a\) is odd. The discriminants of \(f_{n,a}\)
and \(g_{n,a}\) differ by the square \(2^{n(n-1)}\).
Formula (4), including its sign for negative parameters, is the formula
used by the exact verifier. No numerical square testing or factorization
of the discriminant is needed. The verifier computes its integer value and uses the
integer square-root algorithm.

## 3. A single tame cycle

Suppose \(q>n\) is an odd prime, \(1\le j<n\), and
\[
v_q(a+2j)=1.
\tag{5}
\]
Apply the [local Laguerre calculation](laguerre-third-quarter-groups.html#laguerre-tame-prime)
with denominator two and numerator \(a\). The degree-\(n\)
polynomial at \(a/2\equiv-j\bmod q\) reduces in monic normalization to
\(Y^j f_{n-j,2j}(Y)\), with all nonzero roots simple. The Newton edge
of width \(j\) and height one gives a single \(j\)-cycle under tame
inertia, since the \(j\) nonunit roots are permuted cyclically by
the conjugations of \(q^{1/j}\) over an unramified field. In the
splitting field precisely these \(j\) roots have normalized valuation
one, and all other valuations at that place are zero.

## 4. The permutation-group criterion

In a transitive permutation group of degree \(n\), a single \(c\)-cycle
excludes a block size \(b\mid n\), \(1<b<n\), whenever
\(c>b\) and \(b\nmid c\). If all blocks are fixed, the support of the
cycle lies in one block. If some blocks move, each moved block is entirely
in the support, so that \(b\mid c\).

In particular, a collection of cycles of lengths greater than \(n/2\)
whose lengths have greatest common divisor one with \(n\) proves
primitivity. A primitive group containing a transposition is \(S_n\).
Otherwise, a primitive group containing a nontrivial cycle of length at
most \(n-3\) contains \(A_n\), by Gareth A. Jones,
*Primitive permutation groups containing a cycle*, Theorem 1.2 and
Corollary 1.3, [arXiv:1209.5169](https://arxiv.org/pdf/1209.5169).
This last theorem uses the classification of finite simple groups.
An even cycle length gives an odd permutation, and hence upgrades
\(A_n\)-containment to \(S_n\). Otherwise the discriminant decides
between these two groups.

The transitivity required here follows from the published irreducibility
statements specified in Section 1.

## 5. A uniform proof for the infinite range

Let \(n\ge2^{20}\) and choose the odd integer \(P\) in
\(\{n+100,n+101\}\). For each prime \(q\) in
\(\mathcal Q=\{q\text{ prime}:P+4<q\le5P/4\}\), we have
\[
j_q=(q-a)/2,\qquad n/2<j_q<n-3.\tag{6}
\]
Indeed \(j_q>(n+13)/2\) and \(j_q<5n/8+81\).
Also \(a+2j_q=q\), so (5) holds.

The [prime interval estimates](centered-hahn-full-groups.html#prime-interval)
give both odd residue classes modulo four, so the \(j_q\) have both
parities. We need the gcd assertion with offset \(a\) in place of
\(P\). The same estimates apply, as follows.

Suppose an odd prime \(\ell\mid n\) divides every \(j_q\).
Then \(q\equiv a\bmod\ell\) for all \(q\in\mathcal Q\), a reduced
residue class because \(q>n\ge\ell\). For \(\ell=3,5,7,11\)
the Ramaré–Rumely estimate in the linked proof supplies *every*
reduced class, an immediate contradiction. For larger \(\ell\)
the same proof gives \(|\mathcal Q|\ge P/(8\log P)\), whereas
the number of primes in any single reduced class is at most
\[
\begin{cases}
\displaystyle\frac{P/2}{(\ell-1)\log(P/(4\ell))}
\le\frac{5P}{48\log P},
&13\le\ell\le\sqrt P,\\[6pt]
\displaystyle\sqrt P/4+1,&\ell>\sqrt P.
\end{cases}
\]
The first bound is the interval Brun–Titchmarsh inequality in
[Montgomery–Vaughan, *The large sieve*, p. 121, equation 1.10](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3).
The second counts integers. Both are less than \(P/(8\log P)\).
Thus
\[
\gcd\bigl(n,\{j_q:q\in\mathcal Q\}\bigr)=1.
\]

Consequently the group is primitive, contains \(A_n\) by (6), and contains
an odd permutation. It is \(S_n\) throughout the infinite range.

## 6. The entire finite bridge and exact exception certificates

The source file `root/half_band_prime_bridge.cpp` uses an ordinary
Eratosthenes sieve and exact integer arithmetic. For every
\(5\le n<2^{20}\) and each of the 64 values of \(a\), it searches the
positive primes \(q>n\) with \(j=(q-a)/2\in[1,n-1]\). It stops as soon as it finds
a set of long cycles whose lengths have gcd one together with \(n\), a cycle fixing
at least three points, and an even cycle, as in Section 4.
The output `root/half_band_prime_bridge.json` gives these counts.

| Quantity | Exact count |
|---|---:|
| Parameter pairs checked | 67,108,544 |
| Direct symmetric-group certificates | 67,108,033 |
| Pairs needing supplementary certificates | 511 |
| Largest degree among those 511 pairs | 45 |

The [certificate guide](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_classifications) gives the replay procedure for the sieve and its exception list.

For the 511 pairs, `scout/certificates/half_band_laguerre_group_certificates.json`
first includes every additional tame prime satisfying (5), whether the
integer \(a+2j\) is positive or negative. It then gives supplementary
squarefree factorizations of (3) over small prime fields. There are 486
such factorizations in total, needed by 301 of the 511 pairs. The largest
prime used is 97. A squarefree factorization with degrees
\(d_1,\ldots,d_s\) gives a Frobenius permutation of those cycle lengths.
If \(d_i>1\) and \(\gcd(d_i,d_j)=1\) for every \(j\ne i\), a power
of that permutation is a single \(d_i\)-cycle.

The independent Python checker
`scout/certificates/verify_half_band_laguerre_groups.py` checks seven properties.

1. exact coverage of the bridge's 511 exceptions.
2. primality and every divisibility/valuation condition (5).
3. the full product of every recorded modular factorization.
4. irreducibility of every recorded factor by the Frobenius/gcd criterion.
5. squarefreeness of every complete factorization.
6. the block exclusions and alternating-containment criterion of Section 4.
7. the exact integer discriminant-square test from (4).

The twelve exceptions are exactly (2). Thus the verification uses
the published irreducibility input, Jones's theorem and the explicit
prime bounds, together with finite computations on integers and
polynomials over finite fields. The separate [radical argument](laguerre-half-integral-groups.html#local-witnesses)
addresses the new roots after a power substitution.
