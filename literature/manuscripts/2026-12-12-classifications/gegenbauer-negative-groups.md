# Negative half-integral Gegenbauer polynomials and their endpoint factors

## 1. The action in every degree {#gegenbauer-negative-groups-theorem}

For \(1\le r\le13\) and \(n\ge0\), let
\[
A_{r,n}(X)=\operatorname{prim}_{+}\!\left[
\frac{C_n^{(1/2-r)}(X)}
{X^{n\bmod2}(X^2-1)^{r\mathbf1_{n\ge2r}}}\right].
\tag{1}
\]
Here \(\operatorname{prim}_{+}\) removes rational content and chooses a
positive leading coefficient. We determine the group over \(\mathbb Q\) for every original
residual. For \(n\ge2r\), after the indicated removals we also determine
the groups for \(X^d\) and \(2X^d\pm1\), for every \(d\ge1\).
For \(2\le n<2r\) the assertions concern the original variable.

The complete prescription is as follows.

1. **Units.** At \(n=0,1,2r,2r+1\), the residual is a unit and its group
   is trivial.
2. **The entire tail.** If \(n\ge2r+2\), put \(k=n-2r\). Then
   \(A_{r,n}=\operatorname{prim}_+(G_{r,k})\), the positive-leading primitive residual
   proportional to \(C_k^{(r+1/2)}(X)/X^{k\bmod2}\). For every
   \(d\ge1\), its exact factors and full permutation group are given by
   the [positive half-integral classification](gegenbauer-positive-power-groups.html)
   for \(X^d\) and the [shifted power theorem](gegenbauer-shifted-power-groups.html)
   for \(2X^d\pm1\). Their formulas include every
   intersection between the fields of distinct factors.
3. **The middle low indices.** At \(n=r-1\) or \(n=r\), with \(n\ge2\),
   use the cyclotomic prescription in Section 3 below. It determines the
   complete simultaneous group on all factors, including their field
   intersections.
4. **All other low indices.** For \(2\le n<2r\),
   \(n\notin\{r-1,r\}\), use the [signed-group table](#signed-groups). It includes the three exceptional groups
   \(C_2\times S_3\), \(\operatorname{GL}_2(\mathbb F_3)\), and
   \(C_2^6\rtimes\operatorname{PGL}_2(\mathbb F_5)\).

These four rules cover every original parameter value. Every residual in the tail is irreducible except for the five inherited base indices
\[
(r,n)=(3,8),(5,19),(10,24),(11,24),(11,25),
\]
and the additional splitting under \(X^d\) at the tail seed
\((r,k)=(12,2)\) when \(3\mid d\). The shifted powers have no additional
exceptions. The factors and their group
intersections are all included in the cited tail formulas. Every other
nonmiddle low residual is irreducible, as established by the existing exact
factorization theorem. The table below supplies its full group.

## 2. The factorization input and endpoint transfer {#endpoint-transfer}

The [factorization theorem for the negative parameters](negative-half-gegenbauer.html#ffi-thm-negative-half-gegenbauer)
and the [positive half-integral theorem](gegenbauer-fourteen-positive-shapes.html#ffi-thm-gegenbauer-fourteen)
give the irreducible factors. We use them below for transitivity of
the root actions.

The exact identity
\[
C_n^{(1/2-r)}(X)
=(-1)^r((2r-1)!!)^2\frac{(n-2r)!}{n!}
(X^2-1)^rC_{n-2r}^{(r+1/2)}(X)
\tag{2}
\]
holds for \(n\ge2r\). It follows by substituting \(y=(X^2-1)^rz\)
in the Gegenbauer differential equation and comparing leading
coefficients, as in the [endpoint proof](negative-half-gegenbauer.html#ffi-an-endpoint-identity-without-singular-normalization).
For \(n\ge2r\) the residual factor before parity removal has nonzero
endpoint values. For \(n<2r\) the value at \(1\) is
\((1-2r)_n/n!\ne0\), and parity gives the same conclusion at
\(-1\). The coefficient of \(X^{n\bmod2}\) is always nonzero by
the finite Gegenbauer expansion. This proves the exact multiplicities
in (1). Thus the residual in the tail is literally the primitive
normalization of \(G_{r,n-2r}\). Substituting \(X^d\) preserves this
identity. The group of the residual is the one on the shifted index in the
[positive parameter formulas](gegenbauer-positive-power-groups.html).
All statements about powers apply after removal of the specified factors.

## 3. The cyclotomic middle indices and their simultaneous group {#middle-indices}

For \(d>2\), let
\[
F_d(X)=\operatorname{prim}_{+}\!\left[
(X-1)^{\varphi(d)}\Phi_d\!\left(\frac{X+1}{X-1}\right)\right].
\tag{3}
\]
For the middle indices define
\[
\mathcal D_{r,r-1}=\{d:d\mid r,\ d>2\},\qquad
\mathcal D_{r,r}=\{d:d\mid2r,\ d\nmid r,\ d>2\}.
\]
Then
\[
A_{r,n}=\prod_{d\in\mathcal D_{r,n}}F_d.
\tag{4}
\]
Every factor is irreducible and the factors are distinct. Put
\(M=\operatorname{lcm}_{d\in\mathcal D_{r,n}}d\). Their joint
splitting field is exactly \(\mathbb Q(\zeta_M)\), and their full
permutation group is \(U_M=(\mathbb Z/M\mathbb Z)^\times\).
Explicitly, label a root of \(F_d\) by
\[
x_{d,a}=\frac{\zeta_d^a+1}{\zeta_d^a-1},
\qquad a\in U_d.
\]
An element \(h\in U_M\) sends \(x_{d,a}\) to
\(x_{d,ha}\). This gives the exact action on every irreducible factor
at once and takes account of intersections of the fields.

To prove the group statement, the inverse fractional-linear substitution
recovers \(\zeta_d^a=(x_{d,a}+1)/(x_{d,a}-1)\). Thus a single factor's
splitting field is \(\mathbb Q(\zeta_d)\), and the compositum is
\(\mathbb Q(\zeta_M)\). The [middle-degree identities](negative-half-gegenbauer.html#ffi-the-middle-degrees-are-cyclotomic-transforms)
give (4) by factoring \((X+1)^r-(X-1)^r\) and
\((X+1)^r+(X-1)^r\), respectively, and deleting the central zero. All 23 middle cases in
\(1\le r\le13\), \(2\le n<2r\), are covered by this uniform rule.

## 4. The remaining 133 low indices {#signed-groups}

Assume \(2\le n<2r\) and \(n\notin\{r-1,r\}\). Put
\(m=\lfloor n/2\rfloor\), and label the roots as
\(\{\pm\beta_1,\ldots,\pm\beta_m\}\).
Write a signed permutation as \((u,\sigma)\), with
\(u\in\mathbb F_2^m\), acting by
\[
\beta_i\longmapsto(-1)^{u_i}\beta_{\sigma(i)}.
\tag{5}
\]
Outside the three exceptional rows in the following table, the group on
root pairs is \(B=S_m\), except that it is \(B=A_m\) at
\[
(r,n)=(5,9),(7,11),(13,9),(13,18),(13,25).
\tag{6}
\]
Its full signed group is specified by the next table.

| Low indices \((r,n)\) | Exact group on the original roots |
|---|---|
| \((4,6)\) | \(C_2\times S_3\), one common sign on three pairs |
| \((10,8)\) | \(\operatorname{GL}_2(\mathbb F_3)\), on its eight nonzero vectors |
| \((12,13)\) | \(C_2^6\rtimes\operatorname{PGL}_2(\mathbb F_5)\), projective-line action on six pairs |
| \((5,9)\), \((9,10)\), \((13,25)\) | all \((u,\sigma)\in\mathbb F_2^m\rtimes B\) with \(\sum u_i=0\) |
| \((5,8)\), \((9,16)\), \((9,17)\), \((13,8)\), \((13,17)\), \((13,24)\) | all \((u,\sigma)\in\mathbb F_2^m\rtimes S_m\) with \((-1)^{\sum u_i}=\operatorname{sgn}\sigma\) |
| Every other nonmiddle low index | the full \(C_2^m\rtimes B\) |

The convention \(S_1=1\) makes the last row include every remaining
quadratic residual, with group \(C_2\). The ordinary full groups have
order \(2^m|B|\). The two parity-constrained rows have order
\(2^{m-1}|B|\). The three exceptional orders are respectively 12,
48, and 7680.

### Proof of the complete finite table

The monic original polynomial is recovered exactly by
\[
q_0=1,\quad q_1=X,\qquad
q_{j+1}=Xq_j-
\frac{j(j-2r)}{(2j-2r-1)(2j-2r+1)}q_{j-1}.
\tag{7}
\]
Write \(q_n=X^{n\bmod2}f(X^2)\), let
\(D=\operatorname{disc}f\), and let \(\lambda\) be its root product.
The existing irreducibility theorem supplies transitivity of the folded
action. Exact modular factorizations, the [block test](centered-hahn-full-groups.html#block-test),
[Jones's Corollary 1.3](https://arxiv.org/pdf/1209.5169) and
the [degree-four and degree-five arguments](gegenbauer-positive-power-groups.html#pair-groups) prove the stated
\(S_m/A_m\) pair groups. Section 5 proves the exceptional group on six pairs using an explicit resolvent.

For ordinary cases with \(m\ge2\), the finite certificates also exhibit a nonconstant
sign vector in the square-root kernel. Concretely, at a good odd prime
\(p\), factor the monic fold as \(\prod g_\nu\), with degrees
\(d_\nu\), and let \(D_0=\operatorname{lcm}d_\nu\).
The \(D_0\)-th power of Frobenius fixes all folded roots and changes signs
on a factor's roots according to
\[
\left((-1)^{d_\nu}g_\nu(0)\right)^{(p-1)D_0/(2d_\nu)}.
\tag{8}
\]
This is the [residue-field norm calculation](positive-root-radical-groups.html#relation-witnesses)
for square roots, with no change of scale. The recorded symbols are not
all equal. Their values are independent of the choices of root signs.

An \(S_m\)-invariant sign subspace with a nonconstant vector contains
the augmentation subspace. Indeed, subtract its conjugate by a transposition
that exchanges unequal coordinates. For \(A_m\), \(m\ge5\), subtract
a suitable three-cycle conjugate to obtain a nonzero vector supported on
at most three coordinates. Subtract a three-cycle using one supported
coordinate and two outside coordinates. This produces a coordinate
difference. Double transitivity supplies every such difference. For
\(A_4\), a nonconstant vector has weight one, two or three. Its orbit
directly spans either the full space or the even-weight subspace. Thus
the entire augmentation survives in every ordinary case in (6).

The only possible remaining square relation is therefore the total root
product. If the pair group is \(S_m\) with \(m\ge2\), its only quadratic subfield is
\(\mathbb Q(\sqrt D)\). Hence the sign kernel has codimension one
exactly when \(\lambda\) or \(\lambda D\) is a rational square.
The corresponding full-group conditions are respectively the zero parity
and the permutation-sign parity in the table. If the pair group is
\(A_m\), it has no quotient of order two for every degree occurring in
(6). Only a rational-square \(\lambda\) gives the zero-parity relation.
The exact rational tests give precisely the two displayed parity lists.

All these finite claims are replayed by
`verify_negative_gegenbauer_groups.py`, using only Python's
standard library. It checks all 133 parameter pairs, 171 modular
factorizations for pair groups, 111 square-kernel witnesses, every
discriminant and norm, and the complete resulting exception lists. Each
modular factor is verified irreducible by Frobenius powers and gcd, and
every product and squarefreeness condition is checked. The 20 remaining
ordinary low cases have linear folds. The other two are the special
diagonal-kernel cubic and quartic.

## 5. Three exceptional actions {#exceptional-actions}

### 5.1. The sextic at \((r,n)=(4,6)\)

The folded polynomial is
\[
f(w)=w^3-5w^2+15w+5.
\]
Its group is \(S_3\), by its irreducibility and discriminant
\(-12800=-2\cdot80^2\). In the root field the identity
\[
w=-5\left(\frac{1-w}{5-w}\right)^2\tag{9}
\]
follows by reducing its numerator modulo \(f\). Thus, if \(L\) is the
folded splitting field, the full splitting field is \(L(\sqrt{-5})\).
The only quadratic subfield of \(L\) is \(\mathbb Q(\sqrt{-2})\),
so these two extensions are disjoint. Labelling the roots as
\[
\pm\sqrt{-5}\frac{1-w_i}{5-w_i}
\]
makes the action exactly \(C_2\times S_3\), as asserted.

### 5.2. The octic at \((r,n)=(10,8)\)

Here the folded polynomial is
\[
f(w)=w^4+\frac{28}{5}w^3+6w^2+\frac43w+\frac1{33}.
\tag{10}
\]
The modular certificates at primes 7, 13 and 17 give, respectively, cycle
types \((4)\), \((2,1,1)\) and \((3,1)\). They prove that the folded
group is \(S_4\). Its discriminant is
\(2^{28}/(3\cdot5^4\cdot11^3)\), of square class 33, and its root
product is \(1/33\).

We prove directly that every pair product of distinct roots is a square in
the folded splitting field \(L\). Write the roots as \(a,b,c,d\), put
\(z=a+b\), and abbreviate
\[
B=28/5,\quad C=6,\quad D=4/3,\quad E=1/33,
\qquad t=-B-z,\quad T=t-z.
\]
Set
\[
V=-D-z(C-zt),\qquad Z=(C-zt)T-V.
\]
The coefficient identities in
\((w^2-zw+ab)(w^2-tw+cd)=f(w)\) give
\(ab=V/T\), \(cd=Z/T\), and
\[
h(z)=0,
\quad h(z)=z^6+\frac{84}{5}z^5+\frac{2652}{25}z^4
+\frac{38752}{125}z^3+\frac{115408}{275}z^2
+\frac{66752}{275}z+\frac{104128}{2475}.
\tag{11}
\]
Precisely, \(h=VZ-ET^2\). Also \(h\) and \(T\) are coprime, so
all denominators above are nonzero at the actual pair sums.

Define
\[
\begin{split}
P(z)={}&\frac{4425}{19456}z^5+\frac{37245}{9728}z^4
+\frac{2937}{128}z^3+\frac{345379}{6080}z^2\\
&+\frac{3285047}{66880}z+\frac{68935}{6688}.
\end{split}\tag{12}
\]
Direct polynomial division over \(\mathbb Q\) verifies
\[
P(z)^2T-Vt^2+4ET\equiv0\pmod{h(z)}.
\tag{13}
\]
Consequently
\[
P(a+b)^2=ab(c-d)^2,
\qquad
ab=\left(\frac{P(a+b)}{c-d}\right)^2\in L^2.
\tag{14}
\]
This holds for every pair of distinct roots. Hence the square-root kernel
over \(L\) is contained in the common-sign subgroup \(C_2\).

It is nontrivial. Indeed, for \(K=\mathbb Q(a)\), the extension \(L/K\)
has group \(S_3\) and only one quadratic intermediate field, namely
\(K(\sqrt{33})\). If \(a\) were square in \(L\), either \(a\) or
\(a/33\) would be square in \(K\). Taking norms to \(\mathbb Q\)
would make \(1/33\) a rational square, which it is not. Thus the full
group \(H\) has order 48 and sits in
\(C_2^4\rtimes S_4\), with kernel the central common sign.

This central extension does not split. If it split, there would be a
rational quadratic field \(\mathbb Q(\sqrt q)\), disjoint from \(L\),
such that the full field were \(L(\sqrt q)\). Then \(a/q\) would be
square in \(L\). The preceding quadratic-intermediate-field argument
would again force \(\operatorname N_{K/\mathbb Q}(a/q)
=1/(33q^4)\) to be square, a contradiction.

For completeness the small permutation-group identification is certified
by exhaustive exact arithmetic on the 384 signed permutations of four
pairs. Fix the quotient generators \((1234)\) and \((12)\). Enumerate
their 16 possible sign lifts each and close the resulting 256 generated
groups. Exactly 16 distinct subgroups have order 48. Eight split and eight
are nonsplit. Each set is a single conjugacy class in the signed permutation
group. A subgroup splits precisely when some choice of its two lifts
generates a group of order 24. The natural action of
\(\operatorname{GL}_2(\mathbb F_3)\) on its eight nonzero vectors gives
one of the nonsplit groups, with opposite vectors forming the four pairs.
This proves the octic entry of the signed-group table. The supplied verifier performs this
entire 256-case check and verifies the matrix action directly.

### 5.3. The degree-twelve residual at \((r,n)=(12,13)\)

Its folded polynomial is
\[
f(w)=w^6-78w^5-2145w^4-8580w^3-9009w^2-2574w-143.
\tag{15}
\]
We first give an exact upper certificate for its folded group.

Let \(H=\operatorname{PGL}_2(\mathbb F_5)\) act on
\(\{0,1,2,3,4,\infty\}\), with \(\infty\) labelled 5. It is
generated by \((01234)\) and \((05)(12)(34)\), the transformations
\(x\mapsto x+1\) and \(x\mapsto2/x\). In six indeterminates let
\[
J=\sum_{M\in\mathcal O}M,
\]
where \(\mathcal O\) is the union of the \(H\)-orbits of the monomials
\(x_0^2x_5^2x_1x_4\) and \(x_0^2x_5^2x_2x_3\), with duplicates
removed. There are 30 monomials, each with coefficient one. Its stabilizer
in \(S_6\) is exactly \(H\), as direct permutation of the monomial set
verifies. Representatives for its six conjugates are the identity and
\((0i)\), \(1\le i\le5\).

If \(w_0,\ldots,w_5\) are the roots of (15), form the six-value resolvent
\[
R(Z)=\prod_{\sigma\in S_6/H}\bigl(Z-J(w_{\sigma(0)},\ldots,w_{\sigma(5)})\bigr).
\]
Exact symmetric-polynomial arithmetic gives
\[
\begin{split}
R(Z)={}&Z^6-37039860Z^5+539225541438012Z^4\\
&-3942671653689312237408Z^3\\
&+15338164968073655312880193776Z^2\\
&-30265322161726791556160569383235392Z\\
&+23774753760068158618285790320146880274496.
\end{split}\tag{16}
\]
It is squarefree and has the rational root \(3537534\). Hence the six
invariant values are distinct, and the folded Galois group fixes one of
them. It is contained in a conjugate of \(H\).

The verifier recomputes (16) from the definition of \(J\), without a
Galois routine or a precomputed resolvent table. Here is its finite
arithmetic method. Expand \(J^k\) for \(1\le k\le6\), group monomials
by their exponent partitions, symmetrize over \(S_6\), and divide by
\(|H|=120\). The resulting power sums of the six invariant values are
evaluated using Newton sums of (15). For a partition with positive parts
\(e_1,\ldots,e_s\), the ordered distinct-index sum is evaluated by
\[
\sum_{\pi}\prod_{B\in\pi}
(-1)^{|B|-1}(|B|-1)!\,p_{\sum_{i\in B}e_i},
\tag{17}
\]
where \(\pi\) runs over set partitions of \(\{1,\ldots,s\}\) and
\(p_j=\sum_iw_i^j\). Dividing by multiplicity factorials gives the
monomial symmetric function. A final Newton recursion gives (16).
All operations are on integers or exact rational numbers.

The recorded factorizations of (15) at 7, 19 and 41 give cycles of lengths
6, 5 and 4. Thus the group order is divisible by 60. The group \(H\)
has order 120 and its unique subgroup of index two is
\(\operatorname{PSL}_2(\mathbb F_5)\cong A_5\), which has no element
of order six. It follows that the folded group is all of \(H\).
These elementary group facts are also checked in the same finite
permutation calculation.

Finally, reduction modulo 5 factors (15) as
\[
(w^3+w+1)(w^3+2w^2+4w+2).
\]
Both cubics are irreducible, their product is squarefree, and their root
norms have opposite quadratic characters. Cubing Frobenius therefore
fixes all six folded roots and changes exactly three signs on their square
roots. The group \(H\) is triply transitive, so conjugation supplies the
sign vectors of every three-element subset. Those vectors span
\(\mathbb F_2^6\) because their pairwise differences supply every two-coordinate
vector, and any one vector has odd weight. The square-root kernel is
therefore the full \(C_2^6\), proving the degree-twelve entry of the signed-group table.

### Exact replay

`verify_negative_gegenbauer_exceptions.py` verifies (9),
(11)–(14), every signed-permutation assertion used in Section 5.2, the
stabilizer and resolvent computation in Section 5.3, the rational root and
squarefreeness of (16), and the projective-line group facts. The [general checker](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_classifications)
separately checks all displayed modular factorizations.
