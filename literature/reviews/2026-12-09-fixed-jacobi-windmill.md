# Complete fixed Jacobi, Zernike and windmill families

Review date: 9 December 2026. Author: Khai-Hoan Nguyen-Dang.

## Completed mathematical scope

For each fixed a in {1,2,3,4,5}, both Jacobi polynomials P_n^(a,0) and
P_n^(0,a) are irreducible over Q for every n >= 1. The exact group is S_n,
apart from the cyclic cubic at (a,n)=(4,3). Each Zernike residual
R_(2n+a)^a(X)/X^a is irreducible, with full signed permutation group
C_2 wr S_n except C_4 at (2,2) and C_2^3 semidirect C_3 at (4,3).
The latter group is isomorphic to C_2 x A_4 and has order 24.

The catalogue has two complete records restricted to these parameters.
The unrestricted integral Jacobi and all-order Zernike records remain
Partial. The Gauss–Radau record is complete. All exceptional actions are
stated in the catalogue and proved in the individual chapters.

The new windmill theorem covers every odd prime p whenever n > 2,
n = 2 mod 8, and every prime divisor of n-1 is 3 or 5 mod 8. The polynomial
(1+pX)^n+X is irreducible. Its exact group is A_n if
p*n^n+(n-1)^(n-1) is a square, and S_n otherwise. In particular, all degrees
9^s+1, 25^s+1, 33^s+1 and 65^s+1 (s >= 1) are covered. For the degrees
65^(2s+1)+1 (s >= 0), the group is always S_n.

An explicit A_34 example is accompanied by a complete recursive proof that
its 53-digit coefficient is prime. This establishes that the alternating
branch of the classification actually occurs.

## Mathematical review

The Jacobi proofs use the projective moment and real resultant framework of
Nguyen-Dang, *Arithmetic of Jacobi polynomials*, arXiv:2611.35364v1. They
specialize every constant and explicitly include nonintegral roots and the
reciprocal calculation. Endpoint normalization removes the denominator loss.
The fourth and fifth parameter proofs retain prime divisors of the central
numerators rather than assuming those primes absent. Their costs cancel
against the corresponding archimedean factors. An explicit monotone
inequality covers all sufficiently large degrees; exact finite certificates
cover every remaining degree.

The quotient-group proofs separately establish primitivity, the prime
cycle, and the odd discriminant valuation. The parameter-five proof uses
a larger interval, allowing a nonunit leading coefficient. The first Newton
edge still yields a totally ramified degree-p factor; Cauchy's theorem and
n < 2p give a single p-cycle without assuming the other factors unramified.
The additional 3p term in the discriminant contributes an even amount.
The Ramaré–Rumely maximum errors at both endpoints use the same upper
argument, including the crossover at 10^10.

The signed groups are not inferred merely from irreducibility of the Jacobi
quotient. Supported tame inertia supplies sign vectors; the even-order
arguments also compare the root-product squareclass with the quotient's
unique quadratic subfield. The small missing intervals and both exceptional
groups have separate exact proofs.

For windmills, the local decomposition group fixes one root and is transitive
on the other n-1 roots even at wild coefficient primes. For p dividing n-1,
quadratic reciprocity produces an odd discriminant valuation away from p;
the sole double reduced root then gives a transposition. For p coprime to
n-1, the tame (n-1)-cycle and Jones's classification give alternating
containment. The congruence hypotheses exclude every proper exceptional
degree. The dependence of this branch on the classification of finite simple
groups is stated explicitly.

The complete mathematical arguments were independently read and cross-checked.
Every finite verification program was executed successfully. This is an
unrefereed Atlas proof record, not a claim of journal publication or historical
priority.

## Exact finite verification

| Fixed parameter | Infinite irreducibility range | Modular degree cases | Reductions | Irreducible factors |
|---|---:|---:|---:|---:|
| 1 | n >= 220 | 24 | 63 | 232 |
| 2 | n >= 300 | 48 | 140 | 570 |
| 3 | n >= 320 | 44 | 138 | 565 |
| 4 | n >= 400 | 85 | 283 | 1,277 |
| 5 | n >= 420 | 95 | 300 | 1,345 |
| Total | | 296 | 924 | 3,989 |

Other degrees below the thresholds satisfy explicit Eisenstein criteria,
exact integer inequalities, or the linear case. These are exhaustive
partitions, not samples. The counts above concern irreducibility; separate
factorizations certify the small quotient and signed Galois groups.

The verifiers reconstruct coefficients, check complete modular products,
squarefreeness, degree preservation, and each factor's irreducibility by the
Frobenius/gcd criterion. Intersections of the possible proper factor degrees
prove rational irreducibility. The five Jacobi verifiers and both windmill
verifiers use only Python's standard library. The degree-34 checker verifies
fifteen recursive Pocklington nodes, the exact discriminant square, and four
Frobenius witnesses.

## Primary sources and predecessor comparisons

- Nguyen-Dang, *Arithmetic of Jacobi polynomials*,
  https://arxiv.org/abs/2611.35364v1: Lemmas 2.2–2.7 and the eventual
  context of Theorem 1.3. The new fixed-family proofs do not treat the eventual
  theorem as an all-degree theorem.
- NIST DLMF, https://dlmf.nist.gov/18.5 and
  https://dlmf.nist.gov/18.16.E19: exact coefficient normalization and
  discriminant identity.
- Hanson, *On the product of the primes* (1972), Theorem 1, p. 33,
  https://doi.org/10.4153/CMB-1972-007-7: lcm(1,...,n) < 3^n.
- Nagura, *On the interval containing at least one prime number* (1952),
  theorem on p. 180, https://doi.org/10.3792/pja/1195570997:
  a prime between x and 6x/5 for x >= 25.
- Ramaré–Rumely, *Primes in arithmetic progressions* (1996), Theorems 1–2,
  printed p. 398, https://ramare-olivier.github.io/Maths/rumely.pdf:
  the modulus-one maximum-error constants 2.072 sqrt(x) and 0.000213 x.
- Jones, *Primitive permutation groups containing a cycle*,
  https://arxiv.org/pdf/1209.5169: Theorem 1.1 for the classical prime-cycle
  result and Theorem 1.2(2) for the n-1 cycle. The projective exception has
  degree p+1 with p prime, not an unrestricted prime power.
- Cohen–Movahhedi–Salinier, *Double transitivity of Galois groups of trinomials* (1997),
  Theorem 1.3 and section 5, Example 1,
  https://www.impan.pl/shop/en/publication/transaction/download/product/109606:
  predecessor inertia, prime-constant irreducibility, and double-transitivity
  arguments. The new mod-eight windmill criterion is separately derived.
- Janssen, *Computation of Hopkins' 3-circle integrals using Zernike
  expansions* (2011), equation (18), p. 4,
  https://doi.org/10.2971/jeos.2011.11059: the Zernike–Jacobi identity.

## Earlier Zernike conjecture identified

Predrag (Peđa) Terzić, *Irreducible Polynomials* (January 2022; author-uploaded
22 February 2022), Claim 0.32, p. 3, explicitly conjectures irreducibility of
R_N^3(X)/X^3 for every odd N > 3. The author-uploaded full text is at
https://www.researchgate.net/publication/358232354_Irreducible_Polynomials .
The order-three theorem proves precisely this conjectural family, by taking
N=2n+3, and additionally supplies the full signed Galois group. The integer
polynomial is primitive because its value at one is one, so the Q-irreducibility
statement agrees with the original formulation over Z. This attribution is
now included in the proof and current catalogue record. It does not claim
that the conjecture had no intervening solution.

## Existing theorems independently audited

The Catalan and central-binomial all-degree statements are attributed to the
inspected Taylor manuscript, with Seki's Catalan irreducibility and Wei's
predecessor contribution kept explicit. The four Kaneko–Zagier theorems are
attributed to arXiv:2611.35364v1. Original finite programs are pinned by hash,
and independent computations close every finite range used by the audit.
No complete Lean build is claimed. The normalized rational geometric-sum
theorem is attributed to the current unrefereed manuscript *Galois groups of
geometric-sum pencils*. The unrestricted complex-coefficient exception
remains partial.

Concurrent updates already published on main were preserved: the cube-root,
half-integral and general-binomial Taylor results, the original Radau and KZ
chapters, and the generic Tutte parallel-extension theorem. The additional
Radau and KZ chapters use distinct slugs. The specialized bundled-cycle
corollary does not replace or weaken the generic Tutte theorem.

The catalogue's mathematical Proved labels are separate from the question
index's publication-aware Claimed/Settled convention. The KZ and Katz–Rivin
questions retain Claimed where the available complete proof is unrefereed.

## Publication checks

The updated site builds 216 rendered HTML pages and 110 proof chapters.
All local links, source anchors, citation keys, and mathematical rendering are
checked by the normal release gate. The new verifiers are included in both
GitHub workflows. Only rendered pages and required display assets enter dist;
author manuscripts, PDFs, data exports, JSON certificates, and verification
programs remain excluded from the published website.
