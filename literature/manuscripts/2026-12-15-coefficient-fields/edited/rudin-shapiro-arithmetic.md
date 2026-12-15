## Scope and rational root fields {#rudin-shapiro-arithmetic-scope}

The fields in this chapter are the rational root fields \(\mathbb Q(\beta)\), where \(\beta\) is a root of a monic associate of \(F_k(X^r)\) or \(G_k(X^r)\), with \(k\ge2\) and \(r\ge1\). The decomposition at two, index, and signatures are statements about these number fields. The [comparison of coefficient fields](rudin-shapiro-fields.html) separately gives complete factorizations over \(\mathbb Q\), \(\mathbb Q^{\mathrm{tr}}\), and \(\mathbb Q(i)\).

This revised supplement determines the arithmetic of every monomial composition of the Rudin–Shapiro residuals. Both the level \(k\) and the input exponent \(r\) are unrestricted. It gives the complete decomposition of the prime two, an exact formula for the index of the generated order at two, two global principal-ideal identities, and the signatures of all the root fields.

The full factorization is proved in the [Rudin–Shapiro rational chapter](rudin-shapiro-rational-proof.html); the general substitution theorem has its own [Littlewood proof chapter](littlewood-rational-power-preservation.html). The earlier restriction on odd primes with even order of two has been removed by the minimum-weight Hasse-derivative argument. This revision supersedes that restriction in the 14 December supplement.

These results concern the same already completed catalogue family. The other 53 original Partial records and the all-level Galois-group question are separate. This work was prepared with the support of the Morningside Center of Mathematics, Chinese Academy of Sciences, with AI-assisted research and verification.

## The complete family at every input power {#rudin-shapiro-arithmetic-family}

Define
\[
P_0=Q_0=1,\qquad
P_{k+1}=P_k+X^{2^k}Q_k,\qquad
Q_{k+1}=P_k-X^{2^k}Q_k.
\tag{A1}
\]
For \(k\ge2\), put
\[
F_k=\begin{cases}P_k,&k\text{ even},\\P_k/(X+1),&k\text{ odd},\end{cases}
\qquad
G_k=\begin{cases}Q_k,&k\text{ even},\\Q_k/(X-1),&k\text{ odd}.\end{cases}
\tag{A2}
\]
The accompanying manuscript proves that \(F_k(X^r)\) and \(G_k(X^r)\) are irreducible over \(\mathbb Q\) for every \(r\ge1\). Its ingredients are the all-level factorization theorem, followed by a general theorem: every nonreciprocal irreducible factor of a Littlewood polynomial of length \(2^k\) is strongly irreducible.

Write \(r=2^a m\), where \(m\) is odd. The complete factorization is as follows.

* For even \(k\ge2\), the polynomials \(P_k(X^r)\) and \(Q_k(X^r)\) are irreducible.
* For odd \(k\ge3\),
  \[
  P_k(X^r)=\left(\prod_{t\mid m}\Phi_{2^{a+1}t}(X)\right)F_k(X^r),
  \qquad
  Q_k(X^r)=\left(\prod_{t\mid r}\Phi_t(X)\right)G_k(X^r).
  \tag{A3}
  \]
* For \(k=1\), the cyclotomic products in (A3) are the whole polynomials, with a minus sign in the \(Q\) formula.
* For \(k=0\), both polynomials are the unit one.

Every displayed nonunit factor occurs once. The cyclotomic products are \(X^r+1\) and \(X^r-1\), and the residuals have no unit-circle roots. There is no restriction on the prime divisors of \(r\), and no finite calculation is a premise.

## A local criterion and the base completions {#rudin-shapiro-arithmetic-local}

**Lemma A1.** Let \(L/\mathbb Q_2\) be finite, with integer-valued normalized valuation \(v_L\), and suppose
\[
\alpha\equiv1\pmod{\mathfrak m_L},\qquad v_L(\alpha-1)=1.
\tag{A4}
\]
For \(q=2^a>1\), the polynomial \((Y+1)^q-\alpha\) is Eisenstein over the valuation ring of \(L\). Its root generates a totally ramified extension of degree \(q\) and is a uniformizer. For \(q=1\), the extension is trivial and the root \(\alpha-1\) is already a uniformizer.

**Proof.** The constant coefficient \(1-\alpha\) has valuation one. All intermediate binomial coefficients are divisible by two, and the leading coefficient is one. These are the Eisenstein conditions. \(\square\)

If \(\alpha\) is a root of an irreducible rational polynomial \(f\), (A4) at one completion also proves that every \(f(X^{2^a})\) is irreducible: the binomial is irreducible over that completion and hence over \(\mathbb Q(\alpha)\), and the field-degree tower has degree \(2^a\deg f\). The odd-power assertion uses the separate autocorrelation theorem.

Let \(A\) be either \(F_k\) or \(G_k\), multiplied by a sign to make it monic, and set
\[
h=\lfloor k/2\rfloor,\qquad
c=\begin{cases}3,&k\text{ even},\\6,&k\text{ odd},\end{cases}
\qquad e_j=c4^j\quad(0\le j<h),\qquad
d=\deg A=\sum_{j=0}^{h-1}e_j.
\tag{A5}
\]
For a root \(\alpha\), put \(K=\mathbb Q(\alpha)\). The shifted Newton polygons in the main manuscript give precisely \(h\) completions \(L_j\) above two. Each is totally ramified of degree \(e_j\), has residue field \(\mathbb F_2\), and has \(\alpha-1\) as a uniformizer.

Indeed, a height-one side of width \(e_j\) supplies \(e_j\) roots with \(v_2(\alpha-1)=1/e_j\). The root-field ramification index is divisible by \(e_j\), while its degree is at most the number of roots on that side. Both therefore equal \(e_j\), and the residue degree is one. For \(G_k\), the reciprocal relation sends a root \(u\) of \(F_k\) to \(-1/u\). Since \(v_2(u-1)=1/e_j<1\), the unequal-valuation rule gives \(v_2(-1/u-1)=1/e_j\) too.

## Every prime above two in every root field {#rudin-shapiro-arithmetic-primes}

Write \(r=qm\), where \(q=2^a\) and \(m\) is odd. Choose \(\beta^r=\alpha\), and put \(K_r=\mathbb Q(\beta)\). The full input-power theorem gives \([K_r:\mathbb Q]=rd\). For \(t\mid m\), define
\[
f_t=\operatorname{ord}_t(2)\quad(t>1),\qquad f_1=1.
\tag{A6}
\]

**Theorem A2.** For each \(0\le j<h\) and \(t\mid m\), there are exactly \(\varphi(t)/f_t\) primes, indexed by \(1\le\ell\le\varphi(t)/f_t\), with
\[
e(\mathfrak p_{j,t,\ell}/2)=q e_j,\qquad
f(\mathfrak p_{j,t,\ell}/2)=f_t.
\tag{A7}
\]
These are all primes above two, so
\[
2\mathcal O_{K_r}
=\prod_{j=0}^{h-1}\prod_{t\mid m}
 \prod_{\ell=1}^{\varphi(t)/f_t}
 \mathfrak p_{j,t,\ell}^{q e_j}.
\tag{A8}
\]
The element \(\beta^m-1\) is a uniformizer at each completion.

**Proof.** In \(L_j\), Hensel's lemma gives a unique \(u\in1+\mathfrak m_{L_j}\) with \(u^m=\alpha\). Since
\[
\alpha-1=(u-1)(1+u+\cdots+u^{m-1}),
\]
and the second factor reduces to the odd integer \(m\), one has \(v_{L_j}(u-1)=1\).

The roots of \(X^m-\alpha\) are \(\zeta u\), for \(\zeta\in\mu_m\). Odd-order roots of unity lie in unramified extensions, with Frobenius \(\zeta\mapsto\zeta^2\). Because \(L_j\) is totally ramified with residue field \(\mathbb F_2\), the primitive \(t\)-th roots form \(\varphi(t)/f_t\) orbits, each giving an unramified extension \(U/L_j\) of degree \(f_t\).

The \(q\)-power map permutes \(\mu_m\). Choose \(\eta\in U\) with \(\eta^q=\zeta\) and \(\eta^m=1\). If \(\beta^q=\zeta u\), then \(b=\beta/\eta\) satisfies \(b^q=u\). By Lemma A1, adjoining \(b\) is totally ramified of degree \(q\), with \(b-1\) a uniformizer. Moreover \(L_j(\beta)\) contains \(\zeta=\beta^q/u\), hence \(U\), and contains \(\eta\), a power of \(\zeta\). It therefore contains \(b\) and equals this extension of \(U\).

The local degrees add to
\[
\sum_j\sum_{t\mid m}
 \frac{\varphi(t)}{f_t}f_t q e_j
=q\left(\sum_{t\mid m}\varphi(t)\right)\left(\sum_j e_j\right)
=rd,
\]
so the list is exhaustive. Finally \(\beta^m-1=b^m-1\); its quotient by \(b-1\) reduces to \(m\), a unit. \(\square\)

## Discriminants and the exact index at two {#rudin-shapiro-arithmetic-index}

Write \(\operatorname{Disc}(E)\) for a field discriminant and \(\operatorname{disc}(B)\) for a polynomial discriminant.

**Theorem A3.** One has
\[
v_2\operatorname{Disc}(K_r)
=r\,v_2\operatorname{Disc}(K)+a r d,
\tag{A9}
\]
and
\[
v_2[\mathcal O_{K_r}:\mathbb Z[\beta]]
=r\,\frac{c}{9}(4^h-1-3h).
\tag{A10}
\]

**Proof.** Let \(\delta_j\) be the different exponent of \(L_j/\mathbb Q_2\), in its integer-valued valuation. The extension \(U/L_j\) is unramified. The totally ramified degree-\(q\) extension is generated integrally by the Eisenstein root \(b-1\), so its relative different is generated by \(q b^{q-1}\). Since \(b\) is a unit, the relative different exponent is \(a q e_j\). The tower formula gives total local exponent \(q\delta_j+a q e_j\). Multiply by residue degrees and sum:
\[
\begin{aligned}
v_2\operatorname{Disc}(K_r)
&=\sum_j\sum_{t\mid m}\frac{\varphi(t)}{f_t}f_t
 (q\delta_j+a q e_j)\\
&=r\sum_j\delta_j+a r\sum_j e_j.
\end{aligned}
\]
This proves (A9).

The derivative of \(A(X^r)\) at a root \(\beta\) is \(r\beta^{r-1}A'(\beta^r)\). Taking the product over all \(rd\) roots, using the unit constant coefficient, gives
\[
v_2\operatorname{disc}(A(X^r))
=r\,v_2\operatorname{disc}(A)+a r d.
\tag{A11}
\]
Subtract (A9), and apply the discriminant-index identity:
\[
v_2[\mathcal O_{K_r}:\mathbb Z[\beta]]
=r\,v_2[\mathcal O_K:\mathbb Z[\alpha]].
\tag{A12}
\]

For completeness, the base index is evaluated as follows. Let \(a_j\) be the monic local factor of degree \(e_j\). Its shift is Eisenstein, so its local root order is maximal. For \(i<j\), roots on these sides have shifted valuations \(1/e_i\) and \(1/e_j\), and their differences have valuation \(1/e_j\). Hence
\[
v_2\operatorname{Res}(a_i,a_j)=e_i.
\]
The polynomial discriminant is the product of the local factor discriminants and the squares of the pairwise resultants. It follows that
\[
v_2[\mathcal O_K:\mathbb Z[\alpha]]
=\sum_{i<j}e_i
=\sum_{j=0}^{h-1}(h-1-j)c4^j
=\frac{c}{9}(4^h-1-3h).
\]
Combining this with (A12) proves (A10). \(\square\)

For the standard local inputs, see Milne [M20, Corollary 7.51, Proposition 7.55 and Remark 7.56] and Sutherland [S17, Propositions 12.22 and 12.26]. An Eisenstein uniformizer generates the full integer ring of a totally ramified extension; its derivative generates the different; and differents are transitive in towers. No absolute power-basis assertion is made at primes with residue degree greater than one.

## Two principal ideals for the \(P\)-residual fields {#rudin-shapiro-arithmetic-ideals}

The following identities use the special value of \(F_k(1)\), so here \(A=F_k\) up to its monic sign.

**Theorem A4.** Put \(\mathfrak p_{j,1}=\mathfrak p_{j,1,1}\). Then
\[
(\beta-1)\mathcal O_{K_r}
=\prod_{j=0}^{h-1}\mathfrak p_{j,1},
\qquad
(\beta^m-1)\mathcal O_{K_r}
=\prod_{\mathfrak p\mid2}\mathfrak p.
\tag{A13}
\]
Thus the radical of \(2\mathcal O_{K_r}\) is principal for every \(k\ge2\) and \(r\ge1\).

**Proof.** The recurrence at one gives \(|F_k(1)|=2^h\). The residue of \(\beta\) at a prime indexed by \(t\) has exact order \(t\). Thus \(\beta-1\) is a unit unless \(t=1\). For \(t=1\) the proof of Theorem A2 has \(\eta=1\), so \(\beta-1=b-1\) is a uniformizer. Its absolute norm is \(|F_k(1)|=2^h\), exactly the product of the norms of these \(h\) primes. There is no odd-prime contribution.

By Theorem A2, \(\beta^m-1\) has valuation one at every prime above two. Also
\[
\left|N_{K_r/\mathbb Q}(\beta^m-1)\right|
=\left|\operatorname{Res}(A(X^r),X^m-1)\right|
=|A(1)|^m=2^{hm},
\]
because \(\zeta^r=1\) for every \(\zeta^m=1\). The norms of all the primes in (A8) also have product \(2^{hm}\), since their residue degrees sum to \(hm\). No other prime can divide this ideal. \(\square\)

For \(m>1\), the first product contains only the primes with residue one. The second product is the full radical.

### Example: an exponent outside the former range {#rudin-shapiro-arithmetic-example-seven}

For \(k=4\) and \(r=7\), the polynomial \(P_4(X^7)\) is irreducible of degree \(105\). Here \(h=2\), \(c=3\), the base indices are \(3,12\), and \(\operatorname{ord}_7(2)=3\). Its complete prime list is

| Base side | Ramification index | Residue degree | Number of primes |
| --- | ---: | ---: | ---: |
| \(e_0=3,\ t=1\) | \(3\) | \(1\) | \(1\) |
| \(e_0=3,\ t=7\) | \(3\) | \(3\) | \(2\) |
| \(e_1=12,\ t=1\) | \(12\) | \(1\) | \(1\) |
| \(e_1=12,\ t=7\) | \(12\) | \(3\) | \(2\) |

The local degrees sum to \(3+18+12+72=105\), and the index valuation is \(7\cdot3=21\). The ideal of \(\beta-1\) contains the two residue-degree-one primes; the ideal of \(\beta^7-1\) contains all six. Their norms are \(2^2\) and \(2^{14}\). These are instances of the proved formulas, not proof inputs.

## Rudin–Shapiro real zeros and number-field signatures {#rudin-shapiro-arithmetic-real-zeros}

Supplement to the full-family factorization proof, revised for every input power on 15 December 2026.

The theorem that each nonconstant Rudin–Shapiro polynomial has exactly one real zero is classical: Erdélyi explicitly attributes it to Brillhart (1973) immediately after Problem 2.13 of [his 2020 author manuscript](https://people.tamu.edu/~terdelyi/papers-online/RS17_rev.pdf). The argument below is an independent elementary proof, followed by consequences of the completed rational irreducibility theorem. No historical novelty is claimed for the real-zero theorem.

### Statement {#rudin-shapiro-arithmetic-real-zero-statement}

Let
\[
P_0=Q_0=1,\qquad
P_{k+1}=P_k+X^{2^k}Q_k,\qquad
Q_{k+1}=P_k-X^{2^k}Q_k.
\tag{S1}
\]

Each of \(P_k,Q_k\), for \(k\ge1\), has exactly one real zero, which is simple. At odd levels these are respectively \(-1\) and \(1\). At even levels the zero \(\beta_k\) of \(P_k\) lies in \((1,\infty)\), and that of \(Q_k\) is \(-1/\beta_k\in(-1,0)\).

For \(k\ge2\), put
\[
F_k=\begin{cases}P_k,&k\text{ even},\\P_k/(X+1),&k\text{ odd},\end{cases}
\qquad d_k=\deg F_k=\begin{cases}2^k-1,&k\text{ even},\\2^k-2,&k\text{ odd}.\end{cases}
\tag{S2}
\]
The completion theorem proves \(F_k\) irreducible over \(\mathbb Q\). Hence its root field has signature
\[
(r_1,r_2)=\begin{cases}(1,(d_k-1)/2),&k\text{ even},\\(0,d_k/2),&k\text{ odd}.\end{cases}
\tag{S3}
\]
In both cases \(r_2\) is odd, so both its polynomial and number-field discriminants are negative. Complex conjugation, in the natural action on the roots, has cycle type
\[
\begin{cases}1^1\,2^{(d_k-1)/2},&k\text{ even},\\2^{d_k/2},&k\text{ odd},\end{cases}
\tag{S4}
\]
and the Galois group is not contained in \(A_{d_k}\). No full Galois-group assertion is made. The corresponding irreducible polynomial obtained from \(Q_k\) has the same conclusions: the root substitution \(\alpha\mapsto-1/\alpha\) identifies the generated fields.

### Prefix sums {#rudin-shapiro-arithmetic-prefix-sums}

Write \(A_k=P_k(1)\) and \(B_k=Q_k(1)\). The recursion gives \(A_{k+1}=A_k+B_k\) and \(B_{k+1}=A_k-B_k\), whence
\[
A_{2m}=B_{2m}=2^m,\qquad A_{2m+1}=2^{m+1},\qquad B_{2m+1}=0.
\tag{S5}
\]
In particular \(A_k\ge B_k\ge0\). Let \(p_k(j),q_k(j)\) denote coefficient prefix sums through index \(j\). We claim
\[
0\le p_k(j)\le A_k+B_k,\qquad0\le q_k(j)\le A_k.
\tag{S6}
\]
The claim holds at level zero. The next coefficient words are the concatenations \((P_k,Q_k)\) and \((P_k,-Q_k)\). Their first-half prefix sums equal \(p_k(j)\); their second-half sums equal \(A_k+q_k(j)\) and \(A_k-q_k(j)\). The inductive bounds place these in \([0,A_k+B_k]\), \([A_k,2A_k]\), and \([0,A_k]\), respectively. Since \(A_{k+1}+B_{k+1}=2A_k\), \(A_{k+1}=A_k+B_k\), and \(B_k\le A_k\), this proves (S6).

If \(T(X)=\sum_{j=0}^dt_jX^j\) has coefficient prefix sums \(C_j\), summation by parts gives
\[
T(x)=(1-x)\sum_{j=0}^{d-1}C_jx^j+C_dx^d.
\tag{S7}
\]
Nonnegative prefix sums and positive constant coefficient imply \(T(x)>0\) on \((0,1)\). Thus both \(P_k,Q_k\) are positive there. If moreover every prefix sum is at most the positive total \(C_d\), the reversed polynomial has nonnegative prefix sums too, so applying (S7) at \(1/x\) gives \(T(x)>0\) for \(x>1\).

### Odd levels and negative arguments {#rudin-shapiro-arithmetic-odd-real-zeros}

At even levels, the prefix bound for \(Q_{2m}\) equals its positive total \(A_{2m}=B_{2m}\), so \(Q_{2m}(x)>0\) for \(x>1\). At odd levels, the bound for \(P_{2m+1}\) equals its total \(A_{2m+1}\), so \(P_{2m+1}(x)>0\) for \(x>1\).

For \(Q_{2m+1}\), the total is zero and (S7) gives
\[
Q_{2m+1}(x)=(1-x)\sum_{j=0}^{2^{2m+1}-2}q_{2m+1}(j)x^j.
\tag{S8}
\]
The sum is positive for every \(x>0\), by (S6) and its constant term one. Therefore \(Q_{2m+1}(x)<0\) for \(x>1\), and its zero at \(1\) is simple.

The standard reciprocal identity, proved by induction from (S1), gives
\[
Q_k(X)=(-1)^kX^{2^k-1}P_k(-1/X),
\qquad
P_k(-t)=(-1)^kt^{2^k-1}Q_k(1/t)\quad(t>0).
\tag{S9}
\]
For \(0<t<1\), the signs just established show \(P_k(-t)>0\) in either parity. For \(t>1\), positivity of \(Q_k\) on \((0,1)\) shows that \(P_k(-t)\) has sign \((-1)^k\).

At odd levels, this excludes every negative zero except \(-1\); that zero is simple by (S8) and (S9). Positivity on the positive axis follows from the [prefix-sum argument](#rudin-shapiro-arithmetic-prefix-sums) and the first paragraph of this section. Thus \(P_k\) has exactly one real zero \(-1\), and (S9) proves the matching assertion for \(Q_k\).

At even levels, \(P_k\) has no negative zero and is positive on \([0,1]\). It remains to count its zeros in \((1,\infty)\).

### Uniqueness at even levels {#rudin-shapiro-arithmetic-even-real-zeros}

Let \(k=2m\ge2\), \(L=2^{k-1}\), \(D=2L-1\), \(H=P_{k-1}\), \(J=Q_{k-1}\), and \(A=2^m\). Then \(P_k=H+X^LJ\), with \(H(1)=A\) and \(J(1)=0\). By (S6), the prefix sums of both \(H\) and \(J\) lie in \([0,A]\). Therefore the prefix sums of \(P_k\) are at most \(A\) in its first half and at least \(A\) in its second half; its total is \(A\).

Let \(R(X)=X^DP_k(1/X)\), and let \(C_j\) be its prefix sums, extended by \(C_j=A\) for \(j\ge D\). Reversal of those bounds gives
\[
C_j\le0\ (0\le j<L-1),\qquad C_j\ge0\ (j\ge L-1).
\tag{S10}
\]
The constant coefficient of \(R\) is the leading coefficient of \(P_k\), namely \(-1\), so \(C_0=-1\). On \(0<x<1\),
\[
W(x):=\frac{x^{-(L-1)}R(x)}{1-x}
=\sum_{j\ge0}C_jx^{j-(L-1)}.
\tag{S11}
\]
Every negative exponent has a nonpositive coefficient, hence contributes a nonnegative derivative. Every nonnegative exponent has a nonnegative coefficient and also contributes a nonnegative derivative. The term \(-x^{-(L-1)}\) contributes a strictly positive derivative. The positive-power tail and its derivative converge uniformly on compact subintervals of \((0,1)\), so termwise differentiation is valid and \(W'(x)>0\).

As \(x\downarrow0\), \(W(x)\to-\infty\). As \(x\uparrow1\), \(W(x)\to+\infty\), since \(R(1)=A>0\). Thus \(W\), and therefore \(R\), has exactly one zero in \((0,1)\), which is simple. Taking reciprocals proves that \(P_k\) has exactly one simple zero \(\beta_k>1\). Every other real interval has already been excluded. Formula (S9) gives the unique simple zero \(-1/\beta_k\) of \(Q_k\), completing the theorem.

### Arithmetic consequences {#rudin-shapiro-arithmetic-base-signatures}

For even \(k=2m\ge2\), the irreducible polynomial has degree \(4^m-1\) and exactly one real root. Therefore \(r_2=(4^m-2)/2=2^{2m-1}-1\) is odd. For odd \(k=2m+1\ge3\), removing the simple factor \(X+1\) leaves an irreducible polynomial of degree \(2\cdot4^m-2\) with no real root, and \(r_2=4^m-1\) is again odd. This proves (S3).

For a separable real polynomial the discriminant has sign \((-1)^{r_2}\). After multiplying \(F_k\) by a sign to make it monic, it is the minimal polynomial of an algebraic integer; this sign change does not change its discriminant. The polynomial discriminant differs from the field discriminant by the positive square of the index of the generated order. Both discriminants are therefore negative.

Complex conjugation fixes exactly the real roots and interchanges each nonreal conjugate pair. Its cycle type is (S4), and its sign is \((-1)^{r_2}=-1\). Hence the Galois group is not contained in the alternating group; no identification of the full group follows from this argument.

### Signatures after every input power {#rudin-shapiro-arithmetic-power-signatures}

The complete composition theorem proves that \(F_k(X^r)\) and \(G_k(X^r)\) are irreducible for every \(k\ge2\) and every integer \(r\ge1\). Put \(n=rd_k\). The number of real embeddings is exactly

| Level and exponent | Root field of \(F_k(X^r)\) | Root field of \(G_k(X^r)\) |
| --- | ---: | ---: |
| \(k\) even, \(r\) odd | \(1\) | \(1\) |
| \(k\) even, \(r\) even | \(2\) | \(0\) |
| \(k\) odd, arbitrary \(r\) | \(0\) | \(0\) |

In each entry the number of complex pairs is \((n-r_1)/2\), the discriminant sign is \((-1)^{(n-r_1)/2}\), and complex conjugation has cycle type \(1^{r_1}2^{(n-r_1)/2}\). An odd power admits one real root of each nonzero real value, whereas an even power admits two real roots of a positive value and none of a negative value. The unique real root of the even-level \(P_k\) is positive, and that of \(Q_k\) is negative. At odd levels both residuals have no real root.

Thus the two root fields can have different signatures when \(r\) is even, even though their base fields are isomorphic. The negative-discriminant statement for the base fields does not extend to every exponent: the signs in the displayed table must be used.

### Bibliographic scope {#rudin-shapiro-arithmetic-bibliographic-scope}

The real-zero statement is classical and is not counted as another completed catalogue family. The completed factorization supplies the irreducibility needed to interpret the zero counts as field signatures. The related statement excluding all unit-circle zeros except the forced linear ones was posed as Problem 2.13 in the author version of Erdélyi's 2020 paper; it follows from the reciprocal-gcd theorem in the completion manuscript. Brillhart–Lomont–Morton's 1976 theorem excludes roots of unity other than the forced ones, a narrower statement. A separate source audit records the distinctions between these conclusions, the deferred 2003 Saffari–Shapiro sequence-classification announcement, and the proved 2023 Xue–Wang array classification. No assertion of historical priority for rational irreducibility is needed for the proofs or their consequences.

## References {#rudin-shapiro-arithmetic-references}

- J. Brillhart, “On the Rudin–Shapiro polynomials,” *Duke Mathematical Journal* **40** (1973), 335–353, DOI <https://doi.org/10.1215/S0012-7094-73-04028-3>. The historical attribution is confirmed by the next primary source; the complete 1973 article was inaccessible during this session.
- T. Erdélyi, “On the oscillation of the modulus of the Rudin–Shapiro polynomials on the unit circle,” *Mathematika* **66** (2020), 144–160; [author version](https://people.tamu.edu/~terdelyi/papers-online/RS17_rev.pdf), paragraph after Problem 2.13.

**[M20]** J. S. Milne, *Algebraic Number Theory*, version 3.08 (2020), [author notes](https://www.jmilne.org/math/CourseNotes/ANT.pdf). The cited local results identify unramified extensions by roots of unity and totally ramified extensions by Eisenstein uniformizers.

**[S17]** Andrew V. Sutherland, *18.785 Number Theory I, Lecture 12: The different and the discriminant*, 18 October 2017, [MIT lecture notes](https://math.mit.edu/classes/18.785/2017fa/LectureNotes12.pdf). Proposition 12.22 gives the derivative formula for a monogenic integer ring; Proposition 12.26 gives transitivity of the different.

The new arithmetic consequences and the independent proof of the classical real-zero statement are credited to Khai-Hoan Nguyen-Dang. The source attribution above distinguishes the classical result from the factorization and number-field deductions. Support of the Morningside Center of Mathematics, Chinese Academy of Sciences, is acknowledged.
