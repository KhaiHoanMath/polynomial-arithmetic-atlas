# Independent audit: every primitive-order cubic Carlitz joint group

**Verdict: PASS for the complete stated family.**

Reviewed source: `../root_blocks/carlitz_cubic_all_orders_all_shifts.tex`.
SHA-256: `410641def196efbd8eeaa8bd90eede08317be8d682db5da46657f4f7e3dbe515`.

The retained individual cubic proof was independently audited in the
fourth-root chapter, including its repaired treatment of third-sheet simple
norm zeros. The all-order chapter reproduces that proof and the full-block
proof. This review concentrates on every new all-order step and the complete
joint arithmetic gluing.

## Unit-circle and private-branch certificates

I reconstructed the cubic directly in Newton form and independently computed
its discriminant. Reciprocity and the displayed cubic in `w=a+a^-1` agree
exactly. I then recomputed the resultant of that cubic with its conjugate
`q^7 C(w,q^-1)` as a polynomial identity in `q`; the result is exactly the
factorization with the stated degree-fourteen polynomial. The realness of
`w` at a unit-modulus root supplies the necessary common root, so the
nonvanishing resultant excludes every discriminant root from the unit circle.

The finite cyclotomic certificate is exhaustive. The elementary inequality
`phi(n)^2 >= n/2` bounds the index by 392, and the 26 listed indices are exactly
those with `phi(n)<=14`. I recomputed every listed resultant residue; all agree
and are nonzero. Reciprocal pairing then gives at most three discriminant
roots on any other centered circle, since the paired circle is distinct and
the discriminant has only six roots.

The private-radical count for orders at least seven follows immediately from
three discriminant roots plus at most three norm roots. For orders four,
five, and six I independently reduced the actual discriminant times the norm
modulo the full-branch equation and the corresponding cyclotomic polynomial.
The coefficient polynomials, retained characteristic-zero degrees, three
displayed Bezout identities, and resultant residues all match exactly.
Therefore the certificates work for every complex shift and every primitive
root of each order, not just the modular representatives. Every full seed
branch lies on the unit circle; with at most three norm zeros, a private seed
branch always exists when the order is at least four.

## Powered private-inertia lemma

The group `J_N` has its stated sum constraint, and the inertia lifts
`a_0^k g_0 a_0^-k` correspond to the actual cyclic-cover paths. Normalizing
`g_0` to a pure cyclic top is valid because its radicands are nonzero and have
the same limiting value at the seed branch. At a root-of-unity shift, privacy
at one parameter point persists at all its power preimages. Thus a private
residue class modulo the primitive order gives all integer representatives,
using conjugation by `a_0^N` where necessary.

The replacement of a primitive index difference by a number prime to the
radical exponent is valid by the Chinese remainder theorem. The difference
of the two inertia generators is then an invertible multiple of one adjacent
coordinate difference. Normal closure gives the entire augmentation module.
Modulo that module, each seed inertia is the pure top generator, leaving
exactly the cyclic norm quotient. This proves the powered lemma without
assuming that a preferred abstract conjugate is an actual branch inertia.

The combinatorial private-pair arguments cover orders at least seven and
order five. I recomputed all ten special norm resultants at primitive orders
four and six; all printed values are correct and nonzero. Hence the private
pair exists at every remaining order as well.

## Intersections and arithmetic

For nonzero shifts outside the root-of-unity shifts, private radical and seed
inertia kill the full component group. Zero shift is cyclic and is killed by
one private seed inertia. At root-of-unity shifts other than one, the powered
lemma reduces a common quotient to a cyclic parameter field. The residual's
nonzero simple norm inertia and a nonzero-norm transposition generate its
abelianization, excluding such a field. The third-sheet case still has phase
sum one, so it presents no gap in this step.

At shift one, local inertia at zero bounds the degrees of pure parameter
subfields, and the two norm radicals attain those bounds. Their exact
intersection is therefore the displayed power cover. The resulting joint
order follows from the elementary gcd identity given in the paper.

For arithmetic, the two norm powers give `kappa^d=(-1)^(ell-1)` because
`3/gcd(ell,3)` is odd and `q^(3ell/gcd(ell,3))=1`. The Bezout normalization is
possible for every radical exponent. The coordinate change from the two
phase sums has determinant one, including when three divides the primitive
order. Its inverse gives the stated formulas for the two product radicals
in terms of `kappa` and `Theta`. The divisibilities used to recover each
individual constant field from the joint constants hold prime by prime.
The two explicit character equations have exactly `d/g` sum solutions for
every constant automorphism. This reaches the proved geometric degree,
establishing the exact constants and all arithmetic root actions.

The recurrence factorization, transitivity, multiplicities, trivial-factor
boundaries, and type-II substitution are consistent with these groups. No
missing order, shift, power, or constant was found in the stated scope.
The matching independent JSON records all newly recomputed certificates.
