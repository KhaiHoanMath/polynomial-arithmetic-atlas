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
