# Source comparison, parallel-work overlap and retained arithmetic supplement

Initial baseline inspected: Atlas worktree `atlas-galois-round3`, commit
`3dbfaf2`, 13 December 2026. While this investigation was in progress,
upstream commit `8a672bd` added `meixner-2198-shapes-all-powers.html`;
it was present in `origin/main` at `e676303` when the work was reconciled.
The stronger upstream result is retained intact. The broad arbitrary-
complex-shape records remain partial.

## Concurrent upstream result and exact overlap

The upstream manuscript `meixner_complete_groups.tex` explicitly proves
both native and direct parameter conventions for every positive real
shape whenever `n<=21` or `gcd(n,d,2)=1`. This is exactly the same
uniform geometric range as `n<=20` or `gcd(n,d,2)=1` here, because 21
is odd. Both works use a Wronskian divisibility argument, the simple
fiber at parameter one half, and exact square-fiber certificates
through degree twenty. Our alternate certificates use parity reduction
and degree-preserving coprime resultants modulo 101.

The 182-shape set here is a strict subset of upstream's 2,198 shapes.
Indeed `u+20v<=110` implies `v<=5` and
`v(u+21v)<=v(110+v)<=575<1331`, whereas upstream allows
`v(u+21v)<=1331`. The degree-dependent condition here also follows
from the upstream local-prime argument: `v<=n/2` and
`u+(n-1)v<n^2/4` imply `v(u+(n-1)v)<n^3/8`; three upper-half primes
supply the upstream obstruction in even degrees at least 22, while
odd indices were already included uniformly.

Accordingly, this package does not add a duplicate Meixner catalogue
record or highlight. Its main note is a parallel proof and an explicit
rational arithmetic supplement. The rational-radical degree and
Kronecker-character table evaluates the constant-field automorphisms
in the upstream action without leaving an auxiliary field automorphism
group to compute. This is an application of the previously audited
Atlas constant-field lemma, not a historical-priority claim.

The separate Pollaczek entry is an explicitly credited corollary of
the Meixner theorem and the classical finite-series transformation.
It keeps its displayed smaller rational-shape range and does not
replace, narrow, or claim priority over the stronger Meixner result.
The imaginary-axis normalization proves that rational fixed data
already give coefficients over `Q(T)`, with no auxiliary adjoining
of `i`.

## Earlier complete statements retained

* `meixner-positive-shape-groups.html` proves the symmetric spectral
  seed for every positive real shape, including both parameter-power
  conventions.
* `meixner-all-complex-shifts.html` completes every shift except
  `B=0,-a`, with the full wreath group, and gives the ratio-descent
  lemma used in the current note.
* `meixner-distinguished-shift-groups.html` gives the exact norm-index
  group at those two distinguished shifts for `n<=4` or
  `gcd(n,d,6)=1`. Its remaining explicit obstruction is a possible
  square or cube spectral fiber when the common prime divides the
  seed degree and the spectral exponent.
* `meixner-six-integer-shapes.html` completes every degree and every
  shift for the integer shapes one through six. Its local
  upper-half-prime and quadratic direct-power arguments are credited
  where reused; neither is represented as a new classical result.
* `meixner-pollaczek-positive-shape-groups.html` gives the positive-shape
  symmetric seed and every shift except the two distinguished shifts
  `±iλ`. The exact finite-series Meixner transformation is established
  there and in the classical definitions.

## Retained independently proved calculations

1. A sharp Wronskian divisibility argument excludes every odd
   perfect-power fiber for every positive real Meixner shape. For
   exponent three, equality of degrees forces the parameter to one
   half, where positive Pollaczek orthogonality gives simple roots.
   This completes the two norm origins whenever the seed degree or
   the spectral power is odd.
2. Eight exact symbolic square-fiber certificates cover every even
   degree from six through twenty, uniformly in the complex shape
   variable away from the explicitly excluded divisors. Positive
   shapes avoid every excluded divisor. Two resultants in the shape
   variable have degree-preserving coprime reductions modulo 101.
   This is a finite algebraic proof, not sampled evidence.
3. The rational version of the upper-half-prime lemma, combined with
   the classical value `R3=17`, proves every degree and every power
   for the 182 reduced positive rational shapes `u/v` with
   `u+20v<=110`, including integers one through ninety. A separate
   explicit degree range is proved for arbitrary positive rational
   shapes: `n>=21`, `v<=n/2`, and `4(u+(n-1)v)<n^2`.
4. The saturated radical lattice, both parameter-power conventions,
   exact constants and every arithmetic root permutation are fully
   determined throughout those scopes. The rational radical rule is
   the previously audited constant-field lemma, now applied to the
   explicit Meixner norm constant. There is no unresolved rank or
   conductor in the arithmetic statement.
5. The exact transformation completes both distinguished Pollaczek
   shifts in the corresponding scopes. The displayed imaginary-axis
   normalization has rational coefficients for rational fixed data,
   so its arithmetic theorem is over `Q(T)` without an artificial
   adjoining of `i`.

## Scope boundaries after reconciliation

The broad catalogue entries `meixner-fixed-shape-coordinate-powers`
and `meixner-pollaczek-fixed-shape-coordinate-powers` include arbitrary
complex shapes. Their partial group statuses are not changed. For an
arbitrary positive real shape, even seed degrees greater than twenty
with even spectral exponent are not claimed complete unless they
satisfy the stronger upstream 2,198-shape theorem, its explicit
local-prime criterion, or another separately proved hypothesis. Numerical parameter specializations are not asserted to
retain the function-field groups.

## Primary literature inspected

* NIST DLMF §§18.19, 18.20.7, 18.20.10, and 18.22: standard finite
  definitions, positive orthogonality and recurrence/difference
  equations. <https://dlmf.nist.gov/18.19>
  <https://dlmf.nist.gov/18.20> <https://dlmf.nist.gov/18.22>
* Jonathan Sondow, *Ramanujan Primes and Bertrand's Postulate*,
  American Mathematical Monthly 116 (2009), 630–635. The author
  version records the precise Ramanujan-prime interval convention
  and the value `R3=17`. <https://arxiv.org/abs/0907.5232>
* Brian Conrad, *Quadratic characters associated to quadratic fields*,
  Lemma 1.1 and Theorems 3.3–3.4, for the conductor and character
  input in the exact rational-radical table.
  <https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf>
* J. S. Milne, *Fields and Galois Theory*, for normal bases and
  Kummer theory. <https://www.jmilne.org/math/CourseNotes/FT.pdf>

The wording distinguishes classical inputs, previous Atlas proofs,
and deductions in this research continuation. No historical-priority
claim is made.
