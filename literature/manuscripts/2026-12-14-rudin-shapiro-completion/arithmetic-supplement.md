This supplement records complete consequences of the all-level rational factorization theorem in the accompanying manuscript. It proves a larger class of irreducible input powers, exact decomposition of the prime two in every dyadic root-field tower, and the signatures of the residual fields. These are consequences for the same original catalogue family, not additional completed catalogue rows. The unrestricted Galois-group classification remains separate.

The core theorem and its full proof are available in the [Rudin–Shapiro chapter](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/rudin-shapiro-complete.html).

This work was prepared with the support of the Morningside Center of Mathematics, Chinese Academy of Sciences, with AI-assisted research and verification. The real-zero theorem is classical and is attributed explicitly below; its independent proof is included for completeness.

# Broader input powers of the Rudin–Shapiro residuals

Research supplement, 14 December 2026. This file is separate from the stable
all-level manuscript. It gives a rigorous extension of its dyadic corollary.
No computation enters the proofs. It does **not** establish arbitrary input
powers.

## A finite-field criterion for lifting phase rigidity

Write \(F^*(X)=X^{\deg F}F(1/X)\). An integer polynomial \(F\) is *phase rigid*
if every integer polynomial \(G\) of the same degree with \(GG^*=FF^*\) is
one of \(F,-F,F^*,-F^*\).

**Proposition 1.** Suppose \(F\) is phase rigid and has precisely
\(N=2^k\) coefficients, all equal to \(1\) or \(-1\), so
\(D=\deg F=N-1\). Write \(r=2^a m\), with \(m\) odd. If every monic
irreducible factor of \(X^m-1\) over \(\mathbb F_2\) is self-reciprocal,
then \(F(X^r)\) is phase rigid.

**Proof.** If \(GG^*=F(X^r)F^*(X^r)\), the constant coefficient forces
both endpoints of \(G\) to be signs. Reduction modulo two therefore
preserves degree, and
\[
 \bar G\bar G^*
 =\left(\sum_{j=0}^{D}X^{rj}\right)^2
 =(X^m+1)^{2^{a+1}D}.
\]
Here \((1+Z)^{2^k-1}=\sum_{j=0}^{2^k-1}Z^j\) in characteristic two.
The polynomial \(X^m+1\) is squarefree. If \(u\) is one of its irreducible
factors, self-reciprocity says that its multiplicity in \(\bar G^*\)
equals its multiplicity in \(\bar G\). Consequently the multiplicity in
\(\bar G\) is exactly \(2^aD\). There are no other irreducible factors,
and every nonzero scalar in \(\mathbb F_2\) is one. Thus
\[
 \bar G=(X^m+1)^{2^aD}=\sum_{j=0}^{D}X^{rj}.
\]
The coefficient of \(X^{rD}\) in the original product identity gives
\(\sum_i g_i^2=N\). Its \(N\) odd coefficients at \(0,r,\ldots,rD\)
already contribute at least \(N\). Hence each is a sign and all other
coefficients vanish. Write \(G=H(X^r)\); then \(HH^*=FF^*\), so phase
rigidity of \(F\) gives the result. \(\square\)

**Proposition 2.** For odd \(m>1\), the condition in Proposition 1 is
equivalent to the existence of \(h\ge1\) with
\[
                         2^h\equiv-1\pmod m.                 \tag{B1}
\]
For \(m=1\), the condition is automatic.

**Proof.** The roots of each irreducible factor of \(X^m-1\) form one
Frobenius orbit \(\{\zeta^{2^j}\}\). Its reciprocal has the inverse orbit.
If (B1) holds, every orbit is invariant under inversion. Conversely,
a primitive \(m\)-th root belongs to a self-reciprocal factor only if its
inverse is one of its Frobenius conjugates, giving (B1). \(\square\)

There is a useful explicit version. Write
\(m=\prod_{i=1}^s p_i^{e_i}\), and let
\(t_i=\operatorname{ord}_{p_i}(2)\). Then (B1) holds if and only if all
\(v_2(t_i)\) are the same positive integer. Indeed, the order modulo
\(p_i^{e_i}\) is \(t_i\) times a power of the odd prime \(p_i\), so its
2-adic valuation is unchanged. If the order is \(2^{b_i}u_i\), with
\(u_i\) odd, the exponents yielding \(-1\) are precisely the odd
multiples of \(2^{b_i-1}u_i\). A common exponent exists exactly when the
positive \(b_i\) coincide; then
\(2^{b_i-1}\operatorname{lcm}(u_1,\ldots,u_s)\) is one.

For example, products of powers of 3 and 11 satisfy (B1), as do products
of powers of 5 and 13. The integer 15 does not: the orders of 2 modulo
3 and 5 have different 2-adic valuations. This failure does not imply
reducibility of any Rudin–Shapiro composition.

## Coprime gluing removes the common-order restriction

The following elementary field-degree argument is stronger for the
irreducibility application than applying Proposition 1 to a composite
input power in one step.

**Lemma 3 (coprime gluing).** Let \(A\in\mathbb Q[X]\) be irreducible,
with \(A(0)\ne0\). Suppose that \(u_1,\ldots,u_s\) are pairwise coprime
positive integers, and that every \(A(X^{u_i})\) is irreducible over
\(\mathbb Q\). Then \(A(X^r)\) is irreducible for
\(r=\prod_i u_i\).

**Proof.** Choose a root \(\beta\) of \(A(X^r)\), put
\(\alpha=\beta^r\), and let \(K=\mathbb Q(\alpha)\). Since \(A\) is
irreducible, \([K:\mathbb Q]=d=\deg A\). For every \(i\), the element
\(\beta^{r/u_i}\) is a root of the irreducible polynomial
\(A(X^{u_i})\). Thus
\[
 [K(\beta^{r/u_i}):K]=u_i.
\]
Each of these fields is contained in \(K(\beta)\), so every \(u_i\)
divides \([K(\beta):K]\). Pairwise coprimality implies that \(r\)
divides this degree. But \(\beta\) satisfies \(X^r-\alpha\), so the
same degree is at most \(r\). It equals \(r\), and
\([\mathbb Q(\beta):\mathbb Q]=rd\), proving irreducibility. \(\square\)

This is the degree argument behind the usual Capelli composition theorem;
no binomial irreducibility criterion or fourth-power exception is needed
here, because every individual prime power is already handled.

## Complete factorizations for a larger class of input powers

Define
\[
 \mathcal P=\{2\}\cup
 \{p\text{ odd prime}:\operatorname{ord}_p(2)\text{ is even}\},
 \qquad
 \mathcal R=\{r\ge1: \text{every prime divisor of }r\text{ lies in }\mathcal P\}.
                                                               \tag{B2}
\]
The orders appearing here are ordinary multiplicative orders in
\((\mathbb Z/p\mathbb Z)^\times\).

Let \(P_k,Q_k\) be the Rudin–Shapiro pair
\[
 P_0=Q_0=1,\qquad P_{k+1}=P_k+X^{2^k}Q_k,
 \qquad Q_{k+1}=P_k-X^{2^k}Q_k.
\]
The main proof establishes phase rigidity of both sequences and
\[
 \gcd(P_k,P_k^*)=\begin{cases}1&k\text{ even},\\X+1&k\text{ odd},\end{cases}
 \qquad
 \gcd(Q_k,Q_k^*)=\begin{cases}1&k\text{ even},\\X-1&k\text{ odd}.\end{cases}
                                                               \tag{B3}
\]
At odd levels the indicated linear factors are simple. For every \(k\ge2\)
define the nonreciprocal residuals
\[
 A_{P,k}=\begin{cases}P_k&k\text{ even},\\P_k/(X+1)&k\text{ odd},\end{cases}
 \qquad
 A_{Q,k}=\begin{cases}Q_k&k\text{ even},\\Q_k/(X-1)&k\text{ odd}.\end{cases}
\]
They are irreducible over \(\mathbb Q\) by the main theorem.

**Theorem 4.** For every \(r\in\mathcal R\) and every \(k\ge2\), both
\(A_{P,k}(X^r)\) and \(A_{Q,k}(X^r)\) are irreducible over \(\mathbb Q\).

**Proof.** First take \(r=p^e\), a prime power in \(\mathcal R\). The case
\(p=2\) follows from the dyadic result. If \(p\) is odd, the order of 2
modulo \(p^e\) is even. The cyclic group
\((\mathbb Z/p^e\mathbb Z)^\times\) has a unique element of order two,
namely \(-1\), so a power of 2 equals \(-1\) modulo \(p^e\).
Propositions 1 and 2 imply phase rigidity of \(P_k(X^{p^e})\) and
\(Q_k(X^{p^e})\), separately.

The monic gcd commutes with substitution: a Bézout identity for the
coprime quotients remains a Bézout identity after replacing \(X\) by
\(X^{p^e}\). Reversal also commutes with this substitution. Thus (B3)
identifies their entire reciprocal parts as 1 at even levels, and as
\(X^{p^e}+1\) or \(X^{p^e}-1\) at odd levels. Every factor of the latter
polynomials is cyclotomic and reciprocal. The main factor-reversal
argument says that a nonreciprocal phase-rigid integer polynomial has
exactly one nonreciprocal irreducible factor, occurring once. Hence the
two residual compositions are irreducible for every such prime power.
Finally write an arbitrary \(r\in\mathcal R\) as the product of its
pairwise coprime prime-power factors and apply Lemma 3 to each residual.
\(\square\)

For explicit full factorizations write \(r=2^a m\), with \(m\) odd.

* If \(k\ge2\) is even, \(P_k(X^r)\) and \(Q_k(X^r)\) themselves are
  irreducible.
* If \(k\ge3\) is odd, the complete factorizations, up to units, are
  \[
   P_k(X^r)=\left(\prod_{e\mid m}\Phi_{2^{a+1}e}(X)\right)A_{P,k}(X^r),
   \qquad
   Q_k(X^r)=\left(\prod_{d\mid r}\Phi_d(X)\right)A_{Q,k}(X^r).
  \]
* If \(k=1\), the same products are the whole polynomials, with an
  overall minus sign in the \(Q\) formula.
* If \(k=0\), both are 1.

Every nonunit factor occurs once. The residual and forced factors are
coprime because evaluating their arguments at \(-1\), respectively 1,
gives the nonzero residual value at the corresponding simple base root.

The theorem includes powers of 3, 5, 11, 13, 17, 19, 29, 41 and their
arbitrary products. In particular it includes \(r=15\), even though the
direct criterion (B1) fails for 15. Thus the coprime-gluing step is a
strict extension, not just a reformulation of the finite-field criterion.

## Exact remaining obstruction

The theorem leaves open input powers divisible by an odd prime \(p\)
for which \(\operatorname{ord}_p(2)\) is odd. Examples are
\(p=7,23,31,47,71,73,79,89\). Failure of the criterion is only a failure
of this proof method: it does not furnish a reducible composition.

For such a prime, some irreducible factors of \(X^p-1\) over
\(\mathbb F_2\) occur in distinct reciprocal pairs. In the reduction of
\(GG^*=P_k(X^p)P_k^*(X^p)\), their multiplicities may then redistribute
between the two members while preserving their sum. Unique factorization
alone no longer fixes \(\bar G\). The Euclidean norm still forces
\(\sum g_i^2=2^k\), but a uniform argument showing that every unbalanced
reciprocal redistribution has too many nonzero binary coefficients has
not been proved here.

Equivalently, the remaining prime-power irreducibility problem can be
expressed through Capelli's theorem in the root field of an irreducible
residual: one must exclude the residual root being a \(p\)-th power
there. The present proof supplies this exclusion for every prime in
\(\mathcal P\); it supplies no such uniform exclusion for primes outside
that set. The all-level Rudin–Shapiro completion and its dyadic corollary
do not depend on settling this additional problem.

## Primary source for the classical composition step

Elizabeth Rowlinson, *New Proofs for two Theorems of Capelli*, Canadian
Mathematical Bulletin **7** (1964), 431–433,
[doi:10.4153/CMB-1964-042-9](https://doi.org/10.4153/CMB-1964-042-9).
Theorem 1 is the irreducible-composition/root-field equivalence; the proof
is the field-degree tower argument. The above coprime-gluing lemma is
proved in full, so its use does not require consulting the source.

[Primary journal PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A3DB2A793119E65992D19BC4D21B0828/S0008439500052322a.pdf/div-class-title-new-proofs-for-two-theorems-of-capelli-div.pdf).

The phase-rigidity lifting and the application above were derived during
this research session. No historical novelty claim is asserted.

## Finite diagnostic, explicitly outside the proof

`explore_binary_dilations.py` exhaustively enumerates the reductions that
are permitted by unique factorization over \(\mathbb F_2\), for a finite
list of parameters. For every self-reciprocal factor of \(X^r+1\) it fixes
multiplicity \(D=2^k-1\); for each distinct reciprocal pair it assigns
multiplicities \(e,2D-e\), with \(0\le e\le2D\). This is an exhaustive
finite enumeration of the binary solutions of the displayed product
identity, not an enumeration of integer phase mates.

The saved run `binary_dilation_diagnostics.json` uses odd parts
7, 15, 21, 23, 31, 35, 39, 45, 47, 49, 51, 55, 63, 73 and levels 2, 3, 4,
with a limit of 200,000 candidates per pair. It completed 39 cases and
explicitly skipped 3 above that limit. In every completed case, every
unbalanced multiplicity assignment had Hamming weight greater than
\(2^k\). This is consistent with a stronger parity-and-norm theorem, but
neither proves such a theorem nor proves any of the skipped cases.

Reproduce with

```sh
python research/round2/sparse/explore_binary_dilations.py \
  --output research/round2/sparse/binary_dilation_diagnostics.json
```

A potentially useful exact reduction is available for every odd \(r\).
The multiplicity of \(X+1\) in any binary solution \(G\) is exactly
\(D=2^k-1\). Reducing modulo \(X^{2^k}+1=(X+1)^{2^k}\), its remainder
must therefore be \((X+1)^D=\sum_{j=0}^{D}X^j\). Consequently any integer
phase mate has at least \(2^k\) odd coefficients. The norm equality then
forces precisely \(2^k\) nonzero coefficients, each a sign, with one
exponent in each residue class modulo \(2^k\). The unresolved step is to
show that their exponents are necessarily \(0,r,2r,\ldots,Dr\), or to
find a genuine obstruction. The finite diagnostics do not resolve that
step.

# All power-of-two compositions of the Rudin–Shapiro residuals

Research supplement prepared for MCM, 14 December 2026. This is a consequence of the completed original Rudin–Shapiro row and its already proved local Newton polygons. It is not counted as an additional catalogue-row completion.

## A local criterion for all power-of-two compositions

**Lemma.** Let \(f\in\mathbb Q[X]\) be irreducible. Suppose that one root \(\alpha\), embedded in a finite extension \(L=\mathbb Q_2(\alpha)\), satisfies
\[
\alpha\equiv1\pmod{\mathfrak m_L},\qquad v_L(\alpha-1)=1,
\tag{T1}
\]
where \(v_L\) is the integer-valued normalized valuation. Then \(f(X^{2^r})\) is irreducible over \(\mathbb Q\) for every integer \(r\ge0\).

**Proof.** Put \(n=2^r\). In the valuation ring of \(L\), the polynomial
\[
(Y+1)^n-\alpha
\]
is Eisenstein: its constant term \(1-\alpha\) has valuation one; every other coefficient below the leading coefficient is divisible by two, since \(n\) is a power of two. Therefore \(X^n-\alpha\) is irreducible over \(L\), and hence over the subfield \(K=\mathbb Q(\alpha)\) in this chosen embedding. If \(\beta^n=\alpha\), then
\[
[\mathbb Q(\beta):\mathbb Q]
=[K(\beta):K][K:\mathbb Q]=n\deg f.
\]
Since \(\beta\) is a root of \(f(X^n)\), its minimal polynomial has the full degree of \(f(X^n)\). This proves the claim. The case \(r=0\) is immediate. \(\square\)

**Newton-polygon version.** It suffices that \(f(1+Y)\) have a descending side of vertical drop one and width \(e\), with no other side of the same slope. The side supplies exactly \(e\) roots of valuation \(1/e\). For any such root \(\alpha-1\), the degree \([\mathbb Q_2(\alpha):\mathbb Q_2]\) is at least \(e\), by divisibility of its ramification index, and at most \(e\), because all its conjugates lie on this side. Hence its degree and ramification index are exactly \(e\). Thus \(v_L(\alpha-1)=1\), as required.

## Application to the complete Rudin–Shapiro family

Use the standard recurrence
\[
P_0=Q_0=1,\qquad
P_{k+1}=P_k+X^{2^k}Q_k,\qquad
Q_{k+1}=P_k-X^{2^k}Q_k.
\tag{T2}
\]
For \(k\ge2\), define the residuals
\[
F_k=\begin{cases}P_k,&k\text{ even},\\P_k/(X+1),&k\text{ odd},\end{cases}
\qquad
G_k=\begin{cases}Q_k,&k\text{ even},\\Q_k/(X-1),&k\text{ odd}.\end{cases}
\tag{T3}
\]
The completed original theorem says that \(F_k,G_k\) are irreducible over \(\mathbb Q\).

Their shifted local Newton polygons have sides of height one, with widths
\[
3,12,\ldots,3\cdot4^{m-1}\quad(k=2m),
\qquad
6,24,\ldots,6\cdot4^{m-1}\quad(k=2m+1).
\tag{T4}
\]
All slopes are distinct. These facts were proved independently of rational irreducibility in the original local analysis.

For clarity, the transfer from \(P_k\) to \(Q_k\) sends a root \(\alpha\) to \(-1/\alpha\). Since \(v_2(\alpha-1)=1/e<1\), the unequal-valuation rule gives \(v_2(\alpha+1)=1/e\) as well, so \(v_2(-1/\alpha-1)=1/e\). Thus the companion has the same shifted slopes and local degrees.

It follows that, for **every \(k\ge2\) and every \(r\ge0\)**,
\[
F_k(X^{2^r})\quad\text{and}\quad G_k(X^{2^r})
\tag{T5}
\]
are irreducible over \(\mathbb Q\). In fact, a root belonging to the first side in (T4) already supplies the Eisenstein place: the local field has ramification index \(3\) at even levels and \(6\) at odd levels.

Consequently the following is the full factorization of the dilated families, up to a scalar sign. Write \(n=2^r\).

- If \(k\ge2\) is even, both \(P_k(X^n)\) and \(Q_k(X^n)\) are irreducible.
- If \(k\ge3\) is odd, then
  \[
  P_k(X^n)=\Phi_{2^{r+1}}(X)\,F_k(X^n),
  \tag{T6}
  \]
  and
  \[
  Q_k(X^n)=\left(\prod_{j=0}^{r}\Phi_{2^j}(X)\right)G_k(X^n),
  \tag{T7}
  \]
  where \(\Phi_{2^0}=\Phi_1=X-1\). Every factor displayed is irreducible, and each occurs once.
- At \(k=1\), the same formulas reduce to \(P_1(X^n)=X^n+1=\Phi_{2^{r+1}}\) and \(Q_1(X^n)=1-X^n=-\prod_{j=0}^{r}\Phi_{2^j}\). At \(k=0\) both are one.

The residual factors in (T6) and (T7) do not meet the indicated cyclotomic factors, because the original removed factors \(X+1\) and \(X-1\) were simple. Moreover the original reciprocal-gcd theorem excludes all unit-circle roots of \(F_k,G_k\), so their compositions have no unit-circle roots either; the cyclotomic lists above are exact.

This argument uses a single height-one local side and a shifted Eisenstein criterion. It needs no assumption that the complete polynomial is irreducible over \(\mathbb Q_2\), and no extrapolation from finite computations.

## Exact splitting of the prime two and the index of the generated order

Let \(f=F_k\) or \(G_k\), let \(m=\lfloor k/2\rfloor\), and let \(c=3\) for even \(k\) and \(c=6\) for odd \(k\). Set \(e_j=c4^j\), for \(0\le j<m\), and \(n=2^r\). Let \(\beta\) be any root of the irreducible polynomial \(f(X^n)\), and put \(K_r=\mathbb Q(\beta)\).

There are exactly \(m\) primes of \(K_r\) above two, all with residue field \(\mathbb F_2\), and
\[
2\mathcal O_{K_r}=\prod_{j=0}^{m-1}\mathfrak p_j^{ne_j}.
\tag{T8}
\]
At each completion \((K_r)_{\mathfrak p_j}\), the element \(\beta-1\) is a uniformizer. Moreover,
\[
v_2\bigl([\mathcal O_{K_r}:\mathbb Z[\beta]]\bigr)
=n\sum_{j=0}^{m-1}(m-1-j)e_j
=n\,\frac{c}{9}\bigl(4^m-1-3m\bigr).
\tag{T9}
\]
The expression is an integer; for \(c=3\) its last factor is \((4^m-1-3m)/3\), and for \(c=6\) it is twice that.

**Proof.** The original local polynomial has exactly one irreducible factor of degree \(e_j\) on each height-one side, and the associated local extension is totally ramified with \(\alpha-1\) a uniformizer. Over each of these local fields, the proof of the lemma shows that \(X^n-\alpha\) is irreducible and totally ramified of degree \(n\), with \(\beta-1\) a uniformizer. These \(m\) factors have total degree \(n\sum e_j=n\deg f\), proving (T8).

Each local shifted factor is Eisenstein of degree \(ne_j\), so its root generates the entire local ring of integers. This last standard fact can also be seen from uniformizer expansions: since the residue field is \(\mathbb F_2\), every integral element is a convergent series in the uniformizer with coefficients zero or one, and reduction by the Eisenstein relation groups this into a \(\mathbb Z_2\)-linear combination of its first \(ne_j\) powers.

Let these monic local factors be \(h_j\). Roots belonging to \(h_i\) and \(h_j\), where \(i<j\), have shifted valuations \(1/(ne_i)\) and \(1/(ne_j)\). Their differences therefore have valuation \(1/(ne_j)\), by the unequal-valuation rule. Hence
\[
v_2\operatorname{Res}(h_i,h_j)=(ne_i)(ne_j)/(ne_j)=ne_i.
\]
The polynomial discriminant is the product of the local factor discriminants and the squares of these pairwise resultants. The field discriminant at two is the product of the same local field discriminants, because each local root order is maximal. The discriminant-index identity now gives
\[
v_2[\mathcal O_{K_r}:\mathbb Z[\beta]]
=\sum_{i<j}ne_i.
\]
Summing the geometric series proves (T9). \(\square\)

For the \(P\)-residual \(f=F_k\), there is a further exact ideal identity:
\[
(\beta-1)\mathcal O_{K_r}=\prod_{j=0}^{m-1}\mathfrak p_j.
\tag{T10}
\]
Indeed, its norm has absolute value \(|F_k(1)|=2^m\), while its valuation at each of the \(m\) primes above two is one. There is no remaining odd-prime contribution. Thus the radical of the ideal generated by two is principal in every field in this power-of-two tower.

# Rudin–Shapiro real zeros and number-field signatures

Supplement to the full-family factorization proof, prepared for MCM on 14 December 2026.

The theorem that each nonconstant Rudin–Shapiro polynomial has exactly one real zero is classical: Erdélyi explicitly attributes it to Brillhart (1973) immediately after Problem 2.13 of [his 2020 author manuscript](https://people.tamu.edu/~terdelyi/papers-online/RS17_rev.pdf). The argument below is an independent elementary proof, followed by consequences of the completed rational irreducibility theorem. No historical novelty is claimed for the real-zero theorem.

## Statement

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

## Prefix sums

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

## Odd levels and negative arguments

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

At odd levels, this excludes every negative zero except \(-1\); that zero is simple by (S8) and (S9). Positivity on the positive axis follows from Section 1 and the first paragraph of this section. Thus \(P_k\) has exactly one real zero \(-1\), and (S9) proves the matching assertion for \(Q_k\).

At even levels, \(P_k\) has no negative zero and is positive on \([0,1]\). It remains to count its zeros in \((1,\infty)\).

## Uniqueness at even levels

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

## Arithmetic consequences

For even \(k=2m\ge2\), the irreducible polynomial has degree \(4^m-1\) and exactly one real root. Therefore \(r_2=(4^m-2)/2=2^{2m-1}-1\) is odd. For odd \(k=2m+1\ge3\), removing the simple factor \(X+1\) leaves an irreducible polynomial of degree \(2\cdot4^m-2\) with no real root, and \(r_2=4^m-1\) is again odd. This proves (S3).

For a separable real polynomial the discriminant has sign \((-1)^{r_2}\). After multiplying \(F_k\) by a sign to make it monic, it is the minimal polynomial of an algebraic integer; this sign change does not change its discriminant. The polynomial discriminant differs from the field discriminant by the positive square of the index of the generated order. Both discriminants are therefore negative.

Complex conjugation fixes exactly the real roots and interchanges each nonreal conjugate pair. Its cycle type is (S4), and its sign is \((-1)^{r_2}=-1\). Hence the Galois group is not contained in the alternating group; no identification of the full group follows from this argument.

## Signatures in the dyadic composition towers

The accompanying composition argument proves that \(F_k(X^{2^r})\) and \(G_k(X^{2^r})\) are irreducible for every \(k\ge2\) and \(r\ge0\), where \(G_k=Q_k\) at even levels and \(G_k=Q_k/(X-1)\) at odd levels. Put \(N=2^r d_k\). The number of real embeddings is then exactly

| Level and exponent | Root field of \(F_k(X^{2^r})\) | Root field of \(G_k(X^{2^r})\) |
|---|---:|---:|
| \(k\) even, \(r=0\) | \(1\) | \(1\) |
| \(k\) even, \(r\ge1\) | \(2\) | \(0\) |
| \(k\) odd, \(r\ge0\) | \(0\) | \(0\) |

In every entry the number of complex pairs is \((N-r_1)/2\), the discriminant sign is \((-1)^{(N-r_1)/2}\), and complex conjugation has cycle type \(1^{r_1}2^{(N-r_1)/2}\). These assertions follow directly by taking real \(2^r\)-th roots of the real zeros already classified: the unique real zero of \(P_k\) at an even level is positive, whereas the unique real zero of \(Q_k\) is negative. At odd levels both residuals have no real zero. This also explains why the two dyadic tower fields need not have the same signature, even though the two original root fields are isomorphic.

## Bibliographic scope

The real-zero statement is classical and is not counted as another completed catalogue family. The completed factorization supplies the irreducibility needed to interpret the zero counts as field signatures. The related statement excluding all unit-circle zeros except the forced linear ones was posed as Problem 2.13 in the author version of Erdélyi's 2020 paper; it follows from the reciprocal-gcd theorem in the completion manuscript. Brillhart–Lomont–Morton's 1976 theorem excludes roots of unity other than the forced ones, a narrower statement. A separate source audit records the distinctions between these conclusions, the deferred 2003 Saffari–Shapiro sequence-classification announcement, and the proved 2023 Xue–Wang array classification. No assertion of historical priority for rational irreducibility is needed for the proofs or their consequences.

## References

- J. Brillhart, “On the Rudin–Shapiro polynomials,” *Duke Mathematical Journal* **40** (1973), 335–353, DOI <https://doi.org/10.1215/S0012-7094-73-04028-3>. The historical attribution is confirmed by the next primary source; the complete 1973 article was inaccessible during this session.
- T. Erdélyi, “On the oscillation of the modulus of the Rudin–Shapiro polynomials on the unit circle,” *Mathematika* **66** (2020), 144–160; [author version](https://people.tamu.edu/~terdelyi/papers-online/RS17_rev.pdf), paragraph after Problem 2.13.
