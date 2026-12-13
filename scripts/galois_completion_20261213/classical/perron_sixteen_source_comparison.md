# Perron coefficient sixteen: scope and provenance

Prepared 13 December 2026.

## Completed statement

For n>=2, c=±16, and v2(n) different from 4, the polynomial
X^n+cX+1 and its reciprocal are irreducible over Q with group S_n.
Equivalently, n is not congruent to 16 modulo 32.
No exception or uncomputed test remains inside this scope.

The remaining dyadic degree stratum v2(n)=4 is not claimed. Its upper
break bound 33/8 does not give the required discriminant cutoff.
The degree-valuation-five stratum is completed by the tame-three
quotient lemma, using the original full Odlyzko table.

## Exact predecessor comparison

- The common-eight/common-sixteen note explicitly restricts its theorem
  to constant minus one and says no additional plus-sign claim is made.
- The common-four plus-sign note treats v2(c)=2 and an inert-prime root
  criterion. For example n=92,c=16 is outside that criterion: both
  three and five divide n−2; the only further prime with ell−1 dividing92
  is47, which splits in Q(sqrt2).
- Fixed-coefficient notes complete three, four, five and eight.
  They do not state a coefficient-sixteen theorem.
- This investigation's coefficient-valuation-three theorem has
  c=8a with a odd, so it does not contain c=16.

Predecessor files:

    content/named-updates/2026-12-08-seventh/sparse-perron-four.html
    content/named-updates/2026-12-08-seventh/sparse-perron-eight-sixteen.html
    content/named-updates/2026-12-13-galois-iii/perron-coefficients-three-four-five.html
    content/named-updates/2026-12-13-galois-iii/perron-coefficient-eight.html

Live proof pages:

<https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/perron-common-prime-powers.html>

<https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/perron-coefficient-eight.html>

## Established ingredients and added deductions

Osada's transposition subgroup, standard local different/Herbrand
formalism, Harbater's degree-272 theorem, Jones's ramification results,
Odlyzko's unconditional tables, and Burnside's solvability theorem are
established inputs. Primary sources and
checked locators are recorded in the proof.

The coefficient-pair norm budget is an existing Atlas method. The new
note derives the reciprocal identities, proves the endpoint to be
3+2sqrt2, computes budget224, and exhausts the integer tree through
depth13. Its final prefix has zero budget and requires trace−8.

For v2(n)<=3 the local last upper break is at most3, giving
rd<16<16.032 and global degree below88. For v2(n)>=6 the new
five-vertex polygon has a q-block different8q, tame closure degreeq−1,
and upper break3+1/(q−1)<=22/7 after three quadratic bases.
Thus rd<2^(29/7)<18.788 and global degree is below240.
For v2(n)=5, the upper break is at most 10/3 and tame inertia divides
three. Seven exact Odlyzko comparisons leave only possible non-2 orders
288 and 384. Burnside, Harbater and a faithful-action argument exclude
both. Thus every transposition quotient in the stated scope is a 2-group. The exact norm
obstruction excludes its only possible real quadratic root subfield.

These deductions extend the exact recorded Atlas scopes. No claim of
historical priority is made.

## Exact proof inputs and independent audits

The standard-library certificate uses only integer and rational arithmetic.
Its endpoint enumeration is complete since |v|<=5. Every coefficient
is enumerated from the remaining budget and trace congruence.
The thirteen-depth survivor counts are
4,7,16,17,25,38,50,8,4,3,2,1,0.
The unique depth-twelve prefix and final trace are asserted separately.

The full finite bridge is n=4,8,12,20,24. All27 modular factors are
proved irreducible by the Rabin test, checked distinct, and multiplied
back to their polynomial. These are the only remaining degrees after
the written odd-degree, n=2mod4, and n>26 arguments.
The tree and complete bridge are proof inputs, not extrapolations.

Separate diagnostics verify 64 local polygons, 40 different towers,
five high-degree Herbrand identities, and exact global inequalities.
The standalone dyadic_tame_three_checks.json records all seven exact
Odlyzko comparisons and the exhaustive inertia/degree table.
The root agent independently enumerated in the other variable order
and obtained identical tree counts and prefix. Two specialist agents
independently audited the complete written proof, including the new
high-degree local extension. The final tame-three quotient lemma was
also independently audited after direct inspection of Odlyzko's original
tables. No substantive gap was found.

Replay:

    python scripts/galois_completion_20261213/classical/verify_perron_sixteen.py

Standalone quotient certificate:

    python scripts/galois_completion_20261213/classical/verify_dyadic_tame_three.py
