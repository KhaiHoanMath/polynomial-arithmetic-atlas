# Complementary cycles for Taylor sections with denominators three to five

<span id="taylor-small-denominator-witnesses-theorem"></span>

The [thirds](taylor-third-power-groups.html),
[quarters](taylor-quarter-power-groups.html) and
[fifths](taylor-fifth-power-groups.html) have different exceptional factors.
The following argument proves their common group criteria in one place.
It develops the complementary-cycle method in
[Nguyen-Dang, Lemma 3.3, Section 4 and Appendix A](https://hub.valency.io/works/W_mep2xkcu_v3),
which credits Wei for the prime-witness method.

## 1. Uniform statement {#denominator-criterion}

Let \(s=a/b\) be reduced, \(0<|a|<b\), \(b\in\{3,4,5\}\). For
\[
 B_{s,n}(Y)=\sum_{k=0}^n \frac{(s)_k}{k!}Y^k,\qquad
 c_n=\frac{(s)_n}{n!},\qquad f=B_{s,n}/c_n,
\]
the [translation identity](taylor-local-and-radical-tests.html#taylor-translation)
gives
\[
 \lambda=(-1)^n/c_n,\qquad
 \Delta=(-1)^{n(n-1)/2}\frac{s(s+n)^{n-1}}{c_n^n}.
\]
For **every** \(n\ge4\), the following hold.

* The group of \(f\) is \(A_n\) if \(n\) is even and
  \((-1)^{n/2}a(a+bn)\) is a rational square. In every other case it
  is \(S_n\). In degree four it is always \(S_4\), and its quadratic
  discriminant field is never \(\mathbb Q(\sqrt{-3})\).
* Some prime \(q\) has \(v_q(\lambda)=-1\).
* For every prime \(p\), the Kummer kernel on the \(p\)-th roots over
  \(L(\mu_p)\), with \(L\) the seed splitting field, contains a vector
  with unequal coordinates.

Hence the [signed-norm theorem](taylor-signed-norm-groups.html#signed-norm-formula)
determines the full action on all \(nd\) roots for every \(d\ge1\).

A prime \(q>n\) dividing \(a+bj\) to the first power with \(0<j<n\)
gives exactly two local factors of degrees \(j,n-j\), a tame generator
of that cycle type, a root product of valuation \(-1\), and a normalized
pole valuation \(-k_j=-j/\gcd(j,n)\). These facts are proved in the
[local calculation](taylor-local-and-radical-tests.html#taylor-translation).
In particular \(q\nmid s(s+n)\), so \(v_q(\Delta)=-n\) is odd for odd
\(n\). For even \(n\), the discriminant class reduces directly to the
one stated above. It remains to prove alternating containment and to
supply enough local or finite-field witnesses.

## 2. The first four degrees {#denominator-small}

At \(n=1\) the sole root is \(-b/a\). The square classes of the
discriminants at \(n=2,3,4\) respectively are
\[
 -s(s+2),\qquad -6(s+1)(s+2),\qquad s(s+4).
\]
The following table lists their squarefree representatives.

| \(b\) | \(a\) | \(n=2\) | \(n=3\) | \(n=4\) |
|---:|---:|---:|---:|---:|
| \(3\) | \(-2\) | \(2\) | \(-6\) | \(-5\) |
| \(3\) | \(-1\) | \(5\) | \(-15\) | \(-11\) |
| \(3\) | \(1\) | \(-7\) | \(-42\) | \(13\) |
| \(3\) | \(2\) | \(-1\) | \(-15\) | \(7\) |
| \(4\) | \(-3\) | \(15\) | \(-30\) | \(-39\) |
| \(4\) | \(-1\) | \(7\) | \(-14\) | \(-15\) |
| \(4\) | \(1\) | \(-1\) | \(-30\) | \(17\) |
| \(4\) | \(3\) | \(-33\) | \(-462\) | \(57\) |
| \(5\) | \(-4\) | \(6\) | \(-1\) | \(-1\) |
| \(5\) | \(-3\) | \(21\) | \(-21\) | \(-51\) |
| \(5\) | \(-2\) | \(1\) | \(-1\) | \(-1\) |
| \(5\) | \(-1\) | \(1\) | \(-6\) | \(-19\) |
| \(5\) | \(1\) | \(-11\) | \(-11\) | \(21\) |
| \(5\) | \(2\) | \(-6\) | \(-14\) | \(11\) |
| \(5\) | \(3\) | \(-39\) | \(-39\) | \(69\) |
| \(5\) | \(4\) | \(-14\) | \(-21\) | \(6\) |

There are two rationally split quadratics, both at fifths. The remaining
quadratic groups are \(C_2\). All sixteen cubics and all sixteen quartics
have certified irreducible reductions, as do the quartic resolvents
\[
 T^3-C T^2+(BD-4E)T+4CE-B^2E-D^2
\]
for \(Y^4+BY^3+CY^2+DY+E\). The \(48\) witnesses have prime at most
\(47\). The negative cubic discriminants give \(S_3\). For each
quartic, transitivity on both roots and pair partitions forces the
order to be divisible by twelve. The nonsquare discriminant gives \(S_4\).

For \(n\le3\), the only possible nontrivial abelian subfield is the
quadratic field in the table. Thus \(|\mu(L)|=4\) when the class is
\(-1\), and \(2\) otherwise. In particular no seed contains \(\mu_3\).
The [rational-seed test](taylor-local-and-radical-tests.html#rational-seeds)
therefore requires \([L:\mathbb Q]\le6\), \(rw\le12\), and at most
two square tests per relation in the cyclotomic compositum.

## 3. Complete finite range through degree sixty-four {#denominator-finite}

For \(5\le n\le64\), transitivity follows from the factorization proofs
at [thirds](third-taylor-powers.html), [quarters](quarter-taylor-powers.html)
and [fifths](fifth-taylor-powers.html). A tame permutation of cycle
lengths \(j,n-j\) with \(\gcd(j,n)=1\) yields each cycle separately
by taking powers. A squarefree modular factorization supplies the
analogous Frobenius permutation, and each cycle coprime in length to
all others can be isolated. The following tests suffice for all \(960\)
seeds.

* A single cycle of length \(c>u\) with \(u\nmid c\) excludes a block
  of size \(u\). If it fixes every block setwise, its support is
  inside a single block. Otherwise its support is the union of its
  moved blocks.
* After all proper block divisors are excluded, a transposition gives
  \(S_n\), and a nontrivial cycle fixing at least three letters gives
  alternating containment by
  [Jones, Corollary 1.3](https://arxiv.org/pdf/1209.5169).
* In degree five, a transitive group with a three-cycle contains
  \(A_5\). Its intersection with \(A_5\) has order divisible by
  fifteen. Order fifteen would force a cyclic group by Sylow's
  theorem, and order thirty contradicts simplicity.

The finite proof uses \(78\) supplementary modular factorizations
on \(43\) seeds, all at primes at most \(73\). For instance at
\((s,n)=(-3/5,6)\) the place \(q=11\) gives a five-cycle, and the
monic reduction modulo \(19\) is
\[
 (Y+2)(Y+10)(Y+13)(Y^3+4Y^2+17Y+5).
\]
The cubic is irreducible. Thus the group is primitive with a three-cycle,
and its discriminant is a square, giving \(A_6\). In the whole finite
range the \(26\) alternating cases are exactly the following.

| \(s\) | Degrees |
|:--|:--|
| \(1/3,\ 2/3\) | \(\{8,16,40,56\},\ \{16,32\}\) |
| \(1/4,\ 3/4\) | \(\{12,20,56\},\ \{36,60\}\) |
| \(-3/5,\ -2/5,\ -1/5\) | \(\{6,30\},\ \{26,58\},\ \{10,34,58\}\) |
| \(1/5,\ 2/5,\ 3/5,\ 4/5\) | \(\{16,24\},\ \{32,48\},\ \{48\},\ \{12,28,64\}\) |

For the radical assertion there are \(10\,429\) certified places among
the \(976\) pairs with \(4\le n\le64\). Each pair has at least one,
and for \(950\) pairs the gcd of the \(k_j\) is one. Here is the complete
list of remaining \((n,p)\) with \(p\) dividing the recorded gcd.

\[
\begin{array}{c|l}
s&(n,p)\\\hline
-2/3&(4,3),(5,3),(7,5)\\
-1/3&(5,2),(7,2),(9,2),(13,2),(19,2),(21,2)\\
1/3&(5,2),(7,2),(11,2)\\
-3/4&(5,2)\\
-4/5&(4,3),(5,3),(7,3)\\
-3/5&(5,2),(11,2),(13,2)\\
-2/5&(4,3),(5,3)\\
-1/5&(4,3),(7,2)\\
1/5&(5,2)\\
3/5&(5,2),(7,2)
\end{array}
\]
For each listed pair the
[Frobenius phase test](taylor-local-and-radical-tests.html#frobenius-phases)
has unequal values. Its certificates use \(94\) irreducible factors
at primes at most \(43\). This completes every radical exponent.

## 4. From degree sixty-five to the analytic range {#denominator-chains}

Suppose \(n>64\) and a transitive group has permutations of type
\((j)(n-j)\) for indices in a set \(J_0\) with
\[
 n/2<j<n-\sqrt n.
 \tag{4}
\]
Suppose further that for every \(n=uv\), \(2\le u\le v\), there is
a \(j\) divisible by neither \(u\) nor \(v\). A block system with
block size \(u\) and \(v\) blocks would have either two block orbits,
forcing \(u\mid j\), or one, forcing \(v\mid j\). Interchanging
\(u,v\) gives the same test. Hence the group is primitive.

Apply [Müller, Theorem 3.3, pp. 374–375](https://www.numdam.org/item/ASNSP_2013_5_12_2_369_0.pdf).
At \(n>64\) the affine alternatives have shorter cycle of length at most
\(\sqrt n\). Apart from the natural alternating and symmetric actions,
the almost-simple cases here have shorter length \(1\) or \(n/2\).
Product actions require \(n=v^2\) and \(v\) dividing both cycle lengths,
excluded by choosing the witness for this factor pair. This proves
alternating containment. Both this classification and Jones's general
cycle theorem use the classification of finite simple groups.

Three pairwise coprime long indices suffice, since each block divisor
can divide at most one of them. They also give \(\gcd_j k_j=1\). The
transitivity hypothesis follows independently as soon as two distinct
unordered pairs of local factor degrees occur. Every proper rational
factor would have to take a degree in both pairs.

For \(65\le n<10^{12}\), the \(951\) certified intervals cover all
sixteen progressions. For a triple on \([L,H]\), each witness
\((j,q,c)\) satisfies
\[
 q>H,\quad 2j>H,\quad j<L,\quad (L-j)^2>L,\qquad
 a+bj=cq,\quad 1\le c<b,\quad q^2>bH+|a|.
\]
These imply the local hypotheses and (4) throughout the interval.
Two single indices use a shorter argument. For \(s=-1/3,n=73\)
the pairs \((j,q)\) are \((28,83),(53,79)\). For \(s=-3/4,n=67\)
they are \((19,73),(23,89)\). In each case the two local degree
pairs differ, the degree is prime, and the first tame permutation
has coprime cycle lengths. Its shorter isolated cycle fixes at least
three letters. The two \(k_j\) are coprime as well.

Primality for all \(5\,251\) distinct primes used in the recursive
certificates follows from complete factorization of \(q-1\) and the
Lucas test
\[
 z^{q-1}\equiv1\pmod q,\qquad
 \gcd(z^{(q-1)/\ell}-1,q)=1\quad(\ell\mid q-1,\ \ell\text{ prime}).
\]
These identities force multiplicative order \(q-1\). Recursion ends
at \(2\).

## 5. Explicit analytic range {#denominator-analytic}

Let \(n\ge10^{12}\), \(L=\log n>27.6\), and put
\[
 c=\begin{cases}2 & a,b\text{ odd},\\1&\text{otherwise},\end{cases}
 \qquad M=b\operatorname{rad}(b),\quad Q=\operatorname{lcm}(M,6),
 \qquad k=\frac b{8c}.
\]
Choose a reduced class \(\rho\bmod Q\) satisfying
\(c\rho\equiv a+b\pmod M\), with \(j=(cq-a)/b\) coprime to six
for \(q\equiv\rho\bmod Q\). The entries of a row correspond in order.

| \(b\) | \(a\) | \(c\) | \(Q\) | \(\rho\) |
|:--|:--|:--|:--|:--|
| \(3\) | \(-2,-1,1,2\) | \(1,2,2,1\) | \(18\) | \(1,1,11,5\) |
| \(4\) | \(-3,-1,1,3\) | \(1,1,1,1\) | \(24\) | \(1,19,5,7\) |
| \(5\) | \(-4,-3,-2,-1\) | \(1,2,1,2\) | \(150\) | \(1,1,53,77\) |
| \(5\) | \(1,2,3,4\) | \(2,1,2,1\) | \(150\) | \(103,7,29,59\) |

Set \(U=6kn\), \(V=7kn\), \(W=kn\), and
\[
 \mathcal P=\{q\text{ prime}: U<q\le V,\ q\equiv\rho\pmod Q\},
 \qquad T=\frac{W}{\varphi(Q)L}.
\]
We have \(3/16\le k\le5/8\), \(\varphi(Q)\le40\),
\(Q/k\le480\), \(V\le35n/8\). For these moduli and \(x\ge8\cdot10^9\),
[Bennett, Martin, O'Bryant and Rechnitzer, Theorem 1.2 and (1.10)–(1.11)](https://arxiv.org/pdf/1802.00085)
give, even with \(840\) in place of \(160\),
\[
 \left|\vartheta(x;Q,\rho)-\frac{x}{\varphi(Q)}\right|
 <\frac{x}{160\log x}.
\]
Since \(U+V=13W\) and \(\log V<L+1.48\), subtraction and division
by \(\log V\) yield
\[
 |\mathcal P|>
 T\frac{L}{L+1.48}\left(1-\frac{3.25}L\right)>0.83T,\qquad T>10^8.
 \tag{5}
\]
The coefficient increases with \(L\). Also \(n/\log n\) is increasing
in this range, so both bounds follow at the lower endpoint.

These primes give distinct long indices
\(3n/4-1<j\le7n/8+1\) satisfying (4). Also
\(\gcd(j,6ab)=1\) and \(q>9n/8\), so \(q^2>bn+|a|\).
In fact \(j\equiv1\bmod\operatorname{rad}(b)\), and a prime divisor
of \(a\) dividing \(j\) would divide \(cq\), impossible by the choice
of \(c\) and the size of \(q\).

For any integer \(u>1\), no such \(j\) can be a multiple of \(u\)
if \(\gcd(u,aQ)>1\). Otherwise \(u\mid j\) selects one reduced
class modulo \(Qu\). For \(u\le\sqrt n\), the interval
[Brun–Titchmarsh inequality, Montgomery and Vaughan, Theorem 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)
bounds the number of these primes by
\[
 \frac{2W}{\varphi(Q)\varphi(u)\log(W/(Qu))}<0.76T.
\]
To check the last inequality, \(\gcd(u,6)=1\) gives \(u\ge5\).

* For \(5\le u<25\) we have \(u\le23\), \(\varphi(u)\ge4\),
  \(\log(480u)<9.36\). The ratio to \(T\) is bounded by
  \(2L/(4(L-9.36))<0.76\).
* For \(25\le u\le1000\), \(\varphi(u)\ge\sqrt u\) for odd \(u\)
  by multiplication over prime powers. Evenness gives \(\varphi(u)\ge6\).
  The ratio is at most \(2L/(6(L-13.09))<0.64\).
* For \(1000<u\le\sqrt n\) we have \(\varphi(u)\ge32\) and
  \(\log(W/(Qu))\ge L/2-6.18\). The ratio is at most
  \(2L/(32(L/2-6.18))<0.23\).

These bounds decrease with \(L\). For \(u\ge\sqrt n\) the direct
count \(W/(Qu)+1\), divided by \(T\), is at most
\(L/\sqrt n+214L/n<0.01\).
For each \(n=uv\), \(2\le u\le v\), fewer than
\((0.76+0.01)T\) primes are excluded by the two divisibilities.
Comparison with (5) proves the criterion of Section 4. The very same
bounds exclude every common prime divisor of all the \(j\), so their
normalized values \(k_j\) have gcd one. This proves all three assertions
of Section 1 in the infinite range.

## 6. Certificate record {#denominator-certificates}

The [verification directory](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_classifications)
contains the following exact replays. The checks reconstruct coefficients
from the defining recurrence. Finite-field factors are verified by
Frobenius powers and polynomial gcds, together with their product and
squarefreeness.

* `verify_taylor_small_seed_certificates.py` checks the \(48\) irreducible
  reductions and the discriminants in Section 2.
* `verify_binomial_taylor_groups.py` checks the cycle tests and the full
  finite group table in Section 3.
* `verify_binomial_taylor_radical_certificates.py` checks every local
  valuation and every exceptional finite-field phase. The separate
  `verify_taylor_norm_heights.py` checks the \(976\) rational products.
* `verify_taylor_prime_chains.py` checks every interval endpoint, gap,
  gcd and recursive primality certificate in Section 4.

The analytic estimates of Section 5 are independent of the finite
certificate searches.
