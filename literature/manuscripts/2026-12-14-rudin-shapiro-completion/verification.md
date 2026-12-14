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

The written proofs were reviewed independently within the research process. The review recomputed all four local coefficient equations, checked the truncated endpoint, distinguished ordinary reversal from reversal in a fixed degree, and checked the strict positive gain at \(t=1/2\). These checks are evidence about the supplied argument, not a claim of external peer review or machine formalization.

The Markdown, LaTeX, and web editions are generated from the same complete source sections. The renderer checks equality of every mathematical expression in its original order and records the source hashes.
