# Independent audit of the singular Meixner classification

**Verdict: PASS.** The theorem, including its arithmetic group and all stated
boundary cases, follows from the proofs in the chapter and retained appendix.
No mathematical correction was required. This audit concerns the exact scope
stated in the theorem: integral shape `-j`, index `n >= j+1`, spectral map
`X^d+B` with `0 <= B <= j`, and either stated power convention for the native
parameter. The broader arbitrary-affine theorem has the explicit finite
constant field stated there; its field degree is not claimed to have the same
integer-grid conductor formula.

Audited files:

- `../graph/meixner_singular_joint_groups.tex`
- `../graph/meixner_positive_retained_appendix.tex`

The source SHA-256 values are recorded in
`audit_meixner_independent.json`. The companion script was written separately
and does not import either of the chapter author's verification programs.

## 1. Singular factorization and boundary cases

For `n=j+s+1`, the terms with `r<=j` vanish in the finite defining sum. Writing
`r=j+1+v` gives the identity

\[
Q_{n,-j}(Y,p)=Y^{\underline{j+1}}
Q_{s,j+2}(Y-j-1,p).
\]

The binomial/rising-factorial coefficient identity in the proof is exact.
For a grid shift `B`, the moving shift `B-j-1` is strictly between `-j-2`
and `0`; it therefore avoids both exceptional positive-shape shifts. At
`p=0`, the moving roots in the original coordinate belong to the grid
`j+1,...,n-1`, disjoint from the fixed grid `0,...,j`. Thus no fixed and
moving factors coincide identically. Exactly one fixed factor is `X^d`;
all other fixed roots and every moving root are simple over the function
field. The cases `s=0`, `j=0`, and `j=s=0` are separately and correctly
handled. In particular the pure monomial has trivial splitting field even
when `d>1`.

The linear moving factor has a simple nonzero zero in the direct power
coordinate, and disjoint simple nonzero zeros and poles in the native
coordinate. These valuations remain simple after every stated parameter
power. They prove the degree-one residual assertions directly.

## 2. Prime radicals and the closed rank table

The positive-radical lemma is valid: if `x>0`, `x^d` is rational, and `x`
lies in an abelian extension of the rationals, then `Q(x)` is real and
Galois. Every conjugate is a real root-of-unity multiple of `x`, so its
degree is at most two and `x^2` is rational.

Consequently, a relation among the classes of distinct rational primes in
`Q(zeta_N)^*/Q(zeta_N)^{*d}` has only zero exponents for odd `d`. For even
`d`, every exponent is either `0` or `d/2`. The corresponding positive
radical is precisely the square root of the product of the selected
primes. The quadratic conductor criterion then gives all relations, with
no higher-order or odd-order relations omitted.

The criterion `D_h | N` is correct at the subtle 2-adic boundaries:

| 2-adic valuation of `N` | Permitted positive squareclasses |
|---|---|
| 1 | Odd supported squareclasses congruent to 1 modulo 4 |
| 2 | Every supported odd squareclass |
| at least 3 | Every supported odd squareclass and, when available, the independent class of 2 |

At valuation one the congruence is a single independent condition exactly
when an available odd prime is 3 modulo 4. This proves the claimed rank
`t_0-epsilon`; the other rows follow immediately. Odd `d` has no relations
irrespective of the 2-adic valuation of `N`.

For every cyclotomic automorphism `u`, the Kronecker-character conditions
are compatible affine parity equations on the prime phases. There are
exactly `d^{pi(M)}/2^r` solutions. The resulting tuple count equals the
Kummer degree multiplied by `phi(N)`, so all displayed automorphisms
exist. Negative fixed roots use `zeta_{2d}`, producing exactly the
additional phase `(u-1)/2`; this expression is well defined modulo `d`.

The actual grid generates precisely the asserted field: for `B=0` it
contains a root of every positive integer up to `j`; for `B>0` it contains
the roots of `-1` and at least one of `a,-a` for each `1<=a<=M`. Division
by `zeta_{2d}` recovers the positive radicals. The reverse containment is
immediate by prime factorization.

## 3. Audit of the retained moving theorem

The proof is substantial; the following delicate points were checked
separately rather than assumed from its prior inclusion in the Atlas.

1. **Seed irreducibility and smoothness.** Eisenstein in the parameter,
   at the divisor `Y=0`, applies because the leading parameter
   coefficient is the nonzero constant `(a)_n`, every lower coefficient
   is divisible by `Y`, and the constant coefficient has valuation one.
   The parameter ODE rules out `Q=Q_p=0` away from its endpoints. The
   split endpoint fibers and the distinct Laguerre slopes give smoothness
   everywhere on the projective curve.

2. **The positive connection formula.** The beta-integral substitutions,
   Euler transformation, and endpoint coefficients have the correct
   signs and exponents. In particular reflection gives
   `(-1)^{n+1} sin(pi*y)/pi` as the coefficient of the integral term.
   The two independent solutions have positive values in the stated
   range, and the Wronskian argument makes their ratio strictly
   decreasing in the parameter.

3. **Strict concavity and the isolated transposition.** The logarithmic
   curvature bound for the positive series has the stated direction.
   After translating the truncated density to equalize its mean with
   the beta-prime density, the derivative of the logarithmic density
   ratio has a strictly decreasing bracket. Equal mass and equal mean
   exclude a one-crossing sign pattern. The resulting two-crossing
   comparison proves the variance inequality. Both trigamma arguments
   exceed one on the top interval. Hence the strict concavity constant
   is valid. The difference equation propagates negative values to all
   lower allowed intervals, and root counting excludes simultaneous
   collisions or earlier collisions on the chosen path.

4. **Primitivity.** The two top labels are in the same block. Among the
   `h` largest labels they occupy at most `h-1` blocks; a block avoiding
   all of them therefore exists. Its trace vanishes to order at least
   `h+1` after subtraction of its value at zero. The invariant product
   has degree at most `h` by the pole bound. It cannot vanish identically,
   since that would force every block trace to be the same constant,
   contradicting the nonconstant total trace. The contradiction proves
   primitivity and hence the full symmetric seed group.

5. **Central-extension ratio descent.** For odd radical prime, the
   involutory lifts can be normalized uniquely. For radical prime two,
   every transposition fixes another radical, forcing its lift's square
   to be trivial. Disjoint transpositions have a common fixed block when
   the seed degree is at least five, so their central commutator is
   trivial. Recursive sign changes arrange the remaining Coxeter
   relations. The resulting complement and its point-stabilizer
   character give the claimed descent by the normal-basis theorem.

6. **The bounded-pole contradiction.** At every norm zero the local
   parameter `Y-B` has order one. This forces the radical prime to be
   coprime to the seed degree and determines the rational twist class.
   The descended function has no affine poles and bounded poles of
   order `floor(n/ell)` at every infinity point. The polynomial
   representative argument follows from smoothness and the squarefree
   top homogeneous form. Its forced identity first gives remainder
   degree one. Squarefreeness of the derivative of the falling
   factorial excludes radical primes at least three; distinct critical
   values in odd degree exclude the remaining square case.

7. **Norm and sign obstruction.** Any nondiagonal invariant relation
   would contain all coordinate differences. A remaining diagonal
   relation can only be the quadratic discriminant class. Its infinity
   valuation forces even degree, and reflection forces `B=-a/2`.
   At the first collision all spectral roots are positive, so this
   negative shift cannot vanish there while the discriminant has a
   simple zero. This excludes the last relation.

8. **Small degrees and power base change.** The exact small-degree
   elimination certificates were rederived independently below. The
   two native endpoint grids are disjoint, so at least one endpoint
   avoids a fixed spectral shift and makes the radical field unramified.
   Every nontrivial subcover of a parameter-power cover ramifies there.
   For direct powers at positive grid shifts, a private negative
   parameter place persists and isolates all radical coordinates.

The arithmetic upper bound is the full semilinear wreath action. The
geometric kernel already fills its identity-cyclotomic fiber; surjectivity
on cyclotomic constants fills every other fiber. This proves that no
additional arithmetic constants occur in the moving field.

## 4. Exact gluing

The moving field is regular over its exact constant field `Q(zeta_d)`.
Characteristic-zero regularity gives linear disjointness from any
algebraic constant extension. Therefore its intersection with the fixed
grid splitting field, after adjoining the parameter, is exactly
`Q(zeta_d)(t)`. The arithmetic fiber product and the unrestricted moving
phases follow. This argument also proves that the final constants are
exactly the fixed-grid field, not merely a known subfield of them.

## 5. Independent exact checks

The companion script passed:

- **80** symbolic identities for the seed equations, reflection, trace,
  endpoint values, Laguerre homogeneous form, and Eisenstein valuations;
- **66** singular factor identities;
- **65** exact number-field compositum degrees, computed by the
  primitive-element algorithm, up to degree **128**;
- **3,492** group products across **9** independently enumerated
  arithmetic constant actions;
- an alternative exact private-branch witness in each seed degree
  **2, 3, 4**.

For the last item, the remainder coefficients were normalized by removing
their polynomial contents in `Q[a][B]`. Every denominator and removed
content was checked by exact Sturm counting to have no strictly positive
real root. The resultant of the first two normalized coefficients alone
has all nonzero coefficients of one sign:

| Seed degree | Resultant degree in shape | Nonzero coefficient count |
|---|---:|---:|
| 2 | 2 | 2 |
| 3 | 39 | 24 |
| 4 | 237 | 157 |

Thus it cannot vanish at any positive real shape. This independently
certifies the same private-branch conclusion without relying on the
reported gcd of the full list of resultants. The signs can depend on
normalization and do not affect this conclusion.

These exact checks support the derivations and catch transcription
errors; the infinite-parameter assertions rest on the proofs audited
above.

## 6. Primary references checked

- J. S. Milne, *Fields and Galois Theory*, version 5.10, Theorems 5.18
  and 5.30: <https://www.jmilne.org/math/CourseNotes/FT.pdf>.
- P. Moree, *On the distribution of the order and index of g modulo p
  over residue classes III*, Lemmas 1 and 2:
  <https://arxiv.org/pdf/math/0405527>.

The conductor and Kronecker-action claims used here are unconditional
algebraic lemmas. The analytic distribution results elsewhere in Moree's
paper, some conditional on GRH, are not used.
