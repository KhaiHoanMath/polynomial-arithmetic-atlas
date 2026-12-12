# Dilcher–Stolarsky Stern polynomials with at most five terms: every input power

The theorem gives every irreducible factor and the exact arithmetic Galois group over \(\mathbb Q\) for every positive index having at most five terms, followed by any positive power substitution. The recurrence used here is the Dilcher–Stolarsky \((0,1)\)-recurrence.

<span id="stern-at-most-five-terms-groups-theorem"></span>

## 1. Statement

Use the Dilcher–Stolarsky recurrence

\[
a(0;X)=0,\quad a(1;X)=1,\quad
a(2m;X)=a(m;X^2),\quad
a(2m+1;X)=X a(m;X^2)+a(m+1;X^2).
\]

The positive indices with at most five terms are exactly

\[
n=2^h b,\qquad h\ge0,\qquad
b\in\{1,3,5,7,9,11,13,15,17,31\}.
\]

Let \(u\ge1\) and put \(d=2^h u\). Then \(a(n;X^u)=a(b;X^d)\), and the following table gives its complete factorization over \(\mathbb Q\).

| Seed \(b\) | Polynomial \(a(b;X^d)\) | Noncyclotomic degree \(r\) |
|---|---|---:|
| 1 | \(1\) | — |
| 3 | \(X^d+1\) | — |
| 5 | \(\Phi_3(X^d)\) | — |
| 7 | \(f_7(X^d),\ f_7=X^3+X+1\) | 3 |
| 9 | \(f_9(X^d),\ f_9=X^4+X^2+X+1\) | 4 |
| 11 | \(f_{11}(X^d),\ f_{11}=X^5+X^4+X^3+X+1\) | 5 |
| 13 | \(f_{13}(X^d),\ f_{13}=X^6+X^5+X^2+X+1\) | 6 |
| 15 | \(f_{15}(X^d),\ f_{15}=X^7+X^3+X+1\) | 7 |
| 17 | \(\Phi_5(X^d)f_{17}(X^d),\ f_{17}=X^4-X^3+1\) | 4 |
| 31 | \(f_{31}(X^d),\ f_{31}=X^{15}+X^7+X^3+X+1\) | 15 |

The seed discriminants are

\[
\begin{aligned}
D_7&=-31,&D_9&=257,&D_{11}&=3889,\\
D_{13}&=-36235=-5\cdot7247,\\
D_{15}&=-2237303=-1291\cdot1733,&D_{17}&=229,\\
D_{31}&=-16030344159744351023\\
&=-29\cdot1334239\cdot414296455333.
\end{aligned}
\]

Every \(f_b(X^d)\) in this table is irreducible for every \(d\ge1\). For a prime \(\ell\), writing \(d=\ell^a s\) with \(\gcd(s,\ell)=1\) gives

\[
\Phi_\ell(X^d)=\prod_{e\mid s}\Phi_{\ell^{a+1}e}(X),
\qquad
X^d+1=\prod_{q\mid 2d,\ q\nmid d}\Phi_q(X).
\]

Thus this is a factorization into irreducible factors, including all cyclotomic factors. There are no repetitions.

For the three entirely cyclotomic cases, the splitting fields and groups are

\[
\begin{array}{c|c|c}
b&\text{splitting field}&\text{Galois group}\\\hline
1&\mathbb Q&1\\
3&\mathbb Q(\zeta_{2d})&(\mathbb Z/2d\mathbb Z)^\times\\
5&\mathbb Q(\zeta_{3d})&(\mathbb Z/3d\mathbb Z)^\times.
\end{array}
\]

Here and below \((\mathbb Z/1\mathbb Z)^\times\) denotes the trivial group.

For each of the seven remaining seeds, put

\[
M=\begin{cases}
2d,&r\text{ odd},\\
d,&b=9,13,\\
5d,&b=17,
\end{cases}
\qquad
C=\mathbb Q(\zeta_M),\qquad
F_b=\mathbb Q(\sqrt{D_b}).
\]

All the displayed \(D_b\) are squarefree and congruent to 1 modulo 4; hence \(D_b\) is the fundamental discriminant of \(F_b\). Define

\[
c_b(M)=\begin{cases}2,&|D_b|\mid M,\\1,&|D_b|\nmid M.\end{cases}
\]

When \(|D_b|\mid M\), write \(\chi_b(h)=(D_b/h)\) for the quadratic Dirichlet character associated with \(F_b\). The following description is the exact group of the **whole** polynomial \(a(b;X^d)\): it is the subgroup of

\[
(\mathbb Z/d\mathbb Z)^r\rtimes
\left(S_r\times(\mathbb Z/M\mathbb Z)^\times\right)
\]

consisting of the triples \((e,\sigma,h)\) satisfying

\[
\boxed{\quad
\operatorname{sgn}\sigma=\chi_b(h)
\quad\text{if }|D_b|\mid M,
\quad}
\tag{1}
\]

and

\[
\boxed{\quad
\sum_{i=1}^r e_i\equiv
\begin{cases}
0\pmod d,&r\text{ even},\\[2pt]
(h-1)/2\pmod d,&r\text{ odd}.
\end{cases}
\quad}
\tag{2}
\]

In the odd-degree case \(h\) is a unit modulo \(2d\), so it is odd and \((h-1)/2\) is well-defined modulo \(d\). Condition (1) is omitted when the discriminant conductor does not divide \(M\). The action on the translation module is the scalar \(h\) followed by the coordinate permutation \(\sigma\).

Consequently the exact order is

\[
\boxed{\quad
|G_{b,d}|=\frac{r!\,\varphi(M)\,d^{\,r-1}}{c_b(M)}.
\quad}
\tag{3}
\]

This includes \(d=1\). No assertion that the constrained group splits as a semidirect product is needed.

To specify the permutation representation, label the roots of \(f_b\) by \(\alpha_i\), choose \(\beta_i^d=\alpha_i\), and label the roots of \(f_b(X^d)\) by \((i,j)\leftrightarrow\beta_i\zeta_d^j\). Then

\[
(i,j)\longmapsto(\sigma(i),h j+e_{\sigma(i)}).
\tag{4}
\]

At seed 17 the remaining roots are \(\zeta_{5d}^{t}\) with \(5\nmid t\), and their action is \(t\mapsto ht\pmod{5d}\). This specifies the simultaneous action on every factor.

## 2. Complete irreducibility and its elementary proof

The positive five-term theorem of Filaseta–Solan, *An extension of a theorem of Ljunggren*, Math. Scand. **84** (1999), 5–10, Theorem 1, removes all reciprocal irreducible factors. The proof below establishes the needed at-most-five-term specialization directly, including repeated distances in the support.

**Positive few-term lemma.** If a monic integer polynomial \(P\) has constant coefficient 1 and at most five nonzero coefficients, all 1, then in every factorization \(P=AB\) into monic integer polynomials, at least one of \(A,B\) is reciprocal.

Every such factor has constant coefficient 1: a constant coefficient \(-1\) would give a positive real root, whereas \(P(x)>0\) for \(x>0\). Put \(Q=A^*B\), where star denotes reciprocal. Then \(QQ^*=PP^*\) and \(Q(1)=P(1)=k\), the number of terms. Comparing middle coefficients yields \(\sum q_j^2=k=\sum q_j\). Hence \(\sum q_j(q_j-1)=0\), and all the integers \(q_j\) are 0 or 1. The supports of \(P,Q\) have the same multiset of pairwise distances.

For at most five points this distance multiset determines the support up to reflection. Here is a direct check that also handles repeated distances. For four points write \(0<a<b<N\), reflecting to arrange \(a+b\le N\). The two largest distances determine \(N,a\), and the sum of distances is \(3N+b-a\), determining \(b\). For five points write \(0<a<b<c<N\), reflecting to arrange \(a+c\le N\). The two largest distances determine \(N,a\); the sum of all distances, \(4N+2(c-a)\), determines \(c\). Remove the six anchor distances among \(0,a,c,N\). The remaining multiset is \(\{b,b-a,c-b,N-b\}\). If another \(b'\ne b\) gives it, equality of the second and third moments gives

\[
b+b'=(a+c+N)/2,\qquad
(c+N-a)(b+b')=c^2+N^2-a^2.
\]

These imply \((N-c)^2=a^2\), so \(a+c=N\) and \(b+b'=N\): precisely reflection. The cases of at most three points are immediate. Therefore \(Q=P\) or \(P^*\), proving respectively \(A=A^*\) or \(B=B^*\).

For the six positive noncyclotomic seeds other than 17, the reciprocal gcd is 1; this is checked exactly in the accompanying verifier. A Bezout identity for \(f,f^*\) remains a Bezout identity after \(X\mapsto X^d\). Thus \(f(X^d)\) has no reciprocal factor, and the lemma proves irreducibility. At seed 17 apply the lemma to the positive five-term polynomial \(a(17;X^d)=\Phi_5(X^d)f_{17}(X^d)\). The reciprocal gcd of \(f_{17}\) is again 1. If \(f_{17}(X^d)=AB\) were a nontrivial factorization, neither \(A\) nor \(B\) would be reciprocal, and neither would \(\Phi_5(X^d)B\); this contradicts the lemma applied to \(A\cdot\Phi_5(X^d)B\). This proves the all-power irreducibility input used below without any conjecture.

For completeness, here is the entire index classification. The recurrence has disjoint odd and even supports in its odd-index branch, so all coefficients are 0 or 1 by induction. Put \(s(m)=a(m;1)\), the number of terms. If the adjacent pair at \(m\) is \((v,w)\), the pairs at \(2m\) and \(2m+1\) are respectively \((v,v+w)\) and \((v+w,w)\). Every positive coprime pair has a unique inverse step obtained by subtracting the smaller coordinate from the larger, terminating at \((1,1)\), which occurs at \(m=1\). Therefore every positive coprime pair occurs once. At an odd index \(2m+1\), the number of terms is \(s(m)+s(m+1)\). The complete list with sum at most five is

| Adjacent pair | Index \(m\) of the pair | Odd index \(2m+1\) |
|---|---:|---:|
| \((1,1)\) | 1 | 3 |
| \((1,2)\), \((2,1)\) | 2, 3 | 5, 7 |
| \((1,3)\), \((3,1)\) | 4, 7 | 9, 15 |
| \((1,4)\), \((3,2)\), \((2,3)\), \((4,1)\) | 8, 5, 6, 15 | 17, 11, 13, 31 |

The remaining one-term odd index is 1, from the initial pair \((0,1)\). Stripping powers of two preserves the number of terms, so this proves the claimed list of all positive indices. The seed polynomials themselves are recomputed from the recurrence by the verifier.

## 3. Exact finite seed certificates

Let \(L_b\) be the splitting field of \(f_b\). The following finite factorizations prove

\[
\operatorname{Gal}(L_b/\mathbb Q)=S_r.
\tag{5}
\]

The first prime in each row gives an irreducible reduction and hence transitivity. The other cycle types are the degrees of distinct irreducible factors at the stated good prime.

| \(b\) | Prime giving irreducible reduction | Additional cycle certificates |
|---:|---:|---|
| 7 | 5 | degree 3 and nonsquare discriminant \(-31\) |
| 9 | 3 | at 11: \((1,3)\); at 19: \((1,1,2)\) |
| 11 | 3 | at 29: \((2,3)\) |
| 13 | 3 | at 7: \((1,5)\); at 29: \((1,2,3)\) |
| 15 | 3 | at 5: \((2,5)\) |
| 17 | 7 | at 3: \((1,3)\); at 23: \((1,1,2)\) |
| 31 | 137 | at 71: \((2,13)\) |

A transitive group containing an \((r-1)\)-cycle is doubly transitive. A transitive degree-\(r\) group containing a prime cycle of length \(p>r/2\) is primitive: in a nontrivial system of blocks, both the block size and the number of blocks are smaller than \(p\), so that cycle would act trivially both on blocks and within blocks. In all applicable rows, taking a power of the second displayed permutation gives such a prime cycle; another power gives a transposition. A primitive permutation group containing a transposition is symmetric: the graph of its conjugate transpositions has block components, hence is connected, and edge transpositions generate \(S_r\). This proves (5) using only the displayed exact certificates.

All discriminants in the statement are computed by an integer Sylvester determinant, and their displayed factorizations are verified. In particular, the maximal abelian subfield of \(L_b\) is exactly \(F_b\), and

\[
\zeta_p\notin L_b\quad\text{for every odd prime }p,
\qquad i\notin L_b.
\tag{6}
\]

Indeed \(S_r^{\mathrm{ab}}=C_2\) for every \(r\ge3\), and none of the seven fields \(F_b\) equals \(\mathbb Q(i)\) or \(\mathbb Q(\sqrt{-3})\).

The certificate file `scripts/family_groups/sparse/stern_seed_certificates.json` records every finite-field factor explicitly, with coefficients in increasing order, and proves every factor irreducible by the following elementary criterion: a monic degree-\(m\) factor \(g\in\mathbb F_q[X]\) is irreducible if

\[
X^{q^m}\equiv X\pmod g,
\quad
\gcd\bigl(g,X^{q^{m/\ell}}-X\bigr)=1
\quad\text{for every prime }\ell\mid m.
\]

For each gcd the certificate includes a Bezout identity equal to 1. The pure-Python `scripts/family_groups/sparse/verify_stern_certificates.py` checks all products, powers, Bezout identities, discriminants, and Galois cycle arguments using only integer and finite-field arithmetic. Its successful replay checks 7 seeds, 25 finite-field factorizations, 57 irreducible factors, and all 13 Kummer witnesses below. Thus no Galois-group software oracle is part of the proof.

## 4. A Frobenius certificate for Kummer kernels

Fix a seed \(f\), roots \(\alpha_1,\ldots,\alpha_r\), and a prime \(p\). Choose a good rational prime \(q\equiv1\pmod p\), and factor

\[
f\bmod q=\prod_j g_j,\qquad \ell_j=\deg g_j,
\qquad \rho=\operatorname{lcm}_j\ell_j.
\]

Choose a primitive \(p\)-th root \(z\in\mathbb F_q\), and define \(a_j\in\mathbb F_p\) by

\[
\bigl((-1)^{\ell_j}g_j(0)\bigr)^{(q-1)/p}=z^{a_j}.
\]

If \(\gamma\) is a Frobenius element at this prime in the splitting field of \(f(X^p)\), then \(\gamma^\rho\) fixes \(L(\zeta_p)\) and has Kummer coordinate

\[
a_j\rho/\ell_j\pmod p
\tag{7}
\]

on each of the \(\ell_j\) roots belonging to \(g_j\). To see this, over that cycle the \(\ell_j\)-th power of Frobenius multiplies a chosen \(p\)-th root of \(\alpha\) by

\[
\alpha^{(q^{\ell_j}-1)/p}
=\operatorname{Norm}_{\mathbb F_{q^{\ell_j}}/\mathbb F_q}(\alpha)^{(q-1)/p}
=z^{a_j}.
\]

Raising to \(\rho/\ell_j\) gives (7). All the primes used below are distinct from \(p\), do not divide the discriminant, and do not divide the nonzero constant coefficient, so these Frobenius computations are unramified.

An \(S_r\)-stable vector subspace of \(\mathbb F_p^r\) containing a nonconstant vector contains

\[
\operatorname{Aug}_p=\{(v_i):\sum_i v_i=0\}.
\tag{8}
\]

Indeed subtract the vector from a transposition conjugate to obtain a nonzero multiple of \(e_i-e_j\), then permute coordinates. For odd \(p\), Galois conjugation on a Kummer kernel has a possible cyclotomic scalar as well as a permutation; this causes no problem for (8), because the kernel is a vector space and scalar multiplication by any nonzero field element preserves it. We do not use a scalar-free conjugation assertion for odd primes.

## 5. The full square kernel and its persistence through every cyclotomic extension

The following instances of (7) give nonconstant square-kernel vectors. In this and the next witness table, \(a^{[k]}\) means \(k\) consecutive coordinates equal to \(a\). Every coordinate refers to one root; the notation does not abbreviate a permutation cycle. The certificate JSON records all coordinates individually.

| \(b\) | \(q\) | \(\rho\) | Kernel vector over \(\mathbb F_2\) |
|---:|---:|---:|---|
| 7 | 3 | 2 | \((0,1,1)\) |
| 9 | 19 | 2 | \((0,0,1,1)\) |
| 11 | 5 | 3 | \((1,0,1,1,1)\) |
| 13 | 29 | 6 | \((0,1,1,0,0,0)\) |
| 15 | 5 | 10 | \((1,1,0,0,0,0,0)\) |
| 17 | 23 | 2 | \((0,0,1,1)\) |
| 31 | 3 | 24 | \((0^{[7]},1^{[8]})\) |

Write \(T=\operatorname{Spl}(f(X^2))\) and \(N=\operatorname{Gal}(T/L)\). Formula (8) gives \(N\supseteq\operatorname{Aug}_2\). Since \(\prod_i\alpha_i=(-1)^r\), for even \(r\) we may choose square roots with product 1, and \(N\subseteq\operatorname{Aug}_2\). Thus

\[
N=\operatorname{Aug}_2\quad(r\text{ even}).
\]

For odd \(r\), the product of the square roots is \(\pm i\), so \(i\in T\setminus L\) by (6). Consequently the sum character of \(N\) is nonzero, and

\[
N=\mathbb F_2^r\quad(r\text{ odd}).
\]

Now let \(C\) be any cyclotomic field and \(E=LC\). In the embedding

\[
\operatorname{Gal}(E/\mathbb Q)
\subseteq S_r\times\operatorname{Gal}(C/\mathbb Q),
\]

the subgroup \(\operatorname{Gal}(E/L)\) is central. Therefore the quotient \(\operatorname{Gal}((T\cap E)/L)\) of \(N\) has trivial \(S_r\)-conjugation action.

The coinvariants of \(\operatorname{Aug}_2\) are zero for \(r\ge3\): the relation obtained by comparing \(e_i+e_j\) and its conjugate under \((j\ k)\) kills \(e_j+e_k\), and these generate augmentation. The coinvariants of the full permutation module \(\mathbb F_2^r\) are its sum quotient \(C_2\). It follows that

\[
T\cap E=L\quad(r\text{ even}),\qquad
T\cap E\subseteq L(i)\quad(r\text{ odd}).
\tag{9}
\]

When \(2\mid d\), the field \(C\) used in the theorem contains \(i\) in the odd-degree case, since \(4\mid2d\). Thus equality holds with \(L(i)\) in that case. Assuming \(2\mid d\), in both parities (9) and elementary square-root Kummer duality show that the square-relation space over \(E\) is precisely

\[
\left\{(a_i)\in\mathbb F_2^r:
\prod_i\alpha_i^{a_i}\in E^{\times2}\right\}
=\mathbb F_2(1,\ldots,1).
\tag{10}
\]

This step works even if \(L\cap C\) is the real or imaginary discriminant field; no assumption that this intersection is trivial is used. For odd \(d\), square relations are not needed; in particular, when \(r\) and \(d\) are both odd the square-relation space may be zero because \(i\) need not lie in \(C\).

## 6. Odd-prime relations

We first record the elementary abelian-radical fact used to control arbitrary cyclotomic enlargement.

**Lemma.** Let \(p\) be an odd prime, \(K\) a characteristic-zero field with \(\zeta_p\notin K\), and \(B/K\) a finite abelian extension. If \(v\in K^\times\setminus K^{\times p}\), then \(v\notin B^{\times p}\).

To prove the necessary binomial irreducibility directly, a monic proper factor of \(X^p-v\), of degree \(1\le m<p\) and constant coefficient \(c\in K\), would give \(w=(-1)^mc\) with \(w^p=v^m\). Integers \(a,b\) with \(am+bp=1\) then give \(v=(w^a v^b)^p\), a contradiction. Thus \(X^p-v\) is irreducible. If a root lay in \(B\), the degree-\(p\) extension it generates would be normal because \(B/K\) is abelian. It would contain all the roots and hence \(\zeta_p\). But \([K(\zeta_p):K]\) divides both \(p\) and \(p-1\), so equals 1, again a contradiction.

For any odd prime \(p\), no individual root \(\alpha_i\) is a \(p\)-th power in \(L\). Otherwise a \(p\)-th root would lie in the normal extension \(L/\mathbb Q(\alpha_i)\). Strong irreducibility of \(f(X^p)\), proved in Section 2, gives

\[
[\mathbb Q(\alpha_i^{1/p}):\mathbb Q(\alpha_i)]=p;
\]

normality would then force \(\zeta_p\in L\), contrary to (6). The abelian-radical lemma, applied to \(E/L\), shows that no individual root is a \(p\)-th power in \(E\), either.

Suppose first that \(p\nmid r\). The relation space

\[
R_p(E)=\{a\in\mathbb F_p^r:\prod_i\alpha_i^{a_i}\in E^{\times p}\}
\]

is \(S_r\)-stable and contains the diagonal vector, because \(\prod_i\alpha_i=(-1)^r\) is a \(p\)-th power already in \(\mathbb Q\). A nonconstant relation would force it to contain \(\operatorname{Aug}_p\). Since \(p\nmid r\), augmentation together with the diagonal is all of \(\mathbb F_p^r\), contradicting the preceding exclusion of individual powers. Hence

\[
R_p(E)=\mathbb F_p(1,\ldots,1)\qquad(p\nmid r).
\tag{11}
\]

Only six seed–prime pairs have odd \(p\mid r\). They are settled by the following exact nonconstant vectors from (7).

| \(b\) | \(p\) | \(q\) | \(z\) | \(\rho\) | Kernel vector over \(\mathbb F_p\) |
|---:|---:|---:|---:|---:|----------------|
| 7 | 3 | 67 | 37 | 1 | \((2,0,1)\) |
| 11 | 5 | 31 | 16 | 2 | \((3,4,4,2,2)\) |
| 13 | 3 | 31 | 25 | 2 | \((2,1,2,2,1,1)\) |
| 15 | 7 | 71 | 45 | 5 | \((3,1,2^{[5]})\) |
| 31 | 3 | 7 | 2 | 60 | \((0^{[3]},2^{[3]},0^{[9]})\) |
| 31 | 5 | 31 | 16 | 45 | \((0,1^{[5]},0^{[9]})\) |

Here the kernel over \(L(\zeta_p)\) is contained in augmentation: choose \(p\)-th roots with product \((-1)^r\), which is possible because \(p\) is odd. Each displayed nonconstant vector forces the kernel to contain augmentation. Therefore that kernel equals augmentation, and Kummer duality gives

\[
R_p(L(\zeta_p))=\mathbb F_p(1,\ldots,1).
\]

Every nondiagonal product of roots is thus not a \(p\)-th power in \(L\). Apply the abelian-radical lemma to each such product and \(E/L\). It remains nonpower in \(E\), proving (11) also for the six exceptional pairs. This argument is insensitive to the cyclotomic character on the Kummer kernel.

Combining (10)–(11), for every prime \(p\mid d\) the only \(p\)-power relations over \(E\) are diagonal.

## 7. Saturation to every prime power and every positive exponent

If \(\mu_{p^k}\subset E\), \(v\notin E^{\times p}\), and \(v^a\in E^{\times p^k}\), then \(p^k\mid a\). Indeed, if \(a=p^t b\) with \(t<k\) and \(p\nmid b\), taking out a \(p^t\)-th root leaves

\[
v^b=\xi w^{p^{k-t}},\qquad \xi\in\mu_{p^t}.
\]

Since \(\mu_{p^k}\subset E\), \(\xi\) itself has a \(p^{k-t}\)-th root in \(E\). Hence \(v^b\in E^{\times p}\), and Bezout with \(b,p\) forces \(v\in E^{\times p}\), a contradiction.

For distinct \(i,j\), the vector representing \(\alpha_i/\alpha_j\) is nondiagonal in \(\mathbb F_p^r\), because \(r\ge3\). Thus this ratio is not a \(p\)-th power in \(E\). Suppose

\[
\prod_i\alpha_i^{a_i}\in E^{\times p^k}.
\]

Every transposition of the roots extends to an automorphism of \(E/\mathbb Q\). Divide this relation by its image under \((i\ j)\). We obtain

\[
(\alpha_i/\alpha_j)^{a_i-a_j}\in E^{\times p^k}.
\]

The preceding paragraph implies \(a_i\equiv a_j\pmod{p^k}\). Consequently every relation modulo \(p^k\) is diagonal. Apply this to each prime power dividing \(d\). By the Chinese remainder theorem, every relation modulo \(d\) is diagonal. Conversely every diagonal vector is a relation: the product of all the roots is 1 in even degree, and in odd degree it is \(-1=\zeta_{2d}^{d}\) with \(\zeta_{2d}\in E\). We have proved the exact relation module

\[
\boxed{\quad
R_d(E)=\{(a,\ldots,a):a\in\mathbb Z/d\mathbb Z\}.
\quad}
\tag{12}
\]

Ordinary Kummer duality therefore gives

\[
\operatorname{Gal}\bigl(E(\beta_1,\ldots,\beta_r)/E\bigr)
=\operatorname{Aug}_d
=\{e\in(\mathbb Z/d\mathbb Z)^r:\sum e_i=0\},
\tag{13}
\]

of order \(d^{r-1}\). This is the step that proves the result simultaneously for every positive exponent, including arbitrarily large powers of every prime.

## 8. Cyclotomic intersections, the exact arithmetic group, and completeness

The splitting field of \(f(X^d)\) contains \(\mu_d\), by taking ratios of roots above a fixed nonzero \(\alpha_i\). When \(r\) is odd, the product of chosen \(d\)-th roots has \(d\)-th power \(-1\); together with \(\mu_d\), it generates \(\mu_{2d}\). Hence \(C=\mathbb Q(\zeta_{2d})\) is genuinely contained in that splitting field. At seed 17 the companion \(\Phi_5(X^d)\) has splitting field exactly \(\mathbb Q(\zeta_{5d})\): it contains the primitive root \(\zeta_{5d}\), and all its roots lie in that field. Thus the \(C\) used in Section 1 is exactly the natural cyclotomic field contained in the whole splitting field in every case.

Since \(L\cap C\) is abelian over \(\mathbb Q\), (5) implies that it is \(\mathbb Q\) or \(F_b\). The standard conductor criterion for quadratic cyclotomic subfields gives

\[
L\cap C=F_b\iff |D_b|\mid M.
\]

Therefore

\[
[E:\mathbb Q]=r!\varphi(M)/c_b(M),
\]

and its automorphisms are exactly the pairs \((\sigma,h)\) satisfying (1). Together with (13), this already proves the group order (3).

For even \(r\), choose the \(\beta_i\) so that \(\prod\beta_i=1\); for odd \(r\), choose them so that \(\prod\beta_i=\zeta_{2d}\). Applying an automorphism of the form (4) to this identity gives exactly (2). Conversely, the set of all triples satisfying (1)–(2) has size \(r!\varphi(M)d^{r-1}/c_b(M)\): for each allowed \((\sigma,h)\), the sum condition admits \(d^{r-1}\) translation vectors. The actual Galois group embeds into this set and has the same order, so equality follows. This proves the complete arithmetic group and its full permutation representation, including all intersections with the cyclotomic companion at seed 17.

All boundary cases are included: the unit seed, the two purely cyclotomic seeds, \(d=1\), odd or even \(d\), primes dividing the seed degree, arbitrarily high prime powers, and the discriminant-conductor coincidences. There is no remaining unspecified subgroup or exceptional parameter in this row.

## 9. Exact certificates and sources

- `scripts/family_groups/sparse/stern_seed_certificates.json`: all exact seed, factorization, Bezout, and Kummer data.
- `scripts/family_groups/sparse/verify_stern_certificates.py`: replay using only Python integers and finite-field arithmetic; no CAS dependency.
- `scripts/family_groups/sparse/build_stern_certificates.py`: optional regeneration using Python-FLINT and SymPy. The proof does not trust this generator; the separate verifier rechecks its output.

Relevant primary references:

1. Karl Dilcher and Larry Ericksen, *Reducibility and irreducibility of Stern \((0,1)\)-polynomials*, Communications in Mathematics **22** (2014), 77–102, [DML record](https://dml.cz/manakin/handle/10338.dmlcz/143908). This supplies the original recurrence and historical setting.
2. Michael Filaseta and Ikhalfani Solan, *An extension of a theorem of Ljunggren*, Mathematica Scandinavica **84** (1999), 5–10, [DOI](https://doi.org/10.7146/math.scand.a-13928). Section 2 above proves the positive specialization directly.
3. H. W. Lenstra, Jr., *Galois Groups of Radical Extensions*, [Theorem 1.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf), for the standard finite Kummer pairing used in (10), (12), and (13).
4. J. S. Milne, *Algebraic Number Theory*, [course notes](https://www.jmilne.org/math/CourseNotes/ANTc.pdf), for Frobenius factorization and cyclotomic ramification; K. Conrad, [cyclotomic field handout](https://kconrad.math.uconn.edu/math5211s13/handouts/cyclotomic.pdf), for elementary cyclotomic structure.

The finite certificates establish the fixed seed groups and the required nonconstant Kummer vectors. Sections 5–8 prove persistence through every cyclotomic extension and saturation to every positive exponent. The reusable statement is the unit-norm theorem in [Arithmetic Kummer methods](arithmetic-kummer-methods.html#unit-norm-theorem).
