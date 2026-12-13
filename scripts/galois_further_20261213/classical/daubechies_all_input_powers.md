# Exact arithmetic groups for every input power of the completed Daubechies polynomials

**Status.** Complete proof supplied in this research continuation, 13 December 2026. The seed theorem is proved separately for the precise degree classes below. This note determines every positive input power, including binary towers, all arithmetic intersections, and the resulting possibly nonsplit group. Published prime estimates, Kummer theory and quadratic-character theory retain their attribution. No historical-priority claim is made.

## 1. Complete statement

Let \(n\ge3\) be odd and satisfy at least one of
\[
\omega(n)\le2,\qquad \operatorname{rad}(n)\le1200,
\qquad P^-(n)\ge12\omega(n)+1. \tag{1.1}
\]
Put
\[
F_n(X)=P_{n+1}(X)=\sum_{j=0}^n\binom{n+j}{j}X^j,
\quad C_n=\binom{2n}{n},\quad \nu_n=-1/C_n.
\]
Let \(d,M\ge1\) be arbitrary with \(d\mid M\). There is no restriction on the prime divisors of \(d\). We determine the splitting field \(N\) of \(F_n(X^d)\) together with \(\mu_M\); for the polynomial alone take \(M=d\).

The following integer recipe determines the answer:
\[
\delta_n=(-1)^{(n-1)/2}\frac{C_n}{n+1},\quad
v_n=-C_n,\quad \tau_n=(-1)^{(n+1)/2}(n+1). \tag{1.2}
\]
For a nonzero integer \(w=s t^2\), with signed squarefree \(s\) and integer \(t>0\), define
\[
D(w)=\begin{cases}
1,&s=1,\\
s,&s\ne1,\ s\equiv1\pmod4,\\
4s,&s\not\equiv1\pmod4.
\end{cases} \tag{1.3}
\]
The value 1 denotes the trivial quadratic character. Put \(D_0=D(\delta_n)\), \(D_1=D(v_n)\), and \(D_2=D(\tau_n)\). The first two radicands are nonsquares; \(D_2=1\) exactly when \(n+1\) is an even square. Write \(U_M=(\mathbb Z/M\mathbb Z)^\times\). If \(|D|\mid M\), let \(\chi_D:U_M\to\{\pm1\}\) be the Kronecker character \(h\mapsto(D/h)\), with \(\chi_1=1\).

Define
\[
c_0=\begin{cases}2,&|D_0|\mid M,\\1,&\text{otherwise},\end{cases}
\qquad H=\{(\sigma,h)\in S_n\times U_M:
\operatorname{sgn}\sigma=\chi_{D_0}(h)\text{ if }c_0=2\}. \tag{1.4}
\]
Set \(\eta=1\) if \(|D_1|\mid M\) or \(|D_2|\mid M\), and \(\eta=0\) otherwise. When \(\eta=1\), set
\[
\rho(\sigma,h)=\begin{cases}
\chi_{D_1}(h),&|D_1|\mid M,\\
\operatorname{sgn}\sigma\,\chi_{D_2}(h),&|D_1|\nmid M,\ |D_2|\mid M.
\end{cases} \tag{1.5}
\]
The two expressions agree whenever both apply. Put \(\kappa=2\) if \(d\) is even and \(\eta=1\), and \(\kappa=1\) otherwise.

**Theorem.** Every \(F_n(X^d)\) is irreducible over \(\mathbb Q\), and even over \(\mathbb Q(\zeta_M)\). The exact group is
\[
\boxed{\operatorname{Gal}(N/\mathbb Q)=
\{(e,\sigma,h)\in(\mathbb Z/d)^n\rtimes H:
(-1)^{\sum_i e_i}=\rho(\sigma,h)\text{ when }\kappa=2\}.} \tag{1.6}
\]
Here \(((\sigma,h)e)_i=h e_{\sigma^{-1}(i)}\pmod d\), and
\[
\boxed{[N:\mathbb Q]=d^n n!\varphi(M)/(c_0\kappa).} \tag{1.7}
\]
For seed roots \(\alpha_i\) and compatible radicals \(\beta_i^d=\alpha_i\), its faithful action is
\[
\beta_i\zeta_d^j\longmapsto
\beta_{\sigma(i)}\zeta_d^{hj+e_{\sigma(i)}},\qquad
\zeta_M\longmapsto\zeta_M^h. \tag{1.8}
\]
Every displayed element occurs. The formula describes a subgroup of a semidirect product; it does not assert that the extension of \(H\) by its smaller parity kernel splits. Ratios of roots in a block already give \(\mu_d\), so \(M=d\) gives the polynomial's splitting field. The case \(d=1\) is included; the degree-one seed is excluded.

**Examples.** At \(n=13\), \(\delta_{13}=742900=100\cdot7429\) and \(D_0=7429=17\cdot19\cdot23\), so \(d=M=7429\) realizes the nontrivial sign/cyclotomic intersection. At \(n=3\), \((D_0,D_1,D_2)=(-20,-20,1)\). For \(d=M=2\), the group has order 24 and condition \((-1)^{\sum e_i}=\operatorname{sgn}\sigma\). For \(d=M=4\), the extension over \(H\) does not split: an involution above a transposition \((\sigma,1)\) would have even total rotation, contrary to the condition.

## 2. Discriminant, norm, and roots of unity

Let \(L\) be the seed splitting field; its group is \(S_n\). Coefficient comparison gives
\[
(1-X)F_n'(X)-(n+1)F_n(X)=-(2n+1)C_nX^n.
\]
Also \(\prod\alpha_i=\nu_n\) and \(\prod(1-\alpha_i)=(2n+1)/(n+1)\). Multiplying the derivative identity at the roots yields
\[
\operatorname{Disc}(F_n)=(-1)^{n(n-1)/2}C_n^{n-2}(n+1)(2n+1)^{n-1}. \tag{2.1}
\]
For odd \(n\), its square class is \(\delta_n\), since \((n+1)C_n\) differs from the Catalan number \(C_n/(n+1)\) by a square.

Any Bertrand prime \(n<q<2n\) cannot divide the even integer \(n+1\). Factorial valuations give
\[
v_q(C_n)=v_q(\delta_n)=1,\qquad v_q(\nu_n)=-1. \tag{2.2}
\]
Thus the unique quadratic subfield is \(K_0=\mathbb Q(\sqrt{\delta_n})\), and it is not \(\mathbb Q(\sqrt{-3})\), since \(q>n\ge3\) has odd valuation in \(\delta_n/(-3)\).

The field \(L\) contains no primitive odd-prime root of unity. The prime three is excluded by the preceding quadratic calculation. For \(p\ge5\), the abelian field \(\mathbb Q(\zeta_p)\) would give an abelian quotient of \(S_n\) of degree \(p-1\ge4\), whereas its abelianization has order two.

For every odd prime \(p\), \(\nu_n\) is not a \(p\)-th power in \(L\). The reciprocal polynomial \(X^p+C_n\) is Eisenstein at the prime in (2.2), so \(X^p-\nu_n\) is irreducible over \(\mathbb Q\). If a root belonged to the normal field \(L\), all roots would, forcing \(\zeta_p\in L\), a contradiction.

## 3. A prime avoiding one residue class

**Lemma.** For every odd integer \(n\ge3\) and every odd prime \(p\), there is a prime \(q\) with
\[
n<q<2n,\qquad p\nmid q-n-1. \tag{3.1}
\]

We give an effective proof, with the entire finite range certified by exact integer arithmetic. Put \(L_0=\log n\) and first suppose \(n\ge2450\), so \(L_0>6\). Rosser–Schoenfeld, Corollary 3, equation (3.8), gives
\[
\pi(2n)-\pi(n)>\frac{3n}{5L_0}. \tag{3.2}
\]
For \(p\in\{3,5,7\}\), choose a nonzero residue \(a\pmod p\) distinct from \(n+1\pmod p\). Bennett–Martin–O'Bryant–Rechnitzer, Corollary 1.6, applies because \(n\ge50p^2\). With \(y=7n/4\), its lower bound at \(y\) and upper bound at \(n\) show \(\pi(y;p,a)>\pi(n;p,a)\): it suffices that
\[
\frac74L_0^2>(L_0+5/2)(L_0+1),
\]
which follows from \(L_0>6\), since the difference is \(3L_0^2/4-7L_0/2-5/2>0\). Here \(\log(7/4)<1\) was used only to weaken the denominator. Such a prime satisfies (3.1).

For \(11\le p\le\sqrt n\), if the forbidden residue \(n+1\pmod p\) is nonzero, the interval Brun–Titchmarsh inequality of Montgomery–Vaughan, Theorem 2, gives fewer than
\[
\frac{2n}{(p-1)\log(n/p)}\le\frac{4n}{(p-1)L_0}\le\frac{2n}{5L_0}
\]
primes in that residue in \((n,2n]\). This is less than (3.2). If the forbidden residue is zero, no prime in the interval lies in it, because \(p\le n\).

For \(p>\sqrt n\), the forbidden residue contains at most \(n/p+1<\sqrt n+1\) integers in the interval. For every \(n\ge841\),
\[
\sqrt n+1<\frac{n}{4\log n}. \tag{3.3}
\]
Indeed, with \(t=\sqrt n\ge29\), the function \((t+1)\log t/t^2\) is decreasing; at \(29\), it is less than \(105/841<1/8\), using \(\log29<7/2\). Thus (3.2) again leaves a suitable prime. Since \(2n\) is composite, the upper endpoint causes no exception.

For odd \(3\le n<2450\), the file `daubechies_all_power_prime_bridge.json` supplies a list of primes \(q\in(n,2n)\) whose positive integers \(q-n-1\) have greatest common divisor one. Consequently, every odd prime \(p\) is avoided by at least one list member. The accompanying standard-library verifier checks every prime by trial division, every interval, the greatest common divisor, and exact coverage of all 1,224 degrees. There are respectively
\[
361,697,117,37,7,4,1
\]
rows with lists of length \(1,2,3,4,5,6,7\); the largest witness prime is 2,467. This is an exhaustive finite proof component, not a probabilistic test. It proves the lemma.

## 4. Local root valuations and all odd-prime relations

Fix a prime \(n<q<2n\), and put
\[
r=2n+1-q,\qquad \ell=q-n-1.
\]
Then \(r\) is positive and even, \(\ell\) is positive and odd, and \(r+\ell=n\). The coefficients of \(F_n\) have \(q\)-adic valuation zero for \(j<q-n\) and one for \(j\ge q-n\). Its Newton polygon has vertices
\[
(0,0),\quad(\ell,0),\quad(n,1).
\]
Exactly \(r\) roots have valuation \(-1/r\), and the other \(\ell\) roots have valuation zero.

To determine the splitting field's ramification index precisely, use the equivalent truncation
\[
T_n(Z)=\sum_{j=0}^n\binom{2n+1}{j}Z^j,
\]
related to \(F_n\) by the rational invertible substitution \(Z=X/(1-X)\). The coefficients of \(T_n(Y-1)\) are
\[
(-1)^{n-i}\frac{(2n+1)!}{i!(n-i)!n!(2n+1-i)}.
\]
Their valuations are one except at \(i=r\), where the valuation is zero. Its Newton polygon therefore has vertices \((0,1),(r,0),(n,1)\). Each edge has height one, and hence gives an irreducible totally ramified local factor, of degree \(r\) or \(\ell\). Both degrees are less than \(q\), so ramification is tame. After passing to a common unramified extension, an inertia generator acts on these factors as an \(r\)-cycle and an \(\ell\)-cycle. The action on all roots is faithful. Consequently the ramification index in the splitting field is exactly
\[
e=\operatorname{lcm}(r,\ell).
\]
Thus, for the integral normalized valuation of \(L\), the nonzero root valuation is
\[
-e/r=-\ell/\gcd(r,\ell). \tag{4.1}
\]

Let \(p\) be odd and suppose \(\prod\alpha_i^{a_i}\in L^{*p}\). Choose \(q\) by Lemma 3, so \(p\nmid\ell\). The coefficient in (4.1) is invertible modulo \(p\). Applying all permutations in \(\operatorname{Gal}(L/\mathbb Q)=S_n\) shows that the sum of the \(a_i\) over every \(r\)-element subset is zero modulo \(p\). Comparing two subsets that differ in one member shows
\[
a_1=\cdots=a_n=a\pmod p.
\]
If \(p\nmid r\), a subset sum gives \(a=0\). If \(p\mid r\), the remaining constant-vector relation says \(\nu_n^a\in L^{*p}\). The last paragraph of Section 2 excludes this unless \(a=0\): for \(a\not\equiv0\pmod p\), a Bezout identity between \(a\) and \(p\) would make \(\nu_n\) itself a \(p\)-th power. Hence the root classes are independent in \(L^*/L^{*p}\) for every odd prime \(p\).

For \(p=2\), any Bertrand prime works: \(\ell\) and \(e/r\) are odd. The same comparison shows that the square-relation space is contained in the span of \((1,\ldots,1)\). It contains that vector exactly when \(\sqrt{\nu_n}\in L\). This is the only possible binary relation.

## 5. Odd radicals after adjoining all cyclotomic constants

Set \(E=L\mathbb Q(\zeta_M)\). We use the following elementary descent observation. If \(A/K\) is abelian, \(p\) is odd, and \(\zeta_p\notin K\), then an element of \(K^*\) which becomes a \(p\)-th power in \(A\) was already a \(p\)-th power in \(K\).

For completeness, suppose \(a\in K^*\) is not a \(p\)-th power. Then \(X^p-a\) is irreducible over \(K\). Indeed, the signed constant term \(b\) of any proper monic factor of degree \(0<j<p\) satisfies \(b^p=a^j\); Bezout applied to \(j,p\) would make \(a\) a \(p\)-th power. If a root \(\beta\) lay in \(A\), the degree-\(p\) extension \(K(\beta)/K\) would be normal, because \(A/K\) is abelian. It would contain every root and therefore \(\zeta_p\). But \([K(\zeta_p):K]\) divides both \(p\) and \(p-1\), a contradiction.

Apply this with \(A=E\) and \(K=L\), using Section 2. Thus all root classes remain independent in \(E^*/E^{*p}\) for every odd prime \(p\). For \(p^a\mid d\), they are independent modulo \(p^a\) as well. If
\(\prod\alpha_i^{b_i}\in E^{*p^a}\), reduction modulo \(p\) forces every \(b_i\) divisible by \(p\). Divide by \(p\); the resulting product is a \(p^{a-1}\)-th power times a \(p\)-th root of unity. Since \(\mu_{p^a}\subset E\), that root of unity is itself a \(p^{a-1}\)-th power. Induction finishes the proof.

## 6. The square relation and its explicit quadratic character

Let \(T=L(\sqrt{\alpha_1},\ldots,\sqrt{\alpha_n})\). By Section 4, its group \(V=\operatorname{Gal}(T/L)\), with its natural permutation action by \(S_n\), is either \(\mathbb F_2^n\) or the augmentation space
\[
V_0=\{(x_i):\textstyle\sum x_i=0\}.
\]
The second case occurs precisely when the norm was already a square in \(L\).

The group \(\operatorname{Gal}(E/L)\) is central in \(\operatorname{Gal}(E/\mathbb Q)\): the latter embeds in the product of \(S_n\) with the abelian group \(U_M\), and this kernel has trivial first coordinate. Therefore \(\operatorname{Gal}((T\cap E)/L)\) is a quotient of \(V\) on which \(S_n\) acts trivially. The coinvariants of \(\mathbb F_2^n\) have dimension one, given by the sum of the coordinates. The corresponding quadratic field is \(L(\sqrt{\nu_n})\). The coinvariants of \(V_0\) vanish when \(n\) is odd: it is spanned by \(e_i+e_j\), and for distinct \(i,j,k\),
\[
e_i+e_j=(e_i+e_k)-(ij)(e_i+e_k).
\]
Consequently, after passing from \(L\) to \(E\), the square-relation space is still either zero or the single span of \((1,\ldots,1)\). The latter occurs exactly when \(\sqrt{\nu_n}\in E\).

The intersection \(L\cap\mathbb Q(\zeta_M)\) is either \(\mathbb Q\) or the unique quadratic field \(K_0\), since every abelian quotient of \(S_n\) factors through its sign. Quadratic-character theory says \(K_0\subseteq\mathbb Q(\zeta_M)\) exactly when \(|D_0|\mid M\); this proves the formula (1.4) for \(\operatorname{Gal}(E/\mathbb Q)\).

Its commutator subgroup is \(A_n\) in the first coordinate. Thus its maximal abelian subfield is \(\mathbb Q(\zeta_M)K_0\). Every quadratic subfield therein is either a quadratic subfield of \(\mathbb Q(\zeta_M)\), or the product of one of those with \(K_0\). The square classes of \(\nu_n\) and \(\nu_n\delta_n\) are respectively
\[
v_n=-C_n,\qquad \tau_n=(-1)^{(n+1)/2}(n+1).
\]
It follows that
\[
\sqrt{\nu_n}\in E\quad\Longleftrightarrow\quad
|D_1|\mid M\ \text{or}\ |D_2|\mid M. \tag{6.1}
\]
This includes the trivial class \(D_2=1\). On this square root the character is exactly (1.5). When both formulas apply, their equality follows from the sign relation for \(D_0\), because the product of the two quadratic characters is the character of \(K_0\).

For the conductor and character assertions used here, see Conrad, *Quadratic characters associated to quadratic fields*, Theorems 3.3–3.4: the Kronecker character has the fundamental discriminant as its conductor, and the smallest cyclotomic modulus containing the quadratic field is its absolute value.

## 7. Saturation through every binary tower

Suppose \(2^a\mid d\), and let \(b=(b_i)\) be a relation modulo \(2^a\), meaning \(\prod\alpha_i^{b_i}\in E^{*2^a}\). For every permutation \(\sigma\in S_n\), the integer vector \(b-\sigma b\) is also a relation and has sum zero. Its reduction modulo two is constant by Section 6, and therefore is zero because \(n\) is odd. Divide by two. The resulting integer vector still has sum zero and is a relation modulo \(2^{a-1}\): the possible sign is absorbed using \(\mu_{2^a}\subset E\). Repeating gives
\[
b-\sigma b\equiv0\pmod{2^a}.
\]
Thus every relation vector is constant modulo \(2^a\). Only powers of the norm \(\nu_n\) remain to be considered.

**The norm is never a fourth power in \(E\) when \(4\mid M\).** Otherwise \(E\), which contains \(i\), would contain the splitting field of \(X^4+C_n\), by inverting a fourth root of \(\nu_n=-1/C_n\). This polynomial is Eisenstein at a Bertrand prime from (2.2). Its splitting group is \(D_4\), the dihedral group of order eight. Here are details excluding smaller transitive subgroups: a binomial splitting group lies in \(D_4\); its field contains both \(\mathbb Q(i)\) and \(\mathbb Q(\sqrt{-C_n})\), two distinct quadratic fields, so it cannot be cyclic of order four. Its discriminant is \(256C_n^3\), a nonsquare because \(C_n\) has a prime of odd valuation, so it cannot be the transitive Klein four group. Thus it is \(D_4\).

But \(\operatorname{Gal}(E/\mathbb Q)'=A_n\). If \(n\ge5\), this group is perfect, and cannot surject onto \(D_4'\cong C_2\). At \(n=3\), it is \(A_3\cong C_3\), which likewise has no such quotient. A quotient of a group maps its commutator onto the quotient's commutator. The proposed subfield is therefore impossible.

It follows that the binary relation space is zero if \(\sqrt{\nu_n}\notin E\), and otherwise consists precisely of zero and the vector \(2^{a-1}(1,\ldots,1)\). To spell out the saturation step, a constant relation with coefficient of 2-adic valuation \(t<a-1\) would imply \(\nu_n\in E^{*2^{a-t}}\), hence a fourth power: divide the coefficient by its odd part using Bezout, then absorb the resulting \(2^t\)-th root of unity using \(\mu_{2^a}\). The coefficient \(2^{a-1}\) is a relation exactly when \(\nu_n\) is a square.

Combining prime-power components, the relation subgroup in \((\mathbb Z/d)^n\) is zero when \(\kappa=1\), and is
\[
\{0,(d/2,\ldots,d/2)\}
\]
when \(\kappa=2\). Kummer theory therefore gives
\[
\operatorname{Gal}(N/E)=(\mathbb Z/d)^n\quad(\kappa=1),
\]
or its index-two subgroup of vectors with even coordinate sum when \(\kappa=2\). Its order is \(d^n/\kappa\). This is the standard Kummer pairing, as in Milne, *Fields and Galois Theory*, Theorem 5.30.

## 8. Exact arithmetic action and irreducibility

Choose \(d\)-th roots \(\beta_i\) of the ordered seed roots. An automorphism of \(N\) must have the form (1.8), so it embeds in the displayed ambient semidirect product. If \(\kappa=2\), choose the radicals such that
\[
\left(\prod_i\beta_i\right)^{d/2}=\sqrt{\nu_n},
\]
for the square root used in (1.5). This is always possible, since multiplying one radical by \(\zeta_d\) changes the left side's sign. Applying an automorphism and taking the product gives exactly
\[
(-1)^{\sum e_i}=\rho(\sigma,h).
\]
Thus every actual automorphism satisfies (1.6). Conversely, the subgroup defined there has order \(|H|d^n/\kappa\), exactly the degree supplied by Kummer theory and (1.4). The embedding is therefore onto. This proves the entire group formula, with no implicit relation or splitting assumption.

The translation kernel is transitive on the \(d\) radicals above any fixed seed root. In the parity case, an arbitrary shift in that coordinate can be accompanied by a shift of equal parity in a second coordinate, preserving the even-sum condition. Above \(\mathbb Q\), the quotient on the seed roots is \(S_n\); above \(\mathbb Q(\zeta_M)\), it is either \(S_n\) or \(A_n\). Both are transitive for \(n\ge3\). Hence the action on all \(nd\) roots is transitive over either field, proving irreducibility.

For the nonsplit example at \(n=3,d=M=4\), the element \((\sigma,1)\in H\), with \(\sigma\) a transposition, has order two. An involution above it would satisfy \(e+\sigma e=0\pmod4\). The two exchanged coordinates then sum to zero modulo four, and the fixed coordinate is even. Thus \(\sum e_i\) is even, contrary to \(\rho(\sigma,1)=-1\). Therefore no section exists in this case.

## 9. Sources, exact certificate, and scope

The seed result (1.1) is proved in the two accompanying notes `daubechies_smooth_and_rough_degrees.md` and `daubechies_two_prime_degrees.md`. Its starting irreducibility theorem is due to Khanduja, Khassa and Laishram; the resulting Daubechies identity is also recorded by Dilcher and Ulas. This note supplies the one-residue prime lemma, its complete finite bridge, the radical relation analysis, and the exact arithmetic extension for every input power. Those are deductions proved here; no claim of historical priority is made. The argument does not settle the unproved seed degrees outside (1.1).

The new finite proof component is `daubechies_all_power_prime_bridge.json`, checked by `verify_daubechies_all_input_powers.py`. In addition to that exhaustive bridge, the verifier independently checks coefficient identities, discriminants, Newton valuations, representative quadratic-character calculations, and faithful group actions including binary parity and nonsplitting examples. Those latter checks are diagnostics of the written proof; they do not substitute finite experimentation for its unbounded assertions. The verification report is deterministic and contains no generation timestamp.

Primary sources:

1. S. K. Khanduja, R. Khassa and S. Laishram, *Some irreducibility results for truncated binomial expansions*, Theorem 1.1 and equation (1): [author manuscript](https://arxiv.org/pdf/1306.0758), DOI [10.1016/j.jnt.2010.08.004](https://doi.org/10.1016/j.jnt.2010.08.004).
2. M. A. Bennett, G. Martin, K. O'Bryant and A. Rechnitzer, *Explicit bounds for primes in arithmetic progressions*, Illinois J. Math. **62** (2018), 427–532, Corollary 1.6, p. 433: [author PDF](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf), DOI [10.1215/ijm/1552442669](https://doi.org/10.1215/ijm/1552442669).
3. J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. **6** (1962), 64–94, Corollary 3, equation (3.8), p. 69: [original article scan](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf), DOI [10.1215/ijm/1255631807](https://doi.org/10.1215/ijm/1255631807).
4. H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika **20** (1973), 119–134, Theorem 2, equation (1.10), p. 121: [author PDF](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf), DOI [10.1112/S0025579300004708](https://doi.org/10.1112/S0025579300004708).
5. J. S. Milne, *Fields and Galois Theory*, version 5.10 (2022), Theorem 5.30, pp. 75–76: [author notes](https://www.jmilne.org/math/CourseNotes/FT.pdf).
6. B. Conrad, *Quadratic characters associated to quadratic fields*, Theorems 3.3–3.4: [author notes](https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf).
7. K. Dilcher and M. Ulas, *Arithmetic properties of polynomial solutions of the Diophantine equation \(P(x)x^{n+1}+Q(x)(x+1)^{n+1}=1\)*, Period. Math. Hungar. **84** (2022), 89–118, Proposition 2.3, Theorem 5.1 and Corollary 5.4: [published article](https://link.springer.com/article/10.1007/s10998-020-00376-5).
