# Independent audit: all shifted cubic Carlitz residuals

**Verdict: PASS for the completed, repaired manuscript.**

Reviewed source: `../root_blocks/carlitz_cubic_fourth_root_all_shifts.tex`.
SHA-256: `2a0a8923bd5b50d0ca38d348975e7b47ef607fc11b422ee95323487e1e88e356`.

The individual theorem covers every primitive order at least four, every
spectral shift, and both positive powers. The complete joint theorem covers
both primitive fourth roots, all shifts, and both powers. The proof now
handles the distinction between a simple norm zero on two coalescing sheets
and one on the third, unramified sheet. No claim of a complete joint result
at higher primitive orders is made.

## General cubic and the quadratic-twist obstruction

The Newton form is recovered exactly from the defining recurrence. Its
Eisenstein argument establishes irreducibility, and the stated
discriminant-of-discriminant identity was independently recomputed as a
polynomial identity in `q`, without numerical substitution. The two remaining
factors cannot vanish at the allowed roots of unity: their stated reductions
modulo two are irreducible, and their characteristic-zero degrees and leading
and constant coefficients exclude cyclotomic polynomials. The six simple
nonzero seed branches, the three distinct slopes at infinity, and the full
`S_3` seed group therefore hold uniformly.

The triple-norm-root obstruction and its only extra candidate were checked
symbolically. For odd Kummer primes, the proof correctly separates all three
possibilities at a simple norm zero: an unramified private zero, the pair of
coalescing zeros, and the unramified third sheet over a seed branch. The last
case has valuation two in the splitting field, which suffices for odd primes
but would not suffice for the prime two.

The separate quadratic argument repairs this issue completely. At infinity,
the simple poles force the quadratic relation module into the augmentation
plane in `F_2^3`. Its irreducibility under `S_3` means a nonzero relation would
give exactly the central diagonal `C_2` as radical kernel. A seed inertia
involution with nonzero norm exists because six distinct discriminant zeros
cannot be covered by a cubic norm. This involution splits the central
extension: an order-three lift can be chosen, and conjugating it by the
involution must give its inverse because its central twist has order six.
Twisting the complement by the sign character then gives the stated descent
to a rational quadratic twist in the cubic root field.

That twist is impossible for the reasons stated in the new lemma. The plane
cubic is smooth and hence has genus one. After removing squares, the rational
twist factor is a squarefree polynomial of degree one or three; this follows
from the norm and the odd degree of the cubic norm polynomial. The local trace
argument is valid: a possible pole of order strictly smaller than the tame
ramification index has no negative-order term in its trace. In degree three,
the trace has no finite poles, vanishes at infinity, and has a nonzero leading
coefficient. Three signed square roots of the three unit-modulus slopes
cannot sum to zero unless `q^3=1`. In degree one, the Riemann--Roch space for
the three simple poles at infinity has basis `1,a,Y`; squaring would give a
nonzero polynomial relation of degree two on the irreducible plane cubic.
Both contradictions are uniform in the shift. This establishes the missing
prime-two independence rigorously.

The induction from prime exponents to arbitrary prime powers is valid because
all constant roots of unity have the required further roots over the
algebraically closed geometric constant field.

## The distinguished shift and every parameter power

At shift one, the norm cube and the private order-three zeros impose exactly
the stated possible cubic relation. If the cubic radical kernel were merely
the central diagonal, all finite inertia would lie in an `S_3` complement;
the resulting nontrivial cyclic cover branched only at infinity contradicts
Riemann--Hurwitz. This gives the full augmentation kernel and the exact
relation module for every exponent.

For the other shifts, disjointness from the parameter power cover is immediate
at zero unless the shift is `q` or `q^2`. In those two cases the displayed
nonzero simple norm zero exists. The quadratic discriminant at `q^2` was
independently recomputed. A nonzero discriminant branch with nonzero norm
kills the sign part of any cyclic quotient, while inertia at the simple norm
zero has phase sum one and kills the norm part. The latter statement remains
true in both ramified-sheet configurations. Thus every positive power is
covered.

At shift one, the local inertia bound over the seed field and the visible norm
subfield give an exact intersection of degree
`gcd(s,d/gcd(d,3))`, not just an upper bound. The formula reduces to the stated
phase-sum constraint modulo `gcd(d,3s)`. The geometric group acts transitively,
and the visible cyclotomic and norm constants meet the semilinear upper bound.
The individual arithmetic group and constant field are therefore exact.

## Complete fourth-root joint classification

I independently reconstructed the fourth-root discriminant, its resultant
with `a^4+1`, and the private-full-branch certificate. The actual Gaussian
integer remainder polynomials reduce to the two polynomials printed in the
paper, their displayed Bezout combination is exactly one modulo five, and
their resultant is two modulo five. This excludes every complex common zero,
so the private-branch argument is uniform in the complex shift. Its selected
branches are nonzero and survive every parameter power without a change in
their inertia.

The three norm factorizations for shifts `i,-1,-i`, their resultants with
`a^4+1`, and their nonzero discriminants were also independently recomputed.
The private transposition kills the symmetric top and the differences of
radical coordinates in a common quotient; a private simple norm zero then
kills the remaining cyclic norm quotient. This proves disjointness for all
nontrivial fourth-root shifts.

At shift one, the branch supports intersect only at zero and infinity. The
two-point Riemann--Hurwitz argument gives a pure parameter cover as the entire
common field. Reapplying the proved constituent formulas after a power base
change, and using the visible norms for attainment, proves the exact degree
`d/lcm(gcd(d,4s),gcd(d,3s))`.

Finally, the coupled norm identities give
`kappa=P^3/Q^4`, `kappa^d=-1`, and `Theta=P/Q` with
`Theta^d=q^3(D/A)t^s`. The normalizations and the two phase equations agree
exactly. Counting their solutions gives the geometric order for every
constant-field automorphism, proving the complete arithmetic answer. The
example at exponent eight correctly has a new joint constant `zeta_16` even
though both constituent constant fields are `Q(zeta_8)`; its arithmetic
intersection and degree counts are consistent with its geometric intersection.

No missing shift, exponent, primitive-order boundary, or constant was found
within the stated scopes. The preceding proof audit, together with the exact
certificate in the matching JSON file, supports the PASS verdict.
