# Independent review: the Jacobi rational-substitution theorem in degrees four and five

**Reviewer:** arithmetic-groups agent. **Date:** 14 December 2026.

**Conclusion.** The proposed strengthening of the Jacobi theorem from degree
`n >= 6` to **every degree `n >= 4` is correct**, with the same sufficient
restriction
\[
\alpha\notin\{-1,-2,\ldots,2-2n\}.
\]
The additional endpoint branch points supply the required disjoint generating
collections in degrees four and five. The proof works for every power
`d >= 1`, including `d = 1`. The degree-three example below proves that the
uniform degree threshold four is sharp, even with rational fixed parameters
and a rational substitution over `Q(t)`.

This note independently checks the new argument. It uses the already proved
pole-inertia calculation and the permutation-index genus lemma from
`research/colored_cycle_section.md`. It does not change the Laguerre or Bessel
degree thresholds.

## 1. Notation and the already established pole classes

Let
\[
f_\beta(Y)=P_n^{(\alpha,\beta)}(1-2Y),\qquad
W=W_{d,n}=(\mathbb Z/d\mathbb Z)^n\rtimes S_n.
\]
We study `f_beta(c X^d)` for fixed `c != 0`. Put `A = alpha+1`. Its
hypergeometric expression is
\[
f_\beta(Y)=\frac{(A)_n}{n!}
 {}_2F_1(-n,n+A+\beta;A;Y).
\]
At
\[
\beta_k=-n-\alpha-1-k,\qquad 0\le k<n,
\]
the polynomial in `Y` has degree `k`, with simple nonzero residual roots.
The other `n-k` roots tend to infinity, each with valuation
`-1/(n-k)`. For `j=n-k`, the powered polynomial therefore has a pure colored
`j`-cycle: its block permutation is a `j`-cycle, its total rotation is `-1`,
and it fixes every root in the inactive blocks. Taking the inverse inertia
generator gives total rotation `+1`.

Write `p_j` for this pure colored class of length `j`. For `d=1`, `p_1` is
the identity and its marked point can be unramified. All other uses of this
notation remain valid. The block projection of the seed group contains an
`n`-cycle, an `(n-1)`-cycle, and a transposition (from `p_2`). It is
transitive, then doubly transitive and primitive; a primitive group
containing a transposition is `S_n`. The pure unit rotation from `p_1`
and its conjugates give the full rotation subgroup. Hence the seed group
is `W`. Once this is known, the two classes `p_n,p_(n-1)` can themselves
be represented by a pair generating `W`, as recalled below.

## 2. Exact endpoint factorization

For every integer `1 <= j <= n`, the exact identity is
\[
P_n^{(\alpha,-j)}(x)
=\frac{(n-j)!}{n!}(\alpha+n-j+1)_j
 \left(\frac{x+1}{2}\right)^j
 P_{n-j}^{(\alpha,j)}(x).
\tag{E1}
\]
The scalar has no additional sign. This follows either by coefficient
comparison or by applying Jacobi symmetry
`P_n^(alpha,beta)(x)=(-1)^n P_n^(beta,alpha)(-x)` to the established
negative-first-parameter factorization. The three signs from degree `n`,
the endpoint factor of degree `j`, and residual degree `n-j` cancel.

Put `m=n-j`. In the `Y` coordinate, (E1) reads
\[
f_{-j}(Y)=C_j(1-Y)^j
 P_m^{(\alpha,j)}(1-2Y),\qquad
C_j=\frac{m!}{n!}(\alpha+m+1)_j.
\tag{E2}
\]

For the branching assertions we need only `2 <= j <= n`. Under the stated
restriction on `alpha`, every part of (E2) is nondegenerate:

1. The scalar `C_j` is nonzero. Its possible zeros are
   `alpha = -m-1, -m-2, ..., -n`, all in the excluded interval.
2. The residual has degree exactly `m`. For `m>0`, its leading coefficient
   in `Y` is
   \[
   \frac{(-1)^m}{m!}(\alpha+n+1)_m.
   \]
   Its possible zeros are `alpha=-n-1,...,-(2n-j)`, again excluded because
   `j>=2`. For `m=0`, the residual is the constant one.
3. Its values at the two endpoints are
   \[
   P_m^{(\alpha,j)}(1)=\frac{(\alpha+1)_m}{m!}\ne0,
   \qquad
   P_m^{(\alpha,j)}(-1)=(-1)^m\frac{(j+1)_m}{m!}\ne0.
   \tag{E3}
   \]
   Thus none of its roots has `Y=0` or `Y=1`.
4. Every residual root is simple. The Jacobi differential equation has
   nonzero leading coefficient at every point other than `x=+1,-1`.
   A repeated root there would supply zero value and derivative to an
   ordinary linear differential equation and hence force the polynomial
   solution to be zero. This is impossible. Equation (E3) handles the
   two singular endpoints.

These checks do not use positivity or reality of `alpha`.

## 3. Exact endpoint inertia, and separation from the pole points

At `Y=1`,
\[
f_\beta(1)=P_n^{(\alpha,\beta)}(-1)
=\frac{(-1)^n}{n!}(\beta+1)(\beta+2)\cdots(\beta+n).
\tag{E4}
\]
This has a simple zero in `beta` at `beta=-j`. Let `s=beta+j` and `Z=Y-1`.
By (E2)-(E4), the coefficient of `Z^0` has valuation one, the coefficients
below degree `j` vanish at `s=0`, and the coefficient of `Z^j` is a unit.
The Newton polygon therefore has the edge `(0,1)--(j,0)`. Exactly `j`
roots satisfy `Z` of valuation `1/j`. The residual roots are simple and
remain distinct from zero and infinity.

The map `X -> c X^d` is etale over `Y=1`, since `c!=0`, `d>=1`, and all
preimages of one are nonzero. Analytic `d`th roots can be chosen separately
near each of these preimages. Thus the local permutation on the `nd`
powered roots consists of `d` disjoint `j`-cycles. In wreath notation it
is a `j`-cycle of blocks with **total color zero**, with no rotations on
inactive blocks. Denote this pure uncolored class by `q_j`.

The endpoint points `beta=-j`, `2<=j<=n`, are mutually distinct. An endpoint
could coincide with a pole point only if
\[
-j=-n-\alpha-1-k,
\quad\text{that is}\quad
\alpha=j-n-1-k,
\quad 0\le k<n.
\tag{E5}
\]
For `2<=j<=n`, all values on the right of (E5) lie between `2-2n` and
`-1`, inclusive. They are excluded. Consequently all pole and endpoint
points used below are pairwise distinct.

## 4. Group and index facts used in the two low degrees

Let `e_i` denote rotation by one in block `i`. We use the convention that
the total color of a cycle is the sum of its rotation entries. Representatives
of a conjugacy class may be chosen independently when bounding indices:
the index in any coset action is invariant under conjugation.

The pure colored classes `p_n,p_(n-1)` have representatives
\[
a=(e_1,(1\ 2\ \cdots\ n)),\qquad
b=(e_1,(1\ 2\ \cdots\ n-1)).
\]
Their block permutations generate `S_n`. Their powers `a^n` and `b^(n-1)`
are the indicator vectors of all blocks and of the first `n-1` blocks;
their difference is `e_n`. Conjugation by lifts of the block permutations
gives every `e_i`. They generate `W` for every `d`.

For a proper subgroup `H<W`, let `N=[W:H]>1`. A generating collection of
`W` acts transitively on its `N` cosets, so the sum of its permutation
indices is at least `N-1`. Two disjoint collections of branch points that
each admit generating representatives therefore contribute at least
`2(N-1)`.

If the unused inertia classes normally generate `W`, they cannot all act
trivially on this nontrivial coset action. Otherwise their normal closure
would lie in the kernel, which is the proper subgroup `core_W(H)`.
Their total additional index is consequently at least one.

## 5. Degree four

Use the following two disjoint generating collections:
\[
\mathcal A=\{p_4,p_3\},\qquad
\mathcal B=\{q_4,q_3,p_1\}.
\tag{G4}
\]
The first generates `W_(d,4)` by the preceding argument. For the second,
choose the uncolored cycles `(1234)` and `(123)`; these generate the
ordinary block subgroup `S_4`. Add the unit rotation `p_1=e_1`.
Conjugation supplies all rotations, so this collection also generates
`W_(d,4)`. When `d=1`, the rotation is the identity and the two uncolored
cycles already generate `S_4`.

The two unused classes `p_2,q_2` jointly normally generate `W_(d,4)`.
Indeed their normal closure contains representatives
\[
(e_1,(12)),\qquad (0,(12)).
\]
Their quotient is `e_1`; conjugation gives every rotation. The uncolored
transpositions normally generate `S_4`. Thus the normal closure is the
entire wreath product. This argument also works for `d=1`, where the
transpositions alone suffice.

All seven designated points in (G4) and the unused pair are distinct by
Section 3. Riemann--Hurwitz in the coset action gives
\[
2g-2\ge -2N+2(N-1)+1=-1.
\]
The left side is even, hence `g>=1`.

## 6. Degree five

Take
\[
\mathcal A=\{p_5,p_4\},\qquad
\mathcal B=\{p_3,p_2,q_2\}.
\tag{G5}
\]
The first collection generates as before. In the second collection choose
block permutations
\[
(123),\qquad (34),\qquad (45),
\]
respectively. The first two generate `S_4` on the first four blocks:
conjugating `(34)` by `(123)` supplies `(14)` and `(24)`. Adding `(45)`
gives `S_5`.

The cube of the pure colored 3-cycle is the indicator of a 3-subset; the
square of the pure colored 2-cycle is the indicator of a 2-subset.
Conjugating by lifts of `S_5` gives every indicator of each of these two
sizes. Subtracting the indicator of a 2-subset from a containing 3-subset
gives a unit vector `e_i`. Hence the second collection generates all of
`W_(d,5)`, over every modulus `d`.

The unused classes `p_1,q_4` normally generate `W_(d,5)`. The first gives
all rotations. The normal closure of a 4-cycle in `S_5` is `S_5`:
conjugate 4-cycles `(1234)` and `(1235)` have a quotient that is a 3-cycle,
so the normal closure contains all 3-cycles and hence `A_5`; the 4-cycle
itself is odd. This proof avoids needing any classification of normal
subgroups. For `d=1`, this same 4-cycle argument suffices by itself.

The points in the two collections and the unused pair are distinct. The
same index and Riemann--Hurwitz calculation gives `g>=1` for every proper
intermediate field.

## 7. Arbitrary rational substitution and arithmetic constants

The seed splitting field is `W_(d,n)`-Galois. For `n=4,5`, Sections 5-6
show that every intermediate field strictly larger than `C(beta)` has
genus at least one. For `n>=6`, the previously proved pole-only genus
argument applies.

For any nonconstant `R(t) in C(t)`, the intersection of the seed splitting
field and `C(t)` is rational by Luroth's theorem. It must therefore be
exactly `C(beta)`. Since the seed extension is Galois, this proves linear
disjointness and preserves its entire group after `beta=R(t)`.

The full wreath action is transitive on the `nd` roots. Thus the powered
Jacobi polynomial remains irreducible of degree `nd`. The already proved
arithmetic-constants argument applies unchanged: over a subfield `k` of
`C` containing the fixed data and coefficients of `R`, the exact constant
field is `k(zeta_d)` and the arithmetic action includes the corresponding
common multiplier on all block rotations.

The singular first-parameter corollary improves as well. Its residual
polynomial has fixed first parameter `s>0`, so every residual degree
`m>=4` now has the complete arbitrary-rational-substitution classification.
The still unclassified low residual range in that corollary is `1<=m<=3`.
The Laguerre and Bessel thresholds are unaffected.

## 8. Sharp degree-three obstruction over Q(t)

Let
\[
F_\beta(Y)=P_3^{(0,\beta)}(1-2Y).
\]
The seed group is `S_3`: its pole inertia contains a 3-cycle and a
transposition. Direct exact calculation gives
\[
\operatorname{Disc}_Y(F_\beta)
=\frac32(\beta+2)(\beta+3)^2(\beta+4)^2(\beta+5).
\tag{D3}
\]
This agrees with the discriminant in the original `x` coordinate,
\[
\operatorname{Disc}_x P_3^{(0,\beta)}(x)
=\frac{3}{128}(\beta+2)(\beta+3)^2(\beta+4)^2(\beta+5),
\]
because the change `x=1-2Y` multiplies a cubic discriminant by `2^6`.

Choose the rational function
\[
R(t)=-2+\frac9{2t^2-3}.
\tag{R3}
\]
Then
\[
\frac32(R+2)(R+5)
=\left(\frac{9t}{2t^2-3}\right)^2.
\tag{S3}
\]
The full discriminant (D3) is therefore a nonzero square in `Q(t)`, so
the specialized group is contained in `A_3`.

It is **exactly** `A_3`, not merely contained in it. The degree-two rational
map (R3) identifies
\[
\mathbb Q(t)
=\mathbb Q(\beta)
 \left(\sqrt{\frac32(\beta+2)(\beta+5)}\right),
\qquad
t^2=\frac{3(\beta+5)}{2(\beta+2)}.
\]
Indeed the displayed square root is `(beta+2)t`. This is the unique
quadratic discriminant subfield of the seed `S_3` splitting field.
Base change to that subfield leaves group `A_3`, whose action on three
roots is transitive. Thus the cubic remains irreducible but its group is
cyclic of order three, over both `Q(t)` and `C(t)`.

This uses `alpha=0`, which satisfies the allowed degree-three restriction,
and `d=c=1`. Consequently the universal Jacobi theorem cannot extend to
degree three.

For comparison, the alternate map `R=-2+3/(t^2-1)` also makes the geometric
discriminant a square and gives geometric group `A_3`; (R3) additionally
makes the rational arithmetic discriminant a square.

## 9. Verification scope

The endpoint factor, exclusions, inertia types, normal-generation
arguments, and genus bounds above are uniform proofs. The cubic
discriminant and coordinate change were also checked by exact symbolic
arithmetic. No finite computation is being used to infer the all-degree
or all-power statements.
