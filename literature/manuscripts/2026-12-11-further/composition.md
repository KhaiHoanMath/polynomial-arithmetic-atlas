---
title: "Further complete irreducibility families"
subtitle: "Arithmetic specializations, universal compositions, Stern sequences, and Hermite Wronskians"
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

# Results and exact scope

This report establishes complete theorems for the parameter ranges stated below. Each infinite assertion has a uniform proof; the few finite checks used in the Hermite Wronskian chapter are supplied as exact, independently replayable certificates. Every exceptional factorization within a stated family is included.

The starting point is the current [Polynomial Arithmetic Atlas catalogue](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html), compared with the results supplied in the attachment and the earlier proof dossier. The additions have two forms: complete arithmetic classifications beyond the Atlas's generic statements, and composition theorems that strengthen existing generic irreducibility. The ordinary generic seeds in the twenty-three-family composition index were already marked proved; the added scope is arbitrary fixed rational composition. Established arithmetic predecessors are credited in the Salem--Boyd chapter. The diagonal Wronskian and Stern assertions settle specified infinite families inside broader entries; they do not resolve arbitrary partitions or arbitrary Stern indices.

Throughout, a nonconstant polynomial is **strongly irreducible** over a field if it remains irreducible after every substitution \(X\mapsto X^u\), \(u\ge1\). Nonzero scalar factors are immaterial. A residual is always defined by an explicit factor removal, not by an unspecified choice of factor.

## A. All integer linear-seed Salem--Boyd polynomials

For every \(N\ge2\), every \(t\in\mathbb Z\), and both signs,
\[
F_{N,t}^{\pm}(X)=X^{N-1}(X-t)\pm(1-tX)
\]
has a complete factorization in the first arithmetic chapter. For \(t=0,\pm1\), all factors are explicitly cyclotomic. For \(|t|\ge2\), there is an explicit list of cyclotomic factors and low-degree degeneracies; after they are removed, exactly one irreducible noncyclotomic factor remains whenever the residual has positive degree.

This proves every integer specialization of the named linear-seed family. The proof combines a root-of-unity trace bound, a Rouché root count, and Kronecker's theorem, with every exceptional multiplicity checked symbolically.

## B. All integer adjacent Chebyshev combinations

Put
\[
\begin{aligned}
D_n(Y)&=2T_n(Y/2),& E_n(Y)&=U_n(Y/2),\\
V_n^\circ(Y)&=V_n(Y/2),& W_n^\circ(Y)&=W_n(Y/2).
\end{aligned}
\]
The report gives the complete irreducible factorization of
\[
P_n(Y)-aP_{n-1}(Y),\qquad
P=D,E,V^\circ,W^\circ,\quad n\ge1,\quad a\in\mathbb Z.
\]
In particular **all four are irreducible for every \(n\ge1\) and every integer \(|a|\ge3\)**. For \(|a|=2\), the only additional factors are the explicitly listed linear factors. The three parameters \(a=0,\pm1\) have complete real-cyclotomic factorizations and exact irreducibility criteria. The nonconstant even-degree first-kind residuals also remain irreducible after every power substitution.

## C. Charlier polynomials after every polynomial substitution

For the monic Charlier polynomial
\[
\mathcal C_n(Y;A)=\sum_{k=0}^n\binom nk(-A)^{n-k}Y^{\underline k},
\]
let \(A\) be transcendental and \(G\in\mathbb C[X]\) any fixed nonconstant polynomial. Then
\[
\boxed{\mathcal C_n(G(X);A)\text{ is irreducible over }\mathbb C(A)
\quad(n=1\text{ or }n\ge3).}
\]
For \(n=2\), it is irreducible exactly when \(G\) is not a square. If \(G=H^2\), the complete factorization is
\[
(A-H^2-H)(A-H^2+H),
\]
and both factors are irreducible. Over \(\mathbb Q(A)\), for \(G\in\mathbb Q[X]\), use the exact square criterion in \(\mathbb Q[X]\).

The proof establishes a general polynomial base-change principle: symmetric monodromy together with sufficiently small ramification at infinity prevents a polynomial substitution from destroying irreducibility. For Charlier in the relevant variable orientation, the monodromy is \(S_n\) and the ramification index is two.

The same principle gives a complete classification for the generic Laguerre family:
\[
\boxed{L_n^{(\alpha)}(G(X))\text{ is irreducible over }\mathbb C(\alpha)
\quad(n=1\text{ or }n\ge3).}
\]
At \(n=2\), the precise obstruction is that \(4G+1\) is a square. If \(4G+1=H^2\), the complete factorization is
\[
L_2^{(\alpha)}(G)=\tfrac18(2\alpha-2G+3-H)(2\alpha-2G+3+H),
\]
with both factors irreducible. The proof includes the required signed Hermite group argument and its exact small-degree certificates. In particular \(L_n^{(\alpha)}(X^u)\) is irreducible for every \(n,u\ge1\).

## D. Arbitrary rational compositions of generic orthogonal families

Let \(F_n(Y)\) be a generic member of any family in the authoritative twenty-three-family index. If \(G=U/V\in\mathbb C(X)\) is fixed, nonconstant, and in lowest terms, then
\[
\boxed{V(X)^nF_n(G(X))\text{ is irreducible of degree }
n\max(\deg U,\deg V).}
\]
The family parameters are algebraically independent; the coefficients of \(G\) are independent of them. The polynomial coordinate is the standard coordinate stated for each family, including the spectral coordinate for Wilson, Racah, and the dual Hahn families.

The denominator-reversal theorem covers Meixner, Krawtchouk, Hahn, continuous Hahn, dual Hahn, continuous dual Hahn, Wilson, Racah, q-Meixner, quantum q-Krawtchouk, q-Hahn, big q-Jacobi, affine q-Krawtchouk, big q-Laguerre, dual q-Hahn, continuous dual q-Hahn, Askey--Wilson, q-Racah, and continuous q-Hahn. Its eleven basic hypergeometric cases also hold at **every fixed nonzero complex q which is not a root of unity**, with the other indicated parameters generic.

The moving-branch argument adds generic Jacobi polynomials. It proves that the parameter-oriented splitting cover has no constant branch value, while every fixed rational map has only constant branch values. Riemann--Hurwitz then makes their intersection trivial.

The degeneration theorem adds continuous big q-Hermite, Al-Salam--Chihara, and q-Meixner--Pollaczek when q is transcendental. There are exactly **twenty-three distinct named families: nine classical, eleven allowing fixed non-root-of-unity q, and three requiring transcendental q in the proof given here**. The general index uses independent cutoff parameters. The separate theorem in the next section strengthens Hahn and q-Hahn to every fixed integer cutoff.

## E. Fixed shapes and every finite cutoff

There is also a numerical-parameter theorem. For every fixed complex \(a\) with \((a)_n\ne0\), and every fixed nonconstant polynomial \(G\),
\[
\sum_{k=0}^n\binom nk G(X)^{\underline k}(a+k)_{n-k}p^{n-k}
\]
is irreducible over \(\mathbb C(p)\). This includes every nonsingular fixed Meixner shape and, with \(a=-N\), every fixed integer Krawtchouk cutoff \(N\ge1\), in every degree \(1\le n\le N\). The probability parameter p remains transcendental. All singular shapes \(a=-j\), \(0\le j<n\), have an exact factorization, including the complete falling-factorial part and one irreducible residual.

For Hahn and q-Hahn, every fixed integer cutoff \(N\ge1\), every degree \(1\le n\le N\), and every fixed nonconstant rational \(G=U/V\) satisfy
\[
\boxed{V^nQ_n(G;\alpha,\beta,N)\quad\text{and}\quad
V^nQ_n(G;\alpha,\beta,N;q)
\text{ are irreducible over }\mathbb C(\alpha,\beta).}
\]
Here \(\alpha,\beta\) are algebraically independent; in the second formula q may be any fixed nonzero complex number that is not a root of unity. The polynomial coordinate for q-Hahn is the spectral coordinate \(Y=q^{-x}\), into which G is substituted.

These results follow from a uniform theorem for three lists of distinct nodes. With fixed nodes \(a_j,b_j,c_j\), fixed coefficients \(\lambda_k\) satisfying \(\lambda_0\lambda_n\ne0\), and independent parameters T,Z, set
\[
F(T,Z,Y)=\sum_{k=0}^n\lambda_k
\prod_{j<k}(Z-b_j)\prod_{j<k}(Y-c_j)
\prod_{j=k}^{n-1}(T-a_j).
\]
For every fixed nonconstant rational G, its cleared composition \(V^nF(T,Z,G)\) is irreducible of degree \(n\deg G\). The proof establishes geometric irreducibility by an Eisenstein specialization and proves that every constant spectral fiber, including infinity, is unramified. It supplies a complete algebraic proof of both fixed-cutoff families, without finite-degree exceptions.

## F. A three-integer q-Hermite theorem and two further q-families

Let \(r,b\in\mathbb Z\), \(s\ge1\), and let q be transcendental. Define
\[
p_0=1,\quad p_1=X,\quad
p_{j+1}=Xp_j-q^{rj+b}(1-q^{sj})p_{j-1}.
\]
For all \(m,u\ge1\) and \(\delta\in\{0,1\}\),
\[
\boxed{\frac{p_{2m+\delta}(X^u)}{X^{u\delta}}
\text{ is irreducible over }\mathbb C(q).}
\]
This includes continuous q-Hermite and both discrete q-Hermite families. The two discrete named cases also have direct Eisenstein proofs over algebraically closed constants.

For Rogers--Szegő and Stieltjes--Wigert, the residuals after their forced odd-degree linear factors remain irreducible after **every** power substitution. All factors introduced by substituting into those forced linear factors are explicitly determined.

## G. Complete ordinary Stern and sparse Stern families

For the ordinary recurrence \(S_{2j}=XS_j\), \(S_{2j+1}=S_j+S_{j+1}\), the report gives complete factorizations on six unbounded offset families:
\[
S_{2^k-5},\ S_{2^k-7},\ S_{2^k-11},\ S_{2^k-13},\
S_{2^k-45},\ S_{2^k-51}.
\]
All positive-index boundaries in the stated ranges are included, and multiplying an index by any power of two has its exact monomial effect. The residuals for offsets 11, 13, 45, and 51 are strongly irreducible. In particular
\[
\boxed{S_{2^k-45}(X^u),\ S_{2^k-51}(X^u)
\text{ are irreducible for every }k\ge6,\ u\ge1.}
\]
The proofs arise from complete parameter families with prime leading coefficient and all roots strictly inside the unit disk.

For the distinct Dilcher--Stolarsky \((0,1)\) recurrence, every index whose polynomial has **at most five nonzero terms**, and every power substitution, is classified. The complete list is \(n=2^h b\), with \(b\in\{1,3,5,7,9,11,13,15,17,31\}\). The seeds 7, 9, 11, 13, 15, and 31 are strongly irreducible; seed 17 has its complete cyclotomic factor and one strongly irreducible quartic residual; the remaining seeds have complete cyclotomic factorizations or are the unit. A self-contained positive few-term factorization lemma is included.

## H. Sixteen complete diagonal Hermite Wronskian families

Let
\[
W_n(X)=\operatorname{Wr}(\operatorname{He}_n,\operatorname{He}_{n+1})(X),
\qquad W_n(X)=R_n(X^2),
\]
where \(\operatorname{He}_j\) are monic probabilists' Hermites. For every squarefree divisor \(d\mid210\), every \(s\ge1\), and \(n=ds^2-1\ge1\),
\[
\boxed{W_n(X)\text{ and }W_n(\sqrt2X)
\text{ are irreducible over }\mathbb Q.}
\]
The case \(d=1\) for the probabilists' normalization is due to Grosu--Grosu. The proof extends the argument to all fifteen other squareclasses and covers the physicists' normalization. For \(d>1\), every positive rational scaling \(R_n(cX^2)\), \(c>0\), is irreducible as well.

In the seven even-index classes
\[
d\in\{3,5,7,15,21,35,105\},\quad s\text{ odd},
\]
all nonzero rational scalings are irreducible. Moreover, every dyadic scaling has the complete strong conclusion
\[
\boxed{R_n(\pm2^aX^{2u})\text{ is irreducible}
\quad(a\in\mathbb Z,\ u\ge1).}
\]
The signs include the conjugate rectangular partitions. The arbitrary-rational-scaling and strong-irreducibility assertions have different scopes; the chapter gives an explicit counterexample to conflating them.

## Proof provenance and limitations

Definitions are checked against primary sources, notably NIST DLMF and Koekoek--Swarttouw. The q-Hermite recurrence proof uses Schur's established Hermite irreducibility theorem. The Wronskian proof uses the published Grosu--Grosu root-valuation bound, the Nair--Shorey large-prime-factor bound, Nagura's prime interval theorem, and Bennett--Martin--O'Bryant--Rechnitzer's explicit arithmetic-progression bound. Each is stated with its exact hypotheses before use.

The full two-index exponential Padé conjecture, unrestricted Stern indices, and arbitrary Hermite partitions are not consequences of these results. Nor do generic function-field theorems imply irreducibility at every numerical specialization. The report claims the displayed complete extensions relative to the retrieved catalogue; it does not assert historical priority for every theorem or method.



\clearpage

# Every integer linear-seed Salem–Boyd polynomial

## Scope and provenance

The Atlas entry `item-salemboyd-polynomials-from-a-generic-linear-seed`
settles the transcendental-parameter family and explicitly distinguishes fixed
integer seeds. The following theorem gives a complete arithmetic factorization
for every integer seed, every degree, and both signs. The proof uses the
classical Salem–Boyd construction, but supplies the exact cyclotomic factors
and all low-degree degeneracies directly. Historical priority for this explicit
classification is not asserted.

The root-location method is classical; relevant primary background is Lemma 11
of:
Eriko Hironaka, *Salem–Boyd sequences and Hopf plumbing*, Osaka J. Math. 43
(2006), 497–516, DOI <https://doi.org/10.18910/8978>,
https://ir.library.osaka-u.ac.jp/repo/ouka/all/8978/1781ojm.pdf .
The elementary linear-seed argument is given in full below.

There is a close explicit arithmetic predecessor. Laurent Bartholdi and
Tullio G. Ceccherini-Silberstein, *Growth series of some hyperbolic graphs
and Salem numbers*, Geom. Dedicata 90 (2002), 107–114,
https://arxiv.org/pdf/math/9910067 , study
\(r_{a,b}=1+aX+\cdots+aX^{b-1}+X^b\). Their Section 3, especially
Proposition 6 and Theorem 1, gives the same cyclotomic factors and residual
irreducibility in the hyperbolic-growth range. The identity
\((X-1)r_{a,b}=F^-_{b+1,1-a}\) identifies the overlap exactly. Our statement
also records every integer parameter and every low-degree boundary case;
for example, \(r_{-1,3}=(X-1)^2(X+1)\) and
\(r_{3,3}=(X+1)^3\) must be retained separately.

The parameter \(t=2\), with both signs, is explicitly tabulated in
James McKee and Chris Smyth, *Short Salem polynomials*,
arXiv:2605.19013v1 (2026), Table 3:
https://arxiv.org/html/2605.19013v1 . Their exponent \(n\) is \(N-1\)
here. These predecessors are part of the attribution of this chapter;
the proofs below do not depend on omitting their boundary cases.

## 1. Complete theorem

For integers \(N\ge2\), \(t\in\mathbb Z\), and \(\sigma\in\{+1,-1\}\), set
\[
 F_{N,t}^{\sigma}(X)
 =X^{N-1}(X-t)+\sigma(1-tX).
\]
The following formulas describe every irreducible factor over \(\mathbb Q\).

For \(t\in\{0,1,-1\}\), all factors are cyclotomic:
\[
F_{N,0}^{\sigma}=X^N+\sigma,
\]
\[
F_{N,1}^-=(X-1)(X^{N-1}+1),\qquad
F_{N,1}^+=(X-1)(X^{N-1}-1),
\]
\[
F_{N,-1}^-=(X+1)(X^{N-1}-1),\qquad
F_{N,-1}^+=(X+1)(X^{N-1}+1).
\]
Here use
\[
X^r-1=\prod_{d\mid r}\Phi_d(X),\qquad
X^r+1=\prod_{\substack{d\mid2r\\d\nmid r}}\Phi_d(X).
\]

Assume henceforth \(|t|\ge2\).

### Minus sign

For every \(t\), \(F_{2,t}^-=X^2-1\). The following further degeneracies are
completely cyclotomic:
\[
F_{3,2}^-=(X-1)\Phi_6(X),\qquad
F_{3,3}^-=(X-1)^3,
\]
\[
F_{4,2}^-=(X-1)^3(X+1),\qquad
F_{4,-2}^-=(X-1)(X+1)^3.
\]
Outside these cases define
\[
C_{N,t}^-=
\Phi_1(X)\Phi_2(X)^{[2\mid N]}
\Phi_6(X)^{[t=2,\;N\equiv3\pmod6]}.
\]
Then
\[
F_{N,t}^-=C_{N,t}^-R_{N,t}^-
\]
where \(R_{N,t}^-\) is nonconstant and irreducible. All factors occur once.

### Plus sign

There are precisely two completely cyclotomic exceptions for \(|t|\ge2\):
\[
F_{3,-2}^+=(X+1)\Phi_3(X),\qquad
F_{3,-3}^+=(X+1)^3.
\]
Outside these cases define
\[
C_{N,t}^+=
\Phi_2(X)^{[2\nmid N]}
\Phi_3(X)^{[t=-2,\;3\mid N]}
\Phi_6(X)^{[t=2,\;6\mid N]}.
\]
Then
\[
F_{N,t}^+=C_{N,t}^+R_{N,t}^+
\]
where \(R_{N,t}^+\) is nonconstant and irreducible. All factors occur once.

In every nondegenerate case the residual has exactly two roots off the unit
circle, one inside and one outside. The outside root is real; both outside
and inside roots are positive when \(t>0\) and negative when \(t<0\).

## 2. An elementary trace bound for roots of unity

For a root of unity \(\xi\) of exact order \(d\), the average of its conjugates
is
\[
\tau(\xi)=\frac{\mu(d)}{\varphi(d)}.
\]
The same value is obtained by averaging \(\xi\) over all embeddings of any
cyclotomic field containing it. Consequently:

* if \(\xi\ne1\), then \(\tau(\xi)\le1/2\), with equality exactly for
  \(d=6\);
* if \(\xi\ne-1\), then \(\tau(\xi)\ge-1/2\), with equality exactly for
  \(d=3\).

Indeed a positive value is \(1/\varphi(d)\), and among squarefree \(d>1\)
with \(\mu(d)=1\), the smallest totient is \(\varphi(6)=2\). A negative
value other than \(-1\) has absolute value at most \(1/2\), attained at
\(d=3\). This proves both assertions.

Write \(A=-t\) and \(n=N-1\).

For the minus sign, a root of unity \(\zeta\) satisfies
\[
A(\zeta^n-\zeta)=1-\zeta^{n+1}.
\]
Squaring absolute values and averaging over conjugates gives
\[
A^2\bigl(1-\tau(\zeta^{n-1})\bigr)
=1-\tau(\zeta^{n+1}).                                      \tag{1}
\]
If \(\zeta^{n-1}=1\), the original equation forces \(\zeta^2=1\).
Otherwise the left side is at least \(A^2/2\ge2\), while the right side is at
most two. Equality forces
\[
|A|=2,\quad\operatorname{ord}(\zeta^{n-1})=6,\quad
\zeta^{n+1}=-1.
\]
It follows that \(\zeta\) has order six and \(n\equiv2\pmod6\).
In the original equation \(\zeta^n-\zeta=-1\) and
\(1-\zeta^{n+1}=2\), so \(A=-2\), equivalently \(t=2\).
Thus the only roots of unity are \(1\), \(-1\) when \(N\) is even, and
primitive sixth roots when \(t=2\), \(N\equiv3\pmod6\).

For the plus sign, the equation is
\[
A(\zeta^n+\zeta)=-(1+\zeta^{n+1}),
\]
and conjugate averaging gives
\[
A^2\bigl(1+\tau(\zeta^{n-1})\bigr)
=1+\tau(\zeta^{n+1}).                                      \tag{2}
\]
If \(\zeta^{n-1}=-1\), then \(\zeta^{n+1}=-1\), hence \(\zeta=-1\)
and \(N\) is odd. Otherwise equality is again forced throughout, giving
\[
|A|=2,\quad\operatorname{ord}(\zeta^{n-1})=3,\quad
\zeta^{n+1}=1.
\]
Thus \(\zeta\) has order three or six. For order three,
\(\zeta^n+\zeta=-1\), so \(A=2\), equivalently \(t=-2\), and \(3\mid N\).
For order six, \(\zeta^n+\zeta=1\), so \(A=-2\), equivalently \(t=2\),
and \(6\mid N\). These are precisely the asserted cyclotomic factors.

## 3. A Rouché bound and every root-of-unity multiplicity

For \(0\le\rho<1\), consider
\[
F_\rho(X)=X^{N-1}(X-t)\pm\rho(1-tX).
\]
On \(|z|=1\), the identity
\[
|z-t|=|1-tz|>0
\]
gives
\[
|\rho(1-tz)|<|z^{N-1}(z-t)|.
\]
Rouché's theorem therefore gives exactly \(N-1\) roots of \(F_\rho\)
inside the unit disk and exactly one outside. Letting \(\rho\uparrow1\)
shows that \(F_{N,t}^\pm\) has at most one outside root, counting
multiplicity. Indeed, any two outside roots of the limit would persist in
small disks strictly outside the circle under sufficiently small
coefficient perturbations, again by Rouché.

We now determine the multiplicities of every root of unity in Section 2.
For the minus sign,
\[
(F^-)'(1)=N-t(N-2).
\]
It vanishes precisely when \((N,t)=(3,3),(4,2)\): for \(N>2\), it
requires \(t=1+2/(N-2)\), and \(t\) is an integer of absolute value at
least two. For even \(N\),
\[
(F^-)'(-1)=-N-t(N-2),
\]
which vanishes precisely when \((N,t)=(4,-2)\). For the plus sign and
odd \(N\),
\[
(F^+)'(-1)=N+t(N-2),
\]
which vanishes precisely when \((N,t)=(3,-3)\). These are exactly the four
explicit repeated-root factorizations in Section 1.

The quadratic cyclotomic factors are always simple. If \(\zeta\) has
order six, direct substitution into the derivatives gives
\[
(F^-_{N,2})'(\zeta)=(2-N)(\zeta+1)
\quad (N\equiv3\pmod6),
\]
\[
(F^+_{N,2})'(\zeta)=(N-2)(\zeta+1)
\quad (N\equiv0\pmod6).
\]
If \(\omega\) has order three, then
\[
(F^+_{N,-2})'(\omega)=(N-2)(\omega-1)
\quad (3\mid N).
\]
Every expression is nonzero in the stated range. Thus outside the four
repeated-root exceptions, \(C_{N,t}^\pm\) is exactly the entire
cyclotomic part, including multiplicities.

## 4. Irreducibility and exact root location

The simple cyclotomic part has degree at most three. In the minus case it
has full degree only for \(N=2\), when \(F^-=X^2-1\), and
\((N,t)=(3,2)\), when \(F^-=(X-1)\Phi_6\). In the plus case its only
full-degree possibility is \((N,t)=(3,-2)\), when
\(F^+=(X+1)\Phi_3\); the \(\Phi_6\) case requires \(N\ge6\).
Together with the four repeated-root cases, this proves that the list of
fully cyclotomic exceptions in Section 1 is exhaustive.

In every other case a nonconstant residual remains. There must be a root
outside the unit disk, since otherwise Kronecker's theorem would make the
original monic integer polynomial entirely cyclotomic, contradicting the
complete list and its degree. Section 3 shows that this outside root is
unique, counting multiplicity.

Let \(R\) be the monic irreducible factor containing it. Every other monic
irreducible factor has all roots in the closed unit disk and nonzero
integer constant coefficient, and is therefore cyclotomic by Kronecker.
Thus the residual is exactly one irreducible factor. It cannot occur
twice, since that would repeat the outside root. Its roots are simple in
characteristic zero, while all the cyclotomic factors are already known
to be simple. This proves the complete irreducible factorizations.

The outside root is real, because otherwise its conjugate would be a
second outside root. If its sign were opposite to \(t\), write
\(z=-\operatorname{sgn}(t)r\), \(r>1\). The root equation would give
\[
r^{N-1}=\left|\frac{1-tz}{z-t}\right|
=\frac{|t|r+1}{r+|t|}<r\le r^{N-1},
\]
a contradiction. The outside root therefore has the same sign as \(t\).
Reciprocity of \(F^+\), respectively antireciprocity of \(F^-\), supplies
its inverse inside the disk. Uniqueness of the outside root also implies
uniqueness of the inside root. Every other root lies on the unit circle.

For a self-contained use of Kronecker: if a monic integer polynomial has all
roots \(\alpha_i\) of modulus at most one and nonzero constant term, their
product has modulus at least one and therefore every modulus is one. The
monic polynomials \(\prod_i(X-\alpha_i^r)\), \(r\ge1\), have integer
coefficients bounded solely by the degree. Only finitely many occur.
Consequently each fixed \(\alpha_i\) has only finitely many powers, so it is
a root of unity.

## 5. Constant-interior-coefficient specialization

For \(n\ge2\), \(c\in\mathbb Z\), write
\[
Q_{n,c}(X)=X^n+c(X+\cdots+X^{n-1})+1.
\]
Then
\[
(X-1)Q_{n,c}=F_{n+1,1-c}^-.
\]
For \(c=0,1,2\) the complete factors follow from
\[
Q_{n,0}=X^n+1,\qquad
Q_{n,1}=\frac{X^{n+1}-1}{X-1},\qquad
Q_{n,2}=(X+1)\frac{X^n-1}{X-1}.
\]
For \(c\notin\{0,1,2\}\), outside the three exceptional pairs
\[
(n,c)=(2,-2),(3,-1),(3,3),
\]
put
\[
C_{n,c}=\Phi_2(X)^{[n\text{ odd}]}
\Phi_6(X)^{[c=-1,\;n\equiv2\pmod6]}.
\]
Then \(Q_{n,c}/C_{n,c}\) is irreducible whenever nonconstant. It is the unit
one only at \((n,c)=(2,-1)\). The three exceptional factorizations are
\[
Q_{2,-2}=(X-1)^2,\quad
Q_{3,-1}=(X-1)^2(X+1),\quad
Q_{3,3}=(X+1)^3.
\]
In the \(c\notin\{0,1,2\}\) formulas, every other factor is simple.
The displayed formulas for \(c=0,1,2\) retain their exact multiplicities;
in particular, \(Q_{n,2}\) has \((X+1)^2\) when \(n\) is even.

## 6. A complete Stern subsequence

For the Klavžar–Milutinović–Petr recurrence
\[
S_0=0,\quad S_1=1,\quad S_{2r}=XS_r,\quad
S_{2r+1}=S_r+S_{r+1},
\]
one has, for all \(k\ge4\),
\[
S_{2^k-5}(X)=Q_{k-2,3}(X).
\]
Indeed, \(S_{2^j-1}=1+X+\cdots+X^{j-1}\) and
\(S_{2^j-3}=1+2(X+\cdots+X^{j-2})\), directly by induction. Therefore
\[
S_{2^k-5}
=S_{2^{k-1}-3}+XS_{2^{k-2}-1}
=1+3(X+\cdots+X^{k-3})+X^{k-2}.
\]
It follows that:

* for even \(k\ge4\), \(S_{2^k-5}\) is irreducible;
* for odd \(k\ge7\), it is \((X+1)\) times one irreducible factor of degree
  \(k-3\);
* \(S_3=X+1\) at \(k=3\), and \(S_{27}=(X+1)^3\) at \(k=5\).

For every \(h\ge0\),
\[
S_{2^h(2^k-5)}(X)=X^hS_{2^k-5}(X),
\]
so the same formulas provide complete factorization for this entire
two-index subsequence. No assertion about arbitrary Stern indices is needed.

The reciprocity of the offset-five subsequence already appears in Maciej
Ulas and Oliwia Ulas, *On certain arithmetic properties of Stern
polynomials*, arXiv:1102.5109, Section 6:
https://arxiv.org/pdf/1102.5109 . The factorization proof above is supplied
directly, without claiming historical priority for the classification.



\clearpage

# Every integer parameter in the four quasi-orthogonal Chebyshev families

## Scope

The Atlas entry `item-quasi-orthogonal-chebyshev-polynomials-of-the-four-kinds`
proves irreducibility over the function field with transcendental parameter.
Here the parameter is **every integer**, with a complete factorization and an
exact irreducibility classification. The proof transfers the complete
integer-seed Salem–Boyd theorem in the companion chapter. This arithmetic
scope is absent from the consulted Atlas entry and attached previous report.
Historical priority for the classification is not asserted.

Use the monic integral normalizations
\[
\begin{aligned}
D_n(Y)&=2T_n(Y/2),& E_n(Y)&=U_n(Y/2),\\
V_n^\circ(Y)&=V_n(Y/2),& W_n^\circ(Y)&=W_n(Y/2).
\end{aligned}
\]
Here \(D_0=2\), whereas the other three degree-zero polynomials are one.
For positive degree all four are monic. The trigonometric definitions and
the Laurent formulas below are NIST DLMF §18.5(i), equations 18.5.1–4:
https://dlmf.nist.gov/18.5 .

Write
\[
\begin{aligned}
Q_{n,a}^{D}&=D_n-aD_{n-1},&Q_{n,a}^{E}&=E_n-aE_{n-1},\\
Q_{n,a}^{V}&=V_n^\circ-aV_{n-1}^\circ,&
Q_{n,a}^{W}&=W_n^\circ-aW_{n-1}^\circ,
\end{aligned}
\]
for \(n\ge1\), \(a\in\mathbb Z\). Since rational scaling of the variable
and a nonzero rational scalar preserve irreducibility, this gives the answer
for each of the standard polynomials \(P_n(X)-aP_{n-1}(X)\) as well.

## 1. Complete theorem for |a| at least two

Every \(Q_{n,a}^{E}\) is irreducible for every \(n\ge1\), \(|a|\ge2\).
For the other three families the complete factorizations have the form
\[
Q_{n,a}^{P}=L_{n,a}^{P}R_{n,a}^{P},
\]
where \(L\) is given by the following table, and \(R\) is irreducible
whenever it has positive degree:

| Family | Condition | Factor \(L(Y)\) |
|---|---|---|
| \(D\) | \(a=2\), \(3\mid n\) | \(Y-1\) |
| \(D\) | \(a=-2\), \(3\mid n\) | \(Y+1\) |
| \(V\) | \(a=-2\), \(n\equiv1\pmod3\) | \(Y+1\) |
| \(W\) | \(a=2\), \(n\equiv1\pmod3\) | \(Y-1\) |
| Any other case | | \(1\) |

The residual is the unit one only in the indicated \(V,W\) cases with
\(n=1\). In particular:

* for every integer \(|a|\ge3\), all four families are irreducible in
  **every positive degree**;
* at \(a=\pm2\), the table is the exact complete classification;
* every factor in this chapter has multiplicity one.

## 2. Trace transfer from Salem–Boyd

Put \(Y=z+z^{-1}\), and define
\[
F_{N,a}^{\pm}(z)=z^{N-1}(z-a)\pm(1-az).
\]
The exact identities are
\[
z^nQ_{n,a}^{D}(Y)=F_{2n,a}^{+}(z),                         \tag{1}
\]
\[
z^n(z^2-1)Q_{n,a}^{E}(Y)=F_{2n+2,a}^{-}(z),              \tag{2}
\]
\[
z^n(z+1)Q_{n,a}^{V}(Y)=F_{2n+1,a}^{+}(z),                 \tag{3}
\]
\[
z^n(z-1)Q_{n,a}^{W}(Y)=F_{2n+1,a}^{-}(z).                 \tag{4}
\]
They follow directly from
\[
D_n(Y)=z^n+z^{-n},\qquad
E_n(Y)=\frac{z^{n+1}-z^{-n-1}}{z-z^{-1}},
\]
\[
V_n^\circ(Y)=\frac{z^{n+1}+z^{-n}}{z+1},\qquad
W_n^\circ(Y)=\frac{z^{n+1}-z^{-n}}{z-1}.
\]

For \(|a|\ge2\), the companion theorem gives exactly one noncyclotomic
irreducible factor of each nondegenerate \(F\). Its extra cyclotomic
factors are precisely
\[
\Phi_6(z)\quad(a=2,\ N\equiv3\pmod6)
\]
for the minus sign, and
\[
\Phi_3(z)\quad(a=-2,\ 3\mid N),\qquad
\Phi_6(z)\quad(a=2,\ 6\mid N)
\]
for the plus sign, in addition to the displayed forced \(z\pm1\) factors.
Since
\[
\Phi_3(z)=z(Y+1),\qquad \Phi_6(z)=z(Y-1),
\]
these give exactly the four rows of the table.

If the remaining trace polynomial factored as \(R=A B\) with both factors
of positive degree, then
\[
z^{\deg R}R(z+z^{-1})
=\bigl(z^{\deg A}A(z+z^{-1})\bigr)
 \bigl(z^{\deg B}B(z+z^{-1})\bigr)
\]
would factor the irreducible Salem–Boyd residual. Both right-hand factors
are nonconstant polynomials, because their degrees are twice the original
degrees. Thus the trace residual is irreducible.

All companion degeneracies in (1)–(4) have \(n=1\). These are checked
directly:
\[
Q_{1,a}^{D}=Y-2a,\quad Q_{1,a}^{E}=Y-a,\quad
Q_{1,a}^{V}=Y-a-1,\quad Q_{1,a}^{W}=Y-a+1.
\]
Each is linear. In (3) at \(a=-2\), and in (4) at \(a=2\), the table
removes this whole linear polynomial, leaving one. This completes the proof.

## 3. The three remaining integer parameters: complete cyclotomic formulas

For \(h\ge3\), let \(\Psi_h(Y)\) be the monic minimal polynomial of
\(\zeta_h+\zeta_h^{-1}\). Then
\[
\Phi_h(z)=z^{\varphi(h)/2}\Psi_h(z+z^{-1}).                \tag{5}
\]
It is irreducible of degree \(\varphi(h)/2\), because the Galois group of
the cyclotomic field acts transitively on primitive exponents modulo sign.
Also
\[
z^{-1}(z-1)^2=Y-2,\qquad z^{-1}(z+1)^2=Y+2.              \tag{6}
\]
Define the following products (empty products equal one):
\[
A_n(Y)=\prod_{\substack{h\mid4n\\h\nmid2n}}\Psi_h(Y),
\quad
B_n(Y)=\prod_{\substack{h\mid2n+2\\h>2}}\Psi_h(Y),
\]
\[
C_n(Y)=\prod_{\substack{h\mid2n+1\\h>1}}\Psi_h(Y),
\quad
\widetilde C_n(Y)=\prod_{\substack{h\mid2n+1\\h>1}}\Psi_{2h}(Y),
\]
\[
J_n(Y)=\prod_{\substack{h\mid2n\\h>2}}\Psi_h(Y),
\quad
K_n(Y)=\prod_{\substack{h\mid2n-1\\h>1}}\Psi_h(Y),
\quad
\widetilde K_n(Y)=\prod_{\substack{h\mid2n-1\\h>1}}\Psi_{2h}(Y).
\]
Every \(h\) occurring in these formulas is at least three. The complete
factorizations are

| Family | \(a=0\) | \(a=1\) | \(a=-1\) |
|---|---|---|---|
| \(D\) | \(A_n\) | \((Y-2)K_n\) | \((Y+2)\widetilde K_n\) |
| \(E\) | \(B_n\) | \(\widetilde C_n\) | \(C_n\) |
| \(V\) | \(\widetilde C_n\) | \((Y-2)J_n\) | \(A_n\) |
| \(W\) | \(C_n\) | \(A_n\) | \((Y+2)J_n\) |

To verify the table, insert the following exact factorizations into (1)–(4):
\[
F_{N,0}^{\pm}=z^N\pm1,
\]
\[
F_{N,1}^-=(z-1)(z^{N-1}+1),\quad
F_{N,1}^+=(z-1)(z^{N-1}-1),
\]
\[
F_{N,-1}^-=(z+1)(z^{N-1}-1),\quad
F_{N,-1}^+=(z+1)(z^{N-1}+1),
\]
then use the complete cyclotomic factorizations of \(z^r\pm1\), (5),
and (6). Distinct cyclotomic orders give distinct trace minimal polynomials,
and none equals \(Y\pm2\), so all factors are simple.

For clarity, the resulting irreducibility conditions at these parameters are:

| Family | \(a=0\) | \(a=1\) | \(a=-1\) |
|---|---|---|---|
| \(D\) | \(n\) is a power of two | \(n=1\) | \(n=1\) |
| \(E\) | \(n=1\) | \(2n+1\) is prime | \(2n+1\) is prime |
| \(V\) | \(2n+1\) is prime | \(n=1\) | \(n\) is a power of two |
| \(W\) | \(2n+1\) is prime | \(n\) is a power of two | \(n=1\) |

The power-of-two convention includes \(1=2^0\). For \(E\) at zero,
\(2n+2\) has at least two divisors greater than two whenever \(n\ge2\):
if \(n+1\) is odd, take \(n+1,2n+2\); if it is even and greater than two,
take \(n+1,2n+2\). The sole exception \(n+1=2\) gives \(n=1\).

## 4. A complete power-substitution family in every even degree

Let \(n\ge2\) be even, \(|a|\ge2\), and let
\[
L_{n,a}(Y)=
\begin{cases}
Y-1,&a=2,\ 3\mid n,\\
Y+1,&a=-2,\ 3\mid n,\\
1,&\text{otherwise}.
\end{cases}
\]
Define
\[
R_{n,a}(Y)=\frac{D_n(Y)-aD_{n-1}(Y)}{L_{n,a}(Y)}.
\]
Then for **every** \(u\ge1\), \(R_{n,a}(X^u)\) is irreducible over
\(\mathbb Q\). Therefore
\[
D_n(X^u)-aD_{n-1}(X^u)=L_{n,a}(X^u)R_{n,a}(X^u)           \tag{7}
\]
is a complete factorization after splitting the explicit binomial factor.

Indeed, the seed \(R_{n,a}\) is monic and irreducible. Since \(n\) is even,
\[
D_n(0)=2(-1)^{n/2},\qquad D_{n-1}(0)=0.
\]
The removed factor has constant coefficient \(\pm1\), so
\[
|R_{n,a}(0)|=2.
\]
The prime-once norm lemma proves irreducibility of every power substitution.
Explicitly, if \(\alpha\) is a seed root, \(\beta^u=\alpha\), and
\(h=[\mathbb Q(\beta):\mathbb Q(\alpha)]\le u\), then
\[
N_{\mathbb Q(\beta)/\mathbb Q}(\beta)^u
=N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)^h
\]
has 2-adic valuations giving \(u\mid h\), hence \(h=u\).

The factors of \(X^u-1\) and \(X^u+1\) are the usual cyclotomic factors.
They are coprime to the irreducible residual in (7), whose constant
coefficient has absolute value two and which is therefore not cyclotomic.

The monic normalization in (7) is substantive for arbitrary power
substitutions: \(D_n(X^u)=2T_n(X^u/2)\). This is stated explicitly instead
of identifying it with \(T_n(X^u)\), whose scaling differs when \(u>1\).

## 5. Verification and references

The identities, factorization tables, and stated exceptional rows are checked
by exact symbolic recurrence calculations in the accompanying verifier.
These checks are diagnostic; the arguments above cover every parameter.

Primary definitions: NIST DLMF §18.5(i), equations 18.5.1–4.
Salem–Boyd background: E. Hironaka, *Salem–Boyd sequences and Hopf plumbing*,
Osaka J. Math. 43 (2006), 497–516, DOI <https://doi.org/10.18910/8978>.
The complete arithmetic Salem–Boyd theorem used in §2 is proved in the
companion chapter, with all integer seeds and all degeneracies displayed.

The real-cyclotomic factorizations at the three small parameters have direct
published precedents: D. J. Grubb, *Factoring Chebyshev Polynomials*,
Fibonacci Quarterly **52** (2014), 360–366, Theorems 2.1, 2.4, and 2.6,
https://fq.math.ca/Papers1/52-4/DJGrubb4282014.pdf . His first- and
second-kind normalizations use different letters and one shifted index;
the Laurent formulas above fix our conventions unambiguously. The trace
connection between linear combinations of Chebyshev polynomials and
Salem constructions is also studied by D. Stankov, *On linear combinations
of Chebyshev polynomials*, Publications de l'Institut Mathématique
**97(111)** (2015), 57–67, https://arxiv.org/abs/1311.2230 . These references
are attribution for established parts of the argument, not substitutes
for the all-integer classification proved above.


\clearpage

# A second complete Stern family and a two-parameter irreducibility theorem

## 1. The complete coefficient family

For integers \(n\ge2\), \(a\ge2\), define
\[
P_{n,a}(X)=X^n+(a+1)(X^2+\cdots+X^{n-1})+aX+1,
\]
where the sum is empty for \(n=2\).

**Theorem.** For every \(a\ge3\) and every \(n\ge2\), \(P_{n,a}\) is
irreducible over \(\mathbb Q\). At the remaining parameter \(a=2\), the
complete factorization is:

* \(P_{2,2}=(X+1)^2\);
* for every odd \(n\ge3\), \(P_{n,2}\) is irreducible;
* for every even \(n\ge4\), \(P_{n,2}=(X+1)R_n\), where \(R_n\) is
  irreducible of degree \(n-1\).

Every noncyclotomic factor in this theorem has exactly one root outside the
closed unit disk, and that root is real and negative. The proof is complete
for all stated integer parameters and has no finite verification boundary.

## 2. Proof by a boundary inequality

Put
\[
H_{n,a}(X)=(X-1)P_{n,a}(X)
=X^n(X+a)-\bigl(X^2+(a-1)X+1\bigr).
\]
For \(z=e^{i\theta}\), direct calculation gives
\[
|z+a|^2-|z^2+(a-1)z+1|^2
=2(1-\cos\theta)(a+2\cos\theta)\ge0.                       \tag{1}
\]
For \(a>2\), equality holds only at \(z=1\); for \(a=2\), equality holds
only at \(z=\pm1\).

For \(0\le\rho<1\), Rouché's theorem applied to
\[
H_{n,a,\rho}(z)=z^n(z+a)-\rho(z^2+(a-1)z+1)
\]
on the unit circle gives exactly \(n\) zeros inside the disk, since
\[
\rho|z^2+(a-1)z+1|<|z+a|=|z^n(z+a)|.
\]
The degree is \(n+1\), so exactly one root lies outside. Letting
\(\rho\uparrow1\) proves that \(H_{n,a}\) has at most one root strictly
outside the unit circle, counted with multiplicity: small neighborhoods
around hypothetical exterior roots would preserve at least two roots,
counted with multiplicity, for \(\rho\) sufficiently close to one.

Equation (1) also determines every possible unit-circle root. When \(a>2\)
only \(1\) is possible, and it is simple since \(P_{n,a}(1)>0\).
When \(a=2\), the only possibilities are \(1,-1\); the root at \(1\) is
again simple. Evaluation gives
\[
H_{n,2}(-1)=(-1)^n-1,
\]
so \(-1\) is a root exactly when \(n\) is even. In that case
\[
H_{n,2}'(-1)=2-n.
\]
It is simple for even \(n\ge4\). The remaining case \(n=2\) is
\(H_{2,2}=(X-1)(X+1)^2\).

There is an outside root in every case other than \((n,a)=(2,2)\). For
\(a>2\),
\[
P_{n,a}(-1)=
\begin{cases}2-a<0,&n\text{ even},\\1>0,&n\text{ odd},\end{cases}
\]
and comparison with the sign at \(-\infty\) gives a root below \(-1\).
For \(a=2\) and odd \(n\), the same argument applies. For even \(n\ge4\),
\[
P_{n,2}'(-1)=(n-2)/2>0;
\]
thus \(P_{n,2}\) is negative immediately to the left of \(-1\), while it is
positive at \(-\infty\), again giving a root below \(-1\).

Let \(R\) be the monic irreducible factor containing the unique outside
root. Every other monic irreducible factor has all roots of modulus at most
one and constant coefficient \(\pm1\); therefore it is cyclotomic by
Kronecker's theorem. The boundary equality already proves that the only
such factors are exactly the stated \(X+1\) factors. Hence the remaining
factor is irreducible, completing the theorem.

## 3. The entire Stern subsequence

For the ordinary Stern-polynomial recurrence
\[
S_0=0,\quad S_1=1,\quad S_{2r}=XS_r,\quad
S_{2r+1}=S_r+S_{r+1},
\]
one has, for every \(k\ge4\),
\[
S_{2^k-7}(X)=P_{k-2,2}(X).
\]
To prove this, write
\[
S_{2^k-7}
=S_{2^{k-1}-4}+S_{2^{k-1}-3}
=X^2S_{2^{k-3}-1}+S_{2^{k-1}-3}.
\]
The elementary identities
\[
S_{2^j-1}=1+X+\cdots+X^{j-1},\qquad
S_{2^j-3}=1+2(X+\cdots+X^{j-2})
\]
give
\[
S_{2^k-7}=X^{k-2}+3(X^2+\cdots+X^{k-3})+2X+1.
\]
Thus the exact classification is:

* odd \(k\ge5\): irreducible of degree \(k-2\);
* even \(k\ge6\): \((X+1)\) times one irreducible factor of degree \(k-3\);
* \(k=4\): \(S_9=(X+1)^2\).

The first positive-index case, \(k=3\), is the unit \(S_1=1\).

For every \(h\ge0\), multiplying the index by \(2^h\) adds exactly the
factor \(X^h\), so this proves complete factorization throughout
\[
S_{2^h(2^k-7)}\qquad(h\ge0,\ k\ge3).
\]

## 4. Attribution and scope

The underlying Stern recurrence is the Klavžar–Milutinović–Petr family, not
the distinct Dilcher–Stolarsky \((0,1)\) recurrence. The Atlas's existing
complete subsequences at \(2^k+1\), \(2^k-3\), and Jacobsthal indices are
distinct from the two subsequences \(2^k-5\) and \(2^k-7\) proved in these
notes. This theorem makes no claim about arbitrary Stern indices.

The method is an elementary application of Rouché's theorem and Kronecker's
theorem. Historical priority for the coefficient-family classification is
not asserted; the proof is supplied independently.


\clearpage

# Prime-leading families and two complete strong Stern residual sequences

## 1. Two complete three-parameter theorems

Let \(p\) be prime and \(n\ge2\). Define
\[
A_{n,p,b}(X)
=pX^n+(p+b)(X^2+\cdots+X^{n-1})+(p+1)X+1,
\qquad 2\le b<p,
\]
and
\[
B_{n,p,b}(X)
=pX^n+(p+b)(X^2+\cdots+X^{n-1})+(b+1)X+1,
\qquad 1\le b<p.
\]
The middle sum is empty when \(n=2\).

**Theorem.** Put
\[
\delta_A=[2\mid n],\qquad \delta_B=[2\nmid n].
\]
Then
\[
A_{n,p,b}(X)=(X+1)^{\delta_A}\mathcal A_{n,p,b}(X),
\]
\[
B_{n,p,b}(X)=(X+1)^{\delta_B}\mathcal B_{n,p,b}(X),
\]
where \(\mathcal A\) and \(\mathcal B\) are irreducible over \(\mathbb Q\)
and remain irreducible after every substitution \(X\mapsto X^u\),
\(u\ge1\). All displayed factors are simple. Every root of the residuals
has modulus strictly smaller than one.

Consequently these are complete factorizations for all prime \(p\), all
allowed \(b\), all \(n\ge2\), and every power substitution:
\[
A_{n,p,b}(X^u)
=\left(\prod_{\substack{d\mid2u\\d\nmid u}}\Phi_d(X)\right)^{\delta_A}
\mathcal A_{n,p,b}(X^u),
\]
and the analogous formula with \(B,\delta_B,\mathcal B\).

## 2. A prime-leading lemma

Let \(f\in\mathbb Z[X]\) have constant coefficient \(\pm1\), leading
coefficient of absolute value a prime \(p\), and all roots in the closed
unit disk. Then \(f\) is a product of cyclotomic polynomials and one
noncyclotomic irreducible polynomial \(R\). If all cyclotomic factors have
been removed with multiplicity, then \(R(X^u)\) is irreducible for every
\(u\ge1\).

Indeed, Gauss's lemma gives primitive integer irreducible factors whose
leading coefficients, taken positive, multiply to \(p\). Exactly one is
nonmonic. Every monic factor has all roots in the closed disk and nonzero
integer constant coefficient, so Kronecker's theorem makes it cyclotomic.
The remaining primitive irreducible factor has leading coefficient \(p\)
and constant coefficient \(\pm1\); it cannot itself be cyclotomic.

There are no unit-circle roots of \(R\):
if \(\alpha\) were one, real coefficients would make \(\alpha^{-1}\) a root,
so \(R\) and its reciprocal would share a root. Irreducibility would make
them proportional, forcing the absolute leading and constant coefficients
to agree, contrary to \(p\ne1\). Thus every root is strictly inside the
disk. The polynomial \(R(X^u)\)
still has prime leading coefficient and constant coefficient \(\pm1\), and
a hypothetical monic factor would have all roots strictly inside the disk,
contradicting its nonzero integer constant coefficient. Thus it is
irreducible for every positive \(u\). This proves the strong form directly.

## 3. The unit-circle calculation

For the first family,
\[
(X-1)A_{n,p,b}(X)
=X^n(pX+b)-\bigl((b-1)X^2+pX+1\bigr).                    \tag{1}
\]
For the second,
\[
(X-1)B_{n,p,b}(X)
=X^n(pX+b)-\bigl((p-1)X^2+bX+1\bigr).                    \tag{2}
\]
On \(z=e^{i\theta}\), exact calculation gives
\[
|pz+b|^2-|(b-1)z^2+pz+1|^2
=4(b-1)\sin^2\theta,                                   \tag{3}
\]
\[
|pz+b|^2-|(p-1)z^2+bz+1|^2
=4(p-1)\sin^2\theta.                                   \tag{4}
\]
The coefficients on the right are positive in the stated parameter ranges.

Replace the second term of (1) or (2) by \(\rho\) times that term, where
\(0\le\rho<1\). Rouché's theorem gives all \(n+1\) roots strictly inside
the unit disk, because \(X^n(pX+b)\) has roots zero and \(-b/p\), all inside.
Letting \(\rho\uparrow1\) proves that every root of (1) and (2) lies in the
closed disk.

Equality in (3) or (4) occurs only at \(z=\pm1\). Thus these are the only
possible roots on the unit circle. The root \(1\) is simple in (1) and (2)
because both \(A(1)\) and \(B(1)\) are positive.

For the first polynomial \(H_A=(X-1)A\),
\[
H_A(-1)=(b-p)((-1)^n-1).
\]
Therefore \(-1\) is a root precisely for even \(n\). In that case
\[
H_A'(-1)=n(p-b)+2b-2>0,
\]
so it is simple.

For \(H_B=(X-1)B\),
\[
H_B(-1)=(b-p)((-1)^n+1).
\]
It vanishes precisely for odd \(n\). In that case
\[
H_B'(-1)=-(n-1)(p-b)-2<0,
\]
again proving simplicity. Applying the prime-leading lemma gives the full
theorem, including every power substitution.

## 4. Stern consequences

For the ordinary Stern recurrence
\[
S_0=0,\quad S_1=1,\quad S_{2r}=XS_r,\quad
S_{2r+1}=S_r+S_{r+1},
\]
the following identities hold for every \(k\ge5\), with \(n=k-3\):
\[
S_{2^k-11}=A_{n,3,2},\qquad S_{2^k-13}=B_{n,3,2}.         \tag{5}
\]

To verify them from the recurrence, use
\[
S_{2^k-11}
=XS_{2^{k-2}-3}+S_{2^{k-1}-5},
\]
\[
S_{2^k-13}
=XS_{2^{k-2}-3}+S_{2^{k-1}-7}.
\]
The formulas for offsets three, five, and seven yield respectively
\[
S_{2^k-11}
=3X^{k-3}+5(X^2+\cdots+X^{k-4})+4X+1,
\]
\[
S_{2^k-13}
=3X^{k-3}+5(X^2+\cdots+X^{k-4})+3X+1.
\]
Thus:

* \(S_{2^k-11}\) is irreducible for every even \(k\ge6\); for every odd
  \(k\ge5\), it is \((X+1)\) times one irreducible degree-\(k-4\) factor.
* \(S_{2^k-13}\) is irreducible for every odd \(k\ge5\); for every even
  \(k\ge6\), it is \((X+1)\) times one irreducible degree-\(k-4\) factor.

Every noncyclotomic residual in both bullets is strongly irreducible.
The first cases are
\[
S_{21}=(X+1)(3X+1),\qquad S_{19}=3X^2+3X+1.
\]

The first admissible positive indices occur at \(k=4\), before formula
(5) is needed:
\[
S_{2^4-11}=S_5=2X+1,\qquad S_{2^4-13}=S_3=X+1.
\]
The first polynomial is strongly irreducible by the prime-leading lemma;
the second becomes \(X^u+1\) after a power substitution and has precisely
the cyclotomic factors displayed in Section 1. Thus every admissible
\(k\ge4\) is covered, including the boundary cases.

For all \(h\ge0\), multiplication of either index by \(2^h\) introduces
exactly \(X^h\). For every input power \(u\ge1\), the additional factor is
\(X^{hu}\), the forced \(X^u+1\) factors split by the displayed cyclotomic
formula, and the remaining factor is irreducible. Therefore all indices and
all input powers in these two three-parameter Stern families are settled,
starting at every positive-index value \(k\ge4\).

## 5. Scope and provenance

This is an independent proof from Rouché's theorem, Kronecker's theorem, and
Gauss's lemma. The formulas concern the ordinary
Klavžar–Milutinović–Petr recurrence. They are not claims about every Stern
index, and do not overlap the distinct Dilcher–Stolarsky recurrence.
Historical priority for these explicit subsequences is not asserted.


\clearpage

# A quadratic-seed family and two further complete strong Stern sequences

## 1. Complete three-parameter theorem

Let \(p\ge3\) be prime, \(1\le c\le p-2\), and \(m\ge2\). Define
\[
Q_{m,p,c}(X)=
\frac{X^m(pX^2+pX+2)-\bigl(cX^3+pX^2+(p+1-c)X+1\bigr)}{X-1}.
\]
The numerator vanishes at one, so this is an integer polynomial of degree
\(m+1\), leading coefficient \(p\), and constant coefficient one.

**Theorem.** Put \(\delta=[c=1,\ 3\mid m]\). Then
\[
Q_{m,p,c}(X)=\Phi_3(X)^\delta R_{m,p,c}(X),
\]
where \(R_{m,p,c}\) is irreducible over \(\mathbb Q\), all its roots have
modulus strictly less than one, and \(R_{m,p,c}(X^u)\) is irreducible for
every integer \(u\ge1\). Every displayed factor is simple.

Thus \(Q_{m,p,c}\) itself is irreducible except precisely when \(c=1\) and
\(3\mid m\); in those cases the factorization \(\Phi_3 R\) is complete.
The residual always has positive
degree: \(m+1-2\delta\ge2\).

For every input power \(u\), write \(u=3^a s\) with \(3\nmid s\). The
complete factorization after substitution is
\[
Q_{m,p,c}(X^u)
=\left(\prod_{d\mid s}\Phi_{3^{a+1}d}(X)\right)^\delta
 R_{m,p,c}(X^u).
\]

## 2. Proof

Write
\[
A(X)=pX^2+pX+2,\quad
B(X)=cX^3+pX^2+(p+1-c)X+1,
\]
and \(F=X^mA-B=(X-1)Q\).

Every root of \(A\) is strictly inside the unit disk. If its discriminant
\(p(p-8)\) is negative, both roots have modulus \(\sqrt{2/p}<1\). Otherwise
the two roots are negative real numbers whose sum is \(-1\), so each lies
strictly between \(-1\) and zero.

For \(|z|=1\), put \(y=z+z^{-1}=2\cos\theta\). Direct expansion gives
\[
|A(z)|^2-|B(z)|^2=(2-y)H_{p,c}(y),                       \tag{1}
\]
where
\[
H_{p,c}(y)=c(y+2)^2-D_{p,c}(y+2)+1,
\qquad D_{p,c}=c^2-(p-1)c+p.                            \tag{2}
\]

If \(c=1\), then \(D_{p,1}=2\) and
\[
H_{p,1}(y)=(y+1)^2.
\]
If \(2\le c\le p-2\), necessarily \(p\ge5\). Convexity of the quadratic
\(D_{p,c}\) in \(c\) gives
\[
D_{p,c}\le\max\{D_{p,2},D_{p,p-2}\}
=\max\{6-p,2\}=2.
\]
When \(D_{p,c}\le0\), (2) is at least one for \(y+2\ge0\). When
\(0<D_{p,c}\le2\), the discriminant of the quadratic in \(y+2\) is
\[
D_{p,c}^2-4c\le4-8<0,
\]
so it is strictly positive for every real \(y\).

Therefore \(|B(z)|\le|A(z)|\) on the unit circle. For \(0\le\rho<1\),
Rouché's theorem gives all \(m+2\) roots of \(X^mA-\rho B\) in the open
disk: its comparison polynomial \(X^mA\) has all roots there, and
\(\deg B=3<m+2\). Letting \(\rho\uparrow1\) proves that all roots of
\(F\), and hence of \(Q\), lie in the closed disk.

The equality cases in (1) determine all unit-circle roots. If \(c\ge2\),
only \(z=1\) is possible. If \(c=1\), there are also the two primitive
cube roots \(\zeta\). At either of them,
\[
A(\zeta)=B(\zeta)=2-p\ne0,
\]
so \(F(\zeta)=0\) exactly when \(\zeta^m=1\), that is, \(3\mid m\).

The root at one is simple, since
\[
F'(1)=(2p+2)m-2c-1>0.
\]
When \(c=1\) and \(3\mid m\),
\[
F'(\zeta)=\bigl(m(2-p)-3\bigr)\zeta^2\ne0,
\]
so the two cube-root factors are simple as well.

The prime-leading lemma from the companion chapter now applies to \(Q\):
all monic factors are cyclotomic, its prime leading coefficient permits
exactly one nonmonic irreducible factor, and the explicit unit-circle list
gives precisely the claimed \(\Phi_3\) factor. The remaining factor has
leading coefficient \(p\), constant coefficient one, and no unit-circle
root. Applying the prime-leading lemma after every power substitution
proves strong irreducibility.
This proves every case of the theorem.

## 3. The Stern offsets 45 and 51

For the ordinary Stern-polynomial recurrence, for every \(k\ge7\),
\[
S_{2^k-45}(X)=Q_{k-5,5,2}(X),\qquad
S_{2^k-51}(X)=Q_{k-5,5,3}(X).                            \tag{3}
\]
These identities follow from
\[
S_{2^k-45}
=X^2S_{2^{k-4}-3}+(X+1)S_{2^{k-2}-11},
\]
\[
S_{2^k-51}
=X^2S_{2^{k-4}-3}+(X+1)S_{2^{k-2}-13},
\]
and the coefficient formulas proved in the preceding Stern chapters.
Indeed, multiplication by \(X-1\) gives exactly the numerators in (3).

It follows that both polynomials in (3) are strongly irreducible for every
\(k\ge7\), with no exceptional congruence class. At the remaining admissible
index \(k=6\),
\[
S_{19}=3X^2+3X+1,\qquad S_{13}=2X^2+2X+1.
\]
Their discriminants are \(-3\) and \(-4\), and their roots have moduli
\(1/\sqrt3\) and \(1/\sqrt2\), respectively. The prime-leading lemma
therefore proves that they too are strongly irreducible.

Therefore for every \(k\ge6\), \(h\ge0\), and \(u\ge1\),
\[
S_{2^h(2^k-45)}(X^u)=X^{hu}S_{2^k-45}(X^u),
\]
\[
S_{2^h(2^k-51)}(X^u)=X^{hu}S_{2^k-51}(X^u)
\]
are their complete irreducible factorizations, with the nonzero factor
irreducible in every case.

## 4. Attribution

The proof is an explicit elementary instance of the unit-circle and
prime-leading method developed in these notes. The Stern identities are
derived directly from the ordinary Klavžar–Milutinović–Petr recurrence.
No assertion of historical priority is made, and no conclusion about
arbitrary Stern indices is used.


\clearpage

# Complete factorization of all Dilcher–Stolarsky Stern polynomials with at most five terms

## 1. Statement and provenance

Use the Dilcher–Stolarsky recurrence
\[
a(0;X)=0,\quad a(1;X)=1,\quad a(2m;X)=a(m;X^2),
\]
\[
a(2m+1;X)=Xa(m;X^2)+a(m+1;X^2).
\]
Its coefficients are zero or one: the two terms in the last formula have
disjoint odd and even supports. This family is distinct from the ordinary
Stern-polynomial recurrence in the preceding chapters.

**Theorem.** A positive-index polynomial \(a(n;X)\) has exactly five
nonzero terms if and only if
\[
n=2^h b,\qquad h\ge0,\qquad b\in\{11,13,17,31\}.
\]
For every such index and every \(u\ge1\), put \(v=2^h u\). Then:

* for \(b=11,13,31\), \(a(n;X^u)\) is irreducible;
* for \(b=17\), its complete factorization is
  \[
  a(n;X^u)=\Phi_5(X^v)\bigl(X^{4v}-X^{3v}+1\bigr),
  \]
  where the second factor is irreducible.

Writing \(v=5^a s\), \(5\nmid s\), the complete cyclotomic part is
\[
\Phi_5(X^v)=\prod_{d\mid s}\Phi_{5^{a+1}d}(X).
\]
Every factor in these statements is simple.

This proof combines the Stern recurrence with an established theorem of
Filaseta–Solan, for which Section 7 gives a self-contained proof in the
positive case needed here. It is a complete classification of the five-term part of the
family, and makes no assertion about arbitrary Stern indices. The seeds
11 and 13 overlap earlier complete Newman cases; the value of the theorem
is the exhaustive five-term classification, including the reducible seed17
and every power of seed31. Historical priority is not asserted.

## 2. All possible indices

The number of nonzero terms is \(s(n)=a(n;1)\), Stern's diatomic sequence.
Its adjacent pairs satisfy
\[
(s(2m),s(2m+1))=(s(m),s(m)+s(m+1)),
\]
\[
(s(2m+1),s(2m+2))=(s(m)+s(m+1),s(m+1)).
\]
Every positive adjacent pair is coprime. Moreover it determines its index
uniquely: subtract the smaller entry from the larger until reaching
\((1,1)\), reversing an even step when the second entry is larger and an
odd step when the first is larger. This is the Euclidean algorithm, and
\((1,1)\) occurs at index one.

Strip the power of two from \(n\). An odd index with five terms has the
form \(2m+1\), where
\[
s(m)+s(m+1)=5.
\]
The only coprime positive pairs with sum five are
\[
(1,4),(2,3),(3,2),(4,1).
\]
Their unique indices \(m\) are respectively \(8,6,5,15\), giving odd
indices \(17,13,11,31\). Reintroducing powers of two proves the complete
index classification.

Direct recurrence calculations give the four seeds:
\[
f_{11}=1+X+X^3+X^4+X^5,
\]
\[
f_{13}=1+X+X^2+X^5+X^6,
\]
\[
f_{17}=1+X+X^2+X^4+X^8
=\Phi_5(X)(X^4-X^3+1),
\]
\[
f_{31}=1+X+X^3+X^7+X^{15}.
\]

## 3. The exact published theorem, proved below

Michael Filaseta and Ikhalfani Solan, *An extension of a theorem of
Ljunggren*, Math. Scand. **84** (1999), 5–10, Theorem 1, states:

For a polynomial
\[
X^N+X^M+X^P+X^Q+1,\qquad N>M>P>Q>0,
\]
removing all irreducible reciprocal factors leaves either one or an
irreducible polynomial over \(\mathbb Q\).

Primary article:
https://journals.msp.org/mscand/article/download/968/967/999 .
DOI: https://doi.org/10.7146/math.scand.a-13928 .

The input concerns irreducible reciprocal factors, not only cyclotomic
ones. We therefore establish the entire reciprocal gcd explicitly before
applying it. This distinction is necessary in the unrestricted Newman
pentanomial problem.

For \(f(0)\ne0\), write \(f^*(X)=X^{\deg f}f(1/X)\). If
\(C=\gcd(f,f^*)\), a Bézout identity for \(f/C\) and \(f^*/C\) proves
\[
\gcd(f(X^v),f^*(X^v))=C(X^v)                            \tag{1}
\]
for every \(v\ge1\). The reciprocal of \(f(X^v)\) is exactly
\(f^*(X^v)\). Thus every irreducible reciprocal factor after substitution
must divide \(C(X^v)\).

## 4. Reciprocal gcds for the four seeds

For \(f_{11}\),
\[
f_{11}-f_{11}^*=X^3-X^2=X^2(X-1).
\]
Since \(f_{11}(0)=1\) and \(f_{11}(1)=5\), its reciprocal gcd is one.

For \(f_{13}\),
\[
f_{13}-f_{13}^*=X^2-X^4=X^2(1-X^2).
\]
Its values at \(0,1,-1\) are \(1,5,1\), respectively, so again the gcd is
one.

Put \(g=X^4-X^3+1\). Then
\[
g-g^*=X-X^3=X(1-X^2),\quad
g(0)=1,\quad g(1)=1,\quad g(-1)=3.
\]
Thus \(\gcd(g,g^*)=1\). Also \(g\) and \(g^*\) are coprime to the
irreducible \(\Phi_5\), since all three are monic of degree four and the
first two are different from \(\Phi_5\). Hence
\[
\gcd(f_{17},f_{17}^*)=\Phi_5.
\]

For \(f=f_{31}\), let \(f^*=X^{15}+X^{14}+X^{12}+X^8+1\).
The following exact identity in \(\mathbb F_3[X]\) is a small certificate:
\[
U f+V f^*=X+1,
\]
where
\[
U=X^{12}-X^9+X^8-X^7+X^6-X^5-X^3+X^2+X-1,
\]
\[
V=-X^{12}+X^{11}-X^{10}+X^8+X^7+X^6+X^3+X^2+X-1.
\]
Both \(f\) and \(f^*\) vanish at \(-1\) modulo three, so their gcd there
is exactly \(X+1\). A rational common factor is monic integral, and its
degree is therefore at most one. The only possible rational roots of the
monic unit-constant polynomial \(f\) are \(\pm1\), but
\[
f(1)=5,\qquad f(-1)=-3.
\]
Thus \(\gcd(f_{31},f_{31}^*)=1\).

## 5. Applying the theorem in every power

For seeds 11,13,31, equation (1) shows that every power substitution has
no reciprocal factor. The Filaseta–Solan theorem therefore proves it
irreducible immediately.

For seed17, equation (1) shows that all reciprocal factors after
substitution are exactly the factors of \(\Phi_5(X^v)\); they are
cyclotomic and occur once. Removing them leaves \(g(X^v)\), which is
irreducible by the same theorem. The cyclotomic factorization displayed in
§1 then settles every factor and every multiplicity.

This finishes every index with exactly five nonzero coefficients, together
with every further power substitution.

## 6. Primary Stern background

Karl Dilcher and Larry Ericksen, *Reducibility and irreducibility of Stern
\((0,1)\)-polynomials*, Communications in Mathematics **22** (2014),
77–102: https://dml.cz/manakin/handle/10338.dmlcz/143908 .
This source records the precise recurrence and earlier irreducibility
results. The calculations and the exhaustive five-term reduction above
are provided directly, rather than inferred from numerical examples.

## 7. A self-contained positive few-term lemma

The theorem above can also be proved without taking the Filaseta–Solan
input as a black box. The following elementary factor-flip argument covers
every positive polynomial with at most five nonzero coefficients. Its
five-term conclusion is the property underlying the published theorem;
we give a self-contained exposition and make no claim of novelty.

**Lemma.** Let \(f\) be monic, have constant coefficient one, and have
\(k\le5\) nonzero coefficients, all equal to one. In every factorization
\(f=gh\) into monic integer polynomials, at least one of \(g,h\) is
reciprocal.

**Proof.** Every monic integer factor of \(f\) has constant coefficient
one. Its constant coefficient must be \(\pm1\); if it were \(-1\), the
factor would have a positive real root by the intermediate value theorem,
whereas \(f(x)>0\) for \(x>0\).

Put \(N=\deg f\) and \(q=g^*h\). Then \(q\) is monic with constant
coefficient one,
\[
q q^*=f f^*,\qquad q(1)=f(1)=k.
\]
Writing \(q=\sum_{j=0}^N q_jX^j\) and comparing the coefficient of
\(X^N\) gives \(\sum_j q_j^2=k\). Therefore
\[
\sum_j q_j(q_j-1)=0.
\]
Every summand is nonnegative because \(q_j\) is an integer. Thus every
\(q_j\) is zero or one, and \(q\) too has exactly \(k\) terms.

For a support set \(S\subset[0,N]\) containing \(0,N\), the coefficients
of \(f f^*\) above degree \(N\) record exactly the multiset of positive
pairwise distances between points of \(S\). We claim that for \(k\le5\)
this multiset determines \(S\) up to reflection \(s\mapsto N-s\).

For \(k=1,2\) the claim is immediate. For \(k=3\), write the support
\(\{0,a,N\}\), and reflect if necessary so that \(a\le N/2\). The
distance multiset \(\{a,N-a,N\}\) determines \(a\).

For \(k=4\), write the support \(\{0,a,b,N\}\), with \(0<a<b<N\),
and reflect so that \(a+b\le N\). The largest distance is \(N\), and
the second largest is \(N-a\), so \(a\) is determined. The sum of the
six distances is
\[
3N+b-a,
\]
which determines \(b\).

For \(k=5\), write the support \(\{0,a,b,c,N\}\), with
\(0<a<b<c<N\), and reflect so that \(a+c\le N\). Again the largest
two distances determine \(N,a\). The sum of all ten distances equals
\[
4N+2(c-a),
\]
which determines \(c\). Remove from the multiset the six distances
between the known anchors \(0,a,c,N\). The remaining multiset is
\[
\{b,b-a,c-b,N-b\}.                                      \tag{2}
\]
Suppose another \(b'\in(a,c)\) gives the same multiset. Its second moment
is
\[
M_2(b)=4b^2-2(a+c+N)b+a^2+c^2+N^2,
\]
and its third moment is
\[
M_3(b)=3(c+N-a)b^2+3(a^2-c^2-N^2)b-a^3+c^3+N^3.
\]
If \(b\ne b'\), equality of these two moments gives
\[
b+b'=\frac{a+c+N}{2},\qquad
(c+N-a)(b+b')=c^2+N^2-a^2.
\]
Eliminating \(b+b'\) yields
\[
(N-c)^2=a^2.
\]
Since both \(N-c\) and \(a\) are positive, \(a+c=N\), and then
\(b+b'=N\). The two supports are exactly reflections of each other.
This proves the claim in every case, including repeated distances because
all removals and sums have used multisets.

Applying the claim to \(f\) and \(q\), either \(q=f\) or \(q=f^*\).
In the first case \(g^*h=gh\), hence \(g=g^*\). In the second,
\(g^*h=g^*h^*\), hence \(h=h^*\). This proves the lemma. \(\square\)

It follows that removing every irreducible reciprocal factor leaves either
one or a single irreducible polynomial, exactly as in the published
five-term theorem. Here is the factorization detail needed to account for
reciprocal pairs. If a nonreciprocal irreducible \(r\) and its distinct
reciprocal \(r^*\) both divided \(f\), split off every copy of \(r\) as
\(g=r^e\). Then \(g\) is nonreciprocal, and \(h=f/g\) contains \(r^*\)
but no \(r\), so \(h\) is nonreciprocal as well. This contradicts the
lemma. Hence no such pair occurs. If two nonreciprocal irreducible factors
remained, counted with multiplicity, split off one copy as \(g\).
The remaining factor \(h\) still contains a nonreciprocal factor whose
reciprocal is absent, so both \(g,h\) are nonreciprocal, again a
contradiction. Thus there is at most one nonreciprocal irreducible factor,
and it occurs once. No assertion that all reciprocal factors are
cyclotomic is used.

In particular, if \(\gcd(f,f^*)=1\), the lemma proves \(f\) irreducible:
a nonconstant reciprocal factor would divide that gcd. It also proves the
five-term result for seed17 directly. There \(f=Cg\), with \(C=\Phi_5\)
reciprocal and \(\gcd(g,g^*)=1\), and the same identities hold after
every substitution. If \(g(X^v)=A B\) were a nontrivial factorization,
neither \(A\) nor \(B\) could be reciprocal. Neither could \(C(X^v)B\),
because \(C(X^v)\) is reciprocal and cancellation would force \(B=B^*\).
The factorization \(f(X^v)=A(C(X^v)B)\) would contradict the lemma.
Thus Sections 1–5 also follow from the elementary proof just given.

## 8. The entire range with at most five terms

**Complete theorem.** A positive-index Dilcher–Stolarsky polynomial has at
most five nonzero terms precisely when
\[
n=2^h b,\qquad h\ge0,\qquad
b\in\{1,3,5,7,9,11,13,15,17,31\}.
\]
For every \(u\ge1\), put \(v=2^h u\). Its complete factorization is:

| Number of terms | Odd seed \(b\) | Complete result for \(a(n;X^u)\) |
|---|---|---|
| 1 | 1 | The unit \(1\). |
| 2 | 3 | \(X^v+1=\prod_{d\mid2v,\ d\nmid v}\Phi_d(X)\). |
| 3 | 5 | \(\Phi_3(X^v)\), with its complete cyclotomic factorization below. |
| 3 | 7 | One irreducible polynomial. |
| 4 | 9,15 | One irreducible polynomial in each case. |
| 5 | 11,13,31 | One irreducible polynomial in each case. |
| 5 | 17 | \(\Phi_5(X^v)(X^{4v}-X^{3v}+1)\), with the second factor irreducible. |

For \(\ell=3\) or \(5\), if \(v=\ell^a s\), \(\ell\nmid s\), then
\[
\Phi_\ell(X^v)=\prod_{d\mid s}\Phi_{\ell^{a+1}d}(X).
\]
All nonunit factors in this table are simple.

For completeness, the coprime adjacent-pair argument from Section 2 gives
the smaller odd indices as follows:

| Number of terms | Adjacent coprime positive pairs | Odd indices |
|---|---|---|
| 2 | \((1,1)\) | 3 |
| 3 | \((1,2),(2,1)\) | 5,7 |
| 4 | \((1,3),(3,1)\) | 9,15 |
| 5 | \((1,4),(2,3),(3,2),(4,1)\) | 17,13,11,31 |

The sole one-term odd index is \(1\), corresponding to the initial pair
\((0,1)\). No other pairs of positive coprime integers have sum at most
five, so this exhausts every index in the stated range.

The additional seed polynomials are
\[
f_7=1+X+X^3,\qquad f_9=1+X+X^2+X^4,\qquad
f_{15}=1+X+X^3+X^7.
\]
Their reciprocal gcds are one. Indeed,
\[
f_7-f_7^*=X(1-X),\quad f_7(0)=1,\quad f_7(1)=3;
\]
\[
f_9-f_9^*=X(1-X^2),\quad
(f_9(0),f_9(1),f_9(-1))=(1,4,2).
\]
For the last seed,
\[
f_{15}-f_{15}^*=X(1+X^2)(1-X^3).
\]
Here \(f_{15}(0)=1\), and reduction gives
\[
f_{15}\equiv1-X\pmod{X^2+1},\qquad
f_{15}\equiv2(1+X)\pmod{X^3-1}.
\]
Each displayed remainder is coprime to its modulus. Thus
\(\gcd(f_{15},f_{15}^*)=1\) as well. The substitution identity (1)
preserves these gcds for every \(v\), and the proved few-term lemma gives
irreducibility for every power. Together with Sections 1–5 this proves
every case in the table.


\clearpage

# Charlier polynomials after every polynomial substitution

## Complete statement

Let
\[
\mathcal C_n(Y;A)=\sum_{k=0}^n\binom nk(-A)^{n-k}Y^{\underline k},
\qquad
Y^{\underline k}=Y(Y-1)\cdots(Y-k+1).
\]
The parameter \(A\) is transcendental. The normalization is monic in \(Y\); its exponential generating function is
\[
\sum_{n\ge0}\mathcal C_n(Y;A)\frac{t^n}{n!}=e^{-At}(1+t)^Y.
\tag{1}
\]

**Theorem.** Let \(G(X)\in\mathbb C[X]\) be any nonconstant polynomial whose coefficients are independent of \(A\).

* For every \(n=1\) or \(n\ge3\), the polynomial \(\mathcal C_n(G(X);A)\) is irreducible over \(\mathbb C(A)\).
* For \(n=2\), it is irreducible over \(\mathbb C(A)\) exactly when \(G\) is not a square in \(\mathbb C[X]\). If \(G=H^2\), its complete factorization is
  \[
  \mathcal C_2(G(X);A)
  =(A-H(X)^2-H(X))(A-H(X)^2+H(X)),
  \tag{2}
  \]
  and both factors are irreducible over \(\mathbb C(A)\).

For \(G\in\mathbb Q[X]\), the same assertions hold over \(\mathbb Q(A)\), with the degree-two exception interpreted as a square in \(\mathbb Q[X]\). In every case the degree in \(X\) is \(n\deg G\).

In particular, for all \(n,u\ge1\), the power composition \(\mathcal C_n(X^u;A)\) is irreducible except exactly when \(n=2\) and \(u\) is even. Formula (2) gives its two irreducible factors in every exceptional case.

This strengthens the separate all-power proof. The parameter remains transcendental; no assertion about every numerical value of \(A\) is intended.

## 1. A polynomial base-change principle

**Lemma.** Let \(F(T,Y)\in\mathbb C[Y,T]\) be monic of degree \(n\) in \(T\), and suppose its splitting field \(E/\mathbb C(Y)\) has Galois group \(S_n\), in its natural action on the roots. Suppose also that the ramification index of \(E\) above \(Y=\infty\) is \(e<n\). Then for every nonconstant polynomial \(G\in\mathbb C[X]\),
\[
F(T,G(X))
\]
is irreducible in \(\mathbb C(X)[T]\).

**Proof.** Embed \(L=\mathbb C(X)\), with \(Y=G(X)\), and \(E\) in a common algebraic closure of \(\mathbb C(Y)\), and put \(M=E\cap L\). The map \(X\mapsto G(X)\) has exactly one point above \(Y=\infty\), totally ramified. Its intermediate field \(M\) also has a unique point above infinity, with residue field \(\mathbb C\). Consequently
\[
[M:\mathbb C(Y)]=e(M/\mathbb C(Y))\le e.
\tag{3}
\]
The inequality follows from the tower law for ramification indices, since \(M\subset E\).

Because \(E/\mathbb C(Y)\) is Galois, restriction identifies
\[
\operatorname{Gal}(EL/L)=\operatorname{Gal}(E/M)=H\subseteq S_n,
\]
and \([S_n:H]=[M:\mathbb C(Y)]<n\). Any intransitive subgroup \(H\) preserves one of its orbits, a subset of cardinality \(k\) with \(1\le k<n\). Therefore
\[
[S_n:H]\ge\binom nk\ge n,
\]
a contradiction. Thus \(H\) acts transitively on the roots, proving the lemma. \(\square\)

For completeness, the restriction identity can be checked in a finite Galois extension containing both fields. If \(N\) fixes \(E\) and \(J\) fixes \(L\), then \(N\) is normal, the intersection \(E\cap L\) is fixed by \(NJ\), and
\([J:J\cap N]=[NJ:N]\). This gives the asserted equality of degrees and restriction groups.

The same argument works when the ramification index is replaced by any upper bound smaller than \(n\). The lemma is a general field-theoretic observation; its application below is proved explicitly.

## 2. The Charlier Galois group when the polynomial variable is the parameter

We now regard \((-1)^n\mathcal C_n(Y;A)\) as a monic polynomial in \(A\) over \(\mathbb C(Y)\).

For integers \(0\le k<n\), the defining finite sum gives
\[
\mathcal C_n(k;A)=(-A)^{n-k}k!L_k^{(n-k)}(A).
\tag{4}
\]
Indeed,
\[
L_k^{(n-k)}(A)=\sum_{j=0}^k\binom n{k-j}\frac{(-A)^j}{j!},
\]
and a change of index proves (4).

Every root of \(L_k^{(n-k)}\) is nonzero and simple. Its constant term is \(\binom nk\ne0\). Direct substitution of its displayed finite sum gives the differential equation
\[
A L''+(n-k+1-A)L'+kL=0.
\]
At a nonzero common zero of \(L,L'\), this equation and its successive derivatives would force every derivative of \(L\) to vanish, which is impossible for a nonzero polynomial. Thus all its roots are simple. This argument needs no irreducibility theorem for Laguerre polynomials.

Set \(Y=k+s\). The constant coefficient in \(A\) is
\[
\mathcal C_n(Y;0)=Y^{\underline n},
\]
which has a simple zero at \(Y=k\). All coefficients of \(A^j\) for \(j<n-k\) vanish at \(Y=k\), while the coefficient of \(A^{n-k}\) is a unit. Hence the Newton polygon contains the edge
\[
(0,1)\longrightarrow(n-k,0).
\tag{5}
\]
The other \(k\) roots are simple nonzero roots of (4), so they lift to unramified power series in \(s\). The edge (5) gives \(n-k\) roots of valuation \(1/(n-k)\). They form one tamely ramified local packet of degree \(n-k\), on which inertia acts as an \((n-k)\)-cycle. Equivalently, after \(s=t^{n-k}\), their leading terms are the distinct \((n-k)\)-th roots of one nonzero constant, and simple-root lifting constructs every branch.

At \(k=0\), the polynomial is Eisenstein in \(A\) at \(Y\), and is therefore irreducible. The Galois group is transitive. For \(n\ge3\), the fibers \(k=1\) and \(k=n-2\) supply an \((n-1)\)-cycle and a transposition.

A transitive group containing an \((n-1)\)-cycle is doubly transitive: the stabilizer of the fixed letter of that cycle acts transitively on the remaining letters, and transitivity transports this assertion to every letter. In particular the group is primitive. A primitive permutation group containing a transposition is \(S_n\). To see this without a classification theorem, form the graph whose edges are all conjugates of that transposition. Its connected components form a block system. Primitivity makes the graph connected, and the transpositions on a connected graph generate \(S_n\).

We have proved
\[
\boxed{\operatorname{Gal}_A(\mathcal C_n(Y;A)/\mathbb C(Y))=S_n}
\qquad(n\ge3).
\tag{6}
\]

## 3. Ramification at infinity has index two

Put \(Y=z^2\), \(A=z^2+zR\), and substitute \(t/z\) for \(t\) in (1). The generating function becomes
\[
\exp\!\left(-(z+R)t+z^2\log(1+t/z)\right)
=\exp\!\left(-Rt-\frac{t^2}{2}+O(z^{-1})\right).
\]
Coefficient extraction gives the polynomial limit
\[
z^{-n}\mathcal C_n(z^2;z^2+zR)
\longrightarrow(-1)^n\operatorname{He}_n(R)
\qquad(z^{-1}\to0),
\tag{7}
\]
where \(\operatorname{He}_n\) is the probabilists' Hermite polynomial.

The Hermite roots are simple. For example, the recurrence and derivative identities
\[
\operatorname{He}_{j+1}=R\operatorname{He}_j-j\operatorname{He}_{j-1},
\qquad
\operatorname{He}_j'=j\operatorname{He}_{j-1}
\]
show that a repeated root would be common to all earlier polynomials, eventually to \(\operatorname{He}_0=1\).

Simple-root lifting in (7) constructs all roots in the form
\[
A=z^2+\rho z+c_0+c_1z^{-1}+c_2z^{-2}+\cdots,
\tag{8}
\]
with \(\rho\) running through the Hermite roots. Thus the splitting field embeds at infinity into \(\mathbb C((Y^{-1/2}))\), and its ramification index divides two. For \(n\ge2\), at least one Hermite root is nonzero, so (8) also shows that the index is exactly two. Only the upper bound is needed below.

## 4. Completion of the theorem

For \(n\ge3\), equations (6) and (8) meet the hypotheses of the base-change lemma with \(e=2<n\). Therefore \(\mathcal C_n(G(X);A)\) is irreducible in \(\mathbb C(X)[A]\).

Its leading coefficient in \(A\) is \((-1)^n\), so Gauss's lemma gives irreducibility in \(\mathbb C[X,A]\). Localizing at the nonzero polynomials in \(A\) gives irreducibility in \(\mathbb C(A)[X]\), since its positive degree \(n\deg G\) prevents it from becoming a unit.

When \(n=1\), the polynomial is \(G(X)-A\), irreducible by the same linear-parameter application of Gauss's lemma.

When \(n=2\), direct expansion gives
\[
\mathcal C_2(G;A)=(A-G)^2-G.
\]
As a quadratic in \(A\) over \(\mathbb C(X)\), it is reducible exactly when \(G\) is a square in \(\mathbb C(X)\), equivalently in \(\mathbb C[X]\). Formula (2) follows. Each factor is linear in \(A\), with coefficient one, and hence irreducible after applying Gauss's lemma in the reverse order. The identical argument over \(\mathbb Q\) gives the exact rational square criterion. This completes every parameter case. \(\square\)

## Scope and attribution

The finite-sum and generating-function normalizations are standard; see NIST DLMF §§18.20 and 18.23. The theorem, the explicit local cycle proof, and the polynomial base-change application above are proved here. This note makes no historical-priority claim.

The restriction to polynomial maps is material. At degree three, setting
\[
Y=\frac{Z^3}{3Z+2},\qquad A=Y+Z
\]
gives \(\mathcal C_3(Y;A)=0\), since
\[
-\mathcal C_3(Y;Y+Z)=Z^3-Y(3Z+2).
\]
Thus arbitrary rational substitutions cannot replace polynomial substitutions in the theorem.

Primary normalization references:

* NIST Digital Library of Mathematical Functions, §18.20: https://dlmf.nist.gov/18.20
* NIST Digital Library of Mathematical Functions, §18.23: https://dlmf.nist.gov/18.23



\clearpage

# Laguerre polynomials after every polynomial substitution

## Complete theorem

Let
\[
L_n^{(\alpha)}(Y)=\sum_{j=0}^n\binom{n+\alpha}{n-j}\frac{(-Y)^j}{j!},
\]
where \(\alpha\) is transcendental, and let \(G(X)\in\mathbb C[X]\) be any nonconstant polynomial independent of \(\alpha\).

**Theorem.** For every \(n=1\) or \(n\ge3\),
\[
\boxed{L_n^{(\alpha)}(G(X))\text{ is irreducible over }\mathbb C(\alpha).}
\]
For \(n=2\), it is irreducible exactly when \(4G+1\) is not a square in \(\mathbb C[X]\). If \(4G+1=H^2\), its complete factorization is
\[
\boxed{
L_2^{(\alpha)}(G(X))
=\frac18(2\alpha-2G+3-H)(2\alpha-2G+3+H),
}
\tag{1}
\]
and both factors are irreducible over \(\mathbb C(\alpha)\).

For \(G\in\mathbb Q[X]\), the same assertions hold over \(\mathbb Q(\alpha)\), with the exception interpreted as a square in \(\mathbb Q[X]\). In every case the degree in \(X\) is \(n\deg G\). All factors in (1) are distinct.

In particular \(L_n^{(\alpha)}(X^u)\) is irreducible for every \(n,u\ge1\). Indeed \(4X^u+1\) has only simple roots and therefore is never a square.

The proof below includes the needed Charlier group argument and a complete proof of the signed Hermite group input. The published input concerning Laguerre groups is only the full \(S_m\) theorem for parameters \(\pm\tfrac12\), not an unproved assertion about generic groups.

## 1. A polynomial base-change lemma

Let \(F(T,Y)\in\mathbb C[Y,T]\) be monic of degree \(n\) in \(T\). Suppose its splitting field \(E/\mathbb C(Y)\) has group \(S_n\), and the ramification index above \(Y=\infty\) is \(e<n\). Then
\[
F(T,G(X))\text{ is irreducible over }\mathbb C(X)
\tag{2}
\]
for every nonconstant polynomial \(G\).

To prove this, embed \(L=\mathbb C(X)\), with \(Y=G(X)\), and \(E\) in a common algebraic closure. Put \(M=E\cap L\). The polynomial map has exactly one point above infinity, totally ramified. The same is true in the intermediate field \(M\), so
\[
[M:\mathbb C(Y)]=e(M/\mathbb C(Y))\le e<n.
\]
The residue fields are \(\mathbb C\). Since \(E/\mathbb C(Y)\) is Galois, the group after base change is \(H=\operatorname{Gal}(E/M)\), of index \([M:\mathbb C(Y)]\) in \(S_n\). If \(H\) were intransitive, preserving an orbit of size \(1\le k<n\), then
\[
[S_n:H]\ge\binom nk\ge n,
\]
contradiction. Thus \(H\) is transitive, proving (2).

For clarity, the restriction identity used here is valid without assuming \(L\) Galois. In a finite Galois closure, if \(N\) fixes \(E\) and \(J\) fixes \(L\), then \(N\) is normal, \(M\) is fixed by \(NJ\), and \([J:J\cap N]=[NJ:N]\).

## 2. The precise signed Hermite input

Let \(H_N\) be the physicists' Hermite polynomial, \(N=2m+\delta\), \(m\ge1\), \(\delta\in\{0,1\}\). We prove that the group of \(H_N(X)/X^\delta\) is
\[
W_m=C_2^m\rtimes S_m
\tag{3}
\]
on its nonzero roots.

Set
\[
q_{m,\delta}(Y)
=\sum_{j=0}^m\frac{(-1)^{m-j}N!}{(m-j)!(2j+\delta)!}Y^j
=(-4)^m m!L_m^{(\delta-1/2)}(Y/4).
\tag{4}
\]
Then \(H_N(Z/2)=Z^\delta q_{m,\delta}(Z^2)\), and \(q\) is monic. The published theorem of Laishram, Theorem 1.1 at \(\alpha=\pm\tfrac12\), says that the group of \(q\) is \(S_m\), with no exceptions in these two parameter ranges. Let \(K\subseteq\mathbb F_2^m\) be the kernel on the opposite pairs. It is invariant under all permutations of its coordinates.

If \(K\) contains a vector of weight \(0<k<m\), its permutation orbit spans the even-weight subspace: subtract two \(k\)-subsets differing by one element to obtain every \(e_i+e_j\). If it also contains any odd-weight vector, it equals \(\mathbb F_2^m\). An odd proper weight alone gives both conclusions.

### Local flip vectors

Let \(m<p\le N\) be an odd prime and set
\[
k=\frac{p+1-2\delta}{2}.
\]
In (4), the coefficients below power \(k\) have \(p\)-valuation one and those at or above \(k\) have valuation zero. This follows immediately from the factorials, since \(N<2p\). Thus
\[
q(Y)\equiv Y^k h(Y)\pmod p,\qquad h(0)\ne0.
\]
The differential equation
\[
4Yq''+(4\delta+2-Y)q'+mq=0
\]
shows that \(h\) is separable: a nonzero root of multiplicity \(2\le b\le m<p\) would give a nonzero lowest-order term from \(4Yq''\), contradicting the equation.

Hensel factorization of \(q(Z^2)\) separates the zero cluster of size \(2k\) from the other simple roots. Its monic factor is Eisenstein, because its constant coefficient has valuation one. Since \(2k=p\pm1\), the ramification is tame. Inertia gives one \(2k\)-cycle fixing the other roots. Negation commutes with this cycle, has no fixed points, and hence is its \(k\)-th power on the cluster. This produces in \(K\) a vector of weight \(k\).

### All degrees, including the small cases

We use two published prime interval results. Nagura gives a prime in \((x,6x/5)\) for \(x\ge25\). Cullinan–Hajir explicitly state on published p. 2 (author-preprint p. 1) that for \(x\ge7\), \((x,2x]\) contains a prime in each of the classes 1 and 3 modulo 4.

If \(\delta=1\) and \(m\ge7\), choose \(p\equiv3\pmod4\) in \((m,2m]\). The resulting \(k=(p-1)/2\) is odd and satisfies \(0<k<m\), proving \(K=\mathbb F_2^m\).

If \(\delta=0\) and \(m\ge25\), Nagura first gives a prime \(q\in(m,6m/5)\). Its weight \((q+1)/2\) is proper and nonzero, so \(K\) contains the even-weight subspace. A prime \(p\equiv1\pmod4\) in \((m,2m]\) gives an odd-weight vector. This vector is allowed to have weight \(m\). Together the two vectors prove \(K=\mathbb F_2^m\).

The remaining local choices are:

| \(\delta\) | \(m\) | Prime choices and resulting weights |
|---:|---:|---|
| 1 | 2 | \(p=3\), weight 1 |
| 1 | 3 | \(p=5,7\), weights 2 and 3 |
| 1 | 4 through 6 | \(p=7\), weight 3 |
| 0 | 4 | \(p=5\), weight 3 |
| 0 | 7 | \(p=11,13\), weights 6 and 7 |
| 0 | 8 through 12 | \(p=13\), weight 7 |
| 0 | 13 through 16 | \(p=17\), weight 9 |
| 0 | 17 through 24 | \(p=29\), weight 15 |

For \(m=1\), both residuals are irreducible quadratics: \(H_2=4X^2-2\), \(H_3/X=8X^2-12\).

For \(\delta=0,m=2\),
\[
q(Y)=Y^2-12Y+12\equiv(Y-3)(Y-4)\pmod5.
\]
Exactly one of 3 and 4 is a nonsquare modulo 5. Frobenius therefore flips exactly one pair. For \(\delta=0,m=3\),
\[
q(Y)=Y^3-30Y^2+180Y-120
\equiv(Y-4)(Y-12)(Y-14)\pmod{23}.
\]
The roots 4 and 12 are squares modulo 23, whereas 14 is a nonsquare, again giving one pair flip.

Only \(\delta=0,m=5,6\) remain. The prime 7 supplies the proper weight 4 in both cases, so the even-weight kernel is present. The product \(d\) of the roots of \(q\), and its discriminant \(D\), have the following exact values and factorizations:

| \(m\) | \(d\) | \(D\) | Squareclasses \((d,D)\) |
|---:|---|---|---|
| 5 | \(2^5 3^3 5\cdot7=30240\) | \(2^{40}3^{12}5^7 7^3\) | \((210,35)\) |
| 6 | \(2^6 3^3 5\cdot7\cdot11=665280\) | \(2^{61}3^{18}5^7 7^3 11^5\) | \((1155,770)\) |

These finite discriminant identities are checked by the supplied exact Sylvester-determinant verifier. The splitting field of an \(S_m\)-polynomial has exactly one quadratic subfield, generated by \(\sqrt D\). Since the class of \(d\) is neither 1 nor \(D\), \(\sqrt d\) lies outside that splitting field. It lies in the signed splitting field as the product of one square root from every pair. Some kernel element negates it, supplying an odd-weight vector. Thus the kernel is full in these last cases too. This completes the proof of (3) for every degree.

## 3. Charlier has geometric group \(S_n\) in its usual variable

Define
\[
\mathcal C_n(Y;A)=\sum_{k=0}^n\binom nk(-A)^{n-k}Y^{\underline k}.
\tag{5}
\]
We prove that its group as a polynomial in \(Y\) over \(\mathbb C(A)\) is \(S_n\).

First it is irreducible. As a polynomial in \(A\), \((-1)^n\mathcal C_n\) is Eisenstein at the prime \(Y\) in \(\mathbb Q[Y]\): every coefficient other than the leading one is divisible by \(Y\), and its constant coefficient \(Y^{\underline n}\) has a simple zero there. Gauss's lemma, in both variable orders, gives irreducibility over \(\mathbb Q(A)\). Thus the arithmetic group is transitive.

The recurrence
\[
\mathcal C_{j+1}=(Y-A-j)\mathcal C_j-jA\mathcal C_{j-1}
\]
becomes, on setting
\[
D_j(Z,t)=t^j\mathcal C_j(2/t^2+Z/t;2/t^2),
\]
\[
D_{j+1}=(Z-jt)D_j-2jD_{j-1}.
\]
At \(t=0\), this is the separable polynomial \(H_j(Z/2)\). The group (3) therefore embeds in the generic arithmetic group, with one additional fixed root when \(n\) is odd. This is the usual separable specialization argument: Hensel lifting at \(t=0\) realizes the Hermite splitting group as a local decomposition subgroup; making the rational parameter change can only decrease the generic group.

For odd \(n\ge3\), the stabilizer of the extra fixed point contains a group transitive on all other roots. Transitivity of the full group makes it doubly transitive. It also contains a transposition. A primitive permutation group containing a transposition is \(S_n\): the graph of all conjugates of that transposition has components forming blocks, so it is connected, and its edge transpositions generate \(S_n\).

For even \(n=2m\ge4\), any nontrivial block system must be the Hermite pair partition. Indeed the individual pair flips cannot move entire blocks of size greater than one, so each block is a union of Hermite pairs; the full \(S_m\) on the pairs leaves only singleton pair blocks or the whole set.

Suppose this pair partition were invariant. At infinity, the Hensel expansions have the form
\[
\alpha=A+h/t+O(1),\qquad A=2/t^2,
\]
where \(h\) ranges over the distinct Hermite roots and paired roots have opposite \(h\). Thus for paired roots \(\alpha,\alpha^*\),
\[
y=\alpha+\alpha^*-2A
\]
and all its group conjugates are bounded at this place. They are integral over \(\mathbb Q[A]\), since the original polynomial is monic. The coefficients of the minimal polynomial of \(y\) consequently lie in \(\mathbb Q[A]\) and are bounded at infinity, so they are rational constants.

At \(A=0\), the polynomial is \(Y^{\underline n}\), with distinct rational roots. Hensel lifting embeds its splitting field in \(\mathbb Q((A))\), whose elements algebraic over \(\mathbb Q\) are rational. Hence \(y\in\mathbb Q\). Transitivity forces one common pair sum \(2A+c\), and the sum of all roots gives \(c=n-1\).

This would make all roots opposite after centering at \(A+(n-1)/2\). Their third centered power sum would be zero. However, the tridiagonal characteristic matrix of \(\mathcal C_n\) has diagonal \(A+j\), \(0\le j<n\), and neighboring off-diagonal products \(jA\), \(1\le j<n\). Centering its diagonal gives
\[
\operatorname{tr}(J-(A+(n-1)/2)I)^3
=3A\sum_{j=1}^{n-1}j(2j-n)
=\frac12 A n(n-1)(n-2)\ne0.
\]
This contradiction proves primitivity, and the transposition gives \(S_n\). For \(n=2\), the discriminant \(4A+1\) proves the same assertion directly; \(n=1\) is immediate.

The rational split fiber at \(A=0\) also proves that the splitting field has constant field exactly \(\mathbb Q\). Thus its geometric group over \(\overline{\mathbb Q}(A)\), and hence over \(\mathbb C(A)\), equals its arithmetic group:
\[
\boxed{\operatorname{Gal}_Y(\mathcal C_n(Y;A)/\mathbb C(A))=S_n.}
\tag{6}
\]

## 4. The infinity ramification in this orientation

The generating function of (5) is
\[
\sum_{n\ge0}\mathcal C_n(Y;A)\frac{t^n}{n!}=e^{-At}(1+t)^Y.
\]
Set \(A=z^2\), \(Y=z^2+zR\), and replace \(t\) by \(t/z\). The right side is
\[
\exp\!\left(-zt+(z^2+zR)\log(1+t/z)\right)
=\exp\!\left(Rt-\frac{t^2}{2}+O(z^{-1})\right).
\]
Therefore
\[
z^{-n}\mathcal C_n(z^2+zR;z^2)\longrightarrow\operatorname{He}_n(R).
\tag{7}
\]
The Hermite roots are simple, as follows from the three-term recurrence and derivative identity. Simple-root lifting constructs every branch as
\[
Y=z^2+\rho z+c_0+c_1z^{-1}+\cdots.
\]
The splitting field at infinity thus embeds into \(\mathbb C((A^{-1/2}))\), and its ramification index divides two. It equals two for \(n\ge2\), since at least one Hermite root \(\rho\) is nonzero. The upper bound suffices for the next step.

## 5. Applying polynomial base change and settling the exception

For \(n\ge3\), (6) and (7) satisfy the base-change lemma with \(e=2<n\). Therefore
\[
\mathcal C_n(T;G(X))
\]
is irreducible in \(\mathbb C(X)[T]\). The finite sum gives the exact identity
\[
\mathcal C_n(\alpha+n;Y)=n!L_n^{(\alpha)}(Y).
\tag{8}
\]
Replace \(T\) by \(\alpha+n\). Since the polynomial is monic in \(T\), Gauss's lemma makes it irreducible in \(\mathbb C[X,\alpha]\). Localization at the nonzero polynomials in \(\alpha\) preserves irreducibility, because its positive \(X\)-degree prevents it from becoming a unit. This proves the theorem for every \(n\ge3\). The case \(n=1\) is \(\alpha+1-G(X)\), handled by its linear dependence on \(\alpha\).

For \(n=2\),
\[
2L_2^{(\alpha)}(G)=\alpha^2+(3-2G)\alpha+G^2-4G+2.
\]
Its discriminant as a quadratic in \(\alpha\) is \(4G+1\). A rational function square in \(\mathbb C(X)\) that is a polynomial is a polynomial square, by unique factorization. Thus the precise obstruction is the one stated, and (1) is the complete factorization. Each factor in (1) is linear in \(\alpha\), with nonzero constant leading coefficient. Since \(\deg H=\tfrac12\deg G<\deg G\), each factor also has positive \(X\)-degree \(\deg G\), so neither becomes a unit upon localization in \(\alpha\). Applying Gauss's lemma in the reverse variable order proves both factors irreducible over \(\mathbb C(\alpha)\). Their distinctness follows from \(H\ne0\), since \(G\) is nonconstant. The same quadratic argument over \(\mathbb Q\) gives the rational square criterion. This finishes every case.

## Exact finite verification

The only finite data used in the signed Hermite argument are independently checked by `verify_hermite_input.py`, which uses the Python standard library only. It reconstructs the two small polynomials directly from (4), verifies their modular roots and quadratic characters, checks all 24 rows represented by the finite prime-choice ranges, and recomputes the two discriminants from their Sylvester determinants with exact fraction-free elimination. The replay passed with two finite-field certificates and two exact discriminants.

```text
python verify_hermite_input.py
```

The verifier writes `hermite_input_verification.json`. No numerical approximation or external factorization oracle enters these finite checks.

## Sources and attribution

The all-polynomial composition theorem is derived here. The Charlier group argument reproduces and independently checks the Atlas's Hermite-limit and centered-trace proof; its inputs and finite exceptions are fully supplied above. No claim of historical priority is made.

1. NIST DLMF §18.5, generalized Laguerre finite sum, and §§18.20, 18.23, Charlier finite sum and generating function: https://dlmf.nist.gov/18.5 ; https://dlmf.nist.gov/18.20 ; https://dlmf.nist.gov/18.23 .
2. S. Laishram, *On the Galois groups of generalized Laguerre polynomials*, Hardy–Ramanujan Journal **37** (2014), 8–12, Theorem 1.1. The parameters \(\pm1/2\) have full symmetric group in every degree and are outside all listed exceptions. https://hrj.episciences.org/1317 ; author PDF https://www.isid.ac.in/~shanta/PAPERS/Gal-SL.pdf .
3. J. Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy **28** (1952), 177–181. https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf .
4. J. Cullinan and F. Hajir, *Primes of prescribed congruence class in short intervals*, Integers **12** (2012), A56, 4 pp. Published p. 2 states the proved modulo-four consequence used above for every \(x\ge7\); Theorem 1 and its finite prime bounds imply it. https://math.colgate.edu/~integers/m56/m56.pdf ; author preprint https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf .
5. Atlas, Charlier argument: https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/special.html#proof-special--charlier-meixner-and-gegenbauer-polynomials-with-indeterminate-parameters . Constant-field argument: https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/round2-orthogonal.html#proof-round2-orthogonal--geometric-groups-of-generic-askey-families . Signed Hermite input: https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/hermite.html .


\clearpage

# Every fixed rational composition of generic Jacobi polynomials

## 1. Complete theorem

Let \(\alpha,\beta\) be algebraically independent over \(\mathbb C\), and let \(G=U/V\) be any nonconstant rational function in \(\mathbb C(X)\), with coprime \(U,V\) and \(D=\max(\deg U,\deg V)\). For every \(n\ge1\),
\[
V(X)^nP_n^{(\alpha,\beta)}(G(X))
\tag{1}
\]
is irreducible over \(\mathbb C(\alpha,\beta)\), of degree exactly \(nD\). Thus the same holds over \(\mathbb Q(\alpha,\beta)\) when \(G\) has rational coefficients. Every degree and every fixed rational map are covered, including every power substitution.

The standard defining formula is
\[
n!P_n^{(\alpha,\beta)}(x)
=(\alpha+1)_n\,{}_2F_1\left(-n,n+\alpha+\beta+1;\alpha+1;\frac{1-x}{2}\right).
\tag{2}
\]
See NIST DLMF 18.5.7: https://dlmf.nist.gov/18.5 . The following proof uses no generic-group classification. The parameters remain independent throughout.

## 2. A moving-branch lemma

Let \(k\) be algebraically closed of characteristic zero, let \(\Omega\) be an algebraically closed extension of \(k\), and let \(E/\Omega(Y)\) be a finite Galois extension unramified at every \(Y=c\) with \(c\in k\) and at \(Y=\infty\). For every nonconstant \(G\in k(X)\), embed \(\Omega(Y)\) into \(F=\Omega(X)\) by \(Y=G(X)\). Then
\[
E\cap F=\Omega(Y).
\tag{3}
\]
Consequently every transitive root action for \(E\) remains transitive after this pullback.

**Proof.** The branch values of \(G\) belong to \(k\cup\{\infty\}\). Put \(M=E\cap F\). At those branch values, \(M\) is unramified because \(E\) is. At every other point of the projective line over \(\Omega\), \(M\) is unramified because \(F\) is. Thus \(M/\Omega(Y)\) is everywhere unramified. If \(d=[M:\Omega(Y)]\) and \(g\) is the genus of the smooth projective curve with function field \(M\), Riemann--Hurwitz gives \(2g-2=-2d\). Since \(g\ge0\) and \(d\ge1\), we get \(d=1\). Because \(E/\Omega(Y)\) is Galois, restriction gives
\[
\operatorname{Gal}(EF/F)\cong\operatorname{Gal}(E/\Omega(Y)),
\]
with the same action on every root set. This proves the lemma.

The disjoint-branch-locus argument is a standard application of Riemann--Hurwitz; see, for example, S. Streeter, *Hilbert property for double conic bundles and del Pezzo varieties*, Math. Res. Lett. 28 (2021), 271--283, Lemma 2.8: https://purehost.bath.ac.uk/ws/files/220934569/MRL_28_01_A11.pdf . The family-specific work below is to prove that the parameter-oriented Jacobi cover is unramified at every constant spectral value, including infinity.

## 3. The normalized family and its irreducibility

Use independent \(A,C\) and put
\[
F_n(Y;A,C)=(A)_n{}_2F_1(-n,C;A;Y)
=\sum_{k=0}^n\frac{(-n)_k(C)_k}{k!}(A+k)_{n-k}Y^k.
\tag{4}
\]
Let \(\Omega\) be an algebraic closure of \(\mathbb C(C)\). Regard \(F_n\) as a monic degree-\(n\) polynomial in \(A\) over \(\Omega(Y)\).

As a polynomial in \(Y\) over \(\Omega[A]\), it is Eisenstein at \(A+n-1\). Every coefficient below degree \(n\) contains \(A+n-1\); its constant term \((A)_n\) contains that prime exactly once; and its \(Y\)-leading coefficient \((-1)^n(C)_n\) is a nonzero constant in \(\Omega\). Gauss's lemma therefore gives irreducibility in \(\Omega[A,Y]\), and then in \(A\) over \(\Omega(Y)\). Let \(E\) be its splitting field over \(\Omega(Y)\); the action on the \(n\) roots in \(A\) is transitive.

## 4. Every finite constant fiber is unramified

Let \(\Delta_n(Y,C)=\operatorname{disc}_A F_n(Y;A,C)\), a polynomial in \(Y,C\). At \(C=0\), every summand with \(k\ge1\) disappears, so
\[
F_n(Y;A,0)=(A)_n.
\]
Its \(n\) roots \(0,-1,\ldots,-n+1\) are distinct and independent of \(Y\). Consequently
\[
\Delta_n(Y,0)=\operatorname{disc}_A(A)_n\ne0.
\tag{5}
\]
For every fixed \(c\in\mathbb C\), the expression \(\Delta_n(c,C)\) is therefore a nonzero polynomial in \(C\), hence a nonzero element of \(\Omega\). The coefficients of the monic polynomial in \(A\) are integral at \(Y=c\), and its discriminant is a unit there. Its splitting extension \(E\) is unramified at \(Y=c\). This covers every finite constant \(c\) simultaneously.

## 5. Infinity is unramified

Set \(t=Y^{-1}\) and \(A=R/t\). The polynomial \(t^nF_n(t^{-1};R/t,C)\) is monic in \(R\) and has coefficients regular at \(t=0\). Its limiting polynomial is
\[
B_n(R;C)=\sum_{k=0}^n\frac{(-n)_k(C)_k}{k!}R^{n-k}
=n!L_n^{(-n-C)}(-R).
\tag{6}
\]
The identity follows by direct comparison of the finite Laguerre coefficients. Its constant term is \((-1)^n(C)_n\ne0\), so zero is not a root. The Laguerre equation
\[
zL''+(\eta+1-z)L'+nL=0
\tag{7}
\]
shows that every nonzero root is simple: a common zero of \(L,L'\) at a nonzero point would force all derivatives to vanish, by (7) and its successive derivatives. Thus \(B_n\) has \(n\) distinct nonzero roots in \(\Omega\).

The formal implicit-function theorem lifts those roots to \(n\) series \(R_i(t)\in\Omega[[t]]\). Every root in \(A\) is \(t^{-1}R_i(t)\in\Omega((t))\). Thus \(E\) is completely split, hence unramified, at \(Y=\infty\). The moving-branch lemma now applies.

## 6. Composition, content, and exact degree

For any nonconstant \(H=U/V\in\mathbb C(X)\) with coprime \(U,V\), that lemma shows \(F_n(H(X);A,C)\) remains irreducible as a polynomial in \(A\) over \(\Omega(X)\). Set
\[
\widetilde F(X,A)=V^nF_n(U/V;A,C)\in\Omega[X,A].
\]
Its \(A\)-leading coefficient is \(V^n\). At \(A=1-n\), it becomes
\[
\widetilde F(X,1-n)=(-1)^n(C)_nU^n.
\tag{8}
\]
Therefore every content factor would divide both \(U^n\) and \(V^n\); none exists. Gauss's lemma gives irreducibility in \(\Omega[X,A]\), and then in \(\Omega(A)[X]\). In particular it is irreducible over \(\mathbb C(A,C)\).

If \(\deg U>\deg V\), the \(k=n\) summand in (4) has \(X\)-degree \(n\deg U\), and all other summands have smaller degree. If \(\deg V\ge\deg U\), let \(c=H(\infty)\). The leading \(X\)-coefficient is a nonzero scalar times \(F_n(c;A,C)\), which is monic in \(A\) and cannot vanish identically. Thus the exact degree is \(n\deg H\) in every case.

Finally make the invertible change \(A=\alpha+1\), \(C=n+\alpha+\beta+1\), and use \(H=(1-G)/2\) in (2). This nonconstant affine change of the target preserves the rational-map degree, so \(\deg H=\deg G\). The assertion (1) follows for every \(n\) and every nonconstant fixed rational \(G\).

## 7. What the argument establishes

The possible branch values of the cover in \(A\) depend on the independent parameter \(C\), while any rational map with fixed complex coefficients has only constant branch values. The proof verifies their disjointness by a single split specialization \(C=0\) together with a simple-root calculation at infinity. This proves the rational-composition assertion without needing to identify the full Galois group.


\clearpage

# Universal rational compositions from denominator reversal

## 1. Scope and main result

Let the parameters of a named polynomial be algebraically independent, as in the generic-parameter entries of the Atlas. Let
\[
G(X)=U(X)/V(X)\in\mathbb C(X),\qquad \gcd(U,V)=1,
\qquad D=\max(\deg U,\deg V)>0.
\]
The rational map is fixed independently of the family parameters. For every positive degree \(n\), and every family in the following list, the polynomial obtained by clearing the variable denominator,
\[
V(X)^nF_n(G(X)),
\tag{1}
\]
is irreducible of degree exactly \(nD\) over the indicated generic parameter field over \(\mathbb C\):

* Meixner and Krawtchouk;
* Hahn and continuous Hahn;
* dual Hahn and continuous dual Hahn;
* Wilson and Racah, in their polynomial spectral coordinate \(Y\);
* q-Meixner and quantum q-Krawtchouk;
* q-Hahn and big q-Jacobi;
* affine q-Krawtchouk and big q-Laguerre;
* dual q-Hahn, in its polynomial spectral coordinate \(Y\).

Multiplying \(F_n\) by a nonzero parameter-only normalization has no effect on the statement. For q-families, one may take q transcendental, or fix any nonzero complex q which is not a root of unity, leaving the other displayed parameters independent. Thus the conclusion holds for every degree, every rational map, and every such q, without a degree cutoff. Over rational coefficients it also implies irreducibility over the corresponding rational parameter field.

This strengthens the ordinary generic irreducibility statements: the complete additional scope is arbitrary fixed rational composition, including every power substitution. It is not a statement about all numerical specializations of every parameter. No historical priority is asserted.

## 2. Three elementary templates

Let \(K\) be any characteristic-zero field. Let \(a,b,z\) be independent indeterminates; a further symbol \(d\), when used, belongs to \(K\). Fix \(n\ge1\), nonzero \(c_k\in K\), \(c_0=1\), and polynomials
\[
P_k(Y;a)\in K[a,Y],\quad P_0=1,\quad \deg_Y P_k=k.
\]
Assume also that for each \(j=0,\ldots,n-1\), the specialization \(P_k(Y;-j)\) still has degree k. The following three polynomials are considered:
\[
\mathcal A_n(Y)=\sum_{k=0}^n c_kP_k(Y;a)(a+k)_{n-k}z^k,
\tag{2}
\]
\[
\mathcal B_n(Y)=\sum_{k=0}^n c_kP_k(Y;a)(a+k)_{n-k}(b+k)_{n-k},
\tag{3}
\]
\[
\mathcal D_n(Y)=\sum_{k=0}^n c_kP_k(Y;a)(a+k)_{n-k}
(b+k)_{n-k}(d-b+k)_{n-k}.
\tag{4}
\]

**Template theorem.** For every nonconstant \(G=U/V\in K(X)\), with coprime U,V, the polynomial \(V^n\mathcal A_n(G)\), respectively \(V^n\mathcal B_n(G)\) or \(V^n\mathcal D_n(G)\), is irreducible over \(K(a,z)\), respectively \(K(a,b)\), and has degree \(n\deg G\).

### 2.1. Eisenstein argument

Work first over \(K(X)[a]\), at the prime
\[
\pi=a+n-1.
\]
For each k<n, \((a+k)_{n-k}\) has a simple zero at \(\pi=0\). The k=n term is nonzero there by the hypothesis on \(P_n\). Moreover \((a)_n\) has exactly one factor \(\pi\).

For (2), viewed as a polynomial in z, these are precisely the Eisenstein conditions: every coefficient below the leading one is divisible by \(\pi\), the constant term is divisible exactly once, and the leading coefficient is a unit. Thus \(\mathcal A_n(G)\) is irreducible over \(K(X,a)\) as a polynomial in z.

For (3), viewed as a polynomial in b, the degree is n and the leading coefficient is \((a)_n\). On setting \(a=1-n\), all terms except k=n disappear, leaving the nonzero constant \(c_nP_n(G;1-n)\), independent of b. Consequently the reciprocal polynomial
\[
T^n\mathcal B_n(G)\big|_{b=1/T}
\]
is Eisenstein at \(\pi\). It is irreducible; reciprocation gives irreducibility of \(\mathcal B_n(G)\) in b.

Exactly the same argument applies to (4), whose degree in b is 2n, whose leading coefficient is \((-1)^n(a)_n\), and whose specialization at \(a=1-n\) is again the nonzero constant \(c_nP_n(G;1-n)\). Its reciprocal of degree 2n is Eisenstein.

### 2.2. No hidden content after clearing the variable denominator

Set \(H=V^n\mathcal B_n(G)\), and regard H as a polynomial in b with coefficients in the UFD \(K[a,X]\). Its leading b-coefficient is \((a)_nV^n\). Hence any nonunit content factor must divide V or some \(a+j\), \(0\le j<n\).

No factor of V divides H: modulo such a factor, every k<n term vanishes, while the k=n term reduces to
\[
c_n\,\operatorname{lc}_Y(P_n)\,U^n\ne0.
\]
For \(a=-j\), every term k\(\le j\) vanishes. The first surviving term k=j+1 has b-degree n-j-1, strictly larger than all later terms, and nonzero coefficient. Therefore \(a+j\) does not divide H. H is primitive. Gauss's lemma converts the preceding Eisenstein irreducibility into irreducibility in \(K[a,b,X]\), and then in \(K(a,b)[X]\).

For (4), replace the b-degree n-j-1 by 2(n-j-1); the same proof works. For (2), the z-constant coefficient is \((a)_nV^n\), while the z-leading coefficient is \(c_nV^nP_n(G;a)\); these are coprime by the same argument. Gauss's lemma again applies.

### 2.3. Exact degree

If \(\deg U>\deg V\), the k=n term gives degree \(n\deg U\) and all k<n terms have smaller X-degree. If \(\deg V\ge\deg U\), let \(c=G(\infty)\in K\). The X-leading coefficient is a nonzero scalar multiple of \(\mathcal A_n(c)\), \(\mathcal B_n(c)\), or \(\mathcal D_n(c)\). The first has nonzero z-constant coefficient \((a)_n\); the other two have nonzero highest b-coefficient \((a)_n\), respectively \((-1)^n(a)_n\). None vanishes identically. Thus the degree is always exactly nD. This also proves that clearing V introduces no extra factor. The template theorem is complete.

## 3. Classical families: exact parameter identifications

We use
\[
{}_rF_s\!\left(\begin{matrix}-n,\ldots\\ a,b,\ldots\end{matrix};1\right)
=\sum_{k=0}^n\frac{(-n)_k\cdots}{(a)_k(b)_k\cdots k!}.
\]
Clearing each denominator Pochhammer symbol replaces it by \((a+k)_{n-k}\). In every case below \(c_k=(-n)_k/k!\), and all changes of independent parameters are invertible rational changes.

### 3.1. Meixner and Krawtchouk

The normalized family
\[
(a)_n\,{}_2F_1(-n,-Y;a;z)
\]
is template (2), with \(P_k=(-Y)_k\). It gives Meixner for
\[
a=\beta,\qquad z=1-c^{-1},
\]
and Krawtchouk for
\[
a=-N,\qquad z=p^{-1}.
\]
Here N is an independent parameter in the generic continuation, not a fixed integer cutoff. The parameter changes are birational, so (1) follows directly.

### 3.2. Hahn and continuous Hahn

For Hahn use
\[
{}_3F_2(-n,C,-Y;A,B;1),
\quad A=\alpha+1,\ B=-N,\ C=n+\alpha+\beta+1.
\]
Multiplication by \((A)_n(B)_n\) gives template (3), with denominator parameter a=A, reversal parameter b=B, and
\[
P_k=(C)_k(-Y)_k.
\]
C is independent of A,B. Its Pochhammer symbols are nonzero in the coefficient field.

For continuous Hahn, discard the nonzero scalar \(i^n/n!\), and use
\[
(A)_n(B)_n\,{}_3F_2(-n,C,a_0+iY;A,B;1),
\]
\[
A=a_0+c_0,\quad B=a_0+d_0,\quad
C=n+a_0+b_0+c_0+d_0-1.
\]
The four coordinates \(a_0,A,B,C\) are independent. Template (3) applies with \(P_k=(C)_k(a_0+iY)_k\).

### 3.3. Dual Hahn and continuous dual Hahn

For dual Hahn put
\[
T=\gamma+\delta+1,\quad A=\gamma+1,\quad B=-N,
\]
with polynomial lattice coordinate \(Y=x(x+T)\). The paired numerator products become
\[
(-x)_k(x+T)_k=
\prod_{j=0}^{k-1}\bigl(j(j+T)-Y\bigr).
\]
After multiplication by \((A)_n(B)_n\), this is template (3). A,B,T are independent.

For continuous dual Hahn put A=a_0+b_0, B=a_0+c_0. Its paired numerator products are
\[
(a_0+i\sqrt Y)_k(a_0-i\sqrt Y)_k
=\prod_{j=0}^{k-1}\bigl((a_0+j)^2+Y\bigr).
\]
The prefactor \((A)_n(B)_n\) again gives template (3). No square root is adjoined: the product is a polynomial in Y.

### 3.4. Wilson

Put \(\Sigma=a_0+b_0+c_0+d_0\). Wilson has the normalized finite sum
\[
\begin{aligned}
W_n(Y;a_0,b_0,c_0,d_0)
&=(a_0+b_0)_n(a_0+c_0)_n(a_0+d_0)_n\\
&\quad\times{}_4F_3\!\left(\begin{matrix}-n,n+\Sigma-1,\,
 a_0+i\sqrt Y,a_0-i\sqrt Y\\
 a_0+b_0,a_0+c_0,a_0+d_0
\end{matrix};1\right).
\end{aligned}
\]
Make the invertible change
\[
A=a_0+b_0,\quad B=a_0+c_0,\quad
D=(a_0+c_0)+(a_0+d_0).
\]
The remaining denominator is D-B, and the top parameter is
\[
C=n+A+D-2a_0-1,
\]
independent of B. The normalized Wilson polynomial is exactly template (4), with
\[
P_k(Y;A)=(n+A+D-2a_0-1)_k
\prod_{j=0}^{k-1}\bigl((a_0+j)^2+Y\bigr).
\]
At every A=-j, the leading Y-coefficient remains a nonzero polynomial in the independent D. All hypotheses hold.

### 3.5. Racah

Use the usual numerator parameters
\[
-n,\ n+\alpha+\beta+1,\ -x,\ x+\gamma+\delta+1
\]
and denominators \(\alpha+1,\beta+\delta+1,\gamma+1\). Set
\[
A=\alpha+1,\quad B=\gamma+1,\quad
T=\gamma+\delta+1,\quad
D=(\beta+\delta+1)+(\gamma+1).
\]
These are independent coordinates. The denominators are A,B,D-B, and the top numerator parameter is \(n+A+D-T-1\), independent of B. With \(Y=x(x+T)\), the normalized polynomial is template (4), with
\[
P_k(Y;A)=(n+A+D-T-1)_k
\prod_{j=0}^{k-1}\bigl(j(j+T)-Y\bigr).
\]
Again every required leading coefficient remains nonzero at A=-j. This proves the universal rational-composition assertion for Racah.

## 4. Basic hypergeometric versions

Let q be a nonzero element of K which is not a root of unity. Write
\[
(A;q)_r=\prod_{j=0}^{r-1}(1-Aq^j).
\]
Replace \((a+k)_{n-k}\) by \((Aq^k;q)_{n-k}\) in templates (2) and (3), and similarly replace \((b+k)_{n-k}\) by \((Bq^k;q)_{n-k}\). Assume \(P_k(Y;A)\) retains degree k when \(A=q^{-j}\), \(0\le j<n\).

Then the identical rational-composition conclusion holds. Indeed the Eisenstein prime is
\[
\pi=1-Aq^{n-1}.
\]
Every lower summand contains this prime, the k=n term is a unit, and \((A;q)_n\) contains \(\pi\) exactly once. For the two-denominator version, the highest B-coefficient is
\[
(-1)^nq^{n(n-1)/2}(A;q)_n,
\]
and reversal in B gives Eisenstein. The content proof uses the distinct primes \(1-Aq^j\); at \(A=q^{-j}\) the first surviving summand is k=j+1, of uniquely highest B-degree n-j-1. The exact-degree argument is unchanged.

The coefficient \(c_k=(q^{-n};q)_k/(q;q)_k\), possibly multiplied by \(q^k\), is nonzero for every k\(\le n\).

### 4.1. One denominator and a free argument

\[
(A;q)_n\,{}_2\phi_1(q^{-n},Y;A;q,z)
\]
is the first q-template, with \(P_k=(Y;q)_k\). It gives:

| Family | A | z |
|---|---|---|
| q-Meixner | bq | \(-q^{n+1}/c\) |
| quantum q-Krawtchouk | cutoff B=\(q^{-N}\) | \(pq^{n+1}\) |

Each change from the original free parameter to z is birational.

### 4.2. Two denominator parameters

The common normalized form
\[
(A;q)_n(B;q)_n\,
{}_3\phi_2(q^{-n},C,Y;A,B;q,q)
\]
is the second q-template, with \(P_k=(C;q)_k(Y;q)_k\). This gives:

| Family | A | B | C |
|---|---|---|---|
| q-Hahn | \(\alpha q\) | independent cutoff \(q^{-N}\) | \(\alpha\beta q^{n+1}\) |
| big q-Jacobi | aq | cq | \(abq^{n+1}\) |
| affine q-Krawtchouk | pq | independent cutoff \(q^{-N}\) | 0 |
| big q-Laguerre | aq | bq | 0 |

In the first two rows C is an independent coordinate after an invertible rational parameter change; in the last two rows \((0;q)_k=1\).

For dual q-Hahn, use the polynomial lattice coordinate
\[
Y=q^{-x}+\gamma\delta q^{x+1},\quad
T=\gamma\delta q,\quad A=\gamma q,\quad B=q^{-N}.
\]
The paired numerator product is
\[
(q^{-x};q)_k(\gamma\delta q^{x+1};q)_k
=\prod_{j=0}^{k-1}(1-Yq^j+Tq^{2j}).
\]
A,B,T are independent. This is the same second q-template with the displayed product as \(P_k\).

These parameter identifications settle every listed family, every n, and every fixed nonconstant rational G.

## 5. Primary sources for the definitions

The proofs above are direct algebraic arguments. Standard definitions and normalizations can be checked in:

* NIST DLMF §18.20(ii), especially 18.20.5–18.20.10, for Hahn, Krawtchouk, Meixner and continuous Hahn: https://dlmf.nist.gov/18.20 .
* NIST DLMF §§18.25–18.26, for Wilson, Racah, continuous dual Hahn and dual Hahn: https://dlmf.nist.gov/18.25 and https://dlmf.nist.gov/18.26 .
* NIST DLMF §18.27, especially 18.27.3 and 18.27.5, for q-Hahn and big q-Jacobi: https://dlmf.nist.gov/18.27 .
* R. Koekoek and R. F. Swarttouw, *The Askey-scheme of hypergeometric orthogonal polynomials and its q-analogue*, report 98-17, §§3.6, 3.7, 3.11, 3.13, 3.14 and 3.16, for the remaining basic hypergeometric definitions: https://arxiv.org/pdf/math/9602214 .

Reversing a variable and applying Eisenstein is classical. A closely related general formulation is J. Gutiérrez and J. Jiménez Urroz, *On some classes of irreducible polynomials*, J. Symbolic Comput. 105 (2021), 64--70, §2, Proposition 1: https://arxiv.org/pdf/1903.08441 . The proof above includes the required content checks and exact parameter identifications for the named families; the quadratic descent in Section 6 is checked separately.

The cutoff symbols N or \(q^{-N}\) in this theorem are the generic independent continuations used by the Atlas. Fixing an integer cutoff is a separate specialization and is not asserted here.

## 6. Continuous dual q-Hahn, Askey–Wilson, and q-Racah

Write d_G=\(\deg G\) in this section; the capital D below denotes an independent family parameter. The same conclusion holds for these three additional families, again for every fixed q\(\ne0\) which is not a root of unity, as well as for transcendental q. This extends the list in §1 to eighteen named families.

### 6.1. Continuous dual q-Hahn

Its defining terminating series, apart from the nonzero scalar \(a_0^{-n}\), is
\[
(A;q)_n(B;q)_n\,
{}_3\phi_2(q^{-n},a_0e^{i\theta},a_0e^{-i\theta};A,B;q,q),
\]
where A=\(a_0b_0\), B=\(a_0c_0\), and Y=\(\cos\theta\). In polynomial form the paired numerator is
\[
P_k(Y)=\prod_{j=0}^{k-1}(1-2a_0Yq^j+a_0^2q^{2j}).
\]
The independent coordinates are \(a_0,A,B\). The second q-template therefore proves the assertion directly.

### 6.2. A quadratic descent lemma

Let K have characteristic zero, let D be an element of K which is not a square, and let A,Z be independent. Put
\[
L=K(A,B),\qquad Z=B+D/B,
\]
so that \(L/K(A,Z)\) is quadratic with discriminant
\[
\Delta=Z^2-4D.
\]
Suppose \(f(X)\in K(A,Z)[X]\) is irreducible and has full degree, with coefficients regular and leading coefficient a unit at the discrete valuation associated with \(\Delta\). Suppose its reduction modulo \(\Delta\) is squarefree. Then f remains irreducible over L.

Indeed the splitting field E of f is unramified at \(\Delta\): after making f monic, its discriminant is a unit, so the algebra generated by its roots, and its splitting extension, are unramified there. The extension \(L/K(A,Z)\), obtained by adjoining \(\sqrt\Delta\), is ramified there because \(v_\Delta(\Delta)=1\). Thus L cannot be contained in E. Since L has degree two, \(E\cap L=K(A,Z)\). The Galois restriction map shows that the splitting group, and in particular its transitivity on the roots of f, is unchanged under this quadratic base extension. This proves the lemma.

In applications D is an independent parameter, so it is not a square in the remaining rational function field.

### 6.3. A q-template with reciprocal denominator parameters

Consider
\[
\mathcal E_n(Y)=\sum_{k=0}^n c_k P_k(Y;A)
(Aq^k;q)_{n-k}(Bq^k;q)_{n-k}(Dq^k/B;q)_{n-k},
\tag{5}
\]
where the \(P_k\) are independent of B and have degree k in Y. Write Z=\(B+D/B\). Then
\[
(Bq^k;q)_{n-k}(Dq^k/B;q)_{n-k}
=\prod_{j=k}^{n-1}(1-Zq^j+Dq^{2j}).
\tag{6}
\]
Thus (5) is a degree-n polynomial in Z. Its leading Z-coefficient is the nonzero scalar
\[
(-1)^nq^{n(n-1)/2}(A;q)_n.
\]
At \(A=q^{1-n}\), every k<n term disappears and the remaining term is \(c_nP_n(Y;q^{1-n})\), independent of Z. Reversal in Z is therefore Eisenstein at \(1-Aq^{n-1}\). The content and exact-degree proof of §2 works verbatim, with highest Z-degree n-j-1 at \(A=q^{-j}\). Hence every rational composition is irreducible over the parameter subfield using Z in place of B.

To pass to B, it is enough to verify squarefree reduction on \(\Delta=Z^2-4D\). It is enough in turn to find one regular A-specialization for which the polynomial has full degree and is squarefree on that divisor. The specialization \(A=q^{1-n}\) will do in both named applications below.

### 6.4. Askey–Wilson

Use independent original parameters \(a_0,b_0,c_0,d_0\), and set
\[
A=a_0b_0,\quad B=a_0c_0,\quad D=(a_0c_0)(a_0d_0).
\]
The denominator parameters are A,B,D/B; the additional numerator is
\[
C=a_0b_0c_0d_0q^{n-1}=ADq^{n-1}/a_0^2.
\]
Apart from the nonzero scalar \(a_0^{-n}\), the standard Askey–Wilson finite sum is (5), with
\[
c_k=(q^{-n};q)_kq^k/(q;q)_k,
\]
\[
P_k(Y;A)=(ADq^{n-1}/a_0^2;q)_k
\prod_{j=0}^{k-1}(1-2a_0Yq^j+a_0^2q^{2j}).
\]
Its degree-k leading coefficient remains nonzero when A=\(q^{-j}\), because D is independent. The q-template gives irreducibility over
\(\mathbb C(q,a_0,D,A,Z)\), or the analogous field with fixed q.

At \(A=q^{1-n}\), the polynomial becomes a nonzero parameter scalar times
\[
\prod_{j=0}^{n-1}(Y-y_j(a_0)),\qquad
 y_j(a_0)=\frac{a_0q^j+a_0^{-1}q^{-j}}2.
\tag{7}
\]
These n rational functions are distinct and nonconstant in the independent \(a_0\). For a fixed nonconstant rational G, each equation \(G(X)=y_j(a_0)\) has d_G distinct roots generically, because a rational map has only finitely many critical values, whereas \(y_j(a_0)\) is nonconstant. Different j give disjoint roots. The cleared polynomial therefore has degree n d_G and is squarefree. It is independent of Z, so the same remains true after setting \(\Delta=0\). Consequently its generic discriminant is a unit at \(\Delta\), and the quadratic descent lemma applies.

The coordinates \(a_0,A,B,D\) are a birational reparametrization of the original four independent parameters. Thus every fixed rational composition of generic Askey–Wilson is irreducible, even with q fixed to any nonzero non-root of unity.

### 6.5. q-Racah

For q-Racah set
\[
A=\alpha q,\quad B=\gamma q,\quad
T=\gamma\delta q,\quad D=(\gamma q)(\beta\delta q).
\]
The original parameters are recovered rationally by
\[
\alpha=A/q,\quad\gamma=B/q,\quad
\delta=T/B,\quad\beta=D/(Tq),
\]
so A,B,T,D are independent. The denominator parameters are A,B,D/B, and the additional numerator is
\[
\alpha\beta q^{n+1}=ADq^{n-1}/T.
\]
In the polynomial spectral coordinate \(Y=q^{-x}+Tq^x\), take
\[
P_k(Y;A)=(ADq^{n-1}/T;q)_k
\prod_{j=0}^{k-1}(1-Yq^j+Tq^{2j}).
\]
The same q-template gives irreducibility over the Z-subfield.

At \(A=q^{1-n}\), the spectral roots are
\[
y_j(T)=q^{-j}+Tq^j,\quad 0\le j<n.
\tag{8}
\]
They are distinct nonconstant affine functions of T. Exactly the argument after (7) shows that every fixed rational composition has a full-degree squarefree specialization, independent of Z, on the divisor \(Z^2-4D=0\). Quadratic descent gives irreducibility over the original parameter field.

For the definitions used in this section see NIST DLMF §18.28 and Koekoek–Swarttouw §§3.1–3.3: https://dlmf.nist.gov/18.28 and https://arxiv.org/pdf/math/9602214 .

## 7. Continuous q-Hahn: an independent angular parameter

This adds a nineteenth named family to the fixed-q rational-composition theorem. Let a,b,c,d,z be independent and write z=e^{iφ} only as notation for the angular multiplier. Koekoek–Swarttouw §3.4 defines continuous q-Hahn in the polynomial argument x=cos(θ+φ). Its terminating series is precisely Askey–Wilson with parameters
\[
u=az,\qquad v=bz,\qquad w=c/z,\qquad t=d/z,
\tag{9}
\]
and with that same polynomial argument x. Indeed its denominator parameters are ab z², ac, ad, its paired numerator parameters are a e^{i(θ+2φ)}, a e^{−iθ}, and its remaining numerator parameter is abcd q^{n−1}, exactly as obtained from (9).

The change (a,b,c,d,z)↔(u,v,w,t,z) is invertible and rational. Consequently the full parameter field is a purely transcendental extension, by z, of the Askey–Wilson parameter field. An irreducible polynomial remains irreducible on adjoining an independent indeterminate. The Askey–Wilson theorem of §6.4 therefore gives every fixed rational composition of continuous q-Hahn, in every positive degree, for transcendental q or for every fixed nonzero q which is not a root of unity.

Source: Koekoek–Swarttouw, equations (3.4.1) and (3.1.1), https://arxiv.org/pdf/math/9602214 .


\clearpage

# Every fixed rational composition of five generic Askey–Wilson families

## Theorem

Let \(G(X)=A(X)/B(X)\in\mathbb C(X)\) be any fixed nonconstant rational function in lowest terms, and let \(D=\max(\deg A,\deg B)\). Its coefficients are constants, independent of all polynomial-family parameters.

For every \(n\ge1\), let \(F_n(T)\) be a monic normalization of any of these five named families in its standard polynomial argument:

1. continuous big \(q\)-Hermite, with independent \(a,q\);
2. Al-Salam–Chihara, with independent \(a,b,q\);
3. continuous dual \(q\)-Hahn, with independent \(a,b,c,q\);
4. Askey–Wilson, with independent \(a,b,c,d,q\);
5. q-Meixner–Pollaczek, with independent \(a,z,q\), where z is the angular multiplier.

Then

\[
\boxed{B(X)^nF_n(G(X))\text{ is irreducible over the corresponding function field over }\mathbb C.}
\tag{1}
\]

Its degree in \(X\) is exactly \(nD\). If \(G\in\mathbb Q(X)\), it is also irreducible over the corresponding rational function field over \(\mathbb Q\).

In particular, every power substitution \(F_n(X^u)\), \(n,u\ge1\), is irreducible. There are no exceptional degrees, power exponents, or rational maps in the stated scope.

The Atlas already establishes ordinary generic irreducibility for these families. The complete rational-composition assertion is the extension supplied here. Fixed numerical specializations of the independent family parameters are outside the assertion.

## 1. A general linear-parameter principle

Let \(U,V\in\mathbb C[T]\) be coprime, with \(\deg U=n\), \(\deg V<n\), and let \(a\) be transcendental. For any nonconstant rational \(G=A/B\), the reduced numerator of

\[
U(G)-aV(G)
\]

is irreducible over \(\mathbb C(a)\).

Indeed, the rational function \(U/V\) has degree \(n\), so \((U/V)\circ G\) has degree \(nD\). Write that composite in lowest terms as \(P/Q\). Then \(P-aQ\) is linear in \(a\) and has coprime coefficients in \(\mathbb C[X]\). It is irreducible over \(\mathbb C(X)\) as a polynomial in \(a\); Gauss's lemma makes it irreducible in \(\mathbb C[X,a]\), and hence in \(\mathbb C(a)[X]\). Its degree in \(X\) is \(nD\).

We use the special case \(U(T)=U_n(T/2)\), \(V(T)=U_{n-1}(T/2)\), where \(U_j\) denotes Chebyshev's polynomial of the second kind. Consecutive polynomials are coprime by

\[
U_n(T/2)=T U_{n-1}(T/2)-U_{n-2}(T/2),\quad U_0=1.
\tag{2}
\]

More explicitly, put

\[
\mathcal U_j(A,B)=B^jU_j(A/(2B)).
\]

Then the degree-\(nD\) irreducible numerator is

\[
\mathcal U_n(A,B)-aB\mathcal U_{n-1}(A,B).
\tag{3}
\]

The two coefficients in (3) are coprime. At a zero of \(B\), the first is \(A^n\ne0\); away from zeros of \(B\), coprimality follows from (2). There is no degree loss at infinity: if \(G(\infty)\) is finite, \(U_n(G(\infty)/2)\) and \(U_{n-1}(G(\infty)/2)\) cannot both vanish; if \(G\) has a pole there, the leading term of \(U_n\) gives degree \(nD\).

## 2. The continuous big q-Hermite fiber at q=0

In the monic variable normalization

\[
P_n(T;a,q)=H_n(T/2;a\mid q),
\]

the standard recurrence is

\[
P_0=1,\quad P_1=T-a,\quad
P_{j+1}=(T-aq^j)P_j-(1-q^j)P_{j-1}.
\tag{4}
\]

Its coefficients lie in \(\mathbb C[a,q]\). At \(q=0\), recurrence (4) gives exactly

\[
P_n(T;a,0)=U_n(T/2)-aU_{n-1}(T/2).
\tag{5}
\]

After the substitution \(T=G(X)\) and multiplication by \(B^n\), (5) becomes (3), irreducible of degree \(nD\).

The leading coefficient in \(X\) of \(B^nP_n(G)\) is a unit in the local ring \(\mathbb C(a)[q]_{(q)}\), because its reduction is the nonzero leading coefficient in (3). Divide by it to make the polynomial monic. A factorization over \(\mathbb C(a,q)\) would give monic factors with coefficients integral over this integrally closed local ring, hence lying in the ring. Specializing \(q=0\) preserves both positive factor degrees, contradicting the irreducibility of (3). This proves (1) for continuous big \(q\)-Hermite.

The standard argument is \(T/2\), but since \(2G\) is again an arbitrary fixed nonconstant rational map, the assertion holds without a variable-normalization restriction.

## 3. Three regular parameter specializations

The standard finite-series definitions give the exact specialization chain

\[
\begin{aligned}
p_n(T;a,b,c,0\mid q)&=p_n(T;a,b,c\mid q),\\
p_n(T;a,b,0\mid q)&=Q_n(T;a,b\mid q),\\
Q_n(T;a,0\mid q)&=H_n(T;a\mid q).
\end{aligned}
\tag{6}
\]

These are, respectively, Askey–Wilson to continuous dual \(q\)-Hahn, to Al-Salam–Chihara, to continuous big \(q\)-Hermite. The variable is unchanged.

The leading coefficients have nonzero limits in every specialization, so the monic normalizations specialize regularly. This can also be checked directly in the terminating hypergeometric sums: the prefactors cancel the finite denominator Pochhammer symbols, leaving coefficients regular at each zero parameter; the remaining denominators depend only on the nonzero generic parameters and on \(q\). The Askey–Wilson leading factor \((abcdq^{n-1};q)_n\) becomes one when \(d=0\).

Apply the monic specialization argument from Section 2 successively to (6), after the fixed substitution \(T=G(X)\). The known irreducible special fiber has degree \(nD\), so the leading coefficient remains a unit at each stage. This proves (1) for the first four families; Section 5 handles q-Meixner–Pollaczek.

## 4. Why clearing denominators introduces no factor

For every family, \(F_n\) is monic. If \(B(x_0)=0\), then \(A(x_0)\ne0\), and

\[
\left.B^nF_n(A/B)\right|_{X=x_0}=A(x_0)^n\ne0.
\]

Thus the cleared numerator is coprime to \(B\), so (1) is exactly the reduced numerator, up to a scalar. No denominator factor is included in the theorem.

## Primary sources

- Koekoek–Swarttouw, *The Askey-scheme of hypergeometric orthogonal polynomials and its q-analogue*, author's report https://arxiv.org/pdf/math/9602214. Section 3.18, especially recurrence (3.18.4), gives (4). Sections 3.1, 3.3, 3.8, 3.18 give the finite series; Chapter 4 gives the exact specializations, beginning with §4.1.
- NIST DLMF §18.28(ii)–(iii), Askey–Wilson and Al-Salam–Chihara definitions: https://dlmf.nist.gov/18.28.


The linear-parameter and specialization arguments above constitute the complete proof. No deep irreducibility theorem is needed for the first four families. The fifth uses the elementary quadratic descent described next.

## 5. q-Meixner–Pollaczek and its angular multiplier

Here q is transcendental. The universal rational-composition assertion in this section is made over C(q,a,z), with a,z,q independent; no fixed-q extension is asserted here.

The standard definition in Koekoek–Swarttouw (3.9.1) gives
\[
(q;q)_n P_n(x;a,z\mid q)=Q_n(x;az,a/z\mid q),
\tag{7}
\]
where Q_n is Al-Salam–Chihara, z=e^{iφ}, and the standard polynomial argument on both sides is x=cos(θ+φ). To check (7), put u=az, v=a/z in the Al-Salam–Chihara terminating series. Its denominator uv becomes a², and its paired numerator factors become a e^{i(θ+2φ)} and a e^{−iθ}, precisely the q-Meixner–Pollaczek definition. The prefactors differ by (q;q)_n as displayed.

Let K=C(q,u,v), with u,v independent. By the theorem already proved, the monic normalization of
\[
B(X)^nQ_n(G(X);u,v\mid q)
\]
is irreducible over K. Let E be its splitting field. The extension
\[
K\subset L=\mathbb C(q,a,z),\qquad u=az,\quad v=a/z,
\]
is quadratic: L=K(√(uv)), with a=√(uv) and z=u/a. It is ramified at the discrete valuation v=0, because uv has valuation one there.

The polynomial's splitting field E is unramified at v=0. In fact the Al-Salam–Chihara monic recurrence is regular at v=0, and that specialization gives continuous big q-Hermite. After the fixed rational composition G, the specialization is irreducible of full degree nD by Section 2, hence squarefree in characteristic zero. The X-leading coefficient is therefore a unit at v=0. After monic normalization, the discriminant is a unit as well; the splitting extension is unramified.

It follows that L cannot be contained in E. Since [L:K]=2, E∩L=K, so the Galois action remains transitive after passing to L. This proves irreducibility over C(q,a,z) and, via (7), proves the universal rational-composition theorem for q-Meixner–Pollaczek in its stated angular-parameter field.

The qualification that q is transcendental is explicit and essential to the proof used here. Source for the exact normalization: Koekoek–Swarttouw §3.9, equation (3.9.1), https://arxiv.org/pdf/math/9602214 .


\clearpage

# Exact index of the 23 rational-composition families

For every \(n\ge1\) and every fixed nonconstant \(G=U/V\in\mathbb C(X)\), with \(\gcd(U,V)=1\), the cleared polynomial \(V^nF_n(G)\) is irreducible of degree \(n\max(\deg U,\deg V)\) over the listed parameter field. A nonzero normalization depending only on the parameters does not affect the assertion.

All displayed parameters are algebraically independent, except when \(q\) is explicitly fixed. The coefficients of \(G\) are independent of all family parameters. The exact count is **nine classical families, eleven basic families allowing fixed non-root-of-unity q, and three further basic families with q transcendental**.

## Nine classical families

| Family | Parameter field | Polynomial coordinate |
|---|---|---|
| Meixner | \(\mathbb C(\beta,c)\) | \(Y=x\) |
| Krawtchouk | \(\mathbb C(p,N)\) | \(Y=x\) |
| Hahn | \(\mathbb C(\alpha,\beta,N)\) | \(Y=x\) |
| Continuous Hahn | \(\mathbb C(a,b,c,d)\) | \(Y=x\) |
| Dual Hahn | \(\mathbb C(\gamma,\delta,N)\) | \(Y=x(x+\gamma+\delta+1)\) |
| Continuous dual Hahn | \(\mathbb C(a,b,c)\) | \(Y=x^2\) |
| Wilson | \(\mathbb C(a,b,c,d)\) | \(Y=x^2\) |
| Racah | \(\mathbb C(\alpha,\beta,\gamma,\delta)\) | \(Y=x(x+\gamma+\delta+1)\) |
| Jacobi | \(\mathbb C(\alpha,\beta)\) | \(Y=x\) |

## Eleven basic families with the fixed-q extension

| Family | Parameter field | Polynomial coordinate |
|---|---|---|
| q-Meixner | \(\mathbb C(q,b,c)\) | \(Y=q^{-x}\) |
| Quantum q-Krawtchouk | \(\mathbb C(q,p,B)\) | \(Y=q^{-x}\) |
| q-Hahn | \(\mathbb C(q,\alpha,\beta,B)\) | \(Y=q^{-x}\) |
| Big q-Jacobi | \(\mathbb C(q,a,b,c)\) | \(Y=x\) |
| Affine q-Krawtchouk | \(\mathbb C(q,p,B)\) | \(Y=q^{-x}\) |
| Big q-Laguerre | \(\mathbb C(q,a,b)\) | \(Y=x\) |
| Dual q-Hahn | \(\mathbb C(q,\gamma,\delta,B)\) | \(Y=q^{-x}+\gamma\delta q^{x+1}\) |
| Continuous dual q-Hahn | \(\mathbb C(q,a,b,c)\) | \(Y=x=\cos\theta\) |
| Askey-Wilson | \(\mathbb C(q,a,b,c,d)\) | \(Y=x=\cos\theta\) |
| q-Racah | \(\mathbb C(q,\alpha,\beta,\gamma,\delta)\) | \(Y=q^{-x}+\gamma\delta q^{x+1}\) |
| Continuous q-Hahn | \(\mathbb C(q,a,b,c,d,z)\) | \(Y=x=\cos(\theta+\phi)\) |

## Three further families with transcendental q

| Family | Parameter field | Polynomial coordinate |
|---|---|---|
| Continuous big q-Hermite | \(\mathbb C(q,a)\) | \(Y=x=\cos\theta\) |
| Al-Salam-Chihara | \(\mathbb C(q,a,b)\) | \(Y=x=\cos\theta\) |
| q-Meixner-Pollaczek | \(\mathbb C(q,a,z)\) | \(Y=x=\cos(\theta+\phi)\) |

For fixed q, omit q from the displayed field. The cutoff coordinates N or B=q^(-N) remain independent generic parameters in this table. The separate fixed-shape Meixner/Krawtchouk theorem handles fixed numerical shapes/cutoffs under polynomial composition. The Newton-basis theorem further proves arbitrary rational composition for Hahn and q-Hahn at every fixed integer cutoff N and every degree from 1 to N, over C(alpha,beta); q-Hahn permits every fixed nonzero q that is not a root of unity. These extensions do not add to the named-family count.

The Charlier, Laguerre, q-Hermite parity-residual, Rogers-Szego, and Stieltjes-Wigert power/classification results belong to separate theorems and are not included in this 23-family rational-composition total.


The angular multiplier z is an independent parameter. The nineteen denominator-template families are proved in that chapter; Jacobi has its own moving-branch proof; the three final rows are proved in the q-degeneration chapter. The later Newton-basis chapter strengthens the Hahn and q-Hahn rows to every fixed integer cutoff N and every degree from 1 to N, with their two shape parameters generic; q-Hahn also allows every fixed nonzero q that is not a root of unity. These are stronger scopes within the same twenty-three named families. Exact Atlas identifiers and proof sections are in the JSON index supplied in the archive.


\clearpage

# Every fixed Meixner shape and Krawtchouk cutoff under polynomial composition

## 1. A complete polynomial-family theorem

For n\(\ge0\), a fixed complex number a, and an indeterminate p, define
\[
Q_n(Y;p;a)=\sum_{k=0}^n\binom nk
Y^{\underline k}(a+k)_{n-k}p^{n-k},
\qquad Q_0=1.
\tag{1}
\]
Here \(Y^{\underline k}=Y(Y-1)\cdots(Y-k+1)\) and \((a)_k=a(a+1)\cdots(a+k-1)\).

Let \(G\in\mathbb C[X]\) be any nonconstant polynomial, with no restriction on its degree, roots, critical values, or decomposition.

**Theorem.** For every n\(\ge1\):

1. If \(a\notin\{0,-1,\ldots,-n+1\}\), then
   \[
   Q_n(G(X);p;a)
   \]
   is irreducible over \(\mathbb C(p)\), of degree \(n\deg G\).
2. If \(a=-j\), \(0\le j<n\), then the exact factorization is
   \[
   Q_n(G(X);p;-j)
   =\left(\prod_{r=0}^{j}(G(X)-r)\right)
   Q_{n-j-1}(G(X)-j-1;p;j+2).
   \tag{2}
   \]
   If n-j-1>0, the last factor is irreducible over \(\mathbb C(p)\); if n-j-1=0, it is the unit one. The remaining factors are precisely the constant-field linear factors of the displayed \(G(X)-r\), with their usual multiplicities.

This is a complete classification for every fixed a, every n, and every nonconstant polynomial G in this normalization. For coefficients in a smaller characteristic-zero field, the nonconstant-parameter factor is still irreducible there; the remaining factors are obtained by factoring the explicit constant-coefficient polynomials \(G-r\) over that field.

The result includes arbitrary positive powers G=\(X^u\), but is stronger: G need not be a monomial or have simple fibers.

## 2. Relation to the named families

The standard Meixner polynomial is
\[
M_n(Y;a,c)={}_2F_1(-n,-Y;a;1-c^{-1}).
\]
Put p=\(c/(c-1)\), a birational change of the independent parameter c. Then
\[
Q_n(Y;p;a)=p^n(a)_n M_n(Y;a,c).
\tag{3}
\]
Thus for every fixed shape
\[
a\in\mathbb C\setminus\{0,-1,-2,\ldots\},
\]
every positive degree n, and every nonconstant polynomial G, the composed Meixner polynomial is irreducible over \(\mathbb C(c)\). In particular every fixed positive real or rational shape is covered in every degree. If a is a negative integer, assertion 1 covers all degrees for which the usual denominator \((a)_n\) is nonzero, and (2) gives the complete normalized continuation after that denominator vanishes.

For Krawtchouk,
\[
K_n(Y;p,N)={}_2F_1(-n,-Y;-N;p^{-1}),
\]
and
\[
Q_n(Y;p;-N)=p^n(-N)_n K_n(Y;p,N).
\tag{4}
\]
Consequently for **every fixed integer cutoff N\(\ge1\), every degree \(1\le n\le N\), and every nonconstant polynomial G**, the polynomial \(K_n(G(X);p,N)\) is irreducible over \(\mathbb C(p)\). The probability parameter p remains transcendental. This is stronger than a theorem with N and p both independent.

The standard definitions (3)–(4) are NIST DLMF 18.20.6–18.20.7: https://dlmf.nist.gov/18.20 . The proof below does not invoke an external irreducibility theorem.

## 3. The seed is Eisenstein in the parameter

Assume \((a)_n\ne0\). Regard (1) as a polynomial in p over \(\mathbb C[Y]\). Its p-leading coefficient is the nonzero constant \((a)_n\). Every other coefficient contains Y. Its constant coefficient is
\[
Y^{\underline n}=Y(Y-1)\cdots(Y-n+1),
\]
which is divisible by Y exactly once. Therefore Eisenstein at Y proves that \(Q_n(Y;p;a)\) is irreducible in p over \(\mathbb C(Y)\).

Let E be its splitting field as a polynomial in p, over \(K=\mathbb C(Y)\). Its Galois group acts transitively on these n roots.

## 4. Complete splitting at infinity

Set t=\(Y^{-1}\), and write p=R/t. Multiplication by \(t^n\) gives a polynomial in R whose coefficients are regular at t=0. Its limiting polynomial is
\[
B_n(R)=\sum_{k=0}^n\binom nk(a+k)_{n-k}R^{n-k}.
\tag{5}
\]
Introduce
\[
L_n^{(a-1)}(Z)=\sum_{k=0}^n
\frac{(-1)^k}{k!}\binom{n+a-1}{n-k}Z^k.
\]
A direct coefficient comparison gives
\[
B_n(R)=n!R^nL_n^{(a-1)}(-1/R).
\tag{6}
\]
The generalized Laguerre polynomial on the right has degree n and constant term \((a)_n/n!\ne0\). Every root is simple. For completeness its coefficients satisfy
\[
ZL''+(a-Z)L'+nL=0.
\tag{7}
\]
If a nonzero root were multiple, equation (7), followed by its successive derivatives at that root, would force every derivative to vanish there. The polynomial would be identically zero, a contradiction. Zero is not a root because the constant term is nonzero.

It follows from (6) that \(B_n\) has n distinct nonzero roots \(\rho_1,\ldots,\rho_n\). The formal implicit-function theorem now lifts each root to
\[
R_i(t)\in\mathbb C[[t]],\qquad R_i(0)=\rho_i.
\]
Hence all p-roots are Laurent series
\[
p_i=t^{-1}R_i(t)=\rho_iY+O(1)
\quad\text{in }\mathbb C((Y^{-1})).
\tag{8}
\]
Thus the splitting field E has a place above Y=\(\infty\) with trivial local extension. Since E/K is Galois and the constant field is algebraically closed, every place above infinity is unramified (indeed completely split).

## 5. Polynomial pullback preserves irreducibility

Embed K in \(F=\mathbb C(X)\) by Y=G(X). Since G is a nonconstant polynomial, F/K has exactly one place above infinity, and it is totally ramified. Put
\[
M=E\cap F
\]
inside a common algebraic closure of K.

Every place of M above infinity extends to a place of F above infinity. Since F has only one such place, M has only one. Its residue field is \(\mathbb C\), so the degree formula for function fields gives
\[
e_\infty(M/K)=[M:K].
\tag{9}
\]
But M is a subextension of E, and E is unramified at infinity. Therefore the left side of (9) is one and M=K.

Because E/K is Galois, restriction identifies
\[
\operatorname{Gal}(EF/F)\cong\operatorname{Gal}(E/K).
\]
In particular the transitive action on the p-roots survives the substitution Y=G(X). Thus \(Q_n(G(X);p;a)\) is irreducible as a polynomial in p over \(\mathbb C(X)\).

Its p-leading coefficient is still the nonzero constant \((a)_n\), so it is primitive over \(\mathbb C[X]\). Gauss's lemma gives irreducibility in \(\mathbb C[X,p]\), and then in \(\mathbb C(p)[X]\). Its X-degree is n\(\deg G\), since the term \(G^{\underline n}\) is monic of degree n in G and every other summand has smaller G-degree. This proves assertion 1 without any restriction on ramification of the finite fibers of G.

## 6. Exact treatment of every degenerate shape

Let a=-j, with 0\(\le j<n\), and put m=n-j-1. Every summand k\(\le j\) in (1) vanishes. Write k=j+1+\(\ell\) in the remaining terms. Then
\[
Y^{\underline{k}}=Y^{\underline{j+1}}(Y-j-1)^{\underline\ell},
\]
\[
(a+k)_{n-k}=(1+\ell)_{m-\ell}=m!/\ell!.
\]
The coefficient identity
\[
\binom n{j+1+\ell}\frac{m!}{\ell!}
=\binom m\ell(j+2+\ell)_{m-\ell}
\tag{10}
\]
follows immediately from factorials. Substituting these identities in (1) proves
\[
Q_n(Y;p;-j)=Y^{\underline{j+1}}Q_m(Y-j-1;p;j+2),
\]
and hence (2).

The new shape j+2 is positive, so assertion 1 applies to the last factor whenever m>0. That factor has no common constant-field root with any \(G-r\): at a fixed X its p-leading coefficient is \((j+2)_m\ne0\). Therefore (2) contains exactly the complete list of factors. Over \(\mathbb C(p)\), the factors of \(G-r\) are linear; each appears with the multiplicity of that root in \(G-r\). The residual, when present, is separable because it is irreducible in characteristic zero.

## 7. Scope of the conclusion

All fixed shapes a, all degrees n, and all polynomial substitutions G are handled above, including the exact normalized degeneration at every excluded denominator value. For the original named Meixner and Krawtchouk polynomials, (3)–(4) specify precisely the standard parameter ranges to which irreducibility applies. Fixed numerical specializations of the remaining parameter c or p constitute a different arithmetic question.


\clearpage

# Hahn and q-Hahn at every fixed cutoff under rational composition

The results below cover **every fixed integer cutoff \(N\ge1\), every degree \(1\le n\le N\), and every nonconstant fixed rational substitution** for the Hahn and q-Hahn polynomials. Their two shape parameters remain algebraically independent. In the q-Hahn result, \(q\) may be any fixed nonzero complex number which is not a root of unity.

The proof follows from a more general theorem for three lists of distinct nodes. This theorem is stated and proved first, so neither named-family result depends on an unproved specialization claim or on a numerical irreducibility computation.

## 1. A general Newton-basis theorem for three lists of nodes

Fix an integer \(n\ge1\). Let
\[
a_0,\ldots,a_{n-1},\qquad
b_0,\ldots,b_{n-1},\qquad
c_0,\ldots,c_{n-1}
\]
be complex numbers, with the elements **within each list** pairwise distinct. Different lists may coincide. Choose complex coefficients
\[
\lambda_0,\ldots,\lambda_n,
\qquad \lambda_0\lambda_n\ne0.
\]
The intermediate coefficients may vanish. Put
\[
B_k(Z)=\prod_{j=0}^{k-1}(Z-b_j),\qquad
C_k(Y)=\prod_{j=0}^{k-1}(Y-c_j),\qquad
A_k(T)=\prod_{j=k}^{n-1}(T-a_j),
\]
where an empty product is one, and define
\[
F(T,Z,Y)=\sum_{k=0}^n\lambda_k B_k(Z)C_k(Y)A_k(T).
\tag{1}
\]
Here \(T,Z\) are algebraically independent parameters.

**Theorem 1.** For every nonconstant rational function
\[
G(X)=\frac{U(X)}{V(X)}\in\mathbb C(X),
\qquad \gcd(U,V)=1,
\]
whose coefficients and node lists are independent of \(T,Z\), the polynomial
\[
V(X)^n F(T,Z,G(X))
\tag{2}
\]
is irreducible over \(\mathbb C(T,Z)\). Its degree in \(X\) is exactly
\[
n\deg G=n\max(\deg U,\deg V).
\tag{3}
\]
In fact it is irreducible over \(\Omega(T)\), where \(\Omega\) is an algebraic closure of \(\mathbb C(Z)\).

Every degree \(n\ge1\) is included; there are no exceptional cases at \(n=1\) or \(n=2\).

## 2. Irreducibility over the algebraic closure of the constant parameter

Regard \(F/\lambda_0\) as a monic degree-\(n\) polynomial in \(T\) over \(\Omega(Y)\). Its irreducibility needs to be established over this enlarged field, rather than only over \(\mathbb C(Z,Y)\).

Set \(t=Z^{-1}\) and \(T=R/t\). Then
\[
P_t(R,Y)=\frac{t^n}{\lambda_0}F(R/t,t^{-1},Y)
\tag{4}
\]
is monic in \(R\), and its coefficients are polynomials in \(t,Y\). Indeed,
\[
t^kB_k(t^{-1})=\prod_{j<k}(1-b_jt),\qquad
t^{n-k}A_k(R/t)=\prod_{j=k}^{n-1}(R-a_jt).
\]
Its reduction at \(t=0\) is
\[
P_0(R,Y)=\frac1{\lambda_0}
\sum_{k=0}^n\lambda_k C_k(Y)R^{n-k}.
\tag{5}
\]
This is Eisenstein at the prime \(Y-c_0\) in \(\mathbb C[Y]\). Its leading coefficient is one; each lower coefficient contains \(Y-c_0\); and its constant coefficient
\[
\frac{\lambda_n}{\lambda_0}C_n(Y)
\]
contains that prime exactly once, since the \(c_j\) are distinct. Hence \(P_0\) is irreducible in \(\mathbb C(Y)[R]\).

We now explain why this reduction also rules out factors after an arbitrary algebraic extension of \(\mathbb C(Z)\). If \(P_t\) factored over \(\Omega(Y)\), the finitely many algebraic constants appearing in the coefficients of its factors would lie in a finite extension \(L/\mathbb C(Z)\). Choose a place of \(L\) above \(Z=\infty\). Its residue field is \(\mathbb C\), because it is finite over the algebraically closed constant field \(\mathbb C\), and its valuation gives \(t\) positive valuation.

Extend this valuation to the Gauss valuation on \(L(Y)\): the valuation of a polynomial in \(Y\) is the minimum valuation of its coefficients, and then extend to rational functions by subtraction. Its residue field is exactly \(\mathbb C(Y)\); the residue of \(Y\) remains transcendental. By (4), the monic polynomial \(P_t\) has integral coefficients. Every monic factor over \(L(Y)\) also has integral coefficients: its roots are integral over the valuation ring, its coefficients are symmetric expressions in these roots, and the valuation ring is integrally closed.

Reducing such monic factors preserves their positive degrees. They would therefore give a nontrivial factorization of (5) in \(\mathbb C(Y)[R]\), contradicting Eisenstein. Thus \(P_t\), and hence \(F\), is irreducible in \(T\) over \(\Omega(Y)\).

Let \(E/\Omega(Y)\) be its splitting field. Its Galois group acts transitively on the \(n\) roots in \(T\).

## 3. Unramifiedness at every constant spectral value

### 3.1 Every finite constant value

At \(Z=b_0\), every summand in (1) with \(k\ge1\) vanishes, and
\[
F(T,b_0,Y)=\lambda_0\prod_{j=0}^{n-1}(T-a_j).
\tag{6}
\]
The roots are distinct and independent of \(Y\). Consequently the discriminant in \(T\) of \(F/\lambda_0\), specialized at \(Z=b_0\), is a nonzero constant.

For any fixed \(y\in\mathbb C\), the discriminant at \(Y=y\) is therefore a nonzero polynomial in \(Z\), hence a nonzero element of \(\Omega\). The polynomial is monic in \(T\), with coefficients integral at the place \(Y=y\), and its discriminant is a unit there. Its distinct residual roots lie in the algebraically closed field \(\Omega\), so they all lift to power series in \(Y-y\). Thus \(E\) is unramified, indeed completely split, at every finite constant \(Y=y\).

### 3.2 The value at infinity

Set \(s=Y^{-1}\) and \(T=R/s\). The monic polynomial
\[
\frac{s^n}{\lambda_0}F(R/s,Z,s^{-1})
\]
has coefficients regular at \(s=0\), with limiting polynomial
\[
Q(R,Z)=\frac1{\lambda_0}
\sum_{k=0}^n\lambda_k B_k(Z)R^{n-k}.
\tag{7}
\]
It is Eisenstein at \(Z-b_0\): every nonleading coefficient contains this prime, while the constant coefficient
\[
\frac{\lambda_n}{\lambda_0}B_n(Z)
\]
contains it exactly once. Hence \(Q\) is irreducible over \(\mathbb C(Z)\). Characteristic zero makes it separable, and its nonzero constant coefficient shows that none of its roots is zero. It therefore has \(n\) distinct nonzero roots in \(\Omega\).

Simple-root lifting gives \(n\) power series \(R_i(s)\in\Omega[[s]]\). All \(T\)-roots are
\[
T_i=s^{-1}R_i(s)\in\Omega((s)).
\tag{8}
\]
Thus \(E\) is completely split, hence unramified, at \(Y=\infty\).

## 4. Rational pullback, content, and exact degree

Embed \(K=\Omega(Y)\) into \(L=\Omega(X)\) by \(Y=G(X)\), and embed \(E,L\) in a common algebraic closure of \(K\). The branch values of the fixed rational function \(G\in\mathbb C(X)\) all belong to \(\mathbb C\cup\{\infty\}\). Put \(M=E\cap L\).

At every branch value of \(L/K\), the field \(M\) is unramified because \(E/K\) is. At every other place of \(K\), the field \(M\) is unramified because \(L/K\) is. Therefore \(M/K\) is everywhere unramified. If \(d=[M:K]\) and \(g\) is the genus of its smooth projective curve, Riemann–Hurwitz gives
\[
2g-2=-2d.
\]
Since \(g\ge0\) and \(d\ge1\), it follows that \(d=1\) and \(M=K\).

As \(E/K\) is Galois, this trivial intersection implies
\[
\operatorname{Gal}(EL/L)\cong\operatorname{Gal}(E/K)
\]
with the same root action. For example, this follows by taking a finite common Galois closure: the subgroup fixing \(E\) is normal, and the usual product-subgroup index formula identifies the restriction group. Thus the transitive action survives, proving that \(F(T,Z,G(X))\) is irreducible in \(T\) over \(\Omega(X)\).

Let
\[
\widetilde F(T,X)=V^nF(T,Z,U/V)\in\Omega[X,T].
\]
Its leading coefficient in \(T\) is \(\lambda_0V^n\). At \(T=a_{n-1}\), only its final summand remains:
\[
\widetilde F(a_{n-1},X)
=\lambda_n B_n(Z)\prod_{j=0}^{n-1}(U-c_jV).
\tag{9}
\]
Every polynomial in \(X\) dividing the content would divide both \(V^n\) and the product in (9). But
\[
\gcd(V,U-c_jV)=\gcd(V,U)=1
\]
for every \(j\). The content is therefore a unit. Gauss's lemma gives irreducibility in \(\Omega[X,T]\), and then in \(\Omega(T)[X]\), provided its \(X\)-degree is positive.

To establish the claimed degree, set \(D=\max(\deg U,\deg V)\). If \(\deg U>\deg V\), the final summand is the unique one with \(X\)-degree \(nD\), and has nonzero leading coefficient. If \(\deg V\ge\deg U\), let \(y=G(\infty)\in\mathbb C\). The coefficient of \(X^{nD}\) is the \(n\)-th power of the leading coefficient of \(V\), multiplied by \(F(T,Z,y)\). This is nonzero because its \(T\)-leading coefficient is \(\lambda_0\). Thus the degree is \(nD>0\); localization cannot make the irreducible polynomial a unit. Theorem 1 follows.

The disjoint-branch-locus argument used here is standard. A primary reference is Sam Streeter, *Hilbert property for double conic bundles and del Pezzo varieties*, **Math. Res. Lett. 28** (2021), 271–283, Lemma 2.8: <https://purehost.bath.ac.uk/ws/files/220934569/MRL_28_01_A11.pdf>. The needed family-specific irreducibility and unramifiedness have been proved explicitly above.

## 5. Classical Hahn with every fixed admissible denominator

Fix \(B\in\mathbb C\) such that
\[
(B)_n\ne0,
\quad\text{equivalently }B\notin\{0,-1,\ldots,-n+1\}.
\]
Let \(A,C\) be independent parameters, and define
\[
\begin{aligned}
\mathcal H_n(Y;A,C;B)
&=(A)_n\,{}_3F_2\!\left(\begin{matrix}-n,C,-Y\\ A,B\end{matrix};1\right)\\
&=\sum_{k=0}^n\binom nk\frac{(C)_k}{(B)_k}
Y^{\underline{k}}(A+k)_{n-k}.
\end{aligned}
\tag{10}
\]
Here \(Y^{\underline{k}}=\prod_{j=0}^{k-1}(Y-j)\).

Take in Theorem 1
\[
T=A,\quad Z=C,\quad
a_j=b_j=-j,\quad c_j=j,\quad
\lambda_k=\frac{\binom nk}{(B)_k}.
\tag{11}
\]
All node lists are pairwise distinct, \(\lambda_0=1\), and \(\lambda_n=1/(B)_n\ne0\). Equation (1) becomes exactly (10). Hence:

**Theorem 2.** For every \(n\ge1\), every fixed \(B\) with \((B)_n\ne0\), and every nonconstant fixed \(G=U/V\in\mathbb C(X)\) in reduced form,
\[
V^n\mathcal H_n(G(X);A,C;B)
\]
is irreducible over \(\mathbb C(A,C)\), of degree \(n\deg G\).

For the standard Hahn polynomials, NIST DLMF 18.20.5 gives
\[
Q_n(Y;\alpha,\beta,N)
={}_3F_2\!\left(\begin{matrix}-n,n+\alpha+\beta+1,-Y\\
\alpha+1,-N\end{matrix};1\right).
\tag{12}
\]
Source: <https://dlmf.nist.gov/18.20.E5>.

Fix any integer \(N\ge1\), and take \(1\le n\le N\). Then \(B=-N\) satisfies \((B)_n\ne0\). The invertible parameter change
\[
A=\alpha+1,\qquad C=n+\alpha+\beta+1,
\qquad
\alpha=A-1,\quad\beta=C-n-A
\tag{13}
\]
identifies (10) with \((\alpha+1)_nQ_n\). Multiplication by this nonzero parameter factor does not change irreducibility over the parameter field.

**Hahn corollary.** For every fixed \(N\ge1\), every \(1\le n\le N\), and every nonconstant fixed \(G=U/V\in\mathbb C(X)\),
\[
V(X)^nQ_n(G(X);\alpha,\beta,N)
\tag{14}
\]
is irreducible over \(\mathbb C(\alpha,\beta)\), with degree \(n\deg G\). For \(G\in\mathbb Q(X)\), it is also irreducible over \(\mathbb Q(\alpha,\beta)\).

## 6. q-Hahn with every fixed admissible denominator

Fix \(q\in\mathbb C^\times\) which is not a root of unity, and define
\[
(Z;q)_k=\prod_{j=0}^{k-1}(1-Zq^j),
\qquad
{n\brack k}_q=\frac{(q;q)_n}{(q;q)_k(q;q)_{n-k}}.
\]
Fix \(B\in\mathbb C\) with \((B;q)_n\ne0\). For independent \(A,C\), put
\[
\begin{aligned}
\mathcal H^{[q]}_n(Y;A,C;B)
&=(A;q)_n\,{}_3\phi_2\!\left(\begin{matrix}q^{-n},C,Y\\ A,B\end{matrix};q,q\right)\\
&=\sum_{k=0}^n d_k(C;q)_k(Y;q)_k(Aq^k;q)_{n-k},\\
d_k&=\frac{(q^{-n};q)_kq^k}{(B;q)_k(q;q)_k}.
\end{aligned}
\tag{15}
\]
All displayed denominators are nonzero. Its leading coefficient in \(A\) is
\[
\ell_n=(-1)^nq^{n(n-1)/2}\ne0.
\]

To apply Theorem 1, take all three node lists equal to
\[
a_j=b_j=c_j=q^{-j},\qquad 0\le j<n.
\tag{16}
\]
They are pairwise distinct. The product identities
\[
(Z;q)_k=(-1)^kq^{k(k-1)/2}\prod_{j<k}(Z-q^{-j}),
\]
\[
(Aq^k;q)_{n-k}
=(-1)^{n-k}q^{n(n-1)/2-k(k-1)/2}
\prod_{j=k}^{n-1}(A-q^{-j})
\]
show that \(\mathcal H^{[q]}_n/\ell_n\) has the form (1), with \(T=A,Z=C\), and
\[
\lambda_k=(-1)^kq^{k(k-1)/2}d_k
=\frac{q^{k(k-n)}{n\brack k}_q}{(B;q)_k}.
\tag{17}
\]
The second equality follows from
\[
(q^{-n};q)_k
=(-1)^kq^{-nk+k(k-1)/2}\frac{(q;q)_n}{(q;q)_{n-k}}.
\]
In particular \(\lambda_0=1\) and \(\lambda_n=1/(B;q)_n\ne0\). All hypotheses of Theorem 1 hold.

**Theorem 3.** For every \(n\ge1\), every fixed nonzero \(q\) which is not a root of unity, every fixed \(B\) with \((B;q)_n\ne0\), and every nonconstant fixed \(G=U/V\in\mathbb C(X)\),
\[
V(X)^n\mathcal H^{[q]}_n(G(X);A,C;B)
\tag{18}
\]
is irreducible over \(\mathbb C(A,C)\), of degree \(n\deg G\).

The DLMF polynomial-coordinate convention for q-Hahn is
\[
Q_n(Y;\alpha,\beta,N;q)
={}_3\phi_2\!\left(\begin{matrix}q^{-n},\alpha\beta q^{n+1},Y\\
\alpha q,q^{-N}\end{matrix};q,q\right).
\tag{19}
\]
This is DLMF 18.27.3: <https://dlmf.nist.gov/18.27.E3>. Its usual finite orthogonality grid is \(Y=q^{-x}\); the variable in (19), and the variable being rationally composed, is \(Y\). The finite defining sum also makes sense for every nonzero nonroot-of-unity complex \(q\), independently of the inequalities used in orthogonality formulas.

For any fixed integer \(N\ge1\) and \(1\le n\le N\), set
\[
B=q^{-N},\qquad A=\alpha q,\qquad
C=\alpha\beta q^{n+1}.
\tag{20}
\]
Then \((B;q)_n\ne0\), and the inverse parameter change is
\[
\alpha=A/q,\qquad \beta=C/(Aq^n).
\]
Thus \(\mathbb C(A,C)=\mathbb C(\alpha,\beta)\), and (15) is \((\alpha q;q)_n\) times (19).

**q-Hahn corollary.** For every fixed nonzero complex \(q\) which is not a root of unity, every fixed integer \(N\ge1\), every \(1\le n\le N\), and every nonconstant fixed rational \(G=U/V\in\mathbb C(X)\),
\[
V(X)^nQ_n(G(X);\alpha,\beta,N;q)
\tag{21}
\]
is irreducible over \(\mathbb C(\alpha,\beta)\), with degree \(n\deg G\). The same irreducibility holds over every smaller characteristic-zero coefficient field containing \(q\) and the coefficients of \(G\).

## 7. Exact scope and attribution

These are complete theorems for all admissible fixed denominators, all allowed degrees and all fixed rational substitutions. In particular the cutoff \(N\) is genuinely fixed numerically, rather than being a third independent parameter. The remaining two shape parameters are algebraically independent. Specializing them numerically is outside the assertion. The normalized formulas with a vanishing fixed denominator are not defined here; for the standard finite-grid families the full degree range \(1\le n\le N\) is included without such a denominator zero.

The finite Hahn and q-Hahn definitions are classical and cited above. Eisenstein's criterion, Gauss's lemma, valuation specialization, simple-root lifting and the disjoint-branch-locus argument are standard tools. The stated composition theorem is proved in full here; no historical-priority claim is made.

The requirement that the two remaining shape parameters stay independent is
substantive. Directly from (12),
\[
Q_3(Y;0,0,3)
=-\frac13(2Y-3)(5Y^2-15Y+1).
\]
Thus an assertion of irreducibility at every numerical specialization of both
shape parameters would be false, already at the allowed boundary \(n=N=3\).


\clearpage

# A complete strong-irreducibility theorem for a three-integer q-Hermite recurrence

## Statement

Let \(r,b\in\mathbb Z\), \(s\in\mathbb Z_{\ge1}\), and let \(q\) be transcendental. Define monic polynomials by

\[
p_0(X)=1,\quad p_1(X)=X,\quad
p_{j+1}(X)=Xp_j(X)-q^{rj+b}(1-q^{sj})p_{j-1}(X).
\tag{1}
\]

Write \(n=2m+\delta\), \(m\ge1\), \(\delta\in\{0,1\}\), and put \(R_n(X)=p_n(X)/X^\delta\).

**Theorem.** For every \(r,b\in\mathbb Z\), \(s,m,u\ge1\), and \(\delta\in\{0,1\}\),

\[
\boxed{R_{2m+\delta}(X^u)\text{ is irreducible over }\mathbb C(q).}
\tag{2}
\]

It is consequently irreducible over \(\mathbb Q(q)\). The full polynomial \(p_n(X^u)\) has exactly the forced factor \(X^{u\delta}\) and this one irreducible residual.

The theorem concerns a transcendental parameter. It asserts no all-specialization arithmetic statement at numerical \(q\).

## Named families

The following standard recurrences are included:

| Family, in a monic variable normalization | \((r,b,s)\) |
|---|---|
| Continuous \(q\)-Hermite, \(p_n(X)=H_n(X/2\mid q)\) | \((0,0,1)\) |
| Discrete \(q\)-Hermite I, \(p_n=h_n\) | \((1,-1,1)\) |
| Discrete \(q\)-Hermite II, \(p_n=\widetilde h_n\) | \((-2,1,1)\) |

For the continuous family, replacing \(X^u\) by \(2X^u\) does not change irreducibility over \(\mathbb C(q)\), because an \(u\)-th root of 2 lies in the constant field. Thus the statement includes the standard polynomial \(H_n(X^u\mid q)/X^{u\delta}\), up to a nonzero scalar.

The Atlas already records seed generic irreducibility for these named families; the full power scope and the general integer-exponent recurrence are the additions here. No historical priority claim is made.

## 1. Two elementary composition lemmas

**Norm lemma.** If \(F\in K[X]\) is monic irreducible with \(F(0)\ne0\), and integer-valued valuations of \(K\) give

\[
\gcd\{v(F(0)):v(F(0))\ne0\}=1,
\]

then \(F(X^u)\) is irreducible for every \(u\ge1\).

Indeed, if \(\alpha\) is a root, \(\beta^u=\alpha\), and \(h=[K(\beta):K(\alpha)]\le u\), taking norms to \(K\) gives

\[
N_{K(\beta)/K}(\beta)^u
=((-1)^{\deg F}F(0))^h.
\]

Thus \(u\mid h v(F(0))\) for every valuation, forcing \(u\mid h\), hence \(h=u\).

**Coefficient lemma.** A nonconstant monic polynomial \(A(q)\in\mathbb Z[q]\) whose first nonzero coefficient below the leading coefficient is \(1\) or \(-1\) is not a proper power in \(\mathbb C[q]\), even up to a constant factor. Hence the multiplicities of its complex zeros have gcd one.

To prove this, if \(A=B^\ell\), \(\ell>1\), normalize \(B\) to be monic. The unique formal monic \(\ell\)-th root at infinity has rational coefficients, so \(B\in\mathbb Q[q]\). Since \(A\) is monic integral, \(B\in\mathbb Z[q]\), by Gauss's lemma. The first nonzero coefficient below the leading coefficient of \(B^\ell\) is \(\ell\) times that of \(B\), which cannot equal \(\pm1\).

The same conclusion applies to the nonzero zeros of a Laurent polynomial after extracting its lowest power of \(q\), provided the resulting monic integer polynomial has this coefficient property.

## 2. Reduce to \(r+s>0\)

Under \(q\mapsto q^{-1}\), the recurrence coefficient becomes

\[
q^{-rj-b}(1-q^{-sj})
=-q^{(-r-s)j-b}(1-q^{sj}).
\]

The common minus sign is removed by \(X\mapsto iX\). Thus the family with \((r,b,s)\) is equivalent over \(\mathbb C(q)\) to the one with

\[
(r',b',s)=(-r-s,-b,s).
\]

If \(r+s\le0\), then \(r'+s=-r>0\). It suffices to prove the theorem when

\[
h:=r+s>0.
\tag{3}
\]

Constant scaling of \(X\) preserves strong irreducibility over the algebraically closed constant field, so this reduction also respects every power substitution.

## 3. Seed irreducibility over \(\mathbb Q(q)\)

Substitute

\[
q=1-\frac{t^2}{2s},\qquad X=tY.
\]

For each fixed \(j\),

\[
q^{rj+b}(1-q^{sj})=\frac j2t^2+O(t^4).
\]

The recurrence therefore shows that \(t^{-n}p_n(tY)\) is monic in \(Y\), with coefficients regular at \(t=0\), and specializes to the monic physicists' Hermite polynomial \(2^{-n}H_n(Y)\). After removing the parity factor,

\[
\left.t^{-2m}R_n(tY)\right|_{t=0}
=\frac{H_n(Y)}{2^nY^\delta}.
\tag{4}
\]

Schur's theorem states that every nonconstant polynomial on the right is irreducible over \(\mathbb Q\). Consequently \(R_n\) is irreducible over \(\mathbb Q(q)\): a monic factorization over that field would remain a monic factorization after the substitution into \(\mathbb Q(t)\); the factors are integral over the discrete valuation ring of rational functions regular at \(t=0\), so their reductions would retain their positive degrees and contradict (4).

This use of Schur is a published input. A primary modern source restating it is Laishram–Shorey, *Irreducibility of generalized Hermite–Laguerre polynomials III*, Journal of Number Theory (2016), DOI <https://doi.org/10.1016/j.jnt.2016.01.003>, author's preprint https://arxiv.org/pdf/1306.0736.

## 4. The constant field is \(\mathbb Q\)

Let \(E/\mathbb Q(q)\) be the splitting field of \(R_n\).

First specialize \(q=1/2\). Every recurrence coefficient in (1) is positive rational. The polynomial \(p_n\) is the characteristic polynomial of a real symmetric tridiagonal matrix with zero diagonal and nonzero off-diagonal entries equal to the positive square roots of those coefficients. Its roots are real and simple: an eigenvector is determined by its first coordinate through the tridiagonal recurrence, and that coordinate cannot vanish. The parity root, when present, is consequently simple.

Let \(E_0\subset\mathbb R\) be the splitting field of this rational specialization. Formal simple-root lifting embeds \(E\) into \(E_0((q-1/2))\). Every element of such a Laurent-series field algebraic over \(\mathbb Q\) is constant, so

\[
E\cap\overline{\mathbb Q}\subseteq E_0.
\tag{5}
\]

We obtain a second constraint at infinity. The matching expansion of the recurrence is

\[
p_n(X)=\sum_{k=0}^{\lfloor n/2\rfloor}(-1)^kX^{n-2k}
\sum_{\substack{I\subseteq\{1,\ldots,n-1\}\\|I|=k,\;I\text{ has no adjacent indices}}}
\prod_{j\in I}q^{rj+b}(1-q^{sj}).
\tag{6}
\]

The coefficient of \(X^{n-2k}\), as a Laurent polynomial in \(q\), has highest exponent

\[
D_k=h k(n-k)+bk,
\tag{7}
\]

with leading coefficient one. The unique maximizing index set is

\[
\{n-2k+1,n-2k+3,\ldots,n-1\}.
\]

The Newton polygon at \(q=\infty\) has successive edges of horizontal length two; their slopes are distinct because \(h>0\). On each edge the leading residual equation is \(Z^2+1=0\). On putting \(q=t^{-2}\), every root therefore lifts by the simple-root formal implicit-function theorem to a Laurent series in \(\mathbb Q(i)((t))\). Its leading term is

\[
\pm i\,t^{-[h(n-2k-1)+b]},
\qquad 0\le k\le m-1.
\tag{8}
\]

This also covers a possible exponent zero: the two-term residual equation remains \(Z^2+1\), and its roots are simple.

It follows that

\[
E\cap\overline{\mathbb Q}\subseteq\mathbb Q(i).
\tag{9}
\]

Since \(E_0\) is real, (5) and (9) imply \(E\cap\overline{\mathbb Q}=\mathbb Q\). The arithmetic and geometric permutation groups are therefore equal. In particular, the transitivity proved in Section 3 remains true over \(\mathbb C(q)\), establishing geometric seed irreducibility.

## 5. Even degrees: a simple cyclotomic zero

For \(n=2m\), recurrence (1) gives

\[
R_{2m}(0)=(-1)^m q^{rm^2+bm}
\prod_{j=1}^m(1-q^{s(2j-1)}).
\tag{10}
\]

At a primitive \(s(2m-1)\)-st root of unity, the last factor has a simple zero and all preceding factors are units. This remains true for \(m=1\). Thus the constant coefficient has a valuation equal to one. The norm lemma proves every power substitution.

## 6. Odd degrees: no proper power can occur

For \(n=2m+1\), the coefficient of \(X\) is a signed sum over the \(m+1\) maximal matchings of a path. Their index sets are exactly

\[
I_j=\{1,3,\ldots,2j-1\}\cup\{2j+2,2j+4,\ldots,2m\},
\quad 0\le j\le m.
\tag{11}
\]

Their sums of indices are \(m(m+1)-j\). The highest exponent in the constant coefficient \(R_{2m+1}(0)\) is therefore

\[
D=h m(m+1)+bm,
\]

with coefficient one, contributed by \(I_0=\{2,4,\ldots,2m\}\).

If \(h<2s\), the first lower exponent is \(D-h\), contributed only by the leading term of \(I_1\), and its coefficient is \(+1\). Expanding a factor of the leading matching lowers the exponent by at least \(2s\), and every later matching lowers it by at least \(2h\).

If \(h>2s\), the first lower exponent is \(D-2s\), contributed only by the lower term of the factor indexed by 2 in \(I_0\); its coefficient is \(-1\). Every other matching begins at most at \(D-h\), and every other correction in \(I_0\) lowers the exponent by at least \(4s\).

In either case, extract the lowest power of \(q\). The resulting polynomial is monic integral and has first nonleading coefficient \(\pm1\). The coefficient lemma shows that its nonzero complex-root multiplicities have gcd one. These are valuations of \(R_{2m+1}(0)\) in \(\mathbb C(q)\), so the norm lemma proves every power substitution.

The remaining case is \(h=2s\), that is \(r=s\). Put \(Q=q^s\). The recurrence is the discrete \(Q\)-Hermite I recurrence with all coefficients multiplied by \(q^{b+s}\). The standard finite expansion (or direct induction in the recurrence) gives

\[
R_{2m+1}(0)
=(-1)^m q^{sm^2+bm}
\frac{1-q^{s(2m+1)}}{1-q^s}
\prod_{j=1}^m(1-q^{s(2j-1)}).
\tag{12}
\]

At a primitive \(s(2m+1)\)-st root of unity, the numerator factor has a simple zero, and every other displayed factor is a unit. The norm lemma applies once more.

This proves (2) in every parameter case.

## 7. A shorter direct proof for discrete q-Hermite I and II

NIST DLMF (18.27.21) and (18.27.23) give

\[
h_n(X;q)=\sum_{k=0}^{\lfloor n/2\rfloor}
(-1)^k q^{k(k-1)}
{n\brack2k}_q(q;q^2)_k X^{n-2k},
\tag{13}
\]

and

\[
\widetilde h_n(X;q)=\sum_{k=0}^{\lfloor n/2\rfloor}
(-1)^k q^{k(2k+1-2n)}
{n\brack2k}_q(q;q^2)_k X^{n-2k}.
\tag{14}
\]

For even \(n\ge4\), choose a primitive \((n-1)\)-st root \(\zeta\). Every Gaussian coefficient \({n\brack2k}_q\), for \(1\le k<n/2\), has a simple zero at \(q=\zeta\): its numerator contains exactly one multiple of \(n-1\), and its denominator contains none. The constant coefficient also has a simple zero, supplied by \((q;q^2)_{n/2}\). For \(n=2\), use \(q=1\) directly.

For odd \(n\ge3\), choose a primitive \(n\)-th root \(\zeta\). Every lower coefficient of the parity residual has a simple zero from \({n\brack2k}_q\), and the remaining factor is a unit.

The leading coefficient is one in both families. Powers of \(q\) are units at \(\zeta\). Thus every residual after every substitution \(X\mapsto X^u\) is Eisenstein at the linear prime \(q-\zeta\) in \(\mathbb C[q]\), or its Laurent localization. This proves the two named corollaries directly.

## Primary references

1. NIST DLMF §18.27(vii), equations (18.27.21), (18.27.23): https://dlmf.nist.gov/18.27
2. NIST DLMF §18.28(vi), continuous \(q\)-Hermite normalization: https://dlmf.nist.gov/18.28
3. Laishram–Shorey, *Irreducibility of generalized Hermite–Laguerre polynomials III*, JNT (2016), DOI <https://doi.org/10.1016/j.jnt.2016.01.003>; author's primary text: https://arxiv.org/pdf/1306.0736.



\clearpage

# Complete power families for Rogers–Szegő and Stieltjes–Wigert

Throughout \(q\) is transcendental, \(n=2m+\delta\), \(m\ge1\), \(\delta\in\{0,1\}\). Define

\[
\mathcal R_n(X;q)=\sum_{k=0}^n {n\brack k}_q X^k,
\qquad
\mathcal S_n(X;q)=\sum_{k=0}^n(-1)^k q^{k^2}{n\brack k}_q X^k.
\]

The first is the Rogers–Szegő polynomial; the second is the standard Stieltjes–Wigert polynomial multiplied by \((q;q)_n\), a nonzero scalar in \(\mathbb Q(q)\). The exact normalizations and relations are given by NIST DLMF (18.27.18), (18.28.16), together with the Gaussian-binomial identities.

## Theorem

For every \(n\ge2\), \(u\ge1\), both

\[
\boxed{\frac{\mathcal R_n(X^u;q)}{(X^u+1)^\delta}}
\qquad\text{and}\qquad
\boxed{\frac{\mathcal S_n(X^u;q)}{(X^u-q^{-n})^\delta}}
\]

are irreducible over \(\mathbb C(q)\), and hence over \(\mathbb Q(q)\).

The full forced factors have the following complete irreducible factorizations over \(\mathbb Q(q)\):

\[
X^u+1=\prod_{\substack{e\mid2u\\e\nmid u}}\Phi_e(X),
\tag{1}
\]

and, writing \(g=\gcd(u,n)\), \(u=gu_0\), \(n=gn_0\),

\[
X^u-q^{-n}
=q^{-n}\prod_{e\mid g}\Phi_e(q^{n_0}X^{u_0}).
\tag{2}
\]

Every displayed factor in (2) is irreducible over \(\mathbb Q(q)\). Thus these formulas give complete factorizations for every positive index and every power, with the degree-zero residual cases \(n=0,1\) interpreted directly.

The Atlas already proves the seed generic residuals irreducible. This note supplies independent seed proofs and the full power scope. It makes no numerical-specialization assertion.

## 1. Rogers–Szegő seed irreducibility

The Gaussian recurrence gives

\[
\mathcal R_{n+1}(X;q)
=(1+X)\mathcal R_n(X;q)-X(1-q^n)\mathcal R_{n-1}(X;q).
\tag{3}
\]

The standard symmetry \({n\brack k}_q={n\brack n-k}_q\) gives the root \(-1\) when \(n\) is odd. Put \(T_n=\mathcal R_n/(X+1)^\delta\).

Substitute \(q=1+t^2/2\), \(X=-1+tY\). Induction using (3) proves that \(t^{-n}\mathcal R_n(-1+tY;1+t^2/2)\) is a monic polynomial in \(Y\) with coefficients regular at \(t=0\). Its limit obeys

\[
G_{n+1}=YG_n-\frac n2G_{n-1},\qquad G_0=1,G_1=Y,
\]

so it is \(2^{-n}H_n(Y)\), the monic physicists' Hermite polynomial. Removing \(X+1=tY\) gives the noncentral Hermite residual. Schur's theorem and monic specialization therefore prove \(T_n\) irreducible over \(\mathbb Q(q)\).

We also need geometric irreducibility. The coefficient \({n\brack k}_q\) is monic of degree \(k(n-k)\) in \(q\). At \(q=\infty\), the Newton polygon has all edges of length one, with distinct integral root orders. Every root lifts to a Laurent series in \(\mathbb Q((q^{-1}))\), with leading term

\[
\alpha_k\sim-q^{n-2k-1},\qquad 0\le k\le n-1.
\tag{4}
\]

For odd \(n\), the unique order-zero branch is the exact root \(-1\), which is removed. Hence the splitting field of \(T_n\) has constant field \(\mathbb Q\): all algebraic constants in \(\mathbb Q((q^{-1}))\) are rational. Arithmetic transitivity therefore remains true over \(\mathbb C(q)\), proving geometric irreducibility.

## 2. A binomial observation

If a field \(K\) contains all roots of unity and \(a\in K^\times\) is not a \(p\)-th power for any prime \(p\), then \(Z^u-a\) is irreducible over \(K\) for every \(u\ge1\).

Indeed, if \(\beta^u=a\), then \(K(\beta)/K\) is a splitting field, and its Galois group is a subgroup of the cyclic group \(\mu_u\). If its order is \(h<u\), then \(\beta^h\in K\), so \(a\) is a proper \((u/h)\)-th power, a contradiction.

If \(F\) is irreducible over \(K_0\), and \(\alpha\) is a root, irreducibility of \(Z^u-\alpha\) over \(K_0(\alpha)\) implies irreducibility of \(F(X^u)\) by the tower degree formula.

## 3. Even Rogers–Szegő degree

For even \(n\), (4) includes a root branch of order \(-1\) at infinity. The corresponding root field \(K=\mathbb C(q,\alpha)\) has an integer-valued place with \(v(\alpha)=-1\). No prime power in \(K\) can have this valuation. Section 2 proves every power substitution.

## 4. The odd-degree square obstruction

Suppose \(n=2m+1\ge3\). Formula (4) includes a root branch of order \(-2\). Consequently, if \(\alpha\) were a \(p\)-th power in \(K=\mathbb C(q,\alpha)\), then \(p=2\). It remains to rule out a square.

The continuous \(q\)-Hermite relation is

\[
H_n\!\left(\frac{z+z^{-1}}2\mid q\right)
=z^{-n}\mathcal R_n(z^2;q).
\tag{5}
\]

The noncentral continuous \(q\)-Hermite residual is geometrically irreducible of degree \(2m\), by the complete recurrence theorem in the three-integer q-Hermite chapter (its geometric seed proof is independent of the present note).

Assume \(z^2=\alpha\) for some \(z\in K\), and put

\[
y=(z+z^{-1})/2.
\]

We have \(y\ne0\), because \(\alpha\ne-1\). Equation (5) says that \(y\) is a root of the noncentral continuous \(q\)-Hermite residual. Both root fields have degree \(2m\), so

\[
K=\mathbb C(q,y).
\]

But then

\[
y^2-1=((z-z^{-1})/2)^2
\tag{6}
\]

would be a square in this field. We prove that it is not.

Set

\[
A(q)=\frac12H_n(1\mid q)
=\frac12\sum_{k=0}^n{n\brack k}_q.
\tag{7}
\]

Pairing the terms \(k,n-k\) shows that \(A\in\mathbb Z[q]\). Its degree is \(D=m(m+1)\), and its two leading coefficients are both one. Indeed, only the two middle Gaussian coefficients attain degree \(D\); each has next coefficient one, while every other summand has degree at most \(D-2\).

The monic coefficient lemma proved in the three-integer q-Hermite chapter shows that \(A\) is not a square in \(\mathbb C[q]\). Thus it has a complex zero \(q_0\) of odd multiplicity.

The monic minimal polynomial of \(y\) is

\[
f(Y)=\frac{H_n(Y\mid q)}{2^nY}.
\]

Its coefficients lie in \(\mathbb C[q]\), so \(y\) is integral at every finite place of the base. Moreover,

\[
N_{K/\mathbb C(q)}(y-1)=f(1)
=2^{1-n}A(q),
\tag{8}
\]

up to the irrelevant sign (the degree is even). The valuation of (8) at \(q_0\) is odd. It is the sum of the normalized valuations of \(y-1\) over places above \(q_0\), because all residue fields equal \(\mathbb C\). Thus some such place has odd positive valuation of \(y-1\). At that place \(y+1\) is a unit, so \(y^2-1\) has odd valuation. This contradicts (6).

Therefore \(\alpha\) is not a square, and Section 2 proves every power substitution also in odd degree.

## 5. Stieltjes–Wigert

The Gaussian inversion identity gives

\[
\mathcal S_n(X;q)=\mathcal R_n(-q^nX;q^{-1}).
\tag{9}
\]

Thus its parity residual is geometrically irreducible by Section 1, since (9) is an invertible linear change of variable over \(\mathbb C(q)\). For odd \(n\), the removed Rogers root \(-1\) corresponds exactly to \(X=q^{-n}\).

At \(q=0\), (4) and (9) give root branches

\[
\alpha_k\sim q^{-(2n-2k-1)},\qquad0\le k\le n-1.
\tag{10}
\]

The branch with \(k=n-1\) has order \(-1\). It is never the removed central branch when \(n\ge2\). This integer valuation excludes every proper prime power in its root field, proving all compositions by Section 2.

## 6. Completeness of the forced factors

Formula (1) is the usual cyclotomic factorization of \(X^u+1\). For (2), write

\[
q^nX^u-1=(q^{n_0}X^{u_0})^g-1.
\]

To verify irreducibility of a factor \(\Phi_e(q^{n_0}X^{u_0})\), let \(\beta\) be a root and put \(\zeta=q^{n_0}\beta^{u_0}\). Then \(\zeta\) is a primitive \(e\)-th root of unity and belongs to \(\mathbb Q(q,\beta)\). Over \(\mathbb Q(\zeta)(q)\), the polynomial

\[
X^{u_0}-\zeta q^{-n_0}
\]

is irreducible: if \(h\le u_0\) is the extension degree of a root, taking its norm and the valuation at \(q=0\) gives \(u_0\mid h n_0\), and \(\gcd(u_0,n_0)=1\) forces \(h=u_0\). Thus \(\beta\) has degree \(u_0\varphi(e)\) over \(\mathbb Q(q)\), exactly the displayed polynomial's degree.

The seed polynomials have simple roots by their distinct infinity branches. Hence their central factor is simple and coprime to the residual. A substituted Bézout identity preserves that coprimality after every power substitution. All factors in the complete formulas occur once.

## Sources

- NIST DLMF (18.28.16), continuous \(q\)-Hermite finite Fourier expansion: https://dlmf.nist.gov/18.28
- NIST DLMF (18.27.18), Stieltjes–Wigert finite series: https://dlmf.nist.gov/18.27
- Schur's Hermite theorem as restated in Laishram–Shorey, JNT (2016), author's primary text https://arxiv.org/pdf/1306.0736.

The recurrence, Gaussian inversion and all field arguments are derived explicitly above. No claim at fixed numerical \(q\) follows merely from these function-field results.


\clearpage

# Diagonal two-row Hermite Wronskians in sixteen complete squareclasses

## Scope and attribution

Let the monic probabilists' Hermite polynomials be defined by
\[
\operatorname{He}_0=1,\qquad \operatorname{He}_1=X,\qquad
\operatorname{He}_{j+1}=X\operatorname{He}_j-j\operatorname{He}_{j-1}.
\]
Put
\[
W_n(X)=\operatorname{Wr}(\operatorname{He}_n,\operatorname{He}_{n+1})
=(n+1)\operatorname{He}_n(X)^2-n\operatorname{He}_{n-1}(X)\operatorname{He}_{n+1}(X).
\]
This is exactly the monic Wronskian Hermite polynomial for the two-row partition \((n,n)\). Its degree is \(2n\), and its constant coefficient is nonzero.

Grosu–Grosu proved irreducibility when \(n+1\) is a square. Their published Theorem 7 supplies the local root-valuation input used below. We extend the proof to fifteen further complete squareclasses and to the physicists' normalization. Historical priority beyond this explicit comparison has not been asserted.

**Theorem 1.** Let
\[
\mathcal D=\{1,2,3,5,6,7,10,14,15,21,30,35,42,70,105,210\}.
\]
For every \(d\in\mathcal D\), every integer \(s\ge1\), and \(n=ds^2-1\ge1\), both
\[
\boxed{W_n(X)\quad\text{and}\quad W_n(\sqrt2X)}
\]
are irreducible over \(\mathbb Q\). The second expression belongs to \(\mathbb Z[X]\), since \(W_n\) is even.

Equivalently, the conclusion holds whenever the squarefree part of \(n+1\) divides \(210\). Thus the parameters can also be written
\[
n=2^a3^b5^c7^e s^2-1\ge1,
\qquad a,b,c,e\ge0,\quad s\ge1.
\]
All these parameters are unrestricted within the displayed family.

For the physicists' Hermites \(H_j\),
\[
\operatorname{Wr}(H_n,H_{n+1})(X)=2^{n+1}W_n(\sqrt2X).
\]
The theorem therefore also gives complete irreducibility families for the height-two generalized Hermite (Painlevé IV) rectangles.

**Theorem 1A (every positive rational scaling).** For every \(d\in\mathcal D\setminus\{1\}\), every \(s\ge1\), \(n=ds^2-1\ge1\), and **every** positive rational number \(c\),
\[
\boxed{W_n(\sqrt c\,X)=R_n(cX^2)\text{ is irreducible over }\mathbb Q.}
\]
Here \(W_n(X)=R_n(X^2)\). The same conclusion holds for \(d=1\) whenever \(n\) is odd. Thus the fifteen added squareclasses are complete even with an unrestricted positive rational Gaussian scaling parameter.

**Corollary 1B (nonzero scalings and conjugate rectangles).** If
\[
d\in\{3,5,7,15,21,35,105\},\qquad s\ge1\text{ is odd},\qquad n=ds^2-1,
\]
then \(n\) is even and \(R_n(cX^2)\) is irreducible over \(\mathbb Q\) for **every nonzero rational** \(c\). In particular this includes \(W_n(iX)\) and \(W_n(i\sqrt2X)\), with \(i^2=-1\). By Hermite conjugate-partition duality, the normalized Wronskians for the conjugate partition \((2^n)\) are nonzero rational multiples of these two polynomials in the probabilists' and physicists' conventions, respectively. Thus all seven conjugate rectangle families are irreducible in both conventions for every odd positive \(s\).

**Corollary 1C (all input powers at every signed power-of-two scale).** Under the hypotheses of Corollary 1B, for every \(a\in\mathbb Z\), \(u\ge1\), and \(\varepsilon\in\{1,-1\}\),
\[
\boxed{R_n(\varepsilon2^aX^{2u})\text{ is irreducible over }\mathbb Q.}
\]
In particular all four Wronskian normalizations in Corollary 1B remain irreducible after every substitution \(X\mapsto X^u\). All integer parameters in this corollary are unrestricted within the displayed ranges.

## 1. Elementary identities and positivity

The derivative identity \(\operatorname{He}_j'=j\operatorname{He}_{j-1}\) follows inductively from the recurrence. It gives the displayed expression for \(W_n\), and the recurrence also gives
\[
W_n=\operatorname{He}_n^2+nW_{n-1}.
\]
Since \(W_0=1\),
\[
\boxed{W_n(X)=n!\sum_{j=0}^n\frac{\operatorname{He}_j(X)^2}{j!}>0
\quad(X\in\mathbb R).}
\tag{1}
\]
In particular every rational factor of \(W_n\), or of \(W_n(\sqrt2X)\), has even degree.

At zero the Hermite recurrence gives
\[
\boxed{
W_n(0)=
\begin{cases}
(n!!)^2,&n\text{ odd},\\
(n+1)((n-1)!!)^2,&n\text{ even}.
\end{cases}}
\tag{2}
\]
Here the double factorials in (2) are products of odd positive integers.

## 2. The published local input, with its exact application

Grosu–Grosu, Theorem 7(i), says that for a Wronskian Hermite polynomial with empty 2-core, at an odd prime not dividing the Vandermonde of its degree sequence, the largest root valuation is strictly smaller than \(1/(p-1)\). For \((n,n)\), the degree sequence is \((n,n+1)\), its Vandermonde is one, and its 2-core is empty. Therefore
\[
\boxed{0\le v_p(\alpha)<\frac1{p-1}
\quad\text{for every root }\alpha\text{ of }W_n,\quad p>2.}
\tag{3}
\]
The lower bound is monicity. This is the only non-elementary polynomial-arithmetic input in the proof.

The Hermite congruence
\[
\operatorname{He}_{j+p}(X)\equiv X^p\operatorname{He}_j(X)\pmod p
\tag{4}
\]
holds for every odd prime \(p\). To prove it, the explicit formula first gives \(\operatorname{He}_p\equiv X^p\), and the recurrence proves (4) by induction, beginning with \(j=0,1\). Consequently, writing \(n\equiv r\pmod p\), \(0\le r<p\),
\[
\boxed{W_n(X)\equiv X^{2(n-r)}W_r(X)\pmod p.}
\tag{5}
\]
This also follows directly by taking the Wronskian of the two expressions in (4); the common power has exponent divisible by \(p\).

**Local exclusion.** If \(0\le r\le p-2\) and \(n\equiv r\pmod p\), then \(W_n\) has no rational factor of degree
\[
2r+1\le k\le p-1.
\tag{6}
\]
Indeed, (2) shows \(W_r(0)\not\equiv0\pmod p\). Any monic integral factor of degree \(k>2r\) has constant coefficient divisible by \(p\), by reduction of (5). Its roots have total valuation strictly smaller than \(k/(p-1)\le1\), contradicting the positive integral valuation of that constant coefficient.

Every argument in (3)–(6) also applies to \(W_n(\sqrt2X)\) at odd primes: the root scaling has valuation zero; primitive rational factors have leading coefficients dividing the power of two \(2^n\), so their leading coefficients are units at every such prime.

## 3. A dyadic theorem valid at every index divisible by four

**Theorem 2.** If \(4\mid n\), then every root \(\alpha\) of \(W_n\) satisfies
\[
\boxed{v_2(\alpha-1)=\frac14.}
\tag{7}
\]
Thus every factor over \(\mathbb Q_2\), and in particular every rational factor, has degree divisible by four.

**Proof.** Put \(h_j=\operatorname{He}_j(1)\). The recurrence gives
\[
h_{j+1}=h_j-jh_{j-1}.
\]
Starting with \(h_0=h_1=1,h_2=0,h_3=h_4=-2\), induction in blocks of four gives
\[
\begin{aligned}
v_2(h_{4r})&=r,&v_2(h_{4r+1})&=r,\\
v_2(h_{4r+2})&\ge r+2,&v_2(h_{4r+3})&=r+1.
\end{aligned}
\tag{8}
\]
For the induction, with \(j=4r\), \(r\ge1\), the needed identities are
\[
\begin{aligned}
h_{j+1}&=h_j-jh_{j-1},\\
h_{j+2}&=-j(h_j+h_{j-1}),\\
h_{j+3}&=-(2j+2)h_j+j(j+1)h_{j-1},\\
h_{j+4}&=(j-1)(j+2)h_j+2j(j+2)h_{j-1}.
\end{aligned}
\]
The lowest valuations in the first, third, and fourth identities occur uniquely, proving (8).

The Taylor identity is
\[
\operatorname{He}_n(X+1)=\sum_{j=0}^n\binom njh_{n-j}X^j.
\]
When \(4\mid n\), every coefficient has valuation at least \((n-j)/4\). The only residue case in (8) requiring an extra factor is \(n-j\equiv1\pmod4\); then \(j\) is odd and
\[
v_2\binom nj\ge v_2(n)\ge2.
\]
The constant coefficient has valuation exactly \(n/4\).

For arbitrary \(s\), (8) gives the weaker coefficient estimate
\[
v_2([X^j]\operatorname{He}_s(X+1))\ge(s-j-1)/4.
\]
Apply these estimates to
\[
W_n(X+1)=(n+1)\operatorname{He}_n(X+1)^2
-n\operatorname{He}_{n-1}(X+1)\operatorname{He}_{n+1}(X+1).
\]
The first summand has coefficient valuations at least \((2n-j)/4\), with exact constant valuation \(n/2\). The second summand has coefficient valuations at least
\[
v_2(n)+(2n-j-2)/4>(2n-j)/4.
\]
Thus the monic polynomial \(W_n(X+1)\) has a single Newton edge from \((0,n/2)\) to \((2n,0)\). Equivalently, comparison of the unique least-valued term when \(v_2(X)\ne1/4\) proves (7) directly. A monic factor of degree \(k\) has constant valuation \(k/4\), an integer; hence \(4\mid k\). This proves Theorem 2. \(\square\)

## 4. Small and medium factor degrees are excluded uniformly

We use the following theorem of Nair–Shorey: if \(k\ge2\), \(a>100\), and every integer in \(a,\ldots,a+k-1\) is composite, then their product has a prime divisor exceeding \(4.42k\), except when
\[
(k,a)=(2,125),(2,224),(2,2400),(2,4374),(3,350).
\tag{9}
\]
This exact statement is Theorem 18 in Grosu–Grosu, citing the original source.

**Lemma 3.** For every \(n\ge1000\), if \(q_0\) is the largest prime at most \(n\), then \(W_n\) has no rational factor of any degree \(1\le k\le q_0-1\).

For degrees at most ten, apply (9) to \((n-1)n\). A prime factor \(p\ge11\) exists unless \(n=2401,4375\). If \(p\mid n\), (6) excludes degrees through ten. If \(p\mid n-1\), it excludes degrees three through ten. If \(n\) has an odd prime divisor, (6) with residue zero excludes degrees one and two. Otherwise \(n\) is a power of two, so \(4\mid n\) and Theorem 2 supplies that exclusion. At the two exceptional indices, the primes dividing \(n\) and \(n-2\) suffice: use \((7,2399)\) at \(n=2401\), and \((7,4373)\) at \(n=4375\). The numbers 2399 and 4373 are prime.

For \(11\le k\le(2n-1)/3\), put \(h=\lfloor(k+1)/2\rfloor\ge6\). Apply (9), or take an existing prime in the block, to
\[
(n-h+1)\cdots n.
\]
There is a prime divisor
\[
p\ge\min(4.42h,n-h+1)>h.
\]
It divides a unique number \(n-r\) with \(0\le r<h\). Then
\[
2r+1\le2h-1\le k,\qquad p-1\ge k.
\]
The second inequality follows from \(4.42h-1\ge k\) and \(n-h\ge k\). Thus (6) excludes degree \(k\).

Finally, Nagura's theorem gives \(q_0\ge5n/6\). For \((2n-1)/3<k\le q_0-1\), use \(p=q_0\), \(r=n-q_0\). Then \(2r+1\le n/3+1\le k\), and (6) again applies. This proves the lemma.

For the physicists' scaling, the identical proof works whenever \(n\ge1000\) is not a power of two, because all the required arguments then use odd primes only.

## 5. A quadratic nonresidue excludes every remaining factor degree

**Lemma 4.** Suppose \(n\ge3\) and an odd prime \(q\) satisfies
\[
2n/3<q\le n,\qquad \left(\frac{-(n+1)}q\right)=-1.
\tag{10}
\]
Then \(W_n\) has no rational factor of degree in \([q,n]\).

Write \(W_n(X)=\sum c_jX^j\). Formula (2) gives \(v_q(c_0)=2\), and (5) gives
\[
W_n\equiv X^{2q}W_{n-q}\pmod q,
\quad c_{2q}\equiv W_{n-q}(0)\not\equiv0\pmod q.
\]
For \(j<q\), in fact \(q^2\mid c_j\). If \(n>q\), this follows by inserting the Hermite congruence (4) into the expression for \(W_n\): all coefficients below degree \(q\) of each relevant Hermite polynomial are divisible by \(q\). At \(n=q\), the extra factor \(n=q\) in the second summand supplies the second factor of \(q\). For \(q\le j<2q\), we have \(q\mid c_j\). Hence the root valuations of \(W_n\) at \(q\) are exactly \(0\) and \(1/q\), with multiplicities \(2(n-q)\) and \(2q\).

Assume \(W_n=fg\) with \(q\le\deg f\le n\). Both factors have degree at least \(q>2(n-q)\), so each contains positive-valuation roots. Their counts must be multiples of \(q\), because the factors are monic integral. Each therefore contains exactly \(q\) such roots. Writing \(f=\sum a_jX^j\), \(g=\sum b_jX^j\), we get
\[
v_q(a_0)=v_q(b_0)=1,\qquad a_qb_q\not\equiv0\pmod q,
\qquad q\mid a_j,b_j\quad(0\le j<q).
\]
Since \(q\) is odd and \(W_n\) is even, \(c_q=0\). Comparing its coefficient and then the coefficient of \(X^{2q}\) gives
\[
\frac{a_0}q b_q+a_q\frac{b_0}q\equiv0\pmod q,
\qquad c_{2q}\equiv a_qb_q\pmod q.
\]
It follows that
\[
-\frac{c_0/q^2}{c_{2q}}
\equiv\left(\frac{b_0}{qb_q}\right)^2\pmod q.
\tag{11}
\]
For odd \(n\), (2) makes \(c_0/q^2\) a nonzero square modulo \(q\), while \(n-q\) is even and \(c_{2q}\) has squareclass \(n-q+1\equiv n+1\). The ratio in (11) therefore has squareclass \(-1/(n+1)\), which is the same as \(-(n+1)\). For even \(n\), \(c_0/q^2\) has squareclass \(n+1\), whereas \(n-q\) is odd and \(c_{2q}\) is a nonzero square. Again the ratio has squareclass \(-(n+1)\). This contradicts (10).

For \(W_n(\sqrt2X)\), the same proof changes the coefficient \(c_{2q}\) by \(2^q\equiv2\pmod q\). Its corresponding condition is
\[
\left(\frac{-2(n+1)}q\right)=-1.
\tag{12}
\]

Combining Lemmas 3 and 4 gives a useful general criterion: for every \(n\ge1000\), existence of a prime as in (10) proves irreducibility of \(W_n\). Condition (12) gives the scaled conclusion at every non-power-of-two index \(n\ge1000\).

## 6. Prime existence in all sixteen squareclasses

Call a prime \(q>7\) suitable if
\[
q\equiv3\pmod4,\qquad
\left(\frac2q\right)=\left(\frac3q\right)=
\left(\frac5q\right)=\left(\frac7q\right)=1.
\tag{13}
\]
Then for every \(d\in\mathcal D\), both \((-d/q)\) and \((-2d/q)\) equal \(-1\).

The following chain consists of suitable primes:

\[
\begin{aligned}
&839,1151,1559,2351,3359,4919,6719,9791,14159,20879,\\
&31079,46199,68711,102359,152039,226511,336671,501191,\\
&746231,1111151,1655279,2466239,3674639,5474999,8156231,\\
&12150431,18103991,26974919,40191191,59884151,89227319,\\
&132948479,198092831,295157831,439784999,655278599,\\
&976364591,1454781431,2167622351,3229757159,\\
&4812338159,7170383639,10683871439.
\end{aligned}
\tag{14}
\]
Each prime \(q\) supplies the desired interval condition for every integer \(n\) in
\[
q\le n\le\left\lfloor\frac{3q-1}{2}\right\rfloor.
\]
The intervals in (14) overlap except between 1559 and 2351. That gap consists of \(2339\le n\le2350\). The squarefree parts of \(n+1\), in order, are
\[
65,2341,2342,2343,586,2345,2346,2347,587,29,94,2351,
\]
none of which lies in \(\mathcal D\). Thus the chain covers every admissible \(1000\le n<12\cdot10^9\). The accompanying standard-library portion of the verifier checks primality by trial division, all Euler-criterion tests, every overlap, and every integer in the one gap.

For \(n\ge12\cdot10^9\), use Bennett–Martin–O'Bryant–Rechnitzer, Theorem 1.2, in the weaker uniform form
\[
\left|\theta(x;840,839)-\frac{x}{192}\right|
<\frac{x}{160\log x}\qquad(x\ge8\cdot10^9).
\tag{15}
\]
Both \(n\) and \(2n/3\) satisfy the hypothesis. As \(\log(8\cdot10^9)>20\),
\[
\theta(n;840,839)-\theta(2n/3;840,839)
>\frac n{576}-\frac n{1920}>0.
\]
There is therefore a prime \(2n/3<q\le n\) with \(q\equiv-1\pmod{840}\). Quadratic reciprocity shows it satisfies (13).

If \(n+1=ds^2\), then \(q\nmid s\): indeed \(q\le n<3q/2\), so \(n+1\) cannot be a positive multiple of \(q\). Consequently (13) implies (10) and (12).

This completes the infinite range for the probabilists' polynomial.

## 7. Every small index: exact certificates

Exactly 161 indices \(1\le n<1000\) have squarefree part of \(n+1\) dividing 210. The supplied file `wronskian_certificates.json` contains a complete finite-field factor certificate for every one of them (the degree-two polynomial at \(n=1\) needs no modular witness, by positivity).

For every witness prime, the verifier:

1. Reconstructs \(\operatorname{He}_n\) and \(\operatorname{He}_{n+1}\) from their explicit factorial coefficient formula, independently of the recurrence used during certificate generation.
2. Forms their Wronskian, checks the product of the supplied finite-field factors, and checks squarefreeness.
3. Proves each supplied factor irreducible by Rabin's criterion, using modular Frobenius composition and polynomial gcd.
4. Intersects the possible factor degrees obtained as subset sums of the finite-field factor degrees, beginning with the even degrees at most \(n\), justified by (1).
5. Checks that the final intersection is empty and that the list of indices is exactly the required set.

These are exact computations. No numerical root approximation or bounded factor search substitutes for an irreducibility proof. The finite certificates and the infinite argument together prove the first assertion of Theorem 1 for every stated parameter.

## 8. Transfer to the physicists' normalization

Write \(W_n(X)=R_n(X^2)\). Irreducibility of \(W_n\) implies irreducibility of the degree-\(n\) polynomial \(R_n\).

Let \(c>0\) be rational. If \(n\) is odd, \(R_n\) has a real root, and every real root is negative by (1). Hence a root \(\alpha\) has an embedding with \(\alpha/c<0\), so \(\alpha/c\) is not a square in \(\mathbb Q(\alpha)\). If \(n\) is even and \(d>1\), (2) gives
\[
N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha/c)
=\frac{W_n(0)}{c^n}
\in d\,\mathbb Q^{\times2},
\]
which is nonsquare, because \(c^n\) is a rational square when \(n\) is even. Again \(\alpha/c\) is not a square. In both cases a root \(\beta\) of \(cX^2-\alpha\) has degree \(2n\), proving irreducibility of \(R_n(cX^2)=W_n(\sqrt c\,X)\). This proves Theorem 1A, and in particular the physicists' normalization at \(c=2\) in all these cases. If \(n\) is even and \(d>1\), the norm calculation holds without the positivity assumption on \(c\), since \(c^n\) is a square for every nonzero rational \(c\). This proves Corollary 1B. The duality used there is \(\operatorname{He}_{\lambda^\prime}(X)=i^{|\lambda|}\operatorname{He}_{\lambda}(-iX)\); for \(\lambda=(n,n)\), its right side is \((-1)^nW_n(iX)\).

It remains only the case \(d=1\), \(n=s^2-1\) even. For \(n\ge1000\), this \(n\) cannot be a power of two: \((s-1)(s+1)=2^a\) with odd \(s\) forces \((s-1,s+1)=(2,4)\), hence \(n=8\). Thus the scaled versions of Lemmas 3 and 4 apply, with the suitable prime just constructed, proving the entire infinite range.

The small remaining indices are exactly
\[
8,24,48,80,120,168,224,288,360,440,528,624,728,840,960.
\]
Their exact certificates are in `wronskian_physics_certificates.json`; the corresponding verifier performs the same independent reconstruction, Rabin tests, product checks, and degree-set intersection. This proves the second assertion in every parameter and completes Theorem 1. \(\square\)

## 9. Proof of strong irreducibility at every signed power-of-two scale

We first record a norm lemma. If \(f\in\mathbb Q[X]\) is irreducible, \(\alpha\) is one of its roots, and the greatest common divisor of the nonzero prime valuations of \(N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)\) is one, then \(f(X^u)\) is irreducible for every \(u\ge1\). Indeed, let \(\beta^u=\alpha\), \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\beta)\), and \(r=[L:K]\le u\). Taking norms gives
\[
N_{L/\mathbb Q}(\beta)^u=N_{K/\mathbb Q}(\alpha)^r.
\]
Hence \(u\mid r\,v_p(N_{K/\mathbb Q}(\alpha))\) for every prime \(p\). Their gcd is one, so \(u\mid r\). Consequently \(r=u\), and \([\mathbb Q(\beta):\mathbb Q]=u\deg f\), as required.

Now let \(n=ds^2-1\) be even with \(d>1\), as in Corollary 1B. Write
\[
C=W_n(0)=(n+1)((n-1)!!)^2.
\]
For any prime \(p\mid d\), \(v_p(C)\) is odd. There is also an odd prime \(q\) with \(n/2<q<n\) whenever \(n\ge4\). For \(n\ge30\), this follows from Nagura's theorem applied at \(5n/6\); for \(4\le n<30\), the primes \(3,5,7,11,13,17\) give the required intervals directly. This prime occurs exactly once in \((n-1)!!\), and cannot divide the odd integer \(n+1\), since \(q<n+1<2q\). Thus \(v_q(C)=2\). The gcd of all odd-prime valuations of \(C\) therefore divides two and an odd integer, so it equals one. The only smaller admissible even index is \(n=2\), where \(C=3\), giving the same conclusion.

For \(c=\varepsilon2^a\), Corollary 1B proves that \(f(X)=R_n(cX^2)\) is irreducible. Its root norm is
\[
\frac{C}{c^n}.
\]
All odd-prime valuations are unchanged from those of \(C\), so their gcd is still one. The norm lemma proves that \(R_n(cX^{2u})\) is irreducible for every \(u\ge1\), completing Corollary 1C.

The signed power-of-two restriction in this strong conclusion cannot simply be dropped. For \(n=2\), the unrestricted positive scale \(c=9\) still gives an irreducible polynomial \(W_2(3X)\), by Theorem 1A, but its cubic input substitution factors:
\[
W_2(3X^3)=81X^{12}+3
=3(3X^4+1)(9X^8-3X^4+1).
\]

## 10. Exact verification record

The complete certificate sets were independently replayed, including direct reconstruction from factorial coefficients rather than the generating recurrence.

| Certificate set | Indices | Modular witnesses | Irreducible factors checked | Replay time |
|---|---:|---:|---:|---:|
| Probabilists’ Wronskians | 161 | 617 | 5,049 | 133.957 seconds |
| Remaining physicists’ Wronskians | 15 | 62 | 514 | 30.191 seconds |

The first replay also verified all 43 primes in the interval-covering chain by trial division, all required quadratic characters, the interval coverage and the exact admissibility gap. These timings describe one execution and are not mathematical assumptions.

Reproduce the verification, with Python and `python-flint` installed, by running:

```text
python wronskian_certificates.py verify
python wronskian_physics_certificates.py verify
```

The programs read `wronskian_certificates.json` and `wronskian_physics_certificates.json` from their own directory. Generation routines may call a finite-field factorization algorithm; the `verify` mode does not trust those factorization outputs and separately proves each factor irreducible by Rabin’s criterion. The index at n=1 is settled directly by positivity and degree two.

## References

1. C. Grosu and C. Grosu, *The irreducibility of some Wronskian Hermite polynomials*, Indagationes Mathematicae **32** (2021), 456–497, DOI <https://doi.org/10.1016/j.indag.2020.12.004>. Author preprint: https://arxiv.org/pdf/2007.00065 . Theorem 7(i) is used precisely in (3). The proof of their Theorem 1 is the starting point for the quadratic-nonresidue extension, while Theorem 2 above removes its small-factor restriction.
2. S. G. Nair and T. N. Shorey, *Lower bounds for the greatest prime factor of product of consecutive positive integers*, Journal of Number Theory **159** (2016), 307–328, DOI <https://doi.org/10.1016/j.jnt.2015.07.014>; cited as reference [33] and Theorem 18 in Grosu–Grosu. The exact exceptional blocks are retained in (9).
3. J. Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy **28** (1952), 177–181. https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf . Used only for the standard \((x,6x/5)\) interval for \(x\ge25\).
4. M. A. Bennett, G. Martin, K. O'Bryant and A. Rechnitzer, *Explicit bounds for primes in arithmetic progressions*, Illinois Journal of Mathematics **62** (2018), 427–532. https://arxiv.org/pdf/1802.00085 . Theorem 1.2, published p. 431, together with (1.10)–(1.11), gives the stronger constant 1/840 at modulus 840 and threshold 8·10^9; we deliberately use the weaker uniform form (15). Published author PDF: https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf .

5. N. Bonneux and M. Stevens, *Recurrence Relations for Wronskian Hermite Polynomials*, SIGMA **14** (2018), 048, 29 pages; Proposition 3.8 gives the conjugate-partition identity used in Corollary 1B. https://doi.org/10.3842/SIGMA.2018.048 ; author preprint https://arxiv.org/pdf/1801.07980 .


\clearpage

# Verification, provenance, and how to use the source archive

## 1. What is proved, and what is a diagnostic

Every theorem in this dossier has a proof covering its entire displayed parameter range. The numerical examples and bounded symbolic checks are diagnostics for identities and exceptional cases. They are not used to infer an infinite assertion.

There are two explicit finite portions of proofs. The signed Hermite group argument has a small table of prime choices, two modular splitting calculations, and two discriminants. The Wronskian argument proves an infinite range by local factor-degree exclusions and explicit prime distribution, then uses exact certificates for every index below its threshold. These finite portions are part of the proof and have reproducible verifiers.

The source archive contains all chapters, the family index, the verification programs, the exact certificates, and a SHA-256 manifest. The programs and their corresponding JSON files are kept in their original relative directories. No uploaded source article is needed to replay a certificate.

## 2. Exact proof certificates

| Certificate | Complete range | What is verified |
|---|---|---|
| Signed Hermite kernel | All 24 finite prime-choice rows, two small modular cases, and the two remaining discriminants | Trial division, exact modular root and square tests, and exact fraction-free Sylvester determinants |
| Probabilists' diagonal Hermite Wronskians | All 161 admissible indices below 1000 | 617 modular witnesses and 5,049 individual finite-field irreducibility checks |
| Remaining physicists' diagonal Hermite Wronskians | All 15 remaining small indices | 62 modular witnesses and 514 individual finite-field irreducibility checks |
| Suitable-prime interval chain | All 43 listed primes and all interval gaps | Trial-division primality, Euler-criterion character tests, exact overlap inequalities, and the complete admissibility check in the one gap |

The Wronskian certificate verifier reconstructs each polynomial from the explicit factorial formula for Hermite coefficients and then takes a derivative Wronskian. Certificate generation uses the three-term recurrence instead. This provides a separate check on the polynomial being certified.

For every supplied finite-field factor \(g\) of degree \(d\), the verifier checks the exact Rabin criterion
\[
X^{p^d}\equiv X\pmod g,
\qquad
\gcd\bigl(g,X^{p^{d/r}}-X\bigr)=1
\quad\text{for each prime }r\mid d.
\]
It also multiplies all factors back, checks squarefreeness, and intersects the subset-sum sets of possible rational factor degrees. Positivity excludes odd rational factor degrees. An empty intersection excludes every remaining proper degree. Thus the verifier checks a proof certificate, rather than trusting a factorization command's irreducibility label.

Run the proof verifiers from the archive root with Python 3 and `python-flint` installed:

```text
python arithmetic/verify_hermite_input.py
python arithmetic/wronskian_certificates.py verify
python arithmetic/wronskian_physics_certificates.py verify
```

The first command uses only the Python standard library. The two Wronskian commands use `python-flint` for exact modular polynomial arithmetic. Their `verify` modes read the supplied JSON certificates and independently validate them. The generation modes are not needed.

## 3. Symbolic diagnostics and independent proof checking

The Salem--Boyd diagnostic checks all 1,326 combinations with \(2\le N\le40\), \(-8\le t\le8\), and both signs, including the complete cyclotomic parts and every low-degree multiplicity. The Chebyshev diagnostic checks all four Laurent identities, the endpoint factorization tables, integer-parameter exceptions, and examples of the all-power theorem. Their correctness in unrestricted degrees follows from the proofs.

The Stern diagnostics check the three exact unit-circle inequalities, the recurrence identities for the six offset families, the five-point distance identities, the reciprocal gcd certificates, and the exhaustive index classification through 10,000. The Euclidean descent in the proof establishes that classification for all indices. The sparse residuals are covered by a uniform factor-flip argument, and the prime-leading residuals by the unit-disk argument.

The generic diagnostics check the finite-series normalizations, parameter reversals, q-recurrences, and representative power compositions. The proofs give exact statements in every degree; no generic result is inferred from a list of numerical parameter choices. In particular the Jacobi argument is verified at the level of its full finite sum, discriminant specialization, and infinity limit.

The final Newton-basis chapter has a separate exact diagnostic with 260 checks of the Hahn and q-Hahn normalizations, the two reciprocal limits, the split parameter fiber, and the last-term specialization used in the content argument. Its theorem covers every fixed integer cutoff and every admissible degree by the written valuation and branch-locus proof. The fixed-cutoff diagnostic is `generic/verify_fixed_cutoff_hahn.py`, with its record `generic/fixed_cutoff_hahn_diagnostics.json`.

Every main chapter was read independently against its defining formulas and its key intermediate lemmas. The final check specifically included the following points:

* the distinction between a polynomial's coordinate and the auxiliary square-root or q-lattice coordinate;
* the two orientations of the Charlier polynomial and their different Galois arguments;
* preservation of positive factor degree when applying Gauss's lemma in the opposite variable order;
* exact parameter fields for continuous q-Hahn and q-Meixner--Pollaczek, including the latter's quadratic extension;
* every exception in the integer Salem--Boyd and Chebyshev classifications;
* the separation of the infinite Wronskian argument from the exhaustively certified finite range.

The archive's `arithmetic/source_ledger.md` and `generic/source_and_scope_ledger.md` give the theorem-by-theorem input ledger. The mathematical arguments are in the chapters themselves.

## 4. Comparison with the consulted Atlas

The catalogue consulted is
https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html .
Its retrieved HTML has SHA-256 digest

```text
5bbf2af50c35a32c42aa01460c879667b646cfdeedc4e44a358011f621df2e21
```

The comparison uses the displayed entry text. The principal extensions are the complete integer specializations of linear-seed Salem--Boyd and quasi-Chebyshev families; arbitrary composition theorems for generic orthogonal families; further complete Stern families; and fifteen additional squareclasses for diagonal Hermite Wronskians, with the stated normalization and scaling extensions.

The authoritative rational-composition index has exactly 23 distinct Atlas family identifiers. An alternative proof of a family does not count it twice. Charlier, Laguerre, the three q-Hermite families, Rogers--Szegő, and Stieltjes--Wigert are separate composition/classification theorems and are not included in that count.

Within that same index, the Hahn and q-Hahn results are strengthened to every fixed integer cutoff \(N\ge1\), every degree \(1\le n\le N\), and every fixed nonconstant rational composition. Their two shape parameters remain independent. The q-Hahn result permits every fixed nonzero q that is not a root of unity. These statements follow from the general three-list Newton-basis theorem proved in the dedicated chapter.

The complete ranges proved here do not assert irreducibility for all numerical specializations of generic parameters, all Stern indices, or arbitrary Hermite partitions. Likewise no unrestricted all-pairs exponential Padé theorem is deduced. These distinctions are part of the theorem statements, not unproved cases hidden inside them.

Historical priority for the extensions has not been established. The results are presented as proofs and extensions relative to the consulted catalogue, with established ingredients attributed explicitly.

## 5. Principal references

1. NIST Digital Library of Mathematical Functions, §§18.5, 18.20, 18.23, 18.25--18.28. Standard finite sums, recurrences, and polynomial coordinates. https://dlmf.nist.gov/18
2. R. Koekoek and R. F. Swarttouw, *The Askey-scheme of hypergeometric orthogonal polynomials and its q-analogue*, report 98-17. https://arxiv.org/abs/math/9602214
3. E. Hironaka, *Salem--Boyd sequences and Hopf plumbing*, Osaka Journal of Mathematics **43** (2006), 497--516. DOI <https://doi.org/10.18910/8978>. https://ir.library.osaka-u.ac.jp/repo/ouka/all/8978/1781ojm.pdf
4. M. Filaseta and I. Solan, *An extension of a theorem of Ljunggren*, Mathematica Scandinavica **84** (1999), 5--10. DOI <https://doi.org/10.7146/math.scand.a-13928>. The positive few-term case needed here is also proved directly. https://journals.msp.org/mscand/article/download/968/967/999
5. K. Dilcher and L. Ericksen, *Reducibility and irreducibility of Stern (0,1)-polynomials*, Communications in Mathematics **22** (2014), 77--102. https://dml.cz/manakin/handle/10338.dmlcz/143908
6. M. Ulas and O. Ulas, *On certain arithmetic properties of Stern polynomials*, arXiv:1102.5109. https://arxiv.org/abs/1102.5109
7. S. Laishram and T. N. Shorey, *Irreducibility of generalized Hermite--Laguerre polynomials III*, Journal of Number Theory **164** (2016), 303--322. DOI <https://doi.org/10.1016/j.jnt.2016.01.003>. https://www.isid.ac.in/~statmath/2015/isid201517.pdf
8. S. Laishram, *On the Galois groups of generalized Laguerre polynomials*, Hardy--Ramanujan Journal **37** (2014), 8--12, Theorem 1.1. DOI <https://doi.org/10.46298/hrj.2014.1317>. https://hrj.episciences.org/1317/pdf#page=1
9. J. Cullinan and F. Hajir, *Primes of prescribed congruence class in short intervals*, Integers **12** (2012), A56, 4 pp. Published p. 2 states the modulo-four consequence used here: for every real \(x\ge7\), \((x,2x]\) contains a prime in each odd residue class modulo four. Published paper: https://math.colgate.edu/~integers/m56/m56.pdf . Author preprint: https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf .
10. C. Grosu and C. Grosu, *The irreducibility of some Wronskian Hermite polynomials*, Indagationes Mathematicae **32** (2021), 456--497. DOI <https://doi.org/10.1016/j.indag.2020.12.004>. https://arxiv.org/abs/2007.00065
11. S. G. Nair and T. N. Shorey, *Lower bounds for the greatest prime factor of product of consecutive positive integers*, Journal of Number Theory **159** (2016), 307--328. DOI <https://doi.org/10.1016/j.jnt.2015.07.014>. The exact prime-block statement used is also reproduced as Grosu--Grosu, Theorem 18.
12. J. Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy **28** (1952), 177--181. https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf
13. M. A. Bennett, G. Martin, K. O'Bryant and A. Rechnitzer, *Explicit bounds for primes in arithmetic progressions*, Illinois Journal of Mathematics **62** (2018), 427--532, Theorem 1.2. https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf
14. N. Bonneux and M. Stevens, *Recurrence Relations for Wronskian Hermite Polynomials*, SIGMA **14** (2018), 048, Proposition 3.8. DOI <https://doi.org/10.3842/SIGMA.2018.048>. https://arxiv.org/abs/1801.07980
15. L. Bartholdi and T. G. Ceccherini-Silberstein, *Growth series of some hyperbolic graphs and Salem numbers*, Geometriae Dedicata **90** (2002), 107--114, §3, Proposition 6 and Theorem 1. DOI <https://doi.org/10.1023/A:1014902918849>. https://arxiv.org/abs/math/9910067
16. J. McKee and C. Smyth, *Short Salem polynomials*, arXiv:2605.19013v1 (2026), Table 3. https://arxiv.org/html/2605.19013v1
17. S. Streeter, *Hilbert property for double conic bundles and del Pezzo varieties*, Mathematical Research Letters **28** (2021), 271--283, Lemma 2.8. DOI <https://doi.org/10.4310/MRL.2021.V28.N1.A11>. https://purehost.bath.ac.uk/ws/files/220934569/MRL_28_01_A11.pdf
18. J. Gutiérrez and J. Jiménez Urroz, *On some classes of irreducible polynomials*, Journal of Symbolic Computation **105** (2021), 64--70, §2, Proposition 1. DOI <https://doi.org/10.1016/j.jsc.2019.08.005>. https://arxiv.org/abs/1903.08441
19. D. J. Grubb, *Factoring Chebyshev Polynomials*, Fibonacci Quarterly **52** (2014), 360--366, Theorems 2.1, 2.4, and 2.6. DOI <https://doi.org/10.1080/00150517.2014.12427886>. https://fq.math.ca/Papers1/52-4/DJGrubb4282014.pdf
20. D. Stankov, *On linear combinations of Chebyshev polynomials*, Publications de l'Institut Mathématique **97(111)** (2015), 57--67. https://arxiv.org/abs/1311.2230
