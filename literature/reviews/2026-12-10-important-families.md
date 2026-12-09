# Three further complete polynomial proofs

**Review date:** 10 December 2026 (Asia/Shanghai).

This continuation adds three proof chapters and four precisely scoped complete
catalogue records. Its mathematical reviews were independent of the authors of
the individual chapters. The notes remain unrefereed research deductions and
attributed applications; no historical-priority claim is inferred from a
literature search.

## Lommel polynomials

For the recurrence `h_(n+1)=(2n+1)Xh_n−h_(n−1)`, every `h_(2m)` is irreducible.
The even-part identity permits the strong coefficient theorem of
Filaseta–Trifonov, whose hypotheses allow zero interior multipliers. The
degree-`m` reciprocal-square quotient contains `A_m` in every degree: a
factorial Newton-polygon argument and Nagura's prime theorem handle the
unbounded range, and complete exact certificates handle the finite remainder.

Eliminating the odd component of the Bessel equation gives a fourth-order
equation with leading coefficient `X^4`. At a prime larger than the polynomial
degree, this bounds every nonzero residual root multiplicity by three. An
explicit tame-inertia power therefore isolates an even, nonconstant vector in
the sign kernel. Its alternating-group conjugates generate the entire
even-weight space. Quadratic-subfield theory then gives an exhaustive exact
group formula using two integer square tests. An additional dyadic calculation
gives the full wreath product at all indices congruent to four modulo eight.

The fourth-order Lommel equation is classical: Watson (1922), §9.61,
equation (6), p. 297, records it and credits Hurwitz and Nielsen. The chapter
derives this specialization directly and uses it to bound residual cluster
multiplicities before isolating the supported inertia element. The equation
itself is not claimed as a new identity.

The checker verifies the recurrence and differential identities through the
finite bridge, 67 Newton polygons, five modular factorizations with 13
irreducible factors, small signed groups, dyadic congruences and independent
discriminant determinants. The unbounded assertion is proved in the text.

## Elliptic division and modular polynomials

For every integer `t`, the curves

```text
y²+y = x³−x+3t
y²+y = x³+x²+3t
```

are Serre curves. The proof first verifies semistability and excludes signed-square and cube
discriminants, using a residue modulo eight and two elementary coprime-factor
arguments. A direct obstruction modulo eight proves that the two-torsion
cubics are irreducible, and their nonsquare discriminants give the full
mod-two image. The noncube arguments verify the hypothesis at three in
Serre's Proposition 21. Complete parity cases at two and constant point
counts at three exclude every remaining exceptional prime other than five. At five, the projective Frobenius orders four and six
force the full projective image, and the sixth Frobenius power supplies the
whole scalar center. No unverified fifth-power condition is used.

Two supported Tate-inertia subgroups separately generate the special linear
groups modulo 8 and modulo 9. The determinant gives the full image modulo 72,
so Jones's published Lemma 5 applies. Its exact finite-level formula supplies
the quadratic sign–determinant relation precisely when `2|d|` divides the
level, with `d` the fundamental discriminant of the two-torsion field.

The primitive-vector action modulo one global sign proves both irreducibility
and the exact primitive division-polynomial group. The primitive cyclic-line
action does the same for the specialized modular polynomial. Non-CM
endomorphisms prove that its quotient j-invariants are distinct. All torsion
levels, including composite and bad-prime-power levels, are covered, together
with all quadratic twists and the curves of discriminants 389 and 5077.
The full nonprimitive division polynomial factors by exact torsion order.

The seeds at `t=0` are classical examples of Serre. Their original source and
the explicit later attribution by Cojocaru–Grant–Jones are recorded. The
parameter families here are applications of those established tools, with no
claim of historical priority. In particular the proof does not claim that
arbitrary non-CM curves have the same maximal image.

Daniels, *An infinite family of Serre curves*, JNT 155 (2015), Theorem 1.6,
studies the related surface `Y²+XY=X³+u`. The rational change
`X=x/4`, `Y=(2y+1−2x)/16` sends the second family to
`u=(12t+1)/256`. This earlier surface is explicitly credited; the proof of
every integer parameter here is the independent argument in the chapter.

## Frobenius–Euler cubic

For every rational shape `u` other than `0,1,-1`, the cubic is irreducible
with exact group `S3`. At `u=0` it is `(X−1)^3`; at `u=−1` it is a rational
linear factor times an irreducible quadratic of discriminant 3. The generating
function excludes `u=1`.

A rational root gives a rational point on `Y²=X³−51X+142`. The chapter proves
that this curve has exactly the points `O,(3,4),(3,−4)`. Its explicit descent
proves an integral basis and class number one, determines the full unit group
from 405 rigorously bounded norm candidates, reduces the norm-square images to
four classes, and rules out the three nontrivial classes by nine parity rows.
Mordell–Weil finite generation and torsion injection at good reduction finish
the point computation. The cubic discriminant is nonsquare by a separate
congruence modulo three.

The checker uses integer and rational arithmetic only. Its finite searches
have proved exhaustive bounds and do not substitute for rational-point
completeness. The general all-degree Frobenius–Euler record remains partial.

## Publication and reproducibility

The three source chapters, manifests and exact finite data are in
`content/named-updates/2026-12-10-important/`. Run:

```sh
python3 scripts/check_lommel_half_even_complete.py
python3 scripts/check_elliptic_all_levels.py
python3 scripts/check_frobenius_cubic_complete.py
npm run build
npm run check
node --test scripts/named-polynomials.test.mjs
```

Both validation and publication workflows require the three new verifiers in
addition to the seven existing complete-family jobs and the established full
build/check gate. Generated page and link counts are reported by the build,
and deployment checks the published pages against the built files. Website
downloads remain disabled; source and certificate paths are checked for 404.
