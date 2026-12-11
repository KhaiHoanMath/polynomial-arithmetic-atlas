---
title: "Complete irreducibility families: further results"
subtitle: "Integer Laguerre through 2160, universal compositions, and periodic Stern and Lucas polynomials"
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
  - \usepackage{fancyvrb}
  - \DefineVerbatimEnvironment{verbatim}{Verbatim}{fontsize=\small}
  - \usepackage{amsmath,amssymb,mathtools}
  - \setlength{\emergencystretch}{3em}
  - \newcommand{\Disc}{\operatorname{Disc}}
  - \newcommand{\Res}{\operatorname{Res}}
  - \makeatletter\renewcommand{\@pnumwidth}{2.7em}\renewcommand{\@tocrmarg}{3.7em}\makeatother
---

# Results, fields, and exact scope

This dossier gives complete irreducibility and factorization theorems for the explicitly defined infinite families below. Every degree in each stated family is covered. All exceptional cases within each scope are identified; all finite arithmetic certificates are included in the accompanying source archive, together with independent replay programs.

The starting point is the current [Polynomial Arithmetic Atlas](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html), inspected on 11 December 2026 and compared with the attached earlier results and previous proof dossier. The current catalogue contains 540 entries. Some additions settle further arithmetic families inside broader partial entries. Others strengthen already established generic irreducibility to every fixed admissible shape or to arbitrary compositions. The exact fields are part of each theorem.

In particular, an assertion over $\mathbb C(T)$ leaves $T$ transcendental. It does not assert irreducibility at every numerical value of $T$. By contrast, the integral Laguerre and Stern results are over $\mathbb Q$, with all their displayed parameters numerical.

## 1. Complete arithmetic families from integral Laguerre

Put
\[
 f_{n,a}(X)=(-1)^n n!L_n^{(a)}(X).
\]
For every integer $0\le a\le2160$ and every $n\ge2$, the polynomial
\[
 f_{n,a}(X^d),\qquad d\ge1,
\]
is irreducible over $\mathbb Q$, except precisely at
\[
 (n,a)=(2,m^2-2),\quad2\le m\le46,
 \qquad (n,a)=(4,5),(4,23).
\]
Every exceptional factorization is explicit, and each of its displayed factors remains irreducible under every power substitution. Degree one has the exact ordinary binomial criterion.

This gives **2115 fixed integer parameters for which every original degree is irreducible**. Beyond the $a\le1000$ range of the October 2026 Das–Dutta–Laishram–Nair preprint, there are **1145 further fixed-parameter families with no exceptional degree**, and **1127 for which every degree and every power substitution is irreducible**.

For an explicit description of the last set, let
\[
\begin{split}
\mathcal A=\{1001,\ldots,2160\}
\setminus\bigl(&\{m^2-2:32\le m\le46\}\\
&{}\cup\{1023,1088,1155,1224,1295,1330,1368,1443,\\
&\hspace{4.8em}1520,1599,1680,1727,1763,1848,1935,\\
&\hspace{4.8em}2024,2047,2115\}\bigr).
\end{split}
\]
Then $|\mathcal A|=1127$, and for every $a\in\mathcal A$ and every $n,d\ge1$, all three polynomials
\[
 L_n^{(a)}(X^d),\qquad
 R_{n,a}(X^d),\qquad
 \frac{\mu(K_{n,n+a};X^d)}{X^{ad}}
\]
are irreducible over $\mathbb Q$. Here
\[
 R_{n,a}(U)=\sum_{j=0}^n j!\binom nj\binom{n+a}{j}U^j.
\]
The same chapter completely classifies the remaining parameters in $0\le a\le2160$, including their exceptional factors.

The proof combines a new short local Newton-polygon reduction with two published Laishram–Shorey theorems, Lehmer's finite Pell reduction, exact finite certificates, and the Erdős–Selfridge theorem. It does not use an assumed large-degree cutoff or an unchecked finite list.

## 2. A uniform theorem for all Newton polynomial substitutions

Fix distinct complex nodes $c_0,\ldots,c_{n-1}$ and constants $\gamma_j$, with
\[
 \gamma_0\gamma_1\gamma_n\ne0.
\]
Set
\[
 F(T,Y)=\sum_{j=0}^n\gamma_j
 \prod_{i<j}(Y-c_i)\,T^{n-j}.
\]
For every nonconstant polynomial $G\in\mathbb C[X]$ and every $b\ge1$,
\[
 \boxed{F(T^b,G(X))\text{ is irreducible over }\mathbb C(T)
 \quad(n\ge3).}
\]
Intermediate coefficients may vanish. The degree is $n\deg G$. At $n=2$, the only reducible case is the conjunction
\[
 \gamma_1^2=4\gamma_0\gamma_2,\qquad G-c_0\in\mathbb C[X]^2;
\]
there are exactly two explicitly described irreducible factors for every $b$. Degree one has the complete divisor-gcd factorization.

Under the same three-coefficient assumption, the stronger conclusion holds for **every rational** $G=U/V$ in every degree $n\ge5$:
\[
 \boxed{V^nF(T^b,U/V)\text{ is irreducible over }\mathbb C(T).}
\]
The universal cutoff five is sharp, as proved by a fully explicit degree-four rational counterexample.

The structural input is the Guralnick–Müller genus comparison. The new family arguments calculate the ramification, deal with the genus-zero case through the unique place at infinity of a polynomial map, and exclude all parameter powers through local orders at two or four distinct fibers. All these steps are proved in the two Newton chapters.

## 3. Meixner and the classical Charlier–Laguerre pair

For every fixed complex Meixner shape $a$ with $(a)_n\ne0$, define the polynomial normalization
\[
 \mathcal M_{n,a}(Y,c)=(a)_n c^nM_n(Y;a,c).
\]
For every nonconstant rational $G=U/V$ and every $b\ge1$,
\[
 V^n\mathcal M_{n,a}(G,c^b)
\]
is irreducible over $\mathbb C(c)$ for every $n\ge3$. At $n=2$, it is reducible exactly when $G(G+a)$ is a square; then there are exactly two irreducible factors, for every $b$. Degree one and all singular continued shapes have complete explicit factorizations. Every fixed Krawtchouk cutoff $N\ge n$ is included through $a=-N$, with the exact parameter coordinate specified.

For Charlier and Laguerre, every rational spectral substitution and every parameter power is likewise classified in every degree:
\[
 V^nC_n(G;T^b),\qquad V^nL_n^{(T^b)}(G).
\]
Both are irreducible over $\mathbb C(T)$ for every $n\ge4$. The cubic exceptions are exactly the rational maps factoring through
\[
 R(Z)=\frac{Z^3}{3Z+2}\quad\text{(Charlier)},\qquad
 S(Z)=\frac{Z(Z+1)(Z+2)}{3Z+2}\quad\text{(Laguerre)}.
\]
Their full two- or three-factor classifications are explicit and remain unchanged under every parameter power. The degree-two chapter gives every square obstruction, including those first introduced by an even parameter power; degree one is again a divisor-gcd calculation.

The common curve has exact genus
\[
 g_n=\left\lfloor\frac{(n-2)^2}{4}\right\rfloor.
\]
For $n\ge2$, this is also the least possible genus of a base curve that can destroy irreducibility in either projection. The genus threshold is therefore exact, not just sufficient.

## 4. Basic hypergeometric families

At every fixed nonzero complex $q$ that is not a root of unity, the Newton polynomial theorem gives complete classifications under every polynomial spectral substitution and every power of the natural parameter for:

| Family | Other fixed data |
|---|---|
| q-Meixner | Every admissible fixed shape $B$ |
| q-Charlier | No additional fixed shape |
| Quantum q-Krawtchouk | Every integer cutoff $N\ge n$ |
| Affine q-Krawtchouk | Every integer cutoff $N\ge n$ |
| Al-Salam–Carlitz I | No additional fixed shape |
| Al-Salam–Carlitz II | No additional fixed shape |

For all six families every degree $n\ge3$ is irreducible. The normalized coefficient table gives every exceptional locus in degree two, the two irreducible factors there, and the full degree-one rule.

The later chapters strengthen this to **all rational spectral substitutions for all six families**, simultaneously with all parameter powers. Every degree $n\ge4$ is irreducible for every admissible fixed shape. For ASC I and q-Charlier, the only exceptional fixed values of $q$ in degree three satisfy
\[
 9q^4+10q^3+6q^2+3q-1=0.
\]
At those four values, explicit rational parametrizations give every reducible substitution and every factor. For ASC II replace $q$ by $q^{-1}$. For q-Meixner an explicit cubic polynomial $\Sigma(q,B)$ gives exactly the exceptional fixed-shape locus in degree three; its rational parametrization yields every reducible substitution. Quantum and affine q-Krawtchouk follow by their exact standard transformations. The low-degree square tests, including the special q-Charlier value $q=-1/3$, are fully treated. The proof that every admissible quartic has positive genus includes a small exact resultant and Bézout certificate, independently verified by a second implementation. Exact standard transformations also transfer the complete rational-substitution classification to q-Laguerre in its multiplicative shape coordinate and to big q-Laguerre with every admissible fixed second shape. The latter includes a complete explicit factorization at shape zero.

## 5. Entire periodic Stern families and an unbounded Lucas family

Let
\[
 S_0=0,\quad S_1=1,\quad S_{2n}=XS_n,\quad S_{2n+1}=S_n+S_{n+1}.
\]
The periodic-word chapter determines every irreducible factor and multiplicity for
\[
 \boxed{S_{\,2^h b(2^{rk}-1)/(2^r-1)}(X),\qquad
 1\le r\le4,\quad1\le b<2^r,\quad k\ge1,\ h\ge0.}
\]
Thus the word length is bounded, while the repetition count and polynomial degree are unbounded. All nonzero binary words of each stated length are included.

The broader Lucas theorem proves complete factorization for every integer $a\ge-1$ and every $k\ge1$ in
\[
 U_0^{(a)}=0,\quad U_1^{(a)}=1,\quad
 U_{k+1}^{(a)}=(X^2+aX+1)U_k^{(a)}-X^3U_{k-1}^{(a)}.
\]
It is irreducible exactly when $k$ is prime, except for
\[
 (a,k)=(2,2),\qquad(-1,3).
\]
Every composite-index factorization is given by explicit real-cyclotomic norm polynomials, with the single exceptional block explicitly factored. In particular, every block $B_{a,d}$ with $a\ge0$ and $d\ge3$ is irreducible, with no exceptions and with both indices unbounded. The companion sequence $V_0=2,V_1=X^2+aX+1$ with the same recurrence is also completely factored: $V_k$ is irreducible exactly when $k$ is a power of two, except $(a,k)=(2,1)$.

One consequence is the complete alternating-octal Stern family:
\[
 \boxed{S_{(8^k-(-1)^k)/9}\text{ is irreducible precisely when }
 k\text{ is prime and }k\ne3.}
\]
The proof also covers every trailing power of two and an entire six-digit periodic word class. The arithmetic argument uses algebraic units, integer norms, and an explicitly proved cyclotomic trace norm formula.

## 6. Further complete coefficient and graph families

The quartic chapter first classifies every two-integer coefficient polynomial $X^4-tX^3+aX^2+1$, including all exceptional factors, and in particular every
\[
 (X^2+1)^2-aX^3,\qquad
 (X^4+1)^2-aX^6,\qquad a\in\mathbb Z,
\]
including all infinite exceptional coefficient sets in the octic case. It also gives complete rational norm pullbacks for monic irreducible inputs with all conjugates in $[-4,4]$, five shifted real-cyclotomic families, and a three-parameter cubic norm family with every allowed coefficient included. A separate norm-transfer chapter extends the cubic and quartic arguments to totally real algebraic-integer coefficients, with exact factorization on every exceptional locus.

Finally, the Ihara–Hashimoto observation settles the irreducibility question for the entire finite undirected graph family: a forest has Ihara reciprocal one; every cyclic graph has a factor $(1-u)^2$. Every positive-degree Hashimoto characteristic polynomial is reducible. This is a completion of the irreducibility column, with a short direct circulation proof.

## 7. How to read the claims

The full unrestricted Padé/Hajir two-index problem, arbitrary Stern indices, and all nonnegative integer Laguerre shapes are not asserted here. The results are complete for the exact families defined above. Existing generic seed theorems and published structural inputs are credited in the relevant chapters. The proofs establish the stated mathematics; a separate historical-priority claim would require a broader bibliographic comparison.

The source archive includes the individual proof chapters, their combined LaTeX source, a precise Atlas correspondence index, exact symbolic identity checks, and the arithmetic certificate generators and independent replay programs. Exploratory computations and abandoned parameter bounds are omitted from the deliverable.


\clearpage

# Integral Laguerre, rectangular rook, and complete bipartite matching polynomials: a complete bounded-parameter theorem

## Scope and attribution

For **every integer parameter \(0\le a\le2160\)**, the theorem below determines irreducibility in **every degree \(n\ge1\)**. For \(n\ge2\), it also gives the complete irreducible factorization after **every power substitution \(X\mapsto X^d\), \(d\ge1\)**. There is no unverified finite list.

Laishram–Shorey (2011) proved the base result for \(0\le a\le50\). Das–Dutta–Laishram–Nair, arXiv:2610.10614v1 (7 October 2026), announce the extension to \(a\le1000\). The present argument independently replaces the delicate local Newton-polygon reductions and every finite computation in that preprint; it also rechecks \(a=0,\ldots,50\) and proves the larger range \(a\le2160\). This is an extension of a bounded parameter range, not a claim to resolve all nonnegative integral parameters. No historical priority beyond the literature actually checked is claimed.

The arithmetic computation is fully reproducible with Python's standard library:

```
python3 laguerre_certificate_2160.py --bound 2160 --output certificate2160_full
```

It performs exact integer arithmetic, generates every candidate in the rigorously bounded sets, and uses Newton polygons or nonzero polynomial values modulo primes as certificates. It does not call a polynomial factorization routine. The run completed in approximately 4.4 seconds on this workspace.

The separately written checker `replay_laguerre_certificate_2160.py` independently regenerates all candidate sets and verifies every certificate. It uses Legendre factorial valuations instead of valuation recurrences, directly verifies polygon supporting lines instead of rebuilding convex hulls, and evaluates polynomials by a closed Lucas/binomial formula instead of the Laguerre recurrence. It also independently solves all 16383 Pell equations in the finite smooth-number reduction, so no historical exhaustive table is assumed.

## 1. The theorem

Set
\[
f_{n,a}(X)=(-1)^n n!L_n^{(a)}(X)
=\sum_{j=0}^n(-1)^{n-j}\binom nj\frac{(n+a)!}{(a+j)!}X^j.
\]
This is monic with integer coefficients. Put
\[
\mathcal E=\{(2,m^2-2):2\le m\le46\}\cup\{(4,5),(4,23)\}.
\]

**Theorem.** Let \(0\le a\le2160\) and \(n\ge2\) be integers.

1. If \((n,a)\notin\mathcal E\), then \(L_n^{(a)}(X^d)\) is irreducible over \(\mathbb Q\) for every integer \(d\ge1\).
2. For the quadratic exceptions,
   \[
   f_{2,m^2-2}(X^d)
   =(X^d-m(m-1))(X^d-m(m+1)),
   \]
   and these two displayed factors are irreducible for every \(d\ge1\).
3. For the two quartic exceptions,
   \[
   f_{4,5}(X^d)=(X^d-6)(X^{3d}-30X^{2d}+252X^d-504),
   \]
   \[
   f_{4,23}(X^d)=(X^d-30)(X^{3d}-78X^{2d}+1872X^d-14040),
   \]
   and again every displayed factor is irreducible.

For \(n=1\), put \(A=a+1\). Then \(L_1^{(a)}(X^d)=A-X^d\) is irreducible precisely when \(A\) is not a \(p\)-th power in \(\mathbb Z\) for every prime \(p\mid d\). This includes \(A=1\): only \(d=1\) gives irreducibility.

Consequently **2115 fixed-parameter families** in this range are irreducible in every degree: the excluded parameter values are \(5\) and \(m^2-2\), \(2\le m\le46\). In the range \(1001\le a\le2160\), beyond the 2026 preprint, **1145 complete infinite families** have no exceptional degree. Their members remain irreducible after every power substitution when \(n\ge2\). If one also requires every power substitution at \(n=1\), omit the eighteen further parameters \[\begin{gathered}1023,1088,1155,1224,1295,1330,1368,1443,1520,\\1599,1680,1727,1763,1848,1935,2024,2047,2115.\end{gathered}\] this gives **1127 families irreducible for every \(n\ge1\) and every \(d\ge1\)**.

The proof of the base case \(d=1\), including its complete finite certificate, occupies Sections 2–6. Section 7 proves every power case.

## 2. Published inputs

Only the following substantive published inputs are used for the base irreducibility theorem.

**(P1) Laishram–Shorey (2011), Theorem 2.** If \(1\le k\le n/2\) and \(0\le a\le5k\), then \(L_n^{(a)}\) has no degree-\(k\) factor, except \(k=1\) and \((n,a)=(2,2),(4,5)\). We use this only for \(k\ge6\), where there are no exceptions. Their separate base theorem for \(a\le50\) is not needed here.

**(P2) Laishram–Shorey (2005), Theorem 1(a).** For \(k\ge2\),
\[
P(m(m+1)\cdots(m+k-1))>2k
\quad\text{if}\quad
m>\max\left(k+13,\frac{279k}{262}\right).
\]

**(P3) Lehmer (1964), Theorem 1.** Every pair of consecutive 43-smooth integers is obtained from one of 16383 Pell equations \(x^2-2\Delta y^2=1\), where \(\Delta\) ranges over squarefree products of primes at most 43, including 1 and excluding 2, by checking the first 22 multiples of its fundamental positive solution. The exact formulas and two independent implementations are given in the finite Pell reduction chapter and `lehmer_pell_replay_43.py`. Both implementations recompute all 1153 pairs without any size cutoff, giving
\[
N\le421\,138\,799\,640.
\]
Thus the displayed bound is independently derived from the finite-reduction theorem; it is not an assumption about a historical exhaustive table. The full Laguerre replay recomputes it before checking the remaining certificates.

We also use the product theorem for Newton polygons, and the elementary valuation formula \(v_p(m!)=(m-s_p(m))/(p-1)\).

## 3. The independent local Newton argument

The companion note the two-block Newton polygon chapter proves the following statement. The decisive inequality is
\[
13^3=2197>2160+3(13-1)=2196.
\]

**Two-block lemma.** Suppose \(p\ge\max(13,2k+1)\) divides \(n(n-1)\cdots(n-k+1)\), and put
\[
l=n\bmod p<k,\quad u=v_p(n-l),\quad
1\le j_0\le p,\ p\mid a+j_0,\quad t=v_p(a+j_0).
\]
If \(f_{n,a}\) has a factor of degree \(k\), necessarily
\[
u=1,\quad t=2,\quad l<j_0\le k\le j_0+l. \tag{3.1}
\]
In particular, a prime
\[
p\ge\max(47,2k+1)
\]
dividing that final block excludes such a factor. Indeed, (3.1) would imply
\[
a\ge p^2-j_0\ge p^2-k\ge p^2-\frac{p-1}{2}\ge47^2-23=2186,
\]
contrary to \(a\le2160\). Here \(j_0\le k\) strengthens the large-prime exclusion. The endpoint 2160 is the exact uniform range \(a\le13^3-3\cdot13+2\) of the two-block lemma at the smallest prime used in that lemma.

For completeness, the core of the proof is as follows. Define
\[
E(j)=v_p((a+1)\cdots(a+j))-v_p\binom nj.
\]
If \(E(j)/j\ge1/k\), and \(v\) is the largest valuation in the first product, then
\[
E(j)\le v+v_p((j-1)!)<v+\frac j{p-1},
\]
and consequently \(j<2kv\) and \(p^v<2160+(p-1)v\). Therefore \(v\le2\), and every edge of slope at least \(1/k\) lies inside \(j<2p\). In those two blocks the exact values of \(E\) have only the jumps at \(j_0,l+1,p,p+j_0,p+l+1\). Inspection shows that the only possible steep edge is the primitive edge of width \(j_0\) and height 1 in (3.1); the horizontal edge has width \(l\). The other cases allow total factor degree less than \(k\). The companion proof gives every inequality explicitly.

### The general short-slope certificate

For any \(p\ge2k+1\), let \(V\) be the largest nonnegative integer with
\[
p^V\le2160+2kV.
\]
The same estimate shows that a quotient \(E(j)/j\ge1/k\) can occur only for \(j<2kV\). Thus
\[
kE(j)<j\quad\left(1\le j\le\min(n,2kV-1)\right) \tag{3.2}
\]
certifies that every positive Newton slope is below \(1/k\). If \(p\) divides either of the blocks
\[
n(n-1)\cdots(n-k+1),\qquad
(n+a)(n+a-1)\cdots(n+a-k+1),
\]
the horizontal edge has length at most \(k-1\), so (3.2) excludes a degree-\(k\) factor.

All valuations in (3.2) are generated by
\[
E(j)-E(j-1)=v_p(a+j)-v_p(n-j+1)+v_p(j).
\]

## 4. All possible factor degrees \(k\ge24\)

By (P1), only \(a>5k\) remains, so \(k\le431\). Put
\[
T(k)=\max\left(2k+13,\left\lfloor\frac{541k}{262}\right\rfloor\right).
\]
If \(n\ge T(k)\), then (P2), applied to \(m=n-k+1\), produces a prime \(p>2k\) in the final \(k\)-block. Since \(k\ge24\), this prime is at least 53, contradicting the two-block lemma. Thus
\[
2k\le n<T(k).
\]

Set \(s=n+a-k+1\). Since \(a>5k\), one has
\[
6k+2\le s\le2160+T(k)-k.
\]
An exact sieve through 3049 verifies the finite arithmetic statement
\[
P(s(s+1)\cdots(s+k-1))>T(k)-2
\tag{4.1}
\]
for every \(24\le k\le431\) and every \(s\) in this interval. There are exactly **423694 intervals**. The independently written replay checks each assertion by finding a prime larger than \(T(k)-2\) with a multiple in the interval, rather than by factoring the interval's entries.

Choose a prime \(q\) supplied by (4.1). It exceeds \(n-1\) and \(2k\), and is at least 53. It cannot divide any \(a+j\), \(1\le j\le k\): if it also divided \(n+a-i\), \(0\le i<k\), then it would divide the positive integer \(n-i-j<n\), impossible because \(q>n-1\).

For \(q\ge53\),
\[
q^2>2160+2(q-1)\ge2160+4k,
\]
so the short-slope bound has \(V\le1\). A steep quotient would require \(j<2k<q\). In this window, the first multiple of \(q\) in \(a+1,a+2,\ldots\), if any, occurs after index \(k\) and has valuation exactly 1; the latter follows from \(a+j<2160+q<q^2\). Therefore \(E(j)/j<1/k\) throughout the window. Criterion (3.2) excludes the factor.

This proves that every remaining proper factor has degree at most 23.

## 5. Factor degrees \(2\le k\le23\): complete finite closure

If a degree-\(k\) factor exists, every prime divisor of the final \(k\)-block is at most 43, by the two-block lemma and its corollary in Section 3. The Pell computation in (P3) gives the complete set \(\mathcal S\) of 1153 endpoints \(N\) for which \(N(N-1)\) is 43-smooth, without imposing any size cutoff.

A block \(n-k+1,\ldots,n\) of length \(k\ge2\) is entirely 43-smooth if and only if
\[
n,n-1,\ldots,n-k+2\in\mathcal S.
\]
Indeed, each entry of the block belongs to one of these adjacent pairs. Thus every possible degree endpoint is obtained by exact membership tests in this finite Pell list; there is no need to enumerate all smooth numbers below its maximum. The independently written checker instead strips the fourteen primes from every integer in each block and tests whether the residual is 1.

The exact endpoint counts, imposing \(n\ge2k\), are:

| \(k\) | Endpoints | \(k\) | Endpoints |
|---:|---:|---:|---:|
| 2 | 1151 | 13 | 21 |
| 3 | 171 | 14 | 19 |
| 4 | 80 | 15 | 17 |
| 5 | 51 | 16 | 15 |
| 6 | 37 | 17 | 13 |
| 7 | 33 | 18 | 11 |
| 8 | 31 | 19 | 9 |
| 9 | 29 | 20 | 7 |
| 10 | 27 | 21 | 5 |
| 11 | 25 | 22 | 3 |
| 12 | 23 | 23 | 1 |

For each endpoint and each \(0\le a\le2160\), impose (3.1) for every prime \(p\ge\max(13,2k+1)\) in the final block. This leaves exactly **209458 triples \((n,a,k)\)**. The prime 11 is deliberately left to the general certificates, because the uniform two-block estimate at \(p=11\) does not cover this parameter range.

For each triple, try every prime divisor of both final blocks in Section 3. Exactly **209328** are excluded by the short-slope inequalities (3.2). The remaining **130** are excluded by exact full Newton polygons. Each certificate records its prime and every polygon vertex. For an edge of width \(w\) and height \(h\), any factor contribution must be a multiple of
\[
\frac{w}{\gcd(w,h)}.
\]
The verifier adds all admissible contributions up to degree \(k\) and confirms that \(k\) is absent.

These are finite proofs by displayed arithmetic rules, not an assumption that a factorization package succeeded. The complete lists are in `certificate2160_full/nonlinear_short.json` and `certificate2160_full/nonlinear_full.json`. Their independent replay checks every supporting-line inequality directly against every coefficient valuation.

## 6. Linear factors: complete finite closure

### A digit bound on prime powers dividing the degree

Suppose \(a\ge1\), \(m\ge0\), \(p^m\le a<p^{m+1}\), and \(v_p(n)\ge m+1\). Then
\[
E(j)<\frac j{p-1}\qquad(1\le j\le n). \tag{6.1}
\]
To prove this, put \(w=v_p(j)\). If \(w>m\), adding \(a\) to \(j\) causes no interaction between their nonzero digit positions, so
\[
v_p((a+1)\cdots(a+j))=\frac{j-s_p(j)}{p-1}<\frac j{p-1};
\]
subtracting the nonnegative valuation of \(\binom nj\) proves (6.1).

If \(w\le m\), the identity \(j\binom nj=n\binom{n-1}{j-1}\) gives
\[
v_p\binom nj\ge v_p(n)-w\ge m+1-w.
\]
The lowest \(w\) digits of \(a+j\) equal those of \(a\), while there is at least one nonzero digit above them. Therefore
\[
s_p(a)-s_p(a+j)\le(m-w+1)(p-1)-1.
\]
Legendre's formula now gives
\[
E(j)\le\frac{j+(m-w+1)(p-1)-1}{p-1}-(m+1-w)
=\frac{j-1}{p-1},
\]
proving (6.1).

Since \(p\mid n\), the horizontal Newton edge has length zero. For every \(p\), (6.1) excludes a linear factor. Consequently a linear factor forces
\[
v_p(n)\le\lfloor\log_p a\rfloor. \tag{6.2}
\]

### Generating all possible degrees

The case \(a=0\) needs no enumeration. Choose any prime \(p\mid n\). Then \(E(j)\le v_p(j!)<j\) for every \(j\ge1\), and the horizontal edge has length zero. Hence no linear factor exists when \(n\ge2\).

Now let \(1\le a\le2160\). Every prime divisor of \(n\) is at most 43 by the two-block lemma with \(k=1\). For primes \(13\le p\le43\), (3.1) gives
\[
v_p(n)=1,\qquad p^2\mid a+1. \tag{6.3}
\]
For \(p=3,5,7,11\), try each exponent \(1\le u\le\lfloor\log_p a\rfloor\). A necessary condition for a linear factor is that some index \(j\le2V-1\) satisfy
\[
v_p((a+1)\cdots(a+j))-
\max\{0,u-v_p(j)\}\ge j. \tag{6.4}
\]
Indeed, the subtracted quantity is a lower bound for \(v_p\binom nj\), and the finite-window estimate covers every possible slope at least 1. Allowing indices \(j>n\) only enlarges the candidate set, and therefore cannot omit a genuine root.

For \(p=2\), simply allow all exponents in (6.2). Generate every product of the allowed prime powers, independently for every \(1\le a\le2160\). This gives exactly **29332 pairs \((n,a)\)**, with no appeal to the more delicate 3-adic assertions in the 2026 preprint.

The short-slope certificates exclude **28636** pairs. Full Newton polygons exclude another **432**. Exactly **264 pairs** remain.

### A small, exhaustive list of possible integer roots

Every rational root of the monic integer polynomial \(f_{n,a}\) is an integer. All its roots are positive and less than \(4(n+a+1)\). One direct proof uses the symmetric tridiagonal matrix with diagonal
\[
a+1,a+3,\ldots,a+2n-1
\]
and off-diagonal entries \(\sqrt{j(j+a)}\), \(1\le j<n\). Its characteristic polynomial is \(f_{n,a}\) by the three-term recurrence. The matrix is \(BB^{\mathsf T}\), where \(B\) is lower bidiagonal with diagonal \(\sqrt{a+j}\) and subdiagonal \(\sqrt{j-1}\). It is positive definite. Gershgorin's theorem, or the elementary row-sum bound on its largest eigenvalue, gives the stated upper bound.

Write \(r=\operatorname{rad}(n(n+a))\). Every nonleading coefficient is divisible by both \(n\) and \(n+a\), since the coefficient of \(X^{n-j}\), up to sign, is
\[
\binom nj(n+a)_j=(n)_j\binom{n+a}{j}.
\]
Therefore an integer root \(\xi\) must be divisible by \(r\).

All coefficients other than the leading two are divisible by both \(n-1\) and \(n+a-1\). Hence a root also satisfies
\[
\xi^{n-1}\bigl(\xi-n(n+a)\bigr)\equiv0
\pmod{n-1},\qquad
\xi^{n-1}\bigl(\xi-n(n+a)\bigr)\equiv0
\pmod{n+a-1}. \tag{6.5}
\]

For the 264 remaining pairs, the radical and size restrictions give **87239** positive integers to try; (6.5) leaves only **433**. Every one is then evaluated modulo a prime by the exact recurrence
\[
f_{0,a}(X)=1,\quad f_{1,a}(X)=X-a-1,
\]
\[
f_{j+1,a}(X)=(X-(2j+a+1))f_{j,a}(X)-j(j+a)f_{j-1,a}(X).
\]
A single nonzero value proves it is not a root. Exactly **92 true roots** remain, and they are precisely
\[
\xi=m(m\pm1),\qquad(n,a)=(2,m^2-2),\quad2\le m\le46,
\]
together with \((n,a,\xi)=(4,5,6),(4,23,30)\). Their exact vanishing follows from the displayed factorizations in Section 1.

Together with (P1), Sections 4–6 prove the complete base theorem.

## 7. Every power substitution

We use the following elementary consequence of Capelli's composition theorem and the Vahlen–Capelli binomial criterion; precise statements of both appear as Theorems 8.1–8.2 of Abbott (2013).

**Norm lemma.** Let \(g\in\mathbb Q[X]\) be monic, irreducible, and nonconstant, with nonzero constant term. If the prime valuations of \(N=\operatorname{Norm}_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)\), where \(g(\alpha)=0\), have greatest common divisor 1, then \(g(X^d)\) is irreducible for every \(d\ge1\). The norm may have either sign, and valuations may be negative.

Indeed, by Capelli's composition theorem, reducibility is equivalent to reducibility of \(X^d-\alpha\) over \(\mathbb Q(\alpha)\). Capelli's binomial criterion requires either \(\alpha=\beta^p\) for some prime \(p\mid d\), or \(4\mid d\) and \(\alpha=-4\beta^4\). In the first case every rational valuation of \(N\) is divisible by \(p\). In the second case, writing \(r=\deg g\) gives \(N=(-4)^r\operatorname{Norm}(\beta)^4\), so every prime valuation of \(N\) is even. Both possibilities contradict the hypotheses.

For an irreducible \(f_{n,a}\),
\[
N=(a+1)(a+2)\cdots(a+n).
\]
For \(n\ge2\), the Erdős–Selfridge theorem says that a product of at least two consecutive positive integers is never a proper perfect power. Thus its prime valuations have greatest common divisor 1, and the norm lemma proves irreducibility after every power substitution.

For each quadratic exception, the two constants \(m(m-1)\) and \(m(m+1)\) are themselves products of two consecutive integers, so each binomial factor is irreducible for every power substitution.

For the quartic exceptions, the first cubic has no root modulo 5, and the second has no root modulo 11. Thus both are irreducible over \(\mathbb Q\). Their positive norms are
\[
504=2^3\cdot3^2\cdot7,
\qquad
14040=2^3\cdot3^3\cdot5\cdot13,
\]
whose valuation gcd is 1. The linear factors have roots 6 and 30, whose valuations also have gcd 1. The norm lemma therefore proves that every factor displayed in Section 1 remains irreducible under every power substitution.

For \(n=1\), the ordinary rational binomial criterion gives the exact statement in Section 1, since \(a+1\) is positive and the \(-4\)-exception cannot occur.

## 8. Rectangular rook and complete bipartite matching families

For the \(n\times(n+a)\) rectangle, define its rook polynomial by
\[
R_{n,a}(U)=\sum_{j=0}^n j!\binom nj\binom{n+a}{j}U^j.
\]
An elementary reversal gives
\[
R_{n,a}(U)=(-U)^n f_{n,a}(-1/U).
\]
Consequently \(R_{n,a}\) has exactly the same base irreducibility classification. For \(n\ge2\), every irreducible factor remains irreducible under every power substitution: the roots are \(-1/\alpha\), so their rational norm valuations are the negatives of those used in Section 7. The sign of the norm causes no problem for the exceptional \(-4\)-case: its valuations would still all be even, whereas their gcd is 1. Thus the theorem transfers to every \(R_{n,a}(U^d)\), including the explicit reciprocal factors of the exceptional cases.

For \(n=1\), \(R_{1,a}(U^d)=1+(a+1)U^d\). It is irreducible exactly when both conditions hold:

- \(a+1\) is not a \(p\)-th power for any odd prime \(p\mid d\);
- if \(4\mid d\), then \(a+1\) is not of the form \(4b^4\), \(b\in\mathbb Z_{>0}\).

Finally, the matching polynomial of the complete bipartite graph is
\[
\mu(K_{n,n+a};X)
=\sum_{j=0}^n(-1)^j j!\binom nj\binom{n+a}{j}X^{2n+a-2j}
=X^a f_{n,a}(X^2).
\]
After removing the forced factor \(X^a\), its irreducibility and complete exceptional factorization, including every further power substitution, follow immediately from Section 1. In particular, for every fixed integral offset \(a\in[0,2160]\), all degrees are completely settled.

At \(n=1\), the normalized matching core after a further power substitution is \(X^{2d}-(a+1)\). It is irreducible exactly when \(a+1\) is not a \(p\)-th power for every prime \(p\mid2d\).

## References

1. S. Laishram and T. N. Shorey, *Extensions of Schur's irreducibility results*, Indagationes Mathematicae 21 (2011), 87–105. Primary full text: https://arxiv.org/abs/1306.0754 .
2. S. Laishram and T. N. Shorey, *The greatest prime divisor of a product of consecutive integers*, Acta Arithmetica 120 (2005), 299–306. Primary manuscript: https://citeseerx.ist.psu.edu/document?doi=ec88b276c7846a175adda6374976b5960f0b5878&repid=rep1&type=pdf .
3. D. H. Lehmer, *On a problem of Størmer*, Illinois Journal of Mathematics 8 (1964), 57–79. DOI: https://doi.org/10.1215/ijm/1256067456 . Theorem 1, pages 62–63, supplies the finite Pell reduction.
4. D. T. Das, S. Dutta, S. Laishram and S. G. Nair, *Irreducibility of Generalised Laguerre Polynomials for Large Integer Parameters*, arXiv:2610.10614v1 (2026). https://arxiv.org/abs/2610.10614 .
5. P. Erdős and J. L. Selfridge, *The product of consecutive integers is never a power*, Illinois Journal of Mathematics 19 (1975), 292–301. https://doi.org/10.1215/ijm/1256050816 .
6. E. Rowlinson, *New proofs for two theorems of Capelli*, Canadian Mathematical Bulletin 7 (1964), 431–433. https://doi.org/10.4153/CMB-1964-042-9 . Theorem 1 proves the composition criterion.
7. J. Abbott, *Bounds on factors in Z[x]*, Journal of Symbolic Computation 50 (2013), 532–563. https://arxiv.org/abs/0904.3057 . Theorems 8.1–8.2 give both criteria; Proposition 8.4(c) gives the standard norm obstruction for prime powers.


\clearpage

# A short two-block Newton polygon lemma for integral Laguerre polynomials

This is an independent proof and extension of the consequence called Lemma 4.3 in Das–Dutta–Laishram–Nair, arXiv:2610.10614. It does not use that preprint's more involved Lemmas 4.1–4.2.

Put
\[
f_{n,a}(X)=(-1)^n n!L_n^{(a)}(X)
=\sum_{j=0}^n(-1)^{n-j}A_jX^j,
\qquad A_j=\binom nj\frac{(n+a)!}{(a+j)!}.
\]
Throughout, \(0\le a\le2160\) and \(1\le k\le n/2\). Fix a prime \(p\ge\max(13,2k+1)\) dividing \(n(n-1)\cdots(n-k+1)\). Write
\[
l=n\bmod p<k,\quad u=v_p(n-l)\ge1,
\quad 1\le j_0\le p,\quad p\mid a+j_0,
\quad t=v_p(a+j_0).
\]

**Lemma.** If \(f_{n,a}\) has a factor of degree \(k\) over \(\mathbb Q\), then
\[
u=1,\qquad t=2,\qquad l<j_0\le k\le j_0+l.
\]
In particular, if \(p\ge\max(47,2k+1)\), no such factor exists.

The same proof gives the parameter-free local formulation: for any nonnegative integer \(a\), the conclusion holds whenever \(p\ge2k+1\) and \(a\le p^3-3p+2\). The bound 2160 and threshold 13 merely provide a convenient uniform specialization.

## Newton polygon convention

Define
\[
E(j)=v_p(A_0)-v_p(A_j)
=v_p((a+1)\cdots(a+j))-v_p\binom nj,
\qquad E(0)=0.
\]
The upper concave hull of the points \((j,E(j))\), read from left to right, is the lower Newton polygon of the reversed polynomial after reflection and translation. Its slopes are nonnegative and nonincreasing. A positive edge with reduced slope \(r/s\) contributes to any rational factor a horizontal length divisible by \(s\). In particular, an edge of slope strictly between \(0\) and \(1/k\) cannot contribute to a factor of degree \(k\). These statements follow from the usual product theorem for Newton polygons.

## A finite window for all steep edges

If \(E(j)/j\ge1/k\), put \(v=\max_{1\le i\le j}v_p(a+i)\). For each \(r\le v\), a block of \(j\) consecutive integers contains at most \(1+\lfloor(j-1)/p^r\rfloor\) multiples of \(p^r\). Thus
\[
E(j)\le v_p((a+1)\cdots(a+j))
\le v+v_p((j-1)!)<v+\frac j{p-1}.
\]
Consequently
\[
j<\frac{k(p-1)}{p-1-k}v\le2kv,
\qquad p^v\le a+j<2160+(p-1)v.
\]
The last inequality is impossible for \(p\ge13\) and \(v\ge3\): for \(v=3\), \(p^3>2160+3(p-1)\), and the inequality only becomes stronger as \(v\) increases. Hence \(v\le2\) and
\[
j<4k\le2p-2.
\]
Every edge of slope at least \(1/k\) ends at an index \(j\) with \(E(j)/j\ge1/k\), since all preceding slopes are at least that large. It therefore suffices to inspect \(0\le j<2p\).

## Exact values in the first two blocks

For \(0\le j<p\),
\[
E(j)=t\,[j\ge j_0]-u\,[j>l].
\]
Here brackets denote indicator functions. For \(j=p+h\le n\), \(0\le h<p\), let
\[
t_2=v_p(a+j_0+p),\qquad w=v_p(n-l-p).
\]
If \(n-l=p\), only \(h\le l\) occurs, so the term involving \(w\) is absent. Otherwise \(w\ge1\), and
\[
E(p+h)=t+t_2[h\ge j_0]-u+1-w[h>l].
\]
Both \(t,t_2\) are at most \(2\), and at most one of them equals \(2\). This uses \(2160+2p<p^3\), and the fact that the two arguments differ by \(p\).

### Case 1: \(j_0\le l\)

The point \((j_0,t)\) is the first vertex of positive height. To see that it is indeed the endpoint of the initial edge, all later points before \(p+j_0\) have height at most \(t\), and for the rest of the second block the quotient is at most \((t+2)/(p+j_0)<t/j_0\), since \(2j_0<p\le tp\). Points beyond the finite window cannot supersede this edge, whose slope exceeds \(1/k\).

Any point in the second block of height larger than \(t\) is at horizontal distance at least \(p\) from \(j_0\) and has height at most \(t+2\). Thus every slope after \((j_0,t)\) is less than \(1/k\), since \(2/p<1/k\). The initial edge has length \(j_0\).

The zero-slope edge has length exactly \(l-j_0\): for \(0\le r\le l-j_0\), both \(\binom nr\) and \((n+a)\cdots(n+a-r+1)\) are prime to \(p\), and the latter product becomes divisible by \(p\) at \(r=l-j_0+1\), remaining so thereafter. Therefore a factor of degree at most \(k\) can receive total degree at most \(j_0+(l-j_0)=l<k\). Contradiction.

### Case 2: \(j_0>l\) and \(t\le u\)

For \(j<p\), \(E(j)\le0\). In the second block, \(E(j)\le2\). Since \(p>2k\), all quotients \(E(j)/j\) are strictly below \(1/k\). The finite-window argument then shows that every positive slope is below \(1/k\).

When \(j_0>l\), the zero-slope edge has length exactly \(l\). Indeed, \((n+a)\bmod p=p+l-j_0\ge l\), so the first \(l\) reversed coefficients are units. For \(r>l\), the expression \(A_{n-r}=(n)_r\binom{n+a}{r}\) contains the factor \(n-l\) and is divisible by \(p\). Thus the horizontal edge has length \(l<k\), and a factor of degree \(k\) is impossible.

### Case 3: \(j_0>l\) and \(t>u\)

Since \(t\le2\) and \(u\ge1\), necessarily \(t=2,u=1\), and then \(t_2=1\). Before \(p\), the first point of positive height is \((j_0,1)\), and all these heights are at most \(1\). In the second block all heights are at most \(2\).

If \(j_0>k\), all quotients \(E(j)/j\) are below \(1/k\), an impossibility as in Case 2. Hence \(j_0\le k\). The initial edge is precisely the primitive edge from \((0,0)\) to \((j_0,1)\). Every later edge has slope below \(1/k\), because in the second block the slope from \((j_0,1)\) is at most \(1/(p-j_0)<1/k\). The zero-slope edge has length \(l\). Thus a factor of degree \(k>l\) must use the entire primitive initial edge, and can use at most \(l\) further degrees from the horizontal edge. This gives \(j_0\le k\le j_0+l\), proving the lemma.

For the final assertion, \(t=2\) and \(j_0\le k\) give
\[
a\ge p^2-j_0\ge p^2-k\ge p^2-\frac{p-1}{2}.
\]
For \(p\ge47\), this is at least \(47^2-23=2186\), contradicting \(a\le2160\).

## General short right-slope certificate

For a prime \(p\ge2k+1\), let \(V\) be the largest nonnegative integer satisfying
\[
p^V\le2160+2kV.
\]
The same argument shows that every \(j\) satisfying \(kE(j)\ge j\) has \(j<2kV\). Thus, if
\[
kE(j)<j\quad(1\le j\le\min(n,2kV-1)),
\]
all positive Newton slopes are below \(1/k\). If \(p\) divides either \(n(n-1)\cdots(n-k+1)\) or \((n+a)(n+a-1)\cdots(n+a-k+1)\), the zero-slope edge has length at most \(k-1\). This follows immediately from the two expressions \(A_{n-r}=(n)_r\binom{n+a}{r}=\binom nr(n+a)_r\), where parentheses here denote falling factorials. Hence there is no degree-\(k\) factor. This certificate uses only integer valuations of a short list of small differences; no polynomial factorization routine is required.


\clearpage

# An independent finite derivation of the consecutive 43-smooth bound

The Laguerre proof uses the exact implication
\[
P(N(N-1))\le43\quad\Longrightarrow\quad N\le421\,138\,799\,640.
\tag{1}
\]
Here \(P\) denotes the largest prime factor. The accompanying computation derives (1) from a published finite reduction, without assuming the bound, a search cutoff, or the accuracy of a historical exhaustive table.

## 1. The published finite reduction

Let
\[
\mathcal P=\{2,3,5,7,11,13,17,19,23,29,31,37,41,43\}
\]
and let \(Q\) consist of all positive integers with prime factors in \(\mathcal P\). Lehmer's Theorem 1 in *On a problem of Størmer*, Illinois Journal of Mathematics **8** (1964), 57–79, gives the following exact finite reduction.

For each squarefree product \(\Delta\) of primes in \(\mathcal P\), including \(1\) but excluding \(2\), let
\[
x_1+y_1\sqrt{2\Delta}
\]
be the least positive solution of \(x^2-2\Delta y^2=1\), and define
\[
x_m+y_m\sqrt{2\Delta}=(x_1+y_1\sqrt{2\Delta})^m.
\]
Every consecutive pair \(N-1,N\in Q\) has
\[
N=\frac{x_m+1}{2}
\]
for one of these \(2^{14}-1=16383\) values of \(\Delta\), with \(1\le m\le22\) and \(y_m\in Q\). Conversely each such solution gives a consecutive pair. The finite limit is \(\max(3,(43+1)/2)=22\). This is the theorem used; its previously tabulated outputs are not assumptions.

## 2. Exact computation of all fundamental solutions

The first implementation generates all squarefree products by successively either inserting or omitting each prime. Unique prime factorization makes the list exhaustive and nonredundant. The excluded value \(\Delta=2\) is the only one for which \(2\Delta\) is a square.

For \(D=2\Delta\), write \(a_0=\lfloor\sqrt D\rfloor\). The usual complete-quotient recursion is
\[
m_{i+1}=d_i a_i-m_i,
\qquad d_{i+1}=\frac{D-m_{i+1}^2}{d_i},
\qquad a_{i+1}=\left\lfloor\frac{a_0+m_{i+1}}{d_{i+1}}\right\rfloor,
\]
starting from \((m_0,d_0,a_0)=(0,1,a_0)\). It uses integers only. The period ends when \(a_L=2a_0\). If \(L\) is even, the fundamental Pell solution is the convergent of index \(L-1\); if \(L\) is odd, it is the convergent of index \(2L-1\). This standard continued-fraction theorem determines the least solution, not merely some solution. The code also verifies \(x_1^2-Dy_1^2=1\) exactly.

The second implementation does not use the period-parity termination rule. It updates continued-fraction convergents until their Pell residual is exactly 1. The first such convergent gives the fundamental positive solution. It generates the squarefree inputs recursively, independently of the first implementation's iterative subset construction.

For every fundamental solution, the next multiples are obtained from
\[
x_{m+1}=x_1x_m+Dy_1y_m,
\qquad y_{m+1}=y_1x_m+x_1y_m.
\]
Membership in \(Q\) is determined by removing every power of the fourteen permitted primes and checking whether the residual equals 1. This needs no factorization of the remaining integer. If \(y_1\notin Q\), all multiples are discarded, because \(y_1\mid y_m\); that divisibility follows directly from the recurrence. Otherwise every index \(1\le m\le22\) is tested. No inequality involving \(N\) is imposed anywhere.

## 3. Outputs and independent agreement

The two implementations both give:

| Exact quantity | Value |
|---|---:|
| Pell equations solved | 16383 |
| Fundamental solutions with \(y_1\in Q\) | 1021 |
| Consecutive pairs | 1153 |
| Largest endpoint \(N\) | 421138799640 |
| Largest continued-fraction period in this implementation | 36536 |

Their complete pair lists and witnesses agree byte for byte. Each witness is
\[
(N,\Delta,m,x_1,y_1),
\]
so an individual pair can be checked by a single Pell recurrence. The largest pair can also be checked directly from
\[
421\,138\,799\,640=2^3 3^5\cdot5\cdot13^4\cdot37\cdot41,
\]
\[
421\,138\,799\,639=17\cdot19\cdot23^2\cdot31\cdot43^3.
\]
The computation establishes that no other pair exceeds it. Together with Lehmer's finite-reduction theorem, this proves (1).

The complete quotient-period list has SHA-256 digest

```
dcd8e09987331bd93737bcd085aa907104306b4d909f09c6007d946392bdcbae
```

The digest is only a comparison aid; the mathematical verification uses every exact integer computation, not a hash assumption.

## 4. Reproduction

All commands use only Python's standard library and should be run from the directory containing the files. Do not use `python -O`, because assertions form part of the checker.

```sh
python3 lehmer_pell_replay_43.py --output pell43_certificate
python3 lehmer_pell_replay_43.py --method residual --verify pell43_certificate
```

The first run took about 9 seconds in this workspace. `replay_laguerre_certificate_2160.py` automatically runs the second computation and verifies every stored pair and witness before checking the Laguerre certificates. Thus the full replay independently re-establishes the smooth bound as well as the irreducibility certificates.

The published dependency is Lehmer's Theorem 1, not his Tables A or I. Primary source: https://doi.org/10.1215/ijm/1256067456 .


\clearpage

# A complete Newton-basis theorem for every polynomial substitution

## 1. The theorem, including every low-degree exception

Let $n\ge1$, let $c_0,\ldots,c_{n-1}$ be distinct complex constants, and set
\[
 N_j(Y)=\prod_{i=0}^{j-1}(Y-c_i),\qquad
 F(T,Y)=\sum_{j=0}^n\gamma_jN_j(Y)T^{n-j}.
\tag{1.1}
\]
Assume only
\[
 \gamma_0\gamma_1\gamma_n\ne0.
\tag{1.2}
\]
Every intermediate coefficient $\gamma_j$, $2\le j<n$, may be zero or arbitrary. The constants and nodes are all fixed; they are not generic indeterminates.

Let $G\in\mathbb C[X]$ be any nonconstant polynomial, put $D=\deg G$, and let $m\ge1$. Then $F(T^m,G(X))$, regarded as a polynomial in $X$ over $\mathbb C(T)$, has degree $nD$ and has the following complete classification.

1. **Every $n\ge3$:** it is irreducible, for every $G$ and every $m$.
2. **Degree two:** it is irreducible except precisely when both
   \[
   \gamma_1^2=4\gamma_0\gamma_2,
   \qquad G-c_0\in\mathbb C[X]^2
   \tag{1.3}
   \]
   hold. In that exceptional case it has exactly two irreducible factors, each of degree $D$ in $X$, for every $m$. Explicit factors are given in §5.
3. **Degree one:** put $R=-(\gamma_1/\gamma_0)(G-c_0)$, and let $e$ be the gcd of the multiplicities of all zeros of $R$. There are exactly $d=\gcd(m,e)$ irreducible factors, each of degree $D/d$ in $X$. Their exact binomial form is given in §6.

Thus parameter powers introduce no new factorization in any degree $n\ge2$. The two explicit boundary mechanisms in degrees one and two exhaust all exceptions.

The rational-substitution theorem in the companion chapter is stronger in its substitution variable: under the same three-coefficient hypothesis (1.2), it allows every nonconstant rational spectral substitution for $n\ge5$. Intermediate coefficients may vanish there as well. The present theorem handles every degree for polynomial spectral substitutions, including the complete low-degree boundaries.

## 2. A two-transitive genus and index principle

We recall the Guralnick–Müller genus comparison in the precise form needed here. Suppose $E/\mathbb C(Y)$ is Galois with group $\Gamma$, doubly transitive on $n$ letters, and let $S$ be a point stabilizer. For any subgroup $H$ that is intransitive on the letters,
\[
 g(E^H)\ge g(E^S),\qquad [\Gamma:H]\ge n.
\tag{2.1}
\]

Here is a complete proof of both assertions. Double transitivity gives
\[
 \mathbb C[\Gamma/S]=\mathbf1\oplus W
\]
with $W$ irreducible of dimension $n-1$. Indeed, the endomorphism algebra of this permutation module has dimension two, the number of orbits on ordered pairs, and the trivial representation occurs once. Since $H$ is intransitive,
\[
 \dim W^H=\#\{H\text{-orbits on the letters}\}-1\ge1.
\]
Frobenius reciprocity and semisimplicity imply that $\mathbb C[\Gamma/H]$ contains $\mathbf1\oplus W$ as a direct summand. Comparing dimensions gives the index assertion in (2.1).

Let $\mathcal D$ be the space of holomorphic differentials on the smooth projective curve of $E$. Its $J$-invariants have dimension $g(E^J)$ for every subgroup $J$. The local descent statement at a ramification point follows from $w=z^r$: an invariant holomorphic differential has the form $z^{r-1}b(z^r)dz=b(w)dw/r$. Frobenius reciprocity applied to $\mathcal D$ and the permutation-module containment gives the genus assertion in (2.1).

The genus comparison is an established result: Peter Müller, *Finiteness results for Hilbert's irreducibility theorem*, Ann. Inst. Fourier **52** (2002), 983–1015, Lemma 4.15(a), with the accompanying remark crediting an earlier observation of Robert Guralnick. The proof above supplies exactly the form used here.

## 3. All polynomial substitutions in degrees at least three

As a polynomial in $T$, (1.1) is Eisenstein at $Y-c_0$. Its leading coefficient is the nonzero constant $\gamma_0$, every other coefficient is divisible by $Y-c_0$, and its constant coefficient $\gamma_nN_n(Y)$ has a simple zero there. Thus $F$ is irreducible over $\mathbb C(Y)$.

At $Y=c_0$, the fiber is $\gamma_0T^n$. The point $(T,Y)=(0,c_0)$ is smooth because
\[
 F_Y(0,c_0)=\gamma_nN_n'(c_0)\ne0,
\]
and its ramification index over $Y$ is $n$.

At $Y=c_1$, the fiber is
\[
 T^{n-1}\bigl(\gamma_0T+\gamma_1(c_1-c_0)\bigr).
\]
The zero root has ramification index $n-1$, and the nonzero root is simple. These conclusions use only (1.2), irrespective of the intermediate coefficients. The geometric monodromy group is transitive and contains an $(n-1)$-cycle fixing one letter, so its point stabilizer is transitive on the other $n-1$ letters. Hence the group is doubly transitive.

Let $E$ be its splitting field over $K=\mathbb C(Y)$, let $S$ be a root stabilizer, and put $g=g(E^S)$. Embed $K$ in $L=\mathbb C(X)$ by $Y=G(X)$, and let
\[
 M=E\cap L,\qquad H=\operatorname{Gal}(E/M).
\]
The root action after base change is the action of $H$: restriction identifies $\operatorname{Gal}(EL/L)$ with $\operatorname{Gal}(E/M)$ because $E/K$ is Galois. Therefore reducibility of $F(T,G(X))$ would make $H$ intransitive.

If $g>0$, (2.1) would give $g(M)>0$, whereas $M\subset\mathbb C(X)$ is rational by Lüroth's theorem. This is impossible.

It remains to treat $g=0$, with no assumption of a smooth affine model. The two finite fibers already described contribute
\[
 (n-1)+(n-2)=2n-3
\]
to the ramification divisor of the degree-$n$ root cover. Since the total is $2n-2$ by Riemann–Hurwitz, at most one ramification unit remains anywhere else. In particular the inertia permutation at $Y=\infty$ is either the identity or a transposition. Its order, and thus the ramification index of the Galois closure at infinity, is at most two.

On the other hand, $G$ is a polynomial. The place $Y=\infty$ has exactly one place above it in $L=\mathbb C(X)$, so it has exactly one place above it in every intermediate field $M$. Since the constant field is algebraically closed, its ramification index in $M/K$ is $[M:K]$. As $M\subset E$, that index divides the ramification index in $E/K$, giving
\[
 [M:K]\le2.
\]
But an intransitive $H$ has index $[M:K]=[\Gamma:H]\ge n$ by (2.1). For $n\ge3$ this is a contradiction.

Thus $F(T,G(X))$ is irreducible over $\mathbb C(X)$ for every $n\ge3$ and every nonconstant polynomial $G$.

## 4. Two finite fibers exclude every parameter power

The following elementary observation is specific to polynomial substitutions and is stronger than the four-value rational-map bound.

**Lemma.** If $G\in\mathbb C[X]$ is nonconstant and $u\ne v$, it is impossible that every root multiplicity of both $G-u$ and $G-v$ is divisible by the same prime $r$.

**Proof.** Such divisibility would give $G-u=P^r$ and $G-v=Q^r$ after absorbing nonzero constants into $P,Q$. Hence
\[
 P^r-Q^r=v-u\ne0.
\]
Factoring the left side over $\mathbb C$ shows that each $P-\zeta Q$, $\zeta^r=1$, is constant. Subtracting two such equations forces $Q$, and then $P,G$, to be constant. Contradiction. $\square$

Suppose now that $n\ge2$ and the base polynomial $F(T,G(X))$ is irreducible. Let $\theta$ be its parameter root in its root field. At the two original points $(T,Y)=(0,c_0),(0,c_1)$, the function $T$ is a uniformizer and the local degrees over $Y$ are respectively $n,n-1$. If a point of the $X$-line above $c_i$ has local degree $e$, normalizing the local equation $s^{n-i}=t^e$ shows that on every local branch
\[
 \operatorname{ord}(\theta)=\frac e{\gcd(e,n-i)},\qquad i=0,1.
\tag{4.1}
\]
Analytic units can be absorbed in characteristic zero; the formula is equally valid in the completed algebraic local fields.

If $\theta$ were an $r$th power for a prime $r$, the right side of (4.1) would be divisible by $r$. In particular every root multiplicity of $G-c_0$ and $G-c_1$ would be divisible by $r$, contrary to the lemma. Thus $\theta$ is never a prime power in its root field.

Because the root field contains $\mathbb C$, the exceptional $-4L^4$ case in the binomial irreducibility criterion is already contained in the square obstruction. Capelli's binomial criterion gives irreducibility of $Z^m-\theta$ for every $m\ge1$, and Capelli's composition lemma then gives irreducibility of $F(T^m,G(X))$.

This proves all parameter powers in every degree $n\ge3$. It also handles every irreducible quadratic base case below.

## 5. The exact degree-two boundary and both irreducible factors

Write $r=c_0$, $s=c_1$, $b=-\gamma_1/\gamma_0$, and $c=\gamma_2/\gamma_0$. Dividing by $\gamma_0$ gives
\[
 f(T,Y)=T^2-b(Y-r)T+c(Y-r)(Y-s).
\]
Its discriminant is
\[
 \Delta(Y)=(Y-r)\bigl((b^2-4c)Y-b^2r+4cs\bigr).
\tag{5.1}
\]

If $b^2\ne4c$, the two roots of (5.1) are distinct. If $\Delta(G)$ were a square, the two relatively prime polynomials $G-r$ and $G-\beta$, where $\beta$ is the second root, would each be squares up to constants. The lemma in §4, with prime two, excludes this. Thus $f(T,G)$ is irreducible, and §4 proves every parameter power.

If $b^2=4c$, the discriminant is $b^2(s-r)(Y-r)$. It is a square after substitution precisely when $G-r=H^2$ for a polynomial $H$. The equality $b^2=4c$ is exactly $\gamma_1^2=4\gamma_0\gamma_2$. Choose $\eta\in\mathbb C^\times$ with $\eta^2=s-r$. The two roots are
\[
 R_\pm(X)=\frac b2H(X)\bigl(H(X)\pm\eta\bigr).
\]
The complete factorization is
\[
 F(T^m,G(X))=\gamma_0
 \bigl(T^m-R_+(X)\bigr)\bigl(T^m-R_-(X)\bigr).
\tag{5.2}
\]
Each binomial in (5.2) is irreducible for every $m$. Indeed, if $R_\pm$ were an $r_0$th power in $\mathbb C(X)$, it would be an $r_0$th power of a polynomial up to a constant. Since the two factors $H$ and $H\pm\eta$ are coprime, all their root multiplicities would be divisible by $r_0$. The lemma in §4, now applied to the polynomial $H$, forbids this. Capelli's binomial criterion proves the claim.

Both $R_\pm$ have degree $2\deg H=D$, so the two factors have degree $D$ in $X$. This proves the entire degree-two statement under (1.2).

## 6. Degree one and the polynomial-variable orientation

When $n=1$,
\[
 F(T^m,G)=\gamma_0(T^m-R),\qquad
 R=-\frac{\gamma_1}{\gamma_0}(G-c_0).
\]
Let $e$ be the gcd of the zero multiplicities of $R$, and set $d=\gcd(m,e)$. Since $\mathbb C$ is algebraically closed, write $R=H^d$. Then
\[
 T^m-R=\prod_{\zeta^d=1}(T^{m/d}-\zeta H).
\]
The zero-multiplicity gcd of $H$ is $e/d$, which is coprime to $m/d$. Each binomial is irreducible by the binomial criterion, giving exactly $d$ factors of degree $\deg H=D/d$ in $X$.

Finally, all preceding arguments were in $\mathbb C(X)[T]$. The leading coefficient in $T$ of (1.1) after substitution is the nonzero constant $\gamma_0$. Thus the polynomial is primitive over $\mathbb C[X]$, and Gauss's lemma transfers all irreducible factors to $\mathbb C[X,T]$. Its highest $X$ coefficient is the nonzero constant $\gamma_n\operatorname{lc}(G)^n$, since only $N_n(G)$ has degree $nD$. Hence it has no factor depending only on $T$, and localization to $\mathbb C(T)[X]$ preserves the exact factorization and degrees.

Every quantified case in §1 is therefore proved. The argument uses no assumption on the roots, critical values, decomposition, or degree of $G$, and no unstated genericity condition on the Newton coefficients.

## Consequences for named families and attribution

Whenever a named family has a Newton expansion with nonzero leading, first, and last coefficients and distinct nodes, this theorem gives its full polynomial-spectral-composition classification. In particular it applies to the fixed-q Meixner, q-Charlier, quantum q-Krawtchouk, affine q-Krawtchouk, and both Al-Salam–Carlitz families in the admissible ranges of their Newton expansions. Their degree-two and degree-one boundaries are read directly from the displayed coefficients. The companion q chapter carries out this reading completely for ASC I, ASC II, and q-Charlier and further treats every rational substitution.

The Guralnick–Müller genus comparison is the established input identified in §2. Riemann–Hurwitz, Lüroth's theorem, Eisenstein, Gauss, and Capelli are standard tools. The two-fiber, unique-infinity argument and the all-degree Newton-family conclusion are proved explicitly above; no historical-priority claim is made.


\clearpage

# Newton expansions under every rational substitution: an optimal uniform theorem

## Statement

Let $n\ge5$, let $c_0,\ldots,c_{n-1}\in\mathbb C$ be pairwise distinct, and let $\gamma_0,\ldots,\gamma_n\in\mathbb C$ satisfy only
\[
 \gamma_0\gamma_1\gamma_n\ne0.
\]
Every intermediate coefficient $\gamma_j$, $2\le j<n$, may vanish. Put
\[
 N_j(Y)=\prod_{i=0}^{j-1}(Y-c_i),\qquad
 F(T,Y)=\sum_{j=0}^n\gamma_jN_j(Y)T^{n-j}.
\]
For every nonconstant rational function $G=U/V\in\mathbb C(X)$, written with coprime polynomials $U,V$, and every integer $b\ge1$, the polynomial
\[
 V(X)^nF(T^b,U(X)/V(X))
\]
is irreducible over $\mathbb C(T)$ and has degree $n\max(\deg U,\deg V)$ in $X$.

All coefficients and all nodes are fixed constants. In particular, this is a theorem for every specialization satisfying the displayed hypotheses, not merely a generic-coefficient assertion. The lower bound $n\ge5$ cannot be replaced by $n\ge4$.

## The genus-comparison input and its proof

We use the following form of the Guralnick--Müller genus comparison. Its published source is Peter Müller, *Finiteness results for Hilbert's irreducibility theorem*, Annales de l'Institut Fourier 52 (2002), 983--1015, Lemma 4.15(a) and the proof of Theorem 4.14, pp. 1005--1006. Müller's accompanying remark credits an earlier observation of Robert Guralnick. The following characteristic-zero proof is included to make the application self-contained.

**Lemma.** Let $E/\mathbb C(Y)$ be a finite Galois extension with group $\Gamma$, acting doubly transitively on $n$ letters. Let $S$ be a point stabilizer. If $H\le\Gamma$ is intransitive in this action, then
\[
 g(E^H)\ge g(E^S).
\]

**Proof.** Write $\mathbb C[\Gamma/S]=\mathbf1\oplus W$. Double transitivity says that $W$ is irreducible: the dimension of the endomorphism algebra of the permutation module is the number of orbits on ordered pairs, namely two, and the trivial summand occurs once. Since $H$ has at least two orbits on the letters,
\[
 \dim W^H=\#(H\backslash\Gamma/S)-1\ge1.
\]
Frobenius reciprocity therefore shows that $\mathbb C[\Gamma/H]$ contains $\mathbf1\oplus W$ as a direct summand. Let $\mathcal D=H^0(C_E,\Omega^1)$ be the complex representation of holomorphic differentials on the smooth projective curve of $E$. For every subgroup $J$, invariant differentials descend to the quotient, so
\[
 \dim\mathcal D^J=g(E^J).
\]
For completeness, descent across a ramified point is also elementary. In local coordinates $w=z^e$, an invariant holomorphic differential has the form $z^{e-1}h(z^e)\,dz=e^{-1}h(w)\,dw$, which is holomorphic on the quotient. By Frobenius reciprocity and semisimplicity, containment of the permutation modules gives
\[
 \dim\mathcal D^H\ge\dim\mathcal D^S,
\]
as required. $\square$

**Corollary.** Suppose an irreducible degree-$n$ polynomial $f(T,Y)\in\mathbb C(Y)[T]$ has doubly transitive geometric Galois group and its root field has positive genus. Then $f(T,G(X))$ remains irreducible in $T$ over $\mathbb C(X)$ for every nonconstant $G\in\mathbb C(X)$.

Indeed, let $L=\mathbb C(X)$, let $E$ be the splitting field over $K=\mathbb C(Y)$, and set $M=E\cap L$. If the base-changed polynomial were reducible, $H=\operatorname{Gal}(E/M)$ would be intransitive. The lemma would give $g(M)>0$. But $M\subset\mathbb C(X)$ is rational by Lüroth's theorem, a contradiction. The identification of the base-changed root action with $\operatorname{Gal}(E/M)$ follows because $E/K$ is Galois.

More generally, the same argument works for a base-change curve whose genus is strictly smaller than the genus of the root curve: a subfield of its function field cannot have larger genus, by Riemann--Hurwitz.

## Irreducibility and double transitivity of the Newton family

As a polynomial in $T$, $F$ is Eisenstein at $Y-c_0$. Every nonleading coefficient is divisible by $Y-c_0$, while the constant coefficient $\gamma_nN_n(Y)$ has a simple zero there. Thus $F$ is irreducible in $\mathbb C(Y)[T]$.

At $Y=c_0$, the fiber is $\gamma_0T^n$. Since
\[
 F_Y(0,c_0)=\gamma_nN_n'(c_0)\ne0,
\]
the curve is smooth at this point; $T$ is a local parameter and $Y-c_0$ has order $n$. The inertia permutation is an $n$-cycle.

At $Y=c_1$, the fiber is
\[
 T^{n-1}\bigl(\gamma_0T+\gamma_1(c_1-c_0)\bigr).
\]
The nonzero root is simple, and at the zero root $F_Y(0,c_1)\ne0$. Thus an inertia generator is exactly an $(n-1)$-cycle fixing one letter. The group is transitive by irreducibility. Its point stabilizer contains a cycle transitive on the other $n-1$ letters; therefore the group is doubly transitive.

## The uniform genus bound

For each $0\le k\le n-1$, the point $(T,Y)=(0,c_k)$ is smooth, since
\[
 F_Y(0,c_k)=\gamma_nN_n'(c_k)\ne0.
\]
Define
\[
 i_k=\max\{0\le i\le k:\gamma_i\ne0\},\qquad e_k=n-i_k.
\]
The set defining $i_k$ is nonempty because $\gamma_0\ne0$. In the fiber $Y=c_k$, the lowest nonzero power of $T$ is
\[
 \gamma_{i_k}N_{i_k}(c_k)T^{n-i_k},
\]
whose coefficient is nonzero. The implicit-function theorem therefore gives $\operatorname{ord}_T(Y-c_k)=e_k$: the function $T$ is a uniformizer, and the projection to $Y$ has exact local degree $e_k$. In particular,
\[
 e_k=n-i_k\ge n-k.
\]
The $n$ points lie over distinct values of $Y$. Their contributions to total ramification are consequently at least
\[
 \sum_{k=0}^{n-1}(e_k-1)
 \ge\sum_{k=0}^{n-1}(n-k-1)=\frac{n(n-1)}2.
\]
Riemann--Hurwitz for the degree-$n$ projection gives
\[
 g\ge 1-n+\frac{n(n-1)}4.
\]
For every $n\ge5$, the right-hand side is at least one. The genus-comparison corollary therefore proves irreducibility in $T$ after every rational substitution.

## Every power of the parameter

We now prove that the same result holds with $T$ replaced by $T^b$, for every positive integer $b$. Let $L/\mathbb C(X)$ be the root field of the already irreducible polynomial $F(T,G(X))$, and denote its root by $\tau$. At each point $(T,Y)=(0,c_i)$ on the original curve, $T$ is a local parameter and the projection to $Y$ has local degree $e_i$ as defined above. For a point $x$ where $G(x)=c_i$, write $e_x$ for the local degree of $G$. Normalizing the local equation $T^{e_i}=s^{e_x}$, after absorbing analytic units, gives
\[
 \operatorname{ord}(\tau)=\frac{e_x}{\gcd(e_x,e_i)}
\]
on every resulting branch. The irreducibility already proved ensures that all these branches belong to the one root curve.

If $\tau$ were an $r$th power in $L$, for a prime $r$, every displayed order would be divisible by $r$. In particular every $e_x$ in every one of the $n$ distinct fibers $G^{-1}(c_i)$ would be divisible by $r$. If $D=\deg G$, these fibers alone would contribute at least
\[
 nD(1-1/r)\ge \frac{nD}{2}>2D-2
\]
to the ramification divisor of $G:\mathbb P^1\to\mathbb P^1$, a contradiction to Riemann--Hurwitz. Thus $\tau$ is not a prime power in $L$. Capelli's binomial criterion shows that $Z^b-\tau$ is irreducible for every $b$; the possible $-4L^4$ obstruction is contained in $L^2$ because $\mathbb C\subset L$. Capelli's composition theorem proves the asserted parameter-power extension.

This argument only needs four zero fibers once base irreducibility is known. Thus it also applies in degree four whenever the Newton root curve has positive genus.

**Complete quartic zero-coefficient corollary.** At $n=4$, the same all-rational, all-power conclusion holds whenever $\gamma_0\gamma_1\gamma_4\ne0$ and $\gamma_2\gamma_3=0$. Indeed, if $\gamma_2=0$ then $e_2\ge3$, while if $\gamma_3=0$ then $e_3\ge2$. In either case the four prescribed points contribute at least seven ramification units. Thus $2g-2\ge-8+7=-1$; integrality of the genus forces $g\ge1$. Double transitivity and the four-zero-fiber argument prove the stated whole quartic composition family.

## Clearing denominators and changing the polynomial variable

Let $P(X,T)=V^nF(T^b,U/V)$. Its leading coefficient in $T$ is $\gamma_0V^n$, while its constant coefficient in $T$ is
\[
 \gamma_n\prod_{j=0}^{n-1}(U-c_jV).
\]
These two coefficients are coprime in $\mathbb C[X]$. Hence $P$ is primitive as a polynomial in $T$. Gauss's lemma proves irreducibility in $\mathbb C[X,T]$, and localization gives irreducibility in $\mathbb C(T)[X]$. The resulting polynomial is not a unit: its degree in $X$ is positive, as checked next. Also, for every constant $t_0$, the polynomial $F(t_0^b,Y)$ has degree $n$ in $Y$ and leading coefficient $\gamma_n$, and hence cannot vanish identically at the nonconstant rational function $G(X)$. Thus no nonconstant factor depending only on $T$ can occur.

If $\deg U>\deg V$, the last summand uniquely has degree $n\deg U$ in $X$. If $\deg U\le\deg V$, the coefficient of $X^{n\deg V}$ is a nonzero scalar times $F(T^b,G(\infty))$, whose leading coefficient in $T$ is $\gamma_0\ne0$. Thus the degree is exactly $n\deg G$.

## Sharpness: a fully explicit quartic counterexample

Take
\[
 (c_0,c_1,c_2,c_3)=\left(1,0,\frac{27}{26},\frac32\right),
 \qquad(\gamma_0,\ldots,\gamma_4)=(1,12,12,104,52).
\]
Then
\[
\begin{aligned}
F(T,Y)={}&T^4+12(Y-1)T^3+12Y(Y-1)T^2\\
&+104Y(Y-1)(Y-27/26)T\\
&+52Y(Y-1)(Y-27/26)(Y-3/2).
\end{aligned}
\]
Put
\[
 f(Z)=Z^4-4Z^3,\qquad
 G(Z)=\frac{f(Z)}{f(Z)+1},\qquad
 R(Z)=\frac{Z(Z-3)(Z-1)}{f(Z)+1}.
\]
Direct substitution gives the exact identity
\[
 F(R(Z),G(Z))=0.
\]
The numerators of both rational functions are coprime to the denominator. Thus $F(T,G(Z))$ has a rational root in $T$ and its cleared polynomial is reducible. All four nodes are distinct and every $\gamma_j$ is nonzero. This establishes sharpness of the universal degree cutoff.

The construction comes from the degree-four map $f(Z)=Z^3(Z-4)$, whose ramification indices include $4,3,2$. It explains why the genus lower bound is exactly at its possible rational boundary when $n=4$.

## Attribution and scope

The genus-comparison lemma is an established theorem, credited above. The Newton-family verification, the uniform degree-five consequence, the all-parameter-power extension, and the displayed degree-four obstruction are proved explicitly here. No historical-priority assertion is made. Apart from $\gamma_0\gamma_1\gamma_n\ne0$, the coefficients are arbitrary, including zero intermediate coefficients. The theorem places no genericity condition on them or on the distinct nodes, and no restriction on the degree or branch values of the rational substitution.


\clearpage

# Every fixed Meixner shape: arbitrary rational spectral maps and all parameter powers

## Definitions and complete statement

Fix an integer $n\ge1$ and a complex number $a$ such that $(a)_n\ne0$. Define
\[
 Q_{n,a}(Y,p)=\sum_{k=0}^n\binom nkY^{\underline k}(a+k)_{n-k}p^{n-k}
\]
and
\[
 \mathcal M_{n,a}(Y,c)=(c-1)^nQ_{n,a}\left(Y,\frac c{c-1}\right)
 =\sum_{k=0}^n\binom nkY^{\underline k}(a+k)_{n-k}c^{n-k}(c-1)^k.
\]
In the standard DLMF normalization,
\[
 \mathcal M_{n,a}(Y,c)=(a)_n c^n M_n(Y;a,c),
\]
where $M_n(Y;a,c)={}_2F_1(-n,-Y;a;1-c^{-1})$.

Let $G=U/V\in\mathbb C(X)$ be nonconstant, with $\gcd(U,V)=1$, and let $b\ge1$. Set
\[
 P_{n,a,G,b}(X,c)=V(X)^n\mathcal M_{n,a}(G(X),c^b).
\]
It has degree $n\deg G$ in $X$. Its complete irreducibility classification over $\mathbb C(c)$ is as follows.

1. **Every degree $n\ge3$.** The polynomial is irreducible for every admissible fixed $a$, every $G$, and every $b$.
2. **Degree two.** The polynomial is irreducible if and only if $G(G+a)$ is not a square in $\mathbb C(X)$. If it is a square, the polynomial has exactly two irreducible factors, each of degree $\deg G$, for every $b$.
3. **Degree one.** Put $h=G/(G+a)$, and let $e(h)$ be the positive gcd of the orders of the zeros and poles of $h$ on $\mathbb P^1$. There are exactly $\gcd(b,e(h))$ irreducible factors. In particular, irreducibility is equivalent to $\gcd(b,e(h))=1$.

Thus this theorem includes every positive degree, every admissible fixed complex shape, every nonconstant rational spectral substitution, and every positive parameter power. The exceptional cases are completely factored below.

## Geometry of the two-variable Meixner curve

As a polynomial in $p$, $Q_{n,a}$ is Eisenstein at $Y=0$: its leading coefficient is $(a)_n\ne0$, every lower coefficient is divisible by $Y$, and its constant coefficient $Y^{\underline n}$ has a simple zero at zero. It is therefore irreducible in $\mathbb C(Y)[p]$.

The generating identity
\[
 \sum_{n\ge0}Q_{n,a}(Y,p)\frac{z^n}{n!}
 =(1+(1-p)z)^Y(1-pz)^{-a-Y}
\]
follows by multiplying the two binomial series. Replacing $Y$ by $-a-Y$, $p$ by $1-p$, and $z$ by $-z$ proves the reflection identity
\[
 Q_{n,a}(Y,p)=(-1)^nQ_{n,a}(-a-Y,1-p).
\]

At $(Y,p)=(k,0)$, $0\le k\le n-1$, the lowest nonzero power of $p$ in the fiber is $p^{n-k}$, with coefficient
\[
 \binom nk k!(a+k)_{n-k}\ne0.
\]
Also $\partial Q_{n,a}/\partial Y$ at this point equals the nonzero derivative of $Y^{\underline n}$ at $k$. Thus the point is smooth and has ramification index $n-k$ for the projection to $Y$.

By reflection, the point $(Y,p)=(-a-k,1)$ also has ramification index $n-k$. These points are distinct from the points with $p=0$, even when some of their $Y$-coordinates coincide. Hence the total ramification is at least
\[
 2\sum_{k=0}^{n-2}(n-k-1)=n(n-1).
\]
Riemann--Hurwitz yields
\[
 g\ge1-n+\frac{n(n-1)}2=\frac{(n-1)(n-2)}2.
\]
The plane polynomial $Q_{n,a}$ has total degree $n$, so the genus of its normalization is at most the arithmetic genus $(n-1)(n-2)/2$. Consequently equality holds:
\[
 \boxed{g(Q_{n,a}=0)=\frac{(n-1)(n-2)}2.}
\]
In particular its projective plane model is smooth; alternatively only the displayed genus equality is needed below.

The fiber at $Y=0$ gives an $n$-cycle. At $Y=1$ the fiber is explicitly
\[
 (a+1)_{n-1}p^{n-1}(ap+n).
\]
Its nonzero root is simple, since $a\ne0$, while the zero root has ramification index $n-1$. Thus the transitive monodromy group contains an $(n-1)$-cycle fixing one point and is doubly transitive. The Guralnick--Müller genus comparison, proved in the preceding Newton-basis chapter, now implies that
\[
 Q_{n,a}(G(X),p)
\]
is irreducible in $p$ over $\mathbb C(X)$ for every $n\ge3$ and every rational $G$.

For $n=2$, its discriminant in $p$ is
\[
 4(a+1)G(G+a).
\]
Over $\mathbb C(X)$, the nonzero constant $a+1$ is a square, so this gives exactly the stated square criterion. Degree one is immediate.

## A ramification obstruction to parameter powers

We record an elementary consequence of Riemann--Hurwitz. Let $G:\mathbb P^1\to\mathbb P^1$ have degree $D$. If every local degree in the fiber over each of $q$ distinct values is divisible by a prime $r$, then those fibers contribute at least
\[
 qD(1-1/r)
\]
to the ramification divisor. Since the total ramification is $2D-2$, this is impossible whenever $q(1-1/r)\ge2$.

Assume first that $\mathcal M_{n,a}(G(X),c)$ is irreducible as a polynomial in $c$ over $\mathbb C(X)$, and let $L$ be its root field. We prove that the root $c\in L$ is not an $r$th power for any prime $r$.

The zeros of $c=p/(p-1)$ on the original Meixner curve include the points
\[
 p=0,\quad Y=k,\quad 0\le k<n,
\]
and its poles include
\[
 p=1,\quad Y=-a-k,\quad 0\le k<n.
\]
At each of these points $c$ or $c^{-1}$ is a local parameter, while the local degree over $Y$ is $n-k$.

Suppose $x$ is a point at which $G(x)=k$ and the local degree of $G$ is $e$. The normalization of the local fiber product has $\gcd(e,n-k)$ branches. On each such branch,
\[
 \operatorname{ord}(c)=\frac e{\gcd(e,n-k)}.
\]
The same formula with a minus sign holds over $Y=-a-k$. This follows directly by normalizing the local equation $s^{n-k}=t^e$ after absorbing analytic units; it is valid at finite points and at infinity.

If $c$ were an $r$th power in $L$, every displayed order would be divisible by $r$. Hence every local degree of $G$ above every value in
\[
 \{0,1,\ldots,n-1\}\cup\{-a,-a-1,\ldots,-a-n+1\}
\]
would be divisible by $r$. This union has at least $n+1$ elements: equality of the two length-$n$ sets would force $a=1-n$, which is excluded by $(a)_n\ne0$.

For $n\ge3$, there are at least four values, contradicting the preceding ramification bound for every prime $r$.

For $n=2$, the union has four elements unless $a=-2$; the alternatives $a=0,-1$ are excluded. At $a=-2$, the three values are $0,1,2$. For odd $r$ these three values already give the contradiction. For $r=2$, the local-degree formula requires every degree above $0$ and $2$ to be divisible by four, and every degree above $1$ to be even. Their ramification contribution is at least
\[
 D\left(\frac34+\frac12+\frac34\right)=2D,
\]
again impossible.

Thus $c$ is not a prime power in $L$. Since $\mathbb C\subset L$, the exceptional $-4L^4$ obstruction in the binomial criterion is contained in $L^2$. Capelli's binomial criterion proves that $Z^b-c$ is irreducible over $L$ for every $b\ge1$. Capelli's composition lemma then proves irreducibility of $\mathcal M_{n,a}(G(X),c^b)$ in $c$ over $\mathbb C(X)$ whenever the base polynomial was irreducible.

## The complete split quadratic case

Suppose $n=2$ and $G(G+a)$ is a square. The conic has the rational parametrization
\[
 G=\frac{aH^2}{1-H^2}
\]
for a nonconstant $H\in\mathbb C(X)$. To see this, choose $W^2=G(G+a)$ and put $H=W/(G+a)$. Let $s\in\mathbb C^\times$ satisfy $s^2=a+1$. The two roots in $c$ are
\[
 R_+(H)=\frac{H(sH+1)}{s+H},\qquad
 R_-(H)=\frac{H(sH-1)}{s-H}.
\]
Substitution verifies these formulas directly in
\[
 \mathcal M_{2,a}(Y,c)
 =(Y+a)(Y+a+1)c^2-2Y(Y+a)c+Y(Y-1).
\]

Each rational function $R_\pm(Z)$ has four distinct simple zeros and poles: for $R_+$ they are $0,-1/s,-s,\infty$, and for $R_-$ they are $0,1/s,s,\infty$. Distinctness uses $a\ne0,-1$.

If $R_\pm(H(X))$ were an $r$th power in $\mathbb C(X)$, every local degree of $H$ above these four values would be divisible by $r$. The same Riemann--Hurwitz argument excludes this. Thus each binomial
\[
 c^b-R_\pm(H(X))
\]
is irreducible over $\mathbb C(X)$ for every $b$. Clearing the denominator of each $R_\pm(H)$ gives exactly two irreducible polynomial factors over $\mathbb C(c)$.

Because $\deg G=2\deg H$ and $\deg R_\pm=2$, both factors have degree $\deg G$ in $X$. Their product is the original polynomial up to a nonzero factor in $\mathbb C(c)$; the primitivity argument below ensures that no extra constant-field factor occurs.

## The complete degree-one factorization

Here
\[
 \mathcal M_{1,a}(G,c^b)=(G+a)c^b-G.
\]
Set $h=G/(G+a)$, which is nonconstant because $a\ne0$. Let $e$ be the gcd of its nonzero divisor orders, and set $d=\gcd(b,e)$. Since the constant field is algebraically closed, there is $R\in\mathbb C(X)$ with $h=R^d$. Then
\[
 c^b-h=\prod_{\zeta^d=1}\left(c^{b/d}-\zeta R\right).
\]
The divisor-order gcd of $R$ is $e/d$, relatively prime to $b/d$. Every displayed binomial is therefore irreducible by the binomial criterion. Clearing denominators yields the complete irreducible factorization over $\mathbb C(c)$, with exactly $d$ factors.

## Primitivity, degree, and the base field

For all $n$ under $(a)_n\ne0$,
\[
 \mathcal M_{n,a}(Y,1)=(a)_n,\qquad
 \mathcal M_{n,a}(Y,0)=(-1)^nY^{\underline n}.
\]
Consequently, for $P=V^n\mathcal M_{n,a}(U/V,c^b)$,
\[
 P(X,1)=(a)_nV^n,
 \qquad P(X,0)=(-1)^n\prod_{j=0}^{n-1}(U-jV).
\]
These polynomials are coprime. Thus $P$ is primitive as a polynomial in $c$ over $\mathbb C[X]$. Nor can $P$ have a nonconstant factor depending only on $c$: at any constant $c_0$, the specialization $\mathcal M_{n,a}(Y,c_0^b)$ is nonzero. It equals $(a)_n$ when $c_0^b=1$, and otherwise its coefficient of $Y^n$ is $(c_0^b-1)^n\ne0$. Such a polynomial cannot vanish identically at the transcendental function $G(X)$. Consequently the preceding irreducibility/factorization statements in $\mathbb C(X)[c]$ pass by Gauss's lemma to $\mathbb C(c)[X]$, preserving the number of nonconstant irreducible factors.

If $\deg U>\deg V$, its highest $X$-term comes from the $Y^n$ coefficient $(c^b-1)^n$. Otherwise its highest coefficient is a nonzero scalar times $\mathcal M_{n,a}(G(\infty),c^b)$; this is nonzero because its value at $c=1$ is $(a)_n$. This proves the degree assertion.

All geometric irreducibility conclusions descend to any characteristic-zero coefficient field containing $a$ and the coefficients of $G$. In the quadratic case over a non-algebraically-closed field, the exact discriminant is $4(a+1)G(G+a)$, so the constant factor $a+1$ must be retained when testing a square. The complex classification is the primary statement of this chapter; it is not a numerical irreducibility claim after specializing $c$.

## Singular shapes and Krawtchouk cutoffs

With the convention $Q_{0,a}=1$, the monic continuation has an exact factorization at $a=-j$, $0\le j<n$:
\[
 Q_{n,-j}(Y,p)=Y^{\underline{j+1}}
 Q_{n-j-1,j+2}(Y-j-1,p).
\]
This follows by discarding the vanishing summands $k\le j$ and writing $k=j+1+\ell$ in the remaining sum. The corresponding identity in $\mathcal M$ has the scalar factor $(c-1)^{j+1}$, a unit in $\mathbb C(c)$. Thus rational spectral substitutions and parameter powers reduce the singular shapes to the already completely classified nonsingular family and the explicitly displayed factors $U-rV$ for $0\le r\le j$. Their constant-field roots and multiplicities are precisely the roots and multiplicities of these polynomials.

For the natural Krawtchouk range, take $a=-N$ with an integer $N\ge n$. Then $(a)_n\ne0$, and
\[
 K_n(Y;\pi,N)={}_2F_1(-n,-Y;-N;\pi^{-1})
 =M_n\left(Y;-N,\frac{\pi}{\pi-1}\right).
\]
In particular every fixed cutoff and every admissible degree is covered by the rational-spectral theorem. The parameter-power assertion is in the explicitly displayed Meixner coordinate $c$, or equivalently in the transformed probability coordinate $\pi=c/(c-1)$; no unnoticed change of parameter is being made.

## References and attribution

The defining special-function normalizations are NIST DLMF §18.20, equations 18.20.6--7. The genus-comparison theorem is credited to Guralnick--Müller as detailed in the preceding chapter. Riemann--Hurwitz, Lüroth's theorem, Gauss's lemma, and Capelli's composition and binomial criteria are standard inputs. The two-ladder genus calculation, the all-rational spectral scope, and the uniform parameter-power argument are supplied above in full. The theorem strengthens the earlier polynomial-substitution result; historical priority is not asserted.


\clearpage

# Charlier and Laguerre after every rational substitution

## 1. Complete statements, including every exception

Put
\[
 C_n(Y;A)=\sum_{j=0}^n\binom nj(-A)^{n-j}Y^{\underline j},
 \qquad
 L_n^{(\alpha)}(Y)=\sum_{j=0}^n\binom{n+\alpha}{n-j}\frac{(-Y)^j}{j!}.
\]
The two normalizations satisfy
\[
 C_n(\alpha+n;Y)=n!L_n^{(\alpha)}(Y).
\tag{1}
\]
Let \(K\) be any subfield of \(\mathbb C\), and let \(G=U/V\in K(X)\) be nonconstant, with coprime \(U,V\in K[X]\). Define \(D=\max(\deg U,\deg V)\).

**Theorem A (Charlier).** The polynomial
\[
 V^n C_n(G;A)\in K(A)[X]
\]
has degree \(nD\), and its irreducibility is completely classified as follows.

1. For \(n=1\) and every \(n\ge4\), it is irreducible, even over \(\mathbb C(A)\).
2. For \(n=2\), it is reducible exactly when \(G=H^2\) for some \(H\in K(X)\). The two factors are the primitive numerators of
   \[
   A-G-H,\qquad A-G+H.
   \tag{2}
   \]
   Both are irreducible in \(K(A)[X]\).
3. For \(n=3\), it is reducible exactly when
   \[
   G=R(H),\qquad R(Z)=\frac{Z^3}{3Z+2},\qquad H\in K(X).
   \tag{3}
   \]
   The function \(H\) is necessarily nonconstant. With \(z=A-G\), the factorization is
   \[
   C_3(G;A)=-(z-H)\bigl(z^2+Hz+H^2-3G\bigr).
   \tag{4}
   \]
   After primitive denominator clearing, the first factor is irreducible. The quadratic factor is irreducible exactly when
   \[
   \frac{3(H-2)}{3H+2}
   \tag{5}
   \]
   is not a square in \(K(X)\). If it equals \(J^2\), the remaining two irreducible factors are the primitive numerators of
   \[
   A-G+\frac H2-\frac{HJ}2,
   \qquad
   A-G+\frac H2+\frac{HJ}2.
   \tag{6}
   \]
   Equivalently, the full-splitting case is characterized by
   \[
   H=\frac{2(J^2+3)}{3(1-J^2)}.
   \tag{7}
   \]

Here and below, the *primitive numerator* of a polynomial in the parameter whose coefficients lie in \(K(X)\) means: clear its coefficient denominators in \(K[X]\), then divide by the gcd of the resulting coefficients. This is well-defined up to \(K^\times\). Complete factorizations are understood up to the units of the displayed coefficient field.

**Theorem B (Laguerre).** The polynomial
\[
 V^nL_n^{(\alpha)}(G)\in K(\alpha)[X]
\]
has degree \(nD\), and its irreducibility is completely classified as follows.

1. For \(n=1\) and every \(n\ge4\), it is irreducible, even over \(\mathbb C(\alpha)\).
2. For \(n=2\), it is reducible exactly when \(4G+1=H^2\) for some \(H\in K(X)\). Its two irreducible factors are the primitive numerators of
   \[
   2\alpha-2G+3-H,\qquad 2\alpha-2G+3+H.
   \tag{8}
   \]
3. For \(n=3\), it is reducible exactly when
   \[
   G=S(H),\qquad
   S(Z)=\frac{Z(Z+1)(Z+2)}{3Z+2},\qquad H\in K(X).
   \tag{9}
   \]
   Put \(z=G-\alpha-3\). Then
   \[
   6L_3^{(\alpha)}(G)
   =-(z-H)\bigl(z^2+(H+3)z+H^2+3H+2-3G\bigr).
   \tag{10}
   \]
   After primitive denominator clearing, these are exactly two irreducible factors. The quadratic factor never splits over \(\mathbb C(X)\), so this remains a complete factorization after algebraic extension of the constant field.

The criteria over \(K\) require the displayed rational functions and squares to be defined over \(K\). A geometric factorization need not descend automatically to a smaller constant field. The assertions for \(n=1\) and \(n\ge4\) are absolute with respect to constant-field extension.

Both theorems cover all indices and all nonconstant rational maps. The previous all-polynomial assertions are recovered: neither \(R\circ H\) nor \(S\circ H\) can be a polynomial for nonconstant rational \(H\), since \(R\) and \(S\) each have two distinct poles on \(\mathbb P^1\), and every nonconstant map \(\mathbb P^1\to\mathbb P^1\) is surjective. In degree three, a rational map of degree not divisible by three is consequently always admissible.

## 2. The Guralnick--Müller genus comparison

The following standard comparison supplies a shorter proof than separate subset-resolvent estimates. Müller gives it as Lemma 4.15(a), and credits an earlier observation of Guralnick. We include a complete proof in characteristic zero using regular differentials.

**Genus comparison.** Let \(E/\mathbb C(Y)\) be a finite Galois extension with group \(\Gamma\), and let \(H_0\le\Gamma\) be a subgroup whose coset action is doubly transitive. If \(H\le\Gamma\) acts intransitively on \(\Gamma/H_0\), then
\[
 g(E^H)\ge g(E^{H_0}).
\tag{11}
\]

**Proof.** Work with complex representations of \(\Gamma\). Double transitivity says that the permutation module on \(\Gamma/H_0\) is
\[
 \mathbb C[\Gamma/H_0]=\mathbf1\oplus W,
\]
where \(W\) is irreducible. Indeed, the inner product of its permutation character with itself is the number of orbits on ordered pairs, namely two, and the trivial constituent has multiplicity one.

Since \(H\) is intransitive,
\[
 \dim W^H=\#(H\backslash\Gamma/H_0)-1\ge1.
\]
By Frobenius reciprocity, \(W\) occurs in \(\mathbb C[\Gamma/H]\); the trivial module occurs there once as well. Complete reducibility therefore makes \(\mathbb C[\Gamma/H_0]\) a direct summand of \(\mathbb C[\Gamma/H]\).

Let \(Z\) be the smooth projective curve with function field \(E\), and put \(\mathcal D=H^0(Z,\Omega_Z^1)\). For every subgroup \(J\),
\[
 g(E^J)=\dim\mathcal D^J
 =\dim\operatorname{Hom}_{\Gamma}(\mathbb C[\Gamma/J],\mathcal D).
\tag{12}
\]
The first equality is descent of invariant regular differentials. Locally at a ramification point, with quotient coordinate \(w=z^e\), an invariant regular differential has the form \(z^{e-1}b(z^e)\,dz=b(w)\,dw/e\), and hence descends regularly. The second equality is Frobenius reciprocity. The direct-summand inclusion above proves (11). \(\square\)

**Rational-substitution corollary.** Let \(F(T,Y)\in\mathbb C(Y)[T]\) be separable irreducible, with doubly transitive root action. If its root curve has positive genus, then
\[
 F(T,G(X))\text{ is irreducible over }\mathbb C(X)
\tag{13}
\]
for every nonconstant rational \(G\).

**Proof.** Let \(E\) be the splitting field, put \(L=\mathbb C(X)\) with \(Y=G(X)\), and set \(M=E\cap L\). The group after base change is \(H=\operatorname{Gal}(E/M)\). If it were intransitive on the roots, (11) would give
\[
 g(M)\ge g(\text{root curve})>0.
\]
But \(M\subseteq\mathbb C(X)\) has genus zero by Luroth's theorem. This contradiction proves (13). The restriction description of the base-change group is valid because \(E/\mathbb C(Y)\) is Galois; it does not require \(L/\mathbb C(Y)\) to be Galois. \(\square\)

## 3. The Charlier curve, its exact genus, and its two projections

The polynomial \((-1)^nC_n(Y;A)\), regarded as monic in \(A\), is Eisenstein at \(Y\): all nonleading coefficients are divisible by \(Y\), and its constant coefficient \(Y^{\underline n}\) is divisible exactly once. Thus the curve is irreducible, and both degree-\(n\) projections are connected.

### Projection to \(Y\)

At an integer \(Y=k\), \(0\le k\le n-1\),
\[
 C_n(k;A)=(-A)^{n-k}k!L_k^{(n-k)}(A).
\tag{14}
\]
The Laguerre constant term is nonzero, and its nonzero roots are simple. Simplicity follows from its differential equation: a repeated nonzero root would force all derivatives to vanish. Since \(C_n(Y;0)=Y^{\underline n}\) has a simple zero at \(Y=k\), the cluster at \(A=0\) is locally Eisenstein of degree \(n-k\). The inertia permutation is one \((n-k)\)-cycle, fixing the other roots.

There are no other finite branch values. Indeed, as a polynomial in \(A\), identity (1) gives the differential equation
\[
 A C_{AA}+(Y-n+1-A)C_A+nC=0.
\tag{15}
\]
A multiple nonzero \(A\)-root is impossible by the same differential-equation argument. The possible zero roots have already been listed, and \(k=n-1\) is unramified.

For \(n\ge3\), the \(n\)-cycle proves transitivity, the \((n-1)\)-cycle makes the group doubly transitive, and the transposition makes it \(S_n\). Degrees one and two give the same assertion directly. Here the usual primitive-group argument is elementary: the graph of the conjugates of a transposition has blocks as connected components; primitivity makes it connected, and its edge transpositions generate \(S_n\).

The exponential generating function is
\[
 \sum_{n\ge0}C_n(Y;A)\frac{t^n}{n!}=e^{-At}(1+t)^Y.
\tag{16}
\]
Put \(Y=z^2\), \(A=z^2+zR\), and replace \(t\) by \(t/z\). Coefficientwise as \(z\to\infty\),
\[
 z^{-n}C_n(z^2;z^2+zR)\longrightarrow(-1)^n\operatorname{He}_n(R).
\tag{17}
\]
Hermite has simple roots, symmetric about zero, with a single zero precisely in odd degree. Hensel lifting in \(z^{-1}\) shows that inertia at \(Y=\infty\) is a product of \(\lfloor n/2\rfloor\) disjoint transpositions.

Consequently the genus of the Charlier curve is exactly
\[
 \begin{aligned}
 g_n
 &=1-n+\frac12\left(\sum_{j=2}^n(j-1)+\lfloor n/2\rfloor\right)\\
 &=\left\lfloor\frac{(n-2)^2}{4}\right\rfloor.
 \end{aligned}
\tag{18}
\]
In particular \(g_n\ge n-1\) for every \(n\ge7\).

### Projection to \(A\)

The group on the \(Y\)-roots over \(\mathbb C(A)\) is also \(S_n\) for every \(n\). A full proof, including its signed Hermite input and all its small cases, is supplied in the companion appendix the geometric Charlier group appendix. This is the already-established Atlas group theorem, not a new unproved input. Its argument uses the Hermite limit, a split rational fiber at \(A=0\), and a nonzero third centered root trace to exclude the only possible Hermite-pair imprimitivity system.

The infinity expansion is obtained from (16) with \(A=z^2\), \(Y=z^2+zR\):
\[
 z^{-n}C_n(z^2+zR;z^2)\longrightarrow\operatorname{He}_n(R).
\tag{19}
\]
Thus its infinity inertia is the same product of \(\lfloor n/2\rfloor\) transpositions. The underlying curve is unchanged, so its genus remains (18).

Since \(g_n>0\) for every \(n\ge4\), the rational-substitution corollary proves both desired assertions in every degree at least four. No finite-degree computation is needed for this conclusion.

### A sharp genus threshold

There is a useful stronger formulation. For every \(n\ge2\), the least genus of a smooth connected complex curve \(B\) admitting a nonconstant function \(G\in\mathbb C(B)\) for which either of the two degree-\(n\) pullbacks
\[
 C_n(G;A)\in\mathbb C(B)[A],\qquad
 C_n(Y;G)\in\mathbb C(B)[Y]
\]
is reducible is exactly
\[
 \boxed{g_n=\left\lfloor\frac{(n-2)^2}{4}\right\rfloor.}
\]
Indeed, a reducible pullback produces an intransitive subgroup \(H\), so its intersection field has genus at least \(g_n\) by (11). Since that field is dominated by \(B\), Riemann--Hurwitz gives \(g(B)\ge g_n\). Equality is attained by taking \(B\) to be the original root curve and \(G\) its corresponding projection: the tautological root supplies a linear factor.

Thus every elliptic-curve base change preserves irreducibility for \(n\ge5\), and more generally every base curve of genus less than the displayed exact bound does so. This threshold concerns covers of the parameter line; the parameter in the resulting polynomial remains indeterminate.

## 4. Exact treatment of degrees one, two, and three

Degree one is linear in the independent parameter; its primitive numerator is irreducible in both variable orders.

For Charlier degree two,
\[
 C_2(Y;A)=(A-Y)^2-Y.
\]
It splits over \(K(X)\) exactly when \(G\) is a square, giving (2).

For Laguerre degree two,
\[
 2L_2^{(\alpha)}(G)
 =\alpha^2+(3-2G)\alpha+G^2-4G+2.
\]
Its discriminant is \(4G+1\), giving (8).

For Charlier degree three, put \(z=A-Y\). Direct expansion gives
\[
 C_3(Y;A)=Y(3z+2)-z^3.
\tag{21}
\]
A cubic over a field is reducible exactly when it has a field-valued root. Thus a rational \(A\)-root exists precisely when \(Y=R(H)\). Division gives (4), and its quadratic discriminant is
\[
 H^2-4(H^2-3R(H))
 =H^2\frac{3(H-2)}{3H+2}.
\]
This proves (5)--(7).

For the opposite projection, still writing \(z=A-Y\), equation (21) gives
\[
 C_3(Y;A)
 =-\bigl(z^3+3z^2+(2-3A)z-2A\bigr).
\tag{22}
\]
A rational \(Y\)-root exists precisely when \(A=S(H)\). Dividing the cubic in (22) by \(z-H\) gives (10). Its quadratic discriminant is
\[
 D(H)=\frac{3H^3+12H^2+15H+2}{3H+2}.
\tag{23}
\]
This is never a square in \(\mathbb C(X)\) for nonconstant rational \(H\). Indeed, the cubic numerator \(P(Z)\) has discriminant \(-3456\), and
\[
 P(-2/3)=-32/9\ne0.
\]
The double cover \(W^2=D(Z)\) therefore has precisely four branch points: the three distinct numerator zeros and the simple pole at \(-2/3\). Infinity has even pole order. Riemann--Hurwitz gives genus one. A nonconstant rational \(H\) and a rational square root of \(D(H)\) would define a nonconstant map from \(\mathbb P^1\) to this genus-one curve, which Riemann--Hurwitz forbids. This proves the claimed irreducible quadratic residual.

## 5. Denominator clearing, complete factors, and degree

For Charlier, the leading \(A\)-coefficient of \(V^nC_n(U/V;A)\) is \((-1)^nV^n\), whereas its specialization at \(A=0\) is
\[
 \prod_{j=0}^{n-1}(U-jV).
\]
These are coprime. Thus it is primitive as a polynomial in \(A\) over \(K[X]\).

For Laguerre, use \(Y=\alpha+n\) and (1). The leading \(Y\)-coefficient of \(V^nC_n(Y;U/V)\) is \(V^n\), while its value at \(Y=0\) is \((-U)^n\). It too is primitive.

Gauss's lemma in both orientations therefore transfers the irreducibility statements, and every complete factorization, from \(K(X)[A]\) or \(K(X)[\alpha]\) to \(K(A)[X]\) or \(K(\alpha)[X]\). No positive-parameter-degree factor becomes a unit upon the final localization: such a factor independent of \(X\) would imply a constant parameter value for which a nonzero degree-\(n\) polynomial vanished at the transcendental function \(G(X)\), which is impossible. The linear factors in (2), (6), and (8) are primitive and consequently irreducible. All factors are distinct because the generic polynomials are separable.

Finally, if \(\deg U>\deg V\), the degree-\(n\) spectral term alone supplies degree \(n\deg U\). If \(\deg U\le\deg V\), the coefficient of \(X^{nD}\) is a nonzero scalar times the original polynomial evaluated at the constant \(G(\infty)\); its parameter-leading coefficient is nonzero. Hence the degree is exactly \(nD\) in every case.

## 6. Scope and sources

The current Atlas already proves the generic Charlier and generic Laguerre seed polynomials. Earlier work supplied their complete polynomial-composition classification. The present additional assertion is the complete classification for **all rational substitutions**, including the exact exceptional cubic maps and the complete factors in every exceptional case. This does not classify all numerical parameter specializations.

The Guralnick--Müller genus comparison is credited and proved above; the application to these rational-composition families is developed here. No historical-priority claim is made. The following primary sources fix the normalizations and standard curve-theoretic inputs; the appendix identifies every published ingredient of the geometric group theorem.

1. NIST DLMF, §§18.5, 18.20 and 18.23: Laguerre and Charlier finite sums and generating functions. https://dlmf.nist.gov/18.5 ; https://dlmf.nist.gov/18.20 ; https://dlmf.nist.gov/18.23 .
2. The Stacks Project, §53.12, Riemann--Hurwitz. https://stacks.math.columbia.edu/tag/0C1B .
3. F. Pakovich, *Algebraic curves \(P(x)-Q(y)=0\) and functional equations*, Complex Variables and Elliptic Equations 56 (2011), 199--213. The paper explains the standard connection between monodromy, fiber products and genus; it is related background, not an attribution of the exact theorem above. Author PDF: https://pakovich.github.io/y.pdf .
4. P. Müller, *Finiteness results for Hilbert's irreducibility theorem*, Annales de l'Institut Fourier **52** (2002), 983--1015, §4.5, Lemma 4.15(a), pp. 1005--1006. The remark following the lemma credits Guralnick's earlier observation. https://www.numdam.org/item/10.5802/aif.1907.pdf .
5. The accompanying appendix the geometric Charlier group appendix, reproducing the complete generic Charlier group proof and its exact signed-Hermite certificates from the preceding dossier.

An independent elementary index proof and low-degree cross-checks are preserved in `charlier_rational_elementary_audit.md`. Their standard-library verifier is `verify_charlier_rational.py`, with output `charlier_rational_verification.json`. They are supplementary checks, not finite gaps in the proof above. The small signed-Hermite group inputs in the companion appendix are checked by `verify_hermite_input.py`.


\clearpage

# Appendix: the geometric Charlier group in the spectral variable

This appendix supplies the group input used by the rational-composition theorem. It reproduces the complete argument from the previous dossier, including the published Laguerre input and every small Hermite case. The field is characteristic zero.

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


## Sources and attribution

The Charlier group argument reproduces and independently checks the Atlas's Hermite-limit and centered-trace proof; its inputs and finite exceptions are fully supplied above. No claim of historical priority is made.

1. NIST DLMF §18.5, generalized Laguerre finite sum, and §§18.20, 18.23, Charlier finite sum and generating function: https://dlmf.nist.gov/18.5 ; https://dlmf.nist.gov/18.20 ; https://dlmf.nist.gov/18.23 .
2. S. Laishram, *On the Galois groups of generalized Laguerre polynomials*, Hardy–Ramanujan Journal **37** (2014), 8–12, Theorem 1.1. The parameters \(\pm1/2\) have full symmetric group in every degree and are outside all listed exceptions. https://hrj.episciences.org/1317 ; author PDF https://www.isid.ac.in/~shanta/PAPERS/Gal-SL.pdf .
3. J. Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy **28** (1952), 177–181. https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf .
4. J. Cullinan and F. Hajir, *Primes of prescribed congruence class in short intervals*, Integers **12** (2012), A56, 4 pp. Published p. 2 states the proved modulo-four consequence used above for every \(x\ge7\); Theorem 1 and its finite prime bounds imply it. https://math.colgate.edu/~integers/m56/m56.pdf ; author preprint https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf .
5. Atlas, Charlier argument: https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/special.html#proof-special--charlier-meixner-and-gegenbauer-polynomials-with-indeterminate-parameters . Constant-field argument: https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/round2-orthogonal.html#proof-round2-orthogonal--geometric-groups-of-generic-askey-families . Signed Hermite input: https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/hermite.html .


\clearpage

# Complete Charlier and Laguerre classifications with independent parameter powers

This chapter strengthens the all-rational results by permitting every positive power of the independent parameter. All fields in the main statements have constant field $\mathbb C$. The rational spectral function is always nonconstant. The parameter remains indeterminate throughout.

Write
\[
 C_n(Y;A)=\sum_{j=0}^n\binom nj(-A)^{n-j}Y^{\underline j},
 \qquad G=U/V\in\mathbb C(X),\quad (U,V)=1,
\]
and let $b\ge1$. We classify
\[
 V^n C_n(G;T^b),\qquad V^n L_n^{(T^b)}(G)
\]
over $\mathbb C(T)$. In both cases the degree in $X$ is $n\deg G$.

## 1. Every degree at least four

**Theorem 1.** For every $n\ge4$, every nonconstant rational $G$, and every $b\ge1$, both displayed polynomials are irreducible over $\mathbb C(T)$.

The proof is given below, together with the complete lower-degree classification. This covers arbitrary rational maps, including maps with several poles and with arbitrary ramification.

## 2. Degree three: exactly the same exceptional maps for every parameter power

For Charlier degree three, define
\[
 R(H)=\frac{H^3}{3H+2}.
\]
Then $C_3(G;T^b)$ is reducible if and only if $G=R(H)$ for a nonconstant $H\in\mathbb C(X)$. The complete factorization at $b=1$ was given in the all-rational chapter. Replacing $A$ by $T^b$ in each of its irreducible factors and taking primitive numerators gives the complete irreducible factorization for every $b$.

Thus a base factorization of type $1+2$ in the parameter retains two factors, and a fully split base cubic retains three factors. No extra factor appears from the power $b$.

For Laguerre degree three, define
\[
 S(H)=\frac{H(H+1)(H+2)}{3H+2}.
\]
Then $L_3^{(T^b)}(G)$ is reducible if and only if $G=S(H)$. There are exactly two irreducible factors for every $b$, obtained by substituting $\alpha=T^b$ into the complete linear-times-quadratic factorization from the all-rational chapter and taking primitive numerators.

## 3. Degree two: the complete additional exceptions

We give a uniform description, followed by its proof. Every factor displayed as a rational expression is to be replaced by its primitive numerator in $\mathbb C[X,T]$.

### Charlier

If $G$ is a square, write $G=H^2$. The two base parameter roots are
\[
 r_+=H^2+H,\qquad r_-=H^2-H.
\]
For each sign separately:

* if $b$ is odd or $r_\pm$ is not a square in $\mathbb C(X)$, the factor $T^b-r_\pm$ is irreducible;
* if $b=2e$ and $r_\pm=J^2$, its complete factorization is
  \[
  (T^e-J)(T^e+J),
  \]
  and both factors are irreducible.

This gives exactly two, three, or four factors, as prescribed by these two square tests.

All four factors can occur. For example, put
\[
 u=\frac{1-2X-X^2}{1+X^2},\qquad
 v=\frac{1+2X-X^2}{1+X^2},\qquad
 H=\frac{(1+X^2)^2}{4X(X^2-1)},\qquad G=H^2.
\]
The exact identities
\[
 u^2+v^2=2,\qquad H^2+H=(uH)^2,\qquad H^2-H=(vH)^2
\]
give, for every even $b=2e$, the four irreducible primitive numerators
of $T^e-uH$, $T^e+uH$, $T^e-vH$, and $T^e+vH$.

If $G$ is not a square, the base quadratic is irreducible. It remains irreducible after $A=T^b$, except exactly when $b=2e$ is even and
\[
 \boxed{G=\frac{H^4}{4(H^2-1)}}
\tag{1}
\]
for some nonconstant $H\in\mathbb C(X)$. In this exceptional case put
\[
 K=\frac{H^2}{2}-G.
\]
The complete factorization is
\[
 C_2(G;T^{2e})
 =(T^{2e}-HT^e+K)(T^{2e}+HT^e+K),
\tag{2}
\]
and both factors are irreducible.

### Laguerre

If $4G+1$ is a square, write $4G+1=H^2$. The two base parameter roots are
\[
 r_+=\frac{(H+1)^2-8}{4},\qquad
 r_-=\frac{(H-1)^2-8}{4}.
\]
Apply exactly the same two square tests to $T^b-r_+$ and $T^b-r_-$. Each gives either one irreducible factor, or precisely the two factors $T^{b/2}\pm\sqrt{r_\pm}$ when $b$ is even and $r_\pm$ is a square. This is the complete factorization up to the scalar $1/2$.

In this Laguerre case the two roots cannot both be squares, so the
factor count is two or three. Their product, viewed as a function of
$H$, is
\[
 \frac{((H+1)^2-8)((H-1)^2-8)}{16}.
\]
Its four zeros are distinct and simple. The four-value lemma below
therefore prevents this product from becoming a square under any
nonconstant rational substitution for $H$.

If $4G+1$ is not a square, the base quadratic is irreducible. It remains irreducible after $\alpha=T^b$, except exactly when $b=2e$ and
\[
 \boxed{G=\frac{H^4+6H^2+1}{4(H^2-1)}}
\tag{3}
\]
for a nonconstant $H\in\mathbb C(X)$. Put
\[
 K=\frac{H^2+3}{2}-G.
\]
Then the complete factorization is
\[
 2L_2^{(T^{2e})}(G)
 =(T^{2e}-HT^e+K)(T^{2e}+HT^e+K),
\tag{4}
\]
with both factors irreducible.

The Charlier base-irreducibility hypothesis is part of (1)--(2); its
base-split cases have already been classified separately. In (3)--(4)
the Laguerre hypothesis is automatic for every nonconstant $H$, since
\[
 \frac{4G+1}{H^2}=\frac{H^2+7}{H^2-1}.
\]
The rational function on the right has four distinct simple zeros or
poles, so the four-value lemma makes it a nonsquare after every
nonconstant rational substitution.

## 4. Degree one

The two polynomials are $G-T^b$ and $T^b-(G-1)$, up to signs. For a nonconstant rational function $h$, let $e(h)$ be the positive gcd of the orders of all its zeros and poles on $\mathbb P^1$. Then
\[
 T^b-h
\]
has exactly $d=\gcd(b,e(h))$ irreducible factors. Choose $R\in\mathbb C(X)$ with $h=R^d$; the complete factorization is
\[
 \prod_{\zeta^d=1}(T^{b/d}-\zeta R).
\]
Every factor is irreducible by the binomial criterion. Use $h=G$ for Charlier and $h=G-1$ for Laguerre.

## 5. Two elementary power obstructions

**Four-value lemma.** If a rational function $R(Z)$ has at least four distinct zeros or poles of order $1$ or $-1$, then $R(H(X))$ is not an $r$th power in $\mathbb C(X)$ for any prime $r$ and any nonconstant rational $H$.

Indeed, an $r$th power would force every local degree of $H$ above these four values to be divisible by $r$. For $D=\deg H$, those four fibers contribute at least $4D(1-1/r)\ge2D$ to the ramification divisor, contradicting the total $2D-2$.

**Quadratic-value lemma.** Let $R$ be a degree-two polynomial with distinct roots. For every nonconstant rational $H$, $R(H)$ is neither an odd-prime power nor a fourth power in $\mathbb C(X)$. If $R(H)=J^2$, then $J$ is not a prime power in $\mathbb C(X)$.

For an odd prime $r$, the two simple zeros and the double pole of $R$ force all local degrees above three distinct values to be divisible by $r$. Their ramification contribution is at least $3D(1-1/r)\ge2D$. For a fourth power, the two zero fibers must have degrees divisible by four and the pole fiber by two, giving
\[
 D(3/4+3/4+1/2)=2D.
\]
Both are impossible. If $J$ were a square, $R(H)$ would be a fourth power; if $J$ were an odd-prime power, so would $R(H)$. This proves the final assertion.

We also use the elementary norm implication: if an element is an $r$th power in a finite extension, its norm is an $r$th power in the base field. These obstructions, together with Capelli's composition and binomial criteria, will prove every claimed irreducible factor. Over $\mathbb C$, the extra $-4K^4$ binomial obstruction is already contained in $K^2$.

## 6. Proof in degrees at least three when the base is irreducible

The all-rational chapter proves the base irreducibility for $n\ge4$ and exactly identifies its cubic exceptions. Let $L/\mathbb C(X)$ be the parameter root field after a base-irreducible substitution $G$; write its parameter root as $A$ for Charlier or $\alpha$ for Laguerre. It suffices to prove that this root is not an $r$th power for every prime $r$.

For Charlier, on the original root curve the parameter has a simple zero at each point
\[
 (Y,A)=(j,0),\qquad0\le j<n.
\]
The projection to $Y$ has local degree $n-j$ there. After the base change $Y=G(X)$ of local degree $e$, the parameter order on each normalized branch is $e/\gcd(e,n-j)$. If that order is divisible by $r$, then $e$ is divisible by $r$. An $r$th-power parameter would therefore force complete $r$-divisibility over all $n$ distinct values $0,\ldots,n-1$.

For Laguerre, the zero-parameter fiber is $L_n^{(0)}(Y)$. Its $n$ roots are distinct and nonzero: the constant term is one, and the differential equation excludes a repeated nonzero root. At each such point the derivative in the spectral coordinate is nonzero, so $\alpha$ is a local parameter on the curve. If the projection has local degree $e_0$, the same base-change formula is $e/\gcd(e,e_0)$. Thus an $r$th-power parameter again forces all local degrees of $G$ over $n$ distinct values to be divisible by $r$.

For $n\ge4$, four such values contradict Riemann--Hurwitz. For $n=3$, the three values suffice for every odd prime $r$. For $r=2$ there is an additional unramified point above spectral infinity, where the parameter has a simple pole. This is the zero-Hermite branch in the infinity expansion from the preceding chapter. It is also explicit in the cubic parametrizations: both $R(H)$ and $S(H)$ have a simple pole at $H=-2/3$, and the corresponding parameter has a simple pole there as well. Hence all pole degrees of $G$ would be even, supplying a fourth value and the required contradiction.

Capelli's criterion proves irreducibility after every parameter power in all these cases.

## 7. Proof for the split cubics

### Charlier

If $G=R(H)$, the rational parameter root is
\[
 A_0=S(H)=\frac{H(H+1)(H+2)}{3H+2}.
\]
This function of $H$ has three simple zeros and a distinct simple pole, so the four-value lemma excludes every prime power after any further rational substitution $H(X)$. Thus its linear factor remains irreducible after every parameter power.

If the residual quadratic is irreducible, the norm of either of its parameter roots is
\[
 N_2(H)=\frac{H^2(H-2)(H+1)(H^2-2H-2)}{(3H+2)^2}.
\tag{5}
\]
It has four distinct simple zeros at $2,-1,1+\sqrt3,1-\sqrt3$, none a pole. The four-value lemma excludes every prime power of this norm, hence every prime power of the parameter root in its quadratic field. Capelli then preserves the quadratic factor under every $T^b$.

If the base cubic splits completely, each rational root has the form $S(H_i)$, since setting $H_i=A_i-G$ gives $G=R(H_i)$. Apply the same four-value argument to each of the three roots. Thus this case also has no additional factors after parameter powers.

### Laguerre

For $G=S(H)$, its rational parameter root is
\[
 \alpha_0=G-H-3=\frac{H^3-9H-6}{3H+2}.
\]
The cubic numerator has discriminant $1944\ne0$ and is nonzero at $-2/3$. Therefore this function has four distinct simple divisor values, and its parameter powers remain irreducible.

The residual quadratic is always irreducible by the all-rational theorem. Its parameter-root norm is
\[
 N_2(H)=\frac{H^6+9H^5+15H^4-30H^3-42H^2+8}{(3H+2)^2}.
\tag{6}
\]
The numerator has discriminant $267986092032\ne0$ and value $64/729$ at $-2/3$. It consequently has six distinct simple zeros, none a pole. The four-value lemma and the norm implication exclude every prime power. Capelli proves the asserted two-factor classification for every $b$.

## 8. Proof for the quadratic exceptions

In the base-split cases the parameter roots are the two degree-two polynomials in $H$ listed in Section 3. Each has distinct roots. The quadratic-value lemma shows that only a square obstruction can occur, and that after extracting a square root no further prime-power obstruction remains. This proves exactly the two separate square tests and all their irreducible factors.

Suppose next that the Charlier base quadratic is irreducible. Put $W^2=G$ and work in $L=\mathbb C(X)(W)$, with parameter root $A=G+W$. Its norm is $G(G-1)$, so the quadratic-value lemma excludes all odd-prime powers. If $A=(u+vW)^2$, comparison in the basis $1,W$ gives
\[
 2uv=1,\qquad u^2+v^2G=G.
\]
Thus $u\ne0$; setting $H=2u$ gives exactly (1). Conversely, (1) makes
\[
 \beta=\frac H2+\frac WH
\]
a square root of $A$ in $L$. Its norm is
\[
 N_{L/\mathbb C(X)}(\beta)
 =\frac{H^2}{2}-G
 =\frac{H^2(H^2-2)}{4(H^2-1)}.
\tag{7}
\]
The simple zeros $\pm\sqrt2$ and simple poles $\pm1$ give four distinct values. Thus this norm, and hence $\beta$, is not a prime power. The minimal polynomials of $\beta$ and $-\beta$ are $Z^2\mp HZ+K$. Capelli proves that replacing $Z$ by $T^e$ preserves both irreducibilities, giving (2).

For Laguerre put $W^2=4G+1$ and
\[
 \alpha=\frac{2G-3+W}{2}.
\]
Its norm is $G^2-4G+2$, so again no odd-prime power is possible. If $\alpha=(u+vW)^2$, then
\[
 2uv=\frac12,\qquad u^2+v^2(4G+1)=\frac{2G-3}{2}.
\]
Setting $H=2u$ gives exactly (3); conversely its square root is
\[
 \beta=\frac H2+\frac W{2H}.
\]
Its norm is
\[
 K=\frac{H^2+3}{2}-G
 =\frac{H^4-2H^2-7}{4(H^2-1)}.
\tag{8}
\]
The numerator has four distinct roots, none equal to $1$ or $-1$. Its four simple zeros already give the four-value obstruction. Thus $\beta$ is not a prime power, and its two conjugate-sign minimal polynomials give exactly (4), with irreducibility preserved under every $T^e$.

This exhausts the binomial obstructions, so every quadratic case has been proved.

## 9. Denominators, factor counts, and scope

At $T=0$, the cleared Charlier polynomial equals $\prod_{j=0}^{n-1}(U-jV)$; its highest $T$-coefficient is a nonzero multiple of $V^n$. For Laguerre, the highest $T$-coefficient is a nonzero multiple of $V^n$, while the spectral leading term at a zero of $V$ is a nonzero multiple of $U^n$. Hence both cleared polynomials are primitive as polynomials in $T$ over $\mathbb C[X]$.

No nonconstant factor depending only on $T$ can occur. At every constant $T=t_0$, the original polynomial remains a nonzero degree-$n$ polynomial in its spectral variable, and it cannot vanish identically at the transcendental function $G(X)$. Gauss's lemma therefore transfers all irreducible factors and their exact counts between the two polynomial-variable orders. The degree $n\deg G$ follows as in the all-rational chapter.

These theorems concern function fields. They make no assertion that every numerical specialization of the independent parameter is irreducible over $\mathbb Q$. Their proofs use the already proved all-rational classification, Riemann--Hurwitz, exact quadratic-field coefficient comparison, and Capelli's criteria. No historical-priority assertion is made.


\clearpage

# Six fixed-q families: every polynomial spectral map and every natural parameter power

## Complete statement and normalization

Throughout, $q\in\mathbb C^\times$ is fixed and is not a root of unity, $G\in\mathbb C[X]$ is any nonconstant polynomial, and $m\ge1$. Every remaining named parameter in the coefficient field is transcendental. Nonzero factors depending only on that parameter are units and do not affect irreducibility in $X$.

The Newton theorem proved in the universal Newton polynomial-substitution chapter gives the following complete classification for the six families below.

| Named family | Fixed admissibility | Indeterminate parameter |
|---|---|---|
| q-Meixner $M_n(Y;B,c;q)$ | $(Bq;q)_n\ne0$ | $c$, replaced by $c^m$ |
| q-Charlier $C_n(Y;a;q)$ | every such $q$ | $a$, replaced by $a^m$ |
| Quantum q-Krawtchouk $K_n^{\rm qtm}(Y;p,N;q)$ | integers $N\ge n\ge1$ | $p$, replaced by $p^m$ |
| Affine q-Krawtchouk $K_n^{\rm Aff}(Y;p,N;q)$ | integers $N\ge n\ge1$ | $p$, replaced by $p^m$ |
| Al-Salam–Carlitz I $U_n^{(a)}(Y;q)$ | every such $q$ | $a$, replaced by $a^m$ |
| Al-Salam–Carlitz II $V_n^{(a)}(Y;q)$ | every such $q$ | $a$, replaced by $a^m$ |

| Named family | Distinguished spectral value $r$ | Degree-two exceptional parameter condition |
|---|---|---|
| q-Meixner | $1$ | $B=(3q+1)/(q^2(1-q))$ |
| q-Charlier | $1$ | $q=-1/3$ |
| Quantum q-Krawtchouk | $1$ | $(3q+1)q^{N-1}=1-q$ |
| Affine q-Krawtchouk | $q^{-N}$ | $q+3=(q-1)q^{N-1}$ |
| Al-Salam–Carlitz I | $1$ | none |
| Al-Salam–Carlitz II | $1$ | none |

For every row, replace $Y$ by $G(X)$. Then:

* For every $n\ge3$, the polynomial is irreducible.
* For $n=2$, it is irreducible unless the displayed parameter condition holds **and** $G-r$ is a square in $\mathbb C[X]$. If both hold, it has exactly two irreducible factors, each of degree $\deg G$ in $X$, for every $m$.
* For $n=1$, let $e$ be the gcd of the zero multiplicities of $G-r$. There are exactly $\gcd(m,e)$ irreducible factors, each of degree $\deg G/\gcd(m,e)$ in $X$.

For all rows, the total degree in $X$ is $n\deg G$. These statements cover every admissible index, every fixed parameter in the stated range, every nonconstant polynomial $G$, and every positive natural-parameter exponent.

For q-Meixner, the condition $(Bq;q)_n\ne0$ is the exact condition at the displayed index. If a single fixed $B$ is to be used for all $n$, require $B\notin\{q^{-1},q^{-2},\ldots\}$. No assertion is being made after a numerical specialization of the remaining transcendental parameter.

## 1. q-Meixner and q-Charlier

The standard finite series is
\[
 M_n(Y;B,c;q)={}_2\phi_1\!\left(\begin{matrix}q^{-n},Y\\ Bq\end{matrix};q;-q^{n+1}/c\right).
\]
Using
\[
 \frac{(q^{-n};q)_k}{(q;q)_k}
 =(-1)^kq^{-nk+\binom k2}{n\brack k}_q
\]
and $(Y;q)_k=(-1)^kq^{\binom k2}\prod_{j<k}(Y-q^{-j})$, we obtain
\[
 c^nM_n(Y;B,c;q)
 =\sum_{k=0}^n\gamma_k
 \prod_{j=0}^{k-1}(Y-q^{-j})c^{n-k},
 \qquad
 \gamma_k=\frac{(-1)^k{n\brack k}_q q^{k^2}}{(Bq;q)_k}.
\tag{1.1}
\]
All coefficients are nonzero under the stated conditions, and the nodes are distinct.

At $n=2$, the Newton discriminant degenerates precisely when $\gamma_1^2=4\gamma_0\gamma_2$. Here
\[
 \gamma_0=1,\qquad
 \gamma_1=-\frac{q(q+1)}{1-Bq},\qquad
 \gamma_2=\frac{q^4}{(1-Bq)(1-Bq^2)}.
\]
Consequently
\[
 \gamma_1^2-4\gamma_0\gamma_2
 =-\frac{q^2(q-1)\bigl(3q+1+Bq^2(q-1)\bigr)}
 {(1-Bq)^2(1-Bq^2)}.
\]
It vanishes exactly when $B=(3q+1)/(q^2(1-q))$. This gives the first row. Setting $B=0$ gives q-Charlier and its unique degree-two exceptional value $q=-1/3$.

Multiplying by $c^{mn}$ or $a^{mn}$ after the parameter power is a unit in the relevant rational function field, so the polynomial normalization has exactly the same irreducibility as the standard named polynomial.

## 2. Quantum q-Krawtchouk

The standard series is
\[
 K_n^{\rm qtm}(Y;p,N;q)
 ={}_2\phi_1\!\left(\begin{matrix}q^{-n},Y\\ q^{-N}\end{matrix};q;pq^{n+1}\right).
\]
Set $T=p^{-1}$. Then
\[
 T^nK_n^{\rm qtm}(Y;T^{-1},N;q)
 =\sum_{k=0}^n\frac{{n\brack k}_q q^{k^2}}{(q^{-N};q)_k}
 \prod_{j=0}^{k-1}(Y-q^{-j})T^{n-k}.
\tag{2.1}
\]
The denominator is nonzero for $k\le n\le N$. Thus this is another Newton expansion with every coefficient nonzero.

The degree-two condition is the q-Meixner condition with $B=q^{-N-1}$; the sign difference in the first coefficient disappears on squaring. It simplifies to
\[
 (3q+1)q^{N-1}=1-q.
\]
The native substitution $p\mapsto p^m$ is precisely $T\mapsto T^m$ under field inversion. Hence the theorem applies to the actual probability parameter, with no change to its exponent.

For example, at $N=2$ the exceptional equation is $(q+1)(3q-1)=0$. The admissible exceptional value is $q=1/3$; the root of unity $q=-1$ is excluded by the standing hypothesis. This example illustrates why the degree-two parameter condition cannot simply be omitted.

## 3. Affine q-Krawtchouk: the exact transformation

The direct ${}_3\phi_2$ definition has a denominator Newton basis in $p$, so one must not silently treat that expansion as a power basis. The primary source supplies the transformation
\[
 \boxed{K_n^{\rm Aff}(Y;p,N;q)
 =\frac{K_n^{\rm qtm}(q^NY;p^{-1},N;q^{-1})}
 {(p^{-1}q^{-1};q^{-1})_n}.}
\tag{3.1}
\]
This is the remark following Koekoek–Swarttouw equation (3.16.12), with $q$ replaced by its inverse. The denominator depends only on the coefficient-field parameter and is a unit. The spectral substitution is only the constant scaling $G\mapsto q^NG$, and the native parameter power becomes $p^{-m}$ on the quantum side. Both transformations preserve exactly the scope of the preceding theorem.

Substituting $q^{-1}$ into the quantum exceptional condition gives
\[
 q+3=(q-1)q^{N-1}.
\]
The square condition on the spectral map is $q^NG-1$ square, equivalently $G-q^{-N}$ square, because nonzero complex constants are squares. This explains both the degree-two row and the degree-one distinguished value.

## 4. Al-Salam–Carlitz I and II

The ASC I finite expansion is
\[
 U_n^{(a)}(Y;q)
 =\sum_{k=0}^n{n\brack k}_q
 \prod_{j=0}^{k-1}(Y-q^j)(-a)^{n-k}q^{\binom{n-k}{2}}.
\]
Its nodes are $q^j$, and every coefficient is nonzero. At degree two,
\[
 U_2^{(a)}(Y;q)
 =qa^2-(q+1)(Y-1)a+(Y-1)(Y-q).
\]
The discriminant-leading condition is
\[
 (q+1)^2-4q=(q-1)^2\ne0.
\]
Thus no degree-two exception occurs for any admissible $q$. The identity
\[
 V_n^{(a)}(Y;q)=U_n^{(a)}(Y;q^{-1})
\]
gives the same conclusion for ASC II. In particular, for each of these two named families, every $n\ge2$, every polynomial $G$, and every positive parameter power give an irreducible polynomial, with no boundary exceptions at all.

## 5. How to recover every exceptional factor explicitly

The table's exceptions are not merely existence criteria. In any degree-two Newton normalization
\[
 F(T,Y)=\gamma_0T^2+\gamma_1(Y-r)T+\gamma_2(Y-r)(Y-s),
\]
assume $\gamma_1^2=4\gamma_0\gamma_2$ and write $G-r=H^2$. Choose $\eta^2=s-r$, and put $b=-\gamma_1/\gamma_0$. Then
\[
 F(T^m,G)=\gamma_0
 \left(T^m-\frac b2H(H+\eta)\right)
 \left(T^m-\frac b2H(H-\eta)\right).
\]
Both factors are irreducible. Apply the explicit parameter inversion and spectral scaling above for the quantum and affine rows. For degree one, absorb the nonzero constant factor into $R\propto G-r$, write $R=H^d$ with $d=\gcd(m,e)$, and use
\[
 T^m-R=\prod_{\zeta^d=1}(T^{m/d}-\zeta H).
\]
This provides the full factorization in every exception.

## Primary normalizations and scope

The defining series and transformations are from Roelof Koekoek and René F. Swarttouw, *The Askey-scheme of hypergeometric orthogonal polynomials and its q-analogue* (1998), §§3.13, 3.14, 3.16, 3.23–3.25, https://tudelft.roelofkoekoek.nl/documents/as98.pdf . The coefficient calculations, the all-polynomial scope, the exact quadratic boundaries, and the parameter-power conclusions are proved above and in the universal Newton chapter. Historical priority is not asserted.


\clearpage

# Al-Salam–Carlitz I and II and q-Charlier: every rational spectral substitution

## 1. Definitions and the precise complete result

Fix $q\in\mathbb C^\times$ that is not a root of unity. Write
\[
 {n\brack k}_q=\frac{(q;q)_n}{(q;q)_k(q;q)_{n-k}},\qquad
 (Y;q)_k=\prod_{j=0}^{k-1}(1-Yq^j).
\]
Define the following polynomial normalizations:
\[
 U_{n,q}(Y,A)=\sum_{k=0}^n{n\brack k}_q
 \prod_{j=0}^{k-1}(Y-q^j)(-A)^{n-k}q^{\binom{n-k}{2}},
\tag{1.1}
\]
\[
 \mathcal C_{n,q}(Y,A)=\sum_{k=0}^n{n\brack k}_q
 q^{k(k+1)/2}(Y;q)_k A^{n-k}.
\tag{1.2}
\]
Here $U_{n,q}$ is the standard Al-Salam–Carlitz I polynomial $U_n^{(A)}(Y;q)$, and
\[
 \mathcal C_{n,q}(Y,A)=A^n C_n(Y;A;q)
\]
for the standard q-Charlier polynomial. Al-Salam–Carlitz II is obtained by replacing $q$ by $q^{-1}$ in (1.1). These normalizations follow directly from Koekoek–Swarttouw, equations (3.23.1), (3.24.1), and the remark following (3.24.11).

Let $G=U/V\in\mathbb C(X)$ be nonconstant, with $U,V$ coprime, and put $D=\max(\deg U,\deg V)$. For $b\ge1$, consider
\[
 V^nU_{n,q}(G,A^b),\qquad V^n\mathcal C_{n,q}(G,A^b)
\tag{1.3}
\]
as polynomials in $X$ over $\mathbb C(A)$. Each has degree $nD$.

The classification below includes every $n\ge1$, every such fixed $q$, every rational $G$, and every $b\ge1$.

* **Every $n\ge4$:** both polynomials in (1.3) are irreducible.
* **Degree three:** set
  \[
  P(q)=9q^4+10q^3+6q^2+3q-1.
  \]
  If $P(q)\ne0$, both polynomials are irreducible. At the four values with $P(q)=0$, the exact rational-composition exceptions are the explicitly parametrized maps in §3. There are either one, two, or three irreducible factors; the parameter power $b$ never changes their number or the factor degrees.
* **Degree two, Al-Salam–Carlitz I:** reducibility is equivalent to
  \[
  (q-1)(G-1)((q-1)G+3q+1)\in\mathbb C(X)^2.
  \tag{1.4}
  \]
  If (1.4) holds there are exactly two irreducible factors, each of degree $D$ in $X$. This remains the complete classification for every $b$.
* **Degree two, q-Charlier, $q\ne-1/3$:** reducibility is equivalent to
  \[
  -q^2(q-1)(G-1)((3q+1)G+q-1)\in\mathbb C(X)^2.
  \tag{1.5}
  \]
  Again there are exactly two factors, of degree $D$, when the square condition holds, and parameter powers cause no additional factors.
* **Degree two, q-Charlier, $q=-1/3$:** the exact identity
  \[
  \mathcal C_{2,-1/3}(Y,A)
  =\frac{16}{81}\,C_2\left(\frac{1-Y}{4};\frac94 A\right),
  \qquad C_2(Z;T)=T^2-2ZT+Z(Z-1),
  \tag{1.6}
  \]
  reduces the complete answer to the classical Charlier quadratic classification. A self-contained version is given in §6.
* **Degree one:** let $e$ be the gcd of all nonzero orders of the zeros and poles of $G-1$. There are exactly $\gcd(b,e)$ irreducible factors. Their degrees in $X$ are all $D/\gcd(b,e)$.

Replacing $q$ by $q^{-1}$ gives the full Al-Salam–Carlitz II classification, including its cubic exceptional values $P(q^{-1})=0$.

## 2. The Newton cover and the projective relation

Every coefficient in (1.1) and (1.2) is nonzero, and their Newton nodes are respectively $1,q,\ldots,q^{n-1}$ and $1,q^{-1},\ldots,q^{-(n-1)}$. Consequently their projection to $Y$ is irreducible by Eisenstein at $Y=1$. The fibers over the first two nodes give an $n$-cycle and an $(n-1)$-cycle; the geometric monodromy group is doubly transitive.

The two plane curves are projectively equivalent. Direct comparison of the finite sums gives
\[
 \boxed{\mathcal C_{n,q}(Y,A)
 =q^{n(n+1)/2}Y^n
 U_{n,q}\left(Y^{-1},-\frac{A}{q^nY}\right).}
\tag{2.1}
\]
The spectral projections differ only by $Y\mapsto1/Y$. In particular their root curves have the same genus, and their irreducibility under arbitrary rational spectral substitutions is equivalent before parameter powers. The substitution in the polynomial variable is multiplication by a nonzero element of $\mathbb C(X)$, which preserves irreducibility there.

For $n\ge5$, the uniform Newton theorem applies: the root genus is at least
\[
 1-n+\frac{n(n-1)}4>0.
\]
The Guralnick–Müller genus comparison therefore proves irreducibility after every rational spectral substitution. The only work needed for a complete all-degree classification is the cubic and quartic analysis below and the explicit quadratic cases.

We will also use two elementary geometric observations about (1.1). Its homogeneous degree-$n$ part is
\[
 \prod_{j=0}^{n-1}(Y-q^jA).
\tag{2.2}
\]
Thus the projective curve has $n$ distinct smooth points at infinity, and both $Y$ and $A$ have a simple pole at each. Secondly, homogenizing (1.1) introduces a symmetry interchanging $A$ and the homogenizing coordinate. Equivalently,
\[
 U_{n,q}(Y,A)=A^nU_{n,q}(Y/A,1/A).
\tag{2.3}
\]
For a wholly finite verification, the coefficient of $A^iZ^jY^{n-i-j}$ in the homogenization is
\[
 (-1)^{i+j}q^{\binom i2+\binom j2}
 \frac{(q;q)_n}{(q;q)_i(q;q)_j(q;q)_{n-i-j}}.
\]
It is symmetric in $i,j$, proving (2.3) without any analytic restriction on $|q|$.

## 3. Cubics: exact genus, exceptional maps, and full factorization

Put $S=q^2+q+1$. Formula (1.1) becomes
\[
 \begin{aligned}
 F_q(Y,A):=U_{3,q}(Y,A)
 ={}&-q^3A^3+qS(Y-1)A^2\\
 &-S(Y-1)(Y-q)A+(Y-1)(Y-q)(Y-q^2).
 \end{aligned}
\tag{3.1}
\]
This is an irreducible plane cubic. Hence it has at most one singular point. Its three points at infinity are smooth by (2.2), and its points with $A=0$ are smooth because the three zeros of $F_q(Y,0)$ are distinct. If an affine singular point exists, uniqueness and the involution (2.3) imply that it is fixed by
\[
 (Y,A)\longmapsto(Y/A,1/A).
\]
It must therefore lie either on $A=1$ or at $(Y,A)=(0,-1)$. The latter point is smooth, since
\[
 (F_q)_Y(0,-1)=(q-1)(q^2+q+1)\ne0.
\]

On the line $A=1$, symmetry of the homogeneous cubic gives
\[
 3F_q(Y,1)=Y(F_q)_Y(Y,1)+2(F_q)_A(Y,1).
\]
Thus a point on that line is singular exactly when it is a repeated root of $F_q(Y,1)$. Direct expansion gives
\[
 \operatorname{disc}_Y F_q(Y,1)=4q^3(q-1)^3P(q).
\tag{3.2}
\]
It follows that the root genus is one if $P(q)\ne0$ and zero if $P(q)=0$. In the latter case its unique singular point is
\[
 A=1,\qquad Y=h_q:=\frac{-9q^3+8q^2+5q+5}{9}.
\tag{3.3}
\]
These formulas can be verified by substituting (3.3) into $F_q$ and its two first derivatives and reducing modulo $P(q)$. The polynomial $P$ has discriminant $-807003\ne0$, and it is coprime to its reciprocal polynomial. Therefore all its four roots are distinct, nonzero, and off the unit circle, so all are admissible fixed values of $q$.

### 3.1. Explicit parametrization at every exceptional q

Assume $P(q)=0$, and abbreviate $h=h_q$. Define
\[
 B_q(Z)=(Z-1)(Z-q)(Z-q^2),
\]
\[
 T_q(Z)=\frac{(Z-h+1)(Z-h+q)(Z-h+q^2)}{B_q(Z)},
 \qquad R_q(Z)=h+Z(T_q(Z)-1).
\tag{3.4}
\]
These are degree-three rational functions, and
\[
 F_q(R_q(Z),T_q(Z))=0.
\tag{3.5}
\]
To derive the parametrization, intersect the cubic with the line $Y=h+Z(A-1)$ through its singular point. Writing $A=1+t$ gives
\[
 F_q(h+Zt,1+t)=t^2(A_q(Z)+B_q(Z)t).
\]
The third point has $t=-A_q/B_q$; consequently $T_q=1-A_q/B_q$ and $R_q=h-ZA_q/B_q$. The three zeros of $T_q$ correspond to the smooth points $(Y,A)=(1,0),(q,0),(q^2,0)$, giving the product expression in (3.4). A common zero of $A_q$ and $B_q$ would make the corresponding line a component of the cubic, contrary to irreducibility. Thus no cancellation occurs. Projection from the singular point is birational, so (3.4) parametrizes the entire normalization.

For Al-Salam–Carlitz I, the cubic after rational substitution is reducible if and only if
\[
 \boxed{G=R_q(H)\quad\text{for some nonconstant }H\in\mathbb C(X).}
\tag{3.6}
\]
Indeed, a reducible cubic over a field has a root in that field. Such a root gives a rational map to the cubic and hence, by the birational parametrization, the displayed form. Conversely (3.5) supplies the root $A=T_q(H)$.

For q-Charlier, the corresponding condition is
\[
 \boxed{G=1/R_q(H),}
\tag{3.7}
\]
and the root is
\[
 A=-q^3T_q(H)/R_q(H).
\tag{3.8}
\]

### 3.2. Explicit remaining factors

The following rule completely factors the exceptional ASC cubic. Put $g=R_q(H)$, $r=T_q(H)$ and
\[
 b_q(Y)=-\frac{S}{q^2}(Y-1),\qquad
 c_q(Y)=\frac{S}{q^3}(Y-1)(Y-q).
\]
Then
\[
 \frac{F_q(g,A)}{-q^3}
 =(A-r)\bigl(A^2+(b_q(g)+r)A+c_q(g)+b_q(g)r+r^2\bigr).
\tag{3.9}
\]
The quadratic splits exactly when
\[
 \delta_q(H):=b_q(g)^2-2b_q(g)r-3r^2-4c_q(g)
\tag{3.10}
\]
is a square in $\mathbb C(X)$. If it is, its two roots are
\[
 \frac{-b_q(g)-r\pm\sqrt{\delta_q(H)}}2.
\]
This gives every irreducible factor. Formula (2.1) transfers them to q-Charlier by replacing $g$ with $1/g$ and multiplying every parameter root by $-q^3/g$.

After replacing $A$ by $A^b$, every irreducible factor in (3.9), or its q-Charlier counterpart, remains irreducible. The proof is in §5. Thus the factor degrees in $X$ are $D+2D$ in the two-factor case and $D+D+D$ in the fully split case. There is no unclassified exceptional parameter or degree.

## 4. Quartics: a uniform positive-genus proof and its exact certificate

Let $F=U_{4,q}(Y,A)$. Its root cover over $Y$ has mandatory ramification indices $4,3,2$ at $(Y,A)=(1,0),(q,0),(q^2,0)$, contributing $3+2+1=6$ to the ramification divisor. If its genus were zero, Riemann–Hurwitz would give total ramification exactly six. There could be no other ramification at any point of the normalization.

The discriminant has the exact factorization
\[
 \operatorname{disc}_A F
 =q^8(q-1)^6(q+1)^2
 (Y-1)^3(Y-q)^2(Y-q^2)\,R_q^{[4]}(Y),
\tag{4.1}
\]
where $R_q^{[4]}$ is a degree-six polynomial. Genus zero would force $R_q^{[4]}$ to be a square in $\mathbb C[Y]$. One way to see this without any smooth-affine-model assumption is to use Puiseux expansions: the parity of the order of a polynomial discriminant equals the parity of the inertia permutation. Under the supposed genus-zero ramification, the only odd inertia permutations occur at $Y=1,q^2$. Removing the displayed factors leaves even order at every finite point, hence a polynomial square up to a nonzero constant.

Here is an exact, short certificate that this necessary square condition never holds for admissible $q$. Write
\[
 R_q^{[4]}(Y)=\sum_{j=0}^6 a_jY^j,
 \qquad a_6=(q-1)^6(q+1)^2(q^2+q+1)^2\ne0.
\]
If this polynomial is a square, its monic square root must be $Y^3+v_2Y^2+v_1Y+v_0$, where
\[
 v_2=\frac{a_5}{2a_6},\qquad
 v_1=\frac{a_4/a_6-v_2^2}{2},\qquad
 v_0=\frac{a_3/a_6-2v_2v_1}{2}.
\]
Consequently both
\[
 a_2/a_6-v_1^2-2v_2v_0=0,
 \qquad a_1/a_6-2v_1v_0=0
\tag{4.2}
\]
must hold. Substitution from (4.1), cancellation, and removal of factors $q-1,q+1,q^2+q+1$ give respectively the polynomials
\[
\begin{aligned}
 E_{17}(q)={}&405q^{17}+2187q^{16}+7087q^{15}+17039q^{14}
 +32012q^{13}+49944q^{12}\\
 &+64233q^{11}+70793q^{10}+66356q^9+53532q^8
 +36481q^7+21057q^6\\
 &+9808q^5+3684q^4+967q^3+135q^2-5q-3,
\end{aligned}
\]
\[
\begin{aligned}
 E_{20}(q)={}&243q^{20}+1026q^{19}+2361q^{18}+2788q^{17}
 -151q^{16}-10440q^{15}\\
 &-27054q^{14}-47148q^{13}-63160q^{12}-71788q^{11}
 -68548q^{10}\\
 &-57356q^9-41140q^8-26072q^7-14066q^6-6452q^5
 -2419q^4\\
 &-630q^3-85q^2+8q+3.
\end{aligned}
\]
These polynomials are coprime. To make this assertion independently checkable with only small integers, work modulo 101. The coefficient lists below are in descending order:
\[
\begin{aligned}
 A_{19}:&\ [35,-25,8,46,-35,17,10,41,-42,20,\\
 &\qquad -15,11,-28,-12,41,-3,-1,-24,-39,39],\\
 B_{16}:&\ [9,-42,-28,-13,-23,-13,-29,27,-46,\\
 &\qquad -35,2,-12,14,10,12,-34,-28].
\end{aligned}
\]
Direct multiplication gives
\[
 A_{19}E_{17}+B_{16}E_{20}\equiv1\pmod{101}.
\tag{4.3}
\]
Since neither leading coefficient $405,243$ vanishes modulo 101, a common positive-degree factor over $\mathbb Q$ would retain positive degree on reduction, contradicting (4.3). Hence there is no complex common zero. The square condition is impossible, so the quartic root genus is positive for every admissible $q$.

Double transitivity and the genus comparison now prove all rational substitutions irreducible for $n=4$. The q-Charlier conclusion follows from (2.1). The exact symbolic verifier provided with this chapter reconstructs the discriminant, extracts the two conditions, and checks (4.3); it is a finite certificate of the displayed identities, not a finite-degree substitute for the all-$n$ argument.

## 5. Why parameter powers introduce no higher-degree exceptions

We use the following consequence of Riemann–Hurwitz repeatedly. If a rational function $R(Z)$ has at least four distinct simple zeros or simple poles, then $R(H(X))$ is not an $r$th power in $\mathbb C(X)$ for any nonconstant rational $H$ and any prime $r$. Otherwise every local degree of $H$ above those four values is divisible by $r$, contributing at least $4\deg(H)(1-1/r)\ge2\deg(H)$ to its ramification divisor, whereas the total is $2\deg(H)-2$.

### 5.1. Irreducible pullbacks in degrees at least three

At $A=0$, the root cover has the $n$ distinct points with spectral coordinates equal to its Newton nodes. At the $k$th point, the local degree to the spectral line is $n-k$, and $A$ is a local parameter. If $G$ has local degree $e$ over that node, normalization of the local fiber product gives
\[
 \operatorname{ord}(A)=e/\gcd(e,n-k).
\]
Therefore if $A$ were an $r$th power in the root field of an irreducible rational pullback, every local degree of $G$ over every node would be divisible by $r$.

For $n\ge4$, the four-value ramification bound gives an immediate contradiction. For $n=3$, the three nodes exclude every odd prime. To exclude $r=2$, also use infinity. For ASC, (2.2) gives three unramified points with a simple pole of $A$, forcing every local degree of $G$ over infinity to be even.

For q-Charlier, every point above infinity has $A/Y$ a nonzero finite unit: the leading homogeneous form has nonzero coefficients of both $A^3$ and $Y^3$. Thus the pole orders of $A$ and $Y$ agree at each such point. The sum of the local degrees over infinity is three, so at least one is odd. At that point the normalized pullback order forces every local degree of $G$ above infinity to be even. The three finite nodes and infinity give four values, again impossible.

Thus the parameter root is never a prime power. Capelli's binomial criterion and composition lemma prove every substitution $A\mapsto A^b$ irreducible.

### 5.2. Every exceptional cubic factor remains irreducible

For ASC at $P(q)=0$, $T_q$ in (3.4) has three distinct simple zeros and three distinct simple poles. Hence $T_q(H)$ is never a prime power, and every linear factor remains irreducible under every parameter power.

Consider a residual quadratic that remains irreducible over $\mathbb C(X)$ in (3.9). The norm of its parameter root is the rational function
\[
 N_q(H)=\frac{(R_q(H)-1)(R_q(H)-q)(R_q(H)-q^2)}{q^3T_q(H)}.
\tag{5.1}
\]
As a function of the original normalization parameter, $N_q$ has at least four distinct simple zeros. Above spectral value $q$, the point with $A=0$ has local degree two, so dividing by the simple zero of $T_q$ leaves one simple zero. The other point in that fiber is unramified and gives a second simple zero. Above $q^2$, the two points with nonzero $A$ give two more simple zeros. They are distinct and unramified because the discriminant of the residual quadratic at that fiber is
\[
 q^2(q-1)^2(q+1)(q^2+q+1)(q^3-2q^2+2q+1),
\]
and $P(q)$ is coprime to the last cubic. None of these factors vanish at an admissible root of $P$.

If the quadratic parameter root were an $r$th power, its norm would be an $r$th power in $\mathbb C(X)$, contradicting the four-simple-value argument applied to (5.1). Thus the quadratic stays irreducible after every power. If it splits, each of its linear roots is another rational map into the same normalized cubic and hence has the form $T_q(H_1)$; the same six-simple-value argument handles it separately.

For q-Charlier, the linear-root function is $-q^3T_q/R_q$. It has the same three simple zeros as $T_q$. It also has at least one simple pole over $R_q=0$. Indeed, a degree-three genus-zero cover already has ramification contributions two at spectral value 1 and one at spectral value $q$, so it cannot have another totally ramified fiber at 0. Its fiber over 0 therefore contains an unramified point. The three simple zeros and that simple pole suffice. The residual quadratic norm is multiplied by $q^6/R_q^2$; the four simple zeros just identified lie over $q,q^2$, so they remain simple. This proves the parameter-power statement for every exceptional cubic factor.

## 6. Quadratics, including the one q-Charlier degeneration

We first prove a useful general statement. Let $r\ne s$, $c\ne0$, and $b^2\ne4c$, and put
\[
 f(T,Y)=T^2-b(Y-r)T+c(Y-r)(Y-s).
\tag{6.1}
\]
For every rational nonconstant $G$ and every $m\ge1$, replacing $T$ by $T^m$ leaves the number of irreducible factors unchanged.

If $f(T,G)$ splits, each root is the parameter function $T$ on the original smooth conic, composed with a rational parametrization. On that conic, $T$ has simple zeros at its two points with $T=0$ and simple poles at its two points at infinity; the poles are distinct precisely because $b^2\ne4c$. The four-simple-value argument shows that each binomial $T^m-R(X)$ is irreducible.

Suppose instead that $f(T,G)$ is irreducible, with quadratic root field $L/\mathbb C(X)$ and root $\theta$. If $\theta$ were an $r_0$th power for an odd prime $r_0$, its norm $c(G-r)(G-s)$ would be an $r_0$th power. The zeros at $r,s$ and the double pole at infinity would force all local degrees of $G$ above those three values to be divisible by $r_0$. Their ramification contribution is at least $3D(1-1/r_0)\ge2D$, impossible.

If $\theta=\beta^2$, put $W=N_{L/\mathbb C(X)}(\beta)$ and $H=\operatorname{Tr}_{L/\mathbb C(X)}(\beta)$. Then
\[
 W^2=c(G-r)(G-s),\qquad H^2=b(G-r)+2W.
\]
Choose $\sqrt c\in\mathbb C$ and set $t=W/[\sqrt c(G-r)]$. The first equation gives
\[
 t^2=\frac{G-s}{G-r},\qquad G-r=\frac{r-s}{t^2-1},
\]
so the second becomes
\[
 H^2=(r-s)\frac{b+2\sqrt c\,t}{t^2-1}.
\tag{6.2}
\]
The right side has four distinct simple zeros or poles, at $1,-1,-b/(2\sqrt c),\infty$. They are distinct because $b^2\ne4c$. Equation (6.2) would give a nonconstant rational map from $\mathbb P^1$ to the resulting genus-one double cover, impossible by Riemann–Hurwitz. Thus $\theta$ is not a square either. Capelli now proves the assertion for every $m$.

The ASC quadratic divided by $q$ is (6.1) with
\[
 r=1,\ s=q,\ b=(q+1)/q,\ c=1/q,
 \qquad b^2-4c=(q-1)^2/q^2\ne0.
\]
The q-Charlier quadratic has
\[
 r=1,\ s=q^{-1},\ b=q(q+1),\ c=q^4,
 \quad b^2-4c=-q^2(q-1)(3q+1).
\]
This proves every degree-two claim except $q=-1/3$, which is exactly the degeneration (1.6).

### 6.1. Explicit classical quadratic rule for the degeneration

Set $Z=(1-G)/4$. Multiplying the parameter by a nonzero complex constant has no effect on the following classification, so it suffices to factor
\[
 C_2(Z;T^b)=T^{2b}-2ZT^b+Z(Z-1).
\]

If $Z$ is a square, write $Z=H^2$. The two base roots are $R_\pm=H(H\pm1)$. Each binomial $T^b-R_\pm$ is irreducible except when $b$ is even and $R_\pm$ is a square in $\mathbb C(X)$; in that case it splits into exactly two irreducible factors $T^{b/2}\mp\sqrt{R_\pm}$. There can be no further splitting: a rational function $H(H\pm1)$ can never be an odd prime power or a fourth power after a nonconstant rational substitution. For odd primes, its two simple zero values and double pole value give the three-value Riemann–Hurwitz contradiction. A fourth power would require local degrees divisible by four over the two zeros and by two over infinity, giving ramification contribution at least $D(3/4+3/4+1/2)=2D$.

If $Z$ is not a square, the base quadratic is irreducible. It remains irreducible for every odd $b$. For even $b$, it is reducible exactly when
\[
 Z=\frac{4H^4}{4H^2-1}
 \quad\text{for some }H\in\mathbb C(X).
\tag{6.3}
\]
When (6.3) holds, put $K=2H^2-Z$. The complete factorization is
\[
 C_2(Z;T^b)
 =\bigl(T^b-2HT^{b/2}+K\bigr)
  \bigl(T^b+2HT^{b/2}+K\bigr),
\tag{6.4}
\]
and both factors are irreducible.

For completeness, the condition follows by writing a square root of $Z+\sqrt Z$ in the quadratic field as $H+v\sqrt Z$. Comparing coefficients gives $2Hv=1$ and $H^2+Zv^2=Z$, equivalent to (6.3). Odd-prime obstructions are excluded by the norm $Z(Z-1)$ and the three values $0,1,\infty$. After extracting the square, the norm of $H+\sqrt Z/(2H)$ is
\[
 K=\frac{2H^2(2H^2-1)}{4H^2-1}.
\]
It has four distinct simple zeros or poles, at $H=\pm1/\sqrt2,\pm1/2$. Its pullback is therefore never a prime power. Capelli's criterion proves that the two factors in (6.4) are irreducible for every even $b$.

The physical parameter in (1.6) is $T=(9/4)A^b$. Absorb the nonzero constant by replacing $A$ with a complex constant multiple of $A$ before applying the displayed factorizations; this is a field automorphism and gives the exact factors in the original coordinate.

## 7. Denominator clearing, factor degrees, and degree one

In both (1.1) and (1.2), the leading coefficient in $A$ is a nonzero constant, and the constant coefficient is a nonzero multiple of the product of the $n$ distinct Newton factors. After $Y=U/V$ and multiplication by $V^n$, these two coefficients are coprime. Thus the polynomial is primitive over $\mathbb C[X]$, and Gauss's lemma transfers the field factorizations to the bivariate polynomial ring.

There is no nonconstant factor depending only on $A$: at every fixed $A_0$, the original polynomial in $Y$ has degree $n$ and nonzero constant leading coefficient, so its value at nonconstant $G$ cannot vanish identically. Localization to $\mathbb C(A)[X]$ therefore preserves the exact number of factors. The usual comparison of degrees of $U,V$ proves degree $nD$.

Every rational linear parameter root on the exceptional cubic normalization has degree three, equal to the spectral map degree; hence its factor in $X$ has degree $D$. Quadratic residuals have degree $2D$. In the nondegenerate degree-two cases, the parameter roots have degree two on their conic, giving factors of degree $D$. The additional factors at $q=-1/3$ have the degrees obtained directly from the explicit binomials and factors in §6.1.

Finally $U_{1,q}(Y,A)=Y-1-A$ and $\mathcal C_{1,q}(Y,A)=A-q(Y-1)$. Their factorization is that of a binomial $A^b-R(X)$, where $R$ differs from $G-1$ by a nonzero complex constant. If $e$ is the divisor-order gcd of $R$ and $d=\gcd(b,e)$, write $R=H^d$; the exact factors are
\[
 \prod_{\zeta^d=1}(A^{b/d}-\zeta H).
\]
The divisor-order criterion and Capelli prove each irreducible. This completes every degree and every boundary case stated in §1.

## References and attribution

Roelof Koekoek and René F. Swarttouw, *The Askey-scheme of hypergeometric orthogonal polynomials and its q-analogue* (1998), author-hosted PDF, §§3.23–3.25: https://tudelft.roelofkoekoek.nl/documents/as98.pdf . This is used for the named-family normalizations and the ASC I/II relation.

The positive-genus rational-base-change input is the Guralnick–Müller theorem proved and attributed in the Newton chapter. The cubic singularity classification, the quartic coprimality certificate, the rational substitution criteria, and the quadratic power-stability argument are supplied explicitly above. No historical-priority assertion is made.


\clearpage

# Complete rational substitutions for q-Meixner and both q-Krawtchouk families

## 1. Complete classification and the exact fixed-shape locus

Fix $q\in\mathbb C^\times$ not a root of unity. At a given index $n\ge1$, fix $B\in\mathbb C$ with $(Bq;q)_n\ne0$. Define
\[
 \mathcal M_{n,q,B}(Y,A)=A^nM_n(Y;B,A;q)
 =\sum_{k=0}^n\frac{{n\brack k}_q q^{k(k+1)/2}}{(Bq;q)_k}(Y;q)_k A^{n-k}.
\tag{1.1}
\]
Let $G=U/V\in\mathbb C(X)$ be nonconstant, with $U,V$ coprime, and let $m\ge1$. The polynomial
\[
 V^n\mathcal M_{n,q,B}(G(X),A^m)\in\mathbb C(A)[X]
\tag{1.2}
\]
has degree $n\deg G$ and the following complete classification.

* **Every $n\ge4$:** (1.2) is irreducible for every admissible $q,B,G,m$.
* **Degree three:** it is irreducible unless the explicit fixed-shape polynomial $\Sigma(q,B)$ below vanishes and $G$ factors through the explicit degree-three rational map in §3. In those exceptional cases the base cubic has one linear and one quadratic factor, or three linear factors, as determined by the displayed quadratic discriminant. Every one of those irreducible factors remains irreducible under every parameter power $A\mapsto A^m$.
* **Degree two:** put
  \[
  b=\frac{q(q+1)}{1-Bq},\qquad
  c=\frac{q^4}{(1-Bq)(1-Bq^2)},\qquad s=q^{-1}.
  \]
  If $b^2\ne4c$, reducibility is equivalent to
  \[
  (G-1)\bigl((b^2-4c)G-b^2+4cs\bigr)\in\mathbb C(X)^2.
  \tag{1.3}
  \]
  When this holds, there are exactly two irreducible factors, each of degree $\deg G$, for every $m$. If $b^2=4c$, equivalently
  \[
  B=\frac{3q+1}{q^2(1-q)},
  \tag{1.4}
  \]
  the complete classical quadratic rule in §6 applies, including all additional square-power exceptions.
* **Degree one:** the number of irreducible factors is $\gcd(m,e)$, where $e$ is the gcd of the divisor orders of $G-1$ on $\mathbb P^1$.

Here the cubic fixed-shape locus is particularly concise if
\[
 P(q)=9q^4+10q^3+6q^2+3q-1,
\]
\[
 A_5(q)=5q^5+13q^4+27q^3+25q^2+8q+3,
\]
and $P^*(q)=q^4P(q^{-1})$, $A_5^*(q)=q^5A_5(q^{-1})$. Then
\[
 \boxed{\Sigma(q,B)
 =-B^3q^9(q+1)P^*(q)+B^2q^6A_5(q)
 +Bq^3A_5^*(q)-(q+1)P(q).}
\tag{1.5}
\]
At $B=0$, this recovers exactly the four exceptional cubic values in the q-Charlier chapter.

Quantum q-Krawtchouk has $B=q^{-N-1}$, $N\ge n$, with $A=-p^{-1}$. Affine q-Krawtchouk follows from
\[
 K_n^{\rm Aff}(Y;p,N;q)
 =\frac{K_n^{\rm qtm}(q^NY;p^{-1},N;q^{-1})}
 {(p^{-1}q^{-1};q^{-1})_n}.
\tag{1.6}
\]
The denominator is a coefficient-field unit. These identities therefore give the same complete rational-spectral classification for both named Krawtchouk families, at every admissible index and every native parameter power. Multiplication or inversion of the parameter by a nonzero complex constant preserves all prime-power tests; the native power is transported explicitly as $A=-p^{-m}$ or $A=-p^m$.

## 2. Newton coordinates and the degrees at least five

It is convenient to use the projectively equivalent polynomial
\[
 U_{n,q,B}(Y,T)=\sum_{k=0}^n
 \frac{{n\brack k}_q}{(Bq;q)_k}
 \prod_{j=0}^{k-1}(Y-q^j)(-T)^{n-k}q^{\binom{n-k}{2}}.
\tag{2.1}
\]
Coefficient comparison gives
\[
 \mathcal M_{n,q,B}(Y,A)
 =q^{n(n+1)/2}Y^n
 U_{n,q,B}\left(Y^{-1},-\frac{A}{q^nY}\right).
\tag{2.2}
\]
All coefficients in (2.1) are nonzero. Its root cover over $Y$ is irreducible by Eisenstein at $Y=1$; the first two fibers give an $n$-cycle and an $(n-1)$-cycle, so the group is doubly transitive. The uniform Newton theorem proves positive root genus, and hence irreducibility under all rational substitutions, for every $n\ge5$. Parameter powers are proved in the original $A$ coordinate of (1.1): its $n$ distinct parameter-zero points lie at $Y=q^{-j}$ and have a simple zero of $A$. Equivalently, their simple zero orders survive (2.2) because every Newton node is nonzero, so the spectral scaling factor there is a unit. The four-value ramification argument therefore excludes every prime power of $A$ itself and proves every $m$; no $Y$-dependent parameter scaling is being passed through a power substitution.

Thus only the quartic, cubic, and explicit low-degree boundaries require further proof.

## 3. Cubics: the singular locus and a rational parametrization

Put $S=q^2+q+1$ and $d_j=1-Bq^j$. The cubic in (2.1) is
\[
 \begin{aligned}
 U_{3,q,B}(Y,T)
 ={}&-q^3T^3+\frac{qS}{d_1}(Y-1)T^2\\
 &-\frac{S}{d_1d_2}(Y-1)(Y-q)T
 +\frac{(Y-1)(Y-q)(Y-q^2)}{d_1d_2d_3}.
 \end{aligned}
\tag{3.1}
\]
It is an irreducible plane cubic, so its root genus is zero or one.

### 3.1. Every possible genus-zero cover has the following form

Suppose first that the genus is zero. The projection to $Y$ has ramification three at $(Y,T)=(1,0)$ and ramification two at $(q,0)$, contributing three ramification units. Riemann–Hurwitz leaves exactly one more unit. A rational degree-three cover with a totally ramified point can be made a cubic polynomial by moving that point and its value to infinity. Its other two ramification points are distinct and simple. Affine changes therefore put this polynomial in the form
\[
 w=u^3-3u,
\]
with the ramification point over $Y=q$ at $u=1$, $w=-2$.

Consequently the spectral function is
\[
 R(u)=\frac{w+q\ell+2-2q}{w+\ell},
\tag{3.2}
\]
for some constant $\ell\ne2$. The three simple zeros of the parameter $T$ lie at $u=\infty$, $u=1$, and a third point $u=v$ above $Y=q^2$. Its pole divisor equals the pole divisor of $Y$: both leading coefficients of the total-degree-three polynomial, in $Y$ and in $T$, are nonzero, so $T/Y$ is a nonzero finite unit at every point above $Y=\infty$. Therefore
\[
 T(u)=\kappa\frac{(u-1)(u-v)}{w+\ell},
 \qquad
 \ell=-\frac{(q+1)(v^3-3v)+2}{q}.
\tag{3.3}
\]
The values $v=-2,-1,1$ are excluded: they would put the third simple zero in the wrong fiber, at the ramification point of that fiber, or at an already used zero.

The following elementary resultant gives the coefficient comparison without any implicit geometry calculation:
\[
\begin{aligned}
 &\operatorname{Res}_u(u^3-3u-w,\ Z-(u-1)(u-v))\\
 &\quad=Z^3-3(v+2)Z^2\\
 &\qquad+3(v+1)(w+2)Z+(w+2)(v^3-3v-w).
\end{aligned}
\tag{3.4}
\]
Matching the ratios $\gamma_2\gamma_0/\gamma_1^2$ and $\gamma_3\gamma_0^2/\gamma_1^3$ in the two Newton expansions gives exactly
\[
 E(q,v)=S^2(v+1)(v-1)^2+9q^2(v+1)^2-3qS(v+2)=0,
\tag{3.5}
\]
\[
 L(q,B,v)=3q^2(v+2)(1-Bq)
 -(q+1)S(v+1)(v-1)^2(1-Bq^2)=0.
\tag{3.6}
\]
For clarity, the scale-invariant ratios on the rational model are
\[
 J_2=\frac{(q+1)(v+1)(v-1)^2}{3q(v+2)},\qquad
 J_3=\frac{(q+1)(v-1)^4}{27q^2(v+2)},
\]
while (3.1) gives
\[
 I_2=\frac{qd_1}{Sd_2},\qquad
 I_3=\frac{q^3d_1^2}{S^3d_2d_3}.
\]
Equating $I_2,J_2$ gives (3.6), and substituting it into $I_3=J_3$ gives (3.5).

The exact elimination identity is
\[
 \operatorname{Res}_v(E,L)
 =243q^3(q-1)^3(q+1)^2S\,\Sigma(q,B).
\tag{3.7}
\]
The leading coefficients of $E,L$ in $v$ are nonzero under the standing hypotheses. Thus $\Sigma(q,B)=0$ is equivalent to a common finite root $v$ of (3.5)–(3.6). No spurious excluded value occurs: $E(-2)=-9(q+1)^2(q^2+1)$ and $E(-1)=-3qS$ are nonzero, while $L(1)=9q^2(1-Bq)$ is nonzero. The eliminated denominator $qK-1$, with $K=d_1/d_2$, cannot vanish because $d_1=d_2/q$ would force $q=1$.

Conversely, if $\Sigma(q,B)=0$, choose such a $v$, define $\ell$ by (3.3), and set
\[
 C=(q-1)(\ell-2),\qquad
 \kappa=\frac{SC}{3q^2d_1(v+2)}.
\tag{3.8}
\]
The coefficient ratios match, and (3.8) matches the first coefficient itself. Equations (3.2)–(3.3) therefore give an exact rational parametrization of (3.1). This proves both directions:
\[
 \boxed{g(U_{3,q,B}=0)=0\iff\Sigma(q,B)=0.}
\]
If $\Sigma\ne0$, the genus is one.

### 3.2. The exact exceptional spectral map and factors

At $\Sigma=0$, define
\[
 \mathscr R(u)=\frac{w+\ell}{w+q\ell+2-2q},\qquad
 \mathscr A(u)=-q^3\kappa\frac{(u-1)(u-v)}{w+q\ell+2-2q}.
\tag{3.9}
\]
Both have degree three, and (2.2) gives
\[
 \mathcal M_{3,q,B}(\mathscr R(u),\mathscr A(u))=0.
\]
The substituted cubic is reducible precisely when
\[
 \boxed{G=\mathscr R(H)\quad\text{for some nonconstant }H\in\mathbb C(X).}
\tag{3.10}
\]
A reducible cubic has a rational root, and the normalization (3.9) parametrizes every rational map to the original curve, proving necessity as well as sufficiency.

For an explicit factorization, write the monic original cubic as
\[
 \mathcal M_{3,q,B}(Y,A)=A^3+b_2(Y)A^2+b_1(Y)A+b_0(Y),
\]
where the coefficients are given directly by (1.1). Set $r=\mathscr A(H)$. Then
\[
 \mathcal M_{3,q,B}(G,A)
 =(A-r)\bigl(A^2+(b_2(G)+r)A+b_1(G)+b_2(G)r+r^2\bigr).
\tag{3.11}
\]
The quadratic splits if and only if
\[
 b_2(G)^2-2b_2(G)r-3r^2-4b_1(G)
\tag{3.12}
\]
is a square in $\mathbb C(X)$. When it does, its two roots are supplied by the ordinary quadratic formula. Thus all base factors are explicit. Their degrees in $X$ are $\deg G+2\deg G$, or three copies of $\deg G$.

## 4. No admissible q-Meixner quartic has genus zero

The quartic root cover has prescribed ramification indices $4,3,2$ above $Y=1,q,q^2$. These contribute six units. If its genus were zero, those would be all its ramification.

Move the totally ramified point over $Y=1$ to $u=\infty$. The resulting polynomial degree-four map has a triple ramification point over $Y=q$; after affine changes it is uniquely
\[
 w=u^3(u-4),
\]
whose remaining ramification point is $u=3$, $w=-27$. Hence
\[
 Y=\frac{q(w+27(q+1))}{qw+27(q+1)}.
\tag{4.1}
\]
The parameter has four simple zeros above $1,q,q^2,q^3$, and poles precisely above spectral infinity. Its divisor therefore forces
\[
 T=\kappa\frac{u(u-3)(u-v)}{qw+27(q+1)},
\qquad
 (q^2+q+1)(v^4-4v^3)+27(q+1)^2=0.
\tag{4.2}
\]
The roots of the denominator in (4.2) are distinct because spectral infinity is unramified. The zero at source infinity is simple, so the numerator has exactly degree three. This proves the claimed form without assuming that the plane quartic itself is smooth.

### 4.1. Matching the three coefficient ratios

For $h=u(u-3)(u-v)$ one computes in the quotient by $u^4-4u^3-w$:
\[
\begin{aligned}
 \operatorname{Res}_u(u^4-4u^3-w,Z-h)
 ={}&Z^4+4(v-4)Z^3-2w(v^2+2v+3)Z^2\\
 &+4wv(w+27)Z+w(w+27)(v^4-4v^3-w).
\end{aligned}
\tag{4.3}
\]
Substituting (4.1) and comparing Newton coefficients gives the scale-independent ratios
\[
 J_2=\frac{27(q+1)(v^2+2v+3)}{8q(v-4)^2},
\]
\[
 J_3=\frac{729v(q+1)}{16q^2(v-4)^3},\qquad
 J_4=\frac{19683(q+1)^2}{256q^3(q^2+q+1)(v-4)^4}.
\tag{4.4}
\]
The quartic (2.1), with $S=q^2+q+1$, $S_4=(q+1)(q^2+1)$, gives
\[
 I_2=\frac{qS d_1}{(q+1)^2(q^2+1)d_2},\quad
 I_3=\frac{q^3d_1^2}{S_4^2d_2d_3},\quad
 I_4=\frac{q^6d_1^3}{S_4^4d_2d_3d_4}.
\tag{4.5}
\]
These formulas follow simply from $I_j=\gamma_j\gamma_0^{j-1}/\gamma_1^j$.

Put $K=d_1/d_2$. Matching $I_2=J_2$ fixes $K$. The admissible finite value of $B$ is then
\[
 B=\frac{K-1}{q(Kq-1)}.
\]
In particular
\[
 \frac{d_3}{d_2}=q+1-Kq,\qquad
 \frac{d_4}{d_2}=S-Kq(q+1).
\]
Set $z=q+q^{-1}$ and $W=v^2+2v+3$, and abbreviate
\[
 N=27z(z+2)W,\qquad D=8(z+1)(v-4)^2.
\]
After clearing only nonzero admissibility denominators, (4.2) and the two remaining equalities $I_3=J_3$, $I_4=J_4$ require
\[
 V(z,v)=(z+1)(v^4-4v^3)+27(z+2)=0,
\]
\[
 E_3(z,v)=2(z+2)(v-4)W^2-v(z+1)(D-N)=0,
\]
\[
 E_4(z,v)=32(z+2)(v-4)^2W^3
 -z(D-N)((z+1)D-(z+2)N)=0.
\tag{4.6}
\]
Here $z=-2,-1,0$ would respectively force $q$ to be a root of unity of order two, three, or four, so these values are excluded. Also $v=4$ is excluded by $V=0$.

### 4.2. An exact small-prime resultant certificate

Define $P_{13},P_{25}\in\mathbb Z[z]$ by the exact identities
\[
 \operatorname{Res}_v(V,E_3)=19683(z+2)^2P_{13}(z),
\]
\[
 \operatorname{Res}_v(V,E_4)=531441(z+2)^3P_{25}(z).
\tag{4.7}
\]
Their degrees are 13 and 25, and their leading coefficients are respectively $17537553$ and $307565765227809$, both nonzero modulo five. The descending coefficient lists of their reductions modulo five are
\[
 \overline P_{13}=[3,4,1,3,1,3,4,1,0,3,0,4,3,3],
\]
\[
 \overline P_{25}=[4,3,0,2,1,0,1,0,2,3,2,3,1,3,0,3,1,4,0,3,1,0,2,2,3,3].
\]
The following coefficient lists, again descending, define a Bézout certificate over $\mathbb F_5$:
\[
 A=[2,-2,0,0,-2,0,2,-2,1,-1,-2,0,-1,-2,-2,-1,2,0,0,-1,0,-1,-2],
\]
\[
 B_0=[1,0,-1,-2,0,-1,-1,0,2,-1,-1].
\]
Direct convolution gives
\[
 A\overline P_{13}+B_0\overline P_{25}=1\quad\text{in }\mathbb F_5[z].
\tag{4.8}
\]
Consequently $P_{13},P_{25}$ have no common factor over $\mathbb Q$, hence no common complex root. Since $z\ne-2$, equations (4.7) exclude a common zero of all three polynomials in (4.6). This contradiction proves that the quartic root genus is positive for every admissible fixed $q,B$.

The finite certificate is independently reproducible from (4.6): compute two Sylvester determinants, divide by the displayed factors, and perform the small-integer convolution (4.8). A second independent audit evaluated the Sylvester determinants with fraction-free integer arithmetic at enough exact points to certify their degree bounds and identities. The theorem itself is uniform in all $q,B$.

Double transitivity and the Guralnick–Müller genus comparison now prove every rational spectral substitution irreducible for $n=4$. Four distinct parameter-zero fibers exclude every prime power of the parameter root, proving all $m$ as well.

## 5. Parameter powers in every cubic case

If the cubic after rational substitution is irreducible, its three distinct parameter-zero fibers exclude every odd-prime power of the parameter root by Riemann–Hurwitz. A square would also force even local degree above infinity: the pole orders of the parameter and spectral functions agree there, and their sum is three, so at least one is odd. The three finite fibers and infinity give the impossible four-value ramification bound. Capelli's criterion proves all parameter powers.

Now suppose the cubic splits as in (3.11). Every rational linear root is $\mathscr A(H)$ for some rational $H$. The function $\mathscr A$ has three distinct simple zeros, and at least one simple pole. Indeed, its pole fiber cannot be totally ramified: the unique totally ramified spectral value is the first finite Newton node. A degree-three fiber that is not totally ramified contains an unramified point. The four-simple-value Riemann–Hurwitz argument therefore shows that every linear factor stays irreducible after every parameter power.

### 5.1. The residual quadratic except for one branch configuration

If the quadratic in (3.11) is irreducible, let its root norm be $N_0(u)$ and its trace be $S_0(u)$ on the original rational normalization. Put $r(u)=(u-1)(u-v)$, $k_0=-q^3\kappa$, and $D_0(u)=u^3-3u+q\ell+2-2q$. Equation (3.4) gives the explicit formulas
\[
 S_0(u)=\frac{k_0(3(v+2)-r(u))}{D_0(u)},\qquad
 N_0(u)=\frac{k_0^2(u-1)(u+2)(u^2+uv+v^2-3)}{D_0(u)^2}.
\]
Their discriminant is
\[
 S_0(u)^2-4N_0(u)
 =\frac{-3k_0^2(u-2)(u+2)(u+v+1)^2}{D_0(u)^2}.
\tag{5.0}
\]
These identities also directly verify the zero counts used below.

Above the second Newton value, there is one simple norm zero at the ramified parameter-zero point $u=1$, and another at the unramified point $u=-2$. Above the third Newton value, the two nonzero parameter points give two more simple norm zeros unless the remaining branch value equals that third node. In the model $w=u^3-3u$, this exceptional configuration is exactly $v=2$: the third parameter-zero point is then the unramified point in the fiber of the other critical point $u=-1$.

For $v\ne2$, the four simple zeros show that $N_0(H)$ is never a prime power. The norm of a prime power is a prime power, so the quadratic root is never a prime power in its root field. Capelli proves every parameter power irreducible.

### 5.2. The exceptional configuration v=2 is also completely stable

At $v=2$, the norm $N_0$ has simple zeros at $u=1,-2$ and double zeros at $u=-1,\infty$. These are four distinct points. Thus an odd-prime power after rational substitution would force local degrees divisible by that prime above four values, which is impossible.

It remains to exclude a square of the quadratic root. Suppose $\theta=\beta^2$ in the quadratic root field over $\mathbb C(X)$. Taking norm and trace gives rational functions $W_0,J$ with
\[
 W_0^2=N_0(H),\qquad J^2=S_0(H)+2W_0.
\tag{5.1}
\]
The first double cover, $w_0^2=N_0(u)$, is a rational conic: its only odd divisor orders are at $u=1,-2$. Writing $z_0^2=(u-1)(u+2)$, the function on the right of the second equation in (5.1) is explicitly
\[
 k_0\frac{10+3u-u^2+2(u+1)z_0}{u^3-3u-4q-2}.
\]
It has a simple zero over $u=-2$ and a simple zero at one of the two points over $u=2$.

To verify these orders directly, at $u=-2$ the two residual parameter roots vanish, so their trace has positive integral order while their norm has order one. On the conic, $w_0$ has order one and the trace has order at least two. At $u=2$ the two residual roots coalesce at a nonzero value; their discriminant has a simple zero. In this configuration
\[
 \ell=-2-4/q,\qquad
 \mathscr A(u)=\text{nonzero constant}\cdot
 \frac{(u-1)(u-2)}{u^3-3u-4q-2}.
\]
Its derivative at the critical point $u=-1$ is nonzero, since the numerator derivative there is $-5$ and the denominator is $-4q$. Hence the discriminant zero just used is indeed simple.

There are also three distinct points on the original normalization where the parameter has a simple pole: the denominator $u^3-3u-4q-2$ has no multiple root for admissible $q$. The norm has a double pole at each. On the conic there are two points above each such pole, and at least one has a simple pole of $S_0+2w_0$: the two possible leading coefficients are $s+2w$ and $s-2w$, which cannot both vanish because $w\ne0$. Thus $S_0+2w_0$ has at least five distinct odd divisor points. Its square-root cover has positive genus by Riemann–Hurwitz.

Equations (5.1) would give a nonconstant rational map from $\mathbb P^1$ to that positive-genus curve, impossible. This excludes the square obstruction and completes every power in the $v=2$ case.

There is also an explicit exact genus-four certificate. Parametrize the conic by
\[
 u=\frac{s^2+2}{s^2-1},\qquad z_0=\frac{3s}{s^2-1}.
\]
Then the function whose square root would be required becomes
\[
 \frac{3k_0s(s+2)(s^2-1)(2s-1)^2}{D(s)},\qquad
 D(s)=(4-s^2)(2s^2+1)^2-4q(s^2-1)^3.
\]
Its denominator has
\[
 \operatorname{disc}_sD=101559956668416\,q^2(q+1)^4,
\]
and
\[
 D(0)=4(q+1),\quad D(-2)=-108q,\quad D(1)=D(-1)=27.
\]
Thus, after removing the displayed square factor, there are exactly ten odd divisor points: four simple zeros and six simple denominator roots. The order at infinity is even. The square-root cover has genus $(10-2)/2=4$. This independently certifies the obstruction for every $q\ne0,-1$.

If the original residual quadratic splits, handle each linear root by the already proved linear-root argument. Therefore parameter powers never change the factorization count of any exceptional cubic.

## 6. Quadratic and linear boundaries, without omissions

Dividing (1.1) at $n=2$ gives
\[
 A^2-b(Y-1)A+c(Y-1)(Y-s),\qquad s=q^{-1},
\]
with the constants in §1. If $b^2\ne4c$, the general conic power-stability lemma proved in the q-ASC chapter applies: for every rational $G$, its factorization under all parameter powers is exactly its base quadratic factorization. The discriminant is (1.3). When it is a square, the two exact root functions are
\[
 R_\pm=\frac{b(G-1)\pm\sqrt{(G-1)((b^2-4c)G-b^2+4cs)}}2,
\]
and the primitive numerators of $A^m-R_\pm$ are the two irreducible factors.

For clarity, the conic lemma excludes odd primes by the norm $c(G-1)(G-s)$ and the three values $1,s,\infty$. A square root would give
\[
 W^2=c(G-1)(G-s),\qquad J^2=b(G-1)+2W.
\]
Parametrizing the first conic reduces the second equation to a double cover with four distinct simple branch points, since $b^2\ne4c$. That cover has genus one, excluding a rational solution. If the base quadratic splits, each parameter-root function has two simple zeros and two simple poles on its conic, so the four-value argument excludes every prime power of each root.

If $b^2=4c$, set
\[
 Z=\frac{G-1}{s-1},\qquad a_0=\frac{b(s-1)}2\ne0.
\]
Then the quadratic equals
\[
 a_0^2C_2(Z;A/a_0),\qquad C_2(Z;T)=T^2-2ZT+Z(Z-1).
\]
For a power substitution, choose $\xi\in\mathbb C^\times$ with $\xi^m=a_0$ and set $T=A/\xi$, so that $A^m/a_0=T^m$. The complete rule in this coordinate is as follows.

* If $Z=H^2$ is a square, factor into $T^m-H(H+1)$ and $T^m-H(H-1)$. Each is irreducible unless $m$ is even and its right-hand side is a square; then it has exactly two irreducible factors after taking that square root. There are no further factors.
* If $Z$ is not a square, the composition is irreducible except when $m$ is even and $Z=4H^4/(4H^2-1)$ for a rational $H$. In that case, putting $K=2H^2-Z$, its two irreducible factors are
  \[
  T^m-2HT^{m/2}+K,\qquad T^m+2HT^{m/2}+K.
  \]

The proof, including the exclusion of odd-prime and fourth-power obstructions, is given explicitly in §6.1 of the q-ASC chapter and in the classical Charlier chapter. This is a complete criterion in the displayed rational functions, not a numerical irreducibility test.

At $n=1$, the parameter root is a nonzero constant times $G-1$. If its divisor-order gcd is $e$ and $d=\gcd(m,e)$, write that root as $H^d$; the exact factors are $A^{m/d}-\zeta H$, $\zeta^d=1$, after primitive denominator clearing. Capelli's binomial criterion proves each irreducible.

## 7. Primitivity, named-family transfer, and attribution

The leading parameter coefficient in (1.1) is one, and the constant coefficient is a nonzero constant times the product of the distinct Newton factors $Y-q^{-j}$. After multiplying by $V^n$, these two coefficients are coprime. Thus Gauss's lemma transfers every field factorization to the bivariate polynomial ring. At each constant parameter value, the polynomial in $Y$ has degree $n$ with nonzero constant leading coefficient; hence no parameter-only factor appears. Localization to $\mathbb C(A)[X]$ preserves every factor count. The degree is $n\max(\deg U,\deg V)$.

The q-Meixner/quantum and quantum/affine identities in §1 are Koekoek–Swarttouw, §§3.13–3.16, https://tudelft.roelofkoekoek.nl/documents/as98.pdf . Every natural cutoff $N\ge n$ makes $(q^{-N};q)_n\ne0$. The substitutions are explicitly constant scalings or inversions of the parameter and constant scalings of the spectral variable, so they preserve rationality, degree, and the prime-power obstructions exactly.

The genus-comparison theorem is the established Guralnick–Müller input proved in the Newton chapters. The quartic normal-form obstruction, its finite certificate, the exact cubic fixed-shape locus, and all residual power arguments are proved above. No historical-priority claim is made.


\clearpage

# Two further complete named-family transfers: big q-Laguerre and q-Laguerre

Throughout, $q\in\mathbb C^\times$ is fixed and not a root of unity. The spectral map $G=U/V\in\mathbb C(X)$ is any nonconstant rational function, written in coprime form, and $m\ge1$. All statements concern irreducibility in $X$ over the displayed rational function field of the remaining parameter.

## 1. Big q-Laguerre with every fixed second shape

Use the standard finite normalization
\[
 P_n(Y;a,b;q)
 ={}_3\phi_2\!\left(\begin{matrix}q^{-n},0,Y\\ aq,bq\end{matrix};q;q\right).
\tag{1.1}
\]
Fix $b\in\mathbb C$ with $(bq;q)_n\ne0$, and leave $a$ transcendental. The shape $b=0$ is allowed and is treated fully below.

### 1.1. Exact transfer for b nonzero

For $b\ne0$, the identity is
\[
 \boxed{
 P_n(Y;a,b;q)
 =\frac{M_n(Y/(bq);\ b^{-1},-a;\ q^{-1})}
 {(a^{-1}q^{-1};q^{-1})_n}.}
\tag{1.2}
\]
Here $M_n$ is the standard q-Meixner polynomial. The denominator depends only on the coefficient-field parameter and is a unit in $\mathbb C(a)$.

One proof of (1.2) uses only the primary named-family identities. At $b=q^{-N-1}$, $N\ge n$, big q-Laguerre equals affine q-Krawtchouk. Apply the affine/quantum transformation at inverse $q$, and then the quantum/q-Meixner identity. They give precisely (1.2). For fixed admissible $q$, the infinitely many values $b=q^{-N-1}$ are distinct. Both sides of (1.2) are rational functions of $b$ with coefficients in $\mathbb C(a,Y)$. Their difference therefore vanishes identically. This proves the formula for every nonzero $b$ where the denominators are defined; it uses no analytic limit or restriction on $|q|$.

The equivalent finite Newton identity is
\[
 (aq;q)_nP_n(Y;a,b;q)
 =\sum_{k=0}^n\frac{{n\brack k}_q(-a)^{n-k}q^{(n-k)(n-k+1)/2}}{(bq;q)_k}
 \prod_{j=1}^k(Y-bq^j).
\tag{1.2a}
\]
This also shows directly why $b\ne0$ has distinct Newton nodes and why the zero-shape boundary must be treated separately.

The fixed-shape admissibility conditions agree exactly:
\[
 (b^{-1}q^{-1};q^{-1})_n
 =(-1)^n b^{-n}q^{-n(n+1)/2}(bq;q)_n.
\tag{1.3}
\]
Thus the q-Meixner theorem applies with
\[
 q'=q^{-1},\qquad B'=b^{-1},\qquad
 G'=G/(bq).
\tag{1.4}
\]
All rational degrees are preserved by the nonzero spectral scaling.

For the native parameter power $a\mapsto a^m$, the q-Meixner parameter in (1.2) is $-a^m$. Choose $\xi\in\mathbb C^\times$ with $\xi^m=-1$; then $-a^m=(\xi a)^m$. The field automorphism $a\mapsto\xi a$ transports every factorization exactly. Hence the complete all-rational, all-power q-Meixner theorem applies to the native big q-Laguerre parameter, without a hidden change of exponent.

In particular:

* Every $n\ge4$ gives an irreducible polynomial after every $G$ and every $a^m$.
* At $n=3$, all exceptions are exactly the q-Meixner criterion $\Sigma(q^{-1},b^{-1})=0$ together with the explicitly parametrized factor-through condition for $G/(bq)$. The quadratic residual test gives all factors, and every base irreducible factor remains irreducible after every power.
* At $n=2$, apply the exact q-Meixner discriminant criterion with (1.4). Its possible classical quadratic degeneration occurs exactly when
  \[
  q^2(q+3)b=q-1.
  \tag{1.5}
  \]
  This equation, rather than a divided form, also covers $q=-3$ correctly: there is then no finite exceptional $b$.
* At $n=1$, the divisor-gcd criterion uses $G-bq$, since the q-Meixner distinguished value $G'=1$ is equivalent to $G=bq$.

This is a complete classification at every degree and every admissible nonzero fixed shape. The formulas in the q-Meixner chapter supply all exceptional factors explicitly after the substitutions (1.4).

### 1.2. The entire b=0 family factors explicitly

At $b=0$, the terminating q-Vandermonde identity gives
\[
 \boxed{P_n(Y;a,0;q)
 =\frac{\prod_{j=1}^n(Y-aq^j)}{(aq;q)_n}.}
\tag{1.6}
\]
This is Koekoek–Swarttouw (0.5.9) with the upper parameter $Y$ and lower parameter $aq$. The identity is also obtained directly by induction in the finite sum.

After $Y=G=U/V$ and $a\mapsto a^m$, the polynomial in $X$, up to a coefficient-field unit, is
\[
 \prod_{j=1}^n\bigl(U(X)-q^j a^m V(X)\bigr).
\tag{1.7}
\]
Let $e$ be the positive gcd of all nonzero orders in the divisor of $G$ on $\mathbb P^1$, and set $d=\gcd(m,e)$. Write $G=H^d$. Each factor of (1.7), viewed first over $\mathbb C(X)$, has the complete factorization
\[
 a^m-q^{-j}G
 =\prod_{\zeta^d=1}
 \left(a^{m/d}-\zeta q^{-j/d}H\right),
\tag{1.8}
\]
where any fixed $d$th root of $q^{-j}$ may be used; changing its choice only permutes the factors. Each binomial is irreducible by the divisor-order and binomial criteria. Primitive denominator clearing gives all irreducible factors over $\mathbb C(a)$.

There is no repeated factor between two distinct indices $j,k$: a common parameter root would force $q^{j-k}=1$, impossible because $q$ is not a root of unity. Within each index the binomials are also distinct in characteristic zero. Thus the exact number of distinct irreducible factors is
\[
 \boxed{n\gcd(m,e),}
\]
all with multiplicity one and degree $\deg G/\gcd(m,e)$ in $X$. Their degrees sum to $n\deg G$.

For $b\ne0$ as well, multiplying by $V^n$ after substitution gives total degree $n\deg G$; the scalar factors in (1.2) affect neither spectral degree nor factor multiplicity. Together with (1.6)–(1.8), every admissible fixed value of $b$, including zero, has now been classified.

## 2. q-Laguerre in its multiplicative shape coordinate

Write $t=q^{-\alpha}$ as an independent algebraic parameter. This explicitly identifies the coefficient field as $\mathbb C(t)$; the power operation below is $t\mapsto t^m$, not an additive power of the symbol $\alpha$.

The standard identity is
\[
 \boxed{(q;q)_n L_n^{(\alpha)}(Y;q)=C_n(-Y;-q^{-\alpha};q).}
\tag{2.1}
\]
It follows immediately by comparing the second ${}_2\phi_1$ expression in Koekoek–Swarttouw (3.21.1) with the q-Charlier definition (3.23.1), and is also stated in the remarks following (3.21.15).

Define the polynomial normalization
\[
 \mathcal L_{n,q}(Y,t)
 =(q;q)_n(-t)^nL_n^{(\alpha)}(Y;q)
 =\mathcal C_{n,q}(-Y,-t),
\tag{2.2}
\]
where $\mathcal C_{n,q}$ is the polynomial q-Charlier normalization. Under $Y=G$ and $t\mapsto t^m$, (2.2) is exactly the q-Charlier family with spectral map $-G$ and parameter $-t^m$. As above, the nonzero constant sign is absorbed by an $m$th root of $-1$ in $\mathbb C$. The complete q-Charlier theorem therefore transfers to every rational $G$, every $n\ge1$, and every $m\ge1$.

The resulting rules are:

* **Every $n\ge4$:** irreducible for every admissible $q$, every rational $G$, and every $t^m$.
* **Degree three:** irreducible unless $P(q)=9q^4+10q^3+6q^2+3q-1=0$ and $G=-1/R_q(H)$ for the explicit rational map $R_q$ in the q-ASC/q-Charlier chapter. All exceptional factors and their quadratic square test are transported by (2.2); parameter powers introduce no further factors.
* **Degree two, $q\ne-1/3$:** reducible precisely when
  \[
  -q^2(q-1)(G+1)((3q+1)G+1-q)
  \]
  is a square in $\mathbb C(X)$. If so there are exactly two irreducible factors, each of degree $\deg G$, for every $m$.
* **Degree two, $q=-1/3$:** apply the complete classical quadratic rule with spectral map $Z=(1+G)/4$; the parameter is a nonzero constant multiple of $t^m$.
* **Degree one:** the number of irreducible factors is $\gcd(m,e)$, where $e$ is the divisor-order gcd of $G+1$.

The normalized degree is always $n\deg G$. Every constant in the normalization is nonzero for the standing $q$, and every parameter-dependent scalar is a unit of $\mathbb C(t)$, so factor counts, degrees, and multiplicities transfer exactly.

## Primary sources and verification

Koekoek–Swarttouw, *The Askey-scheme of hypergeometric orthogonal polynomials and its q-analogue* (1998), equation (0.5.9), §§3.11, 3.13–3.16, 3.21, and 3.23, https://tudelft.roelofkoekoek.nl/documents/as98.pdf . The family normalizations and finite transformation identities are primary literature inputs. The irreducibility classifications are the proved q-Meixner and q-Charlier results, with every change of coordinate and exceptional boundary specified above. Historical priority is not asserted.


\clearpage

# Complete irreducible factors for periodic Stern indices of binary period at most four

## Scope and comparison with the current Atlas

Use the ordinary Stern polynomials
\[
S_0=0,\quad S_1=1,\quad S_{2n}=XS_n,\quad S_{2n+1}=S_n+S_{n+1}.
\]
These are the Klavžar–Milutinović–Petr polynomials, not the distinct
Dilcher–Stolarsky zero-one recurrence.

The current Atlas, retrieved on 11 December 2026, already gives a complete
factorization at octal indices with a power-of-two repetition count,
and at the hexadecimal indices \((16^k-1)/5\). The theorem below covers
**every repeated binary word of length at most four**, every positive
repetition count, and every number of trailing zeroes. It supplies every
irreducible factor and its multiplicity. In particular it removes the
power-of-two restriction in the octal theorem. No statement is made here
about arbitrary Stern indices, and historical priority is not asserted.

The main new ingredient in the argument is an elementary complete
factorization criterion for a quartic over totally real fields. It also
proves two entire arithmetic families obtained by rational pullback of
real cyclotomic polynomials.

## 1. A complete quartic criterion over totally real fields

For a totally real algebraic integer \(t\), write
\[
\operatorname{house}(t)=\max_\sigma |\sigma(t)|.
\]
Let \(K\) be any totally real number field containing \(t\), and set
\[
H_t(Y)=(Y^2+1)^2-tY^3.
\]

**Theorem 1.** If \(\operatorname{house}(t)\le4\), then \(H_t\)
is irreducible over \(K\), except precisely when
\[
t=0,\qquad t=\sqrt5,\qquad t=-\sqrt5,\qquad t=4,\qquad t=-4.
\]
At zero the complete factorization is \((Y^2+1)^2\). At
\(t=-\sqrt5\), put
\[
b=\frac{3+\sqrt5}{2},\qquad d=\frac{3-\sqrt5}{2}=b^{-1}.
\]
Then
\[
H_{-\sqrt5}(Y)=(Y^2+bY+b)(Y^2-dY+d).                 \tag{1}
\]
At \(t=\sqrt5\), replace \(Y\) by \(-Y\) in (1). The other two
factorizations are
\[
H_4=(Y-1)(Y^3-3Y^2-Y-1),
\]
\[
H_{-4}=(Y+1)(Y^3+3Y^2-Y+1).
\]
Every displayed positive-degree factor is irreducible over every totally
real extension of its coefficient field.

**Proof.** First suppose a root \(\alpha\) belongs to \(K\). It is an
algebraic unit, since \(H_t\) is monic with constant coefficient one.
For every real embedding, put \(u=|\sigma(\alpha)|>0\). The root
equation gives
\[
|\sigma(t)|=u+2u^{-1}+u^{-3}.
\]
If \(u<1\), AM–GM applied to the four terms
\(u,u^{-1},u^{-1},u^{-3}\) makes the right side at least \(4/u>4\).
Thus every conjugate of \(\alpha\) has absolute value at least one.
Its unit norm forces every absolute value to equal one. Since \(\alpha\)
is real, \(\alpha=1\) or \(-1\), giving exactly \(t=4\) or \(-4\).
The displayed cubic cofactors have neither of these roots. If one of
these cubics factored over a totally real field, it would have a root
there, and the argument just given would force that root to be \(1\) or
\(-1\). Hence the cubic cofactors are irreducible in every such field.

Outside \(t=\pm4\), any reducible quartic must therefore factor into
two monic quadratics,
\[
H_t=(Y^2+aY+b)(Y^2+cY+d),\qquad a,b,c,d\in\mathcal O_K.
\]
Integrality follows because all four roots are integral. In every real
embedding, all real roots of \(H_t\) have the same sign as \(t\),
since \(t=(y^2+1)^2/y^3\). A quadratic factor consequently has either
a complex conjugate pair or two real roots of the same sign. Its
constant coefficient is positive in either case. Thus \(b,d\) are
totally positive. Comparing coefficients gives
\[
a+c=-t,\quad ac+b+d=2,\quad ad+bc=0,\quad bd=1.       \tag{2}
\]
Thus \(d=b^{-1}\), \(c=-a/b^2\), and
\[
a^2=b(b-1)^2.                                        \tag{3}
\]
If \(b=1\), then \(a=c=0\), hence \(t=0\). Otherwise set
\[
u=\frac a{b-1}\in K.
\]
Equation (3) gives \(u^2=b\). Both \(u\) and \(u^{-1}\) are
algebraic integers, since their squares are the units \(b,b^{-1}\).
Therefore
\[
v=u-u^{-1}\in\mathcal O_K.
\]
Using (2),
\[
-t=a+c=(u-u^{-1})^2(u+u^{-1})=v^2(u+u^{-1}).          \tag{4}
\]
In every real embedding,
\[
|\sigma(t)|=|\sigma(v)|^2\sqrt{\sigma(v)^2+4}.
\]
If \(|\sigma(v)|\ge\sqrt2\), the right side is at least
\(2\sqrt6>4\). Thus every conjugate of \(v\) has absolute value
strictly less than \(\sqrt2\). If \(v\ne0\), the algebraic integer
\(v^2-1\) consequently has every conjugate in \((-1,1)\); its
integer norm forces it to be zero. Hence \(v=0,1\), or \(-1\).
The case \(v=0\) gives \(u^2=1\), contradicting \(b\ne1\).
In the other cases, (4) gives \(t^2=5\).

Conversely, (1) is an exact multiplication, using \(bd=1\),
\(b+d=3\), and \(b-d=\sqrt5\). Its quadratic discriminants are
\(b(b-4)\) and \(d(d-4)\). Both are negative under both embeddings
of \(\mathbb Q(\sqrt5)\), since \(0<b,d<4\). Thus they cannot
be squares in a totally real extension. The same holds after replacing
\(Y\) by \(-Y\). At zero, \(Y^2+1\) is irreducible over every
real field. This proves every assertion. \(\square\)

In particular, **every nonzero totally real algebraic integer of house
at most two gives an irreducible quartic**. This is the only range needed
for the Stern applications. The quartic argument uses only integral
factor coefficients, coefficient comparison, and integer norms.

## 2. A cubic criterion for cyclotomic traces

Put
\[
T(Y)=Y^3+Y^2+2Y+1,
\qquad J_t(Y)=T(Y)-tY^2.
\]

**Theorem 2.** Let \(t\) be a totally real algebraic integer with
\(\operatorname{house}(t)\le2\). Over every totally real number field
containing \(t\), the cubic \(J_t\) is irreducible except precisely at
\(t=-1\), where
\[
J_{-1}(Y)=(Y+1)(Y^2+Y+1).                            \tag{5}
\]
The quadratic in (5) remains irreducible over every totally real field.

**Proof.** Suppose \(\alpha\) is a root in such a field. It is an
algebraic integer. We first bound every real root of every conjugate
cubic. For \(-2\le t\le2\) and \(y\ge0\),
\[
J_t(y)\ge y^3-y^2+2y+1=y(y^2-y+2)+1>0.
\]
For \(y\le-5/2\),
\[
J_t(y)\le y^3+3y^2+2y+1<0.
\]
The last cubic equals \(-7/8\) at \(-5/2\) and has positive
derivative on \(( -\infty,-5/2]\). Thus
\[
-5/2<\sigma(\alpha)<0
\]
for every embedding. Hence the algebraic integer \(\beta=\alpha+1\)
has every conjugate in \((-3/2,1)\).

The elementary Kronecker argument now applies. If
\(z+z^{-1}=\beta\), then \(z\) is an algebraic integer and all
its conjugates have absolute value one. Kronecker's theorem makes \(z\)
a root of unity, so \(\beta=\zeta+\zeta^{-1}\). If \(d\) is the
order of \(\zeta\), the stated interval excludes \(d=1,2,5,6\):
the corresponding conjugates include respectively \(2,-2\),
\(-(1+\sqrt5)/2\), and \(1\). It excludes every \(d\ge7\),
since \(2\cos(2\pi/d)>1\) is a conjugate. Only \(d=3,4\) remain,
giving \(\beta=-1,0\), or \(\alpha=-2,-1\).

The root \(-2\) would give \(t=-7/4\), impossible for an algebraic
integer. The root \(-1\) gives exactly \(t=-1\), and (5) follows by
division. A reducible cubic has a linear factor, completing the proof.
\(\square\)

## 3. Three complete rational pullbacks of real cyclotomic polynomials

For \(d\ge3\), let
\[
\Psi_d(Z)=\prod_{a\in(\mathbb Z/d\mathbb Z)^\times/\{\pm1\}}
\bigl(Z-\zeta_d^a-\zeta_d^{-a}\bigr),\qquad
\delta_d=\varphi(d)/2.
\]
Cyclotomic conjugacy proves that \(\Psi_d\in\mathbb Z[Z]\) is monic
irreducible of degree \(\delta_d\), and
\[
\Phi_d(X)=X^{\delta_d}\Psi_d(X+X^{-1}).                \tag{6}
\]
Define three polynomials
\[
\begin{aligned}
C_d(X)&=X^{3\delta_d}
\Psi_d\!\left(\frac{(X^2+1)^2}{X^3}\right),\\
B_d(X)&=X^{3\delta_d}
\Psi_d\!\left(\frac{(X+1)^4}{X^3}-2\right),\\
E_d(X)&=X^{2\delta_d}
\Psi_d\!\left(\frac{T(X)}{X^2}\right).
\end{aligned}                                      \tag{7}
\]
These are monic integral polynomials, with constant coefficient one,
of degrees respectively \(4\delta_d,4\delta_d,3\delta_d\).

**Theorem 3.** For every integer \(d\ge3\):

1. \(C_d\) is irreducible over \(\mathbb Q\), except at \(d=4\),
   where \(C_4=(X^2+1)^2\).
2. \(B_d\) is irreducible over \(\mathbb Q\), with no exceptions.
3. \(E_d\) is irreducible over \(\mathbb Q\), except at \(d=3\),
   where \(E_3=(X+1)\Phi_3(X)\).

**Proof for \(C_d\) and \(E_d\).** Let
\(t=\zeta_d+\zeta_d^{-1}\), \(K=\mathbb Q(t)\). All conjugates
of \(t\) lie in \((-2,2)\); \(t=0\) exactly at \(d=4\), and
\(t=-1\) exactly at \(d=3\). Theorem 1 proves irreducibility of
\(H_t\) over \(K\) in the first nonexceptional case. If \(\alpha\)
is a root, then
\[
t=\frac{(\alpha^2+1)^2}{\alpha^3}\in\mathbb Q(\alpha).
\]
Thus \([\mathbb Q(\alpha):\mathbb Q]=4\delta_d\), exactly the
degree of \(C_d\); the norm product in (7) is irreducible. The same
argument, using Theorem 2 and \(t=T(\alpha)/\alpha^2\), proves the
assertion for \(E_d\). The exceptional factorizations are direct.

**Proof for \(B_d\).** The exact trace identities are
\[
\Psi_d(Z^2-2)=
\begin{cases}
\Psi_{2d}(Z),&2\mid d,\\
\Psi_d(Z)\Psi_{2d}(Z),&2\nmid d.
\end{cases}                                       \tag{8}
\]
They follow by squaring a primitive root of unity and comparing degrees
and monic leading coefficients. Consequently
\[
B_d(Y^2)=
\begin{cases}
C_{2d}(Y),&2\mid d,\\
C_d(Y)C_{2d}(Y),&2\nmid d.
\end{cases}                                       \tag{9}
\]
If \(d\) is even, \(2d\ge8\), so \(C_{2d}\) is irreducible and
therefore so is \(B_d\). If \(d\) is odd, the two factors in (9)
are irreducible, distinct, and satisfy
\[
C_d(-Y)=C_{2d}(Y).                                  \tag{10}
\]
They are distinct because a common nonzero root would give a trace of
both a primitive \(d\)-th and a primitive \(2d\)-th root of unity.
Equality of traces identifies roots up to inversion, which is impossible
for different orders. Thus neither factor is even. A proper factorization
of \(B_d(X)\) would yield a proper even factor of \(B_d(Y^2)\),
whereas its only two nonconstant proper monic factors are the non-even
polynomials in (10). This contradiction proves irreducibility in every
remaining case. \(\square\)

Equation (9) also gives the **complete factorization of every square
composition \(B_d(Y^2)\)**: it is irreducible for even \(d\), and has
exactly two displayed irreducible factors for odd \(d\).

## 4. Transfer matrices for every repeated binary word

Put
\[
M_0=\begin{pmatrix}X&0\\1&1\end{pmatrix},\qquad
M_1=\begin{pmatrix}1&1\\0&X\end{pmatrix}.
\]
Then
\[
\binom{S_{2n}}{S_{2n+1}}=M_0\binom{S_n}{S_{n+1}},
\qquad
\binom{S_{2n+1}}{S_{2n+2}}=M_1\binom{S_n}{S_{n+1}}.
\]
For a binary word of length \(r\) representing \(b\), with leading
zeroes permitted, let \(M_b\) be the corresponding product of these
matrices in the order in which the digits act. Repeating the word \(k\)
times gives the integer
\[
n=bN_{r,k},\qquad N_{r,k}=\frac{2^{rk}-1}{2^r-1}.
\]
Define the Lucas polynomials
\[
U_0(A,B)=0,\quad U_1(A,B)=1,\quad
U_{k+1}(A,B)=A U_k(A,B)-B U_{k-1}(A,B).
\]
Cayley–Hamilton gives
\[
M_b^k=U_k(\operatorname{tr}M_b,X^r)M_b
-X^r U_{k-1}(\operatorname{tr}M_b,X^r)I.
\]
Since \((S_0,S_1)^t=(0,1)^t\) and the upper-right entry of \(M_b\)
is \(S_b\), we obtain the exact identity
\[
\boxed{
S_{2^h bN_{r,k}}(X)=X^h S_b(X)
U_k(\operatorname{tr}M_b,X^r).
}                                                   \tag{11}
\]
This is valid for every \(h\ge0\), every positive \(r,k\), and
\(1\le b<2^r\). The rest of the proof completely factors its Lucas
term when \(r\le4\).

## 5. All octal repetition counts

For \(r=3\), all six digits \(b=1,\ldots,6\) have
\[
\operatorname{tr}M_b=(X+1)^2=:A,
\qquad \det M_b=X^3.
\]
The elementary cyclotomic factorization of a Lucas polynomial gives
\[
U_k(A,B)=A^{[2\mid k]}
\prod_{\substack{d\mid k\\d\ge3}}
B^{\delta_d}\Psi_d(A^2/B-2).                         \tag{12}
\]
One can prove (12) by taking \(A=\alpha+\beta\), \(B=\alpha\beta\):
then \(U_k=(\alpha^k-\beta^k)/(\alpha-\beta)\); the primitive
\(d\)-th roots occurring in \(\alpha/\beta\) give each displayed
factor. Both sides are polynomial identities, so this argument proves
them without any specialization restriction.

Substituting \(A=(X+1)^2\), \(B=X^3\), and using Theorem 3 gives the
complete factorization
\[
\boxed{
S_{2^h b(8^k-1)/7}(X)=
X^h S_b(X)(X+1)^{2[2\mid k]}
\prod_{\substack{d\mid k\\d\ge3}}B_d(X),
\quad 1\le b\le6.
}                                                   \tag{13}
\]
Every \(B_d\) in (13) is irreducible and occurs once. Distinct \(d\)
give distinct factors, since their defining values
\((X+1)^4/X^3-2\) are disjoint primitive trace sets. No \(B_d\)
has a root at \(0,-1,-1/2\), so there is no overlap with the elementary
prefactors \(S_b\).

The elementary prefactors are
\[
S_1=1,\quad S_2=X,\quad S_3=X+1,\quad S_4=X^2,
\quad S_5=2X+1,\quad S_6=X(X+1).
\]
Thus (13) specifies all multiplicities explicitly. At the remaining
octal digit \(b=7\),
\[
S_{2^h(8^k-1)}=X^h\frac{X^{3k}-1}{X-1}
=X^h\prod_{\substack{d\mid3k\\d>1}}\Phi_d(X).
\]

In particular,
\[
\boxed{S_{(8^k-1)/7}\text{ is irreducible over }\mathbb Q
\quad\Longleftrightarrow\quad k\text{ is an odd prime}.}
\]
Here \(k=1\) gives the unit. Every even \(k\) has the displayed
double factor \(X+1\); every odd composite \(k\) has at least two
distinct factors \(B_d\). At an odd prime \(k\), the whole polynomial
is the single irreducible \(B_k\).

For \(k=2^J\), (13) specializes to the existing Atlas factorization,
with its factors of degrees \(4,8,\ldots,2^J\). Formula (13) covers
all other repetition counts as well.

## 6. All hexadecimal words: the cubic class

For length four, the trace of the word matrix is one of the following:

| Digits \(b\) | Trace |
|---|---|
| \(1,2,4,7,8,11,13,14\) | \(T=X^3+X^2+2X+1\) |
| \(3,6,9,12\) | \(T_B=3X^2+2X+1\) |
| \(5,10\) | \(T_C=2X^2+4X+1\) |

Each determinant is \(X^4\). Direct multiplication of the sixteen
possible word matrices verifies the table; it also follows by grouping
cyclic words and interchanging their zero and one digits.

For any \(A\), the factorization with square determinant is
\[
U_k(A,X^4)=
\prod_{\substack{d\mid2k\\d>2}}
X^{2\delta_d}\Psi_d(A/X^2).                         \tag{14}
\]
Indeed the roots in the trace coordinate are exactly
\(2\cos(\pi j/k)\), \(1\le j<k\); their primitive orders are all
\(d>2\) dividing \(2k\).

For the first row of the table, (14), (5), and Theorem 3 give
\[
\boxed{
S_{2^h b(16^k-1)/15}(X)=X^h S_b(X)
\bigl((X+1)\Phi_3(X)\bigr)^{[3\mid k]}
\prod_{\substack{d\mid2k\\d>2, d\ne3}}E_d(X).
}                                                   \tag{15}
\]
Every \(E_d\) in the product is irreducible. Its degree is
\(3\varphi(d)/2\), and its constant coefficient is one. Distinct
indices give disjoint primitive trace sets and hence distinct factors.
The exception in (15) is complete. In particular the single-digit
family \(S_{(16^k-1)/15}\) is irreducible exactly at \(k=2\).

## 7. The remaining hexadecimal classes and smaller periods

Define the irreducible rational transforms
\[
A_d(X)=X^{\delta_d}\Psi_d(2+X^{-1}),\qquad d\ge3.
\]
They are integral, have constant coefficient one, and are irreducible
over \(\mathbb Q\), since a fractional-linear substitution preserves
irreducibility. For \(r=2\), digits \(b=1,2\) have trace \(1+2X\)
and determinant \(X^2\). Hence
\[
S_{2^h b(4^k-1)/3}
=X^hS_b(X)\prod_{\substack{d\mid2k\\d>2}}A_d(X).
                                                               \tag{16}
\]

For the hexadecimal trace \(T_C=(1+2X)^2-2X^2\), the Lucas doubling
identity gives
\[
U_k(T_C,X^4)=\frac{U_{2k}(1+2X,X^2)}{1+2X}
=\prod_{\substack{d\mid4k\\d>2, d\ne4}}A_d(X),     \tag{17}
\]
because \(A_4=2X+1\). Substitution of (17) in (11) covers both
digits \(b=5,10\) completely.

For the trace \(T_B\), define sine-orbit polynomials as follows.
For odd \(d>1\), let
\[
\Gamma_d(Z)=\prod_{a\in(\mathbb Z/d\mathbb Z)^\times}
\bigl(Z-(\zeta_d^a-\zeta_d^{-a})\bigr),
\quad \epsilon_d=\varphi(d).
\]
For \(4\mid d\), \(d\ge8\), use the same product with the pairs
\(a\sim d/2-a\) identified, and put \(\epsilon_d=\varphi(d)/2\).
The values in each product are distinct. To see this, if
\(z-z^{-1}=w-w^{-1}\), then \(w=z\) or \(w=-z^{-1}\).
For odd \(d\), the latter has order \(2d\), so no identification
occurs within the primitive \(d\)-th roots. For \(4\mid d\), it
has the same order and gives exactly the stated two-element pairing.
Galois conjugacy now proves that each \(\Gamma_d\) is monic integral
irreducible of degree \(\epsilon_d\).

Put
\[
G_d(X)=X^{\epsilon_d}\Gamma_d(1+X^{-1}).
\]
Every \(G_d\) is irreducible over \(\mathbb Q\), again by the
fractional-linear substitution. Since \(\Gamma_d\) has purely
imaginary nonzero roots, \(\Gamma_d(1)\ne0\); thus no degree is
lost, and \(G_d\) has constant coefficient one.

The exact remaining factorization is
\[
\boxed{
U_k(T_B,X^4)=
\prod_{\substack{d\mid k\\d>1\ \mathrm{odd}}}G_d(X)
\prod_{\substack{d\mid4k\\4\mid d,\ d\ge8}}G_d(X).
}                                                   \tag{18}
\]
To prove it, write \(Z=1+X^{-1}\). Then \(T_B/X^2=Z^2+2\).
The roots of (14) therefore satisfy
\[
Z=\eta-\eta^{-1},\qquad \eta^{4k}=1,
\qquad \eta\notin\{1,-1,i,-i\}.
\]
The involution \(\eta\mapsto-\eta^{-1}\) identifies exactly two
roots in each fiber. Odd orders \(d\) and orders \(2d\) give the
same orbit; choose its odd representative, necessarily dividing \(k\).
Orders divisible by four and at least eight give their separate orbits.
These are precisely the two products in (18). Both sides have the same
roots, degree, and constant coefficient one, proving the identity.
Putting (18) into (11) treats all four digits \(b=3,6,9,12\).

Finally, an all-one word has index \(2^{rk}-1\), and
\[
S_{2^h(2^{rk}-1)}=X^h\frac{X^{rk}-1}{X-1}
=X^h\prod_{\substack{d\mid rk\\d>1}}\Phi_d(X).       \tag{19}
\]
This covers \(r=1\) and the remaining digit in each larger period.

For complete multiplicities the elementary initial polynomials are
\[
\begin{array}{c|l@{\qquad}c|l}
b&S_b&b&S_b\\\hline
1&1&2&X\\
3&X+1&4&X^2\\
5&2X+1&6&X(X+1)\\
7&X^2+X+1&8&X^3\\
9&(X+1)^2&10&X(2X+1)\\
11&X^2+3X+1&12&X^2(X+1)\\
13&2X^2+2X+1&14&X(X^2+X+1)\\
15&(X+1)(X^2+1)&&
\end{array}
\]
The quadratic factors in this table are irreducible, by their
discriminants \(-3,5,-4,-4\), as applicable. Equations (13),
(15)–(19), together with this table, are a complete factorization for
every index \(2^h b(2^{rk}-1)/(2^r-1)\), with
\(1\le r\le4\), \(h\ge0\), \(k\ge1\), and \(1\le b<2^r\).

## 8. Verification, ingredients, and attribution

The infinite assertions follow from Theorems 1–3 and the exact transfer
and cyclotomic identities, not from numerical tests. The elementary
Kronecker theorem is used only in the cubic argument. The quartic proof
uses integral factor coefficients, coefficient comparison, and the
integer norm, and requires no cyclotomic-integer classification theorem.

The companion standard-library script `verify_periodic_stern.py` checks
all 26 word matrices for lengths at most four and 312 exact transfer
identities (twelve repetition counts per word). It also gives independently
replayable Rabin certificates for the small octal blocks \(B_3,B_5,B_7\)
at primes \(2,17,2\). These three certificates are optional diagnostics;
the uniform proof above has no finite exceptions that depend on them.
In addition, it checks 120 exact factorization identities, consisting of
all five product formulas at repetition counts \(1\le k\le24\), and
46 square-composition identities (9) for \(3\le d\le48\).

The Stern recurrence and the distinction between the two named Stern
families are standard. The current Atlas's prior dyadic-octal and
hexadecimal theorem is retained in its stated scope. The present proof
supplies the additional all-repetition theorem and the full period-four
classification. Historical priority for these deductions has not been
established by the focused literature search.

Primary background:

* S. Klavžar, U. Milutinović and C. Petr, *Stern polynomials*, Advances
  in Applied Mathematics 39 (2007), 86–95, the defining ordinary recurrence.
* K. Dilcher, M. Kidwai and H. Tomkins, *Zeros and irreducibility of Stern
  polynomials*, Publicationes Mathematicae Debrecen 90 (2017), 407–433.
  https://publi.math.unideb.hu/paper/2146/download/10_5486_PMD_2017_7620.pdf
* The Atlas's ordinary Stern row and its linked periodic-index proof,
  https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-stern-polynomials-klavzarmilutinovicpetr


\clearpage

# Complete quadratic-trace Lucas families and alternating octal Stern indices

## 1. Scope and complete factorization theorem

For every integer \(a\ge-1\), define
\[
A_a(X)=X^2+aX+1,
\qquad U_0^{(a)}=0,\quad U_1^{(a)}=1,
\]
\[
U_{k+1}^{(a)}=A_aU_k^{(a)}-X^3U_{k-1}^{(a)}.
\tag{1}
\]
We determine every irreducible factor for **all** \(a\ge-1\) and
\(k\ge1\). The integer coefficient range is explicit; no assertion
for \(a<-1\) is made. These families include the positive octal
Stern indices and, after \(X\mapsto-X\), alternating octal indices.
Historical priority is not asserted.

For \(d\ge3\), put \(\delta_d=\varphi(d)/2\), and let
\[
\Psi_d(Z)=\prod_{u\in(\mathbb Z/d\mathbb Z)^\times/\{\pm1\}}
(Z-\zeta_d^u-\zeta_d^{-u}).
\]
These are the monic irreducible real cyclotomic polynomials. Define
\[
B_{a,d}(X)=X^{3\delta_d}
\Psi_d\!\left(\frac{A_a(X)^2}{X^3}-2\right).
\tag{2}
\]
They are monic integral polynomials of degree \(2\varphi(d)\),
with constant coefficient one.

**Theorem A.** Every \(B_{a,d}\), \(a\ge-1,d\ge3\), is
irreducible over \(\mathbb Q\), except exactly
\[
B_{-1,3}=(X-1)(X^3-2X^2+X-1).
\tag{3}
\]
Both factors in (3) are irreducible. The complete Lucas factorization is
\[
\boxed{
U_k^{(a)}(X)=A_a(X)^{[2\mid k]}
\prod_{\substack{d\mid k\\d\ge3}}B_{a,d}(X).
}
\tag{4}
\]
The initial quadratic \(A_a\) is irreducible for every \(a\ge-1\)
except \(a=2\), where it is \((X+1)^2\). Distinct block indices
give distinct factors, and no block factor overlaps \(A_a\). Equations
(3)--(4) therefore give every irreducible factor and multiplicity.

In particular, \(U_k^{(a)}\) is irreducible exactly when \(k\) is
prime, except for the two pairs
\[
(a,k)=(2,2),\qquad(-1,3).
\tag{5}
\]
Here \(k=1\) gives the unit; \(k=0\) is the zero polynomial.

The proof develops an arithmetic quartic criterion covering an entire
unbounded coefficient family.

## 2. Elementary norms of real cyclotomic traces

Let \(d\ge3\), \(t=\zeta_d+\zeta_d^{-1}\), and
\(K=\mathbb Q(t)\). Every conjugate of \(t\) lies in \((-2,2)\).
The trace vanishes exactly when \(d=4\). If it is nonzero, then either
it is an algebraic unit, or
\[
|N_{K/\mathbb Q}(t)|=p
\tag{6}
\]
for one prime \(p\). The nonunit cases are exactly
\[
d=2^j\ (j\ge3),\ p=2,
\qquad
d=4p^j\ (p\text{ odd prime},\ j\ge1).
\tag{7}
\]
In every nonunit case, \(K\) has a nontrivial involution
\(\tau\) with \(\tau(t)=-t\).

**Proof.** Put \(E=\mathbb Q(\zeta_d)\) and
\(m=d/\gcd(d,2)\); then \(\zeta_d^2\) has order \(m\), and
\[
t=\zeta_d^{-1}(1+\zeta_d^2),\qquad
|N_{E/\mathbb Q}(t)|
=|\Phi_m(-1)|^{[E:\mathbb Q(\zeta_d^2)]}.
\tag{8}
\]
Since \([E:K]=2\), the left side is \(|N_K(t)|^2\). If
\(d\) is odd or \(d\equiv2\pmod4\), the exponent on the right
is one and \(m>1\) is odd; \(\Phi_m(-1)=\Phi_{2m}(1)=1\).
If \(4\mid d\), that exponent is two. The elementary evaluations
\[
\Phi_n(1)=
\begin{cases}p,&n=p^j\text{ a prime power},\\1,&n>1\text{ otherwise}
\end{cases}
\]
now give exactly (6)--(7), apart from \(d=4\), where
\(\Phi_2(-1)=0\). To verify the evaluations at \(-1\): when
\(m=2r\) with \(r>1\) odd, \(\Phi_m(-1)=\Phi_r(1)\);
when \(4\mid m\), \(\Phi_m\) is even and
\(\Phi_m(-1)=\Phi_m(1)\). The evaluations at one themselves
follow by induction from
\(n=\prod_{e\mid n,e>1}\Phi_e(1)\).

For \(4\mid d\), the exponent \(1+d/2\) is coprime to \(d\)
and has square congruent to one modulo \(d\). The automorphism
\(\zeta_d\mapsto-\zeta_d\) consequently restricts to an
involution of \(K\), sending \(t\) to \(-t\). It is nontrivial
when \(t\ne0\). \(\square\)

## 3. The full quartic relative criterion

**Theorem B.** For every integer \(a\ge-1\) and every \(d\ge3\),
let \(K,t\) be as above. The quartic
\[
Q_{a,t}(Y)=Y^4-tY^3+aY^2+1
\tag{9}
\]
is irreducible over \(K\), except precisely at
\[
(a,d)=(-1,3),(-1,6),(1,4),(2,4).
\tag{10}
\]
The complete factorizations in these cases are
\[
Q_{-1,-1}=(Y+1)(Y^3-Y+1),
\]
\[
Q_{-1,1}=(Y-1)(Y^3-Y-1),
\]
\[
Q_{1,0}=(Y^2+Y+1)(Y^2-Y+1),
\qquad Q_{2,0}=(Y^2+1)^2.
\tag{11}
\]
Their displayed factors are irreducible over their coefficient field,
which is \(\mathbb Q\) in all four cases.

**Step 1: exclude two quadratic factors when \(t\ne0\).** Suppose
\[
Q_{a,t}=(Y^2+rY+b)(Y^2+sY+c)
\]
over \(K\). The coefficients are algebraic integers, since the
roots of a monic integral polynomial are integral. The constant
coefficients satisfy \(bc=1\), so they are units.

For \(a\ge-1\),
\(y^4+ay^2+1>0\) for every real \(y\). At each real embedding,
all real roots of (9) therefore have the same sign as \(t\). Each
quadratic factor either has two real roots of the same sign or a
conjugate nonreal pair. Its constant coefficient is positive in either
case. Thus \(b,c\) are totally positive.

Comparing coefficients gives
\[
c=b^{-1},\quad s=-r/b^2,\quad
(r/b)^2=b+b^{-1}-a.
\]
Put \(v=b+b^{-1}\in\mathcal O_K\). Every conjugate satisfies
\(v\ge2\) and \(v-a\ge0\). The cubic coefficient further gives
\[
t^2=(v-a)(v^2-4).
\tag{12}
\]
If \(-1\le a\le1\), then \(|\sigma(t)|<2\) forces
\(2\le\sigma(v)<3\), since at \(v=3\) the right side is at
least ten. The algebraic integer \(v-2\) has all conjugates in
\([0,1)\), so its integer norm forces \(v=2\), and (12) gives
\(t=0\), a contradiction.

If \(a\ge2\), the same argument gives
\(a\le\sigma(v)<a+1\): at \(v=a+1\), the right side of (12)
is \((a+1)^2-4\ge5\), and it increases thereafter. Thus
\(v-a\) has every conjugate in \([0,1)\), giving \(v=a\) and
again \(t=0\). No quadratic-times-quadratic factorization is possible
for nonzero \(t\).

It follows in particular that (9) has at most one root in \(K\):
two distinct roots could be grouped into a quadratic factor.

**Step 2: exclude a linear factor when \(t\) is a unit.** A root
\(\alpha\in K\) is an algebraic unit, and its equation gives
\[
\alpha t=\alpha^2+\alpha^{-2}+a\ge a+2\ge1
\tag{13}
\]
in every real embedding. If \(t\) is also a unit, the positive
integer norm of \(\alpha t\) is one. Every factor in that norm
must therefore be one. This forces \(a=-1\), \(\alpha=\pm1\),
and \(t=\pm1\). These are exactly \(d=6,3\), respectively,
and their factorizations are (11).

**Step 3: exclude a linear factor when \(t\) is not a unit.** By
Section 2, \(|N_K(t)|=p\) is prime and an involution \(\tau\)
sends \(t\) to \(-t\). If \(\alpha\in K\) is a root of (9),
then \(-\tau(\alpha)\) is another root of the same polynomial.
Step 1 forces \(\tau(\alpha)=-\alpha\). Thus \(\alpha t\)
is fixed by \(\tau\), and its norm from \(K\) to \(\mathbb Q\)
is a square of an integer, namely
\[
N_{K/\mathbb Q}(\alpha t)
=N_{K^{\langle\tau\rangle}/\mathbb Q}(\alpha t)^2.
\]
But \(\alpha\) is a unit and (13) is totally positive, so this
norm is exactly \(p\). A prime cannot be an integer square. Hence
there is no linear factor. Steps 1--3 prove all nonzero-trace cases.

**Step 4: the zero trace.** Here \(d=4,K=\mathbb Q\), and the
quartic is \(Y^4+aY^2+1\). It has no real root. Any rational
factorization has monic integral quadratic factors with positive
constant coefficients whose product is one, so both constants are one.
Their linear coefficients are opposite integers \(r,-r\), giving
\(a=2-r^2\). For \(a\ge-1\), only \(r=0,\pm1\) are possible,
giving exactly \(a=2,1\). The factors in (11) are irreducible by
their negative discriminants. The two exceptional cubics in (11) are
irreducible by the rational-root test. This completes the proof.
\(\square\)

The cutoff on \(a\) cannot simply be omitted from this statement.
For \(a=-2,d=5\), take \(t=(\sqrt5-1)/2\). Then
\(\alpha=(\sqrt5+1)/2\in\mathbb Q(t)\) is a root of (9).

## 4. Rational norm polynomials and the proof of Theorem A

Define
\[
C_{a,d}(Y)=Y^{3\delta_d}
\Psi_d\!\left(\frac{Y^4+aY^2+1}{Y^3}\right).
\tag{14}
\]
Theorem B gives their complete rational factorization: they are
irreducible except precisely at the four pairs (10), where (11)
already gives the entire rational polynomial. Indeed a root \(\alpha\)
of (9) recovers
\(t=(\alpha^4+a\alpha^2+1)/\alpha^3\). Outside the exceptions,
its degree over \(\mathbb Q\) is therefore \(4\delta_d\), equal
to the degree of (14).

The elementary trace identities are
\[
\Psi_d(Z^2-2)=
\begin{cases}
\Psi_{2d}(Z),&2\mid d,\\
\Psi_d(Z)\Psi_{2d}(Z),&2\nmid d.
\end{cases}
\]
They follow by squaring primitive roots of unity and comparing monic
degrees. Substitution gives
\[
B_{a,d}(Y^2)=
\begin{cases}
C_{a,2d}(Y),&2\mid d,\\
C_{a,d}(Y)C_{a,2d}(Y),&2\nmid d.
\end{cases}
\tag{15}
\]
For even \(d\ge4\), the right side is irreducible by Theorem B.
For odd \(d\ge3\), apart from \(a=-1,d=3\), both factors are
irreducible and distinct, and are exchanged by \(Y\mapsto-Y\).
Distinctness follows because a common nonzero root would give a
primitive trace of orders both \(d\) and \(2d\), which is
impossible: equal traces identify roots of unity up to inversion.
Hence neither factor is even. A proper factorization of \(B_{a,d}\)
would supply a proper nonconstant even factor of the left side of
(15), impossible when the only two proper monic factors are exchanged
by sign. This proves irreducibility in every nonexceptional case.
At \(a=-1,d=3\), direct multiplication gives (3); the cubic has
no rational root and is irreducible.

The usual Lucas identity
\[
U_k(A,B)=A^{[2\mid k]}
\prod_{\substack{d\mid k\\d\ge3}}
B^{\delta_d}\Psi_d(A^2/B-2)
\]
proves (4). It follows, for example, by writing
\(A=\lambda+\mu\), \(B=\lambda\mu\) and
\(U_k=(\lambda^k-\mu^k)/(\lambda-\mu)\), then grouping primitive
orders of \(\lambda/\mu\).

The quadratic discriminant \(a^2-4\) is a rational square, for
integer \(a\ge-1\), exactly when \(a=2\). Distinct block indices
have disjoint primitive trace sets, so their factors cannot overlap.
At a root of \(A_a\), the trace coordinate in (2) equals \(-2\),
which is not a primitive trace of any order \(d\ge3\). Thus
\(A_a\) shares no factor with a block. These observations establish
all multiplicities in (4), and the criterion (5) follows by counting
divisors of \(k\). \(\square\)

## 5. Complete alternating octal Stern indices

Use the ordinary Stern recurrence
\[
S_0=0,\quad S_1=1,\quad S_{2n}=XS_n,
\quad S_{2n+1}=S_n+S_{n+1}.
\]
Set
\[
q_k=\frac{8^k-(-1)^k}{9},\qquad k\ge0,
\qquad D_d(X)=B_{-1,d}(-X).
\]
Every \(q_k\) is an integer. The direct Stern identities
\[
S_{8n+1}=(X^2+X+1)S_n+S_{n+1},\qquad
S_{8n-1}=(X^2+X+1)S_n+S_{n-1}
\]
follow by three uses of the defining recurrence. Since
\[
q_{k+1}=8q_k+(-1)^k,\qquad q_k+(-1)^k=8q_{k-1},
\]
we obtain
\[
S_{q_{k+1}}=(X^2+X+1)S_{q_k}+X^3S_{q_{k-1}},
\quad S_{q_0}=0,\ S_{q_1}=1.
\]
Thus \(S_{q_k}=U_k^{(-1)}(-X)\). Theorem A now gives the
complete factorization for every \(h\ge0,k\ge1\):
\[
\boxed{
S_{2^hq_k}(X)=X^h\Phi_3(X)^{[2\mid k]}
\prod_{\substack{d\mid k\\d\ge3}}D_d(X).
}
\tag{16}
\]
Every block is irreducible except
\[
D_3=(X+1)(X^3+2X^2+X+1),
\tag{17}
\]
whose two factors are irreducible. In particular
\[
\boxed{S_{q_k}\text{ is irreducible precisely when }
k\text{ is a prime different from }3.}
\]
This includes \(k=2\), where \(S_{q_2}=S_7=\Phi_3\).
The primitive-block factorization is complete for every composite
repetition count as well.

The recurrence and divisibility background for these indices appears
in Dilcher and Tomkins, *Square classes and divisibility properties of
Stern polynomials*, Integers 18 (2018), A29, Lemma 2.5 and Section 3.
Their notation \(\alpha(3;k)\) equals \(q_k\). The direct recurrence
proof above and the irreducibility argument are included here.
Primary full text: https://math.colgate.edu/~integers/s29/s29.pdf .

## 6. A complete six-digit periodic word class

The transfer-matrix identity from the complete periodic Stern chapter gives
\[
S_{2^h b(64^k-1)/63}
=X^hS_b\,U_k(T,X^6)
\]
for
\[
b\in\{7,14,28,35,49,56\},\qquad
T=X^4+4X^3+3X^2+2X+1.
\]
Put \(A=X^2+X+1\). Then \(T=A^2+2X^3\), and the Lucas doubling
identity gives
\[
U_k(T,X^6)=\frac{U_{2k}(A,-X^3)}{A}
=\prod_{\substack{d\mid2k\\d\ge3}}D_d(X).
\]
Consequently the complete factorization for every such digit and
every \(h\ge0,k\ge1\) is
\[
\boxed{
S_{2^h b(64^k-1)/63}(X)
=X^hS_b(X)\prod_{\substack{d\mid2k\\d\ge3}}D_d(X).
}
\tag{18}
\]
The elementary prefactors are
\[
S_7=\Phi_3,\ S_{14}=X\Phi_3,\ S_{28}=X^2\Phi_3,
\]
\[
S_{35}=(2X+1)\Phi_3,\ S_{49}=\Phi_3^2,
\quad S_{56}=X^3\Phi_3.
\]
None of these factors overlaps a \(D_d\): at a root of \(\Phi_3\)
the trace coordinate is \(-2\); at \(X=-1/2\) it is \(5/2\);
and every block has constant coefficient one. Together with (17),
this supplies all multiplicities in (18).

## 7. The companion Lucas sequence, all coefficients and all indices

The same blocks completely factor the companion sequence
\[
V_0^{(a)}=2,\qquad V_1^{(a)}=A_a,\qquad
V_{k+1}^{(a)}=A_aV_k^{(a)}-X^3V_{k-1}^{(a)},
\quad a\ge-1.
\]
The identity \(U_{2k}^{(a)}=U_k^{(a)}V_k^{(a)}\) and (4) give
\[
\boxed{
V_k^{(a)}(X)=A_a(X)^{[2\nmid k]}
\prod_{\substack{d\mid2k\\d\nmid k,\ d\ge3}}B_{a,d}(X),
\qquad k\ge1.
}
\tag{19}
\]
Every index in this product is even, so its blocks are all irreducible;
the exceptional block \(B_{-1,3}\) never occurs. The only repeated
factor is the square \(A_2=(X+1)^2\) when \(a=2\) and \(k\)
is odd. Consequently
\[
\boxed{V_k^{(a)}\text{ is irreducible exactly when }k
\text{ is a power of two and }(a,k)\ne(2,1).}
\]
Thus both companion Lucas sequences are completely classified for
every integer coefficient \(a\ge-1\) and every positive index.


\clearpage

# Complete quartic pullbacks, two-integer quartics, and integer octics

This companion uses Theorem 1 in the complete periodic Stern chapter. The proofs
below concern complete coefficient families. Historical priority is not
asserted.

## 1. All monic irreducible inputs with roots in the interval [-4,4]

Let \(F\in\mathbb Z[T]\) be monic irreducible of positive degree \(m\),
with all roots in \([-4,4]\). Define
\[
\mathcal P_F(X)=X^{3m}F\!\left(\frac{(X^2+1)^2}{X^3}\right).
\]
This is a monic integral polynomial of degree \(4m\), with constant
coefficient one.

**Theorem.** The polynomial \(\mathcal P_F\) is irreducible over
\(\mathbb Q\) except precisely for
\[
F=T,\quad T^2-5,\quad T-4,\quad T+4.
\]
The complete factorizations in these four cases are
\[
\mathcal P_T=(X^2+1)^2,
\]
\[
\mathcal P_{T^2-5}
=(X^4+3X^3+4X^2+2X+1)(X^4-3X^3+4X^2-2X+1),
\]
\[
\mathcal P_{T-4}=(X-1)(X^3-3X^2-X-1),
\]
\[
\mathcal P_{T+4}=(X+1)(X^3+3X^2-X+1).
\]
Every displayed factor is irreducible over \(\mathbb Q\).

**Proof.** For a root \(t\) of \(F\), the field \(K=\mathbb Q(t)\)
is totally real, and \(t\) has house at most four. Except in the four
listed cases, Theorem 1 makes
\[
(X^2+1)^2-tX^3
\]
irreducible over \(K\). A root \(\alpha\) recovers \(t\) by the
rational formula \(t=(\alpha^2+1)^2/\alpha^3\). Hence
\([\mathbb Q(\alpha):\mathbb Q]=4m\), proving irreducibility of
the norm product \(\mathcal P_F\).

Three exceptional cases are Theorem 1 directly. For \(F=T^2-5\), let
\(b=(3+\sqrt5)/2\), \(d=(3-\sqrt5)/2\). Taking the two conjugate
quadratic factors \(X^2+bX+b\), \(X^2+dX+d\) gives the first
displayed quartic; replacing \(X\) by \(-X\) gives the second.
The quadratics are irreducible over \(\mathbb Q(\sqrt5)\), and a
root recovers \(b=-\alpha^2/(\alpha+1)\); the denominator cannot
vanish. Thus their rational norm polynomials have degree four and are
irreducible. This also establishes every multiplicity. \(\square\)

### Five complete shifted real-cyclotomic families

For \(d\ge3\), let \(\Psi_d\) be the real cyclotomic polynomial
of degree \(\delta_d=\varphi(d)/2\). For every
\(a\in\{-2,-1,0,1,2\}\), define
\[
P_{a,d}(X)=X^{3\delta_d}
\Psi_d\!\left(\frac{(X^2+1)^2}{X^3}-a\right).
\]
Then \(P_{a,d}\) is irreducible of degree \(2\varphi(d)\) for
**every** pair \((a,d)\), except precisely
\[
(a,d)=(0,4),(1,3),(-1,6),
\]
where \(P_{a,d}=(X^2+1)^2\).

Indeed the roots of the input \(\Psi_d(T-a)\) all lie in \((-4,4)\).
The zero-trace cases are exactly the three displayed pairs. The input
cannot be \(T^2-5\), since \(\pm\sqrt5-a\) cannot both lie in
\((-2,2)\). It cannot be \(T\pm4\), since its roots lie strictly
inside \((-4,4)\). This exhausts the preceding theorem's exceptions.

## 2. Every integer coefficient in the quartic family

Let
\[
H_a(X)=(X^2+1)^2-aX^3,\qquad a\in\mathbb Z.
\]
Then \(H_a\) is irreducible over \(\mathbb Q\) exactly when
\(a\notin\{0,4,-4\}\); the three exceptional factorizations were
given above.

**Proof for all integer \(a\), without a size bound.** A rational root
of the monic polynomial with constant coefficient one must be \(\pm1\),
giving \(a=\pm4\). Otherwise a factorization is into two monic
integral quadratics, with constant coefficients \(b,d\in\{1,-1\}\)
and \(bd=1\). All real roots of \(H_a\) have the same sign, as
\(a=(x^2+1)^2/x^3\). Consequently each real quadratic factor has
positive constant coefficient: either it has a conjugate nonreal pair,
or its two real roots have the same sign. Thus \(b=d=1\). Write the
linear coefficients as \(s,u\). The coefficient of \(X\) gives
\(s+u=0\), while the coefficient of \(X^3\) gives \(s+u=-a\).
Hence \(a=0\), and the stated factorization follows. \(\square\)

### The whole two-integer quartic family

In fact the integer criterion has the following complete extension. For
**every** pair \(a,t\in\mathbb Z\), put
\[
Q_{a,t}(X)=X^4-tX^3+aX^2+1.
\]

**Theorem.** If \(t\ne0\), then \(Q_{a,t}\) is irreducible except
precisely when \(t=\pm(a+2)\). Its complete factorization in those
cases is respectively
\[
Q_{a,a+2}=(X-1)\bigl(X^3-(a+1)X^2-X-1\bigr),
\tag{18a}
\]
\[
Q_{a,-a-2}=(X+1)\bigl(X^3+(a+1)X^2-X+1\bigr),
\tag{18b}
\]
and the displayed cubics are irreducible.

For \(t=0\), all reducible coefficients are exactly
\[
a=2-r^2\quad\text{or}\quad a=-2-r^2,
\qquad r\in\mathbb Z_{\ge0}.
\]
The complete factorizations are
\[
Q_{2-r^2,0}=(X^2+rX+1)(X^2-rX+1),
\tag{19a}
\]
\[
Q_{-2-r^2,0}=(X^2+rX-1)(X^2-rX-1),
\tag{19b}
\]
except that the overlapping coefficient \(a=-2\) has its factors
split further as
\[
Q_{-2,0}=(X-1)^2(X+1)^2.
\]
Every quadratic displayed in (19a)--(19b) for \(a\ne-2\) is
irreducible. At \(a=2\), formula (19a) gives the repeated factor
\((X^2+1)^2\). Thus the list includes all multiplicities.

**Proof.** A rational root must be \(\varepsilon=\pm1\), which
gives \(t=\varepsilon(a+2)\). A factorization without a linear
factor must consist of two monic integral quadratics. Their constant
coefficients have product one, so are either both one or both minus one.
If their linear coefficients are \(r,s\), the zero coefficient of
\(X\) forces \(r+s=0\). Their coefficient of \(X^3\) is also
\(r+s\); hence such a factorization forces \(t=0\).

When \(t\ne0\) and a rational root exists, (18a)--(18b) follow by
division. The opposite rational candidate is not a root, since that would
force \(a=-2,t=0\). Moreover
\(Q_{a,t}'(\varepsilon)=-t\ne0\), so the existing rational root
is simple. The quotient cubic, whose constant coefficient is \(\pm1\),
therefore has neither of its only possible rational roots \(1,-1\).
It is irreducible.

For \(t=0\), a rational root already gives \(a=-2\). Otherwise
the preceding quadratic argument gives exactly (19a) or (19b). The two
coefficient sets overlap only if \(r^2-s^2=4\) with \(r,s\ge0\).
Factoring this difference of squares gives the unique solution
\(r=2,s=0\), hence the sole overlap \(a=-2\). The discriminants
of the quadratics are respectively \(r^2-4\) and \(r^2+4\).
The first is a rational square only at \(r=2\), and the second only
at \(r=0\): the small cases are immediate, and all larger cases lie
strictly between consecutive integer squares. This proves the remaining
irreducibility assertions and completes the whole family. \(\square\)

## 3. Complete factorization of every integer octic

Consider
\[
K_a(X)=H_a(X^2)=(X^4+1)^2-aX^6,\qquad a\in\mathbb Z.
\]
**Theorem.** The following list gives its complete factorization for
every integer \(a\).

* At \(a=0\), \(K_0=\Phi_8(X)^2=(X^4+1)^2\).
* At \(a=4\),
  \[
  K_4=(X-1)(X+1)(X^3-X^2-X-1)(X^3+X^2-X+1).
  \]
* At \(a=-4\),
  \[
  K_{-4}=(X^2+1)(X^6+3X^4-X^2+1).
  \]
* If \(a=s^2\) for an integer \(s\ge1\), with \(s\ne2\), then
  \[
  K_a=(X^4+sX^3+1)(X^4-sX^3+1).
  \]
* If \(a=w^6-4w^2\) for an integer \(w\ge1\), then
  \[
  K_a=g_w(X)g_w(-X),\qquad
  g_w=X^4+w^3X^3+2w^2X^2+2wX+1.
  \]
* At every remaining integer \(a\), \(K_a\) is irreducible.

Every displayed positive-degree factor is irreducible over
\(\mathbb Q\). The two infinite exceptional sets in the fourth and
fifth cases are disjoint.

**Proof.** Assume first \(a\notin\{0,\pm4\}\), so that \(H_a\)
is irreducible of degree four. If \(\alpha\) is a root and
\(\beta^2=\alpha\), then
\[
[\mathbb Q(\beta):\mathbb Q]
=4[\mathbb Q(\beta):\mathbb Q(\alpha)]\in\{4,8\}.
\]
Thus reducibility of \(K_a\) is equivalent to this degree being four,
and in that case the minimal polynomial \(g\) of \(\beta\) has
degree four. Since \(K_a\) has simple roots and is even,
\[
K_a(X)=g(X)g(-X).
\]
The two factors are distinct: if \(g\) were even, then \(\beta^2\)
would have degree at most two, contradicting irreducibility of \(H_a\).

Write
\[
g=X^4+sX^3+tX^2+uX+v\in\mathbb Z[X].
\]
Constant coefficients give \(v=\pm1\). Comparing coefficients in
\(g(X)g(-X)=X^8-aX^6+2X^4+1\) yields
\[
2t-s^2=-a,\qquad t^2+2v-2su=2,\qquad 2tv-u^2=0.  \tag{20}
\]
The last equation forces \(u=2w\), \(t=2vw^2\) for an integer
\(w\). The middle equation becomes
\[
2w^4+v-2sw=1.                                      \tag{21}
\]
If \(w=0\), (21) forces \(v=1\), and (20) gives \(a=s^2\).
If \(w\ne0\) and \(v=1\), (21) gives \(s=w^3\), so
\(a=w^6-4w^2\). Replacing \(w\) by \(-w\) only interchanges
the two factors, so \(w\ge1\) suffices. Finally, if \(v=-1\),
(21) gives \(w^4-sw=1\), whence \(w\mid1\), \(w=\pm1\),
\(s=0\), and \(a=4\), excluded at this stage. This proves that
the list of reducible parameters is exhaustive. The displayed products
are immediate multiplications.

Each displayed quartic is irreducible: a root \(\beta\) has square
\(\alpha\) of degree four, so its own degree is at least four.
For disjointness, if \(w^6-4w^2=s^2\), then \(w\mid s\), and
\(w^4-4=z^2\) for an integer \(z\). For \(w=1\) the left side
is negative; for \(w\ge2\),
\((w^2-z)(w^2+z)=4\) has no two positive factors of the same parity
with sum \(2w^2\ge8\). Thus the sets are disjoint.

At \(a=0,4\), the explicit factors are irreducible by the
cyclotomic theorem and the rational-root test for the two cubics.
At \(a=-4\), put \(q(Y)=Y^3+3Y^2-Y+1\). It is irreducible by
the rational-root test. A root \(\alpha\) has norm \(-1\) from
its cubic field. If \(q(X^2)\) were reducible, the same degree
argument would make \(\alpha\) a square in that field. Its norm
would then be a rational square, impossible. Hence the displayed
sextic is irreducible. This completes every case. \(\square\)

The last two sections do not claim a classification of arbitrary
\(H_a(X^m)\) with \(m>2\).

## 4. A complete three-parameter cubic real-cyclotomic family

The same norm obstruction has a particularly short cubic form. The
coefficient range below is part of the family.

**Theorem.** Let \(b,c\) be integers with \(b\ge1\) and
\(1\le c\le2b\), and let \(t\) be a totally real algebraic integer
with house at most two. Over every totally real number field containing
\(t\), the polynomial
\[
L_{b,c,t}(X)=X^3-tX^2+bX+c
\]
is irreducible, except precisely in these two disjoint cases:

1. \(t=c-b-1\in\{-2,-1,0,1,2\}\). Here
   \[
   L_{b,c,t}=(X+1)(X^2-(t+1)X+c).
   \]
2. \(t=-2\) and \(c=2b\). Here
   \[
   L_{b,2b,-2}=(X+2)(X^2+b).
   \]

Every displayed quadratic remains irreducible over every totally real
field containing its coefficients.

**Proof.** If \(L_{b,c,t}\) is reducible over such a field, it has a
root \(\alpha\) there. Since it is monic, \(\alpha\) is an
algebraic integer. For \(-2\le t\le2\) and \(y\ge0\),
\[
L_{b,c,t}(y)\ge y^3-2y^2+by+c
=y(y-1)^2+(b-1)y+c>0.
\]
For \(u\ge2\),
\[
L_{b,c,t}(-u)\le-u^3+2u^2-bu+c
=c-u(u-1)^2-(b-1)u\le c-2b\le0,
\]
with strict inequality for \(u>2\). Consequently every conjugate of
\(\alpha\) lies in \([-2,0)\). Put \(\beta=\alpha+1\); its
conjugates lie in \([-1,1)\). If \(\beta\ne0\), its nonzero
integer norm forces every conjugate to have absolute value one, hence
to equal \(-1\). Thus \(\alpha=-2\). Otherwise \(\alpha=-1\).

Substitution of \(-1\) gives exactly \(t=c-b-1\), with the five
possible integers in the first case. Substitution of \(-2\) gives
\(4t=c-2b-8\le-8\), so the house bound forces \(t=-2,c=2b\).
These cases cannot coincide, since that would require \(b=-1\).
Both factorizations are exact. The second quadratic has discriminant
\(-4b<0\). In the first case the discriminant is \((t+1)^2-4c\).
For \(t=-2,-1,0,1,2\), the hypotheses force respectively
\(c\ge1,1,2,4,6\), making this strictly negative in every case.
Thus the quadratics are irreducible over every totally real field.
\(\square\)

For every \(b\ge1\), \(1\le c\le2b\), and \(d\ge3\), set
\[
F_{b,c,d}(X)=X^{2\delta_d}
\Psi_d\!\left(\frac{X^3+bX+c}{X^2}\right).
\]
The polynomials are monic integral of degree \(3\varphi(d)/2\),
with constant coefficient \(c^{\delta_d}\). Every member is
irreducible, except precisely
\[
\begin{array}{ll}
d=3,\ c=b: &(X+1)(X^2+b),\\
d=4,\ c=b+1: &(X+1)(X^2-X+b+1),\\
d=6,\ c=b+2: &(X+1)(X^2-2X+b+2),
\end{array}
\]
with the displayed coefficient restrictions still imposed. To prove
this, use \(t=\zeta_d+\zeta_d^{-1}\) in the theorem. The only
rational traces for \(d\ge3\) are \(-1,0,1\), at \(d=3,4,6\),
respectively; the endpoints \(\pm2\) never occur. A cubic root
recovers \(t\), so its degree is the full product \(3\delta_d\)
in all remaining cases. Every exceptional quadratic has negative
discriminant and is irreducible over \(\mathbb Q\).

In particular the whole subfamily \(c=1\), \(b\ge1,d\ge3\)
has just one exception: \(F_{1,1,3}=(X+1)(X^2+1)\).


\clearpage

# Complete norm families with totally real algebraic coefficients

This chapter gives two coefficient families beyond integer parameters. All
bounds below apply at **every** real embedding. The conclusions are complete
irreducibility or complete factorization statements for the indicated whole
families. No claim of historical priority is made.

## 1. A norm-transfer principle

**Lemma.** Let \(K\) be a totally real number field, and let
\(f\in\mathcal O_K[X]\) be monic. Assume that its coefficients generate
\(K\) over \(\mathbb Q\), and that \(f\) remains irreducible over every
totally real extension of \(K\). Then
\[
\operatorname N_{K/\mathbb Q}f
=\prod_{\sigma:K\hookrightarrow\mathbb R}\sigma(f)
\]
is irreducible in \(\mathbb Q[X]\). It is a monic integral polynomial of
degree \((\deg f)[K:\mathbb Q]\).

**Proof.** The normal closure \(L\) of \(K\) is totally real. The
polynomials \(\sigma(f)\) are irreducible over \(L\), by the hypothesis
and its conjugates. They are distinct: equality of two such polynomials
would imply equality of the two embeddings on every coefficient and hence
on \(K\). The group \(\operatorname{Gal}(L/\mathbb Q)\) permutes these
irreducible factors transitively. A monic rational factor of their product
would be a product of a stable subset of these factors; transitivity leaves
only the empty subset and the full set. Integrality of the norm coefficients
follows because they are rational algebraic integers. \(\square\)

It suffices in this lemma to assume irreducibility over the normal closure.
The stronger hypothesis will follow directly from the inequalities below.

## 2. The complete cubic norm family

Choose totally real algebraic integers \(b,c,t\), put
\(K=\mathbb Q(b,c,t)\), and assume that for every embedding \(\sigma\)
of \(K\),
\[
\sigma(b)\ge1,\qquad
1\le\sigma(c)\le2\sigma(b),\qquad
|\sigma(t)|\le2.
\tag{1}
\]
Define
\[
F_{b,c,t}(X)=
\operatorname N_{K/\mathbb Q}(X^3-tX^2+bX+c),
\qquad m=[K:\mathbb Q].
\tag{2}
\]
This is a monic integral polynomial of degree \(3m\).

**Theorem 1.** Every polynomial (2) is irreducible over \(\mathbb Q\),
except precisely in the following two disjoint cases:

1. If \(t=c-b-1\), then its complete factorization is
   \[
   F_{b,c,t}(X)=(X+1)^m
   \operatorname N_{K/\mathbb Q}
   \bigl(X^2-(t+1)X+c\bigr).
   \tag{3}
   \]
2. If \(t=-2\) and \(c=2b\), then its complete factorization is
   \[
   F_{b,c,t}(X)=(X+2)^m
   \operatorname N_{K/\mathbb Q}(X^2+b).
   \tag{4}
   \]

The norm factor in each displayed formula is irreducible of degree
\(2m\), and it is distinct from the displayed linear factor. Thus these
formulas also determine every factor multiplicity.

**Proof of the relative assertion.** Let \(L/K\) be any totally real
extension. The cubic can be reducible over \(L\) only if it has a root
\(\alpha\in L\). The root is an algebraic integer. Work at any real
embedding, suppressing the embedding from notation. For real \(x\ge0\),
\[
x^3-tx^2+bx+c
\ge x(x-1)^2+(b-1)x+c>0.
\tag{5}
\]
For \(x=-u\), \(u\ge2\),
\[
-u^3-tu^2-bu+c
\le c-u(u-1)^2-(b-1)u
\le c-2b\le0;
\tag{6}
\]
the middle inequality is strict when \(u>2\). Consequently every
conjugate of \(\alpha\) lies in \([-2,0)\). The algebraic integer
\(\beta=\alpha+1\) has all conjugates in \([-1,1)\). If it is
nonzero, its nonzero integer norm has absolute value at most one. Equality
forces the absolute value of every conjugate to be one, and the allowed
interval then forces every conjugate to be \(-1\). Thus
\[
\alpha=-1\quad\text{or}\quad\alpha=-2.
\tag{7}
\]

Substitution of \(-1\) gives exactly \(t=c-b-1\), and division gives
\[
X^3-tX^2+bX+c=(X+1)\bigl(X^2-(t+1)X+c\bigr).
\tag{8}
\]
For \(-2\), substitution gives \(c=8+4t+2b\). In every embedding,
\(c\le2b\) and \(t\ge-2\); hence equality requires exactly
\(t=-2,c=2b\), giving
\[
X^3+2X^2+bX+2b=(X+2)(X^2+b).
\tag{9}
\]

Both residual quadratics have negative discriminant at every embedding.
This is immediate for \(X^2+b\). In (8), write \(d=t+1=c-b\);
then \(-1\le d\le3\). If \(d\le0\),
\(d^2-4c\le1-4<0\). If \(d\ge0\), then \(c=b+d\ge d+1\), so
\[
d^2-4c\le d^2-4d-4<0\qquad(0\le d\le3).
\tag{10}
\]
They therefore stay irreducible over every totally real extension. Outside
(8)--(9), the cubic itself stays irreducible over every such extension.

**Transfer to \(\mathbb Q\).** In the irreducible case, its coefficient
field is exactly \(K\), so the lemma applies. In (8),
\(b=c-t-1\), and therefore
\(K=\mathbb Q(c,t)\), the coefficient field of the residual quadratic.
In (9), \(K=\mathbb Q(b)\), again the coefficient field of the residual
quadratic. The same lemma proves the irreducibility of the quadratic norm
in each exceptional case. Such a norm has no real roots, so cannot overlap
the real linear factor. Finally, the two exceptional conditions cannot
hold together: they would give \(b=-1\), contrary to (1).
This proves every assertion. \(\square\)

For rational integers \(b,c,t\), this specializes to the elementary
cubic criterion in the preceding corollaries chapter. The algebraic
coefficient version determines all conjugate-product factors without
requiring any cyclotomic description of those coefficients.

## 3. The complete quartic norm family

Choose totally real algebraic integers \(a,t\), put
\(K=\mathbb Q(a,t)\), and assume
\[
\sigma(a)\ge2,\qquad |\sigma(t)|\le2
\quad\text{for every embedding }\sigma.
\tag{11}
\]
Define
\[
P_{a,t}(X)=
\operatorname N_{K/\mathbb Q}(X^4-tX^3+aX^2+1).
\tag{12}
\]

**Theorem 2.** If \(t\ne0\), every polynomial (12) under (11) is
irreducible over \(\mathbb Q\). If \(t=0\), so that
\(K=\mathbb Q(a)\), the complete classification is as follows:

1. If \(a=2\), then \(P_{a,0}=(X^2+1)^2\).
2. If \(a\ne2\) and \(a^2-4\) is not a square in \(K\), then
   \(P_{a,0}\) is irreducible.
3. If \(a\ne2\) and \(a^2-4\) is a square in \(K\), put
   \(b=(a+\sqrt{a^2-4})/2\in K\). Its complete factorization is
   \[
   P_{a,0}(X)=
   \operatorname N_{K/\mathbb Q}(X^2+b)\,
   \operatorname N_{K/\mathbb Q}(X^2+b^{-1}),
   \tag{16}
   \]
   with two distinct irreducible factors, each of degree \(2[K:\mathbb Q]\).

In every case, (12) is a monic integral polynomial of degree
\(4[K:\mathbb Q]\), with constant coefficient one.

**Proof for nonzero \(t\).** We prove irreducibility over every totally real extension
\(L/K\). At each real embedding, for every real \(x\),
\[
x^4-tx^3+ax^2+1
\ge x^2(|x|-1)^2+(a-1)x^2+1>0.
\tag{13}
\]
Thus there is no linear factor over \(L\). If it factors, it must be
the product of two monic quadratics,
\[
(X^2+rX+b)(X^2+sX+c).
\tag{14}
\]
All coefficients are algebraic integers, since they are elementary
symmetric functions of integral roots. Each quadratic has no real root
under any embedding, so its constant coefficient is positive there.
Comparison of the constant and linear coefficients gives
\[
c=b^{-1},\qquad s=-r/b^2.
\]
In particular, \(b\) is a totally positive unit. Set
\(v=b+b^{-1}\in\mathcal O_L\). Comparing the remaining coefficients
gives
\[
(r/b)^2=v-a,\qquad
t^2=(v-a)(v^2-4).
\tag{15}
\]
Every embedding has \(v\ge a\ge2\). If \(v-a\ge1\) at an
embedding, then \(v\ge a+1\ge3\), so the second identity in (15)
gives \(t^2\ge5>4\), contrary to (11). Thus the algebraic integer
\(v-a\) has all conjugates in \([0,1)\). Its integer norm forces
\(v-a=0\), and (15) then forces \(t=0\), again contrary to (11).
No factorization exists over \(L\). Its coefficient field is exactly
\(K\), so the norm-transfer lemma proves (12) irreducible over
\(\mathbb Q\). \(\square\)

**Proof for zero \(t\).** The first case is immediate. If \(a\ne2\),
every conjugate of \(a\) is strictly greater than two: an embedding taking
\(a\) to the rational number two would force its minimal polynomial to be
\(X-2\). Thus \(a^2-4\) is totally positive. Put
\[
E=K(\sqrt{a^2-4}),\qquad
b=\frac{a+\sqrt{a^2-4}}2.
\]
Both \(E\) and \(b\) are totally real, and \(b\) is a totally
positive algebraic unit. Since \(a=b+b^{-1}\), one has
\(\mathbb Q(b)=E\). Also
\[
X^4+aX^2+1=(X^2+b)(X^2+b^{-1}).
\tag{17}
\]
If \(a^2-4\) is nonsquare in \(K\), then
\([E:\mathbb Q]=2[K:\mathbb Q]\). A root \(\alpha\) of
\(X^2+b\) is nonreal, while \(E\) is totally real. The identity
\(\alpha^2=-b\) consequently gives
\[
[\mathbb Q(\alpha):\mathbb Q]
=2[E:\mathbb Q]=4[K:\mathbb Q].
\]
It is a root of (12), which has exactly that degree. Hence (12) is
irreducible.

If \(a^2-4\) is square in \(K\), then \(E=K=\mathbb Q(b)\).
Both quadratics in (17) have totally negative discriminant and retain
irreducibility over every totally real extension. The norm-transfer lemma
shows that the two factors in (16) are irreducible. Were they equal,
\(b\) and \(b^{-1}\) would be conjugate over \(\mathbb Q\).
An embedding sending \(b\) to \(b^{-1}\) fixes
\(a=b+b^{-1}\), and therefore fixes \(K=\mathbb Q(a)\) pointwise.
It follows that \(b=b^{-1}\); total positivity gives \(b=1\),
contrary to \(a\ne2\). This proves distinctness and completes the
classification. \(\square\)

## 4. Relation to the Atlas search

These are norm constructions and uniform arithmetic lemmas, rather than a
claim that a broad unnamed Atlas row has already been settled. Their
integer and cyclotomic specializations support the complete quadratic-trace
Lucas and repeated-digit Stern factorizations. In particular, they supply
whole coefficient families of irreducible rational polynomials, with exact
exceptions in the cubic family, while keeping the hypotheses explicit.


\clearpage

# Ihara reciprocals and Hashimoto polynomials: the whole graph family

This short observation settles the irreducibility question for the entire Ihara–Hashimoto entry, although it does not factor all of its residual polynomials or determine their Galois groups.

Let $G$ be a finite undirected graph, and replace each edge by its two oriented arcs. Reversal has no fixed arc. The argument allows parallel edges; a loop, if present, is also represented by its two orientations. Let $B_G$ be the nonbacktracking matrix:
\[
 (B_G)_{e,f}=
 \begin{cases}
 1,&\text{the head of }e\text{ is the tail of }f,\ f\ne\bar e,\\
 0,&\text{otherwise}.
 \end{cases}
\]
Set
\[
 I_G(u)=\det(I-uB_G),\qquad
 H_G(X)=\det(XI-B_G).
\]

**Theorem.**

1. If $G$ is a forest, $I_G=1$. If $G$ contains a cycle, then $(1-u)^2$ divides $I_G$.
2. If $G$ has at least one edge, $H_G$ is reducible over $\mathbb Q$. If it has no edges, $H_G=1$.

Consequently no nonconstant Ihara reciprocal in this full graph family is irreducible. The same holds for every positive-degree Hashimoto characteristic polynomial.

## Proof

The matrices decompose by connected components, so their determinants multiply. We first work with a connected component.

Deleting a leaf and its incident edge does not change $I_G$. To see this directly, let $e$ point into the leaf. The $e$th row of $B_G$ is zero, and the $\bar e$th column is zero. Expanding the determinant of $I-uB_G$ successively along the corresponding row and column deletes both arcs and contributes factors equal to one. Repeating this pruning proves $I_G=1$ for every forest.

Write $g=|E|-|V|+1$ for the cycle rank of a connected component. If $g=1$, pruning its leaves leaves a single cycle of length $\ell\ge1$. Its two orientations give two disjoint directed cycles for the nonbacktracking operator. Thus
\[
 I_G(u)=(1-u^\ell)^2,
\]
and in particular $(1-u)^2$ divides it.

Suppose $g\ge2$. Consider functions $f$ on the oriented arcs satisfying
\[
 f(\bar e)=-f(e),\qquad
 \sum_{\operatorname{tail}(e)=v}f(e)=0
 \quad\text{for each vertex }v.
\]
This is the space of circulations on the graph. Choose one orientation for each edge. The vertex-edge incidence matrix of a connected graph has rank $|V|-1$ over $\mathbb Q$, so the circulation space has dimension $|E|-|V|+1=g$. Loops have zero incidence columns and are counted correctly by this formula.

For every such circulation and every arc $e$,
\[
 (B_Gf)(e)
 =\sum_{\operatorname{tail}(f')=\operatorname{head}(e),\ f'\ne\bar e}f(f')
 =-f(\bar e)=f(e).
\]
Thus the eigenvalue one has geometric multiplicity at least $g\ge2$. Its algebraic multiplicity is at least two, proving $(1-u)^2\mid I_G(u)$.

For disconnected graphs, any cyclic component supplies the same factor. This proves the first assertion in every case.

Finally, if $m=|E|$, then
\[
 H_G(X)=X^{2m}I_G(1/X).
\]
If $G$ is a forest with an edge, this is $X^{2m}$, with $2m\ge2$. Otherwise the cyclic-component argument gives $(X-1)^2\mid H_G(X)$. In both cases the characteristic polynomial is reducible. The zero-edge case has an empty matrix and determinant one. $\square$

## Relation to the Atlas and the literature

The current Atlas entry states reducibility for cycles, complete graphs, and complete bipartite graphs. The proof above gives the same conclusion for **every** finite undirected graph and identifies the forest unit case. This is an elementary completion of the irreducibility column; the residual factorization and Galois-group questions remain distinct.

For the standard determinant interpretation and examples, see H. Bass, *The Ihara–Selberg zeta function of a tree lattice*, International Journal of Mathematics **3** (1992), 717–797, DOI <https://doi.org/10.1142/S0129167X92000357>. A recent primary exposition is M. Chico, T. W. Mattman, and A. Richards, *Ihara zeta functions for some simple graph families*, arXiv:2501.00639, <https://arxiv.org/abs/2501.00639>. The proof here does not require the Bass determinant formula. No historical-priority assertion is made.


\clearpage

# Focused provenance comparison for the Stern and Lucas chapters

This comparison checks the two primary papers below. It is not an
exhaustive literature search or a historical-priority claim.

## Verified references

* Karl Dilcher, Mohammad Kidwai and Hayley Tomkins, *Zeros and
  irreducibility of Stern polynomials*, Publicationes Mathematicae Debrecen
  **90**, no. 3--4 (2017), 407--433. DOI:
  <https://doi.org/10.5486/PMD.2017.7620>.
  [Primary full text](https://publi.math.unideb.hu/paper/2146/download/10_5486_PMD_2017_7620.pdf).
* Karl Dilcher and Hayley Tomkins, *Square classes and divisibility
  properties of Stern polynomials*, Integers **18** (2018), Article A29,
  19 pages. Published 23 March 2018.
  [Primary full text](https://math.colgate.edu/~integers/s29/s29.pdf).

The titles, authors, years and page/article data used in the proof chapters
are correct. Their other foundational reference is also correctly listed:
S. Klavžar, U. Milutinović and C. Petr, *Stern polynomials*, Advances in
Applied Mathematics **39** (2007), 86--95; both inspected papers cite this
same bibliographic entry.

## Exact antecedents in the 2017 paper

Lemma 2.1 records binary-index composition identities. Lemmas 2.2--2.3,
equations (2.8), (2.11)--(2.13), identify
\(\alpha_n=(2^n-(-1)^n)/3\) with the standard bivariate Fibonacci
specialization \(S_{\alpha_n}(X)=F_n(1,X)\). Equation (3.1) gives
the all-one-word geometric polynomial. Equation (3.2) and Proposition 3.3
give the Chebyshev transformation and all zeros of \(S_{\alpha_n}\).
Thus the period-one and period-two pieces, including their cyclotomic
interpretation, have direct antecedents. The main irreducibility results,
Theorems 5.3 and 5.5, concern specified classes of prime **numerical
indices**. They do not state the full repeated-word classification.

## Exact antecedents in the 2018 paper

For \(q_k=(8^k-(-1)^k)/9\), the paper's \(\gamma_{k-1}\) in
equation (2.13) equals \(q_k\). Lemma 2.5, equation (2.16), is exactly
its second-order Stern recurrence. Equations (3.10)--(3.11) also identify
\(q_k=\alpha(3;k)\); Proposition 3.5 proves
\(S_{q_k}\mid S_{q_{\ell k}}\). Table 2 already displays
\(S_{57}=(X+1)(X^3+2X^2+X+1)\). Hence composite repetition counts
and the exceptional count three were already known to give reducibility.
The remark after Corollary 3.6 points to the general divisibility-sequence
and Chebyshev background. The paper does not state irreducibility for
every prime repetition count other than three.

## Comparison with the supplied complete proofs

The recurrence, standard Lucas product mechanism, and familiar short-word
subcases should not be presented as new discoveries. What the present
chapters establish independently is the irreducibility of every primitive
norm block required by their displayed factorizations, including the exact
exception in the unbounded integer range \(a\ge-1\). I did not find
either that all-coefficient assertion or the complete period-at-most-four
classification in these two papers. The prime-count sufficiency for the
alternating-octal family is proved by the quartic relative criterion in
the supplied chapter; it is not taken from the earlier divisibility result.
This comparison does not rule out antecedents elsewhere.

The current Atlas's already proved dyadic-octal and specified hexadecimal
subfamilies remain prior results, as acknowledged in the periodic-word
chapter. The expanded classification includes those cases without
claiming them individually as new.


\clearpage

# Exact correspondence with the current Atlas

The linked catalogue was inspected on 11 December 2026 and contains 540 entries. The following index identifies the existing row and the exact additional scope proved here. A row already marked Proved may record an eventual or generic theorem; the new assertion below can concern all degrees, fixed shapes, or arbitrary compositions. A broader row retains its unresolved portions outside the stated complete family.

## Integral Laguerre at fixed parameter

Atlas row: [Integral Laguerre at fixed parameter](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-generalized-laguerre-fixed-parameter). The current irreducibility label is **Proved**.

Coefficient field: Q.

**Complete scope here:** Every integral shape 0≤a≤2160; every degree and every power, with complete low-degree exceptions. The degree and power ranges are unbounded.

Proof source in the archive: `arithmetic/complete_theorem_2160.md`.

## Rectangular rook polynomials

Atlas row: [Rectangular rook polynomials](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-rectangular-rook-polynomial). The current irreducibility label is **Partial**.

Coefficient field: Q.

**Complete scope here:** Every offset 0≤a≤2160 and every degree; all powers and every exception via signed reciprocation.

Proof source in the archive: `arithmetic/complete_theorem_2160.md`.

## Complete bipartite matching polynomials

Atlas row: [Complete bipartite matching polynomials](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-matching-polynomial-of-a-complete-bipartite-graph). The current irreducibility label is **Partial**.

Coefficient field: Q.

**Complete scope here:** Every offset 0≤a≤2160, after removing the forced zero factor; every degree and further power, with complete exceptions.

Proof source in the archive: `arithmetic/complete_theorem_2160.md`.

## Stern polynomials

Atlas row: [Stern polynomials](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-stern-polynomials-klavzarmilutinovicpetr). The current irreducibility label is **Partial**.

Coefficient field: Q.

**Complete scope here:** All nonzero periodic words of lengths 1 through 4, every repetition and trailing power of two; alternating octal indices and one full six-digit class.

Proof source in the archive: `sparse/periodic_stern_complete.md`; `sparse/quadratic_trace_lucas_complete.md`.

## Meixner

Atlas row: [Meixner](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-meixner-generic). The current irreducibility label is **Proved**.

Coefficient field: C(c).

**Complete scope here:** Every fixed admissible shape, every rational spectral substitution and every power of c; all indices, including exact low-degree exceptions.

Proof source in the archive: `root/meixner_rational_parameter_powers_complete.md`.

## Krawtchouk

Atlas row: [Krawtchouk](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-krawtchouk-generic-parameters). The current irreducibility label is **Proved**.

Coefficient field: C(c), with c=π/(π−1).

**Complete scope here:** Every fixed integer cutoff, every rational spectral substitution; powers concern c as explicitly defined. This does not silently assert powers of π.

Proof source in the archive: `root/meixner_rational_parameter_powers_complete.md`.

## Charlier

Atlas row: [Charlier](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-charlier-poissoncharlier-generic). The current irreducibility label is **Proved**.

Coefficient field: C(T).

**Complete scope here:** Every rational spectral substitution, every parameter power, every degree; complete quadratic and cubic exceptions.

Proof source in the archive: `generic/charlier_laguerre_all_rational_complete.md`; `root/charlier_laguerre_rational_parameter_powers.md`.

## Laguerre with indeterminate shape

Atlas row: [Laguerre with indeterminate shape](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-generic-generalized-laguerre-polynomial-with-squared-argument). The current irreducibility label is **Proved**.

Coefficient field: C(T).

**Complete scope here:** Every rational spectral substitution and every power in the shape coordinate T, with all low-degree exceptions.

Proof source in the archive: `generic/charlier_laguerre_all_rational_complete.md`; `root/charlier_laguerre_rational_parameter_powers.md`.

## q-Meixner

Atlas row: [q-Meixner](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-q-meixner). The current irreducibility label is **Proved**.

Coefficient field: C(c).

**Complete scope here:** Every fixed nonzero q not a root of unity and every admissible fixed second shape; every rational spectral map and native parameter power; all degree exceptions explicit.

Proof source in the archive: `generic/q_meixner_all_rational_complete.md`.

## q-Charlier

Atlas row: [q-Charlier](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-q-charlier). The current irreducibility label is **Proved**.

Coefficient field: C(a).

**Complete scope here:** Every fixed nonzero q not a root of unity; every rational spectral map and parameter power, with complete low-degree boundaries.

Proof source in the archive: `generic/q_asc_charlier_rational_complete.md`.

## Quantum q-Krawtchouk

Atlas row: [Quantum q-Krawtchouk](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-quantum-q-krawtchouk). The current irreducibility label is **Proved**.

Coefficient field: C(p).

**Complete scope here:** Every fixed admissible q and integer cutoff; every rational spectral map and power of native p, via the exact q-Meixner identity.

Proof source in the archive: `generic/q_meixner_all_rational_complete.md`.

## Affine q-Krawtchouk

Atlas row: [Affine q-Krawtchouk](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-affine-q-krawtchouk). The current irreducibility label is **Proved**.

Coefficient field: C(p).

**Complete scope here:** Every fixed admissible q and integer cutoff; every rational spectral map and power of native p, via the exact quantum transformation.

Proof source in the archive: `generic/q_meixner_all_rational_complete.md`.

## Al-Salam–Carlitz I

Atlas row: [Al-Salam–Carlitz I](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-al-salamcarlitz-i). The current irreducibility label is **Proved**.

Coefficient field: C(a).

**Complete scope here:** Every fixed admissible q; every rational spectral map and parameter power, every degree and every exceptional locus.

Proof source in the archive: `generic/q_asc_charlier_rational_complete.md`.

## Al-Salam–Carlitz II

Atlas row: [Al-Salam–Carlitz II](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-al-salamcarlitz-ii). The current irreducibility label is **Proved**.

Coefficient field: C(a).

**Complete scope here:** The same complete scope through inverse q, with the inverse cubic exceptional locus.

Proof source in the archive: `generic/q_asc_charlier_rational_complete.md`.

## Big q-Laguerre

Atlas row: [Big q-Laguerre](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-big-q-laguerre). The current irreducibility label is **Proved**.

Coefficient field: C(a).

**Complete scope here:** Every fixed admissible q and second shape b, including b=0; every rational spectral map, native parameter power and degree. Shape zero has a full binomial factorization.

Proof source in the archive: `generic/big_q_laguerre_and_q_laguerre_complete.md`.

## q-Laguerre

Atlas row: [q-Laguerre](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-q-laguerre). The current irreducibility label is **Proved**.

Coefficient field: C(t), t=q^(−α).

**Complete scope here:** Every fixed admissible q; every rational spectral map and power of the multiplicative shape t, with every low-degree exception.

Proof source in the archive: `generic/big_q_laguerre_and_q_laguerre_complete.md`.

## Ihara reciprocal and Hashimoto polynomial

Atlas row: [Ihara reciprocal and Hashimoto polynomial](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-ihara-zeta-reciprocal-and-hashimoto-polynomial). The current irreducibility label is **Partial**.

Coefficient field: Q.

**Complete scope here:** All finite undirected graphs: forest reciprocal is 1; every cyclic reciprocal is reducible; every positive-degree Hashimoto characteristic polynomial is reducible.

Proof source in the archive: `root/ihara_whole_family_classification.md`.

## General methods and additional norm constructions

The universal Newton theorems, both quadratic-trace Lucas sequences, the all-integer quartic/octic classification, and the totally real coefficient norm theorems are proved as independent complete constructions. Their scope is stated in their own chapters; they are not presented as a resolution of an unrelated named row.

The original Padé/Hajir two-index irreducibility problem is not included among the completed results. Nor do generic function-field theorems settle every numerical parameter specialization. These distinctions are required by the statements themselves.


\clearpage

# Verification, published dependencies, and reproducibility

## 1. What the proofs establish

Every theorem in this dossier specifies its coefficient field and its complete parameter range. The arithmetic assertions over the rationals concern numerical coefficients. The geometric assertions over a function field retain their displayed indeterminate parameter. A fixed-shape theorem is stronger than a generic-shape theorem, but neither is a claim about every numerical specialization of the remaining parameter.

The unbounded degree claims do not rest on computations up to a large degree. The Laguerre argument first proves that every possible factor belongs to a finite, explicitly generated candidate set. The exact arithmetic certificates then exhaust that set. The other infinite-family conclusions follow from the written ramification, field-degree, norm, or factorization arguments. Their finite symbolic checks verify identities and exceptional formulas used in those arguments.

## 2. The complete integer Laguerre certificate

The arithmetic package uses only Python's standard library. The independent replay was run separately during assembly and returned:

| Exact check | Result |
|---|---:|
| Pell equations independently solved | 16383 |
| Consecutive 43-smooth pairs recovered | 1153 |
| Nonlinear factor candidates verified | 209458 |
| Linear-factor candidate pairs verified | 29332 |
| Exact surviving integer roots | 92 |
| Large-degree prime-interval inequalities verified | 423694 |
| Overall result | PASS |

The second run completed in 38.247 seconds in this workspace. Runtime is incidental; the certificate consists of exact integer equalities, inequalities, and set comparisons. The 92 roots are exactly those in the theorem's explicit exceptional factors.

From the arithmetic directory in the accompanying archive, the command is:

    python3 replay_laguerre_certificate_2160.py

The README in that directory explains regeneration of the stored data as well. Do not run Python with optimization that removes assertions. The checker independently recomputes the Pell list, generates all possible degrees and parameter pairs, and validates every Newton-polygon or modular-value exclusion. It does not invoke a polynomial-factorization package.

## 3. Independent algebraic and geometric checks

The archive preserves the following exact identity verifiers and their successful output records:

| Check family | Role |
|---|---|
| Charlier rational classification | Cubic parametrizations, discriminants, exceptional factors, and the elementary index calculation |
| Signed Hermite input | Exact small-degree discriminants and finite prime choices in the geometric group proof |
| Meixner and universal Newton identities | Reflection, normalizations, and the sharp rational degree-four example |
| Six basic polynomial normalizations | Exact coefficient arrays and the affine/quantum transformation |
| q-ASC and q-Charlier | Projective identity, cubic singular locus and parametrization, quartic obstruction, and quadratic boundaries |
| q-Meixner | Cubic fixed-shape resultant, quartic coefficient ratios, two eliminants, and a small-prime Bézout identity |
| Independent q-Meixner audits | Separately derived multiplication matrices, integer Sylvester determinants, and a second Bézout certificate |
| Periodic Stern | Transfer matrices, complete word classes, primitive factors, and their exact identities |
| Quadratic-trace Lucas | Cyclotomic norms, the two companion factorizations, alternating octal indices, and the six-digit word class |
| Classical rational parameter powers | Every low-degree identity and exceptional factorization |
| q-Meixner residual powers | Independent trace and norm identities; the remaining square obstruction has genus four |
| Integer quartic and octic | Exact factors and multiplication checks at all 1001 integers from −500 to 500 |

The last bounded coefficient check supplements the complete symbolic proof; it is not the reason the all-integer theorem holds. The q-Meixner quartic audit certifies the eliminants through exact determinants at enough integer values to meet proved degree bounds, and separately checks coprimality modulo a small prime. The cubic audit similarly certifies its two-variable elimination by exact interpolation with explicit degree bounds. These checks verify polynomial identities, not numerical approximations to roots.

Some symbolic verifiers use SymPy 1.14.0. Their output records state the dependency. The elementary Stern, classical identity, Hermite, and arithmetic replay scripts use the standard library where indicated in their own headers. The supplied proofs do not treat a general-purpose factorization routine's output as an unproved infinite-family assertion.

## 4. Published inputs and the conclusions drawn from them

The following primary sources are the principal non-elementary inputs. The relevant chapters state exactly where each is used.

1. S. Laishram and T. N. Shorey, *Extensions of Schur's irreducibility results*, Indagationes Mathematicae 21 (2011), 87–105, Theorem 2. It excludes a degree-k factor of an integral Laguerre polynomial when the nonnegative parameter is at most 5k, with the stated linear exceptions. Primary manuscript: https://arxiv.org/abs/1306.0754 .
2. S. Laishram and T. N. Shorey, *The greatest prime divisor of a product of consecutive integers*, Acta Arithmetica 120 (2005), 299–306, Theorem 1(a). It supplies the large-prime divisor for the long-degree range. Primary manuscript: https://citeseerx.ist.psu.edu/document?doi=ec88b276c7846a175adda6374976b5960f0b5878&repid=rep1&type=pdf .
3. D. H. Lehmer, *On a problem of Størmer*, Illinois Journal of Mathematics 8 (1964), 57–79, Theorem 1. It gives a finite Pell procedure for all consecutive integers supported on a fixed prime set. The procedure, rather than a historical table, is recomputed here. https://doi.org/10.1215/ijm/1256067456 .
4. P. Erdős and J. L. Selfridge, *The product of consecutive integers is never a power*, Illinois Journal of Mathematics 19 (1975), 292–301. Together with the explicitly proved norm obstruction and Capelli's criterion, this gives all power substitutions for every irreducible integral Laguerre polynomial in the proved range. https://doi.org/10.1215/ijm/1256050816 .
5. J. Abbott, *Bounds on factors in Z[x]*, Journal of Symbolic Computation 50 (2013), 532–563, Theorems 8.1–8.2. These give the composition and binomial criteria, including the exceptional negative-four case over fields that do not contain all roots of unity. https://arxiv.org/abs/0904.3057 .
6. P. Müller, *Finiteness results for Hilbert's irreducibility theorem*, Annales de l'Institut Fourier 52 (2002), 983–1015, Lemma 4.15(a). Its following remark credits Guralnick's earlier observation. The required genus comparison is proved in full in the Newton chapter using permutation modules and invariant differentials. https://www.numdam.org/item/10.5802/aif.1907.pdf .
7. R. Koekoek and R. F. Swarttouw, *The Askey-scheme of hypergeometric orthogonal polynomials and its q-analogue* (1998). Its finite definitions and exact transformations fix the named-family normalizations. The rational-substitution and fixed-shape conclusions are proved in this dossier. https://tudelft.roelofkoekoek.nl/documents/as98.pdf .
8. S. Laishram, *On the Galois groups of generalized Laguerre polynomials*, Hardy–Ramanujan Journal 37 (2014), 8–12, Theorem 1.1 at the parameters ±1/2. This is the published symmetric-group input for the reduced Hermite polynomials; the additional signed kernel and Charlier group arguments are supplied in full. https://hrj.episciences.org/1317/pdf .
9. J. Cullinan and F. Hajir, *Primes of prescribed congruence class in short intervals*, Integers 12 (2012), A56, and J. Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy 28 (1952), 177–181. The exact ranges used in the signed-Hermite argument and all smaller cases appear in that appendix. https://math.colgate.edu/~integers/m56/m56.pdf ; https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf .
10. K. Dilcher, M. Kidwai and H. Tomkins, *Zeros and irreducibility of Stern polynomials*, Publ. Math. Debrecen 90 (2017), 407–433, and K. Dilcher and H. Tomkins, *Square classes and divisibility properties of Stern polynomials*, Integers 18 (2018), A29. These are antecedents for the Stern constructions and the alternating-octal recurrence. All transfer identities and irreducibility arguments used here are proved in the chapters. https://publi.math.unideb.hu/paper/2146/download/10_5486_PMD_2017_7620.pdf ; https://math.colgate.edu/~integers/s29/s29.pdf .

For comparison with the immediately preceding arithmetic range, D. T. Das, S. Dutta, S. Laishram and S. G. Nair, *Irreducibility of Generalised Laguerre Polynomials for Large Integer Parameters*, arXiv:2610.10614v1 (7 October 2026), announces the range through 1000. The present proof redoes all required local and finite steps and establishes the larger endpoint 2160. It does not assume that preprint's finite calculations. https://arxiv.org/abs/2610.10614 .

The statements proved here are not accompanied by a claim of exhaustive historical priority. Existing generic seed theorems, published structural inputs, and newly supplied scope extensions are distinguished in the Atlas correspondence chapter. The unrestricted Padé/Hajir problem and the unrestricted numerical specializations of the generic families are not consequences of these proofs.
