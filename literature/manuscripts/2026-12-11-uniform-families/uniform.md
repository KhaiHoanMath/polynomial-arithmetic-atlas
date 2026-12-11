---
title: "Further complete polynomial families and uniform irreducibility methods"
subtitle: "The integral Laguerre band to 1806, necklace levels, fixed orthogonal shapes, and rational substitutions"
date: "11 December 2026"
fontsize: 11pt
mainfont: DejaVu Serif
sansfont: DejaVu Sans
monofont: DejaVu Sans Mono
geometry: margin=0.95in
colorlinks: true
toc: true
toc-depth: 2
header-includes:
  - \usepackage{xurl}
  - \usepackage{amsmath,amssymb,mathtools}
  - \setlength{\emergencystretch}{3em}
  - \newcommand{\Disc}{\operatorname{Disc}}
  - \newcommand{\Res}{\operatorname{Res}}
  - \makeatletter\renewcommand{\@pnumwidth}{2.7em}\renewcommand{\@tocrmarg}{3.7em}\makeatother
---

# Results and precise scope

This report gives complete proofs for further families in the
[Polynomial Arithmetic Atlas](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html),
compared with the earlier 88-page report and the 103-page report described
in the supplied attachment. The live catalogue consulted in this round
contains 540 entries. The results below add numerical parameter ranges,
fixed-parameter theorems, and composition statements beyond those reports.
Existing base theorems retain their attribution.

Every statement has a specified coefficient field and covers every index
in its displayed family. Where a family necessarily contains reducible
members, their complete exceptional list and factorization are given.
The arithmetic Laguerre theorem uses finite exact certificates after a
proved reduction of the unbounded degree; the other principal arguments
are uniform algebraic proofs. Numerical experiments are used only to
check formulas and do not establish any infinite assertion.

A polynomial is called **strongly irreducible** here if its substitution
\(X\mapsto X^d\) is irreducible for every integer \(d\geq1\). A result
over \(\mathbb C(t)\) leaves \(t\) indeterminate. It does not imply the
same assertion after \(t\) is assigned every numerical value. Every
polynomial or rational substitution in a function-field theorem has
coefficients independent of the displayed free family parameters.

## A. A complete arithmetic Laguerre classification

Put
\[
P_{n,a}(X)=(-1)^n n!L_n^{(a)}(X).
\]
For every \(n\geq1\) and every integer \(0\leq a\leq1806\),
\(P_{n,a}\) is irreducible over \(\mathbb Q\), except exactly
\[
\boxed{n=2,\quad a=t^2-2,\quad 2\leq t\leq42,}
\]
and
\[
\boxed{(n,a)=(4,5),(4,23).}
\]
Every exceptional factor is explicitly displayed in the proof. Every
nonexceptional polynomial of degree at least two, and every irreducible
factor in the exceptional list, remains irreducible after every power
substitution.

In particular, the set
\[
\mathcal A_{\rm new}=
\{1001,1002,\ldots,1806\}
\setminus\{t^2-2:32\leq t\leq42\}
\]
has **795 members**, and for each fixed \(a\in\mathcal A_{\rm new}\),
the entire sequence \(L_n^{(a)}\), \(n\geq1\), is irreducible.
For \(n\geq2\), all its power substitutions are also irreducible.
These parameter values lie beyond the range through 1000 stated in
Das--Dutta--Laishram--Nair's October 2026 preprint. Within the complete
band through 1806 there are 1765 fixed parameter sequences with no
exceptional degree; 1721 of them lie above the preceding reports' band
through 50.

The proof is independent of the new preprint's internal lemmas. It uses
the published Laishram--Shorey theorems and Lehmer's exhaustive bound for
consecutive 41-smooth integers, together with explicit local arguments
proved here. The final finite proof covers 2,007,108 small-factor
candidates, 123,203 initial linear-factor candidates, and 295,970
shifted prime blocks. The independent replay has no unresolved case.

The negative band is complete as well. For \(1\leq m\leq1806\),
\[
P_{n,-m}=X^mP_{n-m,m}\qquad(n\geq m),
\]
while every \(P_{n,-m}\) with \(1\leq n<m\) is irreducible.
The finite triangle needed for the latter assertion contains exactly
1,628,110 cases; all are settled by exact certificates and five explicit
final checks. Thus every integral parameter in \([-1806,1806]\) and
every degree has a complete factorization, including the forced zero
multiplicity and all exceptional residuals.

The same theorem gives complete families of rectangular rook polynomials
and complete-bipartite matching polynomials for every offset
\(0\leq a\leq1806\). Their exact changes of variable and their
degree-one binomial boundaries are included in the arithmetic chapter.

## B. Necklace levels in all indices and all allowed compositions

Write
\[
P_N(X)=\sum_{d\mid N}\mu(d)X^{N/d}
\]
for the integral necklace numerator. This notation is independent of the
Laguerre notation in the preceding section.

For **every** \(N\geq2\), every \(e\geq0\), and either sign,
\[
\boxed{P_N(X^{2^e})\pm1\text{ is irreducible over }\mathbb Q.}
\]
More generally, for every integer \(C\) coprime to \(N\), the polynomial
\(P_N(X^u)-C\) is irreducible whenever every prime divisor of \(u\)
divides \(2N\).

There is also a strong irreducibility theorem for many nonunit levels.
For a nonzero integer \(C\) with \(|C|>1\), put
\[
h(C)=\gcd\{v_p(|C|):p\mid C\}.
\]
If
\[
\boxed{N\geq2,\qquad \gcd(N,C)=1,\qquad
\operatorname{rad}(h(C))\mid\operatorname{rad}(2N),}
\]
then
\[
\boxed{P_N(X^u)-C\text{ is irreducible for every }u\geq1.}
\]
In particular, for every prime \(q\nmid N\), every \(e\geq0\), and
every \(u\geq1\), both \(P_N(X^u)\pm q^{2^e}\) are irreducible.
Taking \(q=2\) gives every odd index, with no size restriction.

For levels \(q^{2^e}\), the coprimality condition can be replaced by
\(q^{2^e}\geq2^{\omega(N)}\), for every index, with exactly the
two dyadic exception classes and their fully irreducible factorizations
specified in the proof. The report also gives a complete classification
at every prime-power index and these levels without the size condition.
At ternary indices the level exponent can be any \(2^a3^b\), for every
prime defining the level.

The proof combines the classical integer-matrix trace congruences with
a coefficient-gap obstruction to squares in necklace root fields,
norms, and Capelli's theorem. Each ingredient needed for the new
deductions is stated and proved in the necklace chapter.

## C. A complete symmetric-matrix-pencil criterion

Let \(k\subset\mathbb R\) be a number field, let \(n\geq2\), and
let \(L,K\) be real symmetric matrices such that
\[
F(T,Y)=\det(YI-TL-K)\in k[T,Y].
\]
Suppose the characteristic polynomial of \(L\) is irreducible over
\(k\) and its Galois group acts primitively on its roots. Then, for
every nonconstant polynomial \(G\in\mathbb C[X]\),
\[
\boxed{F(T,G(X))\text{ is irreducible over }\mathbb C(T)
\quad\Longleftrightarrow\quad [L,K]\ne0.}
\]
If the matrices commute, the report instead gives the complete
factorization into the \(n\) distinct irreducible factors
\(G(X)-\lambda_jT-\mu_j\).

This criterion uses arithmetic information on the leading homogeneous
form to prove geometric irreducibility of a plane curve. A hypothetical
factorization gives an invariant partition of the leading slopes;
primitivity allows only one factor or affine linear factors. Real
symmetry and a trace-of-square identity rule out the latter exactly when
the matrices do not commute. A split place at infinity then handles
every polynomial substitution.

A second complete criterion treats nonsymmetric pencils. Let \(L\)
be positive definite and symmetric, let \(M\) be symmetric, and put
\[
K=\theta LM+(1-\theta)ML+\kappa I,
\qquad 0\le\theta\le1.
\]
Under the same arithmetic leading-polynomial hypothesis and coefficient
field condition, every polynomial pullback of
\(\det(YI-TL-K)\) is irreducible if and only if \([L,M]\ne0\).
The proof uses strictly positive products \(K_{ij}K_{ji}\) in an
orthonormal eigenbasis of \(L\). This gives the infinite fixed-pair
families below.

## D. Infinite fixed-pair families on fifty-seven sum lines

Define
\[
\begin{aligned}
\mathcal B={}&
\left\{\frac18,\frac16,\frac14,\frac13,\frac38,\frac12,
\frac58,\frac23,\frac34,\frac56,\frac78,1\right\}\\
&\cup\left\{\frac{2u+3}{4}:-1\leq u\leq45,\ u\in\mathbb Z\right\}.
\end{aligned}
\]
This set has 57 elements. The balanced cases first give every fixed
\(a\in\mathcal B\). The nonsymmetric-pencil argument strengthens
them as follows: for every rational pair \((a,c)\) such that
\[
a+c\in2\mathcal B,\qquad |a-c|\le1,
\]
every \(n\geq1\), and every nonconstant \(G\in\mathbb C[X]\),
\[
\boxed{S_n(G(X);a,b,c)\text{ is irreducible over }\mathbb C(b),}
\]
where \(S_n(Y;a,b,c)\) is the continuous dual Hahn polynomial in the
spectral coordinate \(Y=x^2\). No positive degree is omitted, including
the small cases where the auxiliary Laguerre polynomial has a reducible
leading form. Each of the 57 sums supplies infinitely many fixed pairs.
The theorem also permits real \(a,c\) with \((a-c)^2\in\mathbb Q\)
in the same interval. A particularly simple full subfamily is
\[
a\in\mathbb Q\cap[0,1],\qquad c=1-a,
\qquad n\ge1.
\]

The regular monic Wilson limit gives, in every degree,
\[
\boxed{W_n(G(X);a,b,c,d)\text{ is irreducible over }\mathbb C(b,d),}
\]
with \(b,d\) independent. These results fix two of the named shape
parameters, beyond the earlier theorems with all shapes independent.
The fixed-sum and difference restrictions are substantive: an explicit
positive unbalanced degree-two counterexample outside the stated bands
is given in the proof.

## E. Fixed first shapes, including every singular case

A simple parameter-Newton theorem proves more complete families. If
\[
F(T,Y)=\sum_{j=0}^n c_j
\left(\prod_{i<j}(T-a_i)\right)B_j(Y),
\]
where the \(a_i\) are distinct, \(\deg B_j=j\), and
\(c_0c_n\ne0\), then \(F(T,G(X))\) is irreducible over
\(\mathbb C(T)\) for every nonconstant polynomial \(G\).
The reciprocal polynomial is Eisenstein at \(T-a_0\).

The applications cover every index, with all singular fixed shapes
factored explicitly:

| Named family | Fixed data | Remaining free parameter |
|---|---|---|
| Jacobi | Every complex first shape \(\alpha\) | \(\beta\) |
| Hahn | Every integer cutoff \(N\), every complex \(\alpha\), every \(1\leq n\leq N\) | \(\beta\) |
| q-Hahn | Every fixed nonzero non-root-of-unity \(q\), every cutoff, every complex first shape | Second shape |
| Little q-Jacobi | Every such \(q\), every complex lower shape | Upper shape |
| Continuous Hahn | Every fixed complex triple \((a,c,d)\) | \(b\) |

For nonsingular shapes the entire composition is irreducible. Singular
shapes give explicitly specified constant-field factors and one
irreducible residual, or only the constant-field factors when its degree
is zero. The same theorem gives generalized Bessel polynomials at every
fixed nonzero scale with a free shape, and truncated binomial expansions
with a free upper parameter, after every polynomial substitution.

## F. Complete base classifications for further q-families

The q-chapter fixes the numerical base rather than leaving it
transcendental. Shape parameters remain independent as stated there.

| Family | Complete base range and added substitution scope |
|---|---|
| Little q-Jacobi | Every nonzero complex \(q\); every rational substitution; complete root-of-unity blocks |
| Alternative q-Charlier | Every nonzero complex \(q\); every polynomial substitution; complete root-of-unity blocks |
| Al-Salam--Carlitz I and II | Every complex base at which defined; every polynomial substitution; exact root-of-unity and zero-base factorizations |
| Continuous big q-Hermite | Every complex base; every polynomial substitution; complete root-of-unity blocks |
| Al-Salam--Chihara and q-Meixner--Pollaczek | Every complex base in the specified monic continuation; every polynomial substitution; complete root-of-unity blocks |
| Continuous dual q-Hahn, continuous q-Hahn, and Askey--Wilson | Every complex base in the specified monic continuation; every polynomial substitution; complete root-of-unity blocks |
| Wall, q-Laguerre, q-Charlier | Every real \(q>0\), \(q\ne1\); every polynomial substitution |

At roots of unity, a terminating hypergeometric quotient may be written
as \(0/0\). The report specifies coefficientwise cancellation or the
monic recurrence before specialization; the resulting polynomial family
and every exceptional multiplicity are unambiguous.

For example, if \(q\) has order \(\ell\), and \(n=m\ell+r\)
with \(0\le r<\ell\), the monic big q-Hermite polynomial has the
complete factorization
\[
H_n(G/2;a\mid q)
=\bigl(2T_\ell(G/2)-a^\ell\bigr)^m H_r(G/2;a\mid q).
\]
Every nonconstant displayed factor is irreducible over \(\mathbb C(a)\).
The Askey--Wilson chapter gives the corresponding classical block
constant with its four free shapes, and proves the irreducibility of
each block and residual after every polynomial substitution.

## G. Arbitrary rational substitutions from translations

If \(f\in K[Y]\) is irreducible and \(b\) is independent, then for
every nonconstant rational \(G=U/V\in K(X)\),
\[
V^{\deg f}f(U/V-b)
\]
is irreducible over \(K(b)\), of degree
\((\deg f)\max(\deg U,\deg V)\). A primitive-polynomial argument in
the variable \(b\) proves this directly.

Consequently every multiple Hermite polynomial with at least two active
independent centers remains irreducible after every rational
substitution, in every positive multi-index. The base absolute
irreducibility proof is reproduced with attribution. The same conclusion
holds for the characteristic polynomial of every connected weighted
graph with independent diagonal potentials. Disconnected graphs have
their exact component factorization.

With only one diagonal potential left free, every graph still has a
complete classification: remove the gcd of its original characteristic
polynomial and that of the vertex-deleted matrix. The remaining moving
factor is irreducible after every rational substitution. The fixed
factors, their multiplicities, and every possible degree loss at infinity
are described exactly.

## What is and is not being completed

The new assertions above are complete within the displayed definitions,
fields, and parameter sets. They do not assert irreducibility for all
integer Laguerre parameters, all integer necklace levels, arbitrary
numerical specializations of free shapes, or the still-unresolved full
Eulerian/Fubini family. In particular, a function-field theorem is kept
distinct from a theorem over \(\mathbb Q\).

The report documents proofs and their exact inputs; it makes no blanket
historical-priority claim for the underlying classical tools or for
corollaries that may have appeared elsewhere. The final chapter records
the comparison with the previous reports, the external theorems used,
the verification counts, and the complete source-archive instructions.


\clearpage

# Complete Laguerre irreducibility classification for integer parameters from 0 through 1806

## Theorem and exact scope

For nonnegative integers \(n,a\), define

\[
 L_n^{(a)}(X)=\sum_{j=0}^n\binom{n+a}{n-j}\frac{(-X)^j}{j!},
 \qquad P_{n,a}(X)=(-1)^n n!L_n^{(a)}(X).
\]

**Theorem.** For every \(n\ge1\) and every integer \(0\le a\le1806\), the polynomial \(L_n^{(a)}\) is irreducible over \(\mathbb Q\), except precisely in the following cases:

1. \(n=2\) and \(a=m^2-2\), where \(2\le m\le42\);
2. \((n,a)=(4,5)\) or \((4,23)\).

The complete exceptional factorizations are

\[
 P_{2,m^2-2}(X)=(X-m(m-1))(X-m(m+1)),
\]
\[
 P_{4,5}(X)=(X-6)(X^3-30X^2+252X-504),
\]
\[
 P_{4,23}(X)=(X-30)(X^3-78X^2+1872X-14040),
\]

and the displayed cubic factors are irreducible. At \(n=0\), the polynomial is the unit \(1\).

Consequently, every fixed parameter

\[
 a\in\{0,1,\ldots,1806\}\setminus
 \bigl(\{m^2-2:2\le m\le42\}\cup\{5\}\bigr)
\]

gives an irreducible polynomial for **every** index \(n\ge1\). There are 1,765 such parameter sequences. Of these, 1,721 have \(a\ge51\) and are additional to the preceding reports' range \(0\le a\le50\). The other 42 parameter values have exactly the low-degree exceptions above; no exceptional index remains unspecified.

Das–Dutta–Laishram–Nair, arXiv:2610.10614v1 (7 October 2026), announced the analogous classification through \(a=1000\). The present proof independently reconstructs that range and extends it through \(a=1806\). The unbounded index is first reduced by the theorems and local lemmas below. Every resulting finite case then has an independently replayable integer certificate. This documents an extension of the stated preprint range; it does not assert historical priority after an exhaustive literature search.

There is a specific reason for reconstructing the proof: the statement and proof of Lemma 6.1(iii) in that preprint, printed pp. 13–14, do not match. A conjunction in the statement becomes a disjunction in the proof, and additional valuation cases appear in the proof. The argument below takes none of the preprint's new lemmas or Sage enumerations as an unchecked input: every local estimate needed here is proved explicitly. Some elementary estimates, including the digit-sum bound, also occur in that literature.

## Exactly stated external inputs

The base classification uses three published papers, in the following four statements.

**LS11a.** S. Laishram and T. N. Shorey, *Extensions of Schur's irreducibility results*, Indagationes Mathematicae 21 (2011), 87–105, Theorem 1: the foregoing classification holds for every \(n\ge1\) and every integer \(0\le a\le50\). [Primary text](https://arxiv.org/pdf/1306.0754).

**LS11b.** Theorem 2 of the same paper: if \(2\le k\le n/2\) and \(0\le a\le5k\), then \(L_n^{(a)}\) has no rational factor of degree \(k\). The paper's separate \(k=1\) clause is not used.

**LS05.** S. Laishram and T. N. Shorey, *The greatest prime divisor of a product of consecutive integers*, Acta Arithmetica 120 (2005), 299–306, Theorem 1(a): if \(k\ge2\) and

\[
 u>\max(k+13,279k/262),
\]

then the greatest prime divisor of \(u(u+1)\cdots(u+k-1)\) exceeds \(2k\). [DOI](https://doi.org/10.4064/aa120-3-5); [primary text](https://www.impan.pl/shop/en/publication/transaction/download/product/82021).

**Lehmer64.** D. H. Lehmer, *On a problem of Størmer*, Illinois Journal of Mathematics 8 (1964), 57–79. Theorem 7 defines \(S_1\) as the largest \(S\) for which \(S(S+1)\) has its prime factors in a prescribed set. Table A, p. 66, row \(t=13,q_t=41\), gives exactly 869 consecutive 41-smooth pairs and

\[
 S_1=63{,}927{,}525{,}375.
\]

Therefore, if \(n,n-1\) are both 41-smooth, then \(n\le63{,}927{,}525{,}376\). Here an integer is *41-smooth* if all its prime divisors are at most 41. [DOI](https://doi.org/10.1215/ijm/1256067456); [mirror of the authored paper](https://scispace.com/pdf/on-a-problem-of-stormer-2mpsudvm07.pdf). This is an exhaustive published bound. The verifier regenerates every smooth number and every consecutive pair below it.

It remains to handle \(51\le a\le1806\). By Gauss's lemma, reducibility of the monic integral polynomial \(P_{n,a}\) implies a monic integral factor of some degree \(k\) with \(1\le k\le n/2\). For \(k\ge2\), LS11b forces \(a>5k\), hence \(k\le361\).

## 1. Two elementary local tools

Write \(P_{n,a}(X)=\sum_{j=0}^n c_jX^j\). For a prime \(p\), let \(v_p\) denote the valuation normalized by \(v_p(p)=1\). Then

\[
 c_j=(-1)^{n+j}\binom nj\prod_{r=j+1}^n(a+r),
 \qquad
 h_j=v_p(c_j)-v_p(c_0)
 =v_p\binom nj-v_p\prod_{r=1}^j(a+r).
\]

The lower Newton polygon of the points \((j,h_j)\) describes the valuations of the roots of \(P_{n,a}\). An edge of horizontal width \(w\) and downward height \(h>0\) gives exactly \(w\) roots of valuation \(h/w\), counted with multiplicity. We use the standard Newton polygon theorem over \(\mathbb Q_p\) in this form.

### 1.1 Divisibility within a root-valuation packet

Let a monic factor \(F\in\mathbb Q_p[X]\) have degree at most \(k\). Among its roots, those of any fixed valuation form a Galois-stable multiset. Their product belongs to \(\mathbb Q_p\), so its valuation is an integer. Consequently, if a packet has valuation \(h/w\), the number of its roots selected by \(F\) is divisible by

\[
 d=\frac{w}{\gcd(w,h)}.
\]

In particular, **no root with valuation strictly between \(0\) and \(1/k\) can occur in \(F\)**: the valuation of the product of the selected roots would lie strictly between 0 and 1.

All roots of a monic integral polynomial have nonnegative \(p\)-adic valuation. To exclude a factor of degree \(k\), it therefore suffices to retain the unit roots and the packets of valuation at least \(1/k\), and to show that their permitted cardinalities cannot sum to \(k\).

### 1.2 Exact number of unit roots

Let \(l\in\{0,\ldots,p-1\}\) be the residue of \(n\) modulo \(p\). Let \(j_0\) be the least positive integer satisfying \(p\mid a+j_0\), so \(1\le j_0\le p\). Modulo \(p\),

\[
 P_{n,a}(X)\equiv X^{n-l}P_{l,a}(X).
\]

Indeed, coefficients of degrees \(j<n-p+1\) vanish because their product of \(n-j\) consecutive integers contains a multiple of \(p\). In the remaining coefficients, Lucas's theorem gives zero unless \(j\ge n-l\), and reduces each nonzero binomial coefficient to the corresponding coefficient of degree \(l\). The shorter products reduce to the corresponding products for \(l\) as well.

The number of \(p\)-adic unit roots, counted with multiplicity, is therefore

\[
 u=\begin{cases}l-j_0,&j_0\le l,\\l,&j_0>l.\end{cases}
\]

For the degree-\(l\) polynomial, this follows directly: if \(j_0\le l\), its coefficient of \(X^{j_0}\) is a unit and all lower coefficients vanish modulo \(p\); otherwise its constant term is a unit.

## 2. A large-prime residue criterion

**Lemma.** Let \(p\) be a prime satisfying \(2k<p\) and \(a\le p^2-p\). With \(l,j_0\) as above, a necessary condition for a rational factor of degree \(k\) is

\[
\begin{cases}
 k\le l,&j_0>l,\\
 k\le l-j_0\quad\text{or}\quad j_0\le k\le l,&j_0\le l.
\end{cases} \tag{R}
\]

**Proof.** Put \(q=(a+j_0)/p\), so \(1\le q\le p\). For \(1\le q\le p-1\) and \(t\ge0\),

\[
 v_p((q+1)\cdots(q+t))\le v_p((p-1+t)!)\le t.
\]

For \(t\ge1\), the last inequality follows from Legendre's formula and

\[
 v_p((p-1+t)!)\le\frac{p+t-2}{p-1}\le t;
\]

the case \(t=0\) is immediate.

Suppose first that \(j_0\le l\). Then \(q\le p-1\) and \(j_0<p\). Lucas's theorem gives \(h_{j_0}=-1\), while \(h_j\ge0\) for \(j<j_0\). For \(j\ge j_0\), put \(t=\lfloor(j-j_0)/p\rfloor\). The terms divisible by \(p\) in \((a+1)\cdots(a+j)\) are \(pq,p(q+1),\ldots,p(q+t)\), so

\[
 h_j\ge-1-2t\ge-1-\frac{2(j-j_0)}p. \tag{1}
\]

If \(j_0>k\), the right side is strictly greater than \(-j/k\). This holds at \(j=j_0\) and persists because \(2/p<1/k\). Thus every positive root valuation is smaller than \(1/k\). Only the \(l-j_0\) unit roots can contribute to the factor, requiring \(k\le l-j_0\).

If \(j_0\le k\), then \(j_0<p/2\). The first lower-hull edge is exactly the segment from \((0,0)\) to \((j_0,-1)\): earlier points lie above it, and (1) puts every later point above its extension. Inequality (1) also shows that all later edges have slope at least \(-2/p\). Hence every other positive root valuation is smaller than \(1/k\). The first packet has exactly \(j_0\) roots of valuation \(1/j_0\); a rational factor selects either none or all of them. Adding at most \(l-j_0\) unit roots gives the two alternatives in (R).

Next suppose \(j_0>l\) and \(q\le p-1\). For \(j\ge j_0\), write \(j=sp+r\), where \(0\le r<p\). If \(r\ge j_0\), there are \(s+1\) divisible terms in the product, with total valuation at most \(1+2s\). Since \(r>l\), Lucas's theorem gives \(v_p\binom nj\ge1\). Therefore

\[
 h_j\ge-2s>-2j/p.
\]

If \(r<j_0\), there are \(s\) divisible terms, with total valuation at most \(2s-1\), and

\[
 h_j\ge1-2s>-2j/p.
\]

For \(j<j_0\), we have \(h_j\ge0\). Every positive root valuation is therefore smaller than \(1/k\), so only the \(l\) unit roots can contribute. This requires \(k\le l\).

Finally, \(q=p\) forces \(a=p^2-p\) and \(j_0=p>l\). For \(m=\lfloor j/p\rfloor\),

\[
 v_p((a+1)\cdots(a+j))
 =m+v_p(p(p+1)\cdots(p+m-1))\le2m\le2j/p,
\]

because, for \(m\ge1\),

\[
 v_p((p+m-1)!)\le\frac{p+m-2}{p-1}\le m.
\]

Again every positive valuation is smaller than \(1/k\). This proves the lemma. \(\square\)

**Corollary 1.** If \(p>2k\), \(p^2-p\ge a\), and \(p\) divides \(n(n-1)\cdots(n-k+1)\), then \(P_{n,a}\) has no factor of degree \(k\). Indeed, \(l<k\), whereas every alternative in (R) requires \(k\le l\).

**Corollary 2.** If \(p>2k\), \(p^2-p\ge a\), and \(p\) divides

\[
 (n+a)(n+a-1)\cdots(n+a-k+1)
\]

but does not divide \((a+1)\cdots(a+k)\), then \(P_{n,a}\) has no factor of degree \(k\).

To prove this, the second condition gives \(j_0>k\). Put \(r=(n+a)\bmod p\); the first condition gives \(0\le r<k\). If \(j_0\le l\), then \(r=l-j_0<k\), contradicting (R). If \(j_0>l\), then \(r=l+p-j_0\ge l\), so \(l<k\), again contradicting (R).

## 3. Exact finite Newton-polygon certificates

For \(2\le k\le6\) and every prime \(p\ge k+2\), all root packets of valuation at least \(1/k\) can be determined using only coefficient indices \(0,\ldots,149\), or all coefficients if \(n<150\).

Among \(j\) consecutive integers, choose the term at position \(r\) with greatest \(p\)-adic valuation \(v\). Every other term has valuation at most the valuation of its difference from that term. The product of these differences has absolute value \((r-1)!(j-r)!\), which divides \((j-1)!\). Consequently,

\[
 v_p((a+1)\cdots(a+j))\le v+v_p((j-1)!)
 \le\log_p(1806+j)+\frac{j-1}{p-1}.
\]

For the permitted \(k,p\), we have

\[
 \frac1k-\frac1{p-1}\ge\frac1{30},\qquad p\ge5.
\]

For \(j\ge150\), the preceding product valuation is less than \(j/k\), because

\[
 5^j>(1806+j)^{30}.
\]

This inequality holds at \(j=150\), since \(5^{150}=3125^{30}>1956^{30}\). For induction, the quotient

\[
 \left(1+\frac1{1806+j}\right)^{30}
 \le\frac1{1-30/(1806+j)}<5
\]

proves the next instance. Thus \(h_j>-j/k\) for every \(j\ge150\).

The lower hull has increasing slopes. Every edge of slope at most \(-1/k\) starts on or below the line \(y=-x/k\), because all previous slopes are at most \(-1/k\); its continuation remains below that line. Later points satisfying \(h_j>-j/k\) cannot remove or create such an edge. This proves the finite truncation.

The verifier computes \(h_j\) exactly from

\[
 v_p\binom nj=v_p\binom n{j-1}+v_p(n-j+1)-v_p(j),
\]

constructs the lower convex hull with integer cross-products, and retains every downward edge of width \(w\) and height \(h\) satisfying \(hk\ge w\). Set \(d=w/\gcd(w,h)\). Starting from the possible unit-root counts \(0,\ldots,\min(u,k)\), it adds the choices

\[
 0,d,2d,\ldots,d\left\lfloor\frac{\min(w,k)}d\right\rfloor
\]

from each retained packet, discarding sums exceeding \(k\). If \(k\) does not occur, a rational factor of degree \(k\) is impossible. For smaller primes \(p<k+2\), when \(n\le1000\), it uses the entire Newton polygon. Every exclusion is a necessary consequence of the packet-divisibility argument.

## 4. Excluding every linear factor when \(n\ge4\)

Let \(51\le a\le1806\), and suppose \(\xi\) is an integer root of \(P_{n,a}\). Every prime \(p\mid n(n+a)\) divides all nonleading coefficients. If \(p\mid n+a\), this follows from their product formula. If \(p\mid n\), a product of length at least \(p\) is divisible by \(p\); for a shorter product, Lucas's theorem makes the binomial coefficient divisible by \(p\). Thus

\[
 \operatorname{rad}(n(n+a))\mid\xi.
\]

The \(p\)-adic triangle inequality applied to \(P_{n,a}(\xi)=0\) implies that some \(j\ge1\) satisfies

\[
 v_p((a+1)\cdots(a+j))-v_p\binom nj
 \ge j\,v_p(\xi)\ge j. \tag{2}
\]

For every odd prime \(p\) and \(j\ge13\), however,

\[
 v_p((a+1)\cdots(a+j))
 \le\log_3(1806+j)+\frac{j-1}2<j.
\]

Indeed, \(3^{j+1}>(1806+j)^2\) holds at \(j=13\) and persists by induction. Therefore, for every odd \(p\mid n(n+a)\), condition (2) must hold at some \(j\le12\).

If \(p\mid n\) and \(u=v_p(n)\), then

\[
 v_p\binom nj\ge u-v_p(j).
\]

This gives the following necessary bounds.

| Prime \(p\) | Upper bound for \(u=v_p(n)\) |
|---|---|
| \(2,3\) | \(\lfloor\log_p a\rfloor\) |
| \(5\) | \(\max\{v_5(a+1)-1,v_5(a+2)-2,v_5(a+3)-3\}\) |
| \(7,11\) | \(\max\{v_p(a+1)-1,v_p(a+2)-2\}\) |
| \(13\le p\le41\) | \(v_p(a+1)-1\) |
| \(p\ge43\) | Impossible |

For \(p\ge43\), the first twelve terms are below \(43^2\), and the block has length less than \(p\). Its valuation is at most 1, whereas the binomial valuation is at least \(u\ge1\). For \(13\le p\le41\), the product valuation is at most \(2+v_p((j-1)!)\), excluding \(j\ge3\); the case \(j=2\) also fails after subtracting \(u\), leaving only \(j=1\).

For \(p=7,11\), all twelve terms are below \(p^4\), and the product valuation is at most \(3+v_p((j-1)!)\). This excludes \(j\ge4\), while \(j=3\) fails after subtracting \(u\). For \(p=5\), the bound \(4+v_5((j-1)!)\) excludes \(j\ge5\), and \(j=4\) fails after subtracting \(u\). In the remaining cases \(j<p\), at most one of the first \(j\) terms is divisible by \(p\), giving the bounds in the table.

For \(p=2,3\), put \(m=\lfloor\log_p a\rfloor\), and suppose \(u\ge m+1\). Write \(w=v_p(j)\). If \(w>m\), adding \(a\) to \(j\) in base \(p\) involves no carries, so the product valuation equals \(v_p(j!)<j/(p-1)\). If \(w\le m\), the lower \(w\) digits are unchanged and the higher part of \(a+j\) is positive. Writing \(s_p\) for base-\(p\) digit sum, we obtain

\[
 s_p(a)-s_p(a+j)\le(m-w+1)(p-1)-1.
\]

Legendre's formula and \(v_p\binom nj\ge u-w\) now give

\[
 v_p((a+1)\cdots(a+j))-v_p\binom nj
 \le\frac{j-1}{p-1}<j,
\]

contradicting (2). This proves the first line of the table.

For each \(a=51,\ldots,1806\), the verifier enumerates every exponent of 2 and 3 within the displayed bounds, together with the Cartesian product of **all** allowed prime-power ranges for \(p\ge5\). Multiple odd primes are permitted. For each generated \(n\ge4\), it checks (2), using \(j\le12\), for every odd prime dividing \(n(n+a)\).

The remaining possible integer roots have an exact finite bound. The Jacobi matrix for \(P_{n,a}\) has diagonal entries \(2r+a+1\), where \(0\le r<n\), and off-diagonal entries \(\sqrt{(r+1)(r+a+1)}\). It is \(BB^{\mathsf T}\), where \(B\) is lower bidiagonal with diagonal \(\sqrt{a+r+1}\) and subdiagonal \(\sqrt r\). Thus it is positive definite. Its maximum absolute row sum is at most

\[
 2n+a-1+2\sqrt{n(n+a)}\le4n+2a-1.
\]

Consequently every root satisfies

\[
 0<\xi<4n+2a.
\]

For \(j\le n-2\), the coefficient \(c_j\) is divisible by both \(n-1\) and \(n+a-1\). The latter divisibility is immediate. For the former, put \(r=n-j\ge2\) and write

\[
 c_j=\pm n(n-1)\binom{n-2}{j}
 \frac{(a+j+1)\cdots(a+n)}{r(r-1)}.
\]

The quotient is integral because a product of \(r\) consecutive integers is divisible by \(r!\). Reducing \(P_{n,a}(\xi)\) modulo the two integers gives

\[
 \xi\equiv a+1\pmod{(n-1)/\gcd(\xi^{n-1},n-1)},
\]
\[
 \xi\equiv1-a\pmod{(n+a-1)/\gcd(\xi^{n-1},n+a-1)}.
\]

The verifier enumerates the multiples of \(\operatorname{rad}(n(n+a))\) in the stated interval and applies these congruences by modular exponentiation. Finally, it evaluates \(P_{n,a}(\xi)\) modulo \(1{,}000{,}000{,}007\), using

\[
 P_{0,a}(\xi)=1,\qquad P_{1,a}(\xi)=\xi-a-1,
\]
\[
 P_{r+1,a}(\xi)
 =(\xi-2r-a-1)P_{r,a}(\xi)-r(r+a)P_{r-1,a}(\xi).
\]

Every surviving value has nonzero residue. Primality of the chosen modulus is unnecessary.

The regenerated counts are 123,203 initial \((n,a)\) pairs, 475 after the twelve-coefficient conditions, 102,792 possible integer-root multiples, and 311 after the two congruences. All 311 final modular evaluations are nonzero. The largest \(n\) after the first filter is 15,360; the largest \(n\) in the final evaluation list is 1,024. Thus every possible integer root in the entire parameter range is excluded.

## 5. Factor degrees two through six

A factor of degree \(2\le k\le6\) forces every prime divisor of \(n(n-1)\cdots(n-k+1)\) to be at most 41. Any prime \(p\ge43\) would satisfy \(p>2k\) and \(p^2-p\ge1806\), so Corollary 1 would exclude the factor. In particular, \(n,n-1\) are 41-smooth, and Lehmer64 gives

\[
 n\le63{,}927{,}525{,}376.
\]

Using the primes \(2,3,5,7,11,13,17,19,23,29,31,37,41\), the verifier generates all 2,026,471 smooth numbers up to this bound. It recovers 869 consecutive pairs and the correct maximal endpoint. Imposing \(n\ge2k\) and smoothness of the last \(k\) integers gives the following complete candidate counts.

| Factor degree \(k\) | Number of possible \(n\) |
|---|---:|
| 2 | 867 |
| 3 | 138 |
| 4 | 64 |
| 5 | 42 |
| 6 | 32 |

There are 1,143 pairs \((k,n)\). Combining each with every \(a=51,\ldots,1806\) gives 2,007,108 triples. For each triple, the certificate either supplies a prime dividing one of \(n+a,\ldots,n+a-k+1\), satisfying \(p>2k\) and \(p^2-p\ge a\), for which (R) fails; or it supplies a prime giving the Newton-polygon exclusion from Section 3.

There are 1,986,005 exclusions of the first kind. Each prime witness is checked by deterministic trial division, exact divisibility, the two inequalities, and condition (R). The remaining counts are 19,860, 1,137, 106, 0, and 0 for \(k=2,3,4,5,6\), respectively. All 21,103 local certificates exclude the proposed factor degree, with no remainder.

## 6. Every factor degree from seven through 361

### 6.1 Degrees seven through 21

The regenerated smooth set and Lehmer's exhaustive bound show that the only endpoints \(n\ge7\) of seven consecutive 41-smooth positive integers are

\[
 n=7,8,\ldots,42.
\]

The verifier checks this using all smooth consecutive pairs and their five preceding integers. For six consecutive terms there is one extra endpoint, \(290\); this is why \(k=6\) was included explicitly in Section 5. The seven-term list has no extra endpoint, since \(284=4\cdot71\) breaks that extra block.

Suppose \(7\le k\le21\). If \(n\ge43\), the final seven terms of \(n-k+1,\ldots,n\) have a prime divisor \(p\ge43\). Then \(p>2k\) and \(p^2-p\ge1806\), so Corollary 1 excludes the factor. Therefore \(n\le42\).

Put \(M=n+a\). Since \(n\ge2k\) and \(a>5k\), we have \(M\ge7k+1\ge50\). The seven-term block ending at \(M\) therefore has a prime divisor \(p\ge43\). It divides the \(k\)-term block ending at \(M\) and exceeds \(n-1\). If it also divided \(a+j\), where \(1\le j\le k\), then for some \(0\le i<k\) it would divide

\[
 (n+a-i)-(a+j)=n-i-j,
 \qquad1\le n-i-j\le n-1<p,
\]

which is impossible. Corollary 2 excludes the factor.

### 6.2 Degrees 22 through 361

Suppose \(22\le k\le361\). If \(n\ge2k+23\), then \(u=n-k+1\ge k+24\), and

\[
 262(k+24)>279k
\]

because \(17k\le6137<6288\). Thus \(u>\max(k+13,279k/262)\). By LS05, a prime \(p>2k\) divides the \(k\)-term block ending at \(n\). Here \(p\ge47\), so \(p^2-p\ge1806\), and Corollary 1 excludes the factor. Only \(n\le2k+22\) remains.

Again put \(M=n+a\). Then

\[
 7k+1\le M\le2k+1828\le2550.
\]

An exact greatest-prime-factor sieve of \(1,\ldots,2550\) verifies, for every permitted \(k,M\), that

\[
 P^+((M-k+1)\cdots M)>2k+21\ge n-1,
\]

where \(P^+(t)\) denotes the greatest prime divisor of \(t>1\). All 295,970 pairs \((k,M)\) are regenerated, and the minimum strict margin is 86.

Choose such a prime \(p\). It satisfies \(p>2k\) and \(p^2-p\ge1806\). It cannot divide \((a+1)\cdots(a+k)\), since it would then divide a positive integer \(n-i-j\le n-1<p\). Corollary 2 excludes the factor. This completes every possible factor degree.

## 7. Small degrees and the exact exceptional factors

For \(n=1\), the polynomial \(P_{1,a}=X-a-1\) is linear. For \(n=2\), its discriminant is \(4(a+2)\), so reducibility occurs exactly when \(a+2=m^2\), giving the displayed factors.

For \(n=3\), substitute \(X=Y+a+3\) and put \(b=a+3\ge3\). Then

\[
 P_{3,a}(Y+a+3)=Y^3-3bY-2b.
\]

An integer root \(y\) would give \(b=y^3/(3y+2)\), hence \(3y+2\mid8\). The divisors of 8 congruent to 2 modulo 3 give \(y=0,-1,2,-2\) and \(b=0,1,1,2\), respectively. None has \(b\ge3\). Thus every cubic is irreducible, independently of the parameter bound.

The quartic exceptions lie in \(a\le50\) and are supplied by LS11a. Their first cubic factor reduces modulo 5 to \(X^3+2X+1\), which has no root in \(\mathbb F_5\). The second reduces modulo 7 to \(X^3-X^2+3X+2\), which has no root in \(\mathbb F_7\). A cubic without a root is irreducible. The verifier replays these finite-field checks as well.

## 8. Arbitrary power substitutions and combinatorial consequences

Every nonexceptional \(P_{n,a}(X^d)\), with \(n\ge2\) and \(d\ge1\), is irreducible over \(\mathbb Q\). We use the following norm argument and the theorem of P. Erdős and J. L. Selfridge, *The product of consecutive integers is never a power*, Illinois Journal of Mathematics 19 (1975), 292–301: a product of at least two consecutive positive integers is never a proper power. [Primary text, Theorem 1](https://www.renyi.hu/~p_erdos/1975-46.pdf).

Let \(f\in\mathbb Z[X]\) be monic and irreducible, with a nonzero root \(\alpha\). Suppose the greatest common divisor of the nonzero prime valuations of \(\lvert N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)\rvert\) is 1. For \(\beta^d=\alpha\), put

\[
 h=[\mathbb Q(\beta):\mathbb Q(\alpha)]\le d.
\]

Taking absolute norms and valuations gives, for every prime \(p\),

\[
 d\,v_p\!\left(N_{\mathbb Q(\beta)/\mathbb Q}(\beta)\right)
 =h\,v_p\!\left(N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)\right).
\]

The gcd assumption implies \(d\mid h\), hence \(h=d\). The degree tower proves that \(f(X^d)\) is irreducible.

For Laguerre,

\[
 \left|N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)\right|
 =(a+1)\cdots(a+n).
\]

Its nonzero prime valuations have gcd 1 by Erdős–Selfridge. In each quadratic exceptional case, the constants \(m(m-1)\) and \(m(m+1)\) are likewise products of consecutive integers and hence are not proper powers. The quartic cubic constants are

\[
 504=2^3\cdot3^2\cdot7,\qquad
 14040=2^3\cdot3^3\cdot5\cdot13,
\]

both with valuation gcd 1; the linear constants 6 and 30 have the same property. Therefore substituting \(X^d\) into every displayed exceptional factor gives its **complete irreducible factorization for every \(d\ge1\)**.

The same argument applies to \(f(-X^d)\). Taking reciprocals gives the corresponding classification, for every \(n\ge2\), for the rectangular rook polynomials

\[
 R_{n,a}(X)=\sum_{j=0}^n j!\binom nj\binom{n+a}jX^j
 =n!X^nL_n^{(a)}(-1/X)
\]

and all their power substitutions. The matching polynomial of the complete bipartite graph \(K_{n,n+a}\) is

\[
 \mu(K_{n,n+a};X)=X^aP_{n,a}(X^2).
\]

After removal of the forced factor \(X^a\), it therefore has the same exceptional classification for \(n\ge2\). Every exceptional factor remains irreducible after each further power substitution.

The case \(n=1\) has its own exact criterion. Put \(A=a+1\). If \(A>1\), define

\[
 h(A)=\gcd\{v_p(A):p\mid A\},\qquad h(1)=0.
\]

Then

\[
 L_1^{(a)}(X^d)=A-X^d
 \quad\text{is irreducible over }\mathbb Q
 \quad\Longleftrightarrow\quad\gcd(d,h(A))=1.
\]

For sufficiency, choose \(\beta^d=A\) and put \(e=[\mathbb Q(\beta):\mathbb Q]\le d\). Taking norms gives \(d\,v_p(N(\beta))=e\,v_p(A)\) for every prime. Coprimality implies \(d\mid e\), hence \(e=d\). For necessity, a prime \(q\) dividing both \(d\) and \(h(A)\) gives \(A=B^q\) with \(B\in\mathbb Z\), so \(X^d-A\) is a difference of \(q\)th powers. If \(A=1\), irreducibility holds exactly when \(d=1\). This completes the low-degree boundary without extending the \(n\ge2\) norm conclusion beyond its hypotheses.

## Reproducibility and logical limits

Run `verify_laguerre_classification.py` with Python in the certificate directory, with `higher_prime_witnesses.json` and `higher_local_certificates.json`. The verifier imports only Python's standard library. It regenerates every candidate list, checks each prime by deterministic trial division, and computes all Newton polygons and modular evaluations with exact integer arithmetic. The accompanying `verification_report.json` records its completed result.

A second independent audit uses Legendre factorial valuations and rational slopes, instead of the generator's incremental binomial valuations and integer-cross-product hull implementation. It replays all 21,103 local exclusions and all 295,970 finite bridge blocks. Thus the central finite arithmetic has two separate implementations.

The theorem covers **every \(n\)** for the stated finite set of parameters \(a\). It makes no assertion about the still broader classification for all nonnegative integer \(a\). The passage from an unbounded index to an exhaustive finite certificate is justified by LS11, LS05, Lehmer64, and the proved local criterion (R).


\clearpage

# Every negative integral Laguerre parameter down to \(-1806\)

The positive-parameter theorem in the preceding chapter extends to all
integers \(-1806\leq\alpha\leq1806\), after the forced zero factor is
identified. This is an assertion in every degree, not a computation up to
a fixed degree. The only finite calculation required for the negative
parameters lies in an explicitly bounded triangle; it has two independent
exact verifiers, and the five cases left by the local tests are resolved
below.

Throughout put
\[
P_{n,\alpha}(X)=(-1)^n n!L_n^{(\alpha)}(X),\qquad P_{0,\alpha}=1.
\]
For integral \(\alpha\), this is a monic polynomial in \(\mathbb Z[X]\).

## 1. The complete classification

**Theorem.** Let \(1\leq m\leq1806\) and \(n\geq1\).

* If \(n<m\), the polynomial \(P_{n,-m}\) is irreducible over
  \(\mathbb Q\).
* If \(n\geq m\), its exact forced-factor identity is
  \[
  \boxed{P_{n,-m}(X)=X^mP_{n-m,m}(X).} \tag{1}
  \]
  The residual is the constant unit when \(n=m\), is linear when
  \(n=m+1\), and otherwise is irreducible except in the following
  completely specified cases:
  \[
  (n,m)=(t^2,t^2-2),\quad 2\leq t\leq42,
  \qquad (n,m)=(9,5),(27,23). \tag{2}
  \]
  In the first cases its two factors are
  \[
  (X-t(t-1))(X-t(t+1)). \tag{3}
  \]
  In the last two cases its factors are, respectively,
  \[
  (X-6)(X^3-30X^2+252X-504), \tag{4}
  \]
  \[
  (X-30)(X^3-78X^2+1872X-14040). \tag{5}
  \]
  Both displayed cubic factors are irreducible.

Thus (1)--(5), together with the positive-parameter chapter, give the
complete irreducible factorization for every degree and every integral
parameter in \([-1806,1806]\). Repeated copies of \(X\) in (1) have
exact multiplicity \(m\), since \(P_{n-m,m}(0)\ne0\).

The classical identity
\[
L_n^{(-m)}(X)=\frac{(n-m)!}{n!}(-X)^mL_{n-m}^{(m)}(X)
\quad(n\geq m)
\]
follows at once by shifting the finite coefficient sum, for example the
formula in DLMF 18.5.12. Therefore the only remaining assertion is the finite but fully
bounded range \(n<m\). Its proof occupies the next sections.

## 2. The negative-parameter triangle

For \(n<m\), write \(r=m-n-1\geq0\). The generalized binomial identity
\(\binom{-s}{j}=(-1)^j\binom{s+j-1}{j}\) gives
\[
\begin{aligned}
P_{n,-m}(X)&=g_{n,r}(X),\\
g_{n,r}(X)&=\sum_{j=0}^n
\binom nj\frac{(n+r-j)!}{r!}\,X^j\\
&=n!\sum_{j=0}^n\binom{n+r-j}{n-j}\frac{X^j}{j!}.
\end{aligned} \tag{6}
\]
In particular \(g_{n,r}\) is monic and integral, with
\[
g_{n,r}(0)=(r+1)(r+2)\cdots(r+n). \tag{7}
\]
For \(n=1\), it is \(X+r+1\), so is irreducible. All other cases lie
in the exact triangle
\[
\mathcal T=\{(n,r):n\geq2,\ r\geq0,\ n+r\leq1805\}.
\tag{8}
\]
Its cardinality is
\[
\sum_{n=2}^{1805}(1806-n)
=\frac{1804\cdot1805}{2}=1\,628\,110. \tag{9}
\]
There is no unbounded parameter left in (8).

## 3. Exact Newton-polygon exclusions

Here is the elementary local criterion used for the triangle. Let
\(f(X)=\sum_{j=0}^n c_jX^j\) be an integral polynomial with nonzero
constant and leading coefficients, and let \(p\) be prime. Form the
lower convex hull of
\[
(j,v_p(c_j)),\quad 0\leq j\leq n.
\]
For an edge of horizontal width \(w\) and vertical difference \(h\),
put
\[
d=\frac{w}{\gcd(w,|h|)}.
\tag{10}
\]
Every rational factor must select from the roots corresponding to this
edge a number of roots in
\[
\{0,d,2d,\ldots,w\}. \tag{11}
\]
Indeed, the Newton polygon gives a common root valuation with denominator
\(d\) in lowest terms. Within the roots of a rational factor, those of
each fixed valuation form a Galois-stable multiset over \(\mathbb Q_p\).
Their product belongs to \(\mathbb Q_p\), so its valuation is an integer;
therefore the cardinality is divisible by \(d\). The argument also
covers horizontal edges, for which \(d=1\), and counts repeated roots
with their multiplicities.

Let \(D_p(f)\) be the set of sums obtained by taking one permitted
cardinality (11) from every edge. A factor of degree \(k\) must satisfy
\(k\in D_p(f)\) for every tested prime. If
\[
\{1,\ldots,\lfloor n/2\rfloor\}
\cap\bigcap_pD_p(f)=\varnothing,
\tag{12}
\]
then \(f\) is irreducible: any proper factorization has a factor of
degree at most \(n/2\).

For (6), all coefficient valuations are particularly simple. In the
ordinary coefficient orientation they are
\[
v_p(c_j)=v_p(n!)-v_p(j!)+v_p((n+r-j)!)
-v_p((n-j)!)-v_p(r!). \tag{13}
\]
In the reciprocal orientation, with \(i=n-j\), the same points have
ordinates
\[
v_p\binom ni+v_p((r+i)!)-v_p(r!). \tag{14}
\]
Reflection of the polygon preserves every width and every denominator
in (10). All factorial valuations are computed by the exact formula
\[
v_p(t!)=\sum_{a\geq1}\left\lfloor t/p^a\right\rfloor. \tag{15}
\]
No polynomial factorization, floating-point root calculation, or
probabilistic primality test is involved.

The certificate generator visits every pair in (8) in lexicographic
order. It begins with all degrees from zero to \(\lfloor n/2\rfloor\),
then intersects with the local degree sets. It records only primes which
strictly reduce that set. The certificate therefore contains enough
information to reproduce every exclusion, without trusting the
generator's choice of primes.

The independent verifier uses (13), direct Legendre valuations, and a
sliding-window bounded convolution for (11). The generator instead uses
(14), incrementally tabulated valuations, and binary grouping for the
bounded sums. Both construct convex hulls by integer cross-products.
The verifier checks each witness prime by trial division, checks every
row and its order, checks every resulting degree set, and requires the
exact set of residual cases stated below.

The complete output is:

| Outcome | Number of parameter pairs |
|---|---:|
| All proper factor degrees excluded by Newton polygons | 1,627,861 |
| Only degree one remains, with \(n\) even or \(n=3\) | 244 |
| Residual cases listed in Section 5 | 5 |
| Total | 1,628,110 |

There are 6,184,009 prime witnesses in the independently replayed
certificate. The two verifiers agree on every one of the final degree
sets. The remaining arguments are elementary and exact.

## 4. Positivity and the cubic boundary

Expanding the integrand and integrating each monomial gives the identity
\[
\boxed{g_{n,r}(x)=\frac1{r!}\int_0^\infty
e^{-t}t^r(t+x)^n\,dt.} \tag{16}
\]
For even \(n\), this is strictly positive for every real \(x\).
Consequently there is no real root, and in particular no rational linear
factor.

For odd \(n\), differentiating the finite polynomial identity gives
\[
g'_{n,r}(x)=\frac{n}{r!}\int_0^\infty
e^{-t}t^r(t+x)^{n-1}\,dt>0. \tag{17}
\]
Thus \(g_{n,r}\) has exactly one real root.

For \(n=3\), put \(a=r+1\). Direct expansion yields
\[
g_{3,r}(Y-a)=Y^3+3aY+2a. \tag{18}
\]
Its values at \(Y=-1,0\) are \(-a-1\) and \(2a\). Its unique
real root therefore lies strictly between two consecutive integers.
Since a rational root of a monic integral polynomial is an integer,
\(g_{3,r}\) has no rational root. This proves irreducibility for every
\(r\geq0\), independently of the triangle bound.

Equations (16)--(18) exclude the 244 degree-one cases in the table.

## 5. The five final certificates

The local degree intersection in (12) leaves exactly
\[
\begin{array}{c|c|c}
n&r&\text{remaining proper factor degrees}\\\hline
5&95&1\\
5&1295&1\\
7&1023&1\\
9&47&2\\
15&111&1.
\end{array} \tag{19}
\]

For the four odd-degree linear cases, the following integer evaluations
put the unique real root between consecutive integers. Strict
monotonicity is supplied by (17).

\[
\begin{aligned}
g_{5,95}(-98)&=-95\,648,&
g_{5,95}(-97)&=46\,463,\\
g_{5,1295}(-1298)&=-16\,842\,848,&
g_{5,1295}(-1297)&=8\,403\,263,\\
g_{7,1023}(-1026)&=-58\,900\,608,&
g_{7,1023}(-1025)&=113\,088\,101\,375.
\end{aligned}
\]
The fourth bracket is
\[
\begin{aligned}
g_{15,111}(-117)&=-202\,976\,815\,757\,890\,581\,693<0,\\
g_{15,111}(-116)&=358\,495\,922\,855\,662\,157\,824>0.
\end{aligned}
\]

For \((n,r)=(9,47)\), the entire polynomial is irreducible modulo 23.
Its reduction is
\[
\begin{aligned}
f(X)={}&X^9+18X^8+9X^7+15X^6+9X^5\\
&+8X^4+22X^3+13X^2+12X+21
\quad\text{in }\mathbb F_{23}[X].
\end{aligned} \tag{20}
\]
Exact repeated squaring gives
\[
\begin{aligned}
X^{23^3}\bmod f={}&X^8+3X^7+14X^6+12X^5+2X^4\\
&+5X^3+22X^2+6X+21,
\end{aligned} \tag{21}
\]
and the Euclidean algorithm gives
\[
\gcd\bigl(f,X^{23^3}-X\bigr)=1,
\qquad X^{23^9}\equiv X\pmod f. \tag{22}
\]
These two identities prove irreducibility. The last identity makes every
irreducible factor degree divide 9 and makes the polynomial squarefree;
the gcd excludes degrees 1 and 3. Only degree 9 remains. The supplied
short Python verifier recomputes (20)--(22) using integer arithmetic
modulo 23 and also recomputes every displayed integer evaluation.

This excludes all five cases in (19), completes the triangle (8), and
proves the theorem.

## 6. Every power substitution and the exact degree-one boundaries

If a monic irreducible polynomial \(f\) has a root \(\alpha\) such
that the greatest common divisor of the nonzero prime valuations of
\(|N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)|\) is one, then
\(f(X^d)\) is irreducible for every \(d\geq1\). To see this, let
\(\beta^d=\alpha\) and put
\(h=[\mathbb Q(\beta):\mathbb Q(\alpha)]\leq d\). Taking absolute
norms and then any prime valuation gives
\[
d\,v_p\bigl(N_{\mathbb Q(\beta)/\mathbb Q}(\beta)\bigr)
=h\,v_p\bigl(N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)\bigr).
\]
The gcd hypothesis implies \(d\mid h\), hence \(h=d\). The degree
tower proves the claim.

For every irreducible negative-band residual of degree at least two,
the norm is, up to sign, a product of at least two consecutive positive
integers: use (7) when \(n<m\), and use (1) and the positive-parameter
formula when \(n\geq m\). The Erdős--Selfridge theorem says that such
a product is never a proper power. Its nonzero valuations therefore have
gcd one. Consequently **every such residual remains irreducible after
every substitution \(X\mapsto X^d\)**.

Each factor in (3)--(5) also remains irreducible after every power
substitution. The linear-factor norms are the consecutive products
\(t(t-1),t(t+1),6,30\); the cubic-factor norms are 504 and 14040,
whose nonzero valuations have gcd one. Thus (1), (3)--(5), with \(X\)
replaced by \(X^d\), retain exactly the displayed irreducible factors
and the forced multiplicity \(md\) of zero.

Degree-one cores require their own exact binomial criterion. If \(A>1\)
is an integer, write
\[
h(A)=\gcd\{v_p(A):p\mid A\}.
\]

* When \(n=m+1\), the core after substitution is
  \(X^d-(m+1)\). It is irreducible exactly when
  \(\gcd(d,h(m+1))=1\).
* When \(n=1<m\), it is \(X^d+(m-1)\). It is irreducible exactly
  when \(m-1\) is not an \(\ell\)-th power for any odd prime
  \(\ell\mid d\), and it is not of the form \(4b^4\),
  \(b\in\mathbb Z\), when \(4\mid d\).
  This statement includes \(m=2\): \(X^d+1\) is irreducible precisely
  when \(d\) is a power of two.
* When \(n=m\), the core is the constant unit and the full polynomial
  is \(X^{md}\).

These are the usual binomial irreducibility conditions, with the sign
and the Sophie Germain exception retained. They prevent an incorrect
all-powers assertion at degree one.

## Sources and reproducibility

The coefficient identities and negative-parameter identity can be checked
directly from (6), or compared with [DLMF §18.5](https://dlmf.nist.gov/18.5).
The only non-elementary input for the power-substitution conclusion is
P. Erdős and J. L. Selfridge, *The product of consecutive integers is
never a power*, Illinois Journal of Mathematics 19 (1975), 292--301,
[Theorem 1](https://www.renyi.hu/~p_erdos/1975-46.pdf).
For the signed binomial criterion, see A. Schinzel, *Solved and unsolved
problems on polynomials*, Banach Center Publications 34 (1995),
[the opening theorem](https://bibliotekanauki.pl/articles/1359644.pdf).
The positive-parameter classification and its precise published inputs
are proved and listed in the preceding chapter.

The source archive supplies the generator, the full triangle certificate,
an independent C++17 replay, the five-case Python verifier, and exact
verification logs. Each verifier uses only its language's standard
library. The mathematical proof explains why the bounded enumeration is
exhaustive and why every recorded exclusion implies the asserted result.


\clearpage

# Uniform necklace irreducibility and the exact prime-power classification

## Exact scope and main theorem

Put
\[
P_N(X)=\sum_{a\mid N}\mu(a)X^{N/a}.
\]
Thus \(P_N/N\) is the usual necklace polynomial, while \(P_N\) is its integral numerator. For a prime \(p\) and \(r\geq1\),
\[
P_{p^r}(X)=X^{p^r}-X^{p^{r-1}}.
\]

A uniform statement proved here applies to indices with arbitrarily many
distinct prime factors.

**Main uniform theorem.** Let \(N\geq2\), let \(q\) be prime,
and let \(e\geq0\). If
\[
 q\nmid N\qquad\text{or}\qquad q^{2^e}\geq2^{\omega(N)},
\]
then both \(P_N(X^u)-q^{2^e}\) and \(P_N(X^u)+q^{2^e}\) are irreducible
over \(\mathbb Q\) for every \(u\geq1\), apart from the following exact
dyadic exceptions: \(N=2^r,q=2\), with the negative constant at \(e=0\),
or the positive constant at \(e=2\) when \(2^{r-1}u\) is even.
Here \(\omega(N)\) is the number of distinct prime divisors of \(N\).
Every exceptional irreducible factor is displayed in Theorem 1 below.

In particular,
\[
 \boxed{P_N(X^u)\pm2^{2^e}\text{ is irreducible for every odd }N>1,
        \text{ every }u\geq1,\text{ and every }e\geq0.}
\]
Section 8 proves this theorem uniformly. The next theorem supplies the
complete classification at every prime-power index, including the even
indices and every exceptional irreducible factor.

**Theorem 1.** Let \(p,q\) be any primes, let \(r,u\geq1\), and let \(e\geq0\). Set
\[
d=p^{r-1}u,\qquad C=q^{2^e}.
\]
The complete irreducibility classification over \(\mathbb Q\) of both polynomials
\[
P_{p^r}(X^u)-C=X^{pd}-X^d-C,
\qquad
P_{p^r}(X^u)+C=X^{pd}-X^d+C
\]
is as follows.

1. If \(p\) is odd, both polynomials are irreducible, for every choice of \(q,r,u,e\).
2. If \(p=2\), the polynomial with negative constant term is irreducible except when \(q=2,e=0\). In that exception its complete irreducible factorization is
   \[
   X^{2d}-X^d-2=(X^d-2)
   \prod_{\substack{a\mid2d\\a\nmid d}}\Phi_a(X).
   \]
3. If \(p=2\), the polynomial with positive constant term is irreducible except when \(q=2,e=2\) and \(d\) is even. In that exception:

   - if \(d=2v\) with \(v\) odd, the complete irreducible factorization is
     \[
     X^{4v}-X^{2v}+16
      =(X^{2v}-3X^v+4)(X^{2v}+3X^v+4);
     \]
   - if \(d=4h\), the complete irreducible factorization is
     \[
     X^{8h}-X^{4h}+16
      =(X^{4h}-3X^{2h}+4)
       (X^{2h}-X^h+2)(X^{2h}+X^h+2).
     \]

Every displayed factor is irreducible. There are no implicit lower bounds, exceptional prime lists, or finite verification assumptions in this theorem.

The new uniform step, beyond the previously supplied dyadic and cubic cases, treats every odd prime \(p\) at once. The same argument actually treats every odd integer in place of \(p\). The dyadic boundary is included with a complete factorization so that the statement covers all prime-power indices without an omitted prime.

## 1. The two composition facts used

Let \(f\in\mathbb Q[Y]\) be irreducible, let \(\alpha\) be a root, and put \(K=\mathbb Q(\alpha)\). Capelli's composition lemma says
\[
f(X^v)\text{ is irreducible over }\mathbb Q
\quad\Longleftrightarrow\quad
X^v-\alpha\text{ is irreducible over }K.
\]
The binomial criterion in characteristic zero says that \(X^v-\alpha\) is irreducible precisely when
\[
\alpha\notin K^\ell\quad\text{for every prime }\ell\mid v,
\]
and additionally
\[
\alpha\notin-4K^4\quad\text{if }4\mid v.
\]
In particular, proving that neither \(\alpha\) nor \(-\alpha\) is a square excludes both the square obstruction and the last obstruction, since
\[
\alpha=-4\gamma^4\implies-\alpha=(2\gamma^2)^2.
\]

If \(N_{K/\mathbb Q}(\alpha)=\pm q^k\), an equality \(\alpha=\beta^\ell\) forces \(\ell\mid k\), by taking the \(q\)-adic valuation of the norm. When \(k=2^e\), this excludes every odd prime \(\ell\).

We also use the following particularly convenient consequence. If \(f\) is monic irreducible and \(|f(0)|\) is prime, then \(f(X^v)\) is irreducible for every \(v\geq1\). Indeed, for \(\beta^v=\alpha\), set
\[
h=[\mathbb Q(\beta):\mathbb Q(\alpha)]\leq v.
\]
Norms give
\[
N_{\mathbb Q(\beta)/\mathbb Q}(\beta)^v
 =N_{K/\mathbb Q}(\alpha)^h.
\]
The valuation at the prime \(|f(0)|\) gives \(v\mid h\), hence \(h=v\). Therefore \([\mathbb Q(\beta):\mathbb Q]=v\deg f\), as required. This argument includes the exceptional fourth-power condition automatically.

## 2. Irreducibility of the seed trinomials

**Lemma 2.** Let \(q\) be prime, \(k\geq1\), and \(n\geq2\). The polynomials
\[
Y^n-Y+q^k,\qquad Y^n-Y-q^k
\]
are irreducible over \(\mathbb Q\), with the sole exception
\[
q=2,\quad k=1,\quad n\text{ even},\quad Y^n-Y-2.
\]
In that exception the quotient
\[
R_n(Y)=\frac{Y^n-Y-2}{Y+1}
\]
is monic irreducible with constant term \(-2\).

**Proof.** First suppose \(q^k>2\). If \(|z|\leq1\), then
\[
|z^n-z|\leq|z|^n+|z|\leq2<q^k.
\]
Thus all roots of either polynomial lie strictly outside the closed unit disk. If the polynomial factored nontrivially in \(\mathbb Z[Y]\), both monic factors would have nonzero integer constant terms of absolute value greater than one. Since their product is \(\pm q^k\), both constants would be divisible by \(q\). Modulo \(q\), their product would therefore be divisible by \(Y^2\). This is impossible because
\[
Y^n-Y\pmod q
\]
has a simple zero at \(Y=0\).

Suppose \(q^k=2\). No root has modulus less than one. For \(Y^n-Y-2\), a unit-modulus root must satisfy \(|z+2|=1\), forcing \(z=-1\); this is a root exactly when \(n\) is even. For \(Y^n-Y+2\), a unit-modulus root must satisfy \(|z-2|=1\), forcing \(z=1\), which is not a root. Hence the preceding factor-constant argument applies except to the indicated even-degree negative-constant polynomial.

In that remaining case \(-1\) is a simple root, because the derivative there is \(-n-1\ne0\), and every other root lies strictly outside the unit disk. The quotient \(R_n\) has constant term \(-2\). A factorization of \(R_n\) would give two nonzero integer constants of absolute value greater than one whose product has absolute value two, a contradiction. \(\square\)

This elementary argument reproduces the relevant seed irreducibility result; compare Koley–Reddy, Theorem 2, for the prime-power-constant trinomials. No unproved seed irreducibility is being assumed.

## 3. A coefficient obstruction to squares in odd degree

**Lemma 3.** Let \(n\geq3\) be odd, let \(c\in\mathbb Z\), and suppose
\[
f(Y)=Y^n-Y-c
\]
is irreducible. If \(\alpha\) is a root and \(K=\mathbb Q(\alpha)\), then neither \(\alpha\) nor \(-\alpha\) is a square in \(K\).

**Proof.** Suppose \(\alpha=\beta^2\) with \(\beta\in K\). The element \(\beta\) is integral, and \(\mathbb Q(\beta)=K\), since \(\alpha=\beta^2\) generates \(K\). Let \(g\in\mathbb Z[X]\) be its monic minimal polynomial, of degree \(n\). The roots give
\[
f(X^2)=-g(X)g(-X).
\]
Write
\[
g(X)=A(X^2)+XB(X^2),
\qquad A,B\in\mathbb Z[Y].
\]
Then
\[
Y^n-Y-c=YB(Y)^2-A(Y)^2.\tag{1}
\]
In characteristic two, the even-power terms of the right side come entirely from \(A(Y)^2\), and the odd-power terms entirely from \(YB(Y)^2\). Since \(n\) is odd, comparison with the left side shows
\[
A(Y)\equiv A(0)\pmod2,\qquad
B(Y)\equiv Y^{(n-1)/2}+1\pmod2.
\]
In particular \(A'(0)\) is even and \(B(0)\) is odd. Comparing the coefficient of \(Y\) in (1) gives
\[
-1=B(0)^2-2A(0)A'(0)\equiv1\pmod4,
\]
a contradiction.

The element \(-\alpha\) has irreducible minimal polynomial
\[
-f(-Y)=Y^n-Y+c,
\]
which has exactly the same form. The same argument applies. \(\square\)

The calculation is related to Selmer's classical method for \(f(X^2)\). Here the entire special case needed for arbitrary odd seed degree has been proved, including even constant terms; it is not inferred from numerical checks.

**Corollary 4.** For every odd \(n\geq3\), every prime \(q\), every \(e\geq0\), and every \(v\geq1\), both
\[
X^{nv}-X^v-q^{2^e},\qquad
X^{nv}-X^v+q^{2^e}
\]
are irreducible over \(\mathbb Q\).

**Proof.** Lemma 2 proves seed irreducibility. Norms exclude every odd-prime power in the root field. Lemma 3 excludes squares of either sign, and hence the exceptional fourth-power condition. Capelli's criterion proves the conclusion for every \(v\). \(\square\)

This proves Theorem 1 for every odd prime \(p\), after taking \(n=p\) and \(v=d\).

## 4. The dyadic prime and every exceptional factor

For completeness, we prove the precise quadratic cases needed for Theorem 1, rather than invoking the previously supplied full integer-level classification.

Consider
\[
f_-(Y)=Y^2-Y-q^{2^e}.
\]
By Lemma 2 it is irreducible except for \(q=2,e=0\). In an irreducible case a root \(\alpha\) has norm \(-q^{2^e}<0\). Therefore neither \(\alpha\) nor \(-\alpha\) is a square, since the degree is even. Odd-prime powers are excluded by the norm valuation, so all \(f_-(X^d)\) are irreducible. In the exceptional case
\[
f_-(X^d)=(X^d-2)(X^d+1).
\]
The first factor is Eisenstein at two, and the exact cyclotomic factorization of the second is the product in Theorem 1.

Next consider
\[
f_+(Y)=Y^2-Y+q^{2^e}.
\]
It is irreducible by Lemma 2. Its root field \(K\) is imaginary quadratic, and a root \(\alpha\) has trace one and norm \(q^{2^e}\). Odd-prime power obstructions are again excluded by norms.

If \(\alpha=\beta^2\), integrality gives integers
\[
t=\operatorname{Tr}(\beta),\qquad b=N(\beta)>0
\]
such that
\[
t^2-2b=1,\qquad b^2=q^{2^e}.\tag{2}
\]
For \(e=0\), the second equation is impossible. For \(e\geq1\), we have \(b=q^{2^{e-1}}\), and \(t\) is odd. Write \(|t|=2a+1\), where \(a\geq1\). Equation (2) becomes
\[
q^{2^{e-1}}=2a(a+1).
\]
Since \(a\) and \(a+1\) are coprime, a prime power on the left forces
\[
q=2,\quad a=1,\quad b=4,\quad e=2.
\]
Conversely, when \(q=2,e=2\), a root of \(Y^2-Y+16\) is the square of an element with trace three and norm four, as the displayed factorization below also shows.

The remaining binomial obstruction is impossible for every trace-one quadratic integer. Indeed, if \(\alpha=-4\gamma^4\), put \(\delta=2\gamma\). Then \(\delta^4=-4\alpha\) is integral, so \(\delta\) is integral. Write \(s=\operatorname{Tr}(\delta)\), \(t=N(\delta)\), both integers. Taking traces yields
\[
s^4-4s^2t+2t^2=-4.
\]
Modulo four, \(s\) must be even; modulo sixteen, this then gives
\[
t^2\equiv6\pmod8,
\]
which is impossible.

Thus \(f_+(X^d)\) is irreducible unless \(q=2,e=2\) and \(d\) is even. Write \(d=2v\). The exact identity is
\[
X^{4v}-X^{2v}+16
 =(X^{2v}-3X^v+4)(X^{2v}+3X^v+4).\tag{3}
\]

We check every factor, including the second factor when \(v\) is even. Put
\[
g_-(Y)=Y^2-3Y+4,\qquad g_+(Y)=Y^2+3Y+4.
\]
Both have discriminant \(-7\), so are irreducible. For a root \(\theta\) of \(g_-\), a hypothetical square root in its quadratic field would have integer trace \(s\) and norm \(t\in\{2,-2\}\). The trace equation
\[
s^2-2t=3
\]
would require \(s^2=7\) or \(s^2=-1\), both impossible. Odd-prime powers are excluded by the norm \(N(\theta)=4\). Finally, if \(\theta=-4\gamma^4\), norms would give
\[
4=16N(\gamma)^4,
\]
which is impossible by the two-adic valuation. Therefore \(g_-(X^v)\) is irreducible for every \(v\geq1\).

For \(g_+\), every composition \(g_+(X^v)\) with \(v\) odd is irreducible: every prime divisor of \(v\) is odd, whereas the norm has valuation two at two. If \(v=2h\), there is the factorization
\[
g_+(X^{2h})=(X^{2h}-X^h+2)(X^{2h}+X^h+2).
\]
Both quadratic seeds \(Y^2\pm Y+2\) have discriminant \(-7\), and have prime constant term two. The norm argument in Section 1 shows that both remain irreducible after every power substitution. Substituting these facts into (3) gives exactly the two exceptional factorization formulas in Theorem 1, and completes its proof.

## 5. A general odd-prime obstruction and further full level families

There is a useful extension beyond exponents that are powers of two. It is convenient to state it because its proof is uniform in the degree and in the prime exponent.

For a monic polynomial \(h\in\mathbb Z[Y]\) with roots \(\gamma_1,\ldots,\gamma_n\), write
\[
\mathcal P_\ell(h)(Y)=\prod_{i=1}^n(Y-\gamma_i^\ell).
\]
This is a monic integer polynomial. Its coefficients are universal integer polynomials in the coefficients of \(h\).

**Lemma 5.** If \(f\in\mathbb Z[Y]\) is monic irreducible and a root of \(f\) is an \(\ell\)-th power in its root field, where \(\ell\) is prime, then
\[
f\equiv\mathcal P_\ell(f)\pmod{\ell^2}.\tag{4}
\]

**Proof.** Let \(\alpha=\beta^\ell\), and let \(g\) be the monic integer minimal polynomial of \(\beta\). Both root fields agree, so \(\deg g=\deg f\), and \(f=\mathcal P_\ell(g)\). In characteristic \(\ell\), the coefficient of each degree in \(\mathcal P_\ell(g)\) is the \(\ell\)-th power of the corresponding coefficient of \(g\). Since the coefficients are integers, it follows that \(f\equiv g\pmod\ell\).

More precisely, if \(C\) is any universal coefficient polynomial for \(\mathcal P_\ell\), its reduction modulo \(\ell\) is a single coefficient variable raised to the \(\ell\)-th power. All formal partial derivatives of \(C\) are therefore divisible by \(\ell\). Consequently changing any coefficient of its argument by a multiple of \(\ell\) changes \(C\) by a multiple of \(\ell^2\). Apply this to \(g\equiv f\pmod\ell\):
\[
f=\mathcal P_\ell(g)\equiv\mathcal P_\ell(f)\pmod{\ell^2}.
\]
\(\square\)

The general use of congruences modulo \(\ell^2\) for Capelli composition problems has a direct published predecessor in Banerjee (2024). We prove the required congruence here and make no priority claim for the congruence method.

**Lemma 6.** Let \(n\geq3\), let \(\ell\leq n\) be an odd prime, and let \(f(Y)=Y^n-Y-c\in\mathbb Z[Y]\) be irreducible. A root of \(f\) is not an \(\ell\)-th power in its root field if either
\[
\ell\nmid c\qquad\text{or}\qquad n\equiv1\pmod\ell.
\]

**Proof.** Let \(\zeta\) be a primitive \(\ell\)-th root of unity. Since \(\ell\) is odd,
\[
\mathcal P_\ell(f)(X^\ell)
 =\prod_{j=0}^{\ell-1}
  (\zeta^{nj}X^n-\zeta^jX-c).
\]
Choose \(b\in\{0,\ldots,\ell-1\}\) with \(n+b\equiv0\pmod\ell\). The contribution from selecting exactly one leading term is
\[
\ell(-1)^b c^{\ell-1-b}X^{n+b}.
\tag{5}
\]
To verify (5), use
\[
\frac{X^\ell+c^\ell}{c+\zeta^jX}
 =\sum_{b=0}^{\ell-1}(-1)^b
 c^{\ell-1-b}\zeta^{jb}X^b
\]
and sum \(\zeta^{j(n+b)}\) over \(j\). The identity is polynomial, so it remains valid at \(c=0\).

No term selecting two or more leading terms can contribute to degree \(n+b\), because
\[
n+b\leq n+\ell-1<2n.
\]
The contribution selecting no leading terms is \(-X^\ell-c^\ell\). Thus the coefficient of \(Y^{(n+b)/\ell}\) in \(\mathcal P_\ell(f)-f\) is exactly
\[
\ell(-1)^b c^{\ell-1-b}.
\]
When \(n=\ell\), the common \(-Y\) term cancels and the same formula holds. When \(n>\ell\), this coefficient is at a degree strictly between one and \(n\), where \(f\) has zero coefficient. It is nonzero modulo \(\ell^2\) if \(\ell\nmid c\); it is also nonzero if \(n\equiv1\pmod\ell\), because then \(b=\ell-1\) and the power of \(c\) is zero. This contradicts Lemma 5 whenever a root is an \(\ell\)-th power. \(\square\)

**Theorem 7.** Let \(n\geq3\) be odd, \(q\) prime, and \(k\geq1\). Suppose that every odd prime \(\ell\mid k\) satisfies
\[
\ell\leq n,
\qquad
\ell\ne q\ \text{or}\ n\equiv1\pmod\ell.
\tag{6}
\]
Then for every \(v\geq1\), both
\[
X^{nv}-X^v-q^k,
\qquad X^{nv}-X^v+q^k
\]
are irreducible over \(\mathbb Q\).

**Proof.** Seed irreducibility follows from Lemma 2. If a prime \(\ell\) does not divide \(k\), the root norm excludes an \(\ell\)-th power. All odd primes dividing \(k\) are handled by Lemma 6 and (6). Lemma 3 excludes the square and exceptional fourth-power obstructions. Capelli finishes the proof for every \(v\). \(\square\)

Consequently, for every odd prime \(p\), every \(r,u\geq1\), and every \(q,k\) satisfying (6) with \(n=p\), both
\[
P_{p^r}(X^u)\pm q^k
\]
are irreducible. Two especially simple whole families are:

- \(q>p\), and every prime divisor of \(k\) is at most \(p\);
- \(q=2\), and every odd prime divisor of \(k\) is at most \(p\).

The exponents \(k\), the indices \(p^r\), and the substitution exponents \(u\) are unbounded. Theorem 1 is the exception-free \(k=2^e\) case for odd \(p\), completed at \(p=2\) by the exact quadratic analysis.

## 6. A further all-degree negative-constant family

The even seed degrees with negative constant require no additional square calculation. Combining the preceding proof with the negative norm gives the following complete statement.

**Corollary 8.** For all \(n\geq2\), all primes \(q\), all \(e\geq0\), and all \(v\geq1\),
\[
X^{nv}-X^v-q^{2^e}
\]
is irreducible except precisely when \(n\) is even and \(q=2,e=0\). In those exceptions,
\[
X^{nv}-X^v-2
 =R_n(X^v)
  \prod_{\substack{a\mid2v\\a\nmid v}}\Phi_a(X),
\qquad R_n(Y)=\frac{Y^n-Y-2}{Y+1},
\]
and every displayed factor is irreducible.

Indeed, when \(n\) is even and the seed is irreducible, the norm of a root and of its negative is \(-q^{2^e}<0\), excluding both squares. In the exceptional case, Lemma 2 and the prime-constant-term norm argument show that \(R_n(X^v)\) is irreducible for every \(v\).

The positive-constant case also has a complete all-degree theorem when the constant is an odd prime power.

**Corollary 9.** For every \(n\geq2\), every odd prime \(q\), every \(e\geq0\), and every \(v\geq1\), both
\[
X^{nv}-X^v-q^{2^e},\qquad X^{nv}-X^v+q^{2^e}
\]
are irreducible over \(\mathbb Q\).

Only the even degrees \(n=2m\geq4\) with positive constant remain to be justified; odd degrees and degree two were proved above. Suppose a root of \(Y^{2m}-Y+c\), with \(c\) odd, were a square in its root field. The same minimal-polynomial argument gives
\[
Y^{2m}-Y+c=A(Y)^2-YB(Y)^2,
\]
where \(A\) is monic of degree \(m\), and \(\deg B\leq m-1\). Modulo two,
\[
A(Y)\equiv Y^m+1,\qquad B(Y)\equiv1.
\]
Because \(m\geq2\), the coefficient of \(Y^m\) in \(A(Y)^2\) is two modulo four: the two endpoint terms contribute \(2A(0)\), while every other term is divisible by four. The coefficient of \(Y^m\) in \(YB(Y)^2\) is divisible by four: the relevant coefficient of \(B(Y)^2\) has positive degree, every positive-degree coefficient of \(B\) is even, and the cross terms have a further factor two. This contradicts the zero coefficient of \(Y^m\) in the trinomial.

For the negative of the root, the reflected polynomial is \(Y^{2m}+Y+c\). The same reductions modulo two force \(A'(0)\) even and \(B(0)\) odd. Its coefficient of \(Y\) would therefore be
\[
2A(0)A'(0)-B(0)^2\equiv-1\pmod4,
\]
contrary to its actual value \(+1\). Thus neither sign of the root is a square. Norms and Capelli complete the proof. This is the relevant odd-constant special case of Selmer's Theorem 4, with the needed calculation supplied explicitly.

## 7. The cubic seed at every prime base and every 2,3-smooth exponent

The exclusion in Theorem 7 of the coincidence \(q=\ell=3\) when \(n=3\)
can be removed by an exact trace calculation.

**Lemma 10.** Let \(q\) be any prime, let \(k\geq1\), and let
\(c=\pm q^k\). A root of \(Y^3-Y-c\) is not a cube in its root field.

**Proof.** Suppose \(\alpha=\beta^3\). Seed irreducibility and
\(\mathbb Q(\alpha)=\mathbb Q(\beta)\) give a monic integral minimal polynomial
\[
 g(X)=X^3-tX^2+sX-v
\]
for \(\beta\), where \(v^3=c\). In particular, if \(3\nmid k\),
the norm already gives a contradiction. The sum of the cubes of the roots
of \(g\) is the trace of \(\alpha\), namely zero. Thus
\[
 t^3-3ts+3v=0.
\]
It follows that \(t=3z\) for an integer \(z\), and
\[
 v=3z(s-3z^2).
\tag{7}
\]
If \(q\ne3\), equation (7) contradicts \(v=\pm q^{k/3}\).

Suppose therefore that \(q=3\), and put \(w=s-3z^2\).
The pairwise products of the conjugates of \(\alpha\) sum to \(-1\).
Applying the same cubic power-sum identity to the three pairwise products
of the conjugates of \(\beta\) gives
\[
 s^3-3tsv+3v^2=-1.
\tag{8}
\]
Reducing (8) modulo three shows \(s\equiv-1\pmod3\), and therefore
\(w\equiv-1\pmod3\). Equation (7) and the prime-power form of \(v\)
force \(w=\pm3^b\) for an integer \(b\geq0\). Consequently \(w=-1\).
As \(v\ne0\), we also have \(z\ne0\). Substitute
\(s=3z^2-1\), \(t=3z\), and \(v=-3z\) into (8). Its left-hand side is
\[
 -1+9z^2+54z^4+27z^6>-1,
\]
a contradiction. This proves the lemma for both signs of \(c\). \(\square\)

**Corollary 11.** For every prime \(q\), all integers \(a,b\geq0\),
and all integers \(r,u\geq1\), both polynomials
\[
 P_{3^r}(X^u)-q^{2^a3^b},
 \qquad P_{3^r}(X^u)+q^{2^a3^b}
\]
are irreducible over \(\mathbb Q\), with no exceptions.

Indeed, the cubic seed is irreducible by Lemma 2; Lemma 3 excludes square
and exceptional fourth-power obstructions, Lemma 10 excludes cubes, and
the norm excludes every other prime power. Capelli's criterion then applies
to every substitution exponent \(3^{r-1}u\).

This corollary includes the previously treated prime base \(q=3\) without
any restriction on the power of three in the exponent. It is a uniform
trace argument, and uses no finite verification input.

## 8. Uniform theorems for all necklace indices

### 8.1 A coefficient-gap obstruction to square roots

**Lemma 12.** Let \(F\in\mathbb Z[Y]\) be monic and odd, with
\(\deg F\geq3\), and suppose every coefficient of \(F\) belongs to
\(\{-1,0,1\}\), with a nonzero coefficient of \(Y\). If
\(F(Y)-c\) is irreducible for an integer \(c\), neither a root nor its
negative is a square in the root field.

This lemma is a direct specialization of Selmer's criterion (10.3),
on p. 300 of his 1956 paper: an irreducible monic polynomial whose first
nonzero coefficient below the leading term is odd and has an even
degree gap remains irreducible under \(Y\mapsto Y^2\). Apply that
criterion to \(F(Y)-c\) and \(F(Y)+c\). The coefficient proof below
also records the local obstruction needed for the even-index argument.

**Proof.** The argument preceding equation (1) applies to every monic
irreducible polynomial of odd degree. A square root would therefore imply
\[
 F(Y)-c=YB(Y)^2-A(Y)^2
 \qquad (A,B\in\mathbb Z[Y]).
\tag{9}
\]
Since \(F\) is odd, comparison of even-degree coefficients modulo two
shows that every nonconstant coefficient of \(A\) is even. Consequently
every positive-degree coefficient of \(A^2\) is divisible by four.
The nonzero linear coefficient of \(F\) also shows that \(B(0)\) is odd.

If the linear coefficient of \(F\) is \(-1\), equation (9) gives the
same immediate contradiction \(-1\equiv B(0)^2\equiv1\pmod4\) as
Lemma 3.

Suppose its linear coefficient is \(+1\). Let \(t\geq3\) be the least
nonlinear exponent with nonzero coefficient in \(F\), and put
\(s=(t-1)/2\). The coefficient at exponent \(t\) is \(\pm1\).
Reducing (9) modulo two, the coefficients \(B_1,\ldots,B_{s-1}\) are
even, while \(B_s\) is odd. Hence
\[
 [Y^s]B(Y)^2
 =2B_0B_s+\sum_{i=1}^{s-1}B_iB_{s-i}
 \equiv2\pmod4.
\]
But \(2\leq s+1<t\), so \([Y^{s+1}]F=0\) by the definition of
\(t\). The coefficient of \(Y^{s+1}\) in (9) would therefore be both
zero and two modulo four, a contradiction.

Finally, the negative of a root has minimal polynomial \(F(Y)+c\),
because \(F\) is odd. The same calculation applies without change.
\(\square\)

### 8.2 The even-index companion to the coefficient-gap lemma

**Lemma 12 bis.** Let \(H\in\mathbb Z[Y]\) be monic and odd of
degree \(s\geq3\), with coefficients in \(\{-1,0,1\}\) and nonzero
linear coefficient. If
\[
 H(Y^2)-H(Y)+c
\]
is irreducible for an integer \(c\), neither a root nor its negative
is a square in the root field.

The underlying congruence is the published criterion of Banerjee and
Kundu, Theorem 3, p. 5: for monic irreducible \(f\) of even degree,
reducibility of \(f(X^2)\) implies
\(f(X^2)\equiv f(X)f(-X)\pmod4\). Their proof explicitly applies
to arbitrary integer coefficients. Applied to
\(f=H(X^2)\pm H(X)+c\), this gives the coefficient obstructions
below. The displayed argument supplies this application in full;
no assertion of historical priority for the companion statement is made.

**Proof.** Write \(\varepsilon\in\{0,1\}\) for the parity of \(c\),
and let \(\sigma\in\{-1,1\}\). A square root in the root field of
the irreducible polynomial
\[
 f_\sigma(Y)=H(Y^2)+\sigma H(Y)+c
\]
would give
\[
 f_\sigma(Y)=A(Y)^2-YB(Y)^2,
\]
where \(A\) is monic of degree \(s\), and \(\deg B\leq s-1\).
This follows by decomposing the monic degree-\(2s\) minimal polynomial
of the square root into its even and odd parts, exactly as before.
Reduction modulo two gives
\[
 A\equiv H+\varepsilon,\qquad B^2\equiv H/Y\pmod2.
\tag{10}
\]

The coefficient of \(Y^s\) in \(A^2\) is \(2\varepsilon\) modulo
four. Indeed, the endpoints give \(2A_0A_s\), and each other pair has
a positive even index, whose coefficient of \(A\) is even; the paired
cross term is therefore divisible by four. The coefficient of \(Y^s\)
in \(YB^2\) is one modulo four: the coefficient
\(B_{(s-1)/2}\) is odd, every coefficient of \(B\) above it is even,
and every noncentral paired product contributing to \([Y^{s-1}]B^2\)
has such an even factor. Thus the coefficient of \(Y^s\) forces
\[
 \sigma\equiv2\varepsilon-1\pmod4.
\]
As both sides are \(\pm1\), this leaves exactly the sign
\(\sigma=2\varepsilon-1\).

The coefficient of \(Y\) on the right is also
\(2A_0A_1-B_0^2\equiv2\varepsilon-1=\sigma\pmod4\).
If the linear coefficient of \(H\) is \(-1\), the actual coefficient
is \(-\sigma\), a contradiction.

If the linear coefficient is \(+1\), let \(t\geq3\) be the first
nonlinear exponent of \(H\), and put \(r=(t+1)/2\). Since
\(2\leq r<t\), the coefficient of \(Y^r\) in \(f_\sigma\) is one
when \(r=2\), and zero otherwise. By (10), the same is true modulo
four for \([Y^r]A^2\): below exponent \(t\), its only odd
nonconstant coefficient is \(A_1\). In contrast,
\[
 [Y^{r-1}]B^2\equiv2B_0B_{r-1}\equiv2\pmod4,
\]
because \(B_1,\ldots,B_{r-2}\) are even and \(B_{r-1}\) is odd.
This gives a contradiction at coefficient \(Y^r\).

Finally, reflection \(Y\mapsto-Y\) exchanges the two signs
\(\sigma\), since \(H\) is odd. Both a root and its negative are
therefore excluded from being squares. The argument imposed no parity
restriction on \(c\). \(\square\)

### 8.3 The classical trace divisibility, with a complete proof

**Lemma 13.** If a monic integer polynomial of degree \(d\) divides
\(P_m(Y)-c\), then \(m\mid cd\). In particular, if
\(\gcd(m,c)=1\), the polynomial \(P_m(Y)-c\) is irreducible.

**Proof.** Let \(A\) be the integral companion matrix of the monic
divisor. Its characteristic polynomial annihilates \(A\), so
\(P_m(A)=cI_d\). Every integral matrix satisfies the necklace trace
divisibility
\[
 m\mid\sum_{a\mid m}\mu(a)\operatorname{Tr}(A^{m/a}).
\tag{11}
\]
For completeness, put \(D(T)=\det(I-TA)\). The formal power series
\(D(T)^{-1}\) belongs to \(1+T\mathbb Z[[T]]\), and therefore has a
unique expansion
\[
 D(T)^{-1}=\prod_{j\geq1}(1-T^j)^{-b_j},\qquad b_j\in\mathbb Z.
\]
The integers \(b_j\) are obtained successively by matching the
coefficient of \(T^j\); at each step later factors have no effect on
that coefficient. Logarithmic differentiation gives
\[
 \operatorname{Tr}(A^n)=\sum_{j\mid n}j b_j.
\]
Möbius inversion proves (11). Taking the trace of \(P_m(A)=cI_d\)
now yields \(m\mid cd\). When \(\gcd(m,c)=1\), every nonconstant
monic divisor has degree at least \(m\), proving irreducibility.
\(\square\)

The trace divisibility is the classical matrix necklace congruence.
Schur states its power-sum form in Theorems I and II on p. 433 of his
1937 paper, explicitly credits W. Jänichen's 1921 paper, and gives
the formal Euler-product argument in Section 2, pp. 435–437.
The Atlas already uses its coprime-level consequence, with Schur and
Mazur–Petrenko as references. The proof above is included to make the
additional power-substitution conclusion self-contained.

### 8.4 The uniform theorem and its complete proof

**Theorem 14.** Let \(N\geq2\), let \(q\) be prime, and let
\(e\geq0\). Suppose
\[
 q\nmid N\quad\text{or}\quad q^{2^e}\geq2^{\omega(N)}.
\tag{12}
\]
Then, for every integer \(u\geq1\), both polynomials
\[
 P_N(X^u)-q^{2^e},\qquad P_N(X^u)+q^{2^e}
\]
are irreducible over \(\mathbb Q\), except precisely for the dyadic
cases in Theorem 1: \(N=2^r,q=2\), with negative constant at \(e=0\),
or positive constant at \(e=2\) and \(2^{r-1}u\) even. Their complete
irreducible factorizations are those displayed there.

**Proof.** Write \(m=\operatorname{rad}(N)\) and \(D=N/m\). Then
\[
 P_N(X^u)=P_m(X^{Du}).
\]
The case \(m=2\) is exactly the dyadic classification already proved
in Theorem 1, so assume \(m>2\). The integer \(m\) is squarefree.
Thus \(P_m\) is monic, every coefficient is in \(\{-1,0,1\}\), and its
linear coefficient is \(\mu(m)=\pm1\). There are exactly
\(2^{\omega(N)}\) nonzero coefficients. Also
\(P_m(1)=P_m(-1)=0\). For odd \(m\), the latter identity follows
from oddness; for \(m=2s>2\), use
\(P_m(Y)=P_s(Y^2)-P_s(Y)\), with \(s>1\) odd.

Put \(C=q^{2^e}\). If \(q\nmid N\), Lemma 13 proves the
irreducibility of both seeds \(P_m(Y)\pm C\).

Otherwise, condition (12) gives \(C\geq2^{\omega(N)}\). For
\(|z|<1\), the sum of the absolute values of the terms of \(P_m(z)\)
is strictly smaller than \(2^{\omega(N)}\), so neither seed has a
root there. A root on \(|z|=1\) could occur only in the equality case
\(C=2^{\omega(N)}\), and equality in the triangle inequality would
force every signed monomial to point in the real direction of \(\pm C\).
In particular, the linear term \(\mu(m)z\) would be real, forcing
\(z=\pm1\). This contradicts \(P_m(\pm1)=0\). All seed roots
therefore lie strictly outside the closed unit disk.

As in Lemma 2, a nontrivial monic factorization would give two constant
terms divisible by \(q\), since their absolute values exceed one and
their product has absolute value \(q^{2^e}\). Modulo \(q\), this would
force \(Y^2\mid P_m(Y)\), contradicting its linear coefficient
\(\mu(m)=\pm1\). Thus both seeds are irreducible in this case too.

For odd \(m\), Lemma 12 excludes squares of both signs of a seed root.
For even \(m=2s>2\), apply Lemma 12 bis with \(H=P_s\); its hypotheses
hold because \(s\) is odd and squarefree, with \(s\geq3\).
The norm has absolute value \(q^{2^e}\), so it excludes every odd-prime
power. The negative-square exclusion also excludes the exceptional
\(-4K^4\) obstruction. Capelli's criterion therefore proves
irreducibility after every substitution exponent \(Du\), as required.
\(\square\)

This proves, without any bound on the index, the following full families:

- \(P_N(X^u)\pm2^{2^e}\), for every odd \(N>1\), every \(u\geq1\),
  and every \(e\geq0\);
- \(P_N(X^u)\pm q^{2^e}\), for every \(N\geq2\) coprime to the
  arbitrary prime \(q\), every \(u\geq1\), and every \(e\geq0\);
- the same polynomials for every \(N\geq2\), including indices divisible
  by \(q\), whenever \(q^{2^e}\geq2^{\omega(N)}\), with exactly the
  stated dyadic exceptions and complete factorizations.

The first two conclusions have no restriction on the number of distinct
prime factors of \(N\). The size condition in the third is explicit;
no assertion is made about cases that satisfy neither alternative in
(12).

### 8.5 Composite levels and a trace obstruction to higher powers

For an integer \(C\) with \(|C|>1\), define its maximal power exponent by
\[
 h(C)=\gcd\{v_p(|C|):p\mid C\}.
\]
Thus \(h(C)=1\) exactly when \(|C|\) is not a proper integral power.

**Theorem 15.** Let \(N\geq2\) and let \(C\in\mathbb Z\) satisfy
\(|C|>1\) and \(\gcd(N,C)=1\). If every prime divisor of \(h(C)\)
divides \(2N\), then
\[
 P_N(X^u)-C
\]
is irreducible over \(\mathbb Q\) for every \(u\geq1\).

**Proof.** Again put \(m=\operatorname{rad}(N)\). Lemma 13 proves
that \(f(Y)=P_m(Y)-C\) is irreducible. Let \(\alpha\) be a root,
and let \(K=\mathbb Q(\alpha)\), of degree \(m\).

We first exclude every prime power whose exponent is a prime divisor of
\(m\). If \(\ell\mid m\) is prime and \(\alpha=\beta^\ell\) with
\(\beta\in K\), then \(\mathbb Q(\beta)=K\), and \(\beta\) is an
algebraic integer of degree \(m\). Since \(\ell\mid m\),
\[
 P_{m\ell}(Y)=P_m(Y^\ell),
\]
and consequently \(P_{m\ell}(\beta)=C\). The minimal polynomial of
\(\beta\) is a monic divisor of \(P_{m\ell}(Y)-C\). Lemma 13 gives
\[
 m\ell\mid Cm,
\]
so \(\ell\mid C\), contrary to \(\gcd(m,C)=1\).

The norm of \(\alpha\) has absolute value \(|C|\). If \(\alpha\)
were an \(\ell\)-th power for any prime \(\ell\), every prime
valuation of \(|C|\) would be divisible by \(\ell\); hence
\(\ell\mid h(C)\). By hypothesis, every such prime is either two or
a divisor of \(m\). The latter primes have just been excluded.
If \(m\) is odd, Lemma 12 excludes squares of both signs, and also
excludes the exceptional \(-4K^4\) obstruction.

If \(m\) is even, the trace argument already excludes squares because
\(2\mid m\). Moreover \(C\) is odd, and
\[
 f(X^4)=P_{4m}(X)-C
\]
is irreducible by Lemma 13, since \(\gcd(4m,C)=1\). By Capelli's
criterion this excludes the exceptional \(-4K^4\) obstruction as well.
Thus every required obstruction is excluded in both parities.
Capelli's criterion proves every power substitution of \(f\), including
the exponent \(uN/m\) required here.
\(\square\)

For prime-power levels, Theorem 15 has the particularly transparent form:
for every \(N\geq2\), if \(q\nmid N\) and every odd prime divisor of \(k\) divides \(N\),
then both \(P_N(X^u)\pm q^k\) are irreducible for all \(u\geq1\).
For example,
\[
 P_N(X^u)\pm2^{\,2^aN^b}
\]
is irreducible for every odd \(N>1\), all \(a,b\geq0\), and all
\(u\geq1\). Composite values of \(C\) are allowed as well; no
prime-power hypothesis occurs in Theorem 15 itself.

**Corollary 16.** Let \(N\geq2\), let \(C\in\mathbb Z\) satisfy
\(\gcd(N,C)=1\), and let \(u\geq1\) have all its prime factors
among those dividing \(2N\). Then
\[
 P_N(X^u)-C
\]
is irreducible over \(\mathbb Q\). In particular, every coprime
integer level remains irreducible after every dyadic substitution
\(u=2^e\), with \(e\geq0\).

**Proof.** For odd \(N\), Lemma 13 gives seed irreducibility at level
\(C\). The trace argument in the proof of Theorem 15 excludes an
\(\ell\)-th power for every odd prime \(\ell\mid N\), while Lemma 12 excludes
the square and exceptional fourth-power obstructions. Every prime
dividing the required substitution exponent \(uN/\operatorname{rad}(N)\)
is among those primes or is two, so Capelli applies.

For even \(N\), every prime divisor of \(u\) already divides \(N\).
The identity \(P_N(X^u)=P_{Nu}(X)\) follows directly from the Möbius
formula, because \(N\) and \(Nu\) have the same squarefree divisors.
The level \(C\) is still coprime to \(Nu\), so Lemma 13 finishes
this case. \(\square\)

At the boundary index \(N=1\), one has \(P_1(X)=X\). Thus
\(P_1(X^{2^e})+1=\Phi_{2^{e+1}}(X)\) is irreducible for every
\(e\geq0\), while \(P_1(X^{2^e})-1\) is irreducible only when
\(e=0\). For \(e\geq1\), its complete irreducible factorization is
\[
 X^{2^e}-1=\prod_{j=0}^{e}\Phi_{2^j}(X).
\]
Consequently the positive unit level after a dyadic substitution is
irreducible for every index \(N\geq1\); the negative unit level has
exactly the stated boundary exceptions.

### 8.6 A reducible level below the size bound, completely factored

The seed condition in Theorem 14 cannot be discarded. At index six and
level three, one has the exact identity
\[
 P_6(X)-3
 =(X^2-X+1)(X^4+X^3-2X-3).
\tag{13}
\]
This example has \(3\mid6\) and \(3<2^{\omega(6)}=4\), so it lies
outside both alternatives of (12).

The quartic
\[
 G(X)=X^4+X^3-2X-3
\]
is irreducible modulo two. Its reduction \(X^4+X^3+1\) has no root
in \(\mathbb F_2\), and its remainder on division by the only monic
irreducible quadratic \(X^2+X+1\) is \(X\). A reducible quartic without
a linear factor would have two quadratic factors, so these checks prove
irreducibility. Since \(|G(0)|=3\) is prime, the norm argument in
Section 1 shows that \(G(X^d)\) is irreducible for every \(d\geq1\).

Consequently the entire family of indices
\(N=2^a3^b\), with \(a,b\geq1\), has the following complete
irreducible factorization at level three, for every \(u\geq1\).
Put \(d=2^{a-1}3^{b-1}u\). Then
\[
 \boxed{
 P_{2^a3^b}(X^u)-3
 =G(X^d)
  \prod_{\substack{t\mid d\\\gcd(6,d/t)=1}}\Phi_{6t}(X).
 }
\]
Indeed, \(P_{2^a3^b}(X^u)=P_6(X^d)\), and
\(\Phi_6(X^d)=\prod_{t\mid d,\,\gcd(6,d/t)=1}\Phi_{6t}(X)\).
The latter identity follows by classifying the orders of roots of unity
whose \(d\)-th powers have order six. Each displayed factor is
irreducible, so this is a complete factorization for every parameter in
the stated family.

## Sources and provenance

- Elizabeth Rowlinson, *New proofs for two theorems of Capelli*, Canadian Mathematical Bulletin **7** (1964), 431–433, [DOI 10.4153/CMB-1964-042-9](https://doi.org/10.4153/CMB-1964-042-9). This is a source for Capelli's composition lemma.
- A. Schinzel, *Solved and unsolved problems on polynomials*, in *Panoramas of Mathematics*, Banach Center Publications **34** (1995), 149–159, the opening theorem on p. 149, [primary text](https://bibliotekanauki.pl/articles/1359644.pdf). This supplies the general-field binomial criterion, including the exceptional \(-4K^4\) case; Rowlinson supplies the composition lemma.
- E. S. Selmer, *On the irreducibility of certain trinomials*, Mathematica Scandinavica **4** (1956), 287–302, especially Sections 9--10 and Theorem 4, [DOI 10.7146/math.scand.a-10478](https://doi.org/10.7146/math.scand.a-10478). Lemma 12 is a direct specialization of his equation (10.3), p. 300; its proof is retained above. The primary scan was inspected. The even-constant hypothesis in his second displayed criterion is \(2\mid b\), rather than \(2\nmid b\).
- B. Koley and A. Satyanarayana Reddy, *Irreducibility criterion for certain trinomials*, [arXiv:1907.03959](https://arxiv.org/abs/1907.03959), Theorem 2. Its seed irreducibility input is reproduced above by the root-location and simple-zero argument.
- P. Banerjee, *Variations on a theorem of Capelli*, International Journal of Number Theory **20** (2024), no. 3, 893–913, [DOI 10.1142/S1793042124500465](https://doi.org/10.1142/S1793042124500465). The publisher's preview establishes the precedent for composition obstructions modulo a prime square; the proof used here is supplied in full.
- P. Banerjee and A. Kundu, *On an irreducibility question concerning palindromic non-cyclotomic 0,1-polynomials*, INTEGERS **24** (2024), A71, Theorem 3, p. 5, [primary text](https://math.colgate.edu/~integers/y71/y71.pdf), [DOI 10.5281/zenodo.13331507](https://doi.org/10.5281/zenodo.13331507). Their general congruence for monic irreducible polynomials of even degree is the published criterion behind the coefficient argument in Lemma 12 bis.
- I. Schur, *Arithmetische Eigenschaften der Potenzsummen einer algebraischen Gleichung*, Compositio Mathematica **4** (1937), 432–444, Theorems I–II, p. 433, and Section 2, pp. 435–437, [primary scan](https://www.numdam.org/item/CM_1937__4__432_0.pdf). These contain the power-sum congruence and Euler-product proof used in Lemma 13. Schur explicitly attributes the underlying theorem to W. Jänichen, *Über die Verallgemeinerung einer Gaußschen Formel aus der Theorie der höheren Kongruenzen*, Sitzungsberichte der Berliner Mathematischen Gesellschaft **20** (1921), 23–29.
- M. Mazur and B. V. Petrenko, *Generalizations of Arnold's version of Euler's theorem for matrices*, Japanese Journal of Mathematics **5** (2010), 183–189, [DOI 10.1007/s11537-010-1023-9](https://doi.org/10.1007/s11537-010-1023-9). The matrix necklace congruence used in Lemma 13 is classical and is proved directly above; the stronger congruence for power transforms also has this published predecessor.

All unbounded conclusions above follow from the displayed proofs. The accompanying exact computations are diagnostic checks of the identities and theorem boundaries, not substitutes for the uniform arguments.


\clearpage

# Balanced continuous dual Hahn: complete polynomial-composition families

This chapter gives a different source of complete function-field results:
arithmetic primitivity of a leading form, combined with a symmetric matrix
pencil. The arithmetic input is a proved Galois-group theorem for Laguerre
polynomials. The function-field conclusions below follow from the elementary
lemmas proved here. No claim of historical priority is intended.

## 1. A primitive leading-form criterion

### Lemma 1

Let \(k\subset\mathbb C\) be a number field, and let
\(F(T,Y)\in k[T,Y]\) be monic of degree \(n\ge2\) in \(Y\), with
total degree \(n\). Suppose its highest homogeneous part is
\[
F_n(T,Y)=\prod_{j=1}^n(Y-\lambda_jT),
\tag{1}
\]
where the \(\lambda_j\) are distinct algebraic numbers. If the Galois group
of \(\prod_j(Z-\lambda_j)\) over \(k\) acts primitively on its roots, then precisely
one of the following holds:

1. \(F\) is absolutely irreducible;
2. \(F\) is a product of \(n\) affine linear polynomials over
   \(\overline{k}\).

**Proof.** Factor \(F\) into absolute irreducible factors over
\(\overline{k}\); an algebraically closed extension from
\(\overline{k}\) to \(\mathbb C\) does not change this factorization.
Because \(F\) is monic in \(Y\), normalize every factor to be monic in
\(Y\). No nonconstant factor can depend only on \(T\). The sum of their
degrees in \(Y\) and the sum of their total degrees are both \(n\), so each
factor has total degree equal to its degree in \(Y\).

By (1), the highest homogeneous part of each factor is the product of a
nonempty subset of the distinct forms \(Y-\lambda_jT\). These subsets
partition \(\{1,\ldots,n\}\). Every automorphism of
\(\overline{k}/k\) permutes the absolute factors, so this
partition is invariant under the arithmetic Galois group of the roots.
Primitivity leaves only the one-block partition or the partition into
singletons. In the first case there is one absolute factor. In the second,
each factor has total degree one. \(\square\)

### Lemma 2

Let \(L,K\) be real symmetric \(n\times n\) matrices, and suppose \(L\)
has distinct eigenvalues. If
\[
\det(YI-TL-K)
\]
is a product of affine linear polynomials in \(T,Y\) over \(\mathbb C\),
then \([L,K]=0\).

**Proof.** Work in a real orthonormal eigenbasis of \(L\), so that
\(L=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)\), and write the
matrix of \(K\) in that basis as \((k_{ij})\). First-order perturbation at
\(T=\infty\) gives the eigenvalue branch
\[
\theta_j(T)=T\lambda_j+k_{jj}+O(T^{-1}).
\tag{2}
\]
For completeness, substitute \(\theta_j/T=\lambda_j+\varepsilon\mu_j+
O(\varepsilon^2)\) and \(v_j=e_j+O(\varepsilon)\) in the eigenvalue
equation for \(L+\varepsilon K\), then take the \(e_j\) coordinate; this
gives \(\mu_j=k_{jj}\).

If every branch is affine linear, (2) gives
\(\theta_j(T)=T\lambda_j+k_{jj}\) exactly. Compare the constant terms in
\[
\operatorname{tr}\bigl((TL+K)^2\bigr)=\sum_j\theta_j(T)^2.
\]
They imply
\[
\operatorname{tr}K^2=\sum_j k_{jj}^2.
\]
Since \(K\) is real symmetric,
\(\operatorname{tr}K^2=\sum_jk_{jj}^2+2\sum_{i<j}k_{ij}^2\), so all
off-diagonal entries vanish. Thus \(L\) and \(K\) commute. \(\square\)

This implication is the real-symmetric case of the classical
Motzkin--Taussky theorem on matrices with property L. The proof above
is included to keep the pencil criterion self-contained. The arithmetic
leading-form argument in Lemma 1 supplies the additional reduction to
that linear-eigenvalue situation.

### Theorem 3: a complete symmetric-pencil criterion

Let \(k\subset\mathbb R\) be a number field. Suppose \(n\ge2\),
\(L,K\) are real symmetric \(n\times n\) matrices, and
\[
F(T,Y)=\det(YI-TL-K)\in k[T,Y].
\]
Assume that \(\det(ZI-L)\) is irreducible over \(k\), and its Galois
group is primitive on its roots. The individual entries of \(L,K\) need
not lie in \(k\).

Then, for every nonconstant \(G\in\mathbb C[X]\),
\[
\boxed{F(T,G(X))\text{ is irreducible in }\mathbb C(T)[X]
\quad\Longleftrightarrow\quad [L,K]\ne0.}
\tag{P}
\]
The polynomial has degree \(n\deg G\) in \(X\). If \([L,K]=0\), its
complete factorization instead is
\[
\boxed{F(T,G(X))=
\prod_{j=1}^n\bigl(G(X)-\lambda_jT-\mu_j\bigr),}
\tag{C}
\]
where \((\lambda_j,\mu_j)\) are the joint real eigenvalues of \(L,K\).
The \(n\) factors in (C) are distinct and individually irreducible in
\(\mathbb C(T)[X]\).

**Proof.** An irreducible characteristic-zero polynomial has simple roots.
Since its degree is at least two, none of its roots is zero. Hence the
real eigenvalues \(\lambda_j\) of \(L\) are distinct and nonzero.

If \([L,K]\ne0\), Lemma 1 reduces any failure of absolute irreducibility
of \(F\) to a product of affine lines, which Lemma 2 excludes. Thus
\(F\) is irreducible in \(\mathbb C[T,Y]\).

To preserve this under a polynomial substitution, consider the splitting
field of \(F\) in \(T\) over \(\mathbb C(Y)\). Put \(T=RY\). At
\(Y=\infty\),
\[
Y^{-n}F(RY,Y)\longrightarrow\det(I-RL).
\]
The latter polynomial has the \(n\) distinct nonzero roots
\(1/\lambda_j\). Hensel lifting therefore places every \(T\)-root in
\(\mathbb C((Y^{-1}))\), so the splitting field \(E\) is unramified at
infinity.

The cover \(\mathbb C(X)/\mathbb C(Y)\), with \(Y=G(X)\), is totally
ramified at its unique point over infinity. Every intermediate extension
has ramification index there equal to its degree. Its intersection with
\(E\) is unramified there and therefore equals \(\mathbb C(Y)\).
Since \(E/\mathbb C(Y)\) is Galois, linear disjointness preserves
irreducibility in \(T\) over \(\mathbb C(X)\). The coefficients of
\(F\) in \(T\) are relatively prime in \(\mathbb C[Y]\), and a
Bézout relation remains valid after \(Y=G(X)\). Thus the substituted
polynomial is primitive over \(\mathbb C[X]\); Gauss's lemma gives the
irreducibility in (P).

If \([L,K]=0\), the two real symmetric matrices admit simultaneous
orthogonal diagonalization, giving (C). Each factor is primitive and
linear in \(T\), whose coefficient \(-\lambda_j\) is a nonzero complex
constant, so it is irreducible over \(\mathbb C(T)\) after Gauss's
lemma. Distinct \(\lambda_j\) make the factors distinct. With \(n\ge2\),
their product is reducible. Monicity in \(Y\) gives the degree assertion
in both cases. \(\square\)

The real symmetry in Lemma 2 is substantive: it makes the sum of squares
nonnegative, so cancellation cannot defeat the argument. Theorem 3 is a
complete criterion within its stated class of matrix pencils, for every
polynomial substitution, rather than only a sufficient condition for the
unsubstituted polynomial.

### Extension to Hermitian matrices, and necessity of primitivity

Theorem 3 remains valid for complex Hermitian matrices \(L,K\), under
the same assumptions on \(F\) and the arithmetic leading polynomial.
Use a unitary eigenbasis of \(L\). The diagonal entries of \(K\) are
real, and the trace identity in Lemma 2 becomes
\[
\operatorname{tr}K^2=\sum_j k_{jj}^2+2\sum_{i<j}|k_{ij}|^2.
\]
Every remaining step is unchanged. This includes the exact commuting
factorization and every polynomial substitution.

The primitivity hypothesis cannot be replaced by irreducibility of the
leading polynomial alone. Put
\[
u=\sqrt{2+\sqrt2},\qquad v=\sqrt{2-\sqrt2},
\]
and take
\[
L=\begin{pmatrix}
0&u&0&0\\u&0&0&0\\0&0&0&v\\0&0&v&0
\end{pmatrix},
\qquad K=\operatorname{diag}(1,-1,1,-1).
\]
Both matrices are real symmetric, their commutator is nonzero, and
\[
\det(ZI-L)=Z^4-4Z^2+2
\]
is Eisenstein at 2. Nevertheless
\[
\begin{aligned}
\det(YI-TL-K)
&=(Y^2-1-2T^2)^2-2T^4\\
&=\bigl(Y^2-1-(2+\sqrt2)T^2\bigr)
  \bigl(Y^2-1-(2-\sqrt2)T^2\bigr)
\end{aligned}
\]
is reducible over \(\mathbb C(T)\). Its leading-root pairs
\(\{u,-u\}\), \(\{v,-v\}\) form an invariant nontrivial
partition, so its arithmetic Galois action is imprimitive. This example
locates exactly the extra hypothesis used in Lemma 1.

## 2. The complete balanced continuous-dual-Hahn families

Use the standard normalization
\[
S_n(Y;a,b,c)=
\sum_{k=0}^n\frac{(-n)_k}{k!}
(a+b+k)_{n-k}(a+c+k)_{n-k}
\prod_{j=0}^{k-1}\bigl(Y+(a+j)^2\bigr),
\tag{3}
\]
whose leading coefficient in \(Y\) is \((-1)^n\). Thus
\(\widehat S_n=(-1)^nS_n\) is monic. Formula (3) is also a polynomial
continuation through parameters at which the displayed hypergeometric
quotient would have a vanishing denominator.

Define the following set of fifty-seven positive rational shapes:
\[
\mathcal A_0=
\left\{
\frac18,\frac16,\frac14,\frac13,\frac38,\frac12,
\frac58,\frac23,\frac34,\frac56,\frac78,1
\right\},
\]
\[
\mathcal A=\mathcal A_0\ \cup\
\left\{\frac{2u+3}{4}:u=-1,0,1,\ldots,45\right\}.
\tag{4}
\]
The two sets overlap at \(1/4,3/4\), so \(|\mathcal A|=12+47-2=57\).

### Theorem 4

Fix any \(a\in\mathcal A\), leave \(b\) indeterminate, and let
\(G\in\mathbb C[X]\) be nonconstant. Then, for every \(n\ge1\),
\[
\boxed{S_n(G(X);a,b,a)
\text{ is irreducible in }\mathbb C(b)[X].}
\tag{5}
\]
Its degree in \(X\) is \(n\deg G\). In particular, the usual spectral
substitution \(Y=X^2\), every higher power, and every nonconstant complex
polynomial are included.

The four particularly familiar balanced shapes
\(a\in\{\tfrac14,\tfrac12,\tfrac34,1\}\) already give complete families;
(4) records the additional shapes supplied by the same proved arithmetic
input.

### Proof of base irreducibility

Fix a positive rational \(a\). The normalized three-term recurrence is
\[
\widehat S_{j+1}(Y)
=(Y-B_j)\widehat S_j(Y)-C_j\widehat S_{j-1}(Y),
\tag{6}
\]
with
\[
B_j=b(2j+2a)+2j^2+(4a-1)j+a^2,
\]
\[
C_j=j(j+2a-1)(b+a+j-1)^2.
\tag{7}
\]
Consequently
\[
\widehat S_n(Y;a,b,a)=\det(YI-bL-K),
\tag{8}
\]
where indices run from \(0\) to \(n-1\), and the real symmetric
tridiagonal matrices have entries
\[
L_{jj}=2j+2a,\qquad
L_{j-1,j}=L_{j,j-1}=h_j:=\sqrt{j(j+2a-1)},
\tag{9}
\]
\[
K_{jj}=2j^2+(4a-1)j+a^2,\qquad
K_{j-1,j}=K_{j,j-1}=(a+j-1)h_j.
\tag{10}
\]
Although individual matrix entries may involve square roots, (3) or (6)
shows that the determinant belongs to \(\mathbb Q[b,Y]\).

The characteristic polynomial of \(L\) is
\[
\det(ZI-L)=(-1)^n n!L_n^{(2a-1)}(Z).
\tag{11}
\]
This follows by comparing its tridiagonal determinant recurrence with the
monic Laguerre recurrence. The roots are positive and simple by an
elementary matrix argument: \(L=BB^{\mathsf T}\), where \(B\) is lower
bidiagonal with
\[
B_{jj}=\sqrt{j+2a},\qquad B_{j,j-1}=\sqrt j.
\]
Thus \(L\) is positive definite. Its off-diagonal entries are nonzero,
so an eigenvector is determined by its first coordinate through the
three-term row recurrence, and that coordinate cannot vanish. Every
eigenspace has dimension one. Real symmetry then makes all eigenvalues
simple.

For \(n\ge2\), the first off-diagonal entry of the commutator is
\[
[L,K]_{0,1}=(2a+1)\sqrt{2a}\ne0.
\tag{12}
\]
The arithmetic Galois facts needed for (11) are the following complete,
all-degree theorems:

- For \(\alpha=0\), the Galois group of \(L_n^{(\alpha)}\) is \(S_n\).
  For \(\alpha=1\), it contains \(A_n\) and the polynomial is
  irreducible for every \(n\) (Schur).
- For
  \(\alpha\in\{\pm\tfrac12,\pm\tfrac13,\pm\tfrac23,
  \pm\tfrac14,\pm\tfrac34\}\), the polynomial is irreducible and its
  group contains \(A_n\), except that the degree-two polynomial splits
  at \((\alpha,n)=(\tfrac14,2)\). These are the weaker Galois assertions
  needed from Laishram's Theorem 1.1 and proof; no exact distinction
  between \(S_n\) and \(A_n\) is required here.

There is a small source correction worth making explicit. The printed
\(S_n\) exception list in Laishram's Theorem 1.1 omits
\((\alpha,n)=(-2/3,3)\), although the paper's Lemma 2.3 includes it.
The monic polynomial in that case is
\[
Z^3-7Z^2+\frac{28}{3}Z-\frac{28}{27}.
\]
Its discriminant is \(784=28^2\). Scaling \(Z=X/3\) and multiplying by
\(27\) gives \(X^3-21X^2+84X-28\), which is Eisenstein at \(7\).
Its group is therefore \(A_3\), still primitive. This direct check supplies
the omitted small case and leaves the weaker assertion used above intact.

All the transitive groups just listed are primitive. In particular,
\(A_n\) is primitive for \(n\ge3\); the degree-two instances in the
nonexceptional cases have group \(S_2\). The additional arithmetic input is Laishram--Nair--Shorey, Theorem 2:
for \(\alpha=u+1/2\), \(-1\le u\le45\), the Laguerre Galois group
is \(S_n\) for every degree, except at \((u,n)=(10,3)\), where the
polynomial has a rational linear factor and its group is cyclic of order
two. This accounts for the additional forty-five shapes in (4).

The relation \(a=(\alpha+1)/2\) gives the complete set (4).
Theorem 3 therefore proves irreducibility for every
\(a\in\mathcal A\) and \(n\ge2\), except for
\((a,n)=(5/8,2),(23/4,3)\).

For the exceptional quadratic pair, more generally for any balanced \(a>0\), the
discriminant \(\Delta(b)\) of \(\widehat S_2(Y;a,b,a)\) as a quadratic
in \(Y\) is a degree-two polynomial in \(b\), with
\[
\operatorname{disc}_b\Delta(b)
=-32a(2a+1)^2\ne0.
\tag{13}
\]
It therefore has two distinct zeros and cannot be a square in
\(\mathbb C(b)\). This proves the degree-two irreducibility in the
exceptional pair.

For \(a=23/4,n=3\), the leading slope polynomial is
\[
\frac18(2Z-15)(4Z^2-132Z+1035).
\tag{13a}
\]
The quadratic factor is irreducible over \(\mathbb Q\), since its
discriminant is \(864=144\cdot6\); the only rational slope is \(15/2\).
If the cubic \(F(b,Y)=\widehat S_3(Y;23/4,b,23/4)\) were absolutely
reducible, it would have an affine-line factor. Lemma 2 and (12) exclude
three affine lines. Thus there would be exactly one affine line and one
absolute irreducible conic. The unique line is fixed by arithmetic Galois
and, after monic normalization, has rational coefficients. Its equation
must therefore be \(Y=(15/2)b+\mu\), with \(\mu\in\mathbb Q\).
Direct substitution in the finite recurrence (6)--(7) gives
\[
[b^2]F\!\left(b,\frac{15}{2}b+\mu\right)
=\frac{135}{2}\mu-\frac{39735}{32},
\]
so vanishing forces \(\mu=883/48\). But then
\[
F\!\left(b,\frac{15}{2}b+\frac{883}{48}\right)
=650b+\frac{229325}{54}\ne0.
\tag{13b}
\]
This rules out the unique-line alternative. The exceptional cubic is
therefore absolutely irreducible as well. Equations (13a)--(13b) are exact
rational identities; the accompanying verifier supplies a replayable
certificate.

Finally, for \(n=1\), \(\widehat S_1=Y-2ab-a^2\), which is irreducible.

### Proof for every polynomial substitution

Consider the splitting field of \(\widehat S_n(Y;a,b,a)\) as a polynomial
in \(b\) over \(\mathbb C(Y)\). Put \(b=RY\) and let \(Y\to\infty\).
By (8),
\[
Y^{-n}\widehat S_n(Y;a,RY,a)
\longrightarrow\det(I-RL).
\tag{14}
\]
The right side has \(n\) distinct nonzero roots, the reciprocals of the
positive simple eigenvalues of \(L\). Hensel lifting at \(Y^{-1}=0\)
therefore puts all \(b\)-roots in \(\mathbb C((Y^{-1}))\). Hence this
splitting field is unramified at \(Y=\infty\).

The polynomial-cover lemma now applies. Explicitly, set
\(K_0=\mathbb C(Y)\), let \(E/K_0\) be that Galois splitting field,
and let \(L_0=\mathbb C(X)\) with \(Y=G(X)\). The extension
\(L_0/K_0\) is totally ramified at its unique point over infinity. Every
intermediate field has this same property with ramification index equal
to its degree. But \(E\cap L_0\) is unramified there as a subfield of
\(E\); thus \(E\cap L_0=K_0\). Since \(E/K_0\) is Galois, it is
linearly disjoint from \(L_0\), and irreducibility in \(b\) survives the
substitution. Gauss's lemma then gives irreducibility in
\(\mathbb C(b)[X]\). Monicity in the spectral variable gives the stated
degree. This completes every index in (5). \(\square\)

## 3. Why unrestricted fixed positive shapes are false

The balancing condition cannot simply be discarded. Already at degree two,
the exact standard polynomial (3) gives
\[
\boxed{S_2\!\left(Y;\frac52,b,\frac12\right)
=\left(Y-2b-\frac34\right)
 \left(Y-6b-\frac{35}{4}\right).}
\tag{15}
\]
Both fixed shapes are positive, yet the polynomial is reducible over
\(\mathbb C(b)\). More generally, if \(\Delta(b)\) is the discriminant
in \(Y\) of \(\widehat S_2(Y;a,b,c)\), direct expansion of (3) gives
\[
\operatorname{disc}_b\Delta(b)
=16(a+c)(a+c+1)
\bigl((a-c)^2-a-c-1\bigr).
\tag{16}
\]
Thus the positive locus \((a-c)^2=a+c+1\) supplies degree-two
factorizations. Equation (15) is a concrete instance. Theorem 4 makes a
complete statement for its specified fifty-seven fixed balanced shapes, without
asserting an invalid result for all positive shape pairs.

## 4. Wilson polynomials with a fixed balanced pair

Let \(W_n(Y;a,b,c,d)\) denote the standard Wilson polynomial, and put
\(T=n+a+b+c+d-1\). Its finite-sum and monic normalizations are
\[
\begin{aligned}
W_n(Y;a,b,c,d)={}&\sum_{k=0}^n
\frac{(-n)_k(T)_k}{k!}
(a+b+k)_{n-k}(a+c+k)_{n-k}\\
&\qquad\cdot(a+d+k)_{n-k}
\prod_{j=0}^{k-1}\bigl(Y+(a+j)^2\bigr),
\end{aligned}
\tag{17}
\]
\[
\widehat W_n(Y;a,b,c,d)=\frac{(-1)^n}{(T)_n}
 W_n(Y;a,b,c,d).
\tag{18}
\]
These formulas are Koekoek--Swarttouw (1.1.1); \(\widehat W_n\) is
monic in \(Y\).

### Corollary 5

For every fixed \(a\in\mathcal A\), every \(n\ge1\), and every
nonconstant \(G\in\mathbb C[X]\),
\[
\boxed{W_n(G(X);a,b,a,d)
\text{ is irreducible over }\mathbb C(b,d),}
\tag{19}
\]
where \(b,d\) are independent indeterminates. Its degree is
\(n\deg G\).

**Proof.** Keep \(a,b,Y\) fixed, put \(c=a\), and let \(d\to\infty\).
In the \(k\)th summand of (18), the only \(d\)-dependent ratio is
\[
\frac{(T)_k(a+d+k)_{n-k}}{(T)_n}\longrightarrow1.
\]
Consequently the exact coefficientwise monic limit is
\[
\widehat W_n(Y;a,b,a,d)
\longrightarrow \widehat S_n(Y;a,b,a).
\tag{20}
\]
This also shows that every coefficient is regular at \(d=\infty\).

Let \(s=d^{-1}\) and use the discrete valuation ring
\(R=\mathbb C(b)[s]_{(s)}\). Normalize the substituted polynomial as
\[
\frac{\widehat W_n(G(X);a,b,a,s^{-1})}{\operatorname{lc}(G)^n}.
\]
It is monic in \(X\) and belongs to
\(R[X]\), and its reduction modulo \(s\) is the monic normalization of
the irreducible polynomial in Theorem 4. If it factored over the fraction
field \(\mathbb C(b,s)\), its monic factors would belong to \(R[X]\)
by integral closedness. Their reductions would remain monic of the same
positive degrees, contradicting irreducibility of that reduction. This
proves (19). \(\square\)

## Sources and provenance

The standard definition and normalized recurrence are Koekoek--Swarttouw,
*The Askey-scheme of hypergeometric orthogonal polynomials and its q-analogue*,
formulas (1.1.1), (1.3.1), and (1.3.5):
https://tudelft.roelofkoekoek.nl/documents/as98.pdf .

Schur's all-degree results at \(\alpha=0,1\) are recorded precisely in the
introduction of Banerjee--Filaseta--Finch--Leidy, *On classifying Laguerre
polynomials which have Galois group the alternating group*, Journal de
Théorie des Nombres de Bordeaux 25 (2013), 1--30, p. 2:
https://www.numdam.org/article/JTNB_2013__25_1_1_0.pdf .

The ten fractional parameters and the Galois input, with the explicit
small-case correction above, are from Shanta
Laishram, *On the Galois groups of generalized Laguerre Polynomials*,
Hardy--Ramanujan Journal 37 (2014), 8--12, Theorem 1.1:
https://hrj.episciences.org/1317/pdf .

The additional half-integral Laguerre parameters, including their unique
exception, are Laishram--Nair--Shorey, *Irreducibility of extensions of
Laguerre polynomials*, Theorem 2, p. 3:
https://arxiv.org/pdf/1901.01072 .

The primitive-leading-form lemma, the noncommuting-pencil argument, and
their application above are proved within this chapter. These arithmetic
results are used as established inputs; no unsupported claim of a new
proof of Schur's or Laishram's theorems is made.

The property-L antecedent is T. S. Motzkin and O. Taussky, *Pairs of
matrices with property L*, Transactions of the American Mathematical
Society 73 (1952), 108--114,
<https://doi.org/10.1090/S0002-9947-1952-0049855-8>.
Its precise Hermitian commutativity statement is also restated as
Theorem 1 in J. Kopáček, *On pairs of matrices with property L*,
Commentationes Mathematicae Universitatis Carolinae 8 (1967), 453--457:
<https://www.dml.cz/bitstream/handle/10338.dmlcz/105126/CommentatMathUnivCarol_008-1967-3_8.pdf>.

## Exact verification

The companion SymPy verifier passed 158 exact identity checks: recurrence
and leading-form normalizations, the two exceptional degree certificates,
the source correction, four Wilson monic limits, and the displayed
counterexample. These checks diagnose transcription; the proofs above
cover every index. An independent standard-library rational-arithmetic
certificate for the exceptional cubic is also included in the research
bundle.


\clearpage

# Positive matrix pencils and fifty-seven complete fixed-sum Hahn families

The balanced-shape result extends to infinitely many fixed pairs. The
extension uses an exact criterion for a class of nonsymmetric pencils.
Its proof retains the arithmetic leading-form argument but replaces real
symmetry by a positive product condition in the eigenbasis of the leading
matrix. No historical priority claim is intended.

## 1. A complete criterion for positive nonsymmetric pencils

### Theorem 1

Let \(k\subset\mathbb R\) be a number field, let \(n\ge2\), and let
\(L\) be a real symmetric positive definite \(n\times n\) matrix.
Let \(M\) be real symmetric, \(0\le\theta\le1\), and
\(\kappa\in\mathbb R\). Set
\[
K=\theta LM+(1-\theta)ML+\kappa I,
\qquad F(T,Y)=\det(YI-TL-K).
\tag{1}
\]
Assume \(F\in k[T,Y]\) and that \(\det(ZI-L)\) is irreducible over
\(k\) with a primitive Galois group on its roots. Then, for every
nonconstant \(G\in\mathbb C[X]\),
\[
\boxed{
F(T,G(X))\text{ is irreducible over }\mathbb C(T)
\quad\Longleftrightarrow\quad [L,M]\ne0.
}
\tag{2}
\]
Its degree in \(X\) is \(n\deg G\). When \([L,M]=0\), simultaneous
orthogonal diagonalization gives the complete factorization
\[
F(T,G(X))=
\prod_{j=1}^n\bigl(G(X)-\lambda_jT-\lambda_j\mu_j-\kappa\bigr),
\tag{3}
\]
where \((\lambda_j,\mu_j)\) are the joint eigenvalues of \(L,M\).
Every factor in (3) is irreducible over \(\mathbb C(T)\), and they
are pairwise distinct.

**Proof.** The eigenvalues \(\lambda_j\) of \(L\) are positive and
distinct. In an orthonormal eigenbasis of \(L\), write \(M=(m_{ij})\).
For \(i\ne j\), formula (1) gives
\[
K_{ij}K_{ji}=
\bigl(\theta\lambda_i+(1-\theta)\lambda_j\bigr)
\bigl(\theta\lambda_j+(1-\theta)\lambda_i\bigr)m_{ij}^2.
\tag{4}
\]
Both coefficients in parentheses are strictly positive. Hence each
product is nonnegative, and it is positive precisely when \(m_{ij}\ne0\).

The highest homogeneous part of \(F\) is
\(\prod_j(Y-\lambda_jT)\). By the primitive leading-form lemma of the
balanced chapter, failure of absolute irreducibility would force all
\(n\) absolute factors to be affine linear. The eigenvalue branches at
infinity would then be exactly \(\lambda_jT+K_{jj}\): the constant
term \(K_{jj}\) follows by first-order perturbation at a simple
eigenvalue and does not require symmetry of \(K\).

Comparing constant coefficients in
\(\operatorname{tr}\bigl((TL+K)^2\bigr)=\sum_j(\lambda_jT+K_{jj})^2\) gives
\[
0=\operatorname{tr}K^2-\sum_jK_{jj}^2
=2\sum_{i<j}K_{ij}K_{ji}.
\tag{5}
\]
Equations (4)--(5) force every off-diagonal \(m_{ij}\) to vanish,
which is exactly \([L,M]=0\) in this eigenbasis. Thus noncommutation
proves absolute irreducibility of \(F\).

For polynomial substitutions, put \(T=RY\) at \(Y=\infty\).
The reduction
\[
Y^{-n}F(RY,Y)\longrightarrow\det(I-RL)
\tag{6}
\]
has distinct nonzero roots \(1/\lambda_j\). Hensel lifting shows that
the splitting field in \(T\) over \(\mathbb C(Y)\) is unramified at
infinity. The polynomial cover \(Y=G(X)\) is totally ramified there,
and so is every intermediate cover. Its intersection with that splitting
field is therefore trivial. Galois linear disjointness preserves
irreducibility after substitution; primitivity and Gauss's lemma give
irreducibility in \(\mathbb C(T)[X]\), exactly as in the complete
symmetric-pencil theorem.

If \([L,M]=0\), (3) follows from simultaneous diagonalization. Each
factor is primitive and linear in \(T\) with nonzero constant
coefficient \(-\lambda_j\), so it is individually irreducible.
The distinct slopes make the factors distinct. Since \(n\ge2\), their
product is reducible. Monicity gives the degree assertion. \(\square\)

The endpoint values \(\theta=0,1\) are included in the proof: the
product in (4) then equals \(\lambda_i\lambda_jm_{ij}^2\).

## 2. Every index for infinitely many fixed continuous-dual-Hahn pairs

Let \(\mathcal A\) be the fifty-seven-element set from the balanced
chapter:
\[
\mathcal A=
\left\{\frac18,\frac16,\frac14,\frac13,\frac38,\frac12,
\frac58,\frac23,\frac34,\frac56,\frac78,1\right\}
\ \cup\
\left\{\frac{2u+3}{4}:u=-1,0,1,\ldots,45\right\}.
\tag{7}
\]

### Theorem 2

Fix rational \(a,c\) such that
\[
\boxed{a+c\in2\mathcal A,\qquad |a-c|\le1.}
\tag{8}
\]
Leave \(b\) indeterminate. For every \(n\ge1\) and every
nonconstant \(G\in\mathbb C[X]\),
\[
\boxed{S_n(G(X);a,b,c)
\text{ is irreducible in }\mathbb C(b)[X].}
\tag{9}
\]
The degree is \(n\deg G\). Thus every one of the fifty-seven fixed
sums in (8) supplies infinitely many fixed pairs, and each fixed pair
gives a complete all-index family. Positivity of \(a\) and \(c\)
separately is unnecessary; their sum is positive. The polynomial
continuation in the finite definition of \(S_n\) is understood.

The same conclusion holds for real \(a,c\) satisfying (8) and
\((a-c)^2\in\mathbb Q\), since the recurrence then still has rational
coefficients in \(b,Y\).

**Proof.** Put \(\sigma=a+c>0\), \(\delta=a-c\), and
\(t=ac\). The monic normalization
\(\widehat S_n=(-1)^nS_n\) has recurrence
\[
\widehat S_{j+1}=(Y-B_j)\widehat S_j-C_j\widehat S_{j-1},
\tag{10}
\]
\[
B_j=b(2j+\sigma)+2j^2+(2\sigma-1)j+t,
\]
\[
C_j=j(j+\sigma-1)(b+a+j-1)(b+c+j-1).
\tag{11}
\]
The initial values are \(\widehat S_0=1\) and
\(\widehat S_1=Y-\sigma b-t\). Formula (11) is polynomial in
\(\sigma,t,b\), because
\[
(b+a+j-1)(b+c+j-1)
=b^2+(\sigma+2j-2)b+t+(j-1)\sigma+(j-1)^2.
\]

For indices \(j=0,\ldots,n-1\), define real symmetric \(L\) by
\[
L_{jj}=2j+\sigma,\qquad
L_{j-1,j}=L_{j,j-1}=h_j:=\sqrt{j(j+\sigma-1)}.
\tag{12}
\]
Let
\[
M=\operatorname{diag}(0,1,\ldots,n-1)
+\frac{\sigma-1}{2}I,
\quad \theta=\frac{1+\delta}{2},
\quad \kappa=t-\frac{\sigma(\sigma-1)}2.
\tag{13}
\]
Then \(0\le\theta\le1\), and the matrix
\(K=\theta LM+(1-\theta)ML+\kappa I\) has entries
\[
K_{jj}=2j^2+(2\sigma-1)j+t,
\]
\[
K_{j-1,j}=(a+j-1)h_j,
\qquad K_{j,j-1}=(c+j-1)h_j.
\tag{14}
\]
The determinant recurrence of \(YI-bL-K\) is exactly (10), since
the product of its adjacent off-diagonal entries is \(C_j\). Hence
\[
\widehat S_n(Y;a,b,c)=\det(YI-bL-K)\in\mathbb Q[b,Y].
\tag{15}
\]

The matrix \(L\) is positive definite. Indeed \(L=BB^{\mathsf T}\)
for the lower bidiagonal matrix with
\(B_{jj}=\sqrt{j+\sigma}\) and \(B_{j,j-1}=\sqrt j\).
It has simple eigenvalues because all the adjacent off-diagonal entries
in (12) are positive: an eigenvector is determined by its first
coordinate through the tridiagonal recurrence, and that coordinate
cannot vanish. Also
\[
[M,L]_{0,1}=-\sqrt\sigma\ne0\qquad(n\ge2).
\tag{16}
\]

The leading characteristic polynomial is
\[
\det(ZI-L)=(-1)^n n! L_n^{(\sigma-1)}(Z).
\tag{17}
\]
The proved arithmetic inputs detailed in the balanced chapter give a
primitive irreducible Galois action for every \(\sigma\in2\mathcal A\)
and every \(n\ge3\), except \((\sigma,n)=(23/2,3)\).
They are Schur's results for Laguerre parameters \(0,1\), Laishram's
theorem for the listed fractions of denominators two, three and four,
and Laishram--Nair--Shorey's theorem for parameters \(u+1/2\),
\(-1\le u\le45\). The omitted cyclic cubic at parameter \(-2/3\)
is primitive, as checked explicitly in that chapter; no incorrect
blanket symmetric-group assertion is required.

For all these ordinary indices, Theorem 1 and (16) prove (9). The
remaining small indices are resolved completely below.

### Degree one

Since \(\sigma>0\), the polynomial
\(G(X)-\sigma b-t\) is primitive and linear in \(b\), hence
irreducible over \(\mathbb C(b)\). This handles \(n=1\).

### Degree two

For arbitrary \(\sigma>0\) and \(|\delta|\le1\), the discriminant
of \(\widehat S_2\) with respect to \(Y\) is a quadratic in \(b\),
with leading coefficient \(4(\sigma+1)\). Its discriminant in \(b\) is
\[
16\sigma(\sigma+1)(\delta^2-\sigma-1)<0.
\tag{18}
\]
It therefore has two distinct complex zeros and cannot be a square in
\(\mathbb C(b)\). Thus \(\widehat S_2\) is irreducible in
\(\mathbb C(b)[Y]\), including the exceptional arithmetic slope
parameter \(\sigma=5/4\).

### The exceptional cubic \(\sigma=23/2\)

At this sum, the leading slope polynomial is
\[
\frac{(2Z-15)(4Z^2-132Z+1035)}8.
\tag{19}
\]
Its only rational root is \(15/2\). Suppose the cubic (15) were
absolutely reducible. Its total degree is three and it is monic in
\(Y\), so its absolute factorization would consist either of three
affine lines or of one affine line and one irreducible conic.
The trace argument (4)--(5), together with (16), excludes three lines
even without a primitive slope group.

In the line-and-conic case, the unique line is preserved by every
automorphism of \(\overline{\mathbb Q}/\mathbb Q\). Its monic
normalization must therefore have rational coefficients, so it has the
form \(Y-(15/2)b-\mu\), with \(\mu\in\mathbb Q\).
Substitution in the explicit cubic recurrence shows that the coefficient
of \(b^2\) is
\[
\frac{135}{2}\left(\mu-t+\frac{44}{3}\right).
\]
Thus the only possible intercept is \(\mu=t-44/3\). But exact
substitution then gives
\[
\widehat S_3\left(\frac{15}{2}b+t-\frac{44}{3};a,b,c\right)
=\frac{(35100-2592\delta^2)b+229325-15300\delta^2}{54}.
\tag{20}
\]
The coefficient of \(b\) is strictly positive for \(\delta^2\le1\),
so this expression is not zero. The possible line is excluded, proving
absolute irreducibility of the exceptional cubic.

Finally, both the degree-two case and this exceptional cubic have the
same positive definite matrix \(L\). Equation (6) proves that their
splitting fields in \(b\) are unramified at spectral infinity. The
polynomial-cover argument therefore preserves their irreducibility for
every \(G\). This proves all indices in (9). \(\square\)

## 3. The same complete fixed-pair families for Wilson polynomials

### Corollary

Fix \(a,c\) satisfying Theorem 2, and leave \(b,d\) independent.
For every \(n\ge1\) and every nonconstant \(G\in\mathbb C[X]\),
the Wilson polynomial
\[
\boxed{W_n(G(X);a,b,c,d)
\text{ is irreducible over }\mathbb C(b,d).}
\tag{21}
\]
Here the usual Wilson spectral coordinate is \(Y\), so the ordinary
even polynomial in the physical variable is obtained by \(G(X)=X^2\).

**Proof.** Put \(T=n+a+b+c+d-1\). The monic normalization of the
standard Wilson polynomial is \((-1)^nW_n/(T)_n\). Its terminating
finite-series term of index \(k\), relative to that for
\((-1)^nS_n\), is multiplied by
\[
\frac{(T)_k(a+d+k)_{n-k}}{(T)_n}.
\tag{22}
\]
As \(d\to\infty\), this ratio tends to one for every \(k\), so
the monic Wilson polynomial converges coefficientwise to the monic
continuous dual Hahn polynomial with exactly the same spectral variable.
There is no rescaling of \(Y\), and thus the same fixed \(G\) survives
the limit.

Use the discrete valuation ring
\(R=\mathbb C(b)[1/d]_{(1/d)}\). The substituted Wilson polynomial,
divided by \(\operatorname{lc}(G)^n\), is monic in \(X\) with
coefficients in \(R\), and its reduction is the corresponding monic
normalization of the irreducible polynomial in (9). A monic
factorization over \(\mathbb C(b,d)\) has coefficients integral over
the integrally closed ring \(R\). Reduction would preserve both
positive factor degrees and contradict Theorem 2. This proves (21).
\(\square\)

## Sources and verification

The continuous dual Hahn and Wilson definitions and recurrences are those
of Koekoek--Swarttouw, report 98-17, §§1.1 and 1.3:
<https://tudelft.roelofkoekoek.nl/documents/as98.pdf>.
The arithmetic Laguerre inputs, their precise exceptional degrees, and
the correction needed for the cyclic cubic are documented in full in the
balanced chapter. In particular the two primary fractional-parameter
sources are Laishram, *Hardy--Ramanujan Journal* 37 (2014), 8--12,
<https://hrj.episciences.org/1317/pdf>, and Laishram--Nair--Shorey,
*Irreducibility of extensions of Laguerre polynomials*, Theorem 2,
<https://arxiv.org/pdf/1901.01072>.

Equations (18) and (20), the determinant recurrence, and the matrix
decomposition have been checked independently by exact symbolic
arithmetic. The proof above handles the unbounded index and every pair
in the stated bands; numerical checks are not used to extrapolate them.


\clearpage

# Polynomial pullbacks of one Newton expansion, and rational pullbacks from a free translation

## 1. A polynomial-cover lemma

Let $k$ be an algebraically closed field of characteristic zero. Let
$F(T,Y)\in k[T,Y]$ be irreducible, of positive degree in both variables.
Suppose the splitting field of $F$ in the variable $T$ over $k(Y)$ is unramified at $Y=\infty$.
Then for every nonconstant $G\in k[X]$, the polynomial
$$F(T,G(X))$$
is irreducible in $k(T)[X]$.

**Proof.** Put $K=k(Y)$ and identify $K$ with its image in $L=k(X)$ by $Y=G(X)$.
The place at infinity of $K$ has exactly one extension to $L$, and its ramification index is $[L:K]=\deg G$.
Consequently the same is true of every intermediate extension: if $K\subseteq M\subseteq L$, its unique place above infinity has ramification index $[M:K]$.
Let $E/K$ be the splitting field in the hypothesis, inside a common algebraic closure with $L$.
For $M=E\cap L$, unramifiedness inherited from $E$ gives $[M:K]=1$.
Because $E/K$ is Galois, $E$ and $L$ are linearly disjoint over $K$.
The transitive action on the $T$-roots therefore survives, so $F(T,G(X))$ is irreducible over $k(X)$ in $T$.
Its coefficients as a polynomial in $T$ have no common nonconstant factor in $k[X]$: a common zero $x_0$ would make $F(T,G(x_0))$ identically zero, forcing $Y-G(x_0)$ to divide $F$.
Gauss's lemma proves irreducibility in $k[X,T]$ and then in $k(T)[X]$. $\square$

The argument is the usual intersection-of-covers argument; it requires unramifiedness of the **splitting field**, not merely one unramified branch.

## 2. One Newton expansion: every polynomial substitution

Fix distinct $a_0,\ldots,a_{n-1}\in\mathbb C$, where $n\ge1$, and constants $c_0,\ldots,c_n\in\mathbb C$ with $c_0c_n\ne0$.
Set
$$N_j(T)=\prod_{h=0}^{j-1}(T-a_h),\qquad
 F_n(T,Y)=\sum_{j=0}^{n}c_jN_j(T)Y^j.$$
For **every** nonconstant polynomial $G\in\mathbb C[X]$,
$$\boxed{F_n(T,G(X))\text{ is irreducible in }\mathbb C(T)[X].}$$
Its degree in $X$ is $n\deg G$.

**Proof.** Put $D=\deg G$ and $H(X,T)=F_n(T,G(X))$.
Modulo $T-a_0$, this is the nonzero constant $c_0$.
Only the summand with $j=n$ has degree $nD$ in $X$, and its leading coefficient is
$$c_nN_n(T)\operatorname{lc}(G)^n.$$
This coefficient is divisible by $T-a_0$ exactly once.
Consequently the reciprocal polynomial $X^{nD}H(X^{-1},T)$ is Eisenstein at $T-a_0$: its leading coefficient is a unit at that prime, all lower coefficients are divisible by it, and its constant coefficient has valuation one.
This proves irreducibility of the reciprocal and hence of $H$ over $\mathbb C(T)$, for every nonconstant polynomial $G$. $\square$

The same direct proof works after replacing $Y^j$ by arbitrary fixed polynomials $B_j(Y)$ of degree $j$, with $B_0\ne0$.
This more general parameter-Newton theorem includes the two-prefix expansions used for fixed-shape Hahn, q-Hahn, and continuous Hahn polynomials in the companion chapter.

No assertion about arbitrary **rational** substitutions is made in this theorem.

## 3. Jacobi polynomials with every fixed first parameter

Use the standard normalization
$$P_n^{(\alpha,\beta)}(x)=\frac{(\alpha+1)_n}{n!}
 {}_2F_1\!\left(-n,n+\alpha+\beta+1;\alpha+1;\frac{1-x}{2}\right).$$
Fix $\alpha\in\mathbb C$, let $\beta$ be transcendental, and let $G\in\mathbb C[X]$ be nonconstant.

If $(\alpha+1)_n\ne0$, then
$$\boxed{P_n^{(\alpha,\beta)}(G(X))\text{ is irreducible over }\mathbb C(\beta).}$$
Indeed, take $T=n+\alpha+\beta+1$, nodes $a_h=-h$, and
$$c_j=\frac{(-n)_j}{(\alpha+1)_j j!},\qquad Y=(1-G(X))/2$$
in the preceding theorem.

This includes every $n\ge1$ simultaneously for each fixed
$\alpha\notin\{-1,-2,\ldots\}$.
All singular first parameters are also completely determined. If $\alpha=-s$ with $s\ge1$ integral and $n\ge s$, then
$$P_n^{(-s,\beta)}(x)
=\frac{(n-s)!\,(n+\beta-s+1)_s}{n!}
 \left(\frac{x-1}{2}\right)^s P_{n-s}^{(s,\beta)}(x).$$
Thus after replacing $x$ by $G(X)$, the nonconstant last factor is irreducible by the nonsingular theorem; the other factors are exactly the constant-field linear factors of $G(X)-1$, each with its multiplicity multiplied by $s$.
When $n=s$, the last factor is $1$.
For $n<s$, the nonsingular theorem already applies because $(1-s)_n\ne0$.
This gives the complete factorization in every degree for every fixed complex $\alpha$.
Interchanging $\alpha,\beta$ and replacing $x$ by $-x$ gives the equivalent statement with the second parameter fixed.

The displayed terminating hypergeometric definition is DLMF 18.5.7. The singular identity follows by removing the first $s$ vanishing terms from that finite sum, and so introduces no analytic continuation assumption.

## 4. Generalized Bessel polynomials with a fixed nonzero scale

For fixed $b\in\mathbb C^\times$, let
$$y_n(Y;a,b)={}_2F_0(-n,n+a-1;-;-Y/b)
=\sum_{j=0}^{n}\binom nj(n+a-1)_j(Y/b)^j.$$
Here $a$ is transcendental. For every $n\ge1$ and nonconstant polynomial $G\in\mathbb C[X]$,
$$\boxed{y_n(G(X);a,b)\text{ is irreducible over }\mathbb C(a).}$$
Use $T=n+a-1$, nodes $a_h=-h$, and $c_j=\binom njb^{-j}$ in the Newton theorem.
The degree is $n\deg G$.
The convention agrees with DLMF 18.34.1 and 18.34.3; its classical scale is $b=2$.
This is a theorem with a free shape parameter, not a claim that every fixed numerical shape is irreducible.

## 5. Truncated binomial expansions with a free upper parameter

For $n\ge1$ put
$$B_n(Y;T)=\sum_{j=0}^{n}\binom TjY^j.$$
For every nonconstant $G\in\mathbb C[X]$,
$$\boxed{B_n(G(X);T)\text{ is irreducible in }\mathbb C(T)[X].}$$
Take $a_h=h$ and $c_j=1/j!$ in the Newton theorem.
This is a complete result in the parameter field; it does not settle the arithmetic truncated-binomial conjecture after $T$ is specialized to an integer.

## 6. A free-translation lemma for arbitrary rational substitutions

Let $K$ be a characteristic-zero field, let $f(T)\in K[T]$ be monic irreducible of degree $N\ge1$, and let $b$ be transcendental over $K$.
For coprime $U,V\in K[X]$ with $U/V$ nonconstant, set
$$\mathcal F(X,b)=V(X)^N f\!\left(\frac{U(X)}{V(X)}-b\right).$$
Then
$$\boxed{\mathcal F(X,b)\text{ is irreducible in }K(b)[X].}$$
Its degree is $N\max(\deg U,\deg V)$.

**Proof.** Pure transcendental extension preserves irreducibility of $f$.
The affine change $T=U/V-b$ therefore proves that $\mathcal F$ is irreducible as a polynomial in $b$ over $K(X)$.
Its leading coefficient in $b$ is $(-1)^NV^N$; modulo $V$, its constant coefficient in $b$ is $U^N$.
Since $U,V$ are coprime, the coefficients have content one in $K[X]$.
Gauss's lemma proves irreducibility in $K[X,b]$ and then in $K(b)[X]$.
If $\deg U>\deg V$, the term $U^N$ uniquely has highest degree in $X$.
Otherwise the highest coefficient is the nonzero polynomial $v_d^Nf(c-b)$, where $c=U(\infty)/V(\infty)$ when the degrees are equal and $c=0$ when $\deg U<\deg V$.
This proves the degree assertion. $\square$

## 7. Every connected graph: rational composition of its generic Schrödinger polynomial

Let $\Gamma$ be a connected graph with $N\ge1$ vertices, let $A=(a_{ij})$ be a fixed symmetric complex matrix with zero diagonal, and suppose $a_{ij}\ne0$ exactly at the edges.
Let $z_1,\ldots,z_N$ be algebraically independent and put
$$\chi_\Gamma(Y;\mathbf z)=\det(YI-A-\operatorname{diag}(z_1,\ldots,z_N)).$$
For **every** nonconstant rational $G=U/V\in\mathbb C(X)$,
$$\boxed{V(X)^N\chi_\Gamma(G(X);\mathbf z)
\text{ is irreducible over }\mathbb C(z_1,\ldots,z_N).}$$
Its degree is $N\deg G$, where $\deg G=\max(\deg U,\deg V)$.

We include the seed proof. Set $D(\mathbf z)=\det(\operatorname{diag}(\mathbf z)-A)$.
It is multiaffine, with coefficient $1$ at $\prod_i z_i$.
In a nontrivial factorization $D=H_1H_2$, the variables separate into two nonempty disjoint sets $S,T$, because each variable has degree at most one and degree is additive in a domain.
Normalize the top coefficients to one.
The coefficient missing only $z_i$ is zero, so the corresponding top-minus-one coefficient in the relevant factor is zero.
For $i\in S,j\in T$, the coefficient missing $z_i,z_j$ would consequently be zero.
But direct determinant expansion gives $-a_{ij}^2$ for that coefficient.
There is therefore no edge from $S$ to $T$, contrary to connectedness.
Thus $D$ is absolutely irreducible.
The invertible change $z_i\mapsto Y-z_i$ proves irreducibility of $\chi_\Gamma$ in all its variables and over $\mathbb C(\mathbf z)$ in $Y$.

Now put $b=z_N$, $d_i=z_i-z_N$ for $i<N$, and
$$f(T;\mathbf d)=\det(TI-A-\operatorname{diag}(d_1,\ldots,d_{N-1},0)).$$
Translation gives $\chi_\Gamma(Y;\mathbf z)=f(Y-b;\mathbf d)$.
The seed proof implies that $f(T;\mathbf d)$ is irreducible over $K=\mathbb C(d_1,\ldots,d_{N-1})$; otherwise its factorization would persist after adjoining $b$ and translating.
The free-translation lemma proves the claim.
If the graph is disconnected, apply the theorem to each connected component: the component compositions are exactly the irreducible factors, with independent diagonal variables ensuring they are distinct.

The proof works over any characteristic-zero coefficient field by extension to its algebraic closure. No assertion about simultaneous numerical specialization of all diagonal potentials is intended.

## Provenance and comparison

The unramified-place argument and the translation change of variables are standard field-theoretic tools. The contribution of this chapter is their explicit uniform application to the stated complete families, with all singular Jacobi parameters included.
The earlier attachment's 23 rational-composition families require both Jacobi shape parameters to remain independent; the fixed-first-parameter polynomial theorem above is an additional scope.
Generalized Bessel and free-upper-parameter truncated binomial polynomial compositions, and arbitrary rational compositions of graph Schrödinger polynomials, are not among that earlier list.


\clearpage

# Hahn and little q-Jacobi with only one free shape parameter

These results strengthen the earlier fixed-cutoff rational-composition
theorems, which left both shape parameters independent. Here the cutoff and
the first shape are fixed, the second shape alone remains indeterminate, and
every polynomial substitution is allowed. All singular fixed first shapes
are described through the canonical monic continuation.

## 1. A Newton expansion in the parameter and any triangular spectral basis

### Theorem 1

Let \(a_0,\ldots,a_{n-1}\) be distinct complex numbers, and let
\(\gamma_0\gamma_n\ne0\). Take arbitrary complex polynomials \(B_k\) with
degree k, for \(0\le k\le n\). In particular \(B_0\) is a nonzero constant. Put
\[
A_k(T)=\prod_{j<k}(T-a_j),
\]
\[
F_n(T,Y)=\sum_{k=0}^n\gamma_k A_k(T)B_k(Y).
\tag{1}
\]
For every nonconstant \(G\in\mathbb C[X]\),
\[
\boxed{F_n(T,G(X))\text{ is irreducible over }\mathbb C(T).}
\tag{2}
\]
Its degree is \(n\deg G\). Intermediate coefficients \(\gamma_k\)
may be zero.

**Proof.** Let \(D=\deg G\) and \(H(X,T)=F_n(T,G(X))\). Modulo \(T-a_0\), H is the
nonzero constant \(\gamma_0B_0\). Its X-degree is \(nD\), and its leading
X-coefficient is
\[
\gamma_n A_n(T)\operatorname{lc}(B_n)\operatorname{lc}(G)^n.
\]
This coefficient is divisible by \(T-a_0\) exactly once, because the parameter
nodes are distinct. Hence the reciprocal polynomial
\[
X^{nD}H(X^{-1},T)
\]
is Eisenstein at \(T-a_0\): its leading coefficient is a unit at that prime,
all lower coefficients are divisible by it, and its constant coefficient
has valuation one. Irreducibility of the reciprocal, and then of H, follows.
No covering-space or full-Galois-group argument is needed. \(\square\)

The spectral bases \(B_k(Y)=Y^k\), \((-Y)_k\), \((Y;q)_k\),
and \((a+iY)_k\) all fit this theorem. The nodes of a Newton spectral
basis need not be distinct for this argument; only the parameter-node
condition matters.

## 2. Ordinary Hahn: every fixed cutoff and every first shape

Use
\[
Q_n(Y;\alpha,\beta,N)
={}_3F_2\!\left(\begin{matrix}-n,n+\alpha+\beta+1,-Y\\
\alpha+1,-N\end{matrix};1\right).
\tag{3}
\]
This is DLMF 18.20.5, <https://dlmf.nist.gov/18.20>.
Fix an integer \(N\ge1\), take \(1\le n\le N\), fix \(\alpha\in\mathbb C\), and
let \(\beta\) be indeterminate. Put
\[
T=n+\alpha+\beta+1,
\]
and use the canonical monic form
\[
\mathsf H_n(Y;\alpha,\beta,N)
=\frac{(\alpha+1)_n(-N)_n}{(T)_n}
 Q_n(Y;\alpha,\beta,N).
\tag{4}
\]
At a zero of \((\alpha+1)_n\), equation (4) means its coefficientwise
continuation from the finite sum, in which the quotient
\((\alpha+1)_n/(\alpha+1)_k\) is first written as
\((\alpha+1+k)_{n-k}\). Its leading coefficient in Y is one, and all
coefficients are well-defined rational functions of \(\beta\).

### Theorem 2

For every nonconstant polynomial \(G\in\mathbb C[X]\):

1. If \((\alpha+1)_n\ne0\), then
   \[
   \mathsf H_n(G;\alpha,\beta,N)
   \text{ is irreducible over }\mathbb C(\beta).
   \tag{5}
   \]
2. If \(\alpha=-s\) with \(1\le s\le n\), put \(m=n-s\). Then
   \[
   \boxed{\mathsf H_n(G;-s,\beta,N)=
   \left(\prod_{j=0}^{s-1}(G-j)\right)
   \mathsf H_m(G-s;s,\beta,N-s).}
   \tag{6}
   \]
   The last factor is one if \(m=0\) and is irreducible over \(\mathbb C(\beta)\) otherwise.
   The other factors are exactly the constant-field factors of the displayed
   \(G-j\), with their multiplicities. They are coprime to the last factor.

Thus the theorem gives the complete factorization for every fixed complex
first shape, every cutoff, every admissible degree, and every polynomial
substitution. For each \(\alpha\notin\{-1,-2,\ldots\}\), it gives
irreducibility in every admissible degree without exceptions.

**Proof of (5).** Expand (3):
\[
Q_n=\sum_{k=0}^n
\frac{(-n)_k}{(\alpha+1)_k(-N)_k k!}(T)_k(-Y)_k.
\tag{7}
\]
The two prefix lists are −j in T and j in Y. Both endpoint coefficients
are nonzero. Theorem 1 applies, and multiplying by the nonzero \(\beta\)-dependent
scalar in (4) does not change irreducibility.

**Proof of (6).** In \((\alpha+1)_nQ_n\), the summands with \(k<s\)
vanish at \(\alpha=-s\). Put \(k=s+j\) in the remaining terms and use
\[
(-Y)_{s+j}=(-Y)_s(s-Y)_j,
\quad (T)_{s+j}=(T)_s(T+s)_j,
\]
\[
(1-s+s+j)_{n-s-j}=\frac{(n-s)!}{j!}.
\]
Up to a nonzero \(\beta\)-dependent scalar, the remaining sum is
\[
(-Y)_s\,
{}_3F_2\!\left(\begin{matrix}-m,T+s,-(Y-s)\\
s+1,-(N-s)\end{matrix};1\right).
\]
Here \(T+s=n+\beta+1=m+s+\beta+1\), so the last polynomial is
the Hahn polynomial stated in (6). Both sides of (6) are monic, which
fixes the scalar as one. Its first shape s is nonsingular, so (5) proves
the irreducibility of the nonconstant last factor. It cannot share a
constant-field root with a \(G-j\), since an irreducible polynomial involving
\(\beta\) cannot have such a root; equivalently its finite sum has a nonzero
constant term as a polynomial in its free upper parameter. \(\square\)

## 3. q-Hahn: all first shapes at each fixed non-root-of-unity base

Fix any \(q\in\mathbb C^\times\) that is not a root of unity.
Fix \(N\ge1\) and \(1\le n\le N\). The standard q-Hahn definition is
\[
Q_n(Y;\alpha,\beta,N;q)
={}_3\phi_2\!\left(\begin{matrix}q^{-n},\alpha\beta q^{n+1},Y\\
\alpha q,q^{-N}\end{matrix};q,q\right).
\tag{8}
\]
The variable is the polynomial lattice coordinate Y, whose usual discrete
values are \(q^{-x}\). See Koekoek–Swarttouw (3.6.1), or DLMF §18.27(ii),
<https://dlmf.nist.gov/18.27>.

Write \(A=\alpha q\), \(B=q^{-N}\), and
\(T=\alpha\beta q^{n+1}\). Use the monic form
\[
\mathsf Q_n(Y;\alpha,\beta,N;q)
=\frac{(A;q)_n(B;q)_n}{(T;q)_n}Q_n(Y;\alpha,\beta,N;q),
\tag{9}
\]
again defined at a zero of \((A;q)_n\) by first replacing
\((A;q)_n/(A;q)_k\) with \((Aq^k;q)_{n-k}\) in the finite sum.
This is a well-defined monic polynomial over \(\mathbb C(\beta)\) for every fixed \(\alpha\),
including \(\alpha=0\).

### Theorem 3

For every nonconstant \(G\in\mathbb C[X]\), the following list is complete.

1. If \(\alpha\ne0\) and \((\alpha q;q)_n\ne0\), then
   \(\mathsf Q_n(G;\alpha,\beta,N;q)\) is irreducible over \(\mathbb C(\beta)\).
2. If \(\alpha=q^{-s}\), \(1\le s\le n\), put \(m=n-s\). Then
   \[
   \boxed{\mathsf Q_n(G;q^{-s},\beta,N;q)=
   \left(\prod_{j=0}^{s-1}(G-q^{-j})\right)
   q^{-sm}\mathsf Q_m(q^sG;q^s,\beta,N-s;q).}
   \tag{10}
   \]
   The last monic-in-G factor is one for \(m=0\), and otherwise irreducible.
3. If \(\alpha=0\), the second shape disappears and the complete constant-field
   factorization begins with
   \[
   \boxed{\mathsf Q_n(G;0,\beta,N;q)
   =\prod_{j=0}^{n-1}(G-q^{j-N}).}
   \tag{11}
   \]
   Over \(\mathbb C(\beta)\), factor each of these fixed polynomials over C, retaining its
   ordinary root multiplicities.

These cases cover every complex \(\alpha\). In (10), the last factor is coprime to
the preceding constant-field factors.

**Proof.** In case 1, T is a genuine free parameter because \(\alpha\ne0\), and
the finite sum in (8) is
\[
\sum_{k=0}^n
\frac{(q^{-n};q)_kq^k}{(A;q)_k(B;q)_k(q;q)_k}
 (T;q)_k(Y;q)_k.
\tag{12}
\]
The prefix nodes in both T and Y are \(q^{-j}\), all distinct. The
endpoint coefficients are nonzero, so Theorem 1 proves the assertion.

For case 2, multiply (8) by \((A;q)_n\). Since \(A=q^{1-s}\), the terms
with \(k<s\) vanish. In the remaining terms put \(k=s+j\). The identity
\[
(Aq^{s+j};q)_{n-s-j}
=(q^{1+j};q)_{m-j}=\frac{(q;q)_m}{(q;q)_j}
\]
shows that, up to a scalar in \(\mathbb C(\beta)\), the residual finite sum is
\[
(Y;q)_s\,
{}_3\phi_2\!\left(\begin{matrix}q^{-m},Tq^s,Yq^s\\
q^{s+1},Bq^s\end{matrix};q,q\right).
\tag{13}
\]
Now \(Bq^s=q^{-(N-s)}\), and
\(Tq^s=\beta q^{n+1}=q^s\beta q^{m+1}\).
Thus the residual is the q-Hahn polynomial in (10). Comparing monic leading
coefficients gives exactly the scalar \(q^{-sm}\). Its new first shape
\(q^s\) is nonzero and nonsingular, so case 1 applies.

For \(\alpha=0\) the terminating q-Chu–Vandermonde identity gives
\[
{}_2\phi_1(q^{-n},Y;B;q,q)
=\frac{Y^n(B/Y;q)_n}{(B;q)_n}.
\tag{14}
\]
Multiplying by the monic factor \((B;q)_n\) gives (11). Identity (14)
also follows directly by expanding its product with the finite q-binomial
theorem and comparing coefficients. \(\square\)

## 4. Little q-Jacobi: every fixed lower shape

Fix q as in Section 3, fix \(a\in\mathbb C\), let b be indeterminate,
and put
\[
p_n(Y;a,b\mid q)
={}_2\phi_1(q^{-n},abq^{n+1};aq;q,qY).
\tag{15}
\]
Use its canonical monic form \(\mathsf L_n\), obtained by multiplying
by
\[
\frac{(aq;q)_n}{\lambda_{n,n}(q)(abq^{n+1};q)_n},
\qquad \lambda_{n,n}=(-1)^nq^{-n(n-1)/2},
\tag{16}
\]
and canceling before evaluating a singular a. This makes sense for every
fixed a because b is free, including \(a=0\).

### Theorem 4

For every \(n\ge1\) and every nonconstant \(G\in\mathbb C[X]\):

1. If \(a\ne0\) and \((aq;q)_n\ne0\), then
   \(\mathsf L_n(G;a,b\mid q)\) is irreducible over \(\mathbb C(b)\).
2. If \(a=q^{-s}\), \(1\le s\le n\), then
   \[
   \boxed{\mathsf L_n(G;q^{-s},b\mid q)
   =G^s\mathsf L_{n-s}(G;q^s,b\mid q).}
   \tag{17}
   \]
   The last factor is one when \(n=s\) and irreducible otherwise.
3. At \(a=0\),
   \[
   \boxed{\mathsf L_n(G;0,b\mid q)=
   \prod_{j=0}^{n-1}(G-q^j).}
   \tag{18}
   \]

This is a complete factorization over \(\mathbb C(b)\), with the constant-field factors
in (17)–(18) split over C with their actual multiplicities.

**Proof.** In the nonsingular case put \(T=abq^{n+1}\). The finite sum is
\[
\sum_{k=0}^n
\frac{(q^{-n};q)_kq^k}{(aq;q)_k(q;q)_k}(T;q)_kY^k.
\]
The one-prefix Newton theorem proves case 1. When \(a=q^{-s}\), the same
index shift \(k=s+j\) used in Section 3 gives, up to a nonzero shape-dependent
scalar,
\[
Y^s{}_2\phi_1(q^{-(n-s)},abq^{n+1+s};q^{s+1};q,qY).
\]
Since \(abq^{n+1+s}=bq^{n+1}=q^sbq^{n-s+1}\), monic normalization
gives (17). For \(a=0\), the finite q-binomial theorem gives
\(p_n(Y;0,b\mid q)=(q^{1-n}Y;q)_n\), whose monic form is (18).
\(\square\)

## 5. Continuous Hahn: every triple of fixed shapes, including singular triples

The continuous Hahn normalization is
\[
p_n(X;a,b,c,d)=
\frac{i^n(a+c)_n(a+d)_n}{n!}
{}_3F_2\!\left(\begin{matrix}-n,n+a+b+c+d-1,a+iX\\
a+c,a+d\end{matrix};1\right).
\tag{19}
\]
Fix arbitrary \(a,c,d\in\mathbb C\) and leave b free. Write
\(T=n+a+b+c+d-1\), and let
\[
\mathsf P_n(X;a,b,c,d)=\frac{n!}{(T)_n}p_n(X;a,b,c,d)
\tag{20}
\]
be the monic form. At a zero of either lower-parameter Pochhammer, cancel
the finite products against the prefactor in (19) before evaluation. The
leading coefficient remains one over \(\mathbb C(b)\).

If \((a+c)_n(a+d)_n\ne0\), then for every nonconstant \(G\in\mathbb C[X]\),
\[
\boxed{\mathsf P_n(G(X);a,b,c,d)\text{ is irreducible over }\mathbb C(b).}
\tag{21}
\]

Otherwise, define
\[
R=\max\{s\in\{1,\ldots,n\}:a+c=1-s\text{ or }a+d=1-s\}.
\tag{22}
\]
If \(a+c=1-R\), the complete factorization is
\[
\boxed{\mathsf P_n(G;a,b,c,d)=
\left(\prod_{j=0}^{R-1}(G-i(a+j))\right)
\mathsf P_{n-R}(G;a+R,b,c+R,d).}
\tag{23}
\]
If instead \(a+d=1-R\), interchange c and d in (23). Either choice is
valid if both equalities hold. The last factor is one for \(R=n\), and otherwise
irreducible over \(\mathbb C(b)\). All other factors are the fixed constant-field
factorizations of the displayed \(G-i(a+j)\), with their multiplicities.

**Proof.** In the nonsingular case, T is a free parameter and
\((a+iY)_k\) is a polynomial of degree k. Apply Theorem 1 directly to
the finite sum in (19). This proves (21).

For the singular case assume \(a+c=1-R\), put \(m=n-R\), and write \(Z=a+iY\).
In the canceled finite sum, all terms \(k<R\) vanish. On setting \(k=R+j\),
the factor from the first denominator becomes
\[
(a+c+R+j)_{n-R-j}=(1+j)_{m-j}=\frac{m!}{j!}.
\]
As in Section 2, the remaining sum is, up to a nonzero b-dependent scalar,
\[
(Z)_R\,
{}_3F_2\!\left(\begin{matrix}-m,T+R,Z+R\\
R+1,a+d+R\end{matrix};1\right).
\tag{24}
\]
This is the continuous Hahn polynomial with parameters
\((a+R,b,c+R,d)\), since its upper parameter is \(T+R\). The first lower
parameter is \(R+1\). The second lower parameter satisfies
\((a+d+R)_m\ne0\): any zero would give an active singular index \(s>R\)
in (22). The residual is therefore irreducible by (21). The original and
residual monic normalizations convert
\(i^{-R}(a+iY)_R\) to
\(\prod_{j<R}(Y-i(a+j))\), proving (23) with scalar one. The
fixed factors cannot divide the residual, because its terminating sum
specializes to one when its free upper parameter is zero. This completes
every fixed triple and every degree. \(\square\)

The standard normalization (19) is Koekoek–Swarttouw (1.4.1).

## References and exact scope

* NIST DLMF §18.20, classical discrete definitions:
  <https://dlmf.nist.gov/18.20>.
* NIST DLMF §18.27, little q-Jacobi and q-Hahn definitions:
  <https://dlmf.nist.gov/18.27>.
* Koekoek–Swarttouw, report 98-17, §§1.4, 1.5, 3.6, 3.12:
  <https://tudelft.roelofkoekoek.nl/documents/as98.pdf>.
* NIST DLMF §17.6, terminating q-Chu–Vandermonde summations:
  <https://dlmf.nist.gov/17.6>.

All base-change and irreducibility arguments are proved above. The named
definitions and elementary finite-sum identities specify normalizations.
The conclusions are over a function field with exactly the indicated free
shape; they do not imply irreducibility after that last shape is specialized
to a number.

## Exact verification

The companion verifier passed 195 exact identities for the monic
normalizations and singular-shape factorizations: 30 ordinary Hahn, 60
q-Hahn, 60 little q-Jacobi, and 45 continuous Hahn cases. These finite
checks verify constants and parameter shifts; the preceding arguments
prove every admissible degree.


\clearpage

# Further complete families at fixed bases

## Scope and conventions

All irreducibility assertions below are in characteristic zero. The shape
letters displayed in a function field are indeterminates. A fixed substitution
has coefficients independent of those shape letters. Thus a theorem over
\(\mathbb C(a)\) is a geometric function-field theorem, not a claim about
every numerical specialization of \(a\).

The earlier 103-page dossier proved rational composition theorems for 23
generic orthogonal families. It did not include little q-Jacobi in that list.
It proved the continuous big q-Hermite rational-composition theorem with q
transcendental, and did not classify every rational numerical base. The earlier
88-page dossier treated power substitutions for Al-Salam–Carlitz I/II and
several related families, with q nonzero and not a root of unity. The results
here add arbitrary polynomial substitutions, fixed-base theorems, and exact
root-of-unity factorizations. No historical-priority claim is made for these
deductions.

For \(q\ne0\), write
\[
(A;q)_k=\prod_{j=0}^{k-1}(1-Aq^j),\qquad
{n\brack k}_q\in\mathbb Z[q]
\]
for the q-Pochhammer symbol and Gaussian binomial polynomial. Gaussian
binomials at roots of unity mean their polynomial values. In a terminating
series, we cancel
\[
\frac{(q^{-n};q)_k}{(q;q)_k}
=(-1)^kq^{-nk+\binom{k}{2}}{n\brack k}_q
\tag{0.1}
\]
before specializing q. This specifies the canonical coefficientwise
continuation at a root of unity and removes any ambiguity from a displayed
hypergeometric quotient of zeros.

The standard definitions and normalizations are in Koekoek–Swarttouw,
*The Askey-scheme of hypergeometric orthogonal polynomials and its q-analogue*,
report 98-17, §§3.12, 3.18, 3.20–3.25. Primary source:
<https://tudelft.roelofkoekoek.nl/documents/as98.pdf>.
The finite q-binomial theorem and conventions are also in DLMF §17.2:
<https://dlmf.nist.gov/17.2>.

## 1. Two elementary base-change principles

### Lemma 1.1: polynomial substitutions from a split place at infinity

Let k be algebraically closed of characteristic zero, and let
\(F(T,Y)\in k[T,Y]\) be irreducible, with positive degree in both variables.
Suppose that its splitting field in T over \(k(Y)\) is unramified at
\(Y=\infty\). Then, for every nonconstant \(G\in k[X]\),
\[
F(T,G(X))\text{ is irreducible in }k(T)[X].
\tag{1.1}
\]

**Proof.** Put \(K=k(Y)\), let E be the splitting field in T, and embed
\(K\subset L=k(X)\) by \(Y=G(X)\). Let \(M=E\cap L\). The place at
infinity of L is the unique place over infinity of K, and is totally ramified.
Every intermediate extension of L/K consequently has one place over infinity
and ramification index equal to its degree. On the other hand, M/K is
unramified there because M is contained in E. Hence \([M:K]=1\).
Since E/K is Galois, E and L are linearly disjoint. The transitive action on
the T-roots survives the base change. Thus \(F(T,G)\) is irreducible over
\(k(X)\) as a polynomial in T.

The coefficients of F, viewed as a polynomial in T, have gcd one in \(k[Y]\):
otherwise their common factor would factor F. A Bézout relation for these
coefficients survives substitution \(Y=G\), so the new polynomial is
primitive over \(k[X]\). Gauss's lemma now gives (1.1). Its X-degree is
\((\deg_YF)\deg G\). \(\square\)

### Lemma 1.2: rational substitutions avoiding all constant branch values

Let k be algebraically closed of characteristic zero and let \(\Omega\) be an
algebraically closed extension of k. Suppose that
\(F(T,Y)\in\Omega[T,Y]\) is irreducible, with positive degree in both variables, and its splitting field E in T
over \(\Omega(Y)\) is unramified at each \(Y=c\),
\(c\in k\cup\{\infty\}\). For any nonconstant rational map
\(G=U/V\in k(X)\), with coprime U,V and \(d=\deg_YF\), the polynomial
\[
V^dF(T,U/V)
\tag{1.2}
\]
is irreducible in \(\Omega(T)[X]\), and has X-degree
\(d\max(\deg U,\deg V)\).

**Proof.** All branch values of \(\Omega(X)/\Omega(Y)\) lie in
\(k\cup\{\infty\}\). Its intersection with E is unramified at those
places because E is, and at all other places because the rational cover is.
Riemann–Hurwitz excludes a nontrivial everywhere-unramified cover of the
projective line. The intersection is therefore \(\Omega(Y)\), and the
same Galois argument preserves irreducibility in T.

There is no content in X. At a point where V is nonzero, content would mean
that \(F(T,c)\) vanishes identically in T, and hence that \(Y-c\)
divides F. At a zero of V the value of (1.2) is the nonzero leading
Y-coefficient of F times \(U^d\). The same reasoning at \(X=\infty\) gives the
stated degree. Gauss's lemma finishes the proof. \(\square\)

## 2. Two Newton bases and a monomial basis

### Theorem 2.1

Fix \(n\ge1\), distinct complex numbers \(a_0,\ldots,a_{n-1}\), and distinct
complex numbers \(b_0,\ldots,b_{n-1}\). The two lists may intersect.
Fix \(\lambda_0,\ldots,\lambda_n\in\mathbb C\), with
\(\lambda_0\lambda_n\ne0\); intermediate coefficients may vanish.
Set
\[
A_k(T)=\prod_{j=k}^{n-1}(T-a_j),\qquad
B_k(Z)=\prod_{j=0}^{k-1}(Z-b_j),
\]
\[
F(T,Z,Y)=\sum_{k=0}^n\lambda_k B_k(Z)Y^kA_k(T).
\tag{2.1}
\]
For every fixed nonconstant rational \(G=U/V\in\mathbb C(X)\), in
lowest terms,
\[
\boxed{V^nF(T,Z,U/V)\text{ is irreducible over }\mathbb C(T,Z).}
\tag{2.2}
\]
Its degree is \(n\deg G\), where \(\deg G=\max(\deg U,\deg V)\).

**Proof.** Take \(\Omega=\overline{\mathbb C(Z)}\). As a polynomial
in Y over \(\Omega[T]\), F is Eisenstein at \(T-a_{n-1}\): its leading
Y-coefficient is \(\lambda_nB_n(Z)\), a nonzero constant of \(\Omega\);
every other coefficient contains \(T-a_{n-1}\); and the constant
coefficient \(\lambda_0A_0(T)\) contains it exactly once. Thus F is
irreducible over \(\Omega(T)\), and consequently over \(\Omega(Y)\) in T. Its T-leading
coefficient is the nonzero constant \(\lambda_0\).

For any fixed \(y\in\mathbb C\), specialize Z to \(b_0\). Then
\[
F(T,b_0,y)=\lambda_0A_0(T)
\]
has n distinct roots. Hence the T-discriminant at \(Y=y\) is a nonzero
polynomial in Z. It is a unit for the \(Y=y\) valuation over \(\Omega\). All finite
constant Y-values are therefore unramified.

At infinity, put \(s=Y^{-1}\), \(T=R/s\). The polynomial
\(s^nF(R/s,Z,s^{-1})\) reduces at \(s=0\) to
\[
Q(R,Z)=\sum_{k=0}^n\lambda_kB_k(Z)R^{n-k}.
\tag{2.3}
\]
This is Eisenstein at \(Z-b_0\), now as a polynomial in R. It is
irreducible over \(\mathbb C(Z)\), and hence separable in characteristic
zero. Its constant coefficient is nonzero. Its n distinct nonzero roots in \(\Omega\)
lift to power series in s. Thus all original T-roots lie in \(\Omega((s))\), and
infinity is unramified. Lemma 1.2 proves the assertion. \(\square\)

This theorem is a distinct complement to the previous three-Newton-bases
theorem: the spectral basis here is \(1,Y,\ldots,Y^n\), whose nodes
coincide. The proof instead uses Eisenstein at the final denominator node.

### Theorem 2.2: little q-Jacobi, every base and every rational map

For \(q\ne0\) define the canceled polynomial
\[
J_n(A,C,Y;q)=\sum_{k=0}^n\lambda_{n,k}(q)(C;q)_k
 (Aq^k;q)_{n-k}Y^k,
\tag{2.4}
\]
where
\[
\lambda_{n,k}(q)=(-1)^kq^{\binom{k}{2}-(n-1)k}{n\brack k}_q.
\tag{2.5}
\]
For q not a root of unity this is
\[
J_n=(A;q)_n\,{}_2\phi_1(q^{-n},C;A;q,qY).
\]
The standard little q-Jacobi polynomial is obtained by
\[
A=aq,\qquad C=abq^{n+1}.
\tag{2.6}
\]
These parameters generate the same function field as a,b for every fixed
\(q\ne0\). The standard definition is Koekoek–Swarttouw (3.12.1), also DLMF
§18.27(iv), <https://dlmf.nist.gov/18.27>.

Let \(G=U/V\in\mathbb C(X)\) be nonconstant and in lowest terms.

1. If q is not a root of unity, then \(V^nJ_n(A,C,G;q)\) is
   irreducible over \(\mathbb C(A,C)\) for every \(n\ge1\).
2. If q has order \(\ell\), write \(n=m\ell+r\), \(0\le r<\ell\).
   The complete irreducible factorization is
   \[
   V^nJ_n(A,C,U/V;q)=
   \bigl((1-A^\ell)V^\ell-(1-C^\ell)U^\ell\bigr)^m
   \bigl(V^rJ_r(A,C,U/V;q)\bigr).
   \tag{2.7}
   \]
   The final factor is one when \(r=0\). Every displayed nonconstant factor is
   irreducible. If r>0, the two factors are distinct, since their degrees are
   \(\ell\deg G\) and \(r\deg G\).

Consequently, for all nonzero q, the composition is irreducible exactly when
q is not a root of unity or \(n\le\operatorname{ord}(q)\).

**Proof in the irreducible range.** For q not a root of unity, or for
\(n\le\ell=\operatorname{ord}(q)\), the nodes \(q^{-j}\),
\(0\le j<n\), are distinct. Both \((C;q)_k\) and
\((Aq^k;q)_{n-k}\) are nonzero scalar multiples of the prefix and suffix
Newton products in Theorem 2.1. Their endpoint coefficients are nonzero:
\(\lambda_{n,0}=1\) and
\(\lambda_{n,n}=(-1)^nq^{-n(n-1)/2}\). Thus Theorem 2.1 applies,
including \(n=\ell\), when the intermediate Gaussian coefficients vanish.

**Proof of the block factorization.** The finite q-binomial identity
\[
\prod_{j=0}^{n-1}(1+q^jZ)
=\sum_{k=0}^nq^{\binom{k}{2}}{n\brack k}_qZ^k
\tag{2.8}
\]
follows by induction. At a primitive \(\ell\)th root,
\(\prod_{j=0}^{\ell-1}(1+q^jZ)=1-(-Z)^\ell\).
Comparing coefficients in \(n=m\ell+r\) gives, for \(k=s\ell+t\) with \(0\le t<\ell\),
\[
\lambda_{n,s\ell+t}=
\begin{cases}
\binom ms(-1)^s\lambda_{r,t},&0\le t\le r,\\
0,&r<t<\ell.
\end{cases}
\tag{2.9}
\]
Also
\[
(C;q)_{s\ell+t}=(1-C^\ell)^s(C;q)_t,
\]
\[
(Aq^{s\ell+t};q)_{n-s\ell-t}
=(1-A^\ell)^{m-s}(Aq^t;q)_{r-t}.
\]
The sum over s is an ordinary binomial expansion, yielding
\[
J_n=\bigl(1-A^\ell-(1-C^\ell)Y^\ell\bigr)^mJ_r.
\]
After clearing V, this is (2.7). The irreducibility just proved for degrees
\(\ell\) and r completes the classification. \(\square\)

## 3. One Newton basis and polynomial substitutions

### Lemma 3.1

Let \(b_0,\ldots,b_{n-1}\) be distinct complex numbers and
\(\gamma_0\gamma_n\ne0\). Then
\[
Q(T,Y)=\sum_{k=0}^n\gamma_k
 \prod_{j<k}(T-b_j)Y^k
\tag{3.1}
\]
satisfies
\[
Q(T,G(X))\text{ irreducible over }\mathbb C(T)
\]
for every nonconstant polynomial G.

**Proof.** Let \(D=\deg G\), and work at the prime
\(\pi=T-b_0\). Reduction modulo \(\pi\) gives
\(Q(T,G(X))\equiv\gamma_0\), a nonzero constant. Its coefficient of
\(X^{nD}\) is
\[
\gamma_n\prod_{j<n}(T-b_j)\operatorname{lc}(G)^n,
\]
which has \(\pi\)-valuation exactly one because the nodes are distinct.
The reciprocal polynomial
\(X^{nD}Q(T,G(X^{-1}))\) therefore has a unit leading coefficient,
all other coefficients divisible by \(\pi\), and constant coefficient
not divisible by \(\pi^2\). Eisenstein proves its irreducibility over
\(\mathbb C(T)\), and reciprocal reversal proves the assertion.
\(\square\)

### Theorem 3.2: alternative q-Charlier, every nonzero base

Define, for \(q\ne0\),
\[
K_n(Y;a;q)=\sum_{k=0}^n\lambda_{n,k}(q)(-aq^n;q)_kY^k.
\tag{3.2}
\]
For nonsingular q this is the standard
\({}_2\phi_1(q^{-n},-aq^n;0;q,qY)\), Koekoek–Swarttouw (3.22.1).
For every fixed nonconstant polynomial G, the complete answer over
\(\mathbb C(a)\) is:

* If q is not a root of unity, \(K_n(G;a;q)\) is irreducible for every
  \(n\ge1\).
* If q has order \(\ell\) and \(n=m\ell+r\), \(0\le r<\ell\), then
  \[
  \boxed{K_n(G;a;q)=
  \bigl(1-(1-(-a)^\ell)G^\ell\bigr)^m K_r(G;a;q).}
  \tag{3.3}
  \]
  Every displayed nonconstant factor is irreducible; the last is one for
  \(r=0\).

Thus irreducibility holds exactly when q is not a root of unity or \(n\le\operatorname{ord}(q)\).

**Proof.** In degrees \(n\le\operatorname{ord}(q)\), or at a non-root-of-unity base, the
factors \((-aq^n;q)_k\) form a Newton basis in a with distinct nodes.
The endpoint coefficients in (3.2) are nonzero. Lemma 3.1 gives every
polynomial substitution. At a root of order \(\ell\), equation (2.9) and
\[
(-aq^n;q)_{s\ell+t}
=(1-(-a)^\ell)^s(-aq^r;q)_t
\]
give (3.3) by the binomial theorem. The block is \(K_\ell\), and its irreducibility
is included in the preceding argument. \(\square\)

## 4. Al-Salam–Carlitz I and II: all complex bases and all degrees

Use the monic normalization
\[
U_n(Y;a,q)=\sum_{k=0}^n {n\brack k}_q
 (-a)^{n-k}q^{\binom{n-k}{2}}
 \prod_{j=0}^{k-1}(Y-q^j).
\tag{4.1}
\]
This is exactly Koekoek–Swarttouw's \(U_n^{(a)}(Y;q)\), equation
(3.24.1), after using (0.1). It is polynomial in q,a,Y, so \(q=0\) and all
roots of unity are defined without regularization. Its recurrence is
\[
U_0=1,\quad U_1=Y-a-1,
\]
\[
U_{j+1}=(Y-(a+1)q^j)U_j
 +a q^{j-1}(1-q^j)U_{j-1}\quad(j\ge1).
\tag{4.2}
\]
For \(q\ne0\) put
\[
V_n(Y;a,q)=U_n(Y;a,q^{-1}),
\tag{4.3}
\]
the standard Al-Salam–Carlitz II family (the exact inversion identity is
the remark after Koekoek–Swarttouw (3.25.12)).

### Theorem 4.1

Let \(G\in\mathbb C[X]\) be nonconstant.

1. For every fixed nonzero q that is not a root of unity, both
   \(U_n(G;a,q)\) and \(V_n(G;a,q)\) are irreducible over \(\mathbb C(a)\), for
   every \(n\ge1\).
2. For every root of unity q of order \(\ell\), write \(n=m\ell+r\), \(0\le r<\ell\). The exact
   irreducible factorizations are
   \[
   \boxed{U_n(G;a,q)=(G^\ell-a^\ell-1)^mU_r(G;a,q),}
   \tag{4.4}
   \]
   \[
   \boxed{V_n(G;a,q)=(G^\ell-a^\ell-1)^mV_r(G;a,q).}
   \tag{4.5}
   \]
   The final factor is one if \(r=0\), and each displayed nonconstant factor is
   irreducible. In particular, either composition is irreducible exactly
   when \(n\le\ell\).
3. At \(q=0\), \(U_1(G)\)=\(G-a-1\) is irreducible, and for \(n\ge2\),
   \[
   \boxed{U_n(G;a,0)=G^{n-2}(G-1)(G-a).}
   \tag{4.6}
   \]
   The factor \(G-a\) is irreducible over \(\mathbb C(a)\); the other factors are exactly
   the constant-field factorizations of G and \(G-1\), with the indicated
   multiplicities.

Thus the theorem treats every complex base at which each family is defined,
every index, and every polynomial substitution.

**Irreducibility in degrees with distinct nodes.** Regard U as a
polynomial in a over \(\mathbb C[Y]\). Its leading a-coefficient is
\((-1)^nq^{\binom n2}\ne0\). Every other a-coefficient in (4.1) is
divisible by \(Y-1\), whereas its constant coefficient
\(\prod_{j<n}(Y-q^j)\) has a simple zero there whenever the n nodes are
distinct. Hence U is Eisenstein at \(Y=1\).

At \(Y=\infty\) set \(a=RY\) and divide by \(Y^n\). The reduction is
\[
\sum_{k=0}^n{n\brack k}_q(-R)^{n-k}q^{\binom{n-k}{2}}
=(R;q)_n.
\tag{4.7}
\]
Its n roots \(1,q^{-1},\ldots,q^{-(n-1)}\) are distinct. Therefore
the splitting field in a is unramified at infinity of Y. Lemma 1.1 gives
every polynomial substitution. This argument applies both at a
non-root-of-unity base and whenever \(n\le\operatorname{ord}(q)\), including \(n=\operatorname{ord}(q)\).

**Complete root-of-unity factorization.** At a primitive \(\ell\)th root, the
finite q-binomial theorem makes the intermediate coefficients of (4.1) at
\(n=\ell\) vanish. Since
\(q^{\ell(\ell-1)/2}=(-1)^{\ell-1}\), it follows that
\[
U_\ell(Y;a,q)=Y^\ell-a^\ell-1.
\]
The recurrence coefficients in (4.2) have period \(\ell\), and the coefficient
of \(U_{j-1}\) vanishes whenever \(\ell\) divides j. Starting at each such break gives
\(U_{m\ell+r}=U_\ell^mU_r\) by induction. This proves (4.4), and
(4.3) proves (4.5). Irreducibility of the blocks and of the remaining
degree-r factors was proved above.

At \(q=0\), recurrence (4.2) first gives
\(U_2=(Y-1)(Y-a)\), and thereafter \(U_{j+1}=YU_j\) for \(j\ge2\).
This proves (4.6), including every multiplicity. \(\square\)

## 5. Wall, q-Laguerre, and q-Charlier at every positive real base

### Lemma 5.1: simplicity of Rogers–Szegő polynomials

For every real \(q>0\) with \(q\ne1\) and every \(n\ge1\),
\[
R_n(Z;q)=\sum_{k=0}^n{n\brack k}_q Z^k
\tag{5.1}
\]
has n distinct nonzero roots.

**Proof.** Define monic continuous q-Hermite polynomials by
\[
h_0=1,\quad h_1=T,\quad
h_{j+1}=Th_j-(1-q^j)h_{j-1}.
\]
An induction gives
\[
R_n(z^2;q)=z^nh_n(z+z^{-1};q).
\tag{5.2}
\]
For \(0<q<1\), \(h_n\) is the characteristic polynomial of a real symmetric
tridiagonal matrix with off-diagonal entries \(\sqrt{1-q^j}\).
Every eigenspace has dimension at most one, by the three-term recurrence
for an eigenvector starting from its first coordinate; symmetry therefore
makes all eigenvalues simple. Each row sum in absolute value is strictly
less than 2, so all eigenvalues lie in (−2,2).

For \(q>1\), the polynomials \(i^{-n}h_n(iT;q)\) instead have the positive
recurrence coefficients \(q^j-1\), and the same real-symmetric-matrix
argument gives simple real zeros. Thus the \(h_n\) zeros are simple imaginary
numbers, in particular not \(\pm2\). In both cases \(h_n\) has simple roots and
does not vanish at \(\pm2\). The map \(z\mapsto z+z^{-1}\) has nonzero
derivative except at \(z=\pm1\). Equation (5.2) consequently has \(2n\) distinct
nonzero roots as a polynomial in z. Hence \(R_n\) has n distinct roots. Its
constant coefficient is one. \(\square\)

### Theorem 5.2

Fix any real \(q>0\), \(q\ne1\). Let a (or A below) be indeterminate. For every \(n\ge1\)
and every nonconstant polynomial \(G\in\mathbb C[X]\), the following are irreducible over
the respective shape field \(\mathbb C(a)\) or \(\mathbb C(A)\):

* little q-Laguerre / Wall \(p_n(G;a\mid q)\);
* q-Laguerre \(L_n(G;A,q)\), with \(A=q^\alpha\) used as the independent shape;
* q-Charlier \(C_n(G;a;q)\).

Here nonzero shape-dependent normalization factors are immaterial.

**Proof for Wall.** Put \(A=aq\) and clear the denominator:
\[
W_n(A,Y;q)=(A;q)_np_n(Y;a\mid q)
=\sum_{k=0}^n\lambda_{n,k}(q)
 (Aq^k;q)_{n-k}Y^k.
\tag{5.3}
\]
As a polynomial in Y, this is Eisenstein at \(A=q^{1-n}\): the
constant term \((A;q)_n\) has valuation one, every intermediate term
contains \(1-Aq^{n-1}\), and the leading Y-coefficient is nonzero and
independent of A. Thus \(W_n\) is irreducible in both orientations.

At \(Y=\infty\) put \(A=RY\) and divide by \(Y^n\). The resulting residual polynomial is
\[
(-1)^nq^{\binom n2}
 R^nR_n(q^{1-n}/R;q).
\tag{5.4}
\]
Lemma 5.1 makes its n roots distinct and nonzero. Hence the splitting
field in A over \(\mathbb C(Y)\) is unramified at infinity, and Lemma 1.1 applies.

**Transfers.** With \(A=q^\alpha\) independent, the exact standard identities are
\[
p_n(Y;A^{-1}\mid q^{-1})
=\frac{(q;q)_n}{(Aq;q)_n}L_n(-Y;A,q),
\tag{5.5}
\]
\[
C_n(-Y;-A^{-1};q)=(q;q)_nL_n(Y;A,q).
\tag{5.6}
\]
They are respectively the remarks following Koekoek–Swarttouw (3.20.11)
and (3.23.12); they can also be verified directly from their terminating
sums by (0.1). Since \(q^{-1}\) is again positive and unequal to one, (5.5) gives
the q-Laguerre assertion, and (5.6) gives q-Charlier. The parameter changes
\(A\leftrightarrow A^{-1}\) are rational changes of function field. \(\square\)

### A necessary boundary on the base range

The positive-base theorem for Wall polynomials cannot be enlarged to every
complex base while retaining every polynomial substitution. From (5.3),
\[
W_2(A,Y;-3)=-\frac13
\bigl(9A^2+6AY-6A+Y^2+2Y-3\bigr).
\]
Consequently the exact identity
\[
\boxed{W_2(A,1-X^2;-3)
=-\frac13(3A-X^2-2X)(3A-X^2+2X)}
\tag{5.7}
\]
gives a reducible polynomial composition at a fixed non-root-of-unity
base. This also explains why simplicity at infinity was checked explicitly
in Lemma 5.1: at \(q=-3\), the relevant Rogers--Szegő polynomial is
\(R_2(Z;-3)=(Z-1)^2\).

## 6. Continuous big q-Hermite: every complex base

Write
\[
P_0(Y;a,q)=1,\qquad P_1(Y;a,q)=Y-a,
\]
\[
P_{j+1}(Y;a,q)=(Y-aq^j)P_j(Y;a,q)
 -(1-q^j)P_{j-1}(Y;a,q)\quad(j\ge1).
\tag{6.1}
\]
Then \(P_n(Y;a,q)=H_n(Y/2;a\mid q)\), the monic continuous big
q-Hermite normalization; source: Koekoek--Swarttouw (3.18.4). Its
coefficients are polynomials in \(q,a,Y\), so (6.1) defines its canonical
coefficientwise continuation at every complex base.

Let
\[
D_\ell(Y)=2T_\ell(Y/2)
\]
be the monic Chebyshev polynomial, characterized by
\[
D_\ell(z+z^{-1})=z^\ell+z^{-\ell}.
\tag{6.2}
\]
For \(\ell\ge1\), it has \(\ell\) distinct roots
\(2\cos((2j-1)\pi/(2\ell))\), \(1\le j\le\ell\).

### Theorem 6.1: complete complex-base classification

For every \(q\in\mathbb C\), every \(n\ge1\), and every nonconstant
\(G\in\mathbb C[X]\), the following gives the complete factorization
over \(\mathbb C(a)\).

1. If \(q=0\), or if \(q\ne0\) is not a root of unity, then
   \(P_n(G;a,q)\) is irreducible for every \(n\).
2. If \(q\) has order \(\ell\), write \(n=m\ell+r\),
   \(0\le r<\ell\). Then
   \[
   \boxed{P_n(G;a,q)=
   \bigl(D_\ell(G)-a^\ell\bigr)^mP_r(G;a,q).}
   \tag{6.3}
   \]
   Every displayed nonconstant factor is irreducible. The final factor is
   one if \(r=0\); otherwise its degree \(r\deg G\) is smaller than
   the block degree \(\ell\deg G\), so the factors are distinct.

Thus, at every nonzero complex base, irreducibility holds exactly when
\(q\) is not a root of unity or \(n\le\operatorname{ord}(q)\).
At \(q=0\) it holds in every positive degree. These assertions include
all complex algebraic bases, not only rational, positive, or transcendental
ones.

### A finite identity that locates the first correction to each root

The following identity is polynomial in \(q,a\) and Laurent polynomial
in \(z\):
\[
\boxed{P_n(z+z^{-1};a,q)=
\sum_{k=0}^n {n\brack k}_q(az;q)_kz^{n-2k}.}
\tag{6.4}
\]
Here is a formal-series proof that does not require infinite products.
First work with \(q\) indeterminate and define
\[
E(t)=\sum_{m\ge0}\frac{t^m}{(q;q)_m},\qquad
H_A(t)=\sum_{k\ge0}\frac{(A;q)_kt^k}{(q;q)_k}.
\]
Coefficient comparison gives
\[
(1-t)E(t)=E(qt),\qquad
(1-t)H_A(t)=(1-At)H_A(qt).
\]
Therefore \(F(t)=E(zt)H_{az}(t/z)\) satisfies
\[
(1-(z+z^{-1})t+t^2)F(t)=(1-at)F(qt),\qquad F(0)=1.
\]
Its coefficients, written as \(P_n/(q;q)_n\), obey exactly (6.1).
The coefficient of \(t^n\) in the product is the right side of (6.4)
divided by \((q;q)_n\). This proves the identity for indeterminate
\(q\); cancellation leaves polynomials in \(q\), so it holds at every
complex base as well.

### Base irreducibility whenever \(q^s\ne1\) for \(1\le s\le n\)

Assume \(q\ne0\) and \(q^s\ne1\) for \(1\le s\le n\).
The highest total-degree part of \(P_n(Y;a,q)\) is
\(\prod_{j=0}^{n-1}(Y-aq^j)\). Its distinct slopes give formal Laurent
roots \(\theta_j(a)\in\mathbb C((a^{-1}))\) with
\(\theta_j(a)\sim aq^j\), \(0\le j<n\).

Put
\[
\eta_j=aq^j+a^{-1}q^{-j},\qquad
r_j=2(n-j)-1.
\]
In (6.4), take \(z=a^{-1}q^{-j}\). Since
\((q^{-j};q)_k=0\) for \(k>j\), this gives
\[
P_n(\eta_j;a,q)=
\sum_{k=0}^j{n\brack k}_q(q^{-j};q)_k
 a^{2k-n}q^{-j(n-2k)}.
\tag{6.5}
\]
Its highest power of \(a\) is \(a^{2j-n}\), with nonzero coefficient:
all factors in \({n\brack j}_q\) and \((q^{-j};q)_j\) are nonzero
under the stated hypothesis. On the other hand,
\[
P_n(\eta_j)=
(\eta_j-\theta_j)\prod_{i\ne j}(\eta_j-\theta_i),
\]
where the latter product has leading term
\(a^{n-1}\prod_{i\ne j}(q^j-q^i)\ne0\). Consequently
\[
\boxed{\theta_j(a)=aq^j+a^{-1}q^{-j}
-c_j a^{-r_j}+O(a^{-r_j-1}),}
\tag{6.6}
\]
with
\[
c_j=
\frac{{n\brack j}_q(q^{-j};q)_j q^{-j(n-2j)}}
 {\prod_{i\ne j}(q^j-q^i)}
=\frac{{n\brack j}_q q^{-jr_j}}{(q;q)_{n-1-j}}
\ne0.
\tag{6.7}
\]
The key point is that the first correction beyond
\(aq^j+a^{-1}q^{-j}\) occurs at a different order for each \(j\).

Suppose \(P_n\) had a proper monic factor over \(\mathbb C(a)\).
Its coefficients lie in \(\mathbb C[a]\), because \(P_n\) is monic
and \(\mathbb C[a]\) is integrally closed. Its roots select a nonempty
proper subset of the \(\theta_j\). Replace that factor by its monic
complement if necessary, so that the selected subset \(S\) does not
contain \(n-1\). Let \(k=\max S\); then \(k\le n-2\), hence
\(r_k\ge3\). In the trace \(\sum_{j\in S}\theta_j\), the coefficient
of \(a^{-r_k}\) is exactly \(-c_k\ne0\): all smaller indices have
strictly later corrections, while their two explicit terms have exponents
\(1\) and \(-1\). This contradicts the fact that the trace is a
polynomial in \(a\). Therefore \(P_n\) is irreducible. The case
\(n=1\) is immediate.

This proves base irreducibility for every non-root-of-unity base and, at a
root of order \(\ell\), for every \(n<\ell\). No restriction involving
0--1 polynomials, positivity, or the degree of the base over \(\mathbb Q\)
is needed.

### Root-of-unity blocks and polynomial substitutions

At a primitive \(\ell\)th root, all intermediate Gaussian coefficients
in (6.4) at degree \(\ell\) vanish, and
\((az;q)_\ell=1-a^\ell z^\ell\). Thus
\[
P_\ell(z+z^{-1};a,q)=z^\ell+z^{-\ell}-a^\ell,
\]
or
\[
P_\ell(Y;a,q)=D_\ell(Y)-a^\ell.
\tag{6.8}
\]
This polynomial is irreducible: as a polynomial in \(a\) it is
Eisenstein at \(Y-\rho\), for any simple root \(\rho\) of
\(D_\ell\). The same argument includes \(\ell=1\).

For all the degrees just proved irreducible, the powers
\(1,q,\ldots,q^{n-1}\) are distinct. At \(Y=\infty\), put
\(a=RY\). The degree-\(n\) reduction is
\[
Y^{-n}P_n(Y;RY,q)\longrightarrow
\prod_{j=0}^{n-1}(1-Rq^j).
\tag{6.9}
\]
Its roots are distinct and nonzero. Thus the splitting field in \(a\)
over \(\mathbb C(Y)\) is unramified at infinity. Lemma 1.1 proves
irreducibility after every polynomial substitution \(Y=G(X)\), both
for \(n<\ell\) and for the block \(n=\ell\), and in every degree
when \(q\) is not a root of unity.

At a root of order \(\ell\), recurrence (6.1) has periodic
coefficients, and its preceding-polynomial coefficient vanishes whenever
\(\ell\mid j\). Induction starting at each such break gives
\(P_{m\ell+r}=P_\ell^mP_r\). This proves (6.3), including every
multiplicity.

### The base zero and the boundary between polynomial and rational maps

At \(q=0\), recurrence (6.1) gives
\[
P_n(Y;a,0)=U_n(Y/2)-aU_{n-1}(Y/2),
\tag{6.10}
\]
where \(U_n\) is the ordinary Chebyshev polynomial of the second kind.
Consecutive \(U\)'s are coprime by their recurrence. Their compositions
with any polynomial \(G\) remain coprime. The expression is primitive
and linear in \(a\), so Gauss's lemma proves irreducibility. The same
argument, using homogeneous numerator polynomials, also allows every
rational \(G\) at this base.

At other fixed bases, arbitrary rational substitutions cannot replace
polynomial substitutions in the theorem. The exact example at \(q=2\) is
\[
\boxed{(2t)^2P_2\!\left(\frac{t^2+8}{2t};a,2\right)
=(2at-t^2-4)(4at-t^2-16).}
\tag{6.11}
\]
Thus the stronger universal rational-map assertion is false, even though
every polynomial substitution is covered by Theorem 6.1.

## 7. Al-Salam--Chihara and q-Meixner--Pollaczek: every complex base

Use the monic spectral normalization
\[
Q_0=1,\qquad Q_1=Y-a-b,
\]
\[
Q_{j+1}=(Y-(a+b)q^j)Q_j
 -(1-q^j)(1-abq^{j-1})Q_{j-1}\quad(j\ge1).
\tag{7.1}
\]
Thus \(Q_n(Y;a,b;q)\) is the standard Al-Salam--Chihara polynomial at
spectral argument \(Y/2\); its coefficients are polynomial in
\(q,a,b,Y\). The recurrence is Koekoek--Swarttouw (3.8.4).

Define the monic q-Meixner--Pollaczek continuation by
\[
\Pi_n(Y;a,z;q)=Q_n(Y;az,a/z;q),
\tag{7.2}
\]
where \(a,z\) are independent. Away from singular bases, putting
\(z=e^{i\phi}\) gives
\[
\Pi_n(Y;a,z;q)=(q;q)_n P_n(Y/2;a,\phi\mid q)
\tag{7.3}
\]
by Koekoek--Swarttouw (3.9.1). At roots of unity and at zero, (7.1)--(7.2)
specify the canonical monic coefficientwise continuation; no division by
a vanishing \((q;q)_n\) is used.

### Theorem 7.1: complete complex-base classifications

For every \(q\in\mathbb C\), every \(n\ge1\), and every nonconstant
\(G\in\mathbb C[X]\), the following gives the complete factorization
over \(\mathbb C(a,b)\) and \(\mathbb C(a,z)\), respectively.

1. If \(q=0\), or if \(q\ne0\) is not a root of unity, then both
   \(Q_n(G;a,b;q)\) and \(\Pi_n(G;a,z;q)\) are irreducible in every
   positive degree.
2. If \(q\) has order \(\ell\), write \(n=m\ell+r\),
   \(0\le r<\ell\). Then
   \[
   \boxed{Q_n(G;a,b;q)=
   \bigl(D_\ell(G)-a^\ell-b^\ell\bigr)^m Q_r(G;a,b;q),}
   \tag{7.4}
   \]
   \[
   \boxed{\Pi_n(G;a,z;q)=
   \bigl(D_\ell(G)-a^\ell(z^\ell+z^{-\ell})\bigr)^m
   \Pi_r(G;a,z;q).}
   \tag{7.5}
   \]
   Each displayed nonconstant factor is irreducible. The final factor is
   one when \(r=0\), and otherwise is distinct from the block by its
   smaller degree.

The exact irreducibility criterion at every nonzero base is again:
\(q\) is not a root of unity or \(n\le\operatorname{ord}(q)\).
The base zero is irreducible in every positive degree.

**Irreducibility in the stated range.** The specialization \(b=0\) in
(7.1) is the big q-Hermite recurrence. Thus \(Q_n(G;a,0;q)\) is
irreducible by Theorem 6.1 whenever \(q=0\), \(q\) is not a root of
unity, or \(n\le\operatorname{ord}(q)\). After division by
\(\operatorname{lc}(G)^n\), the polynomial is monic in \(X\). Any
monic factorization over \(\mathbb C(a,b)\) is integral at \(b=0\)
and reduces to a factorization with the same positive degrees. The
irreducible reduction excludes this. Hence \(Q_n(G;a,b;q)\) is
irreducible.

For (7.2), put \(u=az,v=a/z\) and \(K=\mathbb C(u,v)\). The field
extension
\[
K\subset\mathbb C(a,z)=K(\sqrt{uv})
\]
is quadratic and ramified at \(v=0\). The splitting field of
\(Q_n(G;u,v;q)\) over \(K\) is unramified there: its specialization
at \(v=0\) is the irreducible, hence separable, big q-Hermite
composition, and the leading coefficient in \(X\) is a nonzero
constant. The quadratic extension cannot be contained in that splitting
field. Their intersection is \(K\), so linear disjointness preserves
irreducibility. This proves the q-Meixner--Pollaczek assertion, including
the complete block degree at a root of unity.

**Exact root-of-unity blocks.** The finite convolution identity is
\[
Q_n(Y;a,b;q)=\sum_{k=0}^n{n\brack k}_q
 (-b)^kq^{\binom k2}P_{n-k}(Y;a,q).
\tag{7.6}
\]
One formal proof uses
\[
E_b(t)=\sum_{k\ge0}
\frac{(-b)^kq^{\binom k2}t^k}{(q;q)_k},
\qquad E_b(t)=(1-bt)E_b(qt).
\]
Multiplying the generating series of \(P_n/(q;q)_n\), whose functional
equation was proved above, by \(E_b\) gives
\[
(1-Yt+t^2)F(t)=(1-at)(1-bt)F(qt).
\]
Coefficient comparison is exactly (7.1), proving (7.6) first for
indeterminate \(q\), and then for every base by polynomial continuation.

At degree \(\ell\) and a primitive \(\ell\)th root, only the two
endpoint terms in (7.6) survive. Since
\((-b)^\ell q^{\ell(\ell-1)/2}=-b^\ell\), equation (6.8) gives
\[
Q_\ell(Y;a,b;q)=D_\ell(Y)-a^\ell-b^\ell.
\tag{7.7}
\]
The coefficients of (7.1) have period \(\ell\), and the preceding
coefficient vanishes whenever \(\ell\mid j\). Induction gives
\(Q_{m\ell+r}=Q_\ell^mQ_r\). Substituting \(a\mapsto az\),
\(b\mapsto a/z\) gives (7.5). All displayed irreducible factors were
proved irreducible in the preceding range argument, so these formulas
complete every base and every degree. \(\square\)

For orientation, \(D_1(G)=G\) and \(D_2(G)=G^2-2\). Thus \(q=1\)
gives powers of \(G-a-b\) or \(G-a(z+z^{-1})\), and \(q=-1\)
gives the blocks \(G^2-a^2-b^2-2\) or
\(G^2-a^2(z^2+z^{-2})-2\). These are instances of the same uniform
classification.

## 8. Verification and proof dependence

The proofs above are uniform. No theorem is inferred from finite
factorization data. The accompanying exact verifier checked 412 identities:
finite-series normalizations and transfers; root-of-unity blocks;
Al-Salam--Chihara and big q-Hermite finite identities; the exact first
correction constants (6.7) at sixty parameter/index pairs; and the rational
counterexample (6.11). All checks passed. They diagnose transcription;
the arguments prove every index.

Beyond elementary algebra, formal power series, and valuation theory,
the only external theorem needed in these proofs is Riemann--Hurwitz in
Lemma 1.2. All polynomial base-change arguments, the factor-trace argument,
and the irreducible block classifications are proved here. Standard sources
are used to identify the named normalizations.

For historical context, root-of-unity zero formulas for the larger
Askey--Wilson family were studied by Spiridonov--Zhedanov, *Zeros and
orthogonality of the Askey--Wilson polynomials for q a root of unity*,
Duke Mathematical Journal 89 (1997), 283--305, especially equations
(2.4)--(2.5): <https://arxiv.org/pdf/q-alg/9605034>. The Chebyshev block
identities above are compatible specializations of that formula and have
also been derived directly. No historical-priority claim is made for the
block identities or for the irreducibility deductions.


\clearpage

# Continuous q-Hahn, continuous dual q-Hahn and Askey--Wilson at every complex base

The complete fixed-base big q-Hermite theorem extends to the upper part of
the Askey--Wilson scheme by monic specialization. The same argument gives
all degrees and every polynomial substitution, including exact
root-of-unity factorizations. The shape parameters below remain independent
indeterminates throughout.

## 1. Canonical monic recurrence and regularity at zero

Put \(g=abcd\), and define
\[
A_j=\frac{(1-abq^j)(1-acq^j)(1-adq^j)(1-gq^{j-1})}
 {a(1-gq^{2j-1})(1-gq^{2j})},
\tag{1}
\]
\[
C_j=\frac{a(1-q^j)(1-bcq^{j-1})(1-bdq^{j-1})(1-cdq^{j-1})}
 {(1-gq^{2j-2})(1-gq^{2j-1})}.
\tag{2}
\]
At \(j=0\), first make the exact cancellation
\[
A_0=\frac{(1-ab)(1-ac)(1-ad)}{a(1-g)},\qquad C_0=0.
\tag{3}
\]
For \(j\ge1\), all powers of \(q\) in (1)--(2) are nonnegative.
Consequently these formulas are regular at \(q=0\), with coefficients
in \(\mathbb C(a,b,c,d)\): the possible denominators there are units
such as \(a\) and \(1-g\). They are also defined for every other
complex \(q\), since the independent parameter \(g\) makes every
factor \(1-gq^r\) a nonzero element of the shape field.

Write
\[
\beta_j=a+a^{-1}-A_j-C_j,\qquad u_j=A_{j-1}C_j\quad(j\ge1),
\]
and define monic polynomials by
\[
\mathcal W_0=1,\qquad \mathcal W_1=Y-\beta_0,
\]
\[
\mathcal W_{j+1}=(Y-\beta_j)\mathcal W_j-u_j\mathcal W_{j-1}.
\tag{4}
\]
This is the monic Askey--Wilson polynomial in the coordinate
\(Y=z+z^{-1}\), equivalently the standard spectral argument \(Y/2\).
Equations (1)--(4), including (3), specify its coefficientwise continuation
at every root of unity and at zero.

Set
\[
\mathcal H_n(Y;a,b,c;q)=\mathcal W_n(Y;a,b,c,0;q).
\tag{5}
\]
This is the monic continuous dual q-Hahn family. The familiar specializations
are
\[
\mathcal H_n(Y;a,b,0;q)=Q_n(Y;a,b;q),
\]
\[
\mathcal W_n(Y;a,0,0,0;q)=P_n(Y;a,q),
\tag{6}
\]
where \(Q_n\) and \(P_n\) are the monic Al-Salam--Chihara and big
q-Hermite polynomials of the fixed-base chapter. These identities follow
immediately from the recurrence and hold also at \(q=0\).

## 2. Complete classifications

For \(\ell\ge1\), put
\[
E_\ell(a,b,c,d)=
\frac{a^\ell+b^\ell+c^\ell+d^\ell
 -(abc)^\ell-(abd)^\ell-(acd)^\ell-(bcd)^\ell}
 {1-(abcd)^\ell},
\tag{7}
\]
and let \(D_\ell(Y)=2T_\ell(Y/2)\) be monic Chebyshev.

### Theorem

Fix any complex \(q\), and let \(G\in\mathbb C[X]\) be nonconstant,
with coefficients independent of the shape parameters.
Throughout the theorem \(n\ge1\); the index \(n=0\) gives the unit
polynomial \(1\).

If \(q=0\), or if \(q\ne0\) is not a root of unity, then, for every
\(n\ge1\),
\[
\boxed{\mathcal W_n(G;a,b,c,d;q)
\text{ is irreducible over }\mathbb C(a,b,c,d),}
\tag{8}
\]
\[
\boxed{\mathcal H_n(G;a,b,c;q)
\text{ is irreducible over }\mathbb C(a,b,c).}
\tag{9}
\]

If \(q\) has order \(\ell\), write \(n=m\ell+r\),
\(0\le r<\ell\). Then the complete irreducible factorizations are
\[
\boxed{\mathcal W_n(G;a,b,c,d;q)=
\bigl(D_\ell(G)-E_\ell(a,b,c,d)\bigr)^m
\mathcal W_r(G;a,b,c,d;q),}
\tag{10}
\]
\[
\boxed{\mathcal H_n(G;a,b,c;q)=
\bigl(D_\ell(G)-a^\ell-b^\ell-c^\ell+(abc)^\ell\bigr)^m
\mathcal H_r(G;a,b,c;q).}
\tag{11}
\]
Every displayed nonconstant factor is irreducible. The last factor is one
when \(r=0\); otherwise its smaller degree makes it distinct from the
block. Thus at every nonzero base the exact criterion is
\(n\le\operatorname{ord}(q)\) or \(q\) not a root of unity. Both
families are irreducible at every index at base zero under the canonical
monic continuation (1)--(4).

### Proof of irreducibility in the complete range

The big q-Hermite theorem proves irreducibility of \(P_n(G;a,q)\)
whenever \(q=0\), \(q\) is not a root of unity, or
\(n\le\operatorname{ord}(q)\). Specialization (6) preserves the
spectral degree and is regular in the shape parameters.

For precision, use the integrally closed local ring
\[
R=\mathbb C(a)[b,c,d]_{(b,c,d)}.
\]
All coefficients of \(\mathcal W_n(G)\) lie in \(R\), by (1)--(4),
and after division by \(\operatorname{lc}(G)^n\) the polynomial is
monic in \(X\). Any monic factorization over the fraction field
\(\mathbb C(a,b,c,d)\) has factor coefficients integral over \(R\),
and hence in \(R\). Reduction modulo \((b,c,d)\) would therefore give
a factorization of the irreducible monic normalization of \(P_n(G)\),
with both positive degrees preserved. This is impossible, proving (8) in
the stated complete range.

The same argument for the local ring \(\mathbb C(a)[b,c]_{(b,c)}\),
or the one-parameter specialization \(c=0\) to Al-Salam--Chihara,
proves (9). This proof includes the entire block degree \(n=\ell\),
not only the lower residual degrees.

### Proof of the root-of-unity block constants

For \(q\ne0\), the monic finite-series form is
\[
\mathcal W_n(z+z^{-1})=
\frac{a^{-n}(ab,ac,ad;q)_n}{(gq^{n-1};q)_n}
{}_4\phi_3\!\left(
\begin{matrix}q^{-n},gq^{n-1},az,a/z\\ab,ac,ad\end{matrix};q,q
\right).
\tag{12}
\]
As usual, replace \((q^{-n};q)_k/(q;q)_k\) by its canceled Gaussian
binomial expression before specializing a root of unity.

At \(n=\ell\), all intermediate Gaussian coefficients vanish. The
coefficient contributed by the last terminating parameter is \(-1\),
and \((u;q)_\ell=1-u^\ell\). Put
\(A=a^\ell,B=b^\ell,C=c^\ell,D=d^\ell\). Equation (12) reduces to
\[
\mathcal W_\ell(z+z^{-1})
=\frac1A\left[
\frac{(1-AB)(1-AC)(1-AD)}{1-ABCD}
 -(1-Az^\ell)(1-Az^{-\ell})
\right].
\tag{13}
\]
Expanding the two products gives exactly
\[
\mathcal W_\ell(Y)=D_\ell(Y)-E_\ell(a,b,c,d).
\tag{14}
\]
For \(\ell=1\), this is also the direct identity
\(\beta_0=E_1\); at \(q=1\), all \(u_j\) vanish, so the same
block-power conclusion holds. Thus the order-one boundary is proved
directly even though the cited root-of-unity source uses orders at least
two.

Setting \(d=0\) gives the block in (11). This also derives the constants
without an appeal to an unstated root-of-unity limiting convention.

Finally, at a root of order \(\ell\), equations (1)--(2) are periodic
in \(j\) with period \(\ell\), including the canceled initial values
(3). Moreover \(C_{m\ell}=0\), hence \(u_{m\ell}=0\). Starting at
such a break, (4) gives
\(\mathcal W_{m\ell+1}=\mathcal W_1\mathcal W_{m\ell}\); periodicity
then yields
\(\mathcal W_{m\ell+r}=\mathcal W_r\mathcal W_{m\ell}\) for
\(0\le r\le\ell\). Induction on \(m\) proves (10), and (5) proves
(11). All the displayed block and residual factors were already proved
irreducible by monic specialization. This completes every complex base and
every index. \(\square\)

## 3. Continuous q-Hahn: every angular multiplier and every base

Let \(z\ne0\) be the angular multiplier, written \(z=e^{i\phi}\)
in the standard trigonometric notation. Koekoek--Swarttouw §4.4 gives
the exact identity between continuous q-Hahn and Askey--Wilson with the
same standard polynomial argument and the parameter replacement
\[
(a,b,c,d)\longmapsto(az,bz,c/z,d/z).
\tag{15}
\]
Consequently, in the monic coordinate \(Y=2x\), define
\[
\mathcal C_n(Y;a,b,c,d,z;q)
=\mathcal W_n(Y;az,bz,c/z,d/z;q).
\tag{16}
\]
This is the monic continuous q-Hahn family, including the canonical
continuation at zero and roots of unity.

For every fixed \(z\in\mathbb C^\times\), every complex base \(q\),
every \(n\ge1\), and every nonconstant \(G\in\mathbb C[X]\), the
complete classification above transfers to \(\mathcal C_n(G)\) over
\(\mathbb C(a,b,c,d)\). It also holds with \(z\) indeterminate over
\(\mathbb C(a,b,c,d,z)\). In particular, the family is irreducible
at every index if \(q=0\) or if \(q\ne0\) is not a root of unity.
At a root of order \(\ell\), writing \(n=m\ell+r\), its complete
irreducible factorization is
\[
\boxed{
\mathcal C_n(G)=
\bigl(D_\ell(G)-E_\ell(az,bz,c/z,d/z)\bigr)^m
\mathcal C_r(G).
}
\tag{17}
\]
The residual factor is the unit when \(r=0\); every displayed
nonconstant factor is irreducible. Thus the exact irreducibility criterion
at a root of unity is \(1\le n\le\ell\).

Indeed, for fixed nonzero \(z\), (15) is an automorphism of the rational
shape field. If \(z\) is independent, adjoining \(z\) is a purely
transcendental field extension, which preserves irreducibility; (15)
then becomes an automorphism of that enlarged field as well. There is no
algebraic field extension or hidden specialization in this transfer.

## Sources and scope

The standard definitions and recurrences are Koekoek--Swarttouw, report
98-17, §§3.1, 3.3, 3.4 and the exact parameter identity in §4.4:
<https://tudelft.roelofkoekoek.nl/documents/as98.pdf>.

The monic recurrence (1)--(4) and the root-of-unity block (14) also appear
in Spiridonov--Zhedanov, *Zeros and orthogonality of the Askey--Wilson
polynomials for q a root of unity*, Duke Mathematical Journal 89 (1997),
283--305, equations (1.6)--(1.10) and (2.4)--(2.5):
<https://arxiv.org/pdf/q-alg/9605034>.

The block formula is classical. The irreducibility deductions here use the
proved fixed-base big q-Hermite theorem and the explicit monic-specialization
argument. These are function-field statements with the displayed shape
parameters free; they do not assert irreducibility after those shapes are
all specialized to numbers.

## Exact verification

The accompanying exact rational/Gaussian-rational verifier passed 63
checks: root-of-unity block constants and complete recurrence factorizations
at orders one, two, and four; periodicity at the initial index; the monic
big q-Hermite specialization at bases zero and two; and the separate Wall
negative-base counterexample. These checks confirm normalization and
continuation conventions. The proof establishes every order and index.


\clearpage

# Arbitrary rational substitutions in multiple Hermite polynomials

## Exact theorem and attribution

Let \(r\ge2\), let \(n_1,\ldots,n_r\) be positive integers, and put \(N=n_1+\cdots+n_r\). Let \(a_1,\ldots,a_r\) be algebraically independent over \(\mathbb C\). Define the monic multiple Hermite polynomial by

\[
 H_{\boldsymbol n}(T;\boldsymbol a)
 =\exp\!\left(-\frac14\frac{d^2}{dT^2}\right)
   \prod_{j=1}^r(T-a_j)^{n_j}.
\]

Let \(U,V\in\mathbb C[X]\) be coprime, with \(V\ne0\), and suppose \(G=U/V\) is nonconstant. Put \(d=\max(\deg U,\deg V)\ge1\).

**Theorem.** The polynomial

\[
 F_{\boldsymbol n,G}(X;\boldsymbol a)
 =V(X)^N H_{\boldsymbol n}\!\left(\frac{U(X)}{V(X)};\boldsymbol a\right)
\]

is irreducible in \(\mathbb C(a_1,\ldots,a_r)[X]\), with degree exactly \(Nd\). This holds for every positive multi-index and every nonconstant rational substitution, including every polynomial substitution and every power substitution \(G=X^m\).

If \(U,V\in\mathbb Q[X]\), the same polynomial is irreducible over \(\mathbb Q(a_1,\ldots,a_r)\), since it is already irreducible over the larger field \(\mathbb C(a_1,\ldots,a_r)\).

The absolute irreducibility of the uncomposed multiple Hermite polynomial is an existing theorem in Khai-Hoan Nguyen-Dang's Atlas, in the section [“Absolute irreducibility and complete arithmetic groups”](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/multiple.html#proof-multiple--absolute-irreducibility-and-complete-arithmetic-groups), prepared 6 December 2026. The rational-substitution theorem is a deduction from that base theorem by the translation lemma below. Section 3 records the base argument with attribution to the Atlas; the new deduction does not claim priority for that existing result.

## 1. Translation lemma for rational substitution

**Lemma.** Let \(K\) be a field of characteristic zero. Let \(f(T)\in K[T]\) be irreducible of degree \(N\ge1\), and let \(b\) be transcendental over \(K\). Suppose \(U,V\in K[X]\) are coprime and \(U/V\) is nonconstant. Then

\[
 F(X,b)=V(X)^Nf\!\left(\frac{U(X)}{V(X)}-b\right)
\]

is irreducible in \(K(b)[X]\), of degree \(N\max(\deg U,\deg V)\).

**Proof.** The polynomial \(f\) remains irreducible over the purely transcendental extension \(K(X)\). Substitution \(T=U/V-b\) is an invertible affine change in the variable \(b\). Therefore \(F\) is irreducible in \(K(X)[b]\), up to a nonzero scalar.

We next check primitivity in \(K[X][b]\). The leading coefficient in \(b\) is \((-1)^N\operatorname{lc}(f)V^N\). An irreducible polynomial \(q(X)\) dividing every coefficient of \(F\) would therefore divide \(V\). Reduction modulo \(q\), however, gives

\[
 F\equiv\operatorname{lc}(f)U^N\pmod q,
\]

which is nonzero because \(\gcd(U,V)=1\). Thus \(F\) is primitive, and Gauss's lemma proves irreducibility in \(K[X,b]\).

Put \(d=\max(\deg U,\deg V)\). If \(\deg U>\deg V\), the highest-degree term in \(X\) comes from \(\operatorname{lc}(f)U^N\). If \(\deg U\le\deg V\), put \(c=0\) when the inequality is strict, and \(c=\operatorname{lc}(U)/\operatorname{lc}(V)\) otherwise. The leading coefficient in \(X\) is

\[
 \operatorname{lc}(V)^N f(c-b),
\]

which is nonzero because \(b\) is transcendental. Therefore \(\deg_XF=Nd>0\). Localization from \(K[b]\) to \(K(b)\) cannot make \(F\) a unit, so irreducibility survives the localization. \(\square\)

The lemma also permits the coefficients of \(U,V\) to depend rationally on parameters in \(K\). The translation parameter \(b\) must remain independent of those coefficients.

## 2. Application to the natural Hermite centers

Make the invertible linear change of independent parameters

\[
 b=a_r,\qquad c_j=a_j-a_r\quad(1\le j<r),
 \qquad K=\mathbb C(c_1,\ldots,c_{r-1}).
\]

The differential operator \(\exp(-D_T^2/4)\), where \(D_T=d/dT\), commutes with translations. Consequently,

\[
 H_{\boldsymbol n}(T;\boldsymbol a)=f(T-b),
 \qquad
 f(T)=H_{\boldsymbol n}(T;c_1,\ldots,c_{r-1},0).
\]

The polynomial \(f\) is irreducible over \(K\). Indeed, a factorization in \(K[T]\) would survive the purely transcendental extension \(K(b)\); substituting \(T\mapsto T-b\) would then contradict the base irreducibility of \(H_{\boldsymbol n}\) over \(\mathbb C(a_1,\ldots,a_r)\).

Apply the translation lemma to \(f\) and the independent parameter \(b\). It proves the stated rational-substitution theorem, with degree \(Nd\).

The zero-center slice is justified by this invertible common-translation change of parameters. Its irreducibility is not inferred from a general claim that numerical specialization preserves irreducibility. Throughout the theorem, the centers are independent parameters in the coefficient field.

## 3. Base irreducibility argument from the Atlas

Write

\[
 \mathcal T=\exp(-D_X^2/4),\qquad
 h_s(X)=\mathcal T X^s,\qquad L=X-\tfrac12D_X.
\]

The ordinary monic Hermite polynomial \(h_s\) satisfies

\[
 h_s''-2Xh_s'+2s h_s=0.
\]

A common zero of \(h_s\) and \(h_s'\), followed by repeated differentiation of this equation, would make every derivative vanish there. The polynomial would be identically zero. Thus all its roots are simple.

For positive integers \(a,b\), set

\[
 P_{a,b}(X,u)=\mathcal T\bigl[X^a(X-u)^b\bigr].
\]

Differentiation and \(\mathcal T X\mathcal T^{-1}=L\) give

\[
 \begin{aligned}
 D_XP_{a,b}&=aP_{a-1,b}+bP_{a,b-1},\\
 \partial_uP_{a,b}&=-bP_{a,b-1},\\
 P_{a,b}&=LP_{a-1,b}=(L-u)P_{a,b-1},\\
 P_{a-1,b}-P_{a,b-1}&=-uP_{a-1,b-1}.
 \end{aligned}
\]

The affine curve \(P_{a,b}=0\) is nonsingular. At a singular point, these identities force

\[
 P_{a,b}=P_{a-1,b}=P_{a,b-1}=0.
\]

If \(u=0\), the singularity conditions give \(h_{a+b}=h'_{a+b}=0\), which is impossible. If \(u\ne0\), the difference identity gives \(P_{a-1,b-1}=0\), and the raising identities give

\[
 D_XP_{a-1,b}=D_XP_{a,b-1}=0.
\]

If \(a=1\) or \(b=1\), an ordinary Hermite polynomial and its derivative vanish together, again impossible. Otherwise the derivative identities imply \(P_{a-2,b}=P_{a,b-2}=0\). Applying the difference identities then gives \(P_{a-2,b-1}=P_{a-1,b-2}=0\). We have reproduced the same triple of vanishing conditions with \((a,b)\) replaced by \((a-1,b-1)\). Induction reaches the impossible boundary case.

Now put \(x=X,y=X-u\). The polynomial becomes

\[
 F_{a,b}(x,y)
 =\exp\!\left[-\tfrac14(\partial_x+\partial_y)^2\right]x^ay^b.
\]

It has bidegree \((a,b)\), coefficient \(h_b(y)\) at \(x^a\), coefficient \(h_a(x)\) at \(y^b\), and coefficient 1 at \(x^ay^b\). Its closure in \(\mathbb P^1\times\mathbb P^1\) misses \((\infty,\infty)\). At \(x=\infty\), using \(s=1/x\), its local equation is \(h_b(y)+O(s)=0\). The derivative with respect to \(y\) is nonzero at every such point because \(h_b\) has simple roots. The closure is therefore smooth there, and the same reasoning applies at \(y=\infty\). It is smooth everywhere.

Distinct components of bidegrees \((a_i,b_i)\) and \((a_j,b_j)\) have intersection number \(a_i b_j+a_j b_i\). Smoothness forces distinct components to be disjoint and excludes repeated components. If every pairwise intersection number were zero, the positivity of both total degrees would force there to be only one component: either one component has both degrees positive and intersects every other component, or components of the two different ruling types intersect each other. Thus the smooth curve is irreducible, proving absolute irreducibility of \(P_{a,b}\).

For an arbitrary positive multi-index with \(r\ge2\), partition the centers into two nonempty groups. Coalesce the first group to 0 and the second to \(u\). The specialization is \(P_{a,b}\), where \(a,b\) are the positive group sums. A factorization of the original monic polynomial over \(\mathbb C(a_1,\ldots,a_r)\) has monic factors in \(\mathbb C[a_1,\ldots,a_r][X]\), because this coefficient ring is integrally closed. Their positive degrees in \(X\) survive the specialization. This would factor the absolutely irreducible two-center polynomial, a contradiction. The base theorem follows.

## 4. Boundary cases and an example

Entries equal to 0 contribute no factor to the defining product and can be deleted before counting active centers. The theorem requires at least two active positive indices.

With one active center and index \(N\ge2\), the assertion over \(\mathbb C(a)\) fails, since ordinary Hermite polynomials split over \(\mathbb C\). If \(\rho_1,\ldots,\rho_N\) are the distinct roots of \(h_N\), the exact factorization is

\[
 V^N h_N(U/V-a)=\prod_{i=1}^N[U-(a+\rho_i)V].
\]

Each factor is irreducible in \(\mathbb C(a)[X]\), with degree \(d\), by the translation lemma for a linear polynomial. The one-center index 1 case is therefore irreducible; index 0 gives the constant unit 1.

For \(\boldsymbol n=(1,1)\), we have \(H_{(1,1)}(T;a,b)=(T-a)(T-b)-1/2\). Therefore \((U-aV)(U-bV)-V^2/2\) is irreducible over \(\mathbb C(a,b)\), of degree \(2d\), for every coprime \(U,V\) with \(U/V\) nonconstant.


\clearpage

# One moving diagonal potential: a complete factorization for every graph

## 1. The matrix-pencil theorem

Let A be any fixed complex \(N\times N\) matrix, \(N\ge1\), and choose an index v. Let t be
indeterminate and define
\[
p(Y)=\det(YI-A),\qquad
q(Y)=\det(YI-A_{\widehat v}),
\]
where the principal submatrix deletes row and column v; for N=1 take \(q=1\).
Expansion in the vth diagonal entry gives
\[
\det(YI-A-tE_{vv})=p(Y)-tq(Y).
\tag{1}
\]
Let
\[
g=\gcd(p,q)\quad\text{monic},\qquad
p_0=p/g,\quad q_0=q/g,
\]
\[
d=\deg g,\qquad M=N-d.
\tag{2}
\]
Then \(p_0\) is monic of degree M, \(q_0\) is monic of degree \(M-1\), and \(\gcd(p_0,q_0)=1\).

For a fixed nonconstant rational function \(G=U/V\in\mathbb C(X)\), with coprime U,V and
\(D=\max(\deg U,\deg V)\), define
\[
g_G(X)=V(X)^d g(U(X)/V(X)),
\]
\[
R_G(X,t)=V(X)^M
 \bigl(p_0(U(X)/V(X))-tq_0(U(X)/V(X))\bigr).
\tag{3}
\]

### Theorem 1

For every A,v,G as above,
\[
\boxed{V^N\det(GI-A-tE_{vv})=g_G(X)R_G(X,t).}
\tag{4}
\]
The moving factor \(R_G\) is irreducible over \(\mathbb C(t)\), and has degree exactly \(MD\)
in X. It is coprime to \(g_G\). Factoring the fixed polynomial \(g_G\) over C
therefore gives the complete irreducible factorization over \(\mathbb C(t)\), including
all multiplicities.

In particular this classifies every graph and every chosen vertex, with all
edge weights fixed and only one diagonal potential left free. It applies
equally to connected and disconnected graphs. There is no cyclic-vertex
hypothesis: a noncyclic vertex contributes the explicitly described fixed
factor \(g_G\).

**Proof.** Equation (4) is the gcd decomposition of (1). To prove
irreducibility, write
\[
P_G=V^Mp_0(U/V),\qquad Q_G=V^Mq_0(U/V).
\]
Their gcd in \(\mathbb C[X]\) is one. At a zero of V, \(P_G=U^M\ne0\). At a point where
\(V\ne0\), a common zero would give a common root of \(p_0,q_0\). Thus
\(P_G-tQ_G\) is primitive as a polynomial in t over \(\mathbb C[X]\), and it is a
nonconstant linear polynomial in t over \(\mathbb C(X)\). Gauss's lemma proves its
irreducibility in \(\mathbb C[X,t]\) and then over \(\mathbb C(t)\) in X.

The degree is \(MD\). If \(\deg U>\deg V\), the \(p_0\) term alone has that degree. If
\(\deg U\le\deg V=D\), its leading coefficient is a nonzero scalar times
\(p_0(c)-tq_0(c)\), where \(c=G(\infty)\in\mathbb C\).
This is nonzero because \(p_0\) and \(q_0\) cannot both vanish at c.

Finally, a fixed root \(x_0\) of \(g_G\) has \(V(x_0)\ne0\) and \(G(x_0)=\rho\) for a root \(\rho\) of
g. The value of \(R_G\) there is a nonzero scalar times
\(p_0(\rho)-tq_0(\rho)\), again a nonzero polynomial in t. Thus
the factors in (4) are coprime. \(\square\)

## 2. Every fixed factor and every degree loss under a rational map

Write
\[
g(Y)=\prod_{\rho}(Y-\rho)^{m_\rho}.
\]
Then
\[
\boxed{g_G(X)=\prod_{\rho}(U(X)-\rho V(X))^{m_\rho}.}
\tag{5}
\]
For each finite x with \(G(x)=\rho\), its multiplicity in this fixed factor is
\[
m_\rho\operatorname{ord}_{X=x}(G(X)-\rho).
\tag{6}
\]
There is no factor contributed by a finite pole of G.

The degree of the full cleared polynomial in (4) is
\[
MD+\deg g_G,
\tag{7}
\]
which can be smaller than \(ND\). More explicitly, if \(G(\infty)=\infty\), or if \(G(\infty)\) is
not a root of g, then \(\deg g_G=dD\). If \(G(\infty)=c\) is a root of g with
multiplicity \(m_c\), put
\[
e_\infty(G)=\operatorname{ord}_{z=0}\bigl(G(1/z)-c\bigr)>0.
\]
Then
\[
\deg g_G=dD-m_c e_\infty(G).
\tag{8}
\]
This is simply the degree of the factors \(U-\rho V\) in (5): all have degree D
except possibly the one at \(\rho=c\).

The full cleared composition is irreducible if and only if \(g_G\) is constant.
If \(g\ne1\), this occurs exactly when
\[
g(Y)=(Y-c)^d\quad\text{and}\quad U-cV\in\mathbb C^\times.
\tag{9}
\]
Indeed, every factor \(U-\rho V\) in (5) must be constant; two distinct \(\rho\) would
force V and then U to be constant, contradicting the assumption on G.
Conversely, (9) makes \(g_G\) constant. For polynomial G, a nonconstant g
always gives nonconstant g(G), so the criterion reduces to \(\gcd(p,q)=1\).

## 3. A spectral form for real symmetric graph matrices

Suppose A is real symmetric. For every eigenvalue \(\lambda\), let \(m_\lambda\) be its
multiplicity and let
\[
w_\lambda=\|\operatorname{proj}_{E_\lambda}e_v\|^2.
\]
The resolvent identity gives
\[
\frac{q(Y)}{p(Y)}
=e_v^{\mathsf T}(YI-A)^{-1}e_v
=\sum_\lambda\frac{w_\lambda}{Y-\lambda}.
\tag{10}
\]
Consequently
\[
\boxed{g(Y)=
\prod_{w_\lambda>0}(Y-\lambda)^{m_\lambda-1}
\prod_{w_\lambda=0}(Y-\lambda)^{m_\lambda}.}
\tag{11}
\]
The degree M of the moving residual is the number of distinct eigenvalues
visible from v, namely those with \(w_\lambda>0\).

For polynomial G, the whole composition is irreducible precisely when A
has simple spectrum and \(e_v\) has nonzero projection to every eigenspace.
Equivalently,
\[
\det[e_v,Ae_v,\ldots,A^{N-1}e_v]\ne0.
\tag{12}
\]
This is the usual cyclic-vector condition. Formula (11) follows directly
from the pole orders in (10): a positive \(w_\lambda\) produces a simple pole, so
the gcd removes one copy less than p; a zero \(w_\lambda\) produces no pole, so the
entire multiplicity remains in the gcd. Equation (12) follows by expressing
the columns in an orthonormal eigenbasis and using the Vandermonde
determinant, or by counting the distinct visible eigenvalues.

## 4. Example: all stars, every substitution

For the star with \(m\ge1\) leaves, put the variable diagonal potential at its
center. Then
\[
p(Y)=Y^{m-1}(Y^2-m),\qquad q(Y)=Y^m,
\]
so the complete polynomial-substitution factorization is
\[
\boxed{\det(GI-A-tE_{vv})
=G^{m-1}(G^2-tG-m).}
\tag{13}
\]
The second factor is irreducible over \(\mathbb C(t)\) for every nonconstant polynomial
G; the first has its fixed constant-field factorization.

The rational map G=1/X illustrates the degree loss that must not be omitted:
\[
\boxed{X^{m+1}\det(X^{-1}I-A-tE_{vv})=1-tX-mX^2.}
\tag{14}
\]
This is irreducible over \(\mathbb C(t)\), even when \(m>1\) and the original degree-\((m+1)\)
characteristic polynomial has the forced factor \(Y^{m-1}\).

## Provenance

The proof is the elementary linear-parameter irreducibility argument,
combined with expansion in a single diagonal entry and exact rational-map
homogenization. Its value here is the complete statement for every graph
and every vertex, including fixed spectral factors and all degree losses.
It is additional to the earlier all-independent-diagonal theorem; no
historical-priority claim is intended.


\clearpage

# Verification, provenance, and reproducibility

## 1. What this round adds

The comparison is with the earlier complete-family reports described in
the supplied attachment, especially the 103-page report. Those reports
already contained many generic-parameter theorems. Their existence is not
counted as a new result here. The additional scopes proved in this report
are the following.

* The all-degree numerical Laguerre classification is extended from the
  earlier band through 50, and beyond the October 2026 preprint's band
  through 1000, to every integral parameter from 0 through 1806. The
  negative band down to \(-1806\) is completely classified as well.
* Necklace results now include all indices at every coprime integer level
  under the supported-exponent condition, all power substitutions at the
  stated nonunit coprime levels, and the large-level theorem with its exact
  exceptions. The prime-power index classification and ternary exponent
  extension are proved uniformly.
* The symmetric-pencil criterion and the positive nonsymmetric-pencil
  criterion are if-and-only-if theorems. Their arithmetic application
  fixes continuous dual Hahn or Wilson shape pairs on each of 57
  rational sum lines, with difference of absolute value at most one.
  Every line supplies infinitely many fixed pairs, and no degree is
  omitted.
* The Newton-parameter arguments fix more shapes than the preceding
  generic theorems. Every singular shape in the stated Hahn, q-Hahn,
  little q-Jacobi, Jacobi, and continuous Hahn families is explicitly
  factored.
* Several q-families now have a complete numerical-base classification,
  including roots of unity under the specified polynomial continuation.
  The big q-Hermite Laurent argument applies to every complex base that
  is not a root of unity, with the zero base handled separately.
* Translation upgrades multiple Hermite and connected graph families to
  every rational substitution. The one-moving-potential graph theorem
  classifies the fixed and moving factors for every matrix and vertex.

These statements concern their displayed coefficient fields. A theorem
over \(\mathbb C(b)\) is a complete theorem with \(b\) independent;
it is not an assertion about every number substituted for \(b\).
Likewise, the finite numerical Laguerre band is not a proof for all
unbounded integral parameters. The original Fubini/Eulerian problem is
not claimed to be solved by these results.

## 2. Which calculations are proof certificates

The positive Laguerre proof first reduces every possible factor in every
degree to explicitly bounded arithmetic sets. Its principal verifier
then regenerates these sets, rather than assuming that a supplied list is
exhaustive. It uses only exact integer arithmetic and the Python standard
library. It verifies primality of the prime witnesses, recomputes every
Newton-polygon exclusion, and checks the final integer-root candidates by
exact modular evaluation.

| Positive-parameter certificate | Checked count |
|---|---:|
| 41-smooth integers below the published complete bound | 2,026,471 |
| Consecutive 41-smooth pairs | 869 |
| Candidate triples with factor degree 2 through 6 | 2,007,108 |
| Triples excluded by an exact prime witness | 1,986,005 |
| Triples excluded by a Newton polygon | 21,103 |
| Initial possible linear-factor index pairs | 123,203 |
| Final integer-root candidates evaluated nonzero | 311 |
| Shifted prime-product blocks | 295,970 |

The independent positive-parameter replay uses Legendre factorial
valuations, rational slopes, and a separately constructed sieve. It
checks all 21,103 local certificates and all 295,970 blocks. The smallest
prime margin in the latter calculation is 86. The principal verifier
also checks the large-prime witnesses and all linear-root reductions.

For negative parameters, the identity in that chapter leaves only the
finite triangle \(n\ge2\), \(r\ge0\), \(n+r\le1805\).
The generator and independent replay use different orientations of the
Newton polygon and different algorithms for the permitted factor-degree
sums. Every pair and every supplied prime are checked.

| Negative-parameter certificate | Checked count |
|---|---:|
| Complete triangle | 1,628,110 |
| Prime witnesses replayed | 6,184,009 |
| Cases settled by Newton polygons alone | 1,627,861 |
| Cases finished by positivity or the cubic argument | 244 |
| Explicit final cases | 5 |

The five final cases are settled by four exact consecutive-integer root
brackets, using the proved uniqueness of the real root, and one complete
irreducibility certificate modulo 23. All these verifiers use only
standard-library integer arithmetic. No floating-point root estimates,
probabilistic primality tests, or general-purpose factorization answers
are proof inputs.

The q-family, fixed-shape, balanced-shape, and necklace computations are
different: they are optional exact diagnostics for the formulas and
exceptional factors. The infinite theorems are proved algebraically in
the text and do not depend on finite factorization experiments. The
diagnostic scripts state their SymPy or python-flint dependency.

## 3. Replaying the certificates

The archive preserves the relative directory structure
`classical/extension_1806`, `combinatorial`, `algebraic`, and `root`.
After extraction, run the following commands from its top directory.

```bash
python classical/extension_1806/verify_laguerre_classification.py
python classical/extension_1806/audit_laguerre_independently.py
g++ -std=c++17 -O2 \
  combinatorial/replay_negative_laguerre.cpp -o replay_negative
./replay_negative root/negative_laguerre_1806.tsv 1806
python combinatorial/negative_laguerre_five.py
python classical/verify_balanced_cdh_exception.py
```

Python 3.10 or later and a C++17 compiler suffice. Do not pass Python's
`-O` option: some independent verifiers deliberately use assertions and
reject optimized execution. The positive verifier writes a report with
`"status": "PASS"` only after all its checks succeed. The independent
negative replay asserts the complete counts and the precise five-case
residual list. The five-case verifier then certifies each residual.

The source archive contains the proof chapters, the assembled Markdown
and LaTeX, the final certificate data, the verification programs, and the
recorded verification outputs. Optional witness-generation programs are
identified separately; their factorization dependency is not needed to
verify the supplied certificates. A SHA-256 manifest records the exact
files. Earlier intermediate bounds are not needed and are omitted.

The assembled PDF can be regenerated from the included LaTeX with a
Unicode-capable TeX engine. The build script also regenerates the LaTeX
from the chapter Markdown using Pandoc. The mathematical content of the
Markdown, LaTeX, and PDF is the same.

## 4. Primary sources and the role of each input

The proof chapters cite definitions and exact theorem numbers near their
use. The following consolidated list makes the logical dependencies
explicit.

1. **Shanta Laishram and T. N. Shorey, _Extensions of Schur's
   irreducibility results_, 2011.** Theorem 1 supplies the numerical
   Laguerre classification through parameter 50. Theorem 2 excludes
   factor degrees \(k\ge2\) when \(a\le5k\).
   <https://arxiv.org/pdf/1306.0754>.
2. **Shanta Laishram and T. N. Shorey, _Greatest prime divisor of a
   product of consecutive integers_, Acta Arithmetica 120 (2005).**
   Theorem 1(a) gives the explicit \(2k\) prime bound used in the
   unbounded-degree reduction.
   <https://www.impan.pl/shop/en/publication/transaction/download/product/82021>.
3. **D. H. Lehmer, _On a problem of Størmer_, Illinois Journal of
   Mathematics 8 (1964), 57--79.** Table A gives the exhaustive bound
   and count for consecutive 41-smooth integers. This is the external
   completeness input for the smooth-number enumeration; the verifier
   regenerates all pairs below that bound.
   <https://doi.org/10.1215/ijm/1256067456>.
4. **P. Erdős and J. L. Selfridge, _The product of consecutive integers
   is never a power_, Illinois Journal of Mathematics 19 (1975),
   292--301.** Theorem 1 gives the primitive valuation vector of the
   constant terms used by the norm-degree argument.
   <https://www.renyi.hu/~p_erdos/1975-46.pdf>.
5. **Das, Dutta, Laishram and Nair, arXiv:2610.10614v1, 7 October
   2026.** Theorem 1.1 states the preceding all-degree Laguerre range
   through parameter 1000. It is used for comparison, not as an unchecked
   proof dependency. The present local reductions and certificate
   verifications are given independently.
   <https://arxiv.org/abs/2610.10614>.
6. **M. Mazur and B. V. Petrenko, _Generalizations of Arnold's version
   of Euler's theorem for matrices_, Japanese Journal of Mathematics
   5 (2010), 183--189.** The trace congruence for necklace polynomials is
   classical. The chapter reproduces its integer-matrix proof before
   using it to exclude powers in a root field.
   <https://people.math.binghamton.edu/mazur/papers/pub5.pdf>.
7. **E. S. Selmer, _On the irreducibility of certain trinomials_,
   Mathematica Scandinavica 4 (1956), 287--302.** This is the classical
   trinomial background for the prime-power necklace discussion.
   Equation (10.3), p. 300, already implies the odd-flat square
   obstruction used here; its elementary coefficient proof is reproduced.
   The even-index companion and the trace/norm combination are also
   proved explicitly.
   <https://doi.org/10.7146/math.scand.a-10478>.
8. **A. Schinzel, _Solved and unsolved problems on polynomials_,
   Banach Center Publications 34 (1995), 149--159.** The opening theorem
   states the characteristic-zero binomial criterion, including the
   exceptional fourth-power condition. The necklace proof uses this
   precise signed criterion.
   <https://bibliotekanauki.pl/articles/1359644.pdf>.
9. **Elizabeth Rowlinson, _New proofs for two theorems of Capelli_, Canadian
   Mathematical Bulletin 7 (1964), 431--433.** The composition criterion transfers
   binomial irreducibility in a root field to polynomial composition.
   <https://doi.org/10.4153/CMB-1964-042-9>.
10. **Shanta Laishram, _On the Galois groups of generalized Laguerre
    Polynomials_, Hardy--Ramanujan Journal 37 (2014), 8--12.** Theorem
    1.1 and its proof supply the fractional-parameter primitivity input.
    The omitted small alternating-group case is corrected by a direct
    discriminant and Eisenstein calculation in this report.
    <https://hrj.episciences.org/1317/pdf>.
11. **Shanta Laishram, Saranya G. Nair and T. N. Shorey,
    _Irreducibility of extensions of Laguerre polynomials_,
    arXiv:1901.01072.** Theorem 2 gives \(S_n\) for all the
    half-integral parameters used here, with one explicitly stated
    exception. The associated exceptional continuous dual Hahn cubic
    is resolved directly in this report.
    <https://arxiv.org/pdf/1901.01072>.
12. **P. Banerjee, M. Filaseta, C. Finch and J. Leidy, _On
    classifying Laguerre polynomials which have Galois group the
    alternating group_, Journal de Théorie des Nombres de Bordeaux 25
    (2013), 1--30.** The introduction records the exact classical Schur
    assertions at parameters 0 and 1 used by the balanced-shape proof.
    <https://www.numdam.org/article/JTNB_2013__25_1_1_0.pdf>.
13. **R. Koekoek and R. F. Swarttouw, _The Askey-scheme of
    hypergeometric orthogonal polynomials and its q-analogue_, report
    98-17.** The cited finite sums, recurrences, limits, and changes of
    normalization define the named families. Irreducibility and
    composition arguments are supplied in this report.
    <https://tudelft.roelofkoekoek.nl/documents/as98.pdf>.
14. **NIST Digital Library of Mathematical Functions**, §§17.6,
    18.5, 18.20, and 18.27. These supply standard finite-sum and
    terminating hypergeometric identities used to check the explicit
    normalizations and singular-parameter shifts.
    <https://dlmf.nist.gov/17.6>, <https://dlmf.nist.gov/18.5>,
    <https://dlmf.nist.gov/18.20>, <https://dlmf.nist.gov/18.27>.
15. **Polynomial Arithmetic Atlas, multiple-polynomial proof note.**
    The base multiple-Hermite irreducibility argument is reproduced with
    attribution. The rational-substitution extension is proved here by
    the independent common-translation lemma.
    <https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/multiple.html#proof-multiple--absolute-irreducibility-and-complete-arithmetic-groups>.
16. **T. S. Motzkin and O. Taussky, _Pairs of matrices with property
    L_, Transactions of the American Mathematical Society 73 (1952),
    108--114.** The Hermitian property-L commutativity theorem is the
    classical antecedent of the elementary real-symmetric trace argument
    reproduced in the pencil chapter. See also the exact statement in
    Kopáček, _On pairs of matrices with property L_, Theorem 1.
    <https://doi.org/10.1090/S0002-9947-1952-0049855-8>;
    <https://www.dml.cz/bitstream/handle/10338.dmlcz/105126/CommentatMathUnivCarol_008-1967-3_8.pdf>.
17. **V. Spiridonov and A. Zhedanov, _Zeros and orthogonality of the
    Askey--Wilson polynomials for q a root of unity_, Duke Mathematical
    Journal 89 (1997), 283--305.** Equations (1.6)--(1.10) fix the
    monic recurrence and normalization; (2.4)--(2.5) give the classical
    Chebyshev block constant. That constant is also derived directly
    from the finite sum in the Askey--Wilson chapter. Irreducibility of
    every block and residual follows from the proved fixed-base
    big q-Hermite theorem and monic specialization.
    <https://arxiv.org/pdf/q-alg/9605034>.
18. **I. Schur, _Arithmetische Eigenschaften der Potenzsummen einer
    algebraischen Gleichung_, Compositio Mathematica 4 (1937),
    432--444.** Theorems I--II, p. 433, give the relevant power-sum
    congruences; Section 2, pp. 435--437, supplies the formal
    Euler-product proof. Schur explicitly credits W. Jänichen's 1921
    antecedent. The necklace chapter includes the same classical proof
    in integer-matrix notation.
    <https://www.numdam.org/item/CM_1937__4__432_0.pdf>.
19. **P. Banerjee and A. Kundu, _On an irreducibility question
    concerning palindromic non-cyclotomic 0,1-polynomials_, INTEGERS
    24 (2024), A71.** Theorem 3, p. 5, and its proof give the
    even-degree mod-4 obstruction behind the even necklace companion
    lemma. The application to the specific odd polynomial and its
    quadratic companion is proved in full in this report.
    <https://math.colgate.edu/~integers/y71/y71.pdf>.

No general historical-priority claim is made for these deductions. The
precise contribution is the proved collection of complete scopes above,
together with all exceptional factorizations and reproducible arithmetic
certificates.
