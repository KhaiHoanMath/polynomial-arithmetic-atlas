# Skeptical review: alternative q-Charlier cubic residuals

**Final verdict: PASS after the fourth-root inertia repair.**

Reviewed source: `../root_blocks/alternative_q_charlier_cubic_all_shifts.tex`.
Final reviewed SHA-256:
`ec9413e6acd305dc78e8b73dcede5649ee8ec45434df92a9361d7a220dab609d`.

The review covers every component theorem and every intersection argument,
including all primitive orders at least four, every spectral shift, both
positive powers, the exact constant fields, and the arithmetic permutation
actions. The finite modular and actual group checks I independently ran are
recorded in `alternative_q_charlier_cubic_additional_audit.json`; its script
is `audit_alternative_q_charlier_cubic_additional.py`. The separate general
symbolic/fourth-root certificate in this directory was written by the parent
reviewer and is not attributed to this reviewer's computations.

## Individual cubic and parameter powers

The reciprocal cubic is Eisenstein at the first pole and has transposition
inertia at the second, giving the full `S_3` seed. Its pole valuations prove
independence of all three Kummer classes modulo every integer exponent,
without relying only on prime-exponent calculations. In particular, the
relations from a three-pole place and all conjugate two-pole places force
each individual exponent to vanish modulo the entire exponent.

The unique shift at which the finite third root changes this valuation
argument is explicitly isolated. At that shift, the third pole point is
unramified in the seed and has one private simple pole, because its two
finite roots are distinct and neither equals the shift. The displayed
discriminant and finite-series evaluation address exactly these two
requirements. Thus no exceptional shift remains in the individual theorem.

At infinity the limiting reciprocal cubic has distinct nonzero roots,
so all spectral roots have simple zeros. Nonzero shifts therefore give
unramified radical extensions there. Zero shift instead gives an extension
unramified at zero, where the three original spectral roots are distinct
and nonzero. The same unramified point works for the full block. Hence the
whole joint field, not merely each component separately, is disjoint from
every cyclic parameter power cover. This proves the claimed independence
of the parameter exponent.

## Unit-circle and private-point arguments

The remaining seed discriminant factor is a cubic with distinct nonzero
roots. For a unit root, conjugation really gives the reversed polynomial
printed in the manuscript, because both the base and the root have unit
modulus. Its resultant obstruction and the finite cyclotomic list therefore
give the stated unit-circle exclusion. The bound on possible cyclotomic
indices is exhaustive: degree at most ten and `phi(n)^2 >= n/2` limit the
search to the complete listed set.

For generic shifts at orders at least seven, the count of at most three
remaining seed branches plus at most three norm zeros is sufficient. I
independently reconstructed all three low-order radical certificates. In
particular I reduced coefficients modulo the correct cyclotomic polynomial
*before* removing the powers of the shift. The removed powers are exactly
the characteristic-zero valuations in the shift variable, not artifacts
of finite-field reduction. The printed degrees are retained, every Bezout
identity is exactly one in its indicated finite field, and the three
resultant residues agree. Thus the private radical point exists at every
nonzero generic shift, not just at a collection of numerical examples.

The subsequent generic seed-point argument is valid for large orders.
I also recomputed both order-five and order-six seed resultants, and all
16 modular resultants for root shifts at orders five through twelve. Every
value agrees with the manuscript. At larger root orders, more than half
of the seed points remain private, so an adjacent pair exists. At the
smaller orders the explicit pair has primitive ratio, exactly as required
by the proved inertia lemma.

## The inertia lemmas

The inertia representatives are derived from actual paths in the cyclic
base change. Their normalization preserves the coordinate inertia while
putting the seed inertia into the chosen cyclic form. The primitive-step
normal-closure proof is valid even when the two private points are not
visually adjacent in the chosen embedding: the representative of their
index difference can be made invertible modulo the radical exponent by
the Chinese remainder theorem. Conjugation then kills the full augmentation
subgroup and the remaining cyclic generator.

The one-private-point lemma is also correct. Killing the chosen seed
inertia makes the phase group abelian, identifies the successive coordinate
differences with multiples of one generator, and leaves that generator
with order dividing `gcd(d,ell)`. The Bezout step used to eliminate the
extra phase generator is justified by
`gcd(ell/gcd(d,ell), d/gcd(d,ell))=1`.

## The fourth-root repair and its verification

The initial draft incorrectly treated the norm zero at zero as though it
were necessarily private after killing one full seed inertia. This is not
true at every exponent. I reported the issue before issuing a PASS verdict.
At exponent eight, the one-inertia quotient can still be cyclic of order
four and its inertia at zero has order two.

The final source now gives the correct comparison. For shifts `B=1` and
`B=-1`, the residual norm has odd valuation at zero. In a surviving cyclic
common quotient of order `f` dividing four, its inertia therefore has full
order `f`. On the full side the class of zero inertia is `4e_j=-6x_1`.
Its order is `f/gcd(f,2)`, which is strictly smaller when `f=2` or `f=4`.
Since inertia in the same common field must agree, the quotient is trivial.
This repairs the proof without excluding any exponent or shift.

I independently verified this using actual permutation groups and normal
closures. For radical exponents two and four, the one-inertia quotient has
order two and the zero inertia image is trivial. For exponent eight, the
quotient has order four and the zero inertia image has order two. These
explicit checks confirm both the original obstruction and the final repair.

The generic exceptional fourth-root shifts are handled correctly as well.
After the full radical kernel is killed, the common quotient lies in the
cyclic seed field. The roots of the residual discriminant factor are
unramified in that *quotient*, even if the larger full splitting field may
ramify at some of them. The final source states this distinction correctly.
Their transpositions kill the residual sign character, and a simple norm
zero outside the four seed points kills the remaining norm quotient. The
other two fourth-root root shifts have genuinely private simple norm zeros.

## Arithmetic and scope

Once geometric disjointness is proved, the stated component constants and
their shared cyclotomic action give a sharp arithmetic upper bound. The
visible constants and the geometric degree give the matching lower bound.
Thus there are no additional constants hidden in the compositum, and every
listed semilinear root action occurs. The norm character at root shifts
retains its cyclic-top term; omitting it would describe the wrong subgroup.

The finite-series block identity gives the stated factorization at the
singular bases themselves. Transitivity proves irreducibility of both
distinct factors, and their different degrees prevent a shared factor.
Repeated full blocks affect multiplicities but not the splitting field.
The proof and final statement cover every boundary they claim. No further
mathematical correction is needed in the reviewed source.
