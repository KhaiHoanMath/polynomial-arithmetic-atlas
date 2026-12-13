# Independent review of algebra norms and rational pullbacks

13 December 2026 · Reviewed source baseline: commit
06e90f10eba1bcbb95a2dd0412c652c9572027e2

## Verdict and scope

The three native algebra-family theorems survive this independent review in
their stated scopes. No restriction to characteristic zero, split algebras,
perfect fields, or tame rational maps is needed. The arguments concern the
**full generic element**, whose coordinates are algebraically independent.
They do not classify the characteristic polynomials of all numerical
elements.

The rational-pullback statements are correct **transfer theorems**. They
determine the outer construction once the inner rational map's arithmetic
group, geometric group, and constant field are supplied. This is not an
independent evaluated classification of the monodromy of every rational
map. The HTML and JSON summaries now make that distinction explicit.

| Native family | Irreducibility or factorization | Exact generic groups and constants |
| --- | --- | --- |
| Every nonzero finite-dimensional separable associative algebra | One irreducible norm and principal-polynomial factor per simple component; absolute factors correspond to embeddings of the centers | A product of symmetric groups geometrically; the full center-embedding permutation preimage arithmetically; constants equal the compositum of the centers' normal closures |
| Every Albert form over every field | Absolutely irreducible cubic norm and separable geometrically irreducible generic characteristic cubic | Geometric and arithmetic $S_3$; constants equal the original field |
| Every octonion form over every field | Absolutely irreducible quadratic norm and separable geometrically irreducible generic characteristic quadratic | Geometric and arithmetic $C_2$; constants equal the original field |

The review covers the four proof chapters and their four JSON descriptions
in [the algebra-norm source directory](../../content/named-updates/2026-12-13-algebra-norms/).
It also compares the relevant claims in the uploaded continuation report
with the current source. Other algebra and finite-field families are outside
this review.

## 1. Associative algebras: factors and arithmetic descent

Write

$$
A=\prod_i A_i,\qquad E_i=Z(A_i),\qquad
[E_i:k]=e_i,\qquad \dim_{E_i}A_i=d_i^2.
$$

Separability is essential: each $E_i/k$ is separable, and extension to an
algebraic closure yields one full matrix block of size $d_i$ for each
embedding of $E_i$. The change from the original generic coordinates to
these matrix entries is invertible. Hence the blocks genuinely have
independent coordinates; their generic eigenvalues are not numerical
eigenvalues of a fixed element.

The determinant argument gives irreducible absolute factors, while
transitivity on the center embeddings groups them into exactly one
$k$-irreducible factor per $A_i$. Consequently the generic norm and
principal polynomial are irreducible precisely when $A$ is simple.
The degrees are $d_i$ for each absolute factor and $e_i d_i$ for the
corresponding $k$-factor.

The generic matrix group is $S_{d_i}$ in every characteristic. A companion
specialization retains degree and separability and realizes a generic monic
polynomial. Its ordered-root field has symmetric invariant fixed field, so
the specialization already has the full symmetric permutation group.
Independent matrix blocks give a direct product, by geometric integrality
of the product of their separate splitting covers.

### A corrected coordinate substitution

The previous alternative determinant proof specified only
$y_{jj}\mapsto T-y_{jj}$. That does not by itself turn a general determinant
into $\det(TI-Y)$: off-diagonal entries must also change sign. In degree
three, for example, a three-cycle term distinguishes the two expressions.
The source now specifies the full polynomial-ring automorphism

$$
Y\longmapsto TI-Y,
\qquad
y_{jj}\longmapsto T-y_{jj},
\qquad
y_{ij}\longmapsto-y_{ij}\quad(i\ne j),
$$

with $T$ fixed. This repairs the alternative proof's wording. The
independent companion-specialization proof and its conclusions were already
valid.

### Why the center normal closures really occur as constants

Let $C$ be the compositum of the normal closures of the $E_i/k$, and
write

$$
\Gamma=\operatorname{Gal}(C/k),\qquad
\Omega_i=\operatorname{Hom}_k(E_i,C),\qquad
D=\sum_i e_i d_i.
$$

For each pair $(i,\sigma)$, the reduced characteristic polynomial is the
monic product of its subset of roots in the joint splitting field $L$.
Its coefficients therefore belong to $L$, although the corresponding
central simple algebra need not split over $C$.

Its reduced-trace coefficient is a linear form in the independent generic
coordinates with coefficients in $C$. These trace forms distinguish all
center-embedding blocks: after splitting they are the traces of separate
generic matrices. The ordinary matrix trace is nonzero even when the
characteristic divides $d_i$, since a diagonal matrix unit has trace one.
No division by $d_i$ is involved.

The joint stabilizer of these forms in $\Gamma$ is trivial. Their
coefficients therefore recover $C(\mathbf x)$ by Galois correspondence,
proving $C\subset L$. Over $C(\mathbf x)$, the geometric direct product
already fills the arithmetic permutation upper bound. Thus there are no
additional constants.

Over $k(\mathbf x)$, the full group is

$$
\left(\prod_{i,\sigma\in\Omega_i}S_{d_i}\right)\rtimes\Gamma.
$$

This is an equality with a concrete permutation preimage. It follows from
the full kernel and quotient and the equality of group orders; it does not
assume that an arbitrary abstract group extension splits.

The regular-representation multiplicities are also correct:

$$
\det(TI-L_a)=\prod_iP_i(T)^{d_i},
\qquad
\det(L_a)=\prod_iN_i(a_i)^{d_i}.
$$

These polynomials are irreducible exactly when $A$ is a field. Repetitions
do not change the splitting field on distinct roots. The generic minimal
polynomial instead has each $P_i$ once.

## 2. Albert algebras: the characteristic-two argument is valid

The all-characteristic formulation uses quadratic Jordan algebras and cubic
norm structures. It does not extrapolate ordinary Jordan multiplication,
which uses a factor $1/2$, into characteristic two.

For the split cubic norm

$$
N=abc-a\,n(x)-b\,n(y)-c\,n(z)+\operatorname{tr}((xy)z),
$$

the primitive-linear argument is valid in every characteristic. The
coefficient $bc-n(x)$ of $a$ is irreducible, because it is primitive and
linear in $b$. It cannot divide the constant term: setting $b=x=0$
annihilates that coefficient but leaves $-c\,n(z)\ne0$. Gauss's lemma
therefore proves absolute irreducibility. An isomorphism with the split
form after algebraic closure transports this conclusion to every form.

Translation by the identity proves irreducibility of $N(T1-u)$. The
specialization used for the cubic group is

$$
(T-c)(T^2-T-t^2).
$$

In characteristic different from two, the quadratic discriminant
$1+4t^2$ has simple zeros over the algebraic closure and is not a square.
In characteristic two, $T=Y+t$ gives $Y^2+Y+t$. A rational
Artin–Schreier coboundary $h^2+h$ cannot have a pole of odd order; $t$
has a pole of order one. The quadratic is therefore irreducible and
separable in both cases. The independent $c$ does not meet its root set.

The specialized cubic is separable and has a transposition. The generic
cubic is irreducible, and a transitive subgroup of $S_3$ containing a
transposition is $S_3$. Applying this after algebraically closing the
constants gives the full geometric group, which forces the arithmetic
group to coincide and the constants to be $k$.

The source now explicitly records the separate diagonal specialization
$x=y=z=0$, yielding $(T-a)(T-b)(T-c)$ with three independent
parameters. This is the input used in the shared pullback proof, and it
does not require the original Albert form to have a split diagonal
subalgebra over $k$.

## 3. Octonions: trace and smoothness in characteristic two

The split Zorn convention used in the note has

$$
n=ab+v\cdot w,\qquad \operatorname{tr}=a+b.
$$

The sign agrees with the cited source. Changing one vector coordinate's
sign yields the other common convention. The norm is primitive and linear
in $a$, so it is absolutely irreducible. The same identity translation
gives irreducibility of its generic characteristic quadratic.

The derivative is $2T-\operatorname{tr}(u)$. In characteristic two it is
the nonzero linear form $a+b$; it does not disappear merely because
$\operatorname{tr}(1)=0$. Hence the generic quadratic is separable.
A separable irreducible quadratic has splitting field generated by either
root and group $C_2$. The geometric computation is already full, proving
that every octonion form has exact constants $k$.

The native proof now also displays its independent diagonal specialization:
set the two vector coordinates to zero to obtain $(T-a)(T-b)$.
As for Albert algebras, this specialization is used over algebraically
closed constants.

## 4. Rational pullbacks: full kernel and exact common constants

Let $R=A/B\in k(X)$ be nonconstant and separable, of degree $m$.
Let $E_R/k(t)$ be the splitting field of $A(X)-tB(X)$, with groups
$G_R,H_R$, exact constants $D_R$, and restriction

$$
\chi:G_R\longrightarrow\operatorname{Gal}(D_R/k).
$$

The primitive-linear argument for $A(X)-tB(X)$ proves geometric
irreducibility. Its geometric group $H_R$ is consequently transitive.
This elementary input is now written in the shared proof rather than
left implicit.

### Independence and separability

After splitting the algebra, specialize to independent diagonal entries.
Each outer root then becomes an independent parameter for one copy of the
inner rational cover. The copies have joint geometric group $H_R^D$.
Different factors cannot share a root: subtracting them gives a nonzero
parameter difference times $B(X)$, while $A$ and $B$ are coprime.
Their degrees remain $m$. Thus the specialization is separable and
preserves the full degree.

Localizing at the leading coefficient and discriminant gives a finite
étale splitting cover, so the specialized group embeds in the generic
geometric group. The embedding respects the root blocks because it
specializes the same map $R$. The outer group is already the full product
of symmetric groups, and every outer root is $R$ of an inner root.
This proves the entire geometric wreath kernel and quotient.

No tameness is used. In particular, separable maps of degree divisible by
the characteristic are allowed; the Artin–Schreier examples remain valid.

### The regular root field is the decisive arithmetic input

For Albert and octonion algebras, the incidence equation is
$N(T1-u)=0$. The change of coordinates $v=u-T1$ gives

$$
k[\mathbf u,T]/(N(T1-u))
\cong k[T,\mathbf v]/(N(\mathbf v)).
$$

The harmless scalar sign of the homogeneous norm does not change its
zero ideal. Thus for an outer root $\beta$,

$$
K(\beta)\cong k(\beta)\bigl(N(\mathbf v)=0\bigr),
$$

with $\beta$ transcendental on the right. Absolute norm irreducibility
and the displayed smooth split points make this a regular extension of
$k(\beta)$. A division form needs no nonzero rational point on its norm
hypersurface for this argument.

For a separable associative algebra, first adjoin the center closure
$C$. The same argument uses the reduced-norm hypersurface of the
particular central simple component whose characteristic polynomial
contains $\beta$, with the other coordinates free. This root field is
regular over $C(\beta)$.

The revised associative proof explicitly separates two steps. First,
$E_R$ is regular over its exact constants $D_R$, so after adjoining
$C$ the field $E_RC$ is regular over $CD_R$. Second, the regular
outer root field is linearly disjoint from the finite inner splitting
extension over $C(\beta)$. Hence the total pullback splitting field
contains all of $CD_R$, even if $C\cap D_R\ne k$.

The arithmetic upper bound is

$$
\left\{((g_1,\ldots,g_D),b)\in G_R^D\rtimes B:
\begin{array}{l}
\chi(g_1)=\cdots=\chi(g_D)=\delta,\\
\delta|_{C\cap D_R}=\rho(b)|_{C\cap D_R}
\end{array}\right\},
$$

where $B=(\prod_{i,\sigma}S_{d_i})\rtimes\Gamma$ is the native
associative group and $\rho:B\to\Gamma$. Its order is

$$
|H_R|^D\left(\prod_{i,\sigma}d_i!\right)[CD_R:k].
$$

The full geometric group and the proved constant inclusion already force
this order. Equality gives the exact arithmetic action and excludes further
constants. For Albert or octonion algebras, the native constants are $k$,
and the formula reduces to the common-$\chi$ subgroup of
$G_R^r\rtimes S_r$, with $r=3$ or $2$.

### An explicit overlap check

A new worked example takes

$$
k=\mathbb Q,\qquad A=\mathbb Q(\sqrt{-3}),\qquad R(X)=X^3.
$$

The native principal polynomial is $(T-u)^2+3v^2$. The inner splitting
field is $\mathbb Q(\mu_3,t^{1/3})$, so the center constants and inner
constants both equal $C=\mathbb Q(\sqrt{-3})$. The pullback

$$
(X^3-u)^2+3v^2
$$

has geometric group $C_3\times C_3$, arithmetic order $18$, and exact
constants $C$. The common involution exchanges the two cubic blocks and
inverts their common cube root of unity. Counting two independent constant
involutions would give the wrong order $36$. This example directly
exercises the intersection condition in the general theorem.

## 5. Primary-source checks and attribution

The following sources were inspected for the precise claims indicated.

1. [N. Jacobson, *Generic norm of an algebra*, Osaka Mathematical Journal
   15 (1963), 25–50](https://ir.library.osaka-u.ac.jp/repo/ouka/all/8311/omj15_01_03.pdf):
   Section 2, Lemma 1 relates norm and principal-polynomial factorization.
   Printed page 33 credits Dieudonné for associative irreducibility and
   begins the Jordan discussion under characteristic different from two.
   Section 4, Theorem 7 supplies the historical Jordan irreducibility
   result. The old paper is not used to justify characteristic two.
2. [S. Garibaldi, H. P. Petersson, M. L. Racine, *Albert algebras over
   $\mathbb Z$ and other rings*, Forum of Mathematics, Sigma 11 (2023),
   e18](https://doi.org/10.1017/fms.2023.7):
   Section 4, Lemma 4.2, Proposition 4.3 and the Zorn construction verify
   the composition-algebra identities and sign convention. Example 6.6,
   equation (6.11), Definitions 7.1–7.2, and Section 10 verify the
   all-characteristic cubic norm and generic characteristic construction.
   These passages do not supply the rational-pullback theorem; that theorem
   has its own proof in the Atlas.
3. [The Stacks Project, Lemma 10.47.13, tag 037Q](https://stacks.math.columbia.edu/tag/037Q),
   and [Section 33.9, tag 0366](https://stacks.math.columbia.edu/tag/0366),
   support the distinction between geometric integrality and mere
   integrality and the use of exact algebraic constants. The concrete norm
   hypersurfaces and regular root fields were checked directly above.

The review did not obtain the full text of Dieudonné's 1957 paper.
Its attribution remains explicitly indirect through Jacobson, whose
bibliography and printed page 33 were read. No priority or novelty claim
is inferred from the absence of a family in the earlier catalogue.

## 6. Verification and publication guidance

The existing exact-identity checker was rerun:

~~~text
python scripts/classical_omissions/check_norm_algebras.py \
  --output /workspace/scratch/3f00b64ebfd6/algebra-norm-independent-checks.json
23 checks passed
~~~

It checks integer Zorn multiplication, reassociation of triple trace,
characteristic-polynomial identities, the Albert transposition section,
its discriminant, characteristic-two Artin–Schreier identities, and
smoothness witnesses. These finite checks validate formulas, not the
infinite-family Galois assertions; the arguments above are the latter's
justification.

The proof and metadata edits preserve every theorem hypothesis and all
proved native statuses. They add no family record and no claim of a new
classification of arbitrary rational maps. Existing first-glance curation
can therefore retain the all-degree associative classification while
keeping the fixed-degree Albert and octonion native results on their family
pages. The arbitrary-map transfer should not be promoted as another
independently evaluated family.

No shared collections, overview highlights, scripts, or historical source
manifest were edited in this review. The release maintainer handles the
generated pages and publication.
