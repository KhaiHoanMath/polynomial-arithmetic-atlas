# Independent mathematical reviews by the coordinating researcher

Reference snapshot: `dc68dc08948a508e7aefd8cd78d92d72fb92613c`.
Date: 14 December 2026. These are mathematical proof reviews, not claims
of formal proof-assistant verification.

## Krawtchouk reciprocal conic — PASS

Read the complete closed classification, including every arithmetic
permutation and the rational-radical constant formula. Re-derived the
quadratic involution, the four divisor zeros, and the relation kernels.
Checked that the zero-shift phase congruence includes the extra phase
when the constant automorphism negates beta. Checked the unit-shift
quotient normalization at N=2 and N=4, and the d=1 boundary. The
positive-radical lemma and its fourth-root argument rule out precisely
the otherwise problematic extra rational quadratic subfield. Geometric
transitivity and the constant automorphism exchanging the two factors
prove arithmetic irreducibility of the whole degree-4d polynomial.

## Newton conic joint fields — PASS

Read the geometric and arithmetic proof through every divisor row.
Re-derived the identities at B=0, B=b, B=b/2, and BC=c. The additional
b^2=c row has the stated signed radical and containment. At BC=c the
common norm is -B*kappa/(A^2*T), so the only power-sensitive kernel is
the stated gcd(d,m) constraint. Its common field has degree 2d/g and is
the quadratic seed with t^(1/(d/g)). The coherent radical relations
are invariant under the simultaneous seed exchange, so the asserted
semidirect products and arithmetic phase lists are compatible.
Rational source changes preserve degrees because the generic factors
have no constant root. The signed matrix is reproduced with its proof.

## Carlitz residual two — PASS

Read the full proof, including individual factors and all intersections.
The nonzero seed branches lie off the unit circle; their moduli differ.
The special cubic-order private-zero argument uses (q+1)^2=q correctly.
At B^ell=1, B!=1 the remaining norm quotient is killed by a private
simple norm zero, including the order-twelve boundary. At B=1 the
largest two-branch subfields are obtained from the individual degree
formulas after a further power substitution, giving the exact common
degree. Independently re-derived the norm gluing and its Bezout
normalization, including the odd/even ell distinction. The arithmetic
phase count matches the proved geometric degree and the visible
constants, which establishes equality and excludes additional constants.

## Alternative q-Charlier residual two — PASS

Read the whole proof. Independently checked the reciprocal quadratic,
the private-pole argument, and the exceptional cancellation at B_c.
The subgroup J has the stated norm character; its primitive-step
normal-generation proof works for composite d because the step can be
adjusted by a multiple of ell before using coprimality. The order-three
one-inertia quotient is at most C3 and kills the zero inertia. The
remaining C3 quotient is excluded by the residual norm valuations.
The ten displayed resultants are exact finite algebra certificates for
orders four through eight. At higher orders the adjacent-private-pair
bound is sufficient. Finally, the whole joint field is unramified at
one endpoint (infinity for B nonzero, zero for B=0), proving that every
parameter power preserves the result. The arithmetic upper bound and
visible constants match the geometric degree.

## Fourth-root cubic norm gluing — PASS

For q=+i or -i, independently computed P^d=-(D/A)^4*t^(4s) and
Q^d=q^3*(D/A)^3*t^(3s). Then kappa=P^3/Q^4 has kappa^d=-1;
theta=P/Q has theta^d=q^3*(D/A)*t^s, and P=theta^4/kappa,
Q=theta^3/kappa. Hence the proposed constants are
k(zeta_(2d),lambda), lambda^g=q^3*D/A. For each constant automorphism,
3V-4W=a mod d and V-W=b mod g have exactly d/g solutions in the two
sums: V=4z-a, W=3z-a, z=b mod g. The complete chapter has now passed
an independent review in the rational_exceptions directory. The
coordinating review rechecked its squareclass descent, genus-one
trace and pole obstruction, central cubic inertia argument at B=1,
and exact shared constant. These arguments handle a norm zero on
the unramified third sheet of a branched cubic fiber; a simple norm
zero alone would not suffice.

## Krawtchouk unit-shift effective supplement — PASS

Read the binomial factorization lemma, compatible conjugation
characters, and exact affine root action. Over the cyclotomic
quadratic field, each binomial irreducible factor has the stated form
T^e-lambda. The congruence on the four phase sums is precisely the
restriction to the constant field. Trager's shift-and-norm method
terminates and uses only number-field factorization. The N=243, d=5
example was rechecked with the radical (1-2*sqrt(-2))/3. The cited
quadratic Kummer paper's Remark 4 discusses effective degree
computation; the present reduction is more specialized.

## Every geometric A4 quartic — PASS

Independently re-derived the rational normal form, cubic resolvent,
and inverse resolvent parametrization. Riemann--Hurwitz leaves
exactly the two 3-cycle branch configurations in the proof. In the
exceptional configuration, each private double-transposition branch
kills the full Klein four kernel in a common quotient, leaving exactly
the shared cubic. The joint abelianization is C3, so the power-cover
intersection is fully determined. The arithmetic preimage in S4^n and
its affine F2^2 root action match all individual projections.

## Klein-four overlapping quartic family — PASS

Independently solved the cover for (X+1/X)^2 and (X-1/X)^2.
The triangle relation is the exact constant -4(q+1)^2/q. The n+1
selected edges form a tree on n+2 distinct branch values, and its
leaf valuations survive every parameter power. Thus every quadratic
relation has been found. The explicit square root of -q is visible
in the compositum, and the geometric degree supplies the matching
arithmetic upper bound. This proves the stated exact constant field,
the elementary abelian group, and every phase constraint.

## Native q-family transfers — PASS

Independently expanded the defining terminating basic hypergeometric
sums for q-Meixner, q-Charlier, q-Laguerre, big q-Laguerre, and quantum
and affine q-Krawtchouk. Every ratio to the Newton-conic model is a
nonzero parameter-only unit. The check uses exact rational functions
and rejects floating-point coefficients. It covers symbolic shape
parameters and three finite cutoffs for the Krawtchouk transfers;
the general substitutions are proved symbolically in the manuscript.
See native_quadratic_transfers_verification.json.

## Correction made during review

The odd-degree polynomial P_d has leading coefficient L=(d-1)(d-2).
Its exact discriminant includes the square factor L^(d-1):
(-1)^((d-1)/2)*d^d*L^(d-1)*z^(d-3)*(z-2)^2.
An intermediate message omitted this square factor. The manuscript was
corrected before delivery; its discriminant squareclass and all group
conclusions are unchanged. This distinction is explicitly checked in
the independent exact-verification script.

## All-order Carlitz cubic residuals — PASS

Read the all-order extension and its exact low-order certificates. The
reciprocal discriminant's absence of unit-circle roots and reciprocal
pairing give at most three roots on any other circle. The modular
Bezout certificates retain their characteristic-zero degrees. At root
shifts, the conjugate inertia generators and primitive-step argument
kill the augmentation kernel; the remaining norm quotient has exactly
the stated common parameter field. The all-order Bezout norm gluing
agrees with the separately rederived fourth-root case. The individual
cubic proof treats the possible unramified third sheet of a branched
fiber using its squareclass descent and genus-one obstruction.

## Symmetric Newton conic — PASS

Read and rederived the four-radicand divisor relations, their constant
normalizations, and the seed lift. The B^2=c row gives a nonsplit
extension precisely when d is even, so replacing it by an automatic
semidirect product would be incorrect. The B^2=-c norm intersection
has degree gcd(d,m). All permitted arithmetic phases have the proved
geometric count over the exact visible constants. Independent
permutation and Kummer certificates agree.

## Coalesced-pole Newton conic — PASS

Read the complete boundary proof. A double pole in the parameter
function permits the additional degree-two intersection, exactly at
the four listed shifted-zero supports and when both exponents are
even. The center has the full gcd(d,m) norm intersection. The two
active factors split geometrically into degree-d factors precisely
in the stated even/even rows; the displayed squareclass decides
arithmetic splitting. The selected roots of constant radicands satisfy
the sign-normalized phase conditions. Independently checked the
three-factor D8 example and the square-root inertia defect in the
nonsplit rows. The original conic is smooth when b^2=4c: the boundary
merges poles of the parametrization, rather than making the conic
singular. The final text uses this correct terminology.

## Alternative q-Charlier cubic residuals — PASS

Read the full all-order proof, including its repaired fourth-root
boundary. The reciprocal cubic has 3-cycle and transposition inertia;
its pole valuation vectors give a primitive Kummer lattice for every
shift, including the one finite-root cancellation. The unit-circle
resultant and all small-order certificates give the required private
inertia. At fourth-root shifts B=1 and -1, zero is not always private:
the final proof correctly compares full quotient inertia f/gcd(f,2)
with residual norm inertia f for f dividing four, excluding a common
nontrivial quotient. A common unramified endpoint proves disjointness
from every parameter-power cover for the entire compositum. The exact
constants and arithmetic phase counts then match the geometric degree.

## Explicit rational arithmetic examples — PASS

The two rational quartics have incompatible modular factor-degree
patterns, hence are irreducible; their square discriminants and
3-cycles give A4. Their unique cyclic cubic quotient fields have
different ramification at seven, so the quartic splitting fields are
disjoint. For the sextic, the root valuations at two and eleven force
irreducibility; order-five local ramification gives primitivity, and
the exact modulo-31 cubic certificate gives a 3-cycle. Its normal
closure yields A6. The chapter also received an independent full
proof review. These explicit arithmetic proofs are separate from
the Hilbert-irreducibility corollary.
