# Positive half-integral Gegenbauer polynomials under every power

## The arithmetic group on the residual roots {#gegenbauer-positive-power-groups-theorem}

Set \(G_{r,n}(X)=C_n^{(r+1/2)}(X)/X^{n\bmod 2}\). Multiplication
by a nonzero rational scalar has no effect on the answer. We give the
group over \(\mathbb Q\) of \(G_{r,n}(X^d)\) throughout
\[
1\le r\le13,\qquad n\ge2,\qquad d\ge1,
\]
including the simultaneous action when the residual splits. The
[shifted power theorem](gegenbauer-shifted-power-groups.html)
gives the full answer for \(G_{r,n}(2X^d\pm1)\) in the same range.
The same
formula in the ordinary case extends to \(r=0\) by the separate
[Legendre proof](legendre-unshifted-power-groups.html). For the
negative half-integral parameters the [endpoint identity](gegenbauer-negative-groups.html#endpoint-transfer)
transfers this entire calculation to \(n\ge 2r+2\) after shifting
the degree by \(2r\).

Write \(C_n^{(\lambda)}\) in the normalization of
[DLMF 18.12.4](https://dlmf.nist.gov/18.12.E4). By its finite expansion,
\(G_{r,n}(X^d)\) is proportional
to \(F_{r,n}(X^{2d})\), where \(m=\lfloor n/2\rfloor\),
\(\epsilon=n-2m\), and
\[
F_{r,n}(Y)=\sum_{k=0}^{m}
\frac{(-1)^k n!(r+1/2)_{n-k}}
 {4^k k!(n-2k)!(r+1/2)_n}Y^{m-k}.
\tag{1}
\]
The roots \(w_i\) of \(F_{r,n}\) are distinct and belong to \((0,1)\).
They are the squares of the opposite root pairs of \(C_n^{(r+1/2)}\).
For \(n=0,1\) the residuals are units. Put
\[
\Lambda=\frac{n!}{4^m m!(r+1/2+m+\epsilon)_m},
\qquad \mathcal D=\operatorname{disc}(F_{r,n}),\qquad e=2d.
\tag{2}
\]
Thus \(\Lambda\) is the product of the roots. The discriminant can be
calculated without a root computation from
\[
\begin{aligned}
\mathcal D&=
\binom{2m+r+\epsilon-1/2}{m}^{-2m+2}
\prod_{j=1}^m j^{j-2m+2}(j+r)^{j-1}\\
&\qquad{}\times\prod_{j=1}^m
(j+\epsilon-1/2)^{j-1}
(m+j+r+\epsilon-1/2)^{m-j}.
\end{aligned}
\tag{3}
\]
Up to normalization, the folded polynomial is
\(P_m^{(r,\epsilon-1/2)}(2Y-1)\) by the [Jacobi quadratic
transformations](https://dlmf.nist.gov/18.7). Its leading coefficient
before making it monic is \(\binom{2m+r+\epsilon-1/2}{m}\).
Changing variables and dividing by this coefficient in the Jacobi
discriminant formula gives (3). See
[DLMF 18.16.19](https://dlmf.nist.gov/18.16.E19).
For a positive rational \(a\), write \(D(a)\) for its fundamental
quadratic discriminant, taking \(D(a)=1\) for a square. If \(D(a)\mid e\),
write \(\chi_a(h)=(D(a)/h)\) for the Kronecker character on \(U_e=(\mathbb Z/e\mathbb Z)^\times\).

### Factorization at a glance

The [all-power factorization](gegenbauer-fourteen-positive-shapes.html#ffi-thm-gegenbauer-fourteen)
has five reducible original residuals. The only further reducible case is
\((r,n)=(12,2)\) with \(3\mid d\). The table indicates where to find
the actions on all the roots, including the two irreducible cases with
exceptional cyclic fields.

| Parameters \((r,n)\) | Group calculation |
|---|---|
| \((2,7)\), \((3,5)\) | [Cyclic cubic and cyclic quartic](#cyclic-folds) |
| \((10,4)\) | [Two rational folded roots](#split-quadratic) |
| \((5,9)\) | [A rational root and an irreducible cubic](#split-quartic) |
| \(n=2,3\) | [All linear folds](#linear-folds), including the base exceptions \((3,2),(11,2),(11,3)\) |
| All remaining cases | [Norm and discriminant](#ordinary-folds) |

In particular, for \(\lambda=5/2\) every power in every degree
\(n\ge2\) is irreducible. For \(\lambda=7/2\) the sole exception
is \(n=2\), with factors \(3X^d-1\) and \(3X^d+1\).

## 1. The ordinary group formula {#ordinary-folds}

The following prescription applies whenever \(m\ge2\), except at
\[
(r,n)=(2,7),(3,5),(5,9),(10,4).
\tag{4}
\]
Label the roots \(w_i^{1/e}\zeta_e^j\), taking the positive
real \(e\)-th roots. The group consists exactly of
\[
(i,j)\longmapsto(\sigma(i),hj+u_i),\qquad
\sigma\in S_m,\ h\in U_e,\ u_i\in\mathbb Z/e\mathbb Z,
\tag{5}
\]
subject to the rules below.

- If \(D(\Lambda)\mid e\), require
  \( (-1)^{\sum_i u_i}=\chi_\Lambda(h)\).
- If \(D(\mathcal D)\mid e\), require
  \(\operatorname{sgn}\sigma=\chi_{\mathcal D}(h)\).
- Otherwise, if \(D(\mathcal D\Lambda)\mid e\), require
  \(\operatorname{sgn}\sigma=(-1)^{\sum_i u_i}\chi_{\mathcal D\Lambda}(h)\).

The last two bullets are alternatives. There is no corresponding
constraint when its stated divisibility condition fails. If \(a=2\)
when the first bullet applies and \(a=1\) otherwise, and \(b=2\) when
either discriminant bullet applies and \(b=1\) otherwise, the order is
\[
|G|=\frac{m!e^m\varphi(e)}{ab}.
\tag{6}
\]
Every polynomial covered by this ordinary formula is irreducible.

## 2. The cyclic cubic and cyclic quartic exceptions {#cyclic-folds}

### 2.1 The cyclic cubic at \((r,n)=(2,7)\)

Use (5), replacing \(S_m\) by the cyclic permutation group \(C_3\).
Retain its norm constraint. The discriminant conditions are replaced
by a cubic character. If \(91\mid e\), the permutation on indices
\(i\in\mathbb Z/3\mathbb Z\) is
\[
i\longmapsto i+\log_3(h\bmod7)+\log_2(h\bmod13)\pmod3.
\tag{7}
\]
Here \(3\) and \(2\) generate the unit groups modulo \(7\) and
\(13\), respectively. If \(91\nmid e\), it is unrestricted in \(C_3\). Its order is
\(3e^3\varphi(e)/(ab)\), where \(a\) is the norm factor in Section 1
and \(b=3\) when \(91\mid e\), otherwise \(b=1\).
The field has conductor 91. The defining polynomial, ramification and
character orientation are established in [Section 7](#cyclic-fields).

### 2.2 The cyclic quartic at \((r,n)=(3,5)\)

Here
\[
F_{3,5}(Y)=Y^2-\frac23Y+\frac1{13},\qquad
w_\pm=\frac{13\pm2\sqrt{13}}{39}.
\tag{8}
\]
Begin with (5) and the constraints in Section 1. If \(39\mid e\),
impose also
\[
u_0\equiv\lfloor\theta(h)/2\rfloor\pmod2,
\qquad
u_1\equiv\lfloor(\theta(h)+1)/2\rfloor\pmod2,
\tag{9}
\]
where
\[
\begin{aligned}
\theta(h)&=\log_2(h\bmod13)+2\epsilon_3(h)\pmod4,\\
\epsilon_3(h)&=\begin{cases}
0,&h\equiv1\pmod3,\\
1,&h\equiv-1\pmod3.
\end{cases}
\end{aligned}
\tag{10}
\]
Order the positive square roots so that \(\theta=1\) sends the first
to the second. The exact orders are
\[
e^2\varphi(e),\quad e^2\varphi(e)/2,\quad e^2\varphi(e)/4
\tag{11}
\]
according as \(13\nmid e\), \(13\mid e\) but \(39\nmid e\), or
\(39\mid e\). The explicit cyclic quartic field of conductor 39,
including an integral order of discriminant \(3^2 13^3\), is proved in
[Section 7](#cyclic-fields). Both exceptions (7) and (8) remain
irreducible under every input power.

## 3. The split quadratic at \((r,n)=(10,4)\) {#split-quadratic}

The complete irreducible factorization is proportional to
\[
(5X^e-1)(45X^e-1).
\tag{12}
\]
Put \(a=5^{-1/e}\) and \(b=3^{-1/d}\). The two root sets are
\(a\mu_e\) and \(ab\mu_e\), so the splitting field is
\[
K=\mathbb Q(\mu_e,a,b).
\tag{13}
\]
Its exact group is indexed by \(h\in U_e\), \(u\in\mathbb Z/e\),
\(v\in\mathbb Z/d\), with actions on the two sets
\[
(0,j)\longmapsto(0,hj+u),\qquad
(1,j)\longmapsto(1,hj+u+2v).
\tag{14}
\]
If \(5\mid e\), require \((-1)^u=\chi_5(h)\).
If \(2\mid d\) and \(12\mid e\), require
\((-1)^v=\chi_3(h)\). These are all the constraints. Thus
\[
|G|=\frac{ed\varphi(e)}{2^{[5\mid e]+[12\mid e]}}.
\tag{15}
\]
The prime valuations at three and five are independent. In an abelian
field a positive rational radical of degree greater than two is
impossible. The only potential quadratic classes are therefore three,
five and fifteen, whose conductors are 12, 5 and 60. The product
conductor 60 gives no extra condition beyond the two displayed ones.
This proves the exact degree and group (14), including the interaction
between the two factors. Each factor in (12) is irreducible by its
primitive rational root norm.

## 4. A linear factor and a cubic at \((r,n)=(5,9)\) {#split-quartic}

The complete irreducible factorization is proportional to
\[
(5X^e-1)(345X^{3e}-391X^{2e}+115X^e-5).
\tag{16}
\]
Write
\[
f(Y)=Y^3-\frac{17}{15}Y^2+\frac13Y-\frac1{69},
\qquad \gamma=\frac15.
\tag{17}
\]
The cubic has group \(S_3\), root norm \(\lambda=1/69\), and
\[
\operatorname{disc}(f)=\frac{16384}{5356125}
\equiv5\pmod{\mathbb Q^{\times2}}.
\tag{18}
\]
Label its three positive roots \(w_i\), and label the roots of (16) by
\((i,j)\) for \(i=1,2,3\), and by \((0,j)\) for the rational-root
factor. The exact group is
\[
\begin{aligned}
(i,j)&\longmapsto(\sigma(i),hj+u_i),\quad i=1,2,3,\\
(0,j)&\longmapsto(0,hj+t),
\end{aligned}
\tag{19}
\]
where \(h\in U_e\), \(u_i,t\in\mathbb Z/e\), \(\sigma\in S_3\),
and
\[
\operatorname{sgn}\sigma=(-1)^t.
\tag{20}
\]
If \(69\mid e\), impose
\( (-1)^{u_1+u_2+u_3}=\chi_{69}(h)\).
If \(5\mid e\), impose \((-1)^t=\chi_5(h)\).
There are no other constraints. In particular
\[
|G|=\frac{3e^4\varphi(e)}{2^{[69\mid e]+[5\mid e]}}.
\tag{21}
\]
The [joint splitting-field calculation](#joint-fields) proves the relative radical degree in this formula.

## 5. All linear folds {#linear-folds}

For \(n=2,3\), the folded root is respectively
\[
w=\frac1{2r+3},\qquad w=\frac3{2r+5}.
\tag{22}
\]
Write \(w=q^a\), where \(q>0\) has primitive rational valuation
vector and \(a\ge1\). Apart from the four entries below, \(a=1\).
\[
\begin{array}{c|c|c|c}
(r,n)&w&q&a\\\hline
(3,2)&1/9&1/3&2\\
(11,2)&1/25&1/5&2\\
(11,3)&1/9&1/3&2\\
(12,2)&1/27&1/3&3.
\end{array}
\tag{23}
\]
Put \(g=(e,a)\), \(E=e/g\). The splitting field is
\(\mathbb Q(\mu_e,q^{1/E})\). The exact action on the \(e\) roots is
\[
j\longmapsto hj+a k\pmod e,
\qquad h\in U_e,\quad k\in\mathbb Z/E,
\tag{24}
\]
with the sole condition
\[
(-1)^k=\chi_q(h)
\quad\text{if }2\mid E\text{ and }D(q)\mid e.
\tag{25}
\]
Its order is \(E\varphi(e)\), divided by two exactly when (25) applies.

When \(a=1\), or \(a=3\) and \(3\nmid d\), the binomial is
irreducible. For \(a=2\), its complete irreducible factors are
\(X^d-q\) and \(X^d+q\). At \((r,n)=(12,2)\) with \(d=3k\),
the complete irreducible factors are proportional to
\[
(3X^{2k}-1)(9X^{4k}+3X^{2k}+1).
\tag{26}
\]
The orbits of (24) correspond to these factors. The residue classes zero and
nonzero modulo three give the two factors in (26). Indeed the distinguished radical is \((q^{1/E})^{a/g}\), and \(\gcd(a/g,E)=1\).
Its translates by \(\mu_e\) generate the stated field. The
[rational-radical calculation](positive-root-radical-groups.html#rational-radicals)
gives (24)–(25), with the factor \(a\) in (24) coming from
\(\zeta_E=\zeta_e^g\). The explicit orbits also follow from the
factorization theorem cited above. Degrees zero and one before
parity removal leave a unit.

## 6. The group on the squares and its local witnesses {#pair-groups}

### 6.1. The original permutation of the pairs

The group of \(F_{r,n}\) over \(\mathbb Q\) is \(S_m\), with
exactly three exceptions. At \((2,7)\) it is \(C_3\). At \((5,9)\)
it fixes one rational root and is \(S_3\) on the other three, by
(17)–(18) and cubic irreducibility. At \((10,4)\) both roots are rational.
For all other pairs, transitivity follows from [Theorem 10.1](gegenbauer-fourteen-positive-shapes.html#ffi-thm-gegenbauer-fourteen),
since irreducibility of the parity residual implies irreducibility
of the fold and the other split residuals have linear folds.

To produce a single cycle, let
\[
n+2r<q\le 2n+2r,\qquad q\ \text{prime},\qquad
j=\frac{2n+2r+1-q}{2}.
\tag{27}
\]
This local argument works for every integer \(r\ge0\), including the
Legendre parameter. Write \(s=q-n-2r-1=n-2j\). The Jacobi
expression
\[
P_n^{(r,r)}(X)=\binom{n+r}{n}
  \sum_{b=0}^{n}\frac{(-n)_b(n+2r+1)_b}{(r+1)_b\,b!}
          \left(\frac{1-X}{2}\right)^b
\]
is proportional to the Gegenbauer polynomial in question. Its binomial
and all denominators are \(q\)-units. Since
\(-n\equiv s+2r+1\) and \(n+2r+1\equiv-s\bmod q\),
the polynomial reduces to a nonzero multiple of \(P_s^{(r,r)}\).
The coefficient at degree \(n\) has valuation one since
\((n+2r+1)_n\) contains \(q\) exactly once.

The endpoint values of the reduced polynomial are nonzero by \(s+r<q\).
At a multiple root away from the endpoints, the Jacobi equation
\[
(1-X^2)y''-(2r+2)Xy'+s(s+2r+1)y=0
\]
and its derivatives force all derivatives to vanish, impossible in
degree \(s<q\). Parity therefore makes the central root simple if
present, and the folded roots of the reduced polynomial are nonzero
and distinct. After removing the central factor and folding, the
Newton polygon has a rising edge of width \(j\) and height one and
all other roots reduce to simple units. The \(j\) remaining roots
have valuation \(-1/j\). After adjoining \(q^{1/j}\) and multiplying
the variable by its inverse, the edge equation is a binomial with
distinct nonzero roots because \(q>n\). Hensel lifting over the
maximal unramified field shows the ramification index is exactly \(j\).
Inertia acts by a single \(j\)-cycle and fixes every other root.

Put \(P=n+2r+1+\epsilon\). For \(P\ge2^{20}\), the
[prime-interval proof](centered-hahn-full-groups.html#prime-interval)
gives primes \(q=P+2k\) with \(3\le k<m/2\) such that the set of
\(k\)'s has gcd one and both parities. Thus the lengths \(m-k\)
rule out all proper block sizes by the [block test](centered-hahn-full-groups.html#block-test).
One of these cycles is odd as a permutation, and every one fixes at
least three points. [Jones, Corollary 1.3](https://arxiv.org/pdf/1209.5169)
gives \(A_m\)-containment, hence \(S_m\). The cited theorem uses
the classification of finite simple groups.

Below this threshold the same prime sieve has \(321\) exceptions
in \(1\le r\le13\). The file `gegenbauer_band_group_certificates.json`
completes these with \(38\) modular factorizations and exact
discriminants. In a squarefree reduction, a cycle of length coprime
to each other cycle length can be isolated by a power of Frobenius.
The checker `verify_gegenbauer_band_groups.py` obtains the pair groups
from the resulting single cycles together with the cycles (27), the
block test and the discriminants. A primitive group containing a
transposition is symmetric. In degrees four or five a transitive
group containing a three-cycle contains the alternating group. In
degree four its order is divisible by twelve. In degree five its
intersection with \(A_5\) has order divisible by fifteen, and orders
fifteen and thirty are impossible by Sylow's theorems and simplicity.
In degrees at most three transitivity and the discriminant suffice.
The only square discriminant among the irreducible folds of degree at
least two is \((224/3757)^2\) at \((2,7)\).

### 6.2. The radical witnesses

When \(0<j<m\) in (27), the normalized valuation vector has exactly
\(j\) entries \(-1\) and the others zero. In particular
\(v_q(\Lambda)=-1\), and the [local criterion](positive-root-radical-groups.html#relation-witnesses)
gives diagonal relations only for every prime exponent when \(m\ge3\).
The prime sieve and the same finite checker show that every fold
without such a prime has \(m\le3\).

For the four cubic folds lacking (27), the exact norms and mixed Newton
data are
\[
\begin{array}{c|c|c|c}
(r,n)&\Lambda&q&\text{slopes}\\\hline
(7,7)&7/1035&3&0,2\\
(8,6)&1/1035&3&0,2\\
(11,7)&1/341&5&-1/2,1\\
(12,6)&1/2387&7&0,1.
\end{array}
\tag{28}
\]
The norms are primitive. Splitting ramification divides six, so these
mixed slopes supply a nonconstant valuation modulo every prime \(p>3\).
For \(p=2,3\), the eight exact Frobenius certificates in
`gegenbauer_band_radical_certificates.json` give nonconstant phase
vectors. They use good primes at most 43. By the [Frobenius calculation](positive-root-radical-groups.html#relation-witnesses), for a monic factor \(g\) of degree \(f\), its actual root norm is
\((-1)^f g(0)\), and the phase is this norm to the power
\((q-1)D/(pf)\), where \(D\) is the lcm of the factor degrees.
Here no root scaling is used.

For all 26 quadratic folds \(n=4,5\), the same data file gives mixed
Newton valuations of the ratio of the two roots. The gcd of the recorded
nonzero differences is a power of two, namely 1, 2 or 4. Hence no ratio
is an odd-prime power in the quadratic splitting field. Except for
(8) and the split fold (12), the norm is primitive and nonsquare, and
its squareclass differs from that of the discriminant. Thus the square
composition is irreducible with totally real \(D_4\) splitting field.
Thus the ordinary quadratic case of the [positive-root theorem](positive-root-radical-groups.html#positive-root-radical-groups-theorem) applies.

The independent verifier
`verify_gegenbauer_band_radical_certificates.py` uses only the standard
library. It recomputes every coefficient and Newton hull, the ratio
valuation gcds, the eight Frobenius phase records, all sixteen finite
factors, their products, their irreducibility and squarefreeness. For clarity, in either parity the required quadratic norm and
discriminant square-class tests can be reproduced directly from
\[
\begin{array}{c|c|c}
 n&\Lambda&\mathcal D\\\hline
 4 & 3/((2r+5)(2r+7))& \displaystyle\frac{48(r+2)}{(2r+5)(2r+7)^2}\\
 5 &15/((2r+7)(2r+9))&\displaystyle\frac{80(r+2)}{(2r+7)(2r+9)^2}
\end{array}
\]
by reducing each rational number to lowest terms and testing the
numerator and denominator for exact squares.

### 6.3. Conclusion of the ordinary calculation

The preceding checks verify the [positive-root radical theorem](positive-root-radical-groups.html#positive-root-radical-groups-theorem)
with root product \(\Lambda\) and \(M=e=2d\) for every ordinary fold.
The kernel over the compositum of the folded splitting field with
\(\mathbb Q(\mu_e,\Lambda^{1/e})\) is therefore the full subgroup of
translations of sum zero. In particular its order is \(e^{m-1}\), and
the character conditions in Section 1 are sufficient. The same theorem
gives the action at \((2,7)\) once the conductor is known. The exceptional
quadratic \((3,5)\) needs a separate square-class calculation.

## 7. The two cyclic fields {#cyclic-fields}

### 7.1. Conductor ninety-one

The exceptional folded cubic is
\[
F_{2,7}(Y)=Y^3-\frac{21}{17}Y^2+\frac7{17}Y-\frac7{221},
\qquad
\operatorname{disc}F_{2,7}=
\left(\frac{224}{13\cdot17^2}\right)^2.
\tag{29}
\]
It is irreducible, so its group is cyclic of order three. At seven it is Eisenstein. At thirteen its root valuations are all \(-1/3\), so thirteen also ramifies. At seventeen, (27) gives \(j=1\), hence no ramification. Two cannot ramify in a cyclic cubic extension of \(\mathbb Q\), by the [tame-inertia argument for the Laguerre cubic](laguerre-third-quarter-groups.html#laguerre-tame-prime). Every other prime is excluded by the displayed coefficients and discriminant. Thus its conductor is exactly \(7\cdot13=91\).

The two possible cubic characters of exact conductor ninety-one are
\[
\log_3(h\bmod7)\pm\log_2(h\bmod13)\pmod3.
\tag{30}
\]
After replacing \(Y\) by \(Z/17\) and clearing the denominator, a defining polynomial is
\[
13Z^3-273Z^2+1547Z-2023.
\tag{31}
\]
Modulo eleven its monic reduction is \(Z^3+Z^2-2Z-5\), which has no root in \(\mathbb F_{11}\) and is therefore irreducible. Both discrete logarithms at eleven equal one modulo three. The plus character is nonzero, whereas the minus character would split eleven. This proves (7) with no unspecified cubic field.

### 7.2. Conductor thirty-nine

In (8), let \(L=\mathbb Q(\sqrt{13})\), \(\beta_i=\sqrt{w_i}>0\), and \(T=\mathbb Q(\beta_0,\beta_1)\). Their product is \(1/\sqrt{13}\in L\). The quartic \(F_{3,5}(X^2)\) is irreducible, and its splitting field is cyclic of order four. In fact, a conjugation of \(L\) must send \(\beta_0\) to one of \(\pm\beta_1\), and then sends \(\beta_1\) to the opposite sign of \(\beta_0\). In particular its square is the simultaneous sign change.

A fully explicit integral order certifies the only potentially troublesome prime two. Put
\[
\beta=3\sqrt{13}\sqrt{w_+},
\qquad \beta^2=39+6\sqrt{13},
\qquad \beta^4-78\beta^2+1053=0.
\tag{32}
\]
An order in \(T\) has basis
\[
b_0=1,\quad b_1=(1+\beta)/2,\quad
b_2=(3+\beta^2)/12,\quad
b_3=(\beta^3+3\beta^2+3\beta+9)/72.
\tag{33}
\]
Their multiplication table is
\[
\begin{aligned}
b_1^2&=-1+b_1+3b_2,&
b_1b_2&=-b_2+3b_3,\\
b_1b_3&=-9+6b_2+2b_3,&
b_2^2&=-9+7b_2,\\
b_2b_3&=-3-3b_1+7b_3,&
b_3^2&=-21-3b_1+11b_2+7b_3.
\end{aligned}
\tag{34}
\]
Its discriminant is \(19773=3^2\cdot13^3\), so two is unramified and no prime other than three and thirteen can ramify. At three, the two roots \(w_i\) have valuations \(1,-1\) in the split quadratic field \(L\), and taking their square roots ramifies. At thirteen the \(w_i\) have normalized valuation \(-1\) in the ramified quadratic field, so \(T/\mathbb Q\) has ramification index four. Both primes are tame. The conductor is therefore exactly \(39\), and the unique even quartic character with that conductor, up to inversion, is (10). This proves the field and character used in (9).

The same valuations at three show that
\[
\frac{w_+}{w_-}=\left(\frac{2+\sqrt{13}}3\right)^2
\tag{35}
\]
is not a proper odd-prime power. Consequently the odd-primary Kummer part is still exactly the norm kernel. For the two-primary part, put \(E=L\mathbb Q(\mu_e,\Lambda^{1/e})\), \(\Lambda=1/13\). If an individual \(w_i\) becomes a square in \(E\), normality puts the whole cyclic quartic \(T\) in \(E\). Since \(T\) is abelian and the maximal abelian part of \(E\) is \(\mathbb Q(\mu_e,\sqrt{13})\), this happens precisely when \(T\subseteq\mathbb Q(\mu_e)\), equivalently \(39\mid e\). The equivalence uses the fact that a cyclic quartic field has exactly one quadratic subfield, here already \(L\).

When \(39\mid e\), the roots become squares but not fourth powers in \(E\). Indeed \(F=\mathbb Q(\mu_e)\) is abelian and contains \(T\). The only possible new quadratic class after adjoining the norm radical is \(\sqrt\Lambda\). If either \(\beta_i=\sqrt{w_i}\) or \(-\beta_i\) became a square, it would be \((\sqrt\Lambda)^t\gamma^2\), \(t\in\{0,1\}\), \(\gamma\in F\). The automorphism of \(T/L\) changes the sign of \(\beta_i\) and fixes \(\sqrt\Lambda\). Hence \(\pm\beta_i/(\sqrt\Lambda)^t\) has conjugates of both signs. It cannot be a square in an abelian field, since a square root of its positive conjugate would be real with all conjugates real. Since \(w_0w_1=\Lambda\) is an \(e\)-th power in \(E\), the two-root Kummer module is cyclic. An individual root square but not fourth power has two-primary order exactly half the unrestricted order. Saturation therefore handles every higher power of two, and the Kummer kernel loses exactly one factor of two.

Take \(\gamma_i=w_i^{1/e}>0\) with the ordering specified after (10). The identity \(\gamma_i^{e/2}=\beta_i\) forces the two phase parities in (9), according to the cyclic quartic action. Their product is already constrained by the norm rule in Section 1, so exactly one new independent relation is imposed. This proves (9)–(11). The order and discriminant computation is checked independently by `verify_quartic_conductor39.py`.

## 8. Proof of the joint group for the linear and cubic factors {#joint-fields}

Let \(L\) split the cubic (17), let \(F=L\mathbb Q(\mu_e)\), and put
\[
K=\mathbb Q(\mu_e,\lambda^{1/e},\gamma^{1/e}),
\quad E=LK,\quad \lambda=1/69,\quad\gamma=1/5.
\tag{36}
\]
At the prime three the cubic Newton polygon has a horizontal edge of
width two at height \(-1\), followed by an edge of width one and height
one. The unit-root quadratic after scaling has nonzero discriminant
modulo three. Hence \(L\) is unramified there and the root valuations
are a permutation of \((-1,0,0)\). Their conjugates show that all three
cubic root classes are independent modulo every prime in \(L\).
The [cyclotomic descent argument](positive-root-radical-groups.html#cyclotomic-descent) shows that over \(F\)
every prime relation among them is diagonal.

We must check that adjoining both rational radicals in (36) does not
destroy the augmentation. The positive rationals \(\lambda,\gamma\)
have a saturated independent valuation lattice, using the primes three
and five. Every nontrivial odd-prime radical of a product
\(\lambda^a\gamma^b\) is excluded from \(F\) by total reality and
the abelian-radical lemma. A fourth root of such a product, when the
product is nonsquare rational, is excluded because its \(D_4\)
splitting group cannot be a quotient of a group whose commutator is
\(C_3\). Thus the relation module for these two rational generators
over \(F\) has exponent at most two.

Make an integral change of basis among the two generators, lifting a
basis change modulo two. In that basis some generators are squares in
\(F\), none has an additional fourth root there, and the others are
nonsquares. It follows directly from Kummer duality that every class that becomes a \(p\)-th power in
\(E/F\), for an odd prime \(p\), is generated
by rational products of \(\lambda,\gamma\). At two, the new square
classes are generated by rational products and, when \(4\mid e\),
positive square roots of rational products already in \(F\).

Suppose \(\prod_i w_i^{a_i}\) becomes a \(p\)-th power in \(E\).
Compare its class with its conjugate under any transposition of the
three roots. The rational classes just listed are fixed. Their positive
square roots change at most by a sign, which is a square whenever this
extra possibility occurs because \(\mu_4\subset F\). Therefore
\(a-\sigma a\) is a relation over \(F\), hence diagonal. Its fixed
third coordinate is zero, so it is zero. All three exponents are equal.
The norm \(\lambda\) is already an \(e\)-th power in \(E\), and the
usual prime-power induction proves
\[
\operatorname{Gal}\bigl(E(w_1^{1/e},w_2^{1/e},w_3^{1/e})/E\bigr)
=\{(u_1,u_2,u_3):u_1+u_2+u_3=0\},
\tag{37}
\]
of order \(e^2\).

For completeness the rational-radical quotient is explicit. Over
\(\mathbb Q(\mu_e)\), the only relations between the two independent
positive rationals are quadratic. Their squareclasses are 69, 5 and
345, with conductors 69, 5 and 345. Since 345 is the lcm of 69 and 5,
its condition is already implied by the first two. Hence
\[
[K:\mathbb Q]
=\frac{e^2\varphi(e)}{2^{[69\mid e]+[5\mid e]}}.
\tag{38}
\]
Every totally real normal subfield of this multiradical field is
abelian. Indeed write automorphisms as \((v,h)\) on the independent
positive radicals. Complex conjugation is \((0,-1)\). Its commutator
with \((v,h)\) is the translation \(-2v\), and every general
commutator is a sum of integer multiples of such translations. Killing
complex conjugation and its conjugates therefore kills the derived
group. This proves the assertion without a hidden disjointness
assumption.

The totally real \(S_3\) field \(L\) consequently intersects \(K\)
in its unique quadratic field \(\mathbb Q(\sqrt5)\), which is indeed
present because \(e\) is even and \(\gamma^{1/2}=1/\sqrt5\).
The compatibility on this field is precisely (20). The two remaining
quadratic character conditions come from (38). Combining the quotient
with the full kernel (37) gives (21) and proves that every tuple (19)
occurs. The primitive norms \(\gamma\) and \(\lambda\) prove that
the two factors in (16) are individually irreducible for every \(d\).

The [negative half-integral theorem](gegenbauer-negative-groups.html)
transfers these formulas after removing the exact endpoint multiplicity.
The [certificate guide](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_classifications)
describes the finite checks for the groups on root squares, the
conductor, and the radical witnesses.
