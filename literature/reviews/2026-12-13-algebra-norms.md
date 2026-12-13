# Missing algebra norms and all-characteristic spectral constructions

13 December 2026 · Mathematical review and exact scope

This continuation follows the [classical-omissions review](2026-12-13-classical-omissions.md).
It compares the catalogue at commit
`50f809f820c61c54213dce70d1c6a295ca4e0a66` with three fundamental constructions
from associative, exceptional Jordan, and composition algebras. The full
generic algebra families were absent. Existing determinant, generic matrix,
field-extension and group-determinant cases are recognized as predecessors or
specializations, not counted again as newly discovered constructions.

The new records are generic norms and principal polynomials of separable
associative algebras; Albert norms and characteristic cubics; and octonion
norms and characteristic quadratics. Three separate family notes state their
own definitions, fields, hypotheses and proofs. A fourth note contains the
shared Albert/octonion rational-pullback argument once. Every new record has
complete irreducibility or factorization and exact Galois conclusions in its
displayed scope. This is a finite, checked expansion of the Atlas, not an
exhaustive census of all important polynomials.

## 1. The complete associative theorem

Let $k$ be any field and let

$$
A=\prod_{i=1}^s A_i,\qquad Z(A_i)=E_i,\quad [E_i:k]=e_i,
\quad \dim_{E_i}A_i=d_i^2
$$

be a nonzero finite-dimensional separable associative algebra with identity.
Each center extension is finite separable, and every component is central
simple over its center. All nonsplit and division forms are included.
For the full generic element $a=\sum x_jv_j$, set $K=k(\mathbf x)$ and

$$
P_i(T)=N_{E_i/k}\bigl(\operatorname{rch}_{A_i/E_i}(T,a_i)\bigr),
\qquad
N_i=N_{E_i/k}\bigl(\operatorname{Nrd}_{A_i/E_i}(a_i)\bigr).
$$

The complete irreducible factors over $k$ are $P_i$ and $N_i$, each of
degree $e_i d_i$. Consequently the principal polynomial

$$
P_A(T)=\prod_iP_i(T)=N_A(T1-a),\qquad N_A=\prod_iN_i,
$$

and the multivariate norm are irreducible exactly when $A$ is simple.
The generic minimal polynomial is exactly $P_A$, without repetitions.
The left regular representation instead gives

$$
\det(TI-L_a)=\prod_i P_i(T)^{d_i},\qquad
\det(L_a)=\prod_iN_i^{d_i}.
$$

These latter polynomials are irreducible exactly when $A$ is a field.

Let $C$ be the compositum of the normal closures of all $E_i/k$, let
$\Gamma=\operatorname{Gal}(C/k)$, and let
$\Omega_i=\operatorname{Hom}_k(E_i,C)$. The exact groups are

$$
G_{\mathrm{geom}}=\prod_i\prod_{\sigma\in\Omega_i}S_{d_i},
\qquad
G_{\mathrm{arith}}=
\left(\prod_i\prod_{\sigma\in\Omega_i}S_{d_i}\right)\rtimes\Gamma.
$$

The action of $\Gamma$ is the natural permutation of the center-embedding
blocks. The splitting field's exact algebraic constants are $C$.
In particular every central simple algebra of degree $d$, whether split or
division, has regular generic reduced-characteristic group $S_d$.
A field required to split the algebra need not occur in the root field's
constants.

### Proof mechanism

Over an algebraic closure, a linear change of independent coordinates makes
the generic element a collection of independent generic matrix blocks.
Each determinant is absolutely irreducible. A companion specialization gives
the generic monic polynomial, whose exact group is $S_d$ in every
characteristic. Independent block covers give the direct product.

The arithmetic descent requires a further argument. The monic polynomial of
each root block has coefficients in the splitting field. Its linear trace
coefficient therefore belongs both to that field and to $C(\mathbf x)$.
The trace forms distinguish all center embeddings: after splitting they are
nonzero traces on independent matrix blocks, even when the characteristic
divides a matrix degree. Their joint stabilizer in $\Gamma$ is trivial.
Thus they recover $C(\mathbf x)$, proving $C$ is contained in the root
splitting field. The geometric group already reaches the full product upper
bound over $C$; there are no further constants. Comparing orders with the
full permutation preimage of $\Gamma$ gives the displayed arithmetic group.
The proof does not assume that an arbitrary abstract group extension splits.

The [complete proof](../../content/named-updates/2026-12-13-algebra-norms/separable-algebra-norms.html)
also determines every separable rational pullback. Its arithmetic group keeps
the compatibility over the intersection between $C$ and the inner cover's
constant field; no disjointness between those constant fields is assumed.

## 2. Albert norms and characteristic cubics

For every field $k$, let $J$ be an Albert algebra in the quadratic-Jordan
sense, with normalized cubic norm $N$. This formulation includes
characteristics two and three without dividing by either integer. For the
full generic element $u$ with 27 independent coordinates,

$$
C_J(T)=N(T1-u)
=T^3-\operatorname{Tr}_J(u)T^2+S_J(u)T-N(u).
$$

The norm is absolutely irreducible. The cubic is separable and geometrically
irreducible, and its arithmetic and geometric groups are exactly $S_3$,
with exact constants $k$, for every Albert form.

The proof uses the split norm

$$
N=abc-a n(x)-b n(y)-c n(z)+\operatorname{tr}((xy)z).
$$

As a polynomial in $a$, its leading coefficient is $bc-n(x)$, a primitive
irreducible linear polynomial in $b$. That coefficient does not divide the
constant term: specialize $x=b=0$, and the latter becomes $-c n(z)\ne0$.
Gauss's lemma proves absolute irreducibility in every characteristic.
Translation by $T1$ transfers it to the generic characteristic cubic.

The specialization $x=y=0$, $z=t1$, $a=0$, $b=1$ gives

$$
(T-c)(T^2-T-t^2).
$$

The quadratic is irreducible and separable over algebraically closed
constants with $t$ transcendental. In odd characteristic its discriminant

$$
1+4t^2
$$

has simple zeros and is not a square. In characteristic two, $T=Y+t$
changes it into $Y^2+Y+t$; an Artin–Schreier coboundary cannot have the
simple pole of $t$. The specialization supplies a transposition. A
transitive cubic group containing a transposition is $S_3$.
Descent from the split form preserves this full geometric group, and hence
introduces no extra arithmetic constants.

The [Albert note](../../content/named-updates/2026-12-13-algebra-norms/albert-norm-characteristic.html)
contains the complete proof and source comparison.

## 3. Octonion norms and characteristic quadratics

For every octonion algebra $O/k$, with its regular quadratic composition
norm $n$, take the full generic element $u$ in eight independent
coordinates. Then

$$
C_O(T)=n(T1-u)=T^2-\operatorname{tr}(u)T+n(u)
$$

is separable and geometrically irreducible, with exact regular group

$$
G_{\mathrm{arith}}=G_{\mathrm{geom}}=C_2.
$$

The multivariate norm is absolutely irreducible. In split Zorn coordinates,
using the cited source's convention, $n=ab+v\cdot w$ and the trace is $a+b$.
Gauss's lemma applies to the primitive linear expression in $a$. Translation
gives characteristic irreducibility. The trace remains nonzero in
characteristic two, so the quadratic remains separable. Every octonion form
becomes this split model over an algebraic closure, proving the result for
all forms.

The [octonion note](../../content/named-updates/2026-12-13-algebra-norms/octonion-norm-characteristic.html)
contains the full argument. It makes no claim that every fixed numerical
octonion element has an irreducible characteristic polynomial.

## 4. Complete transfer under separable rational maps

Let $R=A/B\in k(X)$ be nonconstant and separable. Its degree may be divisible
by the characteristic. Let $G$, $H$, and $D$ be the arithmetic group,
geometric group and exact constants of $A(X)-tB(X)$, and write
$\chi:G\to\operatorname{Gal}(D/k)$.

For the full generic Albert or octonion characteristic polynomial, with

$$
r=3\quad\text{or}\quad r=2,
$$

the cleared pullback $Q=B^r C_u(A/B)$ is separable and geometrically
irreducible of degree $r\deg R$. Its exact groups are

$$
G_{\mathrm{geom}}=H\wr S_r,
$$

$$
G_{\mathrm{arith}}=
\{((g_1,\ldots,g_r),\sigma)\in G^r\rtimes S_r:
\chi(g_1)=\cdots=\chi(g_r)\},
$$

and its exact constants are $D$. This is an exact transfer theorem in terms
of the specified inner rational cover, not an assertion that every rational
map itself has a symmetric group.

Independent diagonal specializations give the entire inner product $H^r$.
Applying $R$ to roots recovers the outer $S_r$-cover, giving the full
geometric wreath group. The one-root field is regular over $k(\beta)$:
translation $v=u-\beta1$ identifies it with the function field of the
geometrically integral, generically smooth norm hypersurface over $k(\beta)$.
This preserves the inner constant field, including for division forms whose
norm cone has no nonzero rational point. The common-constant upper bound has
exactly the resulting group order, proving equality and excluding extra
constants.

The [shared proof](../../content/named-updates/2026-12-13-algebra-norms/norm-rational-pullbacks.html)
is preserved once and linked from both family notes.

## 5. Central immanants and cycle weights in every characteristic

The companion continuation strengthens two existing notes rather than
creating new records for the same constructions. The central class-function
theorem, fixed nonzero alpha-permanents and fermionants, and the sparse
cycle-weight theorem now hold over every field. Ordinary irreducible-character
and monomial-character corollaries retain characteristic zero: integer
character values can vanish modulo a prime, changing the support that governs
the actual theorem.

The decisive lemma is the exact regular group $S_n$ for

$$
\prod_{i=1}^n(X-a_i)-U
$$

over $k(a_1,\ldots,a_n)(U)$, with all parameters independent, in every
characteristic. Its proof has three parts.

1. The generic monic polynomial is geometrically indecomposable. For
   $n=ab$, $a,b\ge2$, normalized decompositions $g\circ h$, with $h$ monic
   and $h(0)=0$, have at most $a+b-1<n$ parameters. The closure of each
   composition image is proper. Lüroth's theorem and the unique pole of a
   polynomial map then give primitive geometric monodromy.
2. In the full coefficient space of degree at most $n$, the conditions
   $f'(t)=f^{[2]}(t)=0$ have codimension two at fixed $t$. The conditions
   $f'(s)=f'(t)=0$, $f(s)=f(t)$ have codimension three for $s\ne t$,
   by the two-point jet interpolation isomorphism. The parameter incidences
   have proper projected closures. Scaling transfers the conclusion to
   monic polynomials. Here $f^{[2]}$ is the second Hasse derivative, so the
   argument includes characteristic two.
3. A finite critical value has exactly one double root. Hensel factorization
   separates the simple roots from a separable Eisenstein quadratic. Its
   inertia is a transposition, including in characteristic two. A primitive
   group containing a transposition is $S_n$. Degrees one and two are
   handled directly.

The use of the full coefficient space before taking the monic slice is
necessary in degree three. The indecomposability step also makes the proof
apply when the characteristic divides $n$, where a global tame-pole Morse
argument cannot be used without modification.

For a nonzero class function $c:S_n\to k$, put

$$
I_c(A)=\sum_{\sigma\in S_n}c(\sigma)\prod_i a_{i,\sigma(i)},
\qquad P_c(T)=I_c(TI-A).
$$

For $n\ge3$, the matrix polynomial is absolutely irreducible exactly when
$c$ has nonidentity support. If $c(1)\ne0$ and nonidentity support occurs,
the characteristic polynomial has exact regular group $S_n$. If $c(1)=0$
and $m$ is the minimum moved support of a supported permutation, its degree
is $D=n-m$: it has exact regular group $S_D$ for $D>0$, and is a nonzero
coefficient-field unit for $D=0$. Identity-only support and the two-letter
exceptions are completely classified. For nonzero identity coefficient,
minimal cycle systems give the preceding polynomial lemma on coherent
root labels; algebraic étale paths in the constant diagonal stratum supply
the coherence in positive characteristic. For zero identity coefficient, an
explicit Lagrange interpolation section gives all $D+1$ coefficients
independently.

All nonconstant separable rational spectral substitutions retain the complete
inner wreath and common-constant arithmetic classification. The sparse
cycle-weight theorem requires normalized one-cycle weight $\gamma_1=1$ and
an independent diagonal coordinate at every vertex; its complete factors are indexed by active-cycle components, and
each component has its full symmetric spectral group.

### An inseparable forced numerator

The cycle-count polynomial has the exact factorization
$\operatorname{per}_U(A)=U C_A(U)$. Under $R=A_0/B_0$, the unreduced pullback
therefore has factors $A_0$ and the cleared residual. Separability of $R$
does not imply that the numerator has only separable irreducible factors.

Let $L/K$ be the residual splitting field, with exact constants $C_R$, and
let $C_0$ be the full splitting field of $A_0$ over $k$, allowing inseparability.
Write $C_{0,s}$ for its maximal separable subfield and
$F=C_R\cap C_0=C_R\cap C_{0,s}$. The exact full splitting field, constants,
maximal separable subfield and purely inseparable degree are

$$
LC_0,\qquad C_RC_0,\qquad LC_{0,s},
\qquad [C_0:C_{0,s}],
$$

respectively. The distinct-root automorphism group is exactly

$$
\operatorname{Gal}(L/K)
\times_{\operatorname{Gal}(F/k)}
\operatorname{Aut}_k(C_0).
$$

The full extension is Galois precisely when $C_0/k$ is separable. This
condition concerns the splitting field, not squarefreeness of a displayed
polynomial. Regular base change and normality prove the formula; the
purely inseparable step is not mislabeled as a Galois extension.

The full proofs are in the revised
[immanant note](../../content/named-updates/2026-12-13-classical-omissions/immanant-groups.html)
and [alpha-permanent note](../../content/named-updates/2026-12-13-classical-omissions/alpha-permanent-fermionant-groups.html).

## 6. Historical sources and originality

- J. Dieudonné, *Sur le polynôme principal d'une Algèbre*, **Archiv der
  Mathematik 8** (1957), 81–84,
  [DOI 10.1007/BF01900429](https://doi.org/10.1007/BF01900429).
  Publisher metadata was checked. The full article was unavailable; the
  associative irreducibility attribution is verified through Jacobson's
  explicit statement on printed page 33.
- N. Jacobson, *Generic norm of an algebra*, **Osaka Mathematical Journal 15**
  (1963), 25–50, [original paper](https://ir.library.osaka-u.ac.jp/repo/ouka/all/8311/omj15_01_03.pdf),
  [DOI 10.18910/8311](https://doi.org/10.18910/8311). Section 1 defines the
  generic minimum polynomial, trace and norm; Section 2, Lemma 1 relates
  principal-polynomial and norm factors; Section 2, p.33 credits Dieudonné;
  Section 4, Theorem 7 is the historical Jordan irreducibility theorem.
  The ordinary-Jordan conventions from Section 3 exclude characteristic two;
  they are not used to infer the present characteristic-two statements.
- S. Garibaldi, H. P. Petersson and M. L. Racine, *Albert algebras over
  $\mathbb Z$ and other rings*, **Forum of Mathematics, Sigma 11** (2023),
  e18, [DOI 10.1017/fms.2023.7](https://doi.org/10.1017/fms.2023.7).
  The all-characteristic definitions and identities were checked directly:
  Section 4, Lemma 4.2 and Proposition 4.3; Example 6.6 and equation (6.11);
  Definitions 7.1–7.2; Section 10, equation (10.1) and Proposition 10.1.

- W.-D. Geyer's Appendix to M. Jarden and A. Razon, *Skolem Density
  Problems over Large Galois Extensions of Global Fields*, **Contemporary
  Mathematics 270** (2000), 213–235. The
  [author manuscript](https://www.cs.tau.ac.il/~jarden/Articles/paper74.pdf),
  dated 24 June 2006, was inspected at Definition 4.1 and Proposition 4.2;
  the [author bibliography](https://www.tau.ac.il/~jarden/Articles/) confirms
  the published record. It supplies the Hasse-derivative and local
  transposition mechanism. Its global theorem assumes tame poles; the
  indecomposability argument above addresses degrees divisible by the
  characteristic.

The algebraic constructions and historical irreducibility are classical.
The complete arithmetic and pullback deductions are proved explicitly in this
edition; no historical-priority claim is made. A missing catalogue entry or
an unsuccessful literature query cannot establish novelty.

## 7. Verification and organization

The final integration preserves the concurrent catalogue review at commit
`8a672bd3868d9ac9593318a90d47a9fbdff7562b`. The combined build contains 790
catalogue records, 949 proof chapters, 286 family guides and 162 selected
results. The site check passed for all 1,601 generated pages, 80,207 local
links/assets, 15,636 external URL references, citation keys and rendered
mathematics. The complete JavaScript regression suite passed all 105 tests,
with no failures, skips or cancellations. All ten isolated exact certificate
suites also passed. These are build, regression and computational checks;
the general mathematical assertions are established by the written proofs.

Independent review checked all native and pullback arguments, including
degree-one matrix blocks, overlapping center normal closures, nonsplit forms,
imperfect fields, characteristic-two separability, and the intersection
condition in the associative arithmetic group.

The new certificate script checks 23 exact identities over the integers and
in small characteristics: Zorn norm multiplicativity, trace reassociation,
the two characteristic identities, the Albert transposition section and its
discriminant, and smoothness witnesses. These finite identities support the
written proofs and do not replace them. The script is included in the
isolated classical-omissions runner, so both validation and publication
workflows retain it without workspace-specific paths.

The arbitrary-degree associative classification receives a whole-family
highlight. The Albert and octonion families have their own complete guides
and the shared method, preserving the concurrent editorial choice to avoid
separate first-glance cards for small native degrees. All three have one
related-family collection home.

Support from the Morningside Center of Mathematics, Chinese Academy of
Sciences, is acknowledged.
