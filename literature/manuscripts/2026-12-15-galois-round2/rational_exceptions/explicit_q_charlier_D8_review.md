# A completely explicit q-Charlier polynomial with joint group D8

**Independent verdict: PASS.** Both the native normalization and the direct
splitting-field proof below have been checked. Here `D8` denotes the
dihedral group of order eight.

## Exact native factorization

Use the terminating basic hypergeometric normalization

\[
C_2(W;z,q)={}_2\phi_1(q^{-2},W;0;q,-q^3/z).
\]

The three terms of the finite sum give, identically,

\[
C_2(W;z,q)=1+\frac{q(q+1)(1-W)}z
              +\frac{q^3(1-W)(1-qW)}{z^2}.
\]

Set

\[
q=-\frac13,\qquad z=\frac{4t^2}{9},\qquad
W=1-\frac4{(X^2-1)^2}.
\]

Then the exact identity is

\[
\begin{aligned}
&t^4(X^2-1)^4
C_2\!\left(1-\frac4{(X^2-1)^2};\frac{4t^2}{9},-\frac13\right)\\
&\quad=(tX^2-X-t)(tX^2+X-t)
 \left[t^2X^4+(1-2t^2)X^2+t^2-2\right].
\end{aligned}
\]

The product takes the value one at `X=1` and `X=-1`, so denominator
clearing has introduced no spectral factor. The indeterminate is `t`.

## Complete proof over Q(t) and C(t)

Let `F` be either `Q(t)` or `C(t)`, and write

\[
\Delta=1+4t^2,\qquad E=F(\sqrt\Delta),\qquad
n=\frac{t^2-2}{t^2}.
\]

The two displayed quadratic factors both have discriminant `Delta`. Its
zeros are simple, so it is nonsquare even in `C(t)`. Both quadratics are
therefore irreducible, and their splitting field is exactly `E`.

For the quartic, let `y_1,y_2` be its two roots as a quadratic in `X^2`.
They satisfy

\[
y_{1,2}=\frac{2t^2-1\pm\sqrt\Delta}{2t^2},
\qquad y_1y_2=n.
\]

Both `n` and `n*Delta` are nonsquares in `F`. Their numerators have simple
zeros: `t^2-2` and `1+4t^2` are squarefree and coprime, with resultant 81.
Their denominator `t^2` has even order and cannot remove those odd zeros.

For a quadratic extension `E=F(sqrt(Delta))`, an element `a` of `F` becomes
a square in `E` exactly when either `a` or `a*Delta` is a square in `F`.
Indeed, expanding `(v+w*sqrt(Delta))^2=a` forces `v*w=0`.
Consequently `n` is still nonsquare in `E`.

Neither `y_i` is a square in `E`: its norm from `E` to `F` is `n`, whereas
the norm of a square is a square. Thus the square classes of `y_1` and
`y_2` are both nonzero and their product class is nonzero. They are
independent. Kummer theory, or two successive quadratic-extension tests,
therefore gives

\[
[E(\sqrt{y_1},\sqrt{y_2}):E]=4.
\]

This is the quartic splitting field `L`, so `[L:F]=8`. Its Galois group
acts by independent signs on the two square roots and by interchanging
their two squared values. This is the full wreath group

\[
(C_2\times C_2)\rtimes C_2\cong D_8.
\]

The quartic is irreducible because `F(y_1)=E` has degree two and `y_1`
is nonsquare in `E`; hence a square root of `y_1` has degree four over `F`.
Its splitting field already contains `E`, the common splitting field of
both quadratics. Consequently the **whole displayed product** has exactly
the same splitting field and exactly the same group `D8`.

The argument gives degree eight over both `Q(t)` and `C(t)`. Hence the
algebraic constant field of `L/Q(t)` is precisely `Q`: the family is regular.

An explicit action on all eight roots is obtained by labeling the two
quadratic pairs by their signs of `sqrt(Delta)`, and the quartic roots by
`r_1^+,r_1^-,r_2^+,r_2^-`. Two generators independently exchange the signs
within the first and second quartic pair, fixing the quadratic roots.
A third generator swaps the two quartic pairs and simultaneously exchanges
the signs in both quadratic pairs. It conjugates the first sign generator
to the second. These generators give the full joint permutation group.

## A single integer polynomial

At `t=1`, the product becomes

\[
\boxed{
P(X)=X^8-4X^6+3X^4+2X^2-1
=(X^2-X-1)(X^2+X-1)(X^4-X^2-1).
}
\]

All three factors are irreducible over `Q`, and

\[
\boxed{\operatorname{Gal}(P/\mathbb Q)\cong D_8,
\qquad |\operatorname{Gal}(P/\mathbb Q)|=8.}
\]

This conclusion is proved directly, rather than inferred by specialization
of the generic group. Here the common quadratic field is `Q(sqrt(5))`,
the two squared quartic roots are `(1+sqrt(5))/2` and `(1-sqrt(5))/2`, and
their product is `-1`. The numbers `-1` and `-5` are nonsquares in `Q`.
The preceding quadratic-field and norm arguments therefore apply verbatim:
the two radical classes are independent, the quartic splitting field has
degree eight, and it already contains the splitting fields of both
quadratics. Equivalently it is

\[
\mathbb Q\!\left(
\sqrt{\frac{1+\sqrt5}{2}},\,i
\right).
\]

## Exact certificate

The accompanying Python certificate derives the native finite series,
checks the rational substitution and complete polynomial identity,
checks all discriminants and the resultant 81, verifies irreducibility
over `Q(t)` itself, and verifies the integer specialization and its three
irreducible factors. An independent exact number-field Galois calculation
also returns order eight for the specialized quartic. The whole-product
group is established by the field-containment proof above.

This example is a concrete instance of the coalesced-pole Newton-conic
classification in the present dossier. No assertion of historical novelty
for the particular integer polynomial is intended.
