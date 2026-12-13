# Final skeptical audit of the complex Meixner and strict-cutoff theorems

Review date: 13 December 2026.

This review targeted the strongest claims and the implications most likely to conceal an exception: every admissible complex shape in degrees two through five, every complex shift at strict Krawtchouk cutoffs, rational-twist descent, discriminant specialization, and exact arithmetic constants.

Verdict: no counterexample or unproved implication was found. One literature attribution was corrected. The exact subresultant verifier was strengthened to record and check the full degree sequence, resolving a possible ambiguity about its index-one member.

## 1. Irreducibility, smoothness, and the orbital argument

The Eisenstein argument is over C[Y] with prime Y and polynomial variable p. Its constant coefficient has Y-order exactly one, its leading coefficient is the nonzero constant (a)_n, and all other coefficients are divisible by Y. Gauss's lemma then transfers irreducibility to C(p)[Y].

The parameter ODE excludes Q=Q_p=0 at every finite p other than zero and one. This is uniqueness for a regular second-order equation with Y fixed; its solution cannot vanish identically because its p-leading coefficient is (a)_n. The two endpoint fibers are simple. At infinity the Laguerre top form has distinct nonzero slopes. Thus the curve is smooth and both Y and p have a simple pole at every infinity point. In particular its Galois closure is unramified at infinity.

The bounded-pole assertion is valid in the affine normal coordinate ring. A minimal-degree representative with excessive degree has a top binary form vanishing at every infinity point. The squarefree top form of Q divides it, so subtracting a multiple of Q lowers its degree. For degree one this identifies the entire permitted space of functions with the span of 1,Y,p.

For an orbital sum, the incidence matrix has constant positive column sums because the transitive group preserves it. Its differentiated identity has one supported input column. Every off-diagonal entry in that column is equal; positive column sum forces every one to be one. This proves double transitivity without assuming the conclusion or an unproved generic-shape specialization principle.

## 2. The all-complex quartic and quintic certificates

The degree of D_n(a,u) does not fall at any admissible shape: its leading coefficient is the discriminant of the distinct infinity slopes. The derivative also retains its expected degree in characteristic zero.

The strengthened exact verifier confirms the complete subresultant degree sequences:

- Degree four: 6,5,4,3,2,1,0.
- Degree five: 10,9,8,7,6,5,4,3,2,1,0.

Thus the recorded degree-one member is the ordinary index-one subresultant. The integer Bezout identities for its two primitive coefficients prove that they cannot vanish simultaneously at any complex shape. Its common shape content vanishes only at inadmissible shapes. Determinantal specialization therefore gives a nonzero subresultant at every admissible shape, forcing gcd(D,D') to have degree at most one.

This leaves at least d-2 simple roots of D. At most one is the ramified value -1/4 of p -> p(p-1). Each other simple root gives two simple discriminant zeros in p, yielding at least six and fourteen respectively. The endpoints p=0,1 are excluded automatically by their simple spectral fibers. Smoothness makes a simple discriminant zero exactly one ramification point of index two; there is no normalization-index contribution concealing another collision.

Consequently the primitive seed group contains a transposition. The proof really gives S_4 and S_5 at every admissible complex shape, not just outside a finite uncomputed exceptional set.

## 3. Rational twists and the central extension

In the distinguished-shift twist argument, normalizing h modulo ell-th powers to a polynomial is legitimate over C(p). The split unit branches at zero force h(0) nonzero. The one vanishing branch forces ell|n, and the simple poles at infinity force deg(h)=1 modulo ell.

At each finite zero of h, the trace is regular because every negative order of w is greater than minus the corresponding ramification index. If deg(h)>=ell+1 the trace vanishes at infinity, hence is the zero polynomial. Its endpoint value cannot vanish: Bertrand's prime produces an independent Kummer class among 1,...,n-1, including when the selected prime equals ell. The trace contradiction is therefore valid for complex h and for every prime ell. The residual degree-one h case contradicts irreducibility or smoothness of the degree-n plane curve.

For ratio descent, adjoining the radicals gives a central extension of S_n by the common scalar group. Involutory lifts of adjacent transpositions satisfy the Coxeter relations after the stated adjustments. The only exceptional relation to check is n=4, ell=2. At a simple transposition branch with nonzero radicands, the two fixed-block radicals are unramified and inertia fixes both. Conjugation and scalar multiplication make the two fixed-block signs equal for every lift. Evaluating the central commutator of disjoint transpositions on a fixed block then proves it is trivial.

The point-stabilizer character is trivial or sign and extends to S_n. A normal-basis character vector has ell-th power in the base field, and dividing the first radical by it gives an element fixed by the scalar kernel and point stabilizer. This is the asserted rational twist in the root field; no extra cohomological splitting hypothesis is omitted.

## 4. Nongrid shifts and strict Krawtchouk cutoffs

At a nongrid shift B, N_B(p)=Q(B,p) is squarefree and has degree n. At one of its roots c, Y-B is a local parameter because Q_p(B,c) is nonzero. A twist forces e*d=1 modulo ell at the unique point Y=B and ell-divisible ramification at every other point of that fiber. Hence ell does not divide n. This justifies the inverse of n used in the proof.

The function S constructed from the twist is regular at every affine point: at Y=B its order is (e-r_0)/ell, which is nonnegative because e is positive and congruent to r_0. Its infinity orders give the stated total-degree bound. Divisibility by Q then produces a scalar multiple of Q; evaluating at Y=B forces the scalar to be exactly one. The coefficient of p^(n-1) in Q_Y(B,p) excludes r_0>1.

For odd n, the critical values of the falling factorial W are pairwise distinct. On each interval to the right of its integer center, translating an extremal point one step outward increases |W| strictly. Reflection gives opposite signs on paired intervals, and different outward distances have different absolute extrema. This proves the critical-value claim used to exclude the remaining square twist.

Once relations are diagonal, a prime radical of the squarefree norm in an S_n extension could only define the quadratic sign field. Infinity excludes odd n. Reflection and coefficient comparison force B=-a/2 in even n. At a strict cutoff a=-N, this central real shift has a private simple fiber by the symmetric tridiagonal recurrence and overlapping endpoint intervals. Its norm has a simple zero where the seed discriminant is nonzero, excluding the sign field.

The endpoint-grid shifts at N>n are also covered by these private places. Their parameter values lie strictly between zero and one, so neither parameter power cover is ramified there. Their valuation-one property persists after base change. This step does not incorrectly use disjointness at an endpoint where shifted roots vanish.

## 5. Higher powers, parameter powers, and exact constants

Subtracting a transposition conjugate of a non-diagonal relation gives a ratio raised to an exponent with too small an ell-adic valuation. Root-of-unity absorption is valid because all m-th roots of unity lie in C. It reduces the relation to a forbidden prime ratio power. Thus the argument excludes higher prime-power relations as well as prime relations.

For n>=3, the seed field and each cyclic parameter cover are linearly disjoint because the seed is unramified at the cover's branch endpoints. Their product group has a central cyclic factor. A prime radical of a ratio acquires a character of this factor. Double transitivity makes the character the same on all ordered distinct pairs, and multiplication through a third index forces that character to be trivial. The manuscript treats n=2 separately; it does not use this three-index argument there.

The quadratic conic computation is exact. At a pole of its denominator, the auxiliary power extension is totally ramified, whereas radicals of z are unramified. This proves the independence of the classes of t and z and hence the stated diagonal relation module.

For arithmetic constants, the lower bound does not assume in advance that the displayed constant field is maximal. The geometric group injects into the arithmetic group and fixes that displayed field. Restriction onto the contained finite Galois constant field is surjective, giving the lower bound |G_geo|[K:k]. The root action and product normalization give exactly the same upper bound. Equality proves both that every permitted action occurs and that no further constants exist. This also rules out an unnoticed permutation-sign coupling.

## 6. Corrected literature scope

The primary text of Cullinan, arXiv:2212.07539v1, Section 1.1, fixes the binary case q=2 (probability p=1/2) and studies the cutoff t as an indeterminate over Q(t), together with rational cutoff specializations. It is inaccurate to describe that work as only numerical specialization results.

Both references in the manuscript and the README now state this precise scope. The fixed-cutoff, variable-probability theorem here is a different function-field problem. It does not settle Cullinan's variable-cutoff groups or rational-cutoff conjectures.

Primary source checked: https://arxiv.org/html/2212.07539v1 .
