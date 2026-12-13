# Independent audit: Section 8, all Krawtchouk shifts

**Reviewed source:** `/tmp/atlas-round4/complex_meixner/complex_meixner_krawtchouk.tex`, Section 8 and the earlier lemmas it invokes.  
**Verdict:** **PASS. No mathematical error or omitted exception found in the stated scope.**  
**Scope checked:** every complex affine shift at a strict cutoff `N>n>=2`, all positive coordinate powers, both direct and transformed parameter powers; and every nongrid complex shift at every admissible complex shape in seed degrees 2 through 5.

## 1. Strict-cutoff grid shifts

The recurrence (8.2) has the correct signs and coefficient `j(N-j+1)p(1-p)`. For `0<p<1` its Jacobi matrix is real symmetric with nonzero adjacent entries, so all seed roots are simple. Sorted continuity connects the endpoint roots `i` to `N-n+1+i`. When `N>n`, the intervals `(i,N-n+1+i)` overlap and their union is exactly `(0,N)`; no monotonicity of the individual roots is required for this intermediate-value argument.

At any such crossing, the parameter ODE implies `Q_p(B,p_B)!=0`: a simultaneous zero with `Q` away from 0 and 1 would make the entire fixed-B polynomial vanish, contradicting its nonzero leading coefficient `(a)_n`. Since the spectral root is also simple, the shifted root has a zero of order one. All other shifted roots are units. The resulting private valuation gives one independent full cyclic radical coordinate, and conjugation by the seed S_n gives the complete kernel.

This covers every endpoint-grid value other than 0 and N, and also the center N/2. The strict inequality on the cutoff is correctly retained. At `N=n` the intervals only touch and miss the interior integers; the manuscript does not silently extend this argument to that boundary.

## 2. Nongrid shifts in seed degrees at least five

The condition (8.1) precisely makes the norm polynomial `N_B(p)=Q(B,p)` nonzero at both split endpoint fibers. It has degree n with leading coefficient `(a)_n`, and all its zeros are simple by the parameter ODE. Thus all its zeros avoid 0 and 1.

I checked the invocation of the ratio-descent lemma. For `n>=5` the lemma needs no extra simple-branch condition. Its central-extension proof is included earlier in the same manuscript: lifts of disjoint transpositions have a common fixed radical, their commutator is trivial, and the Coxeter relations can be normalized. The point-stabilizer character extends to S_n and the normal-basis eigenvector gives the claimed root-field relation. No unpublished prior lemma has to be imported.

The subsequent divisor calculation is correct. At the unique point above a norm zero with `Y=B`, `Y-B` is a local parameter because `Q_p!=0`. Its ramification index e obeys `e d_c=1 mod l`; every other index above that parameter is divisible by l. Summing indices proves `l` does not divide n and determines the order of h at every norm zero. At every other finite parameter the same argument excludes an extra non-l-divisible order. Thus h is a power of `N_B` modulo lth powers.

Writing `n=l m_0+r_0` produces `S^l=N_B/(Y-B)^r_0`. The local orders are nonnegative at every affine point, and S has poles of order `m_0` at infinity. The bounded-poles lemma applies and is proved earlier in the manuscript. The resulting polynomial identity is (8.3): its degree is at most n, and evaluation at `Y=B` fixes the scalar multiple of Q. The coefficient of `p^(n-1)` in `Q_Y(B,p)` is the nonzero `n(a+1)_(n-1)`, forcing `r_0=1`.

The falling-factorial critical-value argument also holds. A zero of S of multiplicity r would make a zero of W' of multiplicity at least `l r-1` (or `l r` at B); the simple interlacing zeros of W' exclude `l>=3`, and for `l=2` force S squarefree and nonzero at B. In odd degree, the critical values of W are pairwise distinct: on positive-side successive intervals the displayed shift ratio makes their absolute extrema strictly increase, and reflection negates W. Equation (8.4) would identify at least two such values because n>=5. This excludes every simultaneous ratio power.

## 3. Diagonal norm obstruction

Subtracting a transposition conjugate of a Kummer relation forces it to be diagonal, including all prime-power parts. A nontrivial prime radical of the squarefree norm lying in the S_n seed extension would define a cyclic quotient, so only the quadratic sign field is possible. Its equality with the norm radical is exactly the condition `N_B/Delta` square.

The seed is unramified at infinity, making an odd-degree norm impossible to square there. For even n, reflection of the discriminant and squarefreeness of both `N_B(p)` and `N_B(1-p)` force these polynomials to have the same roots. Their leading coefficients agree, so they are equal. Comparison of their next coefficient correctly gives `B=-a/2`. In the strict Krawtchouk case this is N/2, where the previous private place makes the norm vanish simply while the discriminant is nonzero, excluding the square class. For n=5 the odd degree already excludes it for every complex shape.

## 4. Independent exact small-degree certificate

I reconstructed the finite sum, discriminant, and polynomial remainder independently in exact rational arithmetic. Instead of the author's factor-by-factor coefficient normalization, I took polynomial content in `Q[a][B]`, removed that content, and computed resultants using a separate finite polynomial construction.

The monic resultant gcds are exactly:

| n | Independent gcd |
|---|---|
| 2 | `a(a+1)` |
| 3 | `a^16(a+1)^3` |
| 4 | `a^81(a+1)^25(a+2)^3` |

Every denominator and removed content factor has roots only among `0,-1,...,1-n`. None vanishes at an admissible shape. Thus if all remainder coefficients vanished at some B, all displayed resultants would vanish at a, contradicting the gcd table. Specialization of leading coefficients does not invalidate this implication: a finite common B-root always forces the specialized Sylvester resultant to vanish. The certificate gives a valid global exclusion over C, not merely sampled-shape evidence.

The nongrid condition is essential in its use: it ensures the norm is squarefree, so a norm zero not on the discriminant is a private *simple* zero. The manuscript correctly does not apply this implication without that condition. Grid shifts at strict cutoff are treated by the separate real-interval argument.

The independently computed primitive coefficients, normalization contents, and gcds are retained in `audit_meixner_section8.json`; the reproducible source is `audit_meixner_section8.py`. I also replayed the author's verifier successfully. Additional exact checks confirm the Jacobi recurrence, both endpoint grids, and simple real fibers at three rational probabilities for every `3<=N<=11`, `2<=n<N`.

## 5. Parameter powers and arithmetic descent

For nongrid B the entire radical extension is unramified at p=0. Every nontrivial subcover of either `p=Dt^r` or `p=Dt^r/(Dt^r-1)` is ramified there. Thus disjointness preserves the full group for both parameter conventions.

For strict-cutoff grid shifts, the private parameter lies strictly between 0 and 1. Both parameter covers are unramified above it, so its valuation one survives. The seed group remains S_n by the previously proved unramified endpoint argument; its conjugates again give every independent radical coordinate. This proves the same full wreath group for arbitrary coordinate and parameter powers.

The exact arithmetic group follows from a tight upper bound, not an assumption: the splitting field contains zeta_m, the full geometric order is `m^n n!`, and the ambient semilinear wreath action has at most that many permutations for each automorphism of `k(zeta_m)/k`. Equality gives exactly the stated constants and every permitted permutation. In the complex-shape scope the phrase “coefficient field” necessarily includes a, as in the preceding general power theorem.

## 6. Standalone status and exclusions

The argument is mathematically standalone within this manuscript: the plane-curve smoothness and infinity behavior, bounded-poles lemma, ratio descent, seed theorems, and parameter disjointness are all stated and proved earlier in the same file. The small-degree portion uses explicitly specified finite polynomial identities, with the complete reproducible program and coefficient JSON retained alongside it. It does not depend on an unspecified unpublished shift theorem.

The exclusions are correct and visible: `N>n` for the all-shift Krawtchouk result; `(a)_n!=0`; and avoidance of both endpoint grids for the all-complex seed-degree-2-through-5 result. The distinguished shifts 0 and N keep their earlier norm-restricted groups. No group claim for every complex shape in degrees at least six is imported into the theorem.

**No correction is required.**
