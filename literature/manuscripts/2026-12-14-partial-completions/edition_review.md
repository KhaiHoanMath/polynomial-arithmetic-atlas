# Complete classifications extracted from Partial Galois scopes

Research and review dated 14 December 2026. The source baseline is commit
`1b68f4f17b4408a7400b6dbebc65b0687069d1b4`.

## 1. Scope accounting and editorial decision

The requested `gal=Partial` filter contained **114 scoped records**. Each
record's full scope statement was read, including its later amendments;
this is a scope audit, not a claim to have independently re-proved every
historical assertion appearing in those records. Their original factor
statuses were 49 Proved, 54 Partial, seven Open and four Claimed. Every one
had Galois status Partial.

No theorem in this update settles all the original quantifiers of any of
those 114 records. All retain both their original factor status and their
Partial Galois status. The update instead adds **ten complete, precisely
scoped records**, with full proofs throughout the displayed domains.
Seven original Partial records have a new complete subscope or an explicit
equivalent subfamily linked in the audit: the Bessel parent, the Jacobi
parent, two Laguerre parents, truncated binomial expansions, the Daubechies
parent and the general Ihara/Hashimoto parent. Some already had complete
power-map statements at a free shape; the new rational-shape theorems also
extend the parameter-cover direction. That extension is distinguished from
settling arbitrary spectral maps.

The existing **Krawtchouk at fixed cutoff under both coordinate powers**
record is genuinely completed over its whole original domain. Its previous
Galois status was **Not determined**, so it is an additional completion
outside the requested 114-row baseline. Its reducible degree-one boundary
is included, rather than excluded to make the irreducibility statement
uniform.

<!-- catalogue-counts:start -->
The fresh generated catalogue was checked against the saved baseline.

| Galois status | Before | After |
| --- | ---: | ---: |
| Proved | 683 | 694 |
| Partial | 114 | 114 |
| Not determined | 28 | 27 |
| Open | 8 | 8 |
| Not applicable | 5 | 5 |
| Claimed | 1 | 1 |
| **Total records** | **839** | **849** |

The ten added IDs are exactly the manifest additions. The sole status change among existing IDs is `krawtchouk-fixed-cutoff-coordinate-powers`, from `Not determined` to `Proved`. All 114 original Partial rows retain both their original factorization status and their Partial Galois status.
<!-- catalogue-counts:end -->

The new records are:

| Complete record | Exact range |
| --- | --- |
| Laguerre under every rational shape | Degree `n>=6`, every nonnegative real spectral shift, every input power, every nonconstant rational shape |
| Jacobi under every rational moving shape | Degree `n>=4`, every endpoint power, fixed first shape outside the stated finite excluded band |
| Jacobi singular endpoints | Fixed first shape `-s`, exact zero factor, moving degree `m=n-s>=4` or `m=0`, every rational moving shape |
| Generalized Bessel under every rational shape | Degree `n>=6`, every nonzero scale and coordinate power, every nonconstant rational shape |
| Complete bipartite Ihara subdivisions | Every `K_{a,b}[ell]`, `a,b>=2`, `ell>=1` |
| Equal-length theta Ihara polynomials | Every `Theta(k,ell)`, `k>=2`, `ell>=1` |
| Equal-length cycle-bouquet Ihara polynomials | Every number of cycles `r>=1` and common length `ell>=1` |
| Dyadic Daubechies polynomials | Every degree `n=2^a`, `a>=0` |
| Dyadic reciprocal Daubechies filters | Every corresponding degree `2n=2^(a+1)` |
| Saturated Krawtchouk at every shift | Every `n>=2`, complex shift, spectral power and both displayed parameter-power conventions |

All three graph scopes also allow arbitrary pendant forests. The common
rational-parameter genus method has its own chapter and is not counted as
an extra named-polynomial record. The four orthogonal-polynomial records
are distributed among three family chapters; no combined three-family page
is introduced.

## 2. Arbitrary rational moving shapes

Write
\[
W_{d,n}=C_d^n\rtimes S_n.
\]
The proof proceeds by excluding **every proper intermediate field of
genus zero** in the geometric splitting extension. Excluding only normal
or Galois intermediate fields would not justify the conclusion: the
intersection with an arbitrary rational parameter extension need not be
Galois. This point is explicit in the argument.

In the main colored-cycle criterion, two disjoint collections of branch
inertia representatives each generate the full group. The index sum of
each collection on any nontrivial coset action is at least the coset degree
minus one. Remaining inertia gives a positive contribution, and
Riemann--Hurwitz makes every proper intermediate field have genus at least
one. Lüroth's theorem then rules out a nontrivial intersection with
\(\mathbb C(t)\) after any nonconstant rational substitution. The proof
also treats the variant with three private one-block rotations and the
specified projected cycles. The Jacobi application uses its additional
endpoint branch information to include degrees four and five.

### 2.1. Laguerre: all nonnegative shifts

For every
\[
n\ge6,\quad d\ge1,\quad c\in\mathbb C^\times,
\quad B\in\mathbb R_{\ge0},\quad
R(t)\in\mathbb C(t)\setminus\mathbb C,
\]
\[
L_n^{R(t)}(B+cX^d)
\]
is irreducible over \(\mathbb C(t)\), with exact geometric group
\(W_{d,n}\).

At \(B=0\), the finite Laguerre branches give the required pure colored
cycles. For \(B>0\), the identity
\[
n!L_n^\alpha(B)=C_n(\alpha+n;B)
\]
uses the monic Charlier normalization. Positive Poisson orthogonality gives
\(n\) distinct real parameter zeros. The Charlier difference equation
excludes adjacent integral zeros. At least three zeros consequently lie
away from the Laguerre collision fibers and give private unit rotations.
This verifies the stronger local input; projection of inertia onto the
blocks alone would not have sufficed.

The bound \(n\ge6\) is necessary for a uniform assertion of this form.
For \(n=5\), the substitution
\[
R(t)=-2+\frac{30}{t^2-15}
\]
makes the relevant discriminant squareclass
\(15(R+2)(R+4)\) a square:
\[
15(R+2)(R+4)=\left(\frac{30t}{t^2-15}\right)^2.
\]
Thus the group cannot remain \(S_5\) in the unpowered case. The theorem
makes no assertion for negative real spectral shifts or arbitrary
polynomial spectral maps.

### 2.2. Jacobi: all rational moving shapes in the stated fixed-shape range

For every
\[
n\ge4,\qquad
\alpha\in\mathbb C\setminus\{-1,-2,\ldots,2-2n\},
\qquad c\ne0,\quad d\ge1,
\]
and every nonconstant \(R(t)\in\mathbb C(t)\),
\[
P_n^{(\alpha,R(t))}(1-2cX^d)
\]
is irreducible, with exact geometric group \(W_{d,n}\).

The terminating hypergeometric expression makes the pole clusters
explicit. The remaining finite roots at these fibers are nonzero and
simple. This is checked from the differential equation, including the
possible root at the other endpoint; overlooking the latter would give
an incorrect fixed-shape range. Orienting the inertia generator by its
inverse when necessary gives a unit color on each pole cycle.

For a singular endpoint \(\alpha=-s\), \(1\le s\le n\), put
\(m=n-s\). The coefficientwise identity gives the **exact** factorization
\[
P_n^{(-s,R(t))}(1-2cX^d)
=\lambda(t)X^{ds}P_m^{(s,R(t))}(1-2cX^d),
\]
where
\[
\lambda(t)=(-c)^s\frac{m!}{n!}(R(t)+m+1)_s\ne0.
\]
For \(m\ge4\), the moving factor is irreducible with group
\(W_{d,m}\); zero is fixed and has exactly multiplicity \(ds\).
For \(m=0\), the entire polynomial is a nonzero scalar multiple of
\(X^{nd}\), and its group is trivial. The cases \(m=1,2,3\) and other
excluded regular shapes are not silently included.

The Jacobi threshold is also sharp uniformly. At \(n=3\), \(\alpha=0\),
the rational substitution
\[
R(t)=-2+\frac{9}{2t^2-3}
\]
makes the discriminant squareclass
\(\tfrac32(R+2)(R+5)\) equal to
\((9t/(2t^2-3))^2\), so the group cannot be \(S_3\).

### 2.3. Generalized Bessel transfer and arithmetic groups

With
\[
y_n(Y;a,b)=\sum_{j=0}^n\binom nj(n+a-1)_j(Y/b)^j,
\]
the exact reversal identity is
\[
y_n(Y;a,b)=(-1)^nn!(Y/b)^nL_n^{1-2n-a}(b/Y).
\]
For every \(n\ge6\), \(b,c\ne0\), \(d\ge1\), and nonconstant
rational \(R(t)\), reversing \(X\) therefore identifies the roots and
splitting field of \(y_n(cX^d;R(t),b)\) with a covered unshifted
Laguerre polynomial. Its exact geometric group is \(W_{d,n}\).

For all three families, let \(k\subseteq\mathbb C\) contain **every
fixed parameter and every coefficient of \(R(t)\)**. The exact constant
field is \(k(\zeta_d)\). The arithmetic action is
\[
(i,h)\longmapsto(\sigma(i),uh+v_i),
\]
with independent \(v\in(\mathbb Z/d\mathbb Z)^n\),
\(\sigma\in S_n\), and
\(u\in\operatorname{Gal}(k(\zeta_d)/k)\). For the singular Jacobi
moving factor, replace \(n\) by \(m\). When all fixed data are rational,
the arithmetic group over \(\mathbb Q(t)\) is
\[
C_d^n\rtimes\bigl(S_n\times(\mathbb Z/d\mathbb Z)^\times\bigr),
\qquad |G|=d^n n!\varphi(d).
\]
The trivial singular residual has constants \(k\), not an artificially
adjoined cyclotomic field.

Hajir--Wong, *Specializations of one-parameter families of polynomials*,
Lemma 14 and Proposition 5(a), already imply the unpowered arbitrary
rational Laguerre substitution result via Lüroth's theorem. Their work is
an explicit antecedent of the genus approach. The present proofs give the
colored wreath-action criterion, the stated shifted and powered scopes,
and their exact arithmetic constants. They make no historical-priority
claim.

Proof chapters:
[rational-shape method](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/rational-shape-genus.html),
[Laguerre](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/laguerre-all-rational-shapes.html),
[Jacobi](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/jacobi-all-rational-shapes.html),
[Bessel](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/bessel-all-rational-shapes.html).

## 3. Daubechies: every dyadic degree and every reciprocal filter

For
\[
D_n(X)=\sum_{j=0}^n\binom{n+j}{j}X^j,
\qquad n=2^a,\quad a\ge0,
\]
the exact group is \(S_n\). All-index irreducibility is credited to
Khanduja--Khassa--Laishram through their binomial-truncation theorem, not
claimed as a new result. The identity
\[
D_n(X)=(1-X)^nT_n\!\left(\frac{X}{1-X}\right),
\quad
T_n(U)=\sum_{j=0}^n\binom{2n+1}{j}U^j
\]
also completes the arithmetic binomial-truncation line with degree
\(n=2^a\) and upper index \(2n+1\). Neither excluded fractional-linear
value is a root, so the splitting fields and permutation actions agree.

At two, the reciprocal polynomial translated by one has Newton polygon
vertices \((0,1),(n-1,0),(n,0)\). The resulting tame \((n-1)\)-cycle
makes the transitive group primitive. The discriminant excludes alternating
subgroups. Jones's classification of primitive groups containing a cycle
fixing one point leaves affine and projective alternatives; both are
excluded. In the projective case a second odd-prime inertia element has
two unequal nontrivial cycles. The necessary primes are supplied by
Nagura's theorem for the unbounded range and explicit checks at the small
boundary degrees. The affine parity argument and the degrees one, two
and four are handled separately.

The reciprocal filters
\[
W_n(Z)=Z^nD_n\!\left(\frac{2-Z-Z^{-1}}4\right)
\]
are irreducible of degree \(2n\), with exact group
\(C_2^n\rtimes S_n\). The proof does not assume independence of their
quadratic radicals. At a place above two the radical valuations are
\((0,1,\ldots,1)\); all conjugate places give \(J-I\), which is
invertible over \(\mathbb F_2\) for even \(n\). This proves full
squareclass rank. The degree-one seed gives the separate quadratic
\(Z^2-4Z+1\).

Combining this theorem with the existing independently checked odd-prime-
power Daubechies theorem completes every prime-power degree. It does not
settle Dilcher--Ulas's unrestricted all-degree group conjecture.

Full proof:
[dyadic Daubechies and filters](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/daubechies-dyadic-degrees.html).

## 4. Ihara subdivision families: complete factors and arithmetic actions

The subdivision identity is proved directly for the nonbacktracking
matrix:
\[
H_{G[\ell]}(X)=H_G(X^\ell).
\]
Together with the incidence-matrix determinant calculation it gives, for
\(A=a-1\), \(B=b-1\), \(n=2\ell\),
\[
H_{K_{a,b}[\ell]}(X)
=(X^n-1)^{AB}(X^n+A)^B(X^n+B)^A(X^n-AB).
\]
This displayed product is a block decomposition; the chapter then gives
**every irreducible rational factor** as an explicit finite orbit product.
It evaluates the radical relations rather than leaving an unknown Kummer
rank in a splitting field.

For positive rational radicands \(a_1,\ldots,a_r\), with \(n\mid N\),
the relation test in
\(\mathbb Q(\zeta_N,a_1^{1/n},\ldots,a_r^{1/n})\)
uses only the prime valuations of the \(a_i\) and divisibility of
fundamental quadratic discriminants by \(N\). For odd \(n\), every
relation is a rational \(n\)-th power. For even \(n\), the only extra
possibilities arise from quadratic subfields of the cyclotomic field.
Kronecker characters give the corresponding exact root actions. This is
an application of classical Kummer duality and the quadratic-conductor
criterion, with the positive-rational relation calculation proved in the
chapter.

The bipartite splitting field is
\[
\mathbb Q(\zeta_n,\zeta_{2n}A^{1/n},\zeta_{2n}B^{1/n}).
\]
The action is the explicit image of the computed congruence group. The
possible central kernel of order two is tested, rather than presumed
trivial. Coincident negative blocks when \(A=B\), and the coincident
positive/unit blocks when \(A=B=1\), have their multiplicities combined.
For example, the cycle boundary gives
\((X^{4\ell}-1)^2\) and group
\((\mathbb Z/4\ell\mathbb Z)^\times\).

For the other two families,
\[
H_{\Theta(k,\ell)}(X)
=(X^{2\ell}-(k-1)^2)(X^{2\ell}-1)^{k-1},
\]
\[
H_{\mathcal B(r,\ell)}(X)
=(X^\ell-(2r-1))(X^\ell-1)^r(X^\ell+1)^{r-1}.
\]
Write the positive nonunit parameter as \(c=b^h\), with \(h\) the gcd
of its prime exponents, put \(g=\gcd(\ell,h)\) and \(d=\ell/g\).
The splitting field is \(\mathbb Q(\zeta_{2\ell},b^{1/d})\). The
full affine action has one quadratic compatibility condition exactly when
\(d\) is even and the fundamental discriminant of \(\mathbb Q(\sqrt b)\)
divides \(2\ell\); otherwise it is unrestricted. The formulas include
the cycle boundaries \(k=2\) and \(r=1\), which have separate
cyclotomic fields. Pendant forests add only the prescribed zero roots to
the Hashimoto polynomial and leave the splitting field unchanged.

Thus every irreducible factor, multiplicity, splitting field and full
automorphism action is determined throughout these three infinite graph
scopes. The general all-graph Ihara record remains Partial.

Full proof:
[Ihara subdivisions, theta graphs and bouquets](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/ihara-subdivision-groups.html).

## 5. Krawtchouk: every saturated shift and the whole fixed-cutoff row

Use the saturated monic normalization
\[
Q_n(Y,p)=n!\sum_{j=0}^n\frac{(-p)^{n-j}}{j!}Y^{\underline j}.
\]
For all \(n\ge2\), \(A,D\ne0\), \(B\in\mathbb C\), and positive
\(d,b\), the polynomials \(Q_n(AX^d+B,p(t))\) are irreducible for
both
\[
p(t)=Dt^b,\qquad p(t)=\frac{Dt^b}{Dt^b-1}.
\]
Put
\[
G_J=\{(v,\sigma)\in(\mathbb Z/d\mathbb Z)^n\rtimes S_n:
                 \textstyle\sum_i v_i\equiv0\pmod J\}.
\]
For a nongrid shift \(B\notin\{0,\ldots,n\}\), the exact group is
\(G_1=W_{d,n}\). At a grid shift \(B=j\), it is
\[
G_{\gcd(d,j,b(n-j))}\quad\hbox{for the direct convention},
\]
and
\[
G_{\gcd(d,n,b(n-j))}\quad\hbox{for the transformed convention}.
\]
The arithmetic table specifies exact constants and the action of every
constant-field automorphism; it does not assert that the arithmetic group
always splits as a direct semilinear product.

The new argument excludes square and cube **twists** in the relevant root
field, by trace values and pole bounds. It does not make the stronger and
unneeded assertion that every specialized square or cube fiber is
impossible. This removes the previous prime-to-six, small-degree and
separate squarefree-discriminant restrictions. The seed symmetric-group
and norm-index framework retain their prior Atlas attribution.

For the original fixed-cutoff family
\[
K_n(AX^d+B;t^b,N),\qquad N\ge n\ge1,
\]
the already proved strict-cutoff theorem covers \(N>n\ge2\), while the
new theorem supplies \(N=n\ge2\). At strict cutoff the index is
\(\gcd(d,bn)\) for \(B=0\), \(\gcd(d,n)\) for \(B=N\), and
one otherwise. The published chapter reproduces the precise input and
checks its hypotheses, rather than treating it as a new result.

At \(n=1\), \(B\ne0\), the group is \(C_d\). At \(n=1\),
\(B=0\), set \(g=\gcd(d,b)\). Over \(\mathbb C(t)\), the whole
polynomial has exactly \(g\) irreducible factors of degree \(d/g\),
with one common splitting field and group \(C_{d/g}\). Taking an
independent product of \(g\) cyclic groups would be wrong. The chapter
also gives the exact factorization over arbitrary allowed smaller
constant fields and the exact arithmetic action. This closes the entire
original row. It does not complete arbitrary complex-shape Meixner or
Meixner--Pollaczek families.

Full proof:
[all saturated shifts and the fixed-cutoff completion](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/saturated-krawtchouk-all-shifts.html).

## 6. Verification and independent review

The unbounded conclusions are proved in the text. Finite computations
check identities, local models, boundary cases and explicit finite proof
components; they are not extrapolated into universal group assertions.

The repository includes five exact verification programs and a runner
that executes them in a temporary directory:

```sh
python -m pip install -r scripts/partial_completions_20261214/requirements.txt
python -B scripts/partial_completions_20261214/run_checks.py
```

The checked components include:

- Colored-cycle generation, Laguerre special fibers, Charlier/Bessel
  identities, Jacobi pole-fiber simplicity, singular scalar factors and
  the degree-five Laguerre obstruction. The threshold extension for
  Jacobi has a separate written branch-index argument, 36 generating and
  normal-generation checks, 35 endpoint-fiber checks, and the cubic
  discriminant counterexample.
- Krawtchouk defining identities and norm pullbacks, 1,044,000 elementary
  intersection-index gcd comparisons, and exact private-place
  certificates in degrees two, three and four. The degree-four integer
  Bezout identity is checked by plain coefficient convolution as well as
  symbolic arithmetic.
- Daubechies coefficient, valuation and Newton-polygon checks in dyadic
  degrees two through 256; independent discriminants and filter
  factorizations in degrees one, two, four, eight and sixteen.
- Sixty-nine graph-built nonbacktracking determinants, 600 bipartite
  orbit-factor comparisons, 264 theta/bouquet comparisons and fourteen
  splitting-field degrees constructed independently by primitive
  elements. These include a nontrivial bipartite action kernel.

All five programs passed in the recorded run. The mathematical reviews
separately checked the proper-intermediate-field requirement, purity of
local rotations, both endpoint singularity calculations, the exceptional
primitive-group exclusions, the dyadic small cases, the filter
squareclass argument, and the graph radical relations and action kernel.
No conjectural discriminant independence or finite-group extrapolation
is used.

The 114-row JSON and CSV audit preserves every original ID, original
factor status and original Galois status, supplies a row-specific statement
of the remaining question, and links applicable new complete subscopes.
The JSON retains the full supplied scope text and its baseline SHA-256.
The audit also compares every generated catalogue ID against the saved
839-row baseline, so newly added scopes cannot be counted as promotions
of the old Partial rows.

## 7. Primary sources and provenance

Classical and previously published inputs are explicitly credited in each
proof. Primary sources inspected for these arguments include:

- F. Hajir and S. Wong, *Specializations of one-parameter families of
  polynomials*, Annales de l'Institut Fourier **56** (2006), 1127–1163,
  especially Lemma 14 and Proposition 5(a).
  [Primary article](https://doi.org/10.5802/aif.2208).
- NIST DLMF, §§18.5, 18.8, 18.19 and 18.22: classical hypergeometric
  formulas, differential and difference equations, and Charlier
  orthogonality. [Official reference](https://dlmf.nist.gov/18).
- R. Koekoek and R. F. Swarttouw, *The Askey-scheme of hypergeometric
  orthogonal polynomials and its q-analogue*, Report 98-17 (1998),
  especially §1.10 for Krawtchouk.
  [Authors' report](https://tudelft.roelofkoekoek.nl/documents/as98.pdf).
- S. K. Khanduja, R. Khassa and S. Laishram, *Some irreducibility results
  for truncated binomial expansions*, Journal of Number Theory **131**
  (2011), 300–308, Theorem 1.1 and the shifted coefficient identity.
  [Authors' text](https://arxiv.org/pdf/1306.0758).
- G. A. Jones, *Primitive permutation groups containing a cycle*, Bulletin
  of the Australian Mathematical Society **89** (2014), 159–165,
  Theorem 1.2(2). This input uses the classification of finite simple
  groups. [Author's text](https://arxiv.org/pdf/1209.5169).
- J. Nagura, *On the interval containing at least one prime number*,
  Proceedings of the Japan Academy **28** (1952), 177–181, theorem on
  printed page 180. [Primary article](https://doi.org/10.3792/pja/1195570997).
- K. Dilcher and M. Ulas, *Arithmetic properties of polynomial solutions
  of the Diophantine equation P(x)x^(n+1)+Q(x)(x+1)^(n+1)=1*, Periodica
  Mathematica Hungarica **84** (2022), 89–118, Theorem 5.1 and Conjecture
  9.1. [Primary article](https://doi.org/10.1007/s10998-020-00376-5).
- H. W. Lenstra, *Galois Groups of Radical Extensions*, Theorem 1.1:
  Kummer duality. [Author's text](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf).
- B. Conrad, *Quadratic characters associated to quadratic fields*,
  Lemma 1.1 and Theorem 3.4: quadratic conductor and character action.
  [Author's notes](https://math.stanford.edu/~conrad/248APage/handouts/quadchar.pdf).
- D. Foata and D. Zeilberger, *A combinatorial proof of Bass's evaluations
  of the Ihara--Selberg zeta function for graphs*, Transactions of the
  American Mathematical Society **351** (1999), 2257–2274.
  [Primary article](https://doi.org/10.1090/S0002-9947-99-02234-5).
- J. S. Milne, *Fields and Galois Theory*, Chapter 5: norms, traces and
  Kummer theory. [Author's notes](https://www.jmilne.org/math/CourseNotes/FT.pdf).

Earlier Atlas strict-cutoff Krawtchouk and odd-prime-power Daubechies
results are identified as prior inputs, with their separate proofs and
attributions retained. The present additions are research deductions
proved in the accompanying chapters, without a claim of historical
priority. No broader source claim is promoted merely because a complete
subscope has been added.

## Audit files

[Complete JSON scope audit](scope_audit/partial-scope-audit-2026-12-14.json) and [CSV scope audit](scope_audit/partial-scope-audit-2026-12-14.csv) preserve all 114 original records and link the exact completed subfamilies.
