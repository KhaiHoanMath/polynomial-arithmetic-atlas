# Independent proof review: the symmetric Newton-conic boundary

Reviewed by the graph/Krawtchouk research agent, 14 December 2026.

**Verdict: PASS.** The all-parameter statements in
`symmetric_newton_conic_boundary.tex` are correct, including every positive
spectral and parameter exponent, all four disjoint shift strata, the exact
arithmetic constant fields and phase actions, and the stated geometric
intersections of the two constituent splitting fields.

The only requested edit concerns terminology outside the theorem: the
condition $b^2=4c$ coalesces denominator poles of the parametrization but
does not make the projective conic singular. The author has been asked to
state the combined scope as $b^2\ne4c$, or as distinct-pole
parametrizations. This does not change any proved group formula.

## Points independently reconstructed

1. The denominator-clearing identity follows from
   
   \[
   G-r=\frac{c(s-r)}{H^2+c},\qquad
   G-s=-\frac{(s-r)H^2}{H^2+c}.
   \]

   The two factors cannot share a root, and neither vanishes at a pole
   of the spectral map. Thus all reported factor degrees are genuine.

2. The seed quadratic remains irreducible after every parameter power:
   its discriminant has two distinct nonzero finite simple zeros.
   Over its rational parametrizing field the four radical divisors give
   rank four generically, rank one at zero shift, and a primitive cycle
   of rank three at each of the two collision strata. These are integral
   incidence-matrix facts and remain valid for composite exponents.

3. At $B^2=c$, the primitive constant relation is
   $a_1a_4/(a_2a_3)=-1$. Its chosen radical is
   \(\eta=\zeta_{2d}\), and the seed involution inverts it. Therefore the
   top-coset phases must satisfy
   \(v_1+v_4-v_2-v_3=1\pmod d\). An involutory lift exists precisely when
   \(2(v_1-v_3)=1\pmod d\), hence exactly for odd $d$. No semidirect
   product is claimed in the even case. The arithmetic correction is
   exactly \(\chi_\eta+\epsilon\), with the displayed convention for
   phase labels.

4. At $B^2=-c$, the primitive cycle relation is instead
   $a_1a_2/(a_3a_4)=-1$, which the seed involution fixes. The product
   $a_1a_2=-B\kappa/(A^2T)$ supplies the full cyclic intersection of
   degree \(\gcd(d,m)\) with the parameter cover. Exponent bounds prove
   that the intersection cannot be larger. In the other three rows,
   either pole of the parameter map is unramified in the radical field
   but totally ramified in every nontrivial parameter subcover; this
   proves that parameter powers preserve the asserted degrees.

5. The stated constituent intersections follow both from degree ratios
   and from the explicitly displayed common radicals. The seed is
   disjoint from pure parameter covers because of its nonzero finite
   branch points. The $d=1$ endpoint is covered without an exception.

6. Each extra constant is visibly a product or ratio of actual roots.
   The number of possible phase actions over each constant automorphism
   equals the already proved geometric degree. The resulting upper
   bound and the visible-constant lower bound coincide, establishing
   both exact constants and occurrence of every displayed action. This
   argument does not assume that the arithmetic extension splits.

7. The closed rational constant formula is valid for signed rational
   inputs and negative prime valuations. The inclusion
   \(2h\mid N\) removes the sign into the cyclotomic field. If a positive
   rational radical belongs to an abelian number field, its own real
   field is Galois and its conjugates are only itself and its negative;
   its square is therefore rational. This bounds the degree reduction
   by two. The quadratic conductor criterion and one parity character
   then give precisely the formula and all automorphisms in the text.

## Independent finite checks

`independent_symmetric_newton_audit.py` reconstructs eight exact symbolic
identities, enumerates the full nonsplit phase condition for
$1\le d\le10$, checks closure under explicit generators, and counts
the top-coset involutions. The counts are $d$ for odd $d$ and zero
for even $d$. It also computes ten actual number-field compositum
degrees, including signed inputs, perfect powers, fractions, and the
quadratic cyclotomic degree drop. All tests pass.

The JSON certificate pins the reviewed source and verifier by SHA-256.
These checks corroborate the proof; they are not a substitute for its
uniform arguments.
