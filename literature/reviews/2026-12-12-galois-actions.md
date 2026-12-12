# Galois actions by polynomial family

The comparison starts from [407ad84](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/407ad84bc6797a417325f6e11dce5ca79e770cc5).
Eight research manuscripts dated 12 December 2026 supply the main arguments.
The edition updates 27 earlier records and introduces 12. It presents 19
chapters from those manuscripts and eight supplementary applications. The
[family directory](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/proofs.html)
and the catalogue share one set of subject headings.

These are research proofs. The review concerned mathematical scope, proof
steps, earlier inputs, citations and exact computations. It carries no claim of
independent peer review, machine-checked proofs or historical priority. A
group here means a permutation action on distinct roots over the indicated
field. Multiplicity and the factorization of reducible members are recorded
separately.

## What changed

| Input article | Main question | How to read the proofs |
|---|---|---|
| [Hermite Wronskians](../manuscripts/2026-12-12-galois-actions/Wronskian_Hermite.tex) | Signed action on the roots of a two-row residual | [Diagonal and first two rows](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/hermite-wronskian-signed-groups.html), [rows three to six](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/hermite-wronskian-rows-three-six.html), [rectangles with a side two](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/painleve-two-sided-rectangles.html) |
| [Multiple Hermite](../manuscripts/2026-12-12-galois-actions/Multiple_Hermite.tex) | Geometric and arithmetic groups for independent centers | [Base and rational substitutions](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/multiple-hermite-rational-actions.html) |
| [Odd trinomials](../manuscripts/2026-12-12-galois-actions/Trinomials_of_odd_degree.tex) | Irreducibility under powers, prime degree and lift compatibility | [Trinomials](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/odd-trinomial-power-groups.html), [prime-power necklaces](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/necklace-odd-prime-power-actions.html) |
| [Integral Laguerre](../manuscripts/2026-12-12-galois-actions/Integral_Laguerre.tex) | All powers, including reduced and reducible cases | [Laguerre](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/integral-laguerre-power-actions.html), [matching and rook applications](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/collections/matchings.html) |
| [Jacobi and Zernike](../manuscripts/2026-12-12-galois-actions/Jacobi_Zernike.tex) | Endpoint actions and the extra odd Legendre factor | [Jacobi](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/jacobi-endpoint-power-actions.html), [Legendre](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/legendre-joint-power-actions.html), [Zernike](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/zernike-radial-power-actions.html) |
| [Lucas and Stern](../manuscripts/2026-12-12-galois-actions/Lucas_Galois.tex) | Joint actions on primitive blocks | [Lucas and Stern](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/collections/lucas-stern.html), [shared calculation](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/lucas-relative-fields.html), [norms](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/collections/real-norms.html), [trace pullbacks](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/collections/trace-pullbacks.html), [integral resolvents](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/collections/sparse-resolvents.html) |
| [Monomial symmetric](../manuscripts/2026-12-12-galois-actions/Monomial_symmetric.tex) | Group on one coordinate of every residual shape | [Independent coordinate powers](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/monomial-symmetric-independent-groups.html) |
| [Symmetric functions](../manuscripts/2026-12-12-galois-actions/Symmetric_powers.tex) | Generic Hall–Littlewood, Jack and Macdonald actions | [Three individual guides](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/collections/symmetric-functions.html) use [one deformation proof](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/symmetric-independent-power-groups.html). |

Of the 27 revised scopes, ten previously had an undetermined group and
one had a partial group that is now determined. Five other scopes gain
partial group results. The 12 new records each state both conclusions in
their own range. The older results retained in the catalogue still distinguish
coefficient fields, allowed changes of variable and individual factors.

## Hermite Wronskians

Use the monic probabilists' normalization. In

$$
\frac{h_k h'_{n+1}-h'_k h_{n+1}}{n+1-k}=X^eF_{n,k}(X^2),
\qquad F_{n,k}(0)\ne 0,
$$

remove the exact power of zero before asking about transitivity. The unit
at $(2,1)$ has no nonzero roots. [Grosu and Grosu, Theorems 1–3](https://arxiv.org/pdf/2007.00065#page=2)
supply the earlier diagonal square condition and the first two short rows.
The unrestricted diagonal proof combines the Newton polygon and factor-degree
bounds with a discriminant calculation and a separate sign-kernel argument.
For even $n$ with $n+1$ a square, the product relation cuts out even sign changes.
The treatment at three uses balanced ternary expansions.

In the [exceptional row](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/hermite-wronskian-rows-three-six.html#exception-11-5)
$(11,5)$ the squared roots have degree eight and square discriminant.
The degree partitions $(3,5)$ and $(1,7)$ have no common nontrivial subset sum.
A five-cycle cannot preserve a system of blocks of size two or four. Jordan's
theorem therefore gives the alternating group. The norms of the cubic and
quintic roots modulo seven have opposite square classes. The fifteenth
Frobenius power flips an odd triple, whose conjugates generate every sign
change. Thus the degree-sixteen residual has group $C_2^8\rtimes A_8$.

The web proof separates the diagonal and first two rows from the proof of
the next four. It also spells out the two differences of conjugate relations
used in the alternating case. The general two-row and arbitrary-rectangle
entries remain partial. A staircase tail is a different partition.

For multiple Hermite polynomials, remove zero multiplicities first.
[Van Assche and Coussement, §3.4](https://arxiv.org/pdf/math/0103131#page=15)
give the Gaussian normalization. At least two independent active centers
are required. The balanced two-center exception survives in both groups.
For a fixed rational map each preimage group acts on its own fiber, and
the arithmetic lifts must agree on the common constant field. The
progression argument in the balanced case now gives the required nonsquare
directly from the prime intervals and small-length witnesses.

## Odd trinomials and necklaces

Write $P=X^n+\varepsilon X-c$ for odd $n\ge3$, $\varepsilon=\pm1$ and
$0\ne c\in\mathbb Z$. The equivalence between the irreducibility of $P$
and that of $P(X^d)$ holds for every $d\ge1$. In prime degree $p$, the
nonsquare assertion is unconditional. The conclusion $S_p$ assumes
irreducibility. The full-cycle argument uses [Jones, Theorem 1.2](https://arxiv.org/pdf/1209.5169#page=1)
and an additional local argument to exclude affine alternatives. The citation
to Cohen, Movahhedi and Salinier for the ramification criterion is Theorem 1.2.

The powers theorem uses $G=\operatorname{Gal}(P)\supseteq A_n$.
For $K=\mathbb Q(\zeta_d)$ and $F=K(\sqrt{\Delta})$, the number of
permutations is

$$
\frac{|G|\varphi(d)d^n}{\kappa J},\qquad
\kappa=[K\cap\mathbb Q(\sqrt{\Delta}):\mathbb Q],
\qquad J=\max\{j\mid d:c\in F^{\times j}\}.
$$

The sign and the sum of the rotations are constrained by the same
automorphism of $F$. The calculator assumes both base hypotheses. For
$|c|=1$, the test uses $A=1,b=0$ in $|c|=A^b$ so that every divisor
remains a candidate. At $c=-1$ it tests $\zeta_{2j}$.

For the integral necklace polynomial $P_N=\sum_{s\mid N}\mu(s)X^{N/s}$,
put $d=up^{r-1}$. Then $P_{p^r}(X^u)-c=X^{pd}-X^d-c$. The exact result
covers $p\nmid c$ and $|c|=p^b$, hence all signed prime powers. The old
smooth-exponent ternary summary now points to this larger classification.
The mixed-index level-three proof in the last section of the manuscript
already has a [dedicated chapter](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/necklace-level-three-groups.html).
The general mixed-index group question remains open.


## Integral Laguerre and rectangular families

Let $f_{n,a}=(-1)^nn!L_n^{(a)}$. For $a=-m$ and $n\ge m$ the reduction

$$
 f_{n,-m}(X^d)=X^{md}f_{n-m,m}(X^d)
$$

includes the unit at $n=m$. In the remaining negative triangle $n<m$,
the coefficients agree with the rising factorial normalization at $s=m-n$.
[Hajir, Theorem 1.1](https://arxiv.org/pdf/math/0406308#page=2) treats large
degree with a fixed rational parameter outside the negative integers.
[Nguyen-Dang's uniform manuscript](https://hexagonmath.org/pdf/2611.00087v1#page=2)
concerns large degree for all positive $s$. Neither asymptotic statement
supplies the small degrees of this all-power calculation.

In the reduced positive range, split seeds of degree at least two occur at
$(2,t^2-2)$ for $2\le t\le46$ and at $(4,5),(4,23)$. The transitive
exceptions to the alternating or symmetric alternatives in degree at least
three are $\operatorname{AGL}_1(5)$ at $(5,22)$ and
$\operatorname{PGL}_2(5)$ at $(6,3)$. The proof deals separately with the
two low degrees, the three exceptional sign rules, and the possibility of
a relation arising only over the cyclotomic compositum.

For an $n$ by $n+a$ rectangle, the same enumeration gives two formulas.

$$
\mu(K_{n,n+a};X^d)=X^{ad} f_{n,a}(X^{2d}),\qquad
R_{n,a}(X^d)=(-X^d)^nf_{n,a}(-X^{-d}).
$$

The matching polynomial uses the exponent $2d$. In the rook action the
factor $\zeta_{2d}$ adds $(z-1)/2$ to the rotation over the corresponding
cyclotomic automorphism. Both applications cover integral $0\le a\le2160$.
Unrestricted offsets remain a separate question.

## Jacobi, Legendre and Zernike

For $1\le a\le9$ use $J_{n,a}(Y)=P_n^{(0,a)}(2Y-1)$, its opposite endpoint
and the original variable. The earlier all-degree Atlas chapters give the
seed groups, including $C_3$ at $(3,4)$ and the split quadratic at $(2,6)$.
The proof uses their precise parameter ranges. [Nguyen-Dang, Theorems 1.2–1.3](https://arxiv.org/pdf/2611.35364#page=3)
give the Legendre and eventual unequal-parameter results. For the radical
extension, testing the relations over the compositum is essential. The
opposite endpoint has a further factorization at $(2,5)$ for even powers.

Order zero has its own shifted Legendre calculation. An odd-degree shift
introduces an extra binomial. The rule for the joint group includes the
intersection with the field of its roots. By [Janssen, equation (1)](https://arxiv.org/pdf/1910.07250#page=2),
the Zernike application is $X^{ad}J_{n,a}(X^{2d})$. Its note treats the
fixed origin, the unit at $n=0$, the order-zero boundary and the example
$R_6^0(X^5)$.

## Lucas, Stern, norms and trace substitutions

The quadratic trace is $A_a=X^2+aX+1$ and the recurrence has second
coefficient $-X^3$. The primitive blocks are indexed by real cyclotomic
traces. Over the joint coefficient field one must first compute the
quadratic dependencies, then the cubic classes of the depressed resolvents,
and finally the compatible signs. Multiplication of the individual block
orders can overcount the group. See also [Kappe and Warren](https://doi.org/10.1080/00029890.1989.11972158)
for the classical quartic alternatives.

The two norm statements of Theorem 10.1 are given separately, including
the coefficient-field hypothesis and the zero-trace boundary. Two
supplementary pullback notes spell out how to recover a trace from a root
before applying the relative action. In the quartic case at $F=T^2-5$,
the two rational factors share $\mathbb Q(\zeta_5)$, so the same cyclic
order-four action occurs on both. The integral quartic resolvent test is
supplementary to the sharper earlier classification.

The ordinary Stern notes keep the binary recurrence explicit. The
alternating octal families use the Lucas action at $a=-1$. A separate
deduction treats all words of period at most four using the earlier
factorizations and the new joint action. Neither result is a classification
at arbitrary composite indices.

### Additional corollary for Stern polynomials

[Corollary 9.2](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/stern-lucas-wreath-groups.html#prime-norm-test)
is an addition to the web edition. The [TeX fragment](../manuscripts/2026-12-12-galois-actions/lucas-norm-addendum.tex)
is separate from Article 6. For every prime $p>3$ outside $p\equiv1\pmod{112}$,

$$
\operatorname{Gal}_{\mathbb Q} S_{(8^p+1)/9}
=\operatorname{Gal}_{\mathbb Q} U_p^{(-1)}
=S_4\wr C_{(p-1)/2}.
$$

The reduction modulo eight in Theorem 8.3 leaves four classes modulo 16.
A centered geometric sum evaluated in $\mathbb F_{17}$ eliminates three
of these. In the remaining class $p\equiv1\pmod{16}$, reduction modulo
29 forces $p\equiv1\pmod7$ if the norm is square. This gives the stated
modulus. The excluded class still has the exact norm test. At $p=3$ a
rational root prevents the full action. For higher prime powers the new tests
concern individual primitive blocks, with the joint action given by Theorem 1.2.

The [arithmetic check](../../scripts/galois_actions/check_lucas_norms.py)
verifies both tables, the second shape modulo five and the applicable power
classes. It also computes the integer resultants for both shapes through
odd index 1999.

## Symmetric polynomials with independent powers

Work in one coordinate over the rational function field in the others.
First remove the monomial corresponding to the last part of the partition.
For monomial symmetric polynomials divide the remaining exponent tuple
by its common divisor and absorb that divisor into the input powers.
A constant residual has no moving roots. For a nonconstant residual the
proof uses overlapping intervals of exponents to generate the permutations
and tracks the product relation separately. The earlier Laurent
irreducibility result for dominant monomial maps has a wider substitution
scope than the group statement.

For Hall–Littlewood, Jack and Macdonald polynomials the parameters are
independent. Keep the residual partition itself when computing the group.
The three application notes share the deformation and collision proof.
The staircase constraint and the rank-three reciprocal case must be tested
before assigning the unrestricted wreath product. Numerical specializations
may change the answer. For the Jack operator, the reference is
[Macdonald, Chapter VI](https://doi.org/10.1093/oso/9780198534891.001.0001),
Section 3, Example 3(e) and Section 4, Example 3. Compare
[Stanley, Theorem 3.1](https://math.mit.edu/~rstan/pubs/pubfiles/73.pdf#page=9)
and [Baker and Forrester, equation (4.3)](https://arxiv.org/pdf/math/9803146#page=7)
for the operator convention and the complement identity.

## Reproduction and checks

All 35 digests in the supplied archive manifest matched. A clean build
of each individual article supplied the section, equation and theorem
labels. The [source map](../manuscripts/2026-12-12-galois-actions/references.json)
records the article digests and which note owns each interval. In the
Laguerre source, an empty group protects the control space at the end of
line 631 from whitespace trimming. The renderer removes that group when
comparing the archive digest.

The [editorial changes](../manuscripts/2026-12-12-galois-actions/editorial.json)
are applied after slicing the original text. They include the corrected
references, explicit assumptions, cross-references and expanded applications.
The [chapter manifest](../../scripts/galois-action-chapters.json) lists the 27
published notes. No build of the website requires an external TeX engine.

```sh
python -B scripts/render-galois-actions.py
python -B scripts/galois_actions/run_checks.py --jobs 4
npm run build
npm run check
node --max-old-space-size=5120 --test scripts/*.test.mjs
python -B scripts/test_verify_live.py
```

The [verification guide](../../scripts/galois_actions/README.md) maps each
program to its proof obligation. All eleven supplied verifiers and the
calculator regressions reproduced their expected results. Additional checks
reconstructed 395 Wronskian coefficient lists, including the exceptional
discriminant and three sign changes. They also compared 41,156 trinomial
characters at good primes and 196 entire cubic action tables. These tests
check finite inputs and implementations. The proofs of the infinite ranges
are in the family chapters.
