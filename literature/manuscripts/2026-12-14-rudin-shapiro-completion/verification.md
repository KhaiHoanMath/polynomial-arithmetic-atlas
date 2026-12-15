# Exact verification and proof dependencies {#rudin-shapiro-verification}

The proof of Theorem M is entirely symbolic. It has no finite table of exceptional indices, no search-dependent step, and no assumed irreducibility certificate. The following exact checks expose sign errors, endpoint errors, and discrepancies between the formulas and the defined polynomial sequences.

## Autocorrelation and coefficient checks

The standard-library script *check_phase_rigidity.py* checks:

1. Every normalized Littlewood polynomial of lengths \(1,2,4,8,16\), against both product identities \(U(X)U(-X)=P_m(X)P_m(-X)\) and \(UU^*=P_mP_m^*\). In each case the complete set of solutions is exactly the set asserted by Lemma R3 or Theorem R1.
2. All occurrences of the local block used in (R4)–(R5) at levels \(4\) through \(12\), including the zero-extended endpoint \(r=L-5\): \(511\) blocks in total.
3. The four linearized coefficient equations at degrees \(1,3,5,7\), with all possible test values in \(\{-1,0,1\}\) for the remaining four coefficients.
4. The signed reciprocal, mirror, and binary coefficient identities through level \(10\).
5. The half-length autocorrelation expansion (R11) for every normalized sign string of lengths \(1,2,4,8\), and both signs in the mirror formula: \(278\) exact cases.

There are \(1,2,2,2,2\) normalized solutions to the sign-product equation at these five lengths, respectively; at length one the two stated descriptions coincide. For the autocorrelation equation the normalized solution counts are \(1,1,2,2,2\); at lengths one and two, normalized reversal gives no new polynomial.

## Newton-polygon and recurrence checks

The script *verify_rudin_newton.py*, using exact integer arithmetic in python-flint \(0.9.0\), computes the polynomials from the defining recurrence through level \(12\), of maximum degree \(4095\). It verifies the two-step recurrence (N9), the two equivalent projection identities, the full shifted lower Newton hulls of \(P_k\) and \(S_k\), the odd residual hulls, and simplicity of the removed linear roots. All root slopes are rational numbers computed exactly.

The set of common positive shifted root valuations is empty at even levels and is exactly \(\{1\}\) at odd levels. These tests agree with the uniform symbolic comparisons in (C17)–(C20).

The auxiliary full hull of \(S_k\), checked by this script, includes horizontal sides. The proof of reciprocal exclusion uses only its slopes with root valuation strictly between zero and one; it does not need a formula for its horizontal part.

## Every input exponent

The script *verify_binary_rigidity.py* enumerates all reciprocal-factor allocations in 54 explicit cases: lengths 2, 4, 8; dyadic exponent parts 1, 2, 4; and odd parts 1, 3, 7, 15, 23, 31. It checks all 232,510 allocations, with none skipped. FLINT discovers the factors over the field with two elements; an independent bit-arithmetic implementation verifies their irreducibility, their product, and every reciprocal-product identity. The expected grid is the unique solution of weight at most the length. In 36 cases the report records heavier alternatives, exhibiting the need to use the coefficient norm in the proof.

An additional characteristic-zero diagnostic factors both residual compositions at levels 2 through 5 and exponents 1, 2, 3, 5, 7, 9, 11, 15, 21, 23, 31: 88 cases. The saved report is replayed exactly by *verify_all.py*. Neither these factorizations nor the finite binary enumeration is a premise of Theorems D1--D3.

## Logical order of the proof

| Result | Inputs | Global irreducibility assumed? |
| --- | --- | --- |
| Sign-product rigidity, Lemma R3 | Binary coefficient recurrence and four coefficient equations | No |
| Integral autocorrelation rigidity, Theorem R1 | Reduction modulo \(2\), reduction modulo \(4\), coefficient norm, Lemma R3 | No |
| Single nonreciprocal factor, Corollary R2 | Unique factorization over \(\mathbb Z\) and Theorem R1 | No |
| Complete local polygons, Theorem N | Defining recurrence and weighted Gauss valuations | No |
| General comparison, Lemma C1 | An integral divided-difference identity and a strict valuation gain | No |
| Reciprocal gcd, (C21) | Theorem N, Lemma C1, and the projection identity | No |
| Complete factorization, Theorem M | Corollary R2 and (C21) | No |
| Autocorrelation descent, Theorem D1 | Binary weight, a complete exponent residue system, and an invertible Hasse matrix | No |
| Strong irreducibility, Theorem D2 | Theorem D1 and exact reciprocal-orbit counting | No; applies to individual factors |
| Every Rudin–Shapiro input power, Theorem D3 | Theorem M and Theorem D2 | Only the already proved Theorem M |
| Cyclotomic phase descent, Theorem W2 | Lemma W1, a trace bound, and reduction at the prime above the alphabet prime | No |
| Strong cyclotomic factors, Theorem W3 | Theorem W2, factor reversal, and uniqueness of reduced fractions | No; applies to individual factors |
| Totally real extensions, Theorem W4 | Lemma W1 over the residue field, trace equality forcing rational signs, and reduced-denominator descent | No; uses only base irreducibility over the rationals |
| Full factorization over the totally real field, Corollary W5 | Theorem M, Theorem W4, and conjugate pairing of roots of unity | Only the already proved Theorem M |

The written proofs were reviewed independently within the research process. The review recomputed all four local coefficient equations, checked the truncated endpoint, distinguished ordinary reversal from reversal in a fixed degree, and checked the strict positive gain at \(t=1/2\). These checks are evidence about the supplied argument, not a claim of external peer review or machine formalization.

The Markdown, LaTeX, and web editions are generated from the same complete source sections. The renderer checks equality of every mathematical expression in its original order and records the source hashes.
