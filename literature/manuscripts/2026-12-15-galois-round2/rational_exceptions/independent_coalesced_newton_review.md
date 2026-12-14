# Independent proof review: the coalesced-pole Newton conic

Reviewed by the graph/Krawtchouk research agent, 14 December 2026.

**Verdict: PASS.** The complete manuscript
`coalesced_pole_newton_conic.tex` correctly treats every shift, both
positive exponents, every geometric and arithmetic factor, the exact
constant field and the faithful joint action. Together with the two
companion chapters, its scope covers all middle coefficients, all nonzero
quadratic coefficients, and two distinct parameter-zero nodes for the
stated powered affine parametrization. It does not claim arbitrary
higher-degree rational parametrizing maps.

## Independent reconstruction

After setting $z=y/k$ and $u=B/k$, the four radicals have zeros
$u,1/u,2-u,1/(2-u)$, with the appropriate zero/pole interpretation at
$u=0,2$. The only exceptional shifts are $u=0,1,2,-1,3$. The parameter
function has divisor $[0]+[\infty]-2[1]$. The unpulled radical divisor
modules have ranks four generically and at the two single-pair
collisions, three at $u=0,2$, and two at $u=1$. In every case the stated
independent columns form a primitive integral submodule, so these
conclusions hold for composite exponents as well as prime exponents.

At a noncentral shift, the radical extension is unramified at $z=1$.
The largest unramified subcover of the parameter cover there has degree
$\gcd(m,2)$. Its possible quadratic field is precisely
$\mathbb C(z,\sqrt z)$. This quadratic field lies in the radical
extension exactly at the four exceptional noncentral shifts and when
$d$ is even. This proves the intersection degree $\gcd(d,m,2)$ and
explains why a simple-pole argument from the distinct-pole chapter
cannot be reused unchanged. At the central shift, the displayed norm
instead supplies the full intersection degree $\gcd(d,m)$.

The root normalizations in the manuscript give the exact signs in the
top-dependent congruences. At the zero shifts the seed involution
negates the normalized half-power of one active radical relative to
the other; at the ratio shifts it negates the reciprocal of the
normalized half-power ratio. Thus the stated parity character acquires
exactly one copy of the top exponent. At the ratio shifts, an
order-two lift would turn this required odd difference into twice a
coordinate, which is impossible. At the zero shifts the phases
$1,-1$ give an order-two lift.

The active zero-shift pencil has two geometric orbits precisely when
$d,m$ are both even. The two explicit degree-$d$ factors match these
orbits. A constant automorphism changes their orbit label exactly when
it negates the displayed $\lambda$. Therefore the arithmetic
factorization criterion is exactly $\lambda\in k_0$, without a hidden
cyclotomic exception. All other constituent pencils are geometrically
irreducible. The individual and joint divisor degrees give the stated
common seed intersections; at the center the fields agree.

Each claimed constant is an explicit product or ratio of roots and
parameter functions. For each constant automorphism, the phase count
equals the independently proved geometric degree. The resulting
matching lower and upper bounds prove exact constants and occurrence
of every displayed action. This does not assume a splitting of an
arithmetic or geometric extension.

## Rational arithmetic and named normalization

The input table for the signed rational Kummer calculation is exact.
Raising each defining rational to the common exponent loses no
generator because all alternative roots differ by roots of unity
already in the chosen cyclotomic field. In particular, the two opposite
signs for the zero-shift norm radical give the same first input at an
even common exponent, while their actual characters are recovered from
the signed defining equation. The auxiliary-root action correctly
multiplies the norm character by two when its defining exponent is
$d/2$.

I also checked the relation-basis argument in the companion chapter:
the positive-radical lemma restricts every rational relation to half
prime exponents, and the quadratic conductor criterion produces exactly
the three dyadic rows, including the signed fourth-power relation. The
displayed Smith index and the finite character restrictions therefore
evaluate the constants without an unresolved number-field Galois
problem.

Substitution of the proposed q-Meixner shape gives $c=k^2$ exactly,
with nonzero lower denominators under the stated base assumptions.
At $q=-1/3$ the q-Charlier specialization is exactly
$k=-1/9$ and $\kappa=-4/81$.

## Independent exact certificate

`independent_coalesced_newton_audit.py` checks **448** cases independently
of the manuscript author's verifier. It builds the divisor columns
directly, adjoins the parameter-cover column at a common exponent, and
computes the extension degrees from integer Smith forms. It checks both
individual fields, their joint field, their intersection, the full
faithful permutation group, and every root orbit, for all seven shift
types used in the certificate and $1\le d,m\le8$. All tests pass.

The JSON certificate pins the final manuscript and independent verifier
by SHA-256. The finite certificate corroborates the uniform proof; it is
not presented as the proof of the all-exponent theorem.
