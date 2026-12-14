## Complete statement {#necklace-2pq-theorem}

Let \(p>q\ge5\) be distinct odd primes. We use the integral normalization of the necklace polynomial

\[
 P_n(X)=\sum_{d\mid n}\mu(d)X^{n/d}.
\]

In the present family this is

\[
 P_{2pq}(X)=X^{2pq}-X^{pq}-X^{2p}-X^{2q}+X^p+X^q+X^2-X.
\tag{M1}
\]

Set

\[
 C_{2pq}(X)=\operatorname{lcm}\bigl(X^{p-1}-1,X^{q-1}-1,\Phi_6(X)\bigr),
 \qquad \Phi_6(X)=X^2-X+1,
\tag{M2}
\]

where the least common multiple is monic, and put

\[
 R_{2pq}(X)=\frac{P_{2pq}(X)}{X C_{2pq}(X)}.
\tag{M3}
\]

**Main theorem.** For every pair of distinct odd primes \(p>q\ge5\) and every positive integer \(s\), the polynomial

\[
 \boxed{R_{2pq}(X^s)\text{ is irreducible over }\mathbb Q.}
\tag{M4}
\]

Moreover, \(C_{2pq}\) is exactly the complete cyclotomic part of \(P_{2pq}\), every cyclotomic factor occurs once, and \(P_{2pq}\) is squarefree. The polynomial \(R_{2pq}\) has odd degree and constant coefficient \(1\). With

\[
 \mathcal C_{p,q}=\{m:m\mid p-1\text{ or }m\mid q-1\}\cup\{6\},
\tag{M5}
\]

the complete irreducible factorization after any positive power substitution is

\[
 P_{2pq}(X^s)
 =X^s R_{2pq}(X^s)
   \prod_{m\in\mathcal C_{p,q}}
   \prod_{\substack{d\mid ms\\ d/\gcd(d,s)=m}}\Phi_d(X).
\tag{M6}
\]

Every nonzero factor in (M6) occurs once. The zero root has multiplicity \(s\). Both the cyclotomic orders and the remaining irreducible factor are specified explicitly. More concretely, put

\[
 g=\gcd(p-1,q-1),\qquad
 \delta=\begin{cases}1,&p\equiv q\equiv2\pmod3,\\0,&\text{otherwise}.\end{cases}
\]

Then

\[
 C_{2pq}(X)=\frac{(X^{p-1}-1)(X^{q-1}-1)}{X^g-1}\,\Phi_6(X)^\delta,
\tag{M7}
\]

and

\[
 \deg R_{2pq}=2pq-p-q+1+g-2\delta.
\tag{M8}
\]

Thus the theorem classifies the complete factorization for every parameter pair; no factorization oracle or unresolved residual is hidden in its statement.

**Exact atlas scope.** This settles the entire existing record “Necklace at twice a product of two odd primes,” whose parameters are \(p>q\ge5\), including every power substitution. Previously that record proved the assertion only for \(q\in\{5,7,11\}\) or \(p>64q\). The new proof retains the original coefficient field and parameter range. It does not determine the Galois group at every pair, and it does not settle the larger conjecture for arbitrary squarefree necklace indices.

**Corollary for nonsquarefree indices.** If \(\operatorname{rad}(n)=2pq\) with \(p>q\ge5\), then

\[
 P_n(X)=P_{2pq}\bigl(X^{n/(2pq)}\bigr),
\]

so (M6) gives its complete rational factorization as well. This identity follows directly from the defining Möbius sum: only squarefree divisors contribute. Scaling from \(P_n\) to the usual necklace polynomial \(P_n/n\) does not alter irreducible factors.

The proof consists of uniform arguments and explicitly bounded exact computations. It does not extrapolate from a list of tested primes. All finite proof inputs, including complete modular factor coefficients, are supplied with reproducible checkers in the accompanying repository; the certificate appendix gives the exact location and commands.

## How the infinite parameter range is closed {#necklace-2pq-ranges}

The following table describes a partition of the full parameter range. A support is *collision-free* when its 28 positive pairwise differences are distinct.

| Parameter range | Seed irreducibility | Every positive substitution power |
|:---|:---|:---|
| \(q\ge131\) | Uniform Laurent lift | The same uniform lift |
| \(q<131\), collision-free support | Eight-mark reconstruction | Reconstruction after dilation |
| \(67\le q<131\), support collision | Refined uniform Laurent lift | Capelli and a recorded noncube witness |
| \(5\le q<67\), support collision | Complete modular certificates for 35 pairs | Capelli and a recorded noncube witness |

Every \(p>4q\) has collision-free support. Hence the last two rows contain only finitely many pairs: exactly 18 and 35, respectively. The 53 noncube witnesses all use rational primes at most \(103\). Reciprocal noncyclotomic factors are independently excluded for all parameters by two eliminations, a quantitative house bound and the complete 4,554-case modular gcd list.

The next sections prove each entry of this table. The final section assembles them without a remaining parameter restriction.

## Explicit cyclotomic classification {#necklace-2pq-cyclotomic}

Let \(p>q\ge5\) be distinct odd primes, and put

\[
P_{2pq}(X)=X^{2pq}-X^{pq}-X^{2p}-X^{2q}+X^p+X^q+X^2-X.
\tag{C1}
\]

**Theorem C.1.** The complete cyclotomic part of \(P_{2pq}\) is

\[
C_{p,q}(X)=\operatorname{lcm}\bigl(X^{p-1}-1,\ X^{q-1}-1,\ \Phi_6(X)\bigr).
\tag{C2}
\]

Every cyclotomic factor occurs with multiplicity one.

The proof determines the possible orders of roots of unity directly. All small vanishing-sum facts used in the argument are proved below.

### A balanced relation with eight terms

**Lemma C.2.** Let \(m\) be odd. Suppose

\[
z_1+z_2+z_3+z_4=w_1+w_2+w_3+w_4,
\qquad z_i^m=w_i^m=1.
\tag{C3}
\]

The eight signed terms can be partitioned either into four cancelling pairs, or into one cancelling pair together with two equilateral triples, one consisting of positive terms and the other of negative terms.

**Proof.** We first determine the weights and parities of the minimal vanishing subsums that can occur. Here *weight* means the number of terms, counted with repetition; *parity* is the unordered pair counting terms of odd and even order. Every term has order dividing \(2m\). Multiplication by a root of order dividing \(2m\) preserves or interchanges these two counts.

Consider a minimal vanishing sum of \(k\le8\) terms. Divide by one term so that the normalized sum contains \(1\), and let \(n\) be the least common multiple of the orders of its terms. This is the relative order.

We recall the elementary cyclotomic argument underlying the relative-order part of Mann's theorem. If a prime \(r\) satisfies \(r^2\mid n\), then

\[
[\mathbb Q(\zeta_n):\mathbb Q(\zeta_n^r)]=r.
\]

Grouping the terms by their exponents modulo \(r\), linear independence of \(1,\zeta_n,\ldots,\zeta_n^{r-1}\) over the smaller field forces each residue block to vanish separately. Minimality permits only one nonempty block. Since the term \(1\) is present, all exponents would be divisible by \(r\), contradicting the definition of \(n\). Thus \(n\) is squarefree.

For any prime \(r\mid n\), write the normalized roots as powers of a primitive \(r\)th root multiplied by roots of order dividing \(n/r\). The minimal polynomial of \(\zeta_r\) over \(\mathbb Q(\zeta_{n/r})\) is \(\Phi_r\). Hence the \(r\) subsidiary sums have a common value. This value is nonzero: otherwise minimality would force one nonempty block, and the ratios of all terms would have order dividing \(n/r\). Consequently every block is nonempty and \(r\le k\).

Suppose first that \(n\) has no prime divisor greater than \(3\), so all normalized terms are sixth roots of unity. A minimal vanishing sum of sixth roots is an opposite pair or an equilateral triple. To see this directly, put \(\xi=e^{\pi i/3}\) and let \(a_j\) count occurrences of \(\xi^j\). An opposite pair, if present, is the entire minimal sum. Otherwise rotate so that \(a_0>0\), whence \(a_3=0\). The identity \(\xi^2=\xi-1\) gives

\[
a_0-a_2-a_3+a_5=0,
\qquad a_1+a_2-a_4-a_5=0.
\]

The first equation implies \(a_2>0\), hence \(a_5=0\). The second implies \(a_4>0\), hence \(a_1=0\). Therefore \(a_0=a_2=a_4\), and minimality gives one equilateral triple.

It remains to consider the largest odd prime \(r\mid n\) when \(r=5\) or \(r=7\). There are \(r\) nonempty subsidiary sums and \(k<2r\), so one is a singleton. Divide every subsidiary sum by the root in that singleton; their common value becomes \(1\). Each subsidiary sum contains no nonempty vanishing subsum, by minimality of the original relation. These rotations still have order dividing \(2m\), preserving parity up to interchange.

If \(r=7\), either every block is a singleton or one block has two terms and the other six are singletons. Two unit complex numbers with sum \(1\) are \(\xi,\xi^{-1}\). The possible weights and parities are therefore \(7,(7,0)\) and \(8,(6,2)\).

If \(r=5\), then \(n/r\mid6\). Each subsidiary sum \(S\) consists of sixth roots, has value \(1\), and contains no nonempty vanishing subsum. Decompose \(S+(-1)\) into minimal vanishing sums of sixth roots. Every component must contain the unique added occurrence of \(-1\), since otherwise it would be a vanishing subsum of \(S\). Thus there is only one component. The sixth-root argument shows that \(S\) is either \(\{1\}\) or \(\{\xi,\xi^{-1}\}\). If exactly \(j\) of the five blocks are pairs, the weight and parity are \(5+j\) and \((5-j,2j)\), with \(0\le j\le3\).

This proves the following list of possible minimal weights at most eight and their parities:

| Weight | Parity, up to interchange |
|---|---|
| \(2\) | \((1,1)\) |
| \(3\) | \((3,0)\) |
| \(5\) | \((5,0)\) |
| \(6\) | \((4,2)\) |
| \(7\) | \((7,0)\) or \((4,3)\) |
| \(8\) | \((6,2)\) |

Partition the signed terms of (C3) into minimal vanishing subsums. Their total parity is \((4,4)\). The partitions of eight into allowed minimal weights are

\[
8,\qquad6+2,\qquad5+3,\qquad3+3+2,\qquad2+2+2+2.
\]

The first three have parities \((6,2)\), \((5,3)\), and either \((8,0)\) or \((5,3)\), respectively. None has parity \((4,4)\). In the partition \(3+3+2\), the triples must have opposite signs. The last partition gives four cancelling pairs. \(\square\)

The relative-order argument is classical; see [Mann (1965)](https://doi.org/10.1112/S0025579300005210). The small-weight list also agrees with [Conway–Jones (1976)](https://doi.org/10.4064/aa-30-3-229-240) and the broader classification of [Christie–Dykema–Klep, Theorem 3.3 and Table 1, arXiv:2008.11268v2](https://arxiv.org/abs/2008.11268v2).

### Two group-ring observations

Let \(G\) be a finite abelian group, with identity denoted by \(1\). For \(b,c\in G\), set

\[
B=(b-1)(c-1)=bc-b-c+1\in\mathbb Z[G].
\]

**Lemma C.3.** Suppose \(a,b,c\in G\setminus\{1\}\).

1. If \((a-1)B=0\), then \(a,b,c\) are the three distinct nonidentity elements of a subgroup isomorphic to \(C_2\times C_2\).
2. If \((a+1)B=0\), then \(a\) has order two.

**Proof.** If \(b=c\) and \(b^2\ne1\), there is a unique coefficient \(-2\) in \(B\). If \(bc=1\) and \(b\ne c\), there is a unique coefficient \(+2\). Invariance \(aB=B\) forces \(a=1\) in these cases, while anti-invariance \(aB=-B\) is impossible because the coefficient of opposite sign and magnitude two is absent. The remaining exceptional case is \(b=c\), \(b^2=1\), with \(B=2-2b\). Invariance again forces \(a=1\); anti-invariance forces \(a=b\), of order two.

Otherwise the elements \(1,bc,b,c\) are distinct. The positive coefficients of \(B\) lie at \(1,bc\), and the negative coefficients at \(b,c\). If \(aB=B\), multiplication by \(a\) interchanges each of these two pairs. Thus \(a=bc\), \(a^2=1\), \(ab=c\), and \(ac=b\). It follows that \(b^2=c^2=1\), giving the asserted Klein four subgroup.

If \(aB=-B\), the support is stable under multiplication by \(a\), with alternating signs along its orbits. Multiplication acts freely on group elements, so the order of \(a\) is two or four. In the order-four case the support is \(\{1,a,a^2,a^3\}\), with positive positions \(\{1,a^2\}\) and negative positions \(\{a,a^3\}\). Then \(\{b,c\}=\{a,a^3\}\) gives \(bc=1\), a contradiction. Hence \(a\) has order two. \(\square\)

**Corollary C.4.** Let \(m>1\) be odd, take \(G=(\mathbb Z/m\mathbb Z)^\times\), and let \(a=[2]\). Then

\[
(a-1)(b-1)(c-1)=0
\quad\Longrightarrow\quad b=1\text{ or }c=1,
\tag{C4}
\]

and

\[
(a+1)(b-1)(c-1)=0
\quad\Longrightarrow\quad b=1\text{ or }c=1\text{ or }m=3.
\tag{C5}
\]

Indeed, if \(b,c\ne1\), Lemma C.3 forces \(2^2\equiv1\pmod m\), hence \(m\mid3\). The unit group modulo \(3\) has order two and cannot contain a Klein four subgroup.

### Conductors divisible by one of the two primes

**Lemma C.5.** Suppose \(\zeta\) is a primitive \(d\)th root with \(P_{2pq}(\zeta)=0\). If \(p\mid d\), then \(d\mid q-1\). The statement with \(p,q\) interchanged also holds.

**Proof.** The argument is symmetric and does not use the ordering of the primes. In particular, the case \(p=5\) below is relevant after interchanging their names. Put

\[
A(X)=X^{2q}-X^q-X^2+X,
\qquad P_{2pq}(X)=A(X^p)-A(X).
\tag{C6}
\]

If \(p^2\mid d\), the extension \(\mathbb Q(\zeta)/\mathbb Q(\zeta^p)\) has degree \(p\), with basis \(1,\zeta,\ldots,\zeta^{p-1}\). All four exponents \(2q,q,2,1\) of \(A\) are nonzero modulo \(p\). Thus \(A(\zeta)\) has zero coefficient in the basis direction \(1\), whereas \(A(\zeta^p)\) belongs to the base field. Their equality forces both to vanish.

If \(p\) divides \(d\) exactly once, write \(d=pn\), with \((p,n)=1\), and choose roots \(\eta,\omega\) of orders \(n,p\) such that \(\zeta=\eta\omega\). The minimal polynomial of \(\omega\) over \(\mathbb Q(\eta)\) is \(\Phi_p\). A relation among \(1,\omega,\ldots,\omega^{p-1}\) therefore holds exactly when all \(p\) coefficients are equal. In \(A(\zeta)-A(\zeta^p)=0\), the nonconstant residue classes come only from \(2q,q,2,1\pmod p\).

For \(p\ge7\), some nonzero residue class is absent. Its coefficient is zero, so all coefficients are zero, giving \(A(\zeta)=0\). The same argument applies when \(p=5\), unless the four residues exhaust all four nonzero classes. Exhaustion occurs only for \(q\equiv4\pmod5\). The coefficients at \(\omega,\omega^2,\omega^3,\omega^4\) are then

\[
\eta,\qquad-\eta^2,\qquad\eta^{2q},\qquad-\eta^q.
\]

Equality of the first two forces \(\eta=-1\); the third coefficient is then \(1\), which differs from the first coefficient \(-1\). Thus exhaustion cannot occur in a vanishing relation. In every case \(A(\zeta)=0\).

Finally,

\[
A(X)=(X^q-X)(X^q+X-1).
\]

If \(\zeta^q+\zeta=1\), these two unit complex numbers must be the conjugate primitive sixth roots. This gives \(d=6\), incompatible with \(p\ge5\) and \(p\mid d\). Hence \(\zeta^q=\zeta\), so \(d\mid q-1\). \(\square\)

### Conductors divisible by four

**Lemma C.6.** If \(4\mid d\), then \(\Phi_d\mid P_{2pq}\) if and only if \(d\mid p-1\) or \(d\mid q-1\).

**Proof.** For a primitive \(d\)th root \(\zeta\), the map \(\zeta\mapsto-\zeta\) is a Galois automorphism. Indeed, \(-\zeta=\zeta^{1+d/2}\) and \(1+d/2\) is coprime to \(d\). Set

\[
u=\zeta^{pq},\qquad v=\zeta^p,\qquad w=\zeta^q,\qquad t=\zeta,
\]

and put \(A=u-v-w+t\), \(B=u^2-v^2-w^2+t^2\). Then \(P_{2pq}(\zeta)=B-A\). The automorphism fixes \(B\) and negates \(A\), so vanishing forces \(A=B=0\). Hence

\[
u+t=v+w,\qquad u^2+t^2=v^2+w^2,
\]

which imply \(ut=vw\). Thus \(\{u,t\}\) and \(\{v,w\}\) are the root multisets of the same monic quadratic and are equal. In particular, \(t=v\) or \(t=w\), giving the required divisibility. The converse follows directly by substitution. \(\square\)

### Odd conductors coprime to the two primes

Let \(m\) be odd with \((m,pq)=1\), and let \(\eta\) be a primitive \(m\)th root. All exponents occurring below are units modulo \(m\).

#### Roots of odd order

The equation \(P_{2pq}(\eta)=0\) is

\[
\eta^{2pq}+\eta^p+\eta^q+\eta^2
=\eta^{pq}+\eta^{2p}+\eta^{2q}+\eta.
\tag{C7}
\]

Apply Lemma C.2. If the terms decompose into four cancelling pairs, (C7) holds formally in the group ring of \((\mathbb Z/m\mathbb Z)^\times\), where it reads

\[
([2]-1)([p]-1)([q]-1)=0.
\]

Corollary C.4 gives \(p\equiv1\pmod m\) or \(q\equiv1\pmod m\). The trivial case \(m=1\) also satisfies these divisibilities.

Otherwise there is one cancellation and two opposite equilateral triples. Such triples imply \(3\mid m\); put \(h=m/3\). The exponents in either triple are congruent modulo \(h\) and differ by \(h,2h\) modulo \(m\). Since they are all units modulo \(m\), we must have \(3\mid h\): otherwise one of them would be divisible by \(3\). Thus \(9\mid m\).

Write \(b=p\pmod h\), \(c=q\pmod h\). Congruence of the positive triple gives the following possibilities, according to the exponent deleted in the cancellation:

| Deleted positive exponent | \((b,c)\) modulo \(h\) |
|---|---|
| \(2pq\) | \((2,2)\) |
| \(p\) | \((1/2,2)\) |
| \(q\) | \((2,1/2)\) |
| \(2\) | \((1/2,1/2)\) |

The negative triple gives:

| Deleted negative exponent | \((b,c)\) modulo \(h\) |
|---|---|
| \(pq\) | \((1/2,1/2)\) |
| \(2p\) | \((2,1/2)\) |
| \(2q\) | \((1/2,2)\) |
| \(1\) | \((2,2)\) |

Here \(1/2\) denotes the multiplicative inverse of \(2\) modulo \(h\). If the patterns match as written, equality of the cancelled exponents modulo \(m\), and hence modulo \(h\), gives respectively

\[
8\equiv1,\qquad \tfrac12\equiv4,\qquad
\tfrac12\equiv4,\qquad2\equiv\tfrac14\pmod h.
\]

Every case forces \(h\mid7\), contradicting \(3\mid h\). If the patterns differ as written, some coordinate gives \(2\equiv1/2\pmod h\), forcing \(h\mid3\). As \(3\mid h\), this leaves only \(h=3\) and \(m=9\).

We resolve this conductor exactly. The unit group modulo \(9\) is cyclic of order six, generated by \(2\). Define the linear map

\[
E:\mathbb Q[t]/(t^6-1)\longrightarrow\mathbb Q(\eta),
\qquad E(t^j)=\eta^{2^j}.
\]

Its kernel is the ideal generated by \(N(t)=1+t^2+t^4\). Indeed, \(E(N)=E(tN)=0\). The four roots \(\eta,\eta^2,\eta^4,\eta^5\) are linearly independent over \(\mathbb Q\), since a relation would be a polynomial of degree at most five vanishing at \(\eta\), whereas \(\Phi_9\) has degree six. The image has dimension four, and the two independent relations \(N,tN\) therefore span the kernel. They also span the ideal \((N)\) in the quotient, since \(t^2N=N\) there.

Choose \(r,s\in\{0,\ldots,5\}\) with \(p\equiv2^r\pmod9\), \(q\equiv2^s\pmod9\). Equation (C7) gives

\[
N(t)\mid(t-1)(t^r-1)(t^s-1)
\]

in \(\mathbb Q[t]\), because \(N\mid t^6-1\). Since \(\Phi_6(t)=t^2-t+1\) divides \(N\) and does not divide \(t-1\), it divides \(t^r-1\) or \(t^s-1\). Thus \(6\mid r\) or \(6\mid s\), giving \(p\equiv1\pmod9\) or \(q\equiv1\pmod9\).

We have proved, for every odd \(m\) coprime to \(pq\),

\[
\Phi_m\mid P_{2pq}
\quad\Longleftrightarrow\quad m\mid p-1\text{ or }m\mid q-1.
\tag{C8}
\]

The reverse implication follows directly from (C6) or its symmetric version.

#### Roots of order twice an odd number

Let \(\zeta=-\eta\), so \(\zeta\) has order \(2m\). The equation \(P_{2pq}(\zeta)=0\) becomes

\[
\eta^{2pq}+\eta^{pq}+\eta^2+\eta
=\eta^{2p}+\eta^{2q}+\eta^p+\eta^q.
\tag{C9}
\]

If the terms form four cancelling pairs, the group-ring equation is

\[
([2]+1)([p]-1)([q]-1)=0.
\]

Corollary C.4 gives \(p\equiv1\pmod m\), \(q\equiv1\pmod m\), or \(m=3\). Since \(p,q\) are odd, the first two conditions are equivalent to \(2m\mid p-1\) or \(2m\mid q-1\). The case \(m=1\) satisfies both divisibilities directly.

The triangle alternative cannot occur. As before, it would imply \(h=m/3\) with \(3\mid h\). Every three-term submultiset of the positive exponents \(\{2pq,pq,2,1\}\) contains either \(\{2pq,pq\}\) or \(\{2,1\}\). Congruence of that triple modulo \(h\) would give \(h\mid pq\) or \(h\mid1\). Since \((h,pq)=1\), either gives \(h=1\), contradicting \(3\mid h\).

Finally, \(m=3\) always gives a root. Let \(a=[2]\) in the order-two unit group modulo \(3\). If \([p]=1\) or \([q]=1\), the group-ring equation vanishes directly. Otherwise \([p]=[q]=a\), and

\[
(a+1)(a-1)^2=(a^2-1)(a-1)=0.
\]

Thus

\[
\Phi_{2m}\mid P_{2pq}
\quad\Longleftrightarrow\quad
2m\mid p-1\text{ or }2m\mid q-1\text{ or }m=3.
\tag{C10}
\]

Lemmas C.5 and C.6 and equations (C8), (C10) cover every positive conductor. The set of cyclotomic factors is therefore exactly the set in (C2).

### Multiplicities

Suppose \(\zeta^{p-1}=1\). Differentiating (C6) gives

\[
P_{2pq}'(\zeta)=(p-1)A'(\zeta).
\]

At every point on the unit circle,

\[
A'(\zeta)=2q\zeta^{2q-1}-q\zeta^{q-1}-2\zeta+1\ne0,
\]

since the first term has absolute value \(2q\), while the other three terms have total absolute value at most \(q+3<2q\). Thus every root of \(X^{p-1}-1\) is simple in \(P_{2pq}\). Interchanging \(p,q\) proves the same for \(X^{q-1}-1\).

The only remaining case is a primitive sixth root \(\zeta\) with \(p\equiv q\equiv5\pmod6\). Using \(\zeta^2-\zeta+1=0\), direct reduction gives

\[
P_{2pq}'(\zeta)=(2pq-p-q+2)\zeta-pq+2p+2q-1.
\tag{C11}
\]

The coefficient \(2pq-p-q+2\) is positive. Since \(\zeta\) is nonreal, this expression is nonzero. These roots are simple as well. This completes the proof of Theorem C.1. \(\square\)

## Excluding noncyclotomic inverse pairs {#necklace-2pq-reciprocal}

Let \(p>q\ge5\) be distinct odd primes, and set

\[
P_{2pq}(X)=X^{2pq}-X^{pq}-X^{2p}-X^{2q}+X^p+X^q+X^2-X,
\qquad F(X)=P_{2pq}(X)/X.
\]

The following analytic arguments show that a pair of roots \(\alpha,\alpha^{-1}\) of \(F\), with \(\alpha\) not a root of unity, can exist only in the finite range

\[
5\le q<67,\qquad q<p<64q.
\tag{R1}
\]

The finite certificates in the accompanying directory exclude that range as well. This proves that every reciprocal irreducible factor of \(F\) is cyclotomic. The same property then holds for every power substitution \(F(X^s)\).

The analytic argument invokes Dimitrov's explicit Schinzel–Zassenhaus theorem. All elimination, degree, and specialization steps are proved below.

### The house lower bound used here

We use the following consequence of Dimitrov's theorem: if a nonzero algebraic integer \(\alpha\) of degree \(d\) is not a root of unity, then some conjugate \(z\) of \(\alpha\) satisfies

\[
|z|\ge2^{1/(4d)}.
\tag{R2}
\]

For the algebraic units in this proof, this follows directly from the formulation for integer polynomials with constant term \(1\): apply it to the reversal of the monic minimal polynomial, normalized to have constant term \(1\), and invert the root obtained. The reversal is an integer polynomial, and it cannot be a product of cyclotomic polynomials when \(\alpha\) is not a root of unity.

Primary source: Vesselin Dimitrov, *The Schinzel–Zassenhaus conjecture*, Annals of Mathematics, article page <https://annals.math.princeton.edu/articles/22975>; preprint <https://arxiv.org/abs/1912.12545>. The explicit statement on the journal page is the disk bound \(2^{-1/(4d)}\).

Every root of \(F\) is an algebraic unit: \(F\) is monic with integer coefficients and constant term \(-1\).

### A uniform upper bound for every root outside the unit circle

Let \(z\) be any root of \(F\) with \(|z|>1\), and put \(t=|z|^{pq}>1\). The eight-term equation gives

\[
t^2
\le t+t^{2/q}+t^{1/q}+t^{2/p}+t^{1/p}
       +t^{2/(pq)}+t^{1/(pq)}.
\tag{R3}
\]

Because \(p>q\ge5\), every exponent in the six terms after \(t\) is strictly less than \(1/2\). If \(t\ge4\), the right side is strictly less than

\[
t+6\sqrt t\le4t\le t^2,
\]

a contradiction. Therefore

\[
|z|^{pq}<4.
\tag{R4}
\]

No hypothesis \(p>4q\) is needed for this bound.

### A short Laurent elimination gives \(q<64\)

Define

\[
A(X)=X^{2p}-X^p+X^{2q}-X^q-X^2+X,
\qquad B(X)=A(X^{-1}).
\]

Suppose that both \(\alpha\) and \(\alpha^{-1}\) are roots of \(F\), and put \(Y=\alpha^{pq}\). The two equations are

\[
Y^2-Y-A(\alpha)=0,\qquad
B(\alpha)Y^2+Y-1=0.
\tag{R5}
\]

Eliminating \(Y\) gives the necessary equation

\[
E(\alpha)=0,\qquad
E(X)=(A(X)B(X))^2-3A(X)B(X)-A(X)-B(X).
\tag{R6}
\]

One can verify the elimination without any division: the resultant in \(Y\) of the two quadratics in (R5) is exactly the expression on the right of (R6). Alternatively, their difference gives \((B+1)Y=1-AB\); substitution after multiplication by \((B+1)^2\) yields (R6), including the possible degenerate case \(B=-1\).

The exponents of \(AB\) range from \(-(2p-1)\) to \(2p-1\), and the coefficients at both extreme exponents are \(1\). Since \(p\ge7\), the extreme exponents \(\pm(4p-2)\) in \((AB)^2\) cannot be cancelled by the other terms of \(E\). Therefore

\[
\mathcal E(X):=X^{4p-2}E(X)
\]

is a nonzero monic integer polynomial of degree \(8p-4\), with constant term \(1\).

If \(\alpha\) is not a root of unity, its degree is consequently at most \(8p-4\). Choose the conjugate \(z\) from (R2), and apply (R4). We obtain

\[
2^{pq/(32p-16)}
\le |z|^{pq}<4=2^2.
\]

Thus

\[
pq<64p-32,\qquad q<64-\frac{32}{p}<64.
\tag{R7}
\]

Since \(q\) is prime, this implies \(q\le61\). In particular, all \(q\ge67\) are excluded analytically.

The resultant may have roots unrelated to an actual inverse pair. This does not affect the argument: only the necessary equation and its nonzero degree bound are used.

### The two-function map is generically injective

The next elimination bounds \(p\) for each remaining \(q\). Let

\[
Q(Z)=Z^{2q}-Z^q-Z^2+Z,\qquad m=2q.
\]

Then

\[
P_{2pq}(X)=Q(X^p)-Q(X).
\tag{R8}
\]

We first prove the following general elementary consequence of Lüroth's theorem.

**Lemma.** Let \(Q\in\mathbb C[Z]\) be nonconstant, with \(Q(0)=0\) and nonzero coefficient of \(Z\). Then

\[
\mathbb C(Q(z),Q(1/z))=\mathbb C(z).
\tag{R9}
\]

**Proof.** By Lüroth's theorem, the field on the left is \(\mathbb C(h(z))\) for a nonconstant rational function \(h\). Write \(Q(z)=a(h(z))\) and \(Q(1/z)=b(h(z))\), with rational functions \(a,b\).

The rational function \(Q(z)\) has exactly one pole, at \(z=\infty\). If \(c\) is a pole of \(a\), every point of the nonempty fiber \(h^{-1}(c)\) is a pole of \(a\circ h\). Thus \(h^{-1}(c)=\{\infty\}\). There can be only one such pole value \(c\), necessarily \(h(\infty)\). Similarly, the unique pole of \(Q(1/z)\) at \(z=0\) implies that the pole of \(b\) is \(h(0)\) and that

\[
h^{-1}(h(\infty))=\{\infty\},\qquad
h^{-1}(h(0))=\{0\}.
\]

The two target values are distinct: if they coincided, their fiber would contain both \(0\) and \(\infty\), contrary to either displayed equality.

After a fractional linear change on the target, \(h\) therefore has its only zero at \(0\) and its only pole at \(\infty\). If \(d=\deg h\), each of those points has multiplicity \(d\), and hence \(h(z)=cz^d\) for some \(c\ne0\). It follows that \(Q(z)\in\mathbb C(z^d)\) and is invariant under \(z\mapsto\zeta_dz\). Its nonzero linear coefficient forbids \(d>1\). Thus \(d=1\), proving (R9). \(\square\)

This argument uses full fibers with their possible ramification. Ramification cannot hide a pole or cancel it: at a point mapping to a pole of the outer rational function, the order of the composed pole is the product of two positive integers.

### The divided-difference resultant is nonzero

Put \(L=m-1=2q-1\), and define

\[
H(U,V)=\frac{Q(U)-Q(V)}{U-V},\qquad
H^*(U,V)=(UV)^L H(U^{-1},V^{-1}).
\tag{R10}
\]

Both are integer polynomials of degree at most \(L\) in each variable. We claim

\[
T(U):=\operatorname{Res}_V(H,H^*)\ne0.
\tag{R11}
\]

Here are the potential degenerate components explicitly:

* Neither coordinate axis is a common component. Indeed,
  \[
  H(0,V)=Q(V)/V\ne0,\qquad H^*(0,V)=V^L,
  \]
  and the analogous identities hold after exchanging \(U,V\).
* \(H\) has no vertical component \(U=c\): as a polynomial in \(V\), it is monic of degree \(L\), so \(H(c,V)\) cannot vanish identically. It has no horizontal component for the same reason.
* The diagonal \(U=V\) is not a component of \(H\), since \(H(U,U)=Q'(U)\ne0\).

If \(H,H^*\) nevertheless had a common component, its function field would therefore have nonconstant, nonzero coordinate functions \(U,V\), with \(U\ne V\), and would satisfy

\[
Q(U)=Q(V),\qquad Q(1/U)=Q(1/V).
\tag{R12}
\]

By (R9), there is a rational expression \(R(S,T)\) with

\[
z=R(Q(z),Q(1/z)).
\]

Its denominator is a nonzero rational function of \(z\). Substitution of the nonconstant \(U\) or \(V\) in the component's function field remains injective on \(\mathbb C(z)\), so this denominator remains nonzero. Applying \(R\) to (R12) would then give \(U=V\), a contradiction.

Thus \(H,H^*\) have no common component. Equivalently, they are relatively prime over \(\mathbb C(U)\) as polynomials in \(V\), so their resultant is nonzero. This proves (R11) without a specialization assumption or a genericity hypothesis on \(q\).

### Degree bound and the upper bound \(p<64q\)

Each polynomial in (R10) has \(V\)-degree \(L\), and every coefficient in \(U\) has degree at most \(L\). The Sylvester matrix has \(2L\) rows. Every determinant term is a product of \(2L\) entries, each of degree at most \(L\), so

\[
\deg T\le2L^2=2(2q-1)^2.
\tag{R13}
\]

Now suppose again that \(\alpha,\alpha^{-1}\) are roots of \(F\) and \(\alpha\) is not a root of unity. Then \(\alpha^p\ne\alpha\), since otherwise \(\alpha^{p-1}=1\). Equation (R8) and its inverse give

\[
H(\alpha,\alpha^p)=0,\qquad
H^*(\alpha,\alpha^p)=0.
\]

Hence \(T(\alpha)=0\), and its minimal polynomial degree satisfies

\[
d\le2(2q-1)^2.
\]

Using (R2) and (R4) once more,

\[
2^{pq/[8(2q-1)^2]}\le |z|^{pq}<4.
\]

Therefore

\[
p<\frac{16(2q-1)^2}{q}
  =64q-64+\frac{16}{q}
  <64q.
\tag{R14}
\]

Together, (R7) and (R14) give the finite range (R1).

### What the finite modular gcd certificates prove

For \(p>q\ge5\), define

\[
C_0(X)=
\operatorname{lcm}\bigl(X^{p-1}-1,X^{q-1}-1\bigr)
\,\Phi_6(X)^\delta,
\qquad
\delta=
\begin{cases}
1,&p\equiv q\equiv2\pmod3,\\
0,&\text{otherwise}.
\end{cases}
\tag{R15}
\]

This is a squarefree monic product of cyclotomic polynomials. When \(\delta=1\), neither \(p-1\) nor \(q-1\) is divisible by \(6\), so the extra \(\Phi_6\) is not already in the least common multiple.

We always have \(C_0\mid F\). The divisibility by the first two binomials follows from (R8) and its symmetric version: if \(\zeta^p=\zeta\), then \(Q(\zeta^p)-Q(\zeta)=0\). If \(\delta=1\) and \(\zeta\) is primitive of order \(6\), then

\[
\zeta^p=\zeta^q=\zeta^{-1},\qquad\zeta^{pq}=\zeta,
\qquad
\zeta^2-\zeta=\zeta^{-2}-\zeta^{-1}=-1,
\]

so the displayed formula for \(P_{2pq}(\zeta)\) also vanishes.

Its degree is

\[
c_0=p+q-2-\gcd(p-1,q-1)+2\delta.
\tag{R16}
\]

Because \(C_0\) is reciprocal up to a sign, it divides both \(F(X)\) and the ordinary reversal \(X^{\deg F}F(X^{-1})\).

For a prime \(\ell\), the certificate computes the gcd of these two polynomials in \(\mathbb F_\ell[X]\). Both integer polynomials have leading coefficient a unit, so reduction preserves the degree of any monic integer common divisor. Therefore

\[
\deg\gcd_{\mathbb Q[X]}(F,X^{\deg F}F(X^{-1}))
\le
\deg\gcd_{\mathbb F_\ell[X]}(\bar F,\overline{X^{\deg F}F(X^{-1})}).
\tag{R17}
\]

If the right side is \(c_0\), the known divisor \(C_0\) makes (R17) an equality and proves that the characteristic-zero gcd is exactly \(C_0\), up to its monic normalization. Thus there is no extra reciprocal factor, cyclotomic or otherwise, in that pair. A prime need not be a good-discriminant prime for this gcd upper-bound argument.

The certificate list has two disjoint ranges:

* \(q=5,7,11,\ q<p\le64q\): 266 pairs.
* \(13\le q<67,\ q<p\le64q\): 4,288 pairs.

Their union contains all 4,554 pairs needed in (R1), with the harmless boundary \(p\le64q\). The committed file `certificates/reciprocal.json` lists a witness prime for each pair; the only primes required are 1009 and 10007. The verifier independently reconstructs the complete prime-pair range, rejects missing or duplicate pairs, and recomputes every modular gcd using exact finite-field arithmetic. All 4,554 computations passed both generation and full replay. A separate audit also checked the boundary pairs and every case requiring the larger witness prime.

The program `verify_reciprocal.py` constructs the eight terms directly and accepts a pair only when the gcd degree equals (R16). No irreducibility inference is made from this gcd step alone.

### Power substitutions and the \(q=3\) boundary

If \(\beta,\beta^{-1}\) were non-root-of-unity inverse roots of \(F(X^s)\), their \(s\)-th powers would be inverse roots of \(F\), and \(\beta^s\) would still not be a root of unity. The preceding exclusion therefore applies to every \(s\ge1\).

The separate \(q=3\) family is outside the present theorem and certificate list.

## Uniform factor reversal and Laurent lifting {#necklace-2pq-lift}

Let \(p>q\ge5\) be distinct odd primes. Put

\[
P_{2pq}(X)=X^{2pq}-X^{pq}-X^{2p}-X^{2q}+X^p+X^q+X^2-X,
\qquad F_s(X)=P_{2pq}(X^s)/X^s.
\]

The index \(s\ge1\) is arbitrary. Write

\[
N=s(2pq-1),\qquad B=s(4p-1).
\]

For a Laurent polynomial \(A\), let \(A^\iota\) mean simultaneous inversion of every variable. For a monic integer polynomial \(A\) of degree \(d\) and constant coefficient \(a_0\in\{\pm1\}\), its **monic reversal** is

\[
A^\#(X)=a_0X^dA(X^{-1}).
\]

It is monic, has constant coefficient \(a_0\), and satisfies \(A^\#(A^\#)^\iota=AA^\iota\).

### Analytic conclusions

**Theorem L1.** If \(q\ge131\), then, for every \(s\ge1\), every monic \(G\in\mathbb Z[X]\) of degree \(N\) and constant coefficient \(-1\) satisfying

\[
GG^\iota=F_sF_s^\iota
\tag{L1}
\]

is \(F_s\) or \(F_s^\#\).

**Theorem L2.** If \(q\ge67\), the same conclusion holds for \(s=1\).

Consequently, in the respective ranges, \(F_s\) has exactly one nonreciprocal irreducible factor over \(\mathbb Q\), and that factor occurs once. Here an irreducible factor is called nonreciprocal when it is not associated to its reversal. Reciprocal irreducible factors are not ruled out by this conclusion alone.

To justify the consequence without an additional hypothesis, factor \(F_s\) into monic irreducible integer polynomials. All constant coefficients are \(\pm1\). For every two-element reversal orbit \(\{A,A^\#\}\), let \(m\) be the total multiplicity in that orbit. Reversing arbitrary submultisets produces all \(m+1\) distributions of these factors, independently for different orbits. If the total number of nonreciprocal factors, counted with multiplicity, were at least two, these choices would produce at least three distinct monic integer polynomials satisfying (L1), contrary to the theorem. There is at least one such factor: the first gap in the support of \(F_s\) is \(s\), while its last gap is \(spq\), so its support is not invariant under reflection. A product of reciprocal factors would be reciprocal.

If a separate inverse-pair exclusion proves that every reciprocal factor of \(F_s\) is cyclotomic, its complete noncyclotomic residual is therefore irreducible and occurs once.

### The eight labels and the support bound

The eight coefficients of \(F_s\) are \(\pm1\); its constant coefficient is \(-1\), and its leading coefficient is \(1\). Taking the coefficient of \(X^0\) in (L1) gives

\[
\sum_i G_i^2=8.
\tag{L2}
\]

Thus \(G\) has at most eight nonzero coefficients, including its two endpoints. There are at most six unknown interior support positions.

Double all support positions, so that we work with \(F_s(X^2)\) and \(G(X^2)\). Every support position of \(F_s(X^2)\) has the integer label \((b,c)\) representing \(b+cN\):

| Exponent before subtracting \(s\) | Position in \(F_s(X^2)\) | Label \((b,c)\) |
|---|---:|---:|
| \(sd\), \(d\in\{1,2,q,2q,p,2p\}\) | \(2s(d-1)\) | \((2s(d-1),0)\) |
| \(spq\) | \(2s(pq-1)\) | \((-s,1)\) |
| \(2spq\) | \(2s(2pq-1)=2N\) | \((0,2)\) |

These are eight distinct positions. The endpoints have labels \((0,0)\), \((0,2)\). The first coordinates range from \(-s\) to \(s(4p-2)\), so every first-coordinate difference has absolute value at most \(B=s(4p-1)\).

If two differences between positions of \(F_s(X^2)\) are equal as integers, the difference between their first-coordinate differences has absolute value at most \(2B\). If \(N>2B\), equality

\[
b_1+c_1N=b_2+c_2N
\]

therefore forces \(b_1=b_2\) and \(c_1=c_2\). Thus equal integer distances in this support have equal labels in both coordinates.

### The matching system includes cancellations

Write \(z_1,\ldots,z_k\) for the interior positions in the support of \(G(X^2)\), with \(k\le6\). Its endpoints are fixed at \(0\) and \(2N\).

Partition all ordered pairs of support positions \(z_i<z_j\) by their positive distance \(z_j-z_i\). In each class choose a representative pair. For each other pair in that class, impose equality of its distance with the representative distance. These are **comparison equations**.

In the doubled identity, the coefficient of a positive lag is the sum of the signed coefficient products over that distance class. If this coefficient is nonzero, (L1) implies that the same positive distance occurs among the support differences of \(F_s(X^2)\). Choose one such pair in \(F_s(X^2)\) and equate the representative distance to its label \(b+cN\). These are **matching equations**. Classes whose signed sum vanishes require no matching equation.

After moving the endpoint contributions to the right, the equations form

\[
Az=b+Nc,
\tag{L3}
\]

with integral \(A,b,c\). In every matching row, \(A\) is an edge-incidence row with the two endpoint columns removed, and \(|b_i|\le B\). In every comparison row, \(A\) is the difference of two such incidence rows and \(b_i=0\).

The contribution of the endpoint \(2N\) affects only \(c\), not \(b\). The actual integer support of \(G(X^2)\) is a solution of (L3).

The reason for using comparison equations even for a zero-sum distance class is that its monomials must remain at one common lifted distance. Otherwise cancellations that hold after one-variable specialization would not be justified before specialization.

### A circuit bound splits the two coordinates

An edge-incidence row has one entry \(1\), one entry \(-1\), and zero elsewhere before columns are removed. Every square subdeterminant of an edge-incidence matrix is \(0,1\), or \(-1\). One elementary proof is induction on its order: a column with at most one nonzero entry permits expansion; if every column has at least two, the square submatrix has exactly two entries in every row and column, and its row sum is zero, so the determinant vanishes. The same conclusion holds after removing arbitrary columns.

Take a minimal dependent set of \(r+1\) rows of \(A\), where \(r\le k\le6\), and choose \(r\) columns on which its rank is \(r\). The signed maximal minors yield an integral nonzero dependence vector \(w\) on those rows. Because the original row dependence is minimal, this is a multiple of its unique dependence and holds on every column of \(A\).

Suppose \(t\) of these rows are matching rows. Deleting a matching row leaves \(r-t+1\) comparison rows. Expanding each comparison row as a difference of two incidence rows bounds that cofactor by

\[
2^{r-t+1}.
\]

Only matching rows contribute to \(w\cdot b\). Hence, if \(t\ge1\),

\[
|w\cdot b|\le t2^{r-t+1}B\le2^rB\le64B.
\tag{L4}
\]

The middle inequality follows from \(t\le2^{t-1}\). If \(t=0\), the left side is zero. This also covers zero rows: a minimal dependence of rank zero has one row, and the usual empty determinant is \(1\).

Multiplying (L3) by \(w\) gives

\[
w\cdot b+N(w\cdot c)=0.
\]

Both terms in parentheses are integers. If \(N>64B\), (L4) implies \(w\cdot b=w\cdot c=0\). Minimal row dependences span the left kernel: subtract a dependence supported on a minimal dependent subset and continue by induction on support size. Thus every rational left-kernel vector annihilates \(b\) and \(c\), so both systems

\[
Aa=b,\qquad Ad=c
\tag{L5}
\]

are consistent over \(\mathbb Q\).

For \(q\ge131\),

\[
N-64B=s\bigl(2p(q-128)+63\bigr)>0,
\]

so the required bound holds, uniformly in \(p\) and \(s\).

### Construction and verification of the Laurent lift

Choose pivot and free coordinates for \(A\). Choose particular solutions \(a,d\) of (L5) whose free coordinates are zero. Choose a rational kernel basis \(k_1,\ldots,k_h\) having the identity matrix in its free coordinates. Since the actual support vector \(z\) is integral, it has the representation

\[
z=a+Nd+\sum_{j=1}^h t_jk_j,
\qquad t_j\in\mathbb Z,
\tag{L6}
\]

where \(t_j\) are its free coordinates.

Choose a positive integer \(D\) clearing all denominators of \(a,d,k_j\). In the rational Laurent polynomial ring

\[
\mathcal L=\mathbb Q[U^{\pm1},V^{\pm1},Z_1^{\pm1},\ldots,Z_h^{\pm1}],
\]

lift the monomial at the interior position \(z_i\) of \(G(X^2)\) to

\[
U^{Da_i}V^{Dd_i}\prod_{j=1}^hZ_j^{D(k_j)_i}.
\]

Lift its endpoints to \(1\) and \(V^{2D}\), retaining every coefficient. This defines \(\widetilde G\). Lift a term of \(F_s(X^2)\) with label \((b,c)\) to \(U^{Db}V^{Dc}\), retaining its coefficient; this defines \(\widetilde F\).

The homomorphism

\[
U\longmapsto X,\qquad V\longmapsto X^N,\qquad Z_j\longmapsto X^{t_j}
\tag{L7}
\]

sends these polynomials to \(G(X^{2D})\) and \(F_s(X^{2D})\). In particular, distinct original support positions cannot merge in the lift: merged Laurent monomials would specialize to equal powers of \(X\).

All comparisons and matchings hold in every lifted coordinate by (L5) and the kernel equations. Consequently:

1. Every distance class within \(G(X^2)\) lifts to one Laurent distance.
2. Every class whose signed sum is nonzero has the same Laurent distance as the corresponding class of \(F_s(X^2)\).
3. Every zero-sum class still sums to zero after lifting.
4. Distinct integer distance classes cannot merge, by specialization (L7).
5. Equal distances in \(F_s(X^2)\) already have equal two-coordinate labels, because \(N>2B\).

The constant autocorrelation coefficient is preserved by (L2); negative distances follow by inversion. This proves the exact Laurent identity

\[
\widetilde G\widetilde G^\iota=\widetilde F\widetilde F^\iota.
\tag{L8}
\]

This verification accounts for all signed cancellations. It does not assume that the support differences are collision-free.

### An elementary absolute-irreducibility lemma

Define

\[
A(X)=X^{2p}-X^p+X^{2q}-X^q-X^2+X,
\qquad H(T,X)=T^2-T-A(X).
\]

**Lemma.** For every pair of positive integers \(r,t\), the polynomial

\[
H(Y^t,X^r)=Y^{2t}-Y^t-A(X^r)
\tag{L9}
\]

is irreducible over \(\mathbb C\).

#### First step: \(H(T,X^r)\) is absolutely irreducible

If this monic quadratic in \(T\) were reducible over \(\mathbb C(X)\), it would have a root \(h\in\mathbb C(X)\). A finite pole of \(h\) would give a pole of twice that order in \(h^2-h\), impossible because \(A(X^r)\) is polynomial. Thus \(h\in\mathbb C[X]\).

Its degree is \(pr\) and its leading coefficient is \(\pm1\). Comparing coefficients from degree \(2pr-1\) down to degree \(pr\) determines every remaining coefficient successively and rationally. Hence \(h\in\mathbb Q[X]\). In fact \(h\in\mathbb Z[X]\): if \(h=J/d\), with \(J\in\mathbb Z[X]\), \(d>0\), and no prime dividing both \(d\) and all coefficients of \(J\), then

\[
J^2-dJ=d^2A(X^r).
\]

Reducing modulo a prime dividing \(d\) would give \(J^2=0\) in a polynomial ring over a field and would force every coefficient of \(J\) to be divisible by that prime, a contradiction.

Put \(R=X^{pr}+X^{qr}+X^r\). Reduction modulo \(2\) gives

\[
\bar h^2+\bar h=R^2+R.
\]

The domain \(\mathbb F_2[X]\) has only the two solutions \(u=0,1\) of \(u^2+u=0\). Hence

\[
h=R+\varepsilon+2K,
\qquad\varepsilon\in\{0,1\},\quad K\in\mathbb Z[X],\quad\deg K\le pr.
\]

Modulo \(4\), all terms in \(h^2-h\) of degree greater than \(pr\) are therefore the corresponding terms of \(R^2\). The coefficient at degree \(r(p+q)\) is exactly \(2\) modulo \(4\). Indeed \(p>q>1\) ensures that \(p+q\) is different from \(2p,2q,2,p+1,q+1\). But \(A(X^r)\) has coefficient zero there. This contradiction proves irreducibility over \(\mathbb C(X)\), hence absolute irreducibility by Gauss's lemma.

#### Second step: adjoining an arbitrary root of \(T\)

Let \(K_r=\mathbb C(X,T)\), where \(T^2-T=A(X^r)\). The affine point \((X,T)=(1,0)\) lies on this curve, and

\[
\left.\frac{\partial}{\partial X}\bigl(T^2-T-A(X^r)\bigr)\right|_{(1,0)}
=-r(p+q-1)\ne0.
\]

Thus the point is smooth, and \(T\) is a local parameter there. Equivalently, the associated discrete valuation \(v\) on \(K_r\) has \(v(T)=1\). For completeness, one can solve \(X\) uniquely as a formal power series in \(T\) near \(X=1\) by the formal implicit-function theorem; the resulting embedding into \(\mathbb C((T))\) gives this valuation.

The polynomial \(Z^t-T\) is Eisenstein for this discrete valuation, so adjoining a root \(Z\) gives an extension of degree \(t\) over \(K_r\). The first step gives \([K_r:\mathbb C(X)]=2\). Since \(T=Z^t\), the resulting field is \(\mathbb C(X,Z)\), of degree \(2t\) over \(\mathbb C(X)\). Its element \(Z\) satisfies (L9), a monic polynomial of degree \(2t\), which is therefore its minimal polynomial. This proves the lemma.

This argument proves every separate-power substitution directly. It does not need a Kummer-theory assertion about independence of two coordinate classes.

### The lifted polynomial is one nonreciprocal prime

The labels give the exact identity

\[
\widetilde F=U^{-2sD}H\bigl((U^sV)^D,U^{2sD}\bigr).
\tag{L10}
\]

For example, its leading two terms are \(V^{2D}-U^{-sD}V^D\), as required. Apply the Laurent-ring automorphism \(V\mapsto U^{-s}V\); apart from the monomial unit, (L10) becomes

\[
H(V^D,U^{2sD}).
\]

The lemma with \(r=2sD,t=D\) proves this polynomial absolutely irreducible. Localization to the Laurent ring preserves irreducibility because the polynomial is not a coordinate factor. Adjoining the independent Laurent variables \(Z_j\) also preserves primality. Hence \(\widetilde F\) is irreducible in \(\mathcal L\).

It is not associated to its inverse. To see this after the Laurent automorphism, use the polynomial \(H(V^D,U^{2sD})\). Its face of minimum \(V\)-exponent has at least two distinct points: its nonzero terms include \(U^{2sD}\) and \(U^{4psD}\). Its face of maximum \(V\)-exponent is the single term \(V^{2D}\). A Newton polytope that is invariant under reflection through a point has opposite faces of equal dimension. These two faces have dimensions one and zero. The polytope is not centrally symmetric, so the polynomial cannot be a Laurent unit times its inverse. Monomial multiplication and invertible integral changes of Laurent variables preserve this property.

In the UFD \(\mathcal L\), (L8) and the fact that \(\widetilde F,\widetilde F^\iota\) are nonassociated primes force

\[
\widetilde G=u\widetilde F
\quad\hbox{or}\quad
\widetilde G=u\widetilde F^\iota,
\tag{L11}
\]

where \(u\) is a Laurent unit. More explicitly, the exponents of these two primes in \(\widetilde G\) are nonnegative integers \(a,b\); inversion exchanges them, so (L8) gives \(a+b=1\). There can be no other irreducible factor.

A Laurent unit over \(\mathbb Q\) is a nonzero rational constant times a Laurent monomial. Equation (L8) gives \(u u^\iota=1\), so this rational constant is \(\pm1\). Under (L7), \(u\) specializes to \(\pm X^j\) for an integer \(j\).

In the first case of (L11), the minimum and maximum support positions of both specialized polynomials force \(j=0\), and their monic leading coefficients force the positive sign. Thus \(G=F_s\). In the second case, the support endpoints force \(j=2DN\); since \(F_s(0)=-1\), the monic leading coefficient forces the negative sign. Thus

\[
G(X^{2D})=-X^{2DN}F_s(X^{-2D})=F_s^\#(X^{2D}),
\]

and \(G=F_s^\#\). This proves Theorem L1.

### The five-variable refinement for the seed

Now take \(s=1\). The six low support positions of \(F_1\) lie in \([0,2p-1]\), its middle position is \(M=pq-1\), and its top position is \(N=2pq-1\).

There are thirteen positive distances that occur uniquely among all support pairs:

* The six distances from the top to each low position.
* The six distances from the middle to each low position.
* The distance \(N-M=pq\).

They are distinct: the middle-to-low distances are all below \(pq\), the top-to-low distances are all above \(pq\), and each list itself has distinct entries. They exceed every low-to-low distance because \(p(q-2)>2p-1\) for \(q\ge5\). Their signed autocorrelation coefficients are therefore nonzero.

Equation (L2) now forces every competing \(G\) to have exactly eight nonzero coefficients, all \(\pm1\). Indeed, if some coefficient had absolute value at least two, (L2) would allow at most five nonzero coefficients, hence at most \(\binom52=10\) positive nonzero autocorrelation lags, fewer than the thirteen just found.

At lag \(N-1\), the only possible pairs in a degree-\(N\) polynomial are \((0,N-1)\) and \((1,N)\). Since \(G_0=-1\), \(G_N=1\), the coefficient is

\[
G_1-G_{N-1}=1.
\]

With the two coefficients in \(\{0,1,-1\}\), the possibilities are \((G_1,G_{N-1})=(1,0)\) and \((0,-1)\). Monic reversal exchanges these possibilities. After reversing \(G\) if necessary, take \(G_1=1\), \(G_{N-1}=0\). The doubled support position \(2\) is now fixed, with label \((2,0)\). There are only five remaining unknown interior positions.

Construct the same equations, removing the columns for \(0,2,2N\). Moving the contribution at position \(2\) to the right changes a matching-row first coordinate by at most \(2\), and a comparison-row first coordinate by at most \(4\). Thus

\[
|b_i|\le B+2\quad\hbox{on matching rows},\qquad
|b_i|\le4\quad\hbox{on comparison rows}.
\]

For a minimal dependence of \(r+1\) rows, \(r\le5\), with \(t\) matching rows, the same cofactor expansion gives

\[
|w\cdot b|
\le t2^{r-t+1}(B+2)+(r+1-t)2^{r-t}\,4
\le\max(32B+384,768).
\tag{L12}
\]

When \(t=r+1\), the second summand is zero; the harmless formal factor \(2^{-1}\) is multiplied by zero. If \(t=0\), the bound is \(4(r+1)2^r\le768\). If \(t\ge1\), its largest value for \(r\le5\) is bounded by the \(r=5,t=1\) expression \(32B+384\). For instance the \(r=5\) expressions for \(t=1,\ldots,6\) are respectively

\[
32B+384,\quad32B+192,\quad24B+96,\quad16B+48,\quad10B+24,\quad6B+12.
\]

For \(q\ge67\) and \(p>q\), \(p\ge71\), and

\[
N-32B=2p(q-64)+31\ge457>384,
\qquad N\ge9513>768.
\]

Thus (L12) is strictly less than \(N\), and the systems split exactly as before. Lift the additional fixed position \(2\) to \(U^{2D}\). All remaining arguments, including the explicit formula for \(\widetilde F\), are unchanged. This proves Theorem L2.

The fixed-position argument has only been proved for \(s=1\): when \(s>1\), lag \(N-s\) can contain additional pairs with interior positions between \(0\) and \(s\). The proof does not silently extend this refinement to arbitrary powers.


The factor-reversal and exponent-lifting approach has precedents in Schinzel's *Reducibility of lacunary polynomials I* and Filaseta's *On the factorization of polynomials with small Euclidean norm*, §2. The proof here establishes its explicit constants and its bivariate irreducibility input directly.

## Collision-free supports and the complete finite seed list {#necklace-2pq-seeds}

### Reconstruction from eight marks

We use the following theorem of Postpischil and Gilbert: a set of eight real points whose positive pairwise distances are all distinct is determined by those distances, up to translation and reflection. Their paper proves the statement for seven through twelve marks; the exact statement is in §3, p. 148. The source describes an exhaustive symbolic search of linear systems, rather than a search restricted to bounded integer coordinates.

Suppose that the eight support points of \(F_s=P_{2pq}(X^s)/X^s\) have 28 distinct positive differences. A monic integer polynomial \(G\), with the same endpoints and \(GG^\iota=F_sF_s^\iota\), has coefficient-square sum \(8\), hence at most eight nonzero coefficients. The 28 nonzero positive autocorrelation lags require at least eight support points. Thus it has exactly eight coefficients, all \(\pm1\), and all 28 of its positive differences are distinct. Its distance set is the same as that of \(F_s\).

The eight-mark theorem identifies the support up to translation and reflection. After aligning the supports, each unique lag identifies the product of the two coefficients at its endpoints. These pair products determine all signs up to a common sign: fix one endpoint sign and recover every other sign from its product with that endpoint. Monicity fixes the common sign. Thus \(G=F_s\) or \(G=F_s^\#\). The factor-reversal argument in the uniform lifting section now proves that \(F_s\) has exactly one nonreciprocal irreducible factor, counted with multiplicity. Since every reciprocal factor is cyclotomic, this is precisely the required irreducibility of \(R_{2pq}(X^s)\).

### Why only a bounded list can collide

Let \(B=\{1,2,q,2q\}\). The support of \(P_{2pq}\) is \(B\cup pB\). If \(p>4q\), the six internal differences of \(B\) are the distinct numbers

\[
 1,\ q-2,\ q-1,\ q,\ 2q-2,\ 2q-1.
\]

The internal differences of \(pB\) are their multiples by \(p\), all larger than the differences of \(B\). Each mixed difference \(pa-b\), for \(a,b\in B\), is positive and at least \(p-2q>2q\). It cannot equal an internal difference of \(B\), and it cannot equal an internal difference of \(pB\), because \(0<b<p\) makes it nonzero modulo \(p\). Finally,

\[
 pa-b=pc-d\quad\Longrightarrow\quad p(a-c)=b-d,
 \qquad |b-d|<p,
\]

so \(a=c\) and \(b=d\). Thus all 28 differences are distinct. Translation and dilation by \(s\) preserve this property.

For \(q<131\), it therefore suffices to enumerate the primes \(q<p\le4q\). Direct enumeration of these finitely many primes and all 28 differences gives exactly 53 pairs with a collision. The list is reproduced in the certificate appendix. Of these, 35 have \(q<67\); the other 18 are covered by the uniform seed theorem L2. The verification programs regenerate this scope independently and require an exact match with the certificate records.

### A strict lower bound on every possible rational factor degree

Let \(U\) be a noncyclotomic irreducible factor of \(P_{2pq}/X\), of degree \(e\). Its roots are algebraic units. Degree one would give the rational units \(\pm1\), already cyclotomic, so \(e>1\). Dimitrov's house bound and the upper root bound proved in the reciprocal section imply

\[
 2^{pq/(4e)}\le |z|^{pq}<4,
 \qquad\text{hence}\qquad 8e>pq.
\tag{S1}
\]

Consequently, if \(R_{2pq}\) of degree \(D\) were reducible, every proper factor and its complementary factor would have degree at least

\[
 b_{p,q}=\lfloor pq/8\rfloor+1.
\tag{S2}
\]

Every possible proper factor degree therefore lies in \([b_{p,q},D-b_{p,q}]\). The strict inequality in (S1) is retained in the integer cutoff.

### The modular proof for all 35 remaining seeds

The verifier constructs \(F=P_{2pq}/X\) over \(\mathbb Z\), computes its monic reciprocal gcd, divides exactly, and obtains \(R\). The earlier reciprocal exclusion shows that this gcd is precisely the cyclotomic part. For each recorded prime \(\ell\), the certificate supplies the entire factorization

\[
 \overline R=\prod_j h_j^{a_j}\quad\text{in }\mathbb F_\ell[X],
\tag{S3}
\]

including every coefficient of every monic irreducible \(h_j\) and every multiplicity \(a_j\). The independent replay verifies primality of \(\ell\), irreducibility of each \(h_j\), and exact equality of the product in (S3) with \(\overline R\).

A monic integral rational factor preserves its degree upon reduction at every prime. Its degree must therefore be a subset sum of the degrees \(\deg h_j\), with each degree available \(a_j\) times. The replay intersects those subset-sum sets over the recorded primes, starting with

\[
 \{0,D\}\cup\bigl([b_{p,q},D-b_{p,q}]\cap\mathbb Z\bigr).
\tag{S4}
\]

At every one of the 35 seeds the final intersection is exactly \(\{0,D\}\). Thus no proper rational factor exists. This argument does not require squarefree reduction; all modular multiplicities are retained.

The complete replay checked 64 modular prime certificates containing 447 irreducible finite-field factors. The largest residual degree is 22,105, and the largest certificate prime is 17. Generation used `nmod_poly.factor`; the separate replay used `fmpz_mod_poly.is_irreducible`, exact products and independently repeated degree intersections. Complete factor coefficients are retained in the compressed JSON certificates. These counts describe proof inputs, not a numerical approximation to an unbounded claim.

The 18 remaining collision pairs have \(67\le q<131\), so theorem L2 proves their seed irreducibility without additional modular seed certificates. Every one of the 53 pairs has a local noncube witness, which is used in the next section to pass from the seed to all powers.

## From the finite seeds to every substitution power {#necklace-2pq-capelli}

We prove a general criterion and then apply it to all 53 remaining pairs. Let \(R\in\mathbb Z[X]\) be monic, irreducible and nonreciprocal, of odd degree, constant coefficient \(1\), and Mahler measure at most \(\sqrt8\). A single noncube witness of the kind below proves that \(R(X^s)\) is irreducible for every positive integer \(s\).

In the application, write \(P=P_{2pq}\), \(F=P/X=C_{2pq}R_{2pq}\), and abbreviate \(R=R_{2pq}\). The seed irreducibility is provided by the preceding uniform or finite proofs; the noncube test is not being used circularly to prove it.

### The residual has odd degree, constant \(1\), and norm \(-1\)

Both \(1\) and \(-1\) are roots of \(P\). Direct differentiation gives

\[
P'(1)=(p-1)(q-1),\qquad
P'(-1)=-3(p-1)(q-1),
\]

so \(\Phi_1\) and \(\Phi_2\) occur exactly once. Every other cyclotomic polynomial has even degree and constant term \(1\), irrespective of multiplicity. Consequently, \(C\) has even degree and constant term \(-1\). Since \(F\) is monic of odd degree \(2pq-1\) and has constant term \(-1\), the residual \(R\) is monic with odd degree \(d\) and constant term \(1\).

Thus, once \(R\) is irreducible and \(\alpha\) is a root,

\[
N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)=(-1)^dR(0)=-1.
\tag{K1}
\]

The cyclotomic multiplicities have already been determined by the explicit classification.

### All prime powers other than cubes are excluded

Let \(K=\mathbb Q(\alpha)\), with \(R\) irreducible and nonreciprocal.

If \(\alpha=\beta^\ell\) for a prime \(\ell\) and \(\beta\in K\), then

\[
\mathbb Q(\alpha)\subseteq\mathbb Q(\beta)\subseteq K,
\]

so \(\mathbb Q(\beta)=K\). Also \(\beta\) is an algebraic integer, by transitivity of integrality applied to \(T^\ell-\alpha\). It is nonreciprocal: an embedding taking \(\beta\) to \(\beta^{-1}\) would take \(\alpha\) to \(\alpha^{-1}\), contrary to nonreciprocity of \(R\).

Smyth's theorem therefore gives \(M(\beta)\ge\theta\), where \(\theta>1\) is the real root of \(T^3-T-1\). Since the two elements generate the same degree-\(d\) field,

\[
M(\alpha)=M(\beta)^\ell\ge\theta^\ell.
\tag{K2}
\]

The complete cyclotomic part has Mahler measure \(1\), while the eight coefficients of \(F\) are \(\pm1\). Jensen's inequality and Parseval's identity give

\[
M(\alpha)=M(R)=M(F)\le\left(\sum_iF_i^2\right)^{1/2}=\sqrt8.
\tag{K3}
\]

As \(\theta>13/10\) and \((13/10)^5>\sqrt8\), (K2)–(K3) exclude every prime \(\ell\ge5\).

For \(\ell=2\), equation (K1) excludes a square: the norm of a square in \(K\) is a square in \(\mathbb Q\), hence cannot equal \(-1\).

The exceptional binomial obstruction \(\alpha=-4\beta^4\) is excluded as well. Taking norms gives

\[
-1=(-4)^dN(\beta)^4,
\]

and hence \(2d+4v_2(N(\beta))=0\). This is impossible for odd \(d\), because \(v_2(N(\beta))\) is an integer.

It remains only to exclude cubes in \(K\).

Primary source for the bound: Chris Smyth, *The Mahler measure of algebraic numbers: a survey*, §5.1, equation (15), <https://webhomes.maths.ed.ac.uk/~chris/papers/Smyth240707.pdf>; this is the original theorem's author, giving the precise nonreciprocal bound. Original paper: *On the product of the conjugates outside the unit circle of an algebraic integer*, Bull. London Math. Soc. 3 (1971), 169–175, DOI 10.1112/BLMS/3.2.169.

### The simple-root certificates exclude cubes without a discriminant hypothesis

Each certificate gives a prime \(\ell\equiv1\pmod3\) and \(a\in\mathbb F_\ell^\times\) satisfying

\[
P(a)=0,\qquad P'(a)\ne0,\qquad P(a^{-1})\ne0,\qquad
a^{(\ell-1)/3}\ne1.
\tag{K4}
\]

Because every cyclotomic polynomial is reciprocal up to a sign, \(C(a)=0\) would imply \(C(a^{-1})=0\) and therefore \(P(a^{-1})=0\). Hence \(C(a)\ne0\). Since \(a\ne0\), the first condition in (K4) gives \(R(a)=0\), and differentiation of \(P=XCR\) shows that \(R'(a)\ne0\).

Hensel's lemma lifts \(a\) to a root \(r\in\mathbb Z_\ell^\times\) of \(R\). Irreducibility of \(R\) yields an embedding

\[
K=\mathbb Q(\alpha)\hookrightarrow\mathbb Q_\ell,\qquad \alpha\longmapsto r.
\]

If \(\alpha=\beta^3\) in \(K\), then the image \(b\) of \(\beta\) satisfies \(b^3=r\). Its \(\ell\)-adic valuation is zero, so reduction gives \(a=\bar b^3\) in \(\mathbb F_\ell^\times\). This contradicts the last condition in (K4).

The argument does not require \(\ell\) to avoid the discriminant of the whole residual, or a Dedekind factorization theorem hypothesis. A single simple linear root is sufficient.

Independent audit recomputed all conditions (K4), and every stored derivative, inverse, inverse-value, and cube-test residue, for all 53 records in the supplied cube certificate file. All passed.

### Capelli gives every positive substitution exponent

Capelli's composition theorem states that, for irreducible \(R\),

\[
R(X^s)\text{ is irreducible over }\mathbb Q
\quad\Longleftrightarrow\quad
X^s-\alpha\text{ is irreducible over }K.
\]

The binomial criterion says that \(X^s-\alpha\) is irreducible in characteristic zero if and only if \(\alpha\notin K^\ell\) for every prime \(\ell\mid s\), and, when \(4\mid s\), \(\alpha\notin-4K^4\).

The preceding norm, Mahler-measure and local arguments exclude all these obstructions. Thus \(R(X^s)\) is irreducible for every \(s\ge1\).

Primary reference read directly: N. H. Guersenzvaig, *Elementary criteria for irreducibility of \(f(X^n)\)*, §3, Capelli's Theorems 1–2, <https://arxiv.org/pdf/1303.5333>. The paper uses \(Q\) for an arbitrary fraction field, so its statements apply to the number field \(K\), not just to \(\mathbb Q\).

## Proof of the main theorem and an example {#necklace-2pq-completion}

The cyclotomic classification proves that the polynomial in (M2) is the complete cyclotomic part, with every cyclotomic root simple. The reciprocal-exclusion argument proves that there are no other reciprocal factors, and this remains true after every substitution \(X\mapsto X^s\).

If \(q\ge131\), theorem L1 gives factor-reversal uniqueness for every \(s\). Its consequence identifies exactly one nonreciprocal irreducible factor, counted with multiplicity. Since the entire remaining factor is \(R_{2pq}(X^s)\), this proves the assertion in that range.

Suppose next that \(q<131\). When the support is collision-free, eight-mark reconstruction proves the same conclusion after every dilation. Otherwise \(p\le4q\), and the pair belongs to the complete 53-pair list. If \(q\ge67\), theorem L2 proves seed irreducibility; if \(q<67\), the complete modular degree certificates prove it. In either case the corresponding simple-root noncube witness, the norm and Mahler-measure arguments, and Capelli's criterion prove irreducibility after every positive substitution power.

These cases exhaust all distinct odd primes \(p>q\ge5\). There is no remaining bounded or unbounded window. The residual is nonconstant: the support of \(F_s\) has first gap \(s\) and last gap \(spq\), so it is not invariant under reflection and cannot be a product of reciprocal polynomials alone.

The seed residual is irreducible in characteristic zero, hence has simple roots. It shares no root with the cyclotomic part, whose roots are already simple, and the zero root is simple. This also proves squarefreeness of \(P_{2pq}\). The root-order argument giving the cyclotomic factorization of \(\Phi_m(X^s)\) proves (M6), including all multiplicities. The identity for indices with radical \(2pq\) then proves the stated corollary. \(\square\)

**Example outside the previously complete ranges.** Take \((p,q)=(17,13)\), so \(2pq=442\). Then

\[
 C_{442}(X)=\frac{(X^{16}-1)(X^{12}-1)}{X^4-1},
\]

and

\[
 R_{442}(X)=
 \frac{(X^4-1)
 \bigl(X^{442}-X^{221}-X^{34}-X^{26}+X^{17}+X^{13}+X^2-X\bigr)}
 {X(X^{16}-1)(X^{12}-1)}.
\]

This is a monic integer polynomial of degree \(417\). The theorem proves that \(R_{442}(X^s)\) is irreducible over \(\mathbb Q\) for every \(s\ge1\). Its degree is \(417s\), and the other factors of \(P_{442}(X^s)\) are exactly the zero factor and the cyclotomic factors specified by (M6).

### Mathematical and computational provenance

The elementary cyclotomic classification, the explicit Laurent lifting bounds, the two reciprocal eliminations and the all-power deduction are proved in this note. The factor-reversal method has classical precedents, cited below. The proof uses established external theorems for the quantitative house bound, eight-mark reconstruction, the nonreciprocal Mahler-measure lower bound and the binomial irreducibility criterion. Historical priority for the final assembled theorem is not asserted solely from a literature search.

The finite computations are part of the proof. The bounds in the written arguments reduce the remaining work to the exact lists supplied here. Every required reciprocal gcd, every finite seed factorization, every degree intersection, and every local noncube witness was replayed. The verification uses exact integer and finite-field arithmetic; it is not a Lean formalization or an independent human peer review.

The Galois-group column retains its earlier scope. In particular, this note proves no uniform symmetric-group classification for the residuals and no uniform direct-product formula for the splitting field of the full polynomial. The larger arbitrary-index necklace irreducibility problem also remains outside this theorem.

**Acknowledgement.** The author acknowledges support from the Morningside Center of Mathematics, Chinese Academy of Sciences. This research note was developed with AI assistance; its mathematical dependencies and reproducible finite certificates are specified explicitly.

## References and the exact inputs used {#necklace-2pq-references}

1. **V. Dimitrov**, *A proof of the Schinzel–Zassenhaus conjecture on polynomials*, arXiv:1912.12545v1, Theorem 1. [Author preprint](https://arxiv.org/pdf/1912.12545v1). The monic irreducible polynomial of degree \(d>1\) has a conjugate of modulus at least \(2^{1/(4d)}\), unless it is cyclotomic. The [Annals article page](https://annals.math.princeton.edu/articles/22975) records acceptance in 2026 and states the equivalent reciprocal disk bound.

2. **E. Postpischil and P. Gilbert**, *There are no new homometric Golomb ruler pairs with 12 marks or less*, Experimental Mathematics **3** (1994), 147–152. [Full text](https://emis.de/ft/52010), §3, p. 148. The eight-mark case of their symbolic exhaustive theorem is the reconstruction input. Its coordinates are arbitrary positive real segment lengths; no bound on integer marks is imposed.

3. **C. J. Smyth**, *On the product of the conjugates outside the unit circle of an algebraic integer*, Bulletin of the London Mathematical Society **3** (1971), 169–175. [DOI](https://doi.org/10.1112/blms/3.2.169). The precise bound \(M(\alpha)\ge\theta\), where \(\theta^3-\theta-1=0\), is also stated by the same author in *The Mahler measure of algebraic numbers: a survey*, §5.1, equation (15), [author PDF](https://webhomes.maths.ed.ac.uk/~chris/papers/Smyth240707.pdf).

4. **N. H. Guersenzvaig**, *Elementary criteria for irreducibility of \(f(X^n)\)*, arXiv:1303.5333v2 (2013), §3, Capelli's Theorems 1–2. [Full text](https://arxiv.org/pdf/1303.5333v2). This verifies the composition criterion and the exact exceptional obstruction \(-4K^4\). The notation \(Q\) in that paper denotes an arbitrary fraction field; the theorem applies to the number fields used here.

5. **M. Filaseta**, *On the factorization of polynomials with small Euclidean norm*, in *Number Theory in Progress*, vol. 1 (1999), 143–163. [Author PDF](https://people.math.sc.edu/filaseta/papers/factorpaper.pdf), §2, especially Lemma 1. This is a precedent for factor reversal, preservation of coefficient norm and exponent-matching systems. All explicit constants and lifting steps used here are proved in the present text.

6. **A. Schinzel**, *Reducibility of lacunary polynomials I*, Acta Arithmetica **16** (1969), 123–160. [DOI](https://doi.org/10.4064/aa-16-2-123-160). General historical background for lacunary-factor classification; the needed argument is supplied here, with Filaseta's exposition checked directly.

7. **L. Christie, K. J. Dykema and I. Klep**, *Classifying minimal vanishing sums of roots of unity*, arXiv:2008.11268v2 (16 December 2025), Theorem 3.3 and Table 1. [Versioned text](https://arxiv.org/pdf/2008.11268v2). The weight-at-most-eight parity list corroborates the elementary proof included in the cyclotomic section. No conjectural higher-weight computation in that paper is used.

8. **H. B. Mann**, *On linear relations between roots of unity*, Mathematika **12** (1965), 107–117. [DOI](https://doi.org/10.1112/S0025579300005210). The required relative-order reduction is proved directly here. Its classical statement is also recorded in J.-H. Evertse, *The number of solutions of linear equations in roots of unity*, [author text](https://pub.math.leidenuniv.nl/~evertsejh/98-roots.pdf), introduction.

9. **T. Hyde**, *Cyclotomic factors of necklace polynomials*, Acta Arithmetica **204** (2022), 287–316. [Author text](https://pages.vassar.edu/thyde/files/2023/08/Hyde-Cyclotomic-factors-of-necklace-polynomials.pdf). Background on the arithmetic of necklace polynomials; the exact \(2pq\) classification used in this note is proved independently above.

## Complete finite certificate list {#necklace-2pq-certificates}

This table lists every support-collision pair with \(q<131\). For the 35 pairs with \(q<67\), the seed column gives all recorded modular primes; for the other 18, theorem L2 supplies the seed. The last two columns give the simple-root noncube witness in (K4). The checker regenerates the entire parameter list and requires equality, so a missing row is a verification failure.

| \(q\) | \(p\) | \(\deg R\) | Seed proof: modular primes or L2 | \(\ell\) | \(a\) |
|---:|---:|---:|:---|---:|---:|
| 5 | 7 | 61 | 3, 17, 5 | 31 | 21 |
| 5 | 11 | 95 | 3, 7 | 37 | 15 |
| 5 | 13 | 117 | 7, 3 | 31 | 11 |
| 5 | 19 | 169 | 13 | 67 | 17 |
| 7 | 13 | 169 | 3 | 67 | 47 |
| 7 | 19 | 247 | 3 | 43 | 26 |
| 11 | 13 | 265 | 2, 3 | 67 | 35 |
| 11 | 23 | 473 | 7, 3 | 79 | 44 |
| 11 | 31 | 651 | 7, 3 | 43 | 15 |
| 11 | 43 | 895 | 3 | 67 | 18 |
| 13 | 19 | 469 | 11 | 67 | 26 |
| 13 | 37 | 925 | 11, 3, 5 | 79 | 43 |
| 17 | 19 | 613 | 5 | 103 | 53 |
| 17 | 67 | 2,197 | 5 | 43 | 19 |
| 19 | 37 | 1,369 | 7, 13 | 67 | 63 |
| 23 | 47 | 2,093 | 3 | 43 | 26 |
| 23 | 67 | 3,015 | 5, 13 | 61 | 16 |
| 29 | 31 | 1,741 | 11, 5 | 73 | 37 |
| 29 | 43 | 2,437 | 5, 7 | 73 | 32 |
| 29 | 59 | 3,335 | 5, 3 | 37 | 22 |
| 31 | 61 | 3,721 | 11, 5 | 43 | 30 |
| 37 | 73 | 5,329 | 7 | 67 | 32 |
| 37 | 109 | 7,957 | 3 | 97 | 49 |
| 41 | 43 | 3,445 | 5, 7 | 61 | 31 |
| 41 | 61 | 4,921 | 17, 5 | 73 | 2 |
| 41 | 83 | 6,683 | 5, 3, 11 | 37 | 15 |
| 41 | 163 | 13,165 | 5, 3, 7 | 61 | 31 |
| 43 | 127 | 10,795 | 11, 5 | 61 | 17 |
| 47 | 139 | 12,927 | 5, 3 | 43 | 19 |
| 53 | 79 | 8,269 | 7 | 73 | 50 |
| 53 | 107 | 11,183 | 11 | 61 | 31 |
| 53 | 157 | 16,485 | 7, 5 | 43 | 15 |
| 53 | 211 | 22,105 | 5, 11, 13, 3 | 73 | 38 |
| 59 | 61 | 7,081 | 7, 5 | 67 | 36 |
| 61 | 181 | 21,901 | 7, 3 | 79 | 16 |
| 67 | 199 | 26,467 | L2 | 79 | 26 |
| 71 | 73 | 10,225 | L2 | 67 | 23 |
| 71 | 211 | 29,751 | L2 | 79 | 49 |
| 71 | 283 | 39,835 | L2 | 67 | 17 |
| 73 | 109 | 15,769 | L2 | 67 | 4 |
| 79 | 157 | 24,649 | L2 | 73 | 62 |
| 83 | 167 | 27,473 | L2 | 67 | 28 |
| 83 | 331 | 54,535 | L2 | 73 | 32 |
| 89 | 179 | 31,595 | L2 | 43 | 12 |
| 97 | 193 | 37,249 | L2 | 79 | 31 |
| 101 | 103 | 20,605 | L2 | 61 | 31 |
| 101 | 151 | 30,301 | L2 | 43 | 19 |
| 103 | 307 | 62,935 | L2 | 61 | 17 |
| 107 | 109 | 23,113 | L2 | 79 | 11 |
| 109 | 163 | 35,317 | L2 | 103 | 18 |
| 113 | 227 | 50,963 | L2 | 37 | 15 |
| 113 | 337 | 75,825 | L2 | 61 | 16 |
| 127 | 379 | 95,887 | L2 | 79 | 40 |

### Exact inputs and replay

The complete modular factor coefficients, multiplicities and reciprocal-gcd witnesses are retained in the [verification directory](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/necklace_completion_20261214). The seed certificate documentation in `certificates/seeds/README.md` records the exact degree-intersection method. The 64 modular degree patterns in `certificates/seeds/degree-patterns.md` provide a compact human-readable view; the compressed JSON inputs contain every coefficient needed for replay.

From the repository root:

```sh
python -m pip install -r scripts/necklace_completion_20261214/requirements.txt
python -B scripts/necklace_completion_20261214/verify_all.py --workers 2
python -B scripts/necklace_completion_20261214/render_sources.py --check
```

The first verification command replays all proof certificates. The final command checks the complete web proof against its mathematical source; it requires Pandoc 3.1.11.1, installed by the existing repository helper `scripts/galois_completions_20261213/install-pandoc.sh`. No claim of an independent implementation of the finite-field arithmetic library or of formal proof-assistant certification is made.

## Independent arithmetic formula and squarefreeness check {#necklace-2pq-independent-checks}

### An explicit finite arithmetic rule

Write the eight terms of (M1) as \(\sum_{i=1}^8\epsilon_iX^{e_i}\), where

\[
\begin{array}{c|rrrrrrrr}
e_i&1&2&q&2q&p&2p&pq&2pq\\
\epsilon_i&-1&1&1&-1&1&-1&-1&1.
\end{array}
\]

For a positive integer \(m\), put

\[
 c_m(t)=\sum_{d\mid\gcd(m,t)}d\,\mu(m/d),\qquad
 T_m=8\varphi(m)+2\sum_{i<j}\epsilon_i\epsilon_j c_m(e_i-e_j).
\tag{A5}
\]

Define the finite candidate set and its selected subset by

\[
 \mathcal D_{p,q}=
 \bigcup_{i<j}\{m\ge1:m\mid210|e_i-e_j|\},
 \qquad
 \mathcal C_{p,q}=\{m\in\mathcal D_{p,q}:T_m=0\}.
\tag{A6}
\]

Then the complete cyclotomic part is

\[
 C_{2pq}(X)=\prod_{m\in\mathcal C_{p,q}}\Phi_m(X).
\tag{A7}
\]

**Proof that the candidate list is exhaustive.** Mann's theorem says that in a minimal vanishing rational linear relation among \(k\) roots of unity, the order of the quotient of any two roots divides the product of primes at most \(k\). If \(P_{2pq}(\zeta_m)=0\), take a minimal nonempty vanishing subrelation among its eight terms. It has at least two terms. For two distinct exponents in it, the order

\[
 \frac{m}{\gcd(m,e_i-e_j)}
\]

divides \(2\cdot3\cdot5\cdot7=210\). Consequently \(m\mid210(e_i-e_j)\), proving \(m\in\mathcal D_{p,q}\). We use the statement of Mann's theorem recorded in the introduction of Evertse's paper on short sums of roots of unity; no assertion about a theorem number in the unread original text is needed.

**Proof that the selection rule is exact.** If \(\zeta_m\) is a primitive \(m\)-th root of unity, elementary inclusion and exclusion gives

\[
 \sum_{u\in(\mathbb Z/m\mathbb Z)^\times}\zeta_m^{ut}=c_m(t).
\]

Expanding the square therefore gives the exact nonnegative integer identity

\[
 T_m=\sum_{u\in(\mathbb Z/m\mathbb Z)^\times}
       \left|P_{2pq}(\zeta_m^u)\right|^2.
\tag{A8}
\]

It vanishes precisely when every summand vanishes, equivalently when \(\Phi_m\mid P_{2pq}\). This proves (A7) once squarefreeness is established. The checker `cyclotomic.py` implements (A5)–(A6) using only exact integers; it performs no polynomial factorization.

### Squarefreeness and parity

Except at \((p,q)=(7,5)\), we have

\[
 2pq>pq+3p+3q+3,
 \qquad\text{equivalently}\qquad (p-3)(q-3)>12.
\tag{A9}
\]

On \(|X|=1\), the leading term \(2pqX^{2pq-1}\) of \(P'_{2pq}\) therefore strictly dominates the sum of the absolute values of all its other terms. Rouché's theorem places every root of \(P'_{2pq}\) strictly inside the unit disk. Every nonzero root of \(P_{2pq}\) is an algebraic unit, since \(P_{2pq}/X\) is monic integral with constant coefficient \(-1\). If such a root were multiple, every conjugate would also be a root of \(P'_{2pq}\), and the absolute value of its norm would be strictly less than one. This contradicts that it is a unit. The zero root is simple because \(P'_{2pq}(0)=-1\).

At the single exceptional pair, exact Euclidean division over \(\mathbb F_{11}\) gives

\[
 \gcd\bigl(P_{70}\bmod11,P'_{70}\bmod11\bigr)=1.
\]

The degree of \(P_{70}\) is preserved modulo \(11\), so this proves squarefreeness over \(\mathbb Q\). The computation is replayed in `verify_boundaries.py`.

Both \(1\) and \(-1\) are roots, with

\[
 P'_{2pq}(1)=(p-1)(q-1),\qquad
 P'_{2pq}(-1)=-3(p-1)(q-1).
\tag{A10}
\]

Thus \(\Phi_1\) and \(\Phi_2\) occur once. Every other cyclotomic polynomial has even degree and constant coefficient \(1\). It follows that \(C_{2pq}\) has even degree and constant coefficient \(-1\), whereas \(R_{2pq}\) has odd degree and constant coefficient \(1\). Its nonconstancy will also follow from the factor-reversal argument above.

Finally, a root of unity of order \(d\) becomes a root of order \(d/\gcd(d,s)\) upon raising to the \(s\)-th power. This proves

\[
 \Phi_m(X^s)=\prod_{\substack{d\mid ms\\d/\gcd(d,s)=m}}\Phi_d(X).
\tag{A11}
\]

No factor in this product is repeated in characteristic zero, and the order \(m\) is uniquely determined by \(d\). Consequently different outer factors in (M6) do not overlap.
