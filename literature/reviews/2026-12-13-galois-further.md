# Further complete Galois classifications

Research continuation, 13 December 2026. The complete proofs below treat
explicitly quantified infinite scopes. They distinguish actual arithmetic
polynomials over the rational numbers from families with a transcendental
parameter. The encompassing unresolved problems retain their partial status.

## Principal results

| Family | Completed scope and exact conclusion |
|---|---|
| Daubechies | Full symmetric group in every odd degree with at most two distinct prime divisors; also every odd degree of radical at most 1200, or least prime divisor at least \(12\omega(n)+1\). |
| Daubechies input powers | Every positive input power in the completed odd-degree classes. Complete rotation kernel, explicitly evaluated symmetric/cyclotomic quotient, and the possible nonsplit parity extension. |
| Quadratic-seed Stern cubics | Every prime coefficient, every admissible second parameter and every input power: complete arithmetic action, exceptional square-class curve and cyclic cubic conductors. |
| Meixner, independent proof supplement | Every positive shape when \(n\le20\) or \(\gcd(n,d,2)=1\), and 182 rational shapes in every degree and power. These geometric ranges are already contained in the concurrent 2,198-shape edition. The supplement gives an independent proof and explicit rational constant-field calculations. |
| Meixner–Pollaczek | Explicit distinguished-shift corollary of the Meixner theorem, including rational imaginary-axis forms and exact arithmetic actions. |
| Wall and q-Charlier | Every nonpositive spectral shift in the stated positive-base ranges, every degree and input power, and the stated branch-cover class: full geometric and arithmetic wreath actions. |
| Charlier and Laguerre | Every stated nonpositive shift and parameter cover with the prescribed real branch values: complete preservation of groups, constants and factor orbits, including the exceptional quadratics. |

Here \(\omega(n)\) counts distinct prime divisors. Every parameter
restriction and boundary is stated in the corresponding theorem. The
branch-intersection argument is a shared method, not an additional
polynomial family. No historical-priority claim is made.

## Comparison with the concurrent Atlas edition

The research began from the earlier 13 December catalogue and was integrated
with upstream commit `e676303`, which includes the separate completion edition
`8a672bd`. That edition already proves the Meixner theorem for all positive
shapes in the same parity range, and for 2,198 rational shapes in every degree
and both parameter conventions. Its shape condition is
\(v(u+21v)\le1331\) for \(a=u/v>0\) in lowest terms.
The 182 shapes proved independently here satisfy that condition, and the
additional degree-dependent prime criterion is also implied by the concurrent
proof. Accordingly, the Meixner chapter is an independent arithmetic and
proof supplement; it does not create a duplicate catalogue scope or replace
the stronger current theorem. The Pollaczek statement is identified as a
corollary. All concurrent family organization, proof chapters and verification
gates are retained.

## Proof structure and verification

The Daubechies argument combines two local inertia cycles with explicit
prime counts. Counting only the incompatible intersection of two residue
classes completes all odd degrees \(p^a q^b\). Exact certificates
cover all degrees left below the analytic thresholds: 6,453 in the
bounded-radical bridge and 3,143 in the two-prime bridge. Their overlap
is harmless; these are exhaustive ranges, not sampled evidence.

The input-power theorem has no restriction on the prime divisors of the
exponent. A one-residue prime-selection lemma, with an exhaustive bridge
covering 1,224 small odd degrees, proves independence for every odd prime.
Permutation coinvariants and a dihedral-quotient obstruction settle all
binary towers. The exact group includes the quadratic norm relation and
does not assume that the resulting extension splits.

The Stern proof classifies every square-class exception, saturates all
prime-power relations, and computes the cyclic cubic conductor by a local
Eisenstein-integer calculation. Its finite examples are diagnostics of
the formulas; the preceding proof is uniform.

The Meixner Wronskian argument excludes every odd perfect-power fiber.
Eight symbolic square-fiber certificates cover the remaining even
degrees from six through twenty, uniformly in the shape variable.
A prime-reduction argument then completes every degree for
\(\{u/v>0:(u,v)=1,\ u+20v\le110\}\), including all integer
shapes from one through ninety.

The Wall proof uses a dual recurrence, real interlacing and a private
simple parameter zero to prove the entire Kummer kernel. Branch-locus
separation then preserves complete geometric and arithmetic groups
under covers of arbitrary length. It is applied to the entire powered
splitting field, including every extra branch point introduced by roots.

Every main argument was independently reviewed. The accompanying programs
separate exhaustive proof certificates from bounded normalization and
example checks. These research notes are not a claim of formal Lean
verification. The complete sources and replay commands accompany the report.

## Remaining limits

The unrestricted Daubechies alternating/symmetric conjecture, higher
quadratic-seed Stern degrees, and the remaining even-degree/even-power
Meixner scopes are not resolved here. Arbitrary complex q-bases and
arbitrary rational parameter maps also require their own analysis.
No function-field theorem is asserted at every numerical specialization.

## Acknowledgement

Prepared for Khai-Hoan Nguyen-Dang, with acknowledgement of the support
of the Morningside Center of Mathematics, Chinese Academy of Sciences.
Classical source results and the previous Atlas seed theorems are
identified at the steps where they are used.
