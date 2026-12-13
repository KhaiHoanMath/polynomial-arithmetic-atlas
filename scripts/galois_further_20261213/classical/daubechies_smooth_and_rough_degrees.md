# Complete symmetric groups for two unbounded degree classes of Daubechies polynomials

**Status.** Explicit proof supplied in this research continuation, 13 December 2026. The irreducibility theorem, local polynomial framework, prime-counting estimates, and permutation-group theorem used below are published results. The uniform combination and the complete finite bridge are the deductions recorded here. No claim of historical priority is made. The all-degree Daubechies Galois-group question remains outside this statement.

## 1. Exact statement

For an integer \(n\geq 1\), put
\[
D_n(X)=P_{n+1}(X)=\sum_{j=0}^{n}\binom{n+j}{j}X^j.
\]
The subscript \(n\) in \(D_n\) denotes the degree; the usual Daubechies subscript is \(n+1\). Write \(\operatorname{rad}(n)\) for the product of the distinct prime divisors of \(n\), \(\omega(n)\) for their number, and \(P^-(n)\) for the least prime divisor when \(n>1\).

**Theorem.** Let \(n\geq3\) be odd. If either
\[
\boxed{\operatorname{rad}(n)\leq1200}
\tag{A}
\]
or
\[
\boxed{P^-(n)\geq12\omega(n)+1},
\tag{B}
\]
then \(D_n\) is irreducible over \(\mathbb Q\), and its Galois group on its \(n\) roots is exactly \(S_n\).

The polynomial \(D_1=1+2X\) has the trivial group \(S_1\). In particular, for **every odd prime \(p\) and every integer \(a\geq1\)**,
\[
\operatorname{Gal}(P_{p^a+1}/\mathbb Q)=S_{p^a}.
\tag{1.1}
\]
Indeed, \(p\leq1200\) is covered by (A), while \(p>1200\) satisfies (B). One can also split at \(p=13\): the four primes \(3,5,7,11\) use (A), and all primes \(p\geq13\) use (B).

Condition (A) includes arbitrary positive exponents on any fixed odd squarefree support at most 1200; for example, every degree \(3^a5^b7^c11^d\) with nonnegative exponents and degree greater than one. Condition (B) allows the number and sizes of the prime divisors to vary. These are complete statements for the stated infinite classes, with no unperformed prime search in their hypotheses.

## 2. Irreducibility and an explicit local criterion

Set
\[
T_n(Z)=\sum_{j=0}^{n}\binom{2n+1}{j}Z^j.
\]
The coefficient identity
\[
D_n(X)=(1-X)^n T_n\!\left(\frac{X}{1-X}\right)
\tag{2.1}
\]
identifies the root actions and splitting fields. Its inverse is \(X=Z/(1+Z)\). The excluded values are not roots: \(T_n(-1)=(-1)^n\binom{2n}{n}\ne0\) and \(D_n(1)=\binom{2n+1}{n}\ne0\).

Khanduja–Khassa–Laishram, Theorem 1.1 [KKL], proves irreducibility of \(\sum_{j=0}^k\binom mj Z^j\) when \(2\leq2k\leq m<(k+1)^3\). Substituting \((m,k)=(2n+1,n)\) proves irreducibility of \(T_n\), hence of \(D_n\), for all \(n\geq2\). Consequently its Galois group \(G_n\) is transitive. The identity and this transfer are already part of the Atlas Daubechies entry; the irreducibility claim is not new here.

**Lemma 2.1 (prime witness).** Suppose there is a prime \(q\) such that
\[
n+4\leq q\leq2n-2,
\qquad \gcd(n,q-1)=1.
\tag{2.2}
\]
Then \(G_n=S_n\).

**Proof.** Write
\[
T_n(Y-1)=\sum_{i=0}^n c_iY^i,
\qquad
c_i=(-1)^{n-i}\frac{(2n+1)!}{i!(n-i)!n!(2n+1-i)}.
\tag{2.3}
\]
The formula follows either by the alternating binomial-sum identity or from [KKL, equation (1)]. As \(n+1<q<2n+1\), the numerator in (2.3) has \(q\)-valuation one, the three factorials in the denominator have valuation zero, and the last factor has valuation one precisely at
\[
r=2n+1-q.
\]
Thus the Newton polygon has vertices \((0,1),(r,0),(n,1)\). Its two horizontal lengths are
\[
r=2n+1-q,\qquad \ell=q-n-1,
\quad r+\ell=n.
\tag{2.4}
\]
Each edge has vertical height one. The Newton polygon factorization theorem gives two factors over \(\mathbb Q_q\) of degrees \(r,\ell\); the denominator of each root valuation forces each factor to be irreducible and its root field to be totally ramified of that degree. Both degrees are less than \(q\), so both extensions and their normal closures are tame. In the local splitting field, tame inertia is cyclic and is transitive on each of the two root sets. A generator therefore has cycle type \((r)(\ell)\) in \(G_n\).

By (2.2),
\[
r,\ell\geq3,\qquad
\gcd(r,\ell)=\gcd(n,q-1)=1.
\]
Powers of this inertia element give the two individual cycles. Let \(c=\max(r,\ell)>n/2\). The \(c\)-cycle proves primitivity as follows. In a nontrivial block system with block size \(b\), one has \(1<b\leq n/2<c\). A block containing a fixed point of the cycle is invariant under it. If that block contained any moved point, invariance would put all \(c\) moved points in it, which is impossible. Therefore the support of the cycle is a union of whole blocks, so \(b\mid c\) and \(b\mid n\), contradicting \(\gcd(c,n)=1\).

Jones's Corollary 1.3 [J] now applies: a primitive permutation group containing a cycle with at least three fixed points contains \(A_n\). Our \(c\)-cycle fixes \(n-c\geq3\) points. Finally, the coprimality in (2.2) forces \(n\) odd, since \(q\) is odd. The original \((r)(\ell)\)-permutation has sign \((-1)^{n-2}=-1\). Hence \(G_n=S_n\). \(\square\)

This is the prime-witness criterion already stated in the baseline Atlas entry, supplied here with its full local and permutation-group argument. The new task is to prove the existence of witnesses uniformly in (A) and (B), and to close the finite exceptional bridge.

## 3. All degrees with bounded radical

The following published estimate will be used with the reduced residue class \(-1\). Bennett–Martin–O'Bryant–Rechnitzer, Corollary 1.6 [BMOR], proves that, for \(1\leq Q\leq1200\), \(\gcd(a,Q)=1\), and \(x\geq50Q^2\),
\[
\frac{x}{\varphi(Q)\log x}
<\pi(x;Q,a)
<\frac{x}{\varphi(Q)\log x}
\left(1+\frac{5}{2\log x}\right).
\tag{3.1}
\]
The result is unconditional; its published proof incorporates the finite verifications described in that paper.

Let \(n\geq3\) be odd, \(Q=\operatorname{rad}(n)\leq1200\), and first assume
\[
x=n+3\geq50Q^2.
\tag{3.2}
\]
Put \(y=7x/4\) and \(L=\log x\). Since \(Q\geq3\), we have \(x\geq450\) and \(L>6\). Also \(\log(7/4)<1\). For \(L\geq6\),
\[
\frac74L^2-(L+5/2)(L+1)
=\frac34L^2-\frac72L-\frac52>0.
\tag{3.3}
\]
Indeed, the right side is \(7/2\) at \(L=6\) and is increasing thereon. Consequently
\[
\frac{y}{\log y}
>
\frac{x}{\log x}\left(1+\frac{5}{2\log x}\right).
\]
Applying the lower estimate (3.1) at \(y\) and the upper estimate at \(x\) gives
\[
\pi(y;Q,-1)>\pi(x;Q,-1).
\]
There is therefore a prime \(q\equiv-1\pmod Q\) with
\[
n+3<q\leq\frac74(n+3)\leq2n-2;
\]
the last inequality holds for \(n\geq29\), which is automatic from (3.2). For every prime \(p\mid n\), one has \(q-1\equiv-2\pmod p\), and \(p\) is odd. Thus \(\gcd(n,q-1)=1\), and Lemma 2.1 proves the theorem whenever (3.2) holds.

### 3.1 The complete finite bridge

It remains to handle exactly the finite set
\[
\mathcal E=\{n\geq3:\ n\text{ odd},\ \operatorname{rad}(n)\leq1200,
\ n+3<50\operatorname{rad}(n)^2\}.
\tag{3.4}
\]
The attached certificate and standard-library Python verifier determine this set exhaustively. There are 485 odd squarefree integers \(Q\) with \(3\leq Q\leq1200\). For each such \(Q\), write its prime divisors as \(p_1,\ldots,p_s\). Every degree in (3.4) with radical \(Q\) has the unique form
\[
n=Q\prod_{i=1}^s p_i^{a_i},\qquad a_i\geq0,
\qquad n\leq50Q^2-4.
\tag{3.5}
\]
The verifier enumerates these exponent vectors by successively multiplying by each \(p_i\), stopping when the displayed integer bound is exceeded. This proves completeness of the parameter list independently of the witness file.

The result is

| Quantity | Exact value |
|---|---:|
| Squarefree supports \(Q\) | 485 |
| Degrees in \(\mathcal E\) | 6453 |
| Degrees furnished with a prime witness satisfying (2.2) | 6449 |
| Remaining degrees | \(3,5,9,21\) |
| Largest degree | 70,327,359 |
| Largest certified witness prime | 70,327,373 |

Every supplied witness is checked by exact trial division by all primes up to its square root; its interval and gcd conditions are checked as integers. No probable-prime test is used. The verifier also checks by complete enumeration that none of the four remaining degrees admits a witness (2.2), although the theorem needs only their direct certificates below.

The remaining groups are proved with these squarefree reduction types:

| \(n\) | Prime and factor degrees giving an \((n-1)\)-cycle | Prime and factor degrees giving a transposition after a power |
|---:|---|---|
| 3 | \(11:(1,2)\) | \(11:(1,2)\) |
| 5 | \(5:(1,4)\) | \(37:(2,3)\) |
| 9 | \(43:(1,8)\) | \(41:(2,7)\) |
| 21 | \(137:(1,20)\) | \(199:(2,19)\) |

The companion file gives every coefficient of every factor. The verifier proves each factor irreducible by the exact finite-field criterion
\[
X^{p^d}\equiv X\pmod f,
\qquad
\gcd\bigl(f,X^{p^{d/r}}-X\bigr)=1
\quad\text{for every prime }r\mid d,
\tag{3.6}
\]
checks their products against \(D_n\bmod p\), and checks squarefreeness. Thus the reductions prove the asserted Frobenius cycle types by the usual unramified reduction theorem. In a transitive group an \((n-1)\)-cycle makes the stabilizer of its fixed point transitive on the other points; hence the group is doubly transitive and primitive. The second type, consisting of a 2-cycle and an odd cycle, has a power that is a transposition. A primitive group containing a transposition is \(S_n\): the graph of all conjugate transpositions has connected components forming a block system, so is connected, and its edge transpositions generate \(S_n\). This settles all four exceptions and completes (A).

## 4. Degrees with no small prime divisor

We use two further published unconditional estimates. A conservative subrange of Rosser–Schoenfeld, Corollary 3, equation (3.8) [RS], is
\[
\pi(2x)-\pi(x)>\frac{3x}{5\log x}\qquad(x\geq20).
\tag{4.1}
\]
Montgomery–Vaughan, Theorem 2, equation (1.10) [MV], gives
\[
\pi(x+y;k,a)-\pi(x;k,a)
<\frac{2y}{\varphi(k)\log(y/k)}
\tag{4.2}
\]
for positive real \(x,y\), positive coprime integers \(k,a\), and \(y>k\).

Let \(n\geq841\) be odd, set \(s=\omega(n)\), \(P=P^-(n)\), and \(L=\log n\), and assume \(P\geq12s+1\). A prime \(q\in(n,2n]\) is called bad if \(q\equiv1\pmod\ell\) for some prime divisor \(\ell\) of \(n\).

For each \(\ell\mid n\) with \(\ell\leq\sqrt n\), apply (4.2) with \(x=y=n\), \(k=\ell\), and \(a=1\). As \(\log(n/\ell)\geq L/2\),
\[
\#\{q\in(n,2n]:q\equiv1\pmod\ell\}
<\frac{4n}{(\ell-1)L}
\leq\frac{n}{3sL}.
\tag{4.3}
\]
There is at most one prime divisor \(\ell>\sqrt n\). For such a divisor the number of bad candidates is at most the number of integers in the progression, hence is at most \(n/\ell+1<\sqrt n+1\).

We claim that, for \(n\geq841\),
\[
\sqrt n+1<\frac{n}{4\log n}.
\tag{4.4}
\]
To see this, put \(t=\sqrt n\geq29\). The function \(\log t\,(t+1)/t^2\) decreases for \(t\geq29\), since its derivative has the sign of \((t+1)-(t+2)\log t<0\). Also \(\log29<7/2\), so
\[
\frac{2\log29\,(29+1)}{29^2}
<\frac{210}{841}<\frac14.
\]
This proves (4.4). The elementary numerical inequality \(e^{7/2}>29\), if desired, follows already from a finite positive partial sum of the exponential series; the verifier checks that rational inequality exactly.

If every prime divisor of \(n\) is at most \(\sqrt n\), (4.3) and (4.1) show that the number of good primes is greater than
\[
\left(\frac35-\frac13\right)\frac nL
=\frac4{15}\frac nL>2.
\tag{4.5}
\]
For the final inequality, \(n/\log n\) is increasing for \(n>e\), and at \(841\) it exceeds 120 because \(\log841<7\).

If there is one prime divisor greater than \(\sqrt n\), the number of bad primes, by (4.3) and (4.4), is less than
\[
\left(\frac{s-1}{3s}+\frac14\right)\frac nL.
\]
The number of good primes is therefore greater than
\[
\left(\frac35-\frac{s-1}{3s}-\frac14\right)\frac nL
=\left(\frac1{60}+\frac1{3s}\right)\frac nL
>\frac n{3sL}>2.
\tag{4.6}
\]
Here is the last inequality in detail. If \(n\) is prime, then \(s=1\) and \(n/L>120\). If \(n\) is composite, then \(n\geq P^2\). Since \(x/\log x\) increases for \(x>e\) and \(2\log P<P\) for \(P\geq3\),
\[
\frac nL\geq\frac{P^2}{2\log P}>P\geq12s+1>6s.
\]

Thus in both cases more than two good primes lie in \((n,2n]\). Since \(n\) is odd, at most two of these lie outside \([n+4,2n-2]\): the only possibilities are \(n+2\) and \(2n-1\). At least one good prime satisfies (2.2), and Lemma 2.1 gives \(G_n=S_n\).

Finally, every odd \(n<841\) has \(\operatorname{rad}(n)\leq n<1200\) and is already covered by (A). This removes the temporary lower bound and proves (B) for its entire stated range. \(\square\)

## 5. Scope and provenance

The baseline Atlas Daubechies note already proves all-index irreducibility by [KKL], gives the exact discriminant square criterion, proves the prime-degree case, and states Lemma 2.1 as a sufficient criterion. It retains an overall partial Galois-group status. A sufficient criterion involving the existence of a prime does not by itself imply that every odd prime-power degree, every degree in (A), or every degree in (B) is covered. Sections 3–4 provide the uniform existence argument and all finite exceptions needed for these full scopes.

The theorem does not classify all odd degrees, does not classify the even degrees, and does not resolve the complete Daubechies Galois-group conjecture. The original general partial record should be preserved. The new record may be marked `known` only with the exact disjunction (A) or (B), and the all-odd-prime-power corollary may be highlighted without deleting that scope.

The proof uses the classification-dependent primitive-cycle theorem of Jones. The prime estimates are unconditional. The finite bridge is a proof component, not a random sample or a numerical prediction: all 6453 degrees in the exact remaining region are accounted for, and its certificate checker uses only integer arithmetic and finite-field polynomial arithmetic.

## 6. References and checked inputs

- **[KKL]** Sudesh K. Khanduja, Ramneek Khassa, Shanta Laishram, *Some irreducibility results for truncated binomial expansions*, Journal of Number Theory 131 (2011), 300–308. Theorem 1.1 and equation (1). [DOI](https://doi.org/10.1016/j.jnt.2010.08.004); [author preprint](https://arxiv.org/pdf/1306.0758).
- **[J]** Gareth A. Jones, *Primitive permutation groups containing a cycle*, Bulletin of the Australian Mathematical Society 89 (2014), 159–165. Corollary 1.3. [DOI](https://doi.org/10.1017/S000497271300049X); [author preprint](https://arxiv.org/pdf/1209.5169).
- **[BMOR]** Michael A. Bennett, Greg Martin, Kevin O'Bryant, Andrew Rechnitzer, *Explicit bounds for primes in arithmetic progressions*, Illinois Journal of Mathematics 62 (2018), 427–532. Corollary 1.6, printed page 433. [Published paper](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf); [arXiv version history](https://arxiv.org/abs/1802.00085).
- **[RS]** J. Barkley Rosser, Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois Journal of Mathematics 6 (1962), 64–94. Corollary 3, equation (3.8), printed page 69. [DOI](https://doi.org/10.1215/ijm/1255631807); [scan of the original paper](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf).
- **[MV]** Hugh L. Montgomery, Robert C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134. Theorem 2, equation (1.10), printed page 121. [DOI](https://doi.org/10.1112/S0025579300004708); [published PDF on the author's site](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf).
- **Baseline Atlas:** [Daubechies-polynomial arithmetic](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/daubechies-polynomial-arithmetic.html), inspected at upstream commit `3dbfaf2` on 13 December 2026. Its all-index irreducibility, prime-degree theorem, sufficient prime-witness criterion, and overall partial scope are retained.

All theorem statements and the cited local coefficient formula were inspected in the linked primary full texts on 13 December 2026. This source comparison supports the difference from the specified Atlas baseline; it does not assert that an exhaustive historical literature search establishes novelty.
