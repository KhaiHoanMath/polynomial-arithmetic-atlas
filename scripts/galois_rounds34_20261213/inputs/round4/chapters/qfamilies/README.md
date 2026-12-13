# Round-four q-family deliverables

Comparison snapshot: `3dbfaf20f52651a565e2a64f83d87df665ec76b3`.

## Complete new scopes

1. **`wall_rational_compositions.tex` / `.pdf`.** A fixed rational-map theorem with geometric group `H wr S_n`, exact arithmetic fiber product, and exact map constant field, for every positive real base different from one, every seed degree, and every nonzero integer parameter power. Hypotheses: inertia above target zero normally generates the fixed map group; other finite branch values avoid `(0,1)` for `q<1` and `(-infinity,0)` for `q>1`. Fully explicit infinite subfamilies are `X^e-eX+e-1` for every `e>=2`, giving `S_e wr S_n`, and `(1-T_e)/2` for every odd `e>=3`, giving `D_e wr S_n`. Exact canceled identities transfer these to ordinary q-Charlier and q-Laguerre. Prior zero-shift power results are explicitly credited and not counted as new.

2. **`wall_quadratic_all_bases.tex` / `.pdf`.** Every affine spectral shift, all nonzero scalings, every spectral and parameter power, and every nonzero complex base for the canonical quadratic Wall polynomial. The generic exceptional shifts are `B=1` and `(q-1)/(q+3)`. Complete separate tables handle `q=-1`, the parabolic base `q=-3`, and the repeated continuation `q=1`. At the parabolic shift `B=1`, even spectral powers have exactly two geometric factors; their joint group, exact arithmetic constants, root action, and descent are all proved. The ordinary q-Charlier/q-Laguerre quadratic continuations transfer by the stated identities.

3. **`big_q_laguerre_zero_shape.tex` / `.pdf`.** Every degree and every nonzero complex base, all affine spectral powers and parameter powers, for the zero-second-shape canceled product. At nonzero shift, distinct binomial blocks have independent group `C_d^r`; at zero shift, their joint geometric group is one `C_(d/gcd(d,s))`. Exact constants include the needed coefficient and consecutive-block radicals. All root-of-unity multiplicities and arithmetic factorization are explicit. This is the joint splitting-field classification of the complete affine-power scope, not a claim about arbitrary fixed rational maps.

4. **`krawtchouk_saturated_coprime_appendix.tex` / `.pdf`.** The saturated cutoff `N=n` at every interior grid shift `B=j` with `gcd(gcd(n,j),6)=1`, and at **every interior grid shift in degrees 2 through 10**, with both powers and exact groups/constants/actions. A complete Mason–Stothers argument proves that no fiber away from `p=0,1` is a perfect power of exponent at least five. Ratio descent turns this into the prime-to-six grid theorem. Exact modular Bezout certificates prove squarefree seed discriminants in degrees 2 through 10 and remove the square/cube obstructions there. The entire cyclic intersection is computed through the total-rotation quotient. The expanded manuscript also gives the complete written proof for **every nongrid shift at every saturated degree**. Together with the proved endpoints, it classifies **every complex shift whenever `n<=10` or `gcd(n,6)=1`**. For `n>10`, interior grid shifts whose gcd with `n` is divisible by 2 or 3 remain outside the uniform claim unless the stated squarefree-discriminant criterion is separately verified.

## Exact verification

* `verify_wall_theorems.py` / `.json`: **11,407 passing exact checks**. Empty products are explicitly coerced to SymPy integers to keep all coefficient arithmetic rational. The script checks finite sums, recurrences, degenerations, exact Sturm root locations, transfers, quadratic discriminants/conics, every exceptional boundary, and action counts.
* `verify_big_q_laguerre_zero_shape.py` / `.json`: **15,624 passing exact checks**, including the terminating product identity, root-of-unity multiplicities, binomial coprimality, and arithmetic lift counts.
* `verify_saturated_coprime.py` / `.json`: **322 exact grid norms, 286,400 gcd/intersection checks, 324 symbolic norm normalizations, and 42 character counts**, all passing.
* `verify_krawtchouk_mason_extension.py` / `.json`: **20 exact difference equations, 20 parameter differential equations, 230 grid norms, and 6,143,040 intersection-index checks**, including **483,840 genuinely noncoprime grid checks**. The same file contains the exact primitive integer discriminants for `n=2,...,10` and degree-preserving Bezout certificates `U*Delta+V*Delta'=1` modulo 101. Their products are independently checked by pure-integer convolution. These certificates prove the finite-degree squarefreeness claims exactly.

The uniform identity and index checks are transcription aids; the manuscripts supply the unbounded proofs. The finite-degree discriminant claims are proved by their explicit Bezout certificates. No numerical sampling or finite extrapolation is used as a substitute for a theorem.

## Cross-audit of the arithmetic agent

`arithmetic_independent_audit.md` gives a full independent proof audit of `cyclic_cubic_all_powers.tex` and `W_all_powers.tex`, with verdict **PASS, no mathematical error found**. It includes the integral basis, full cubic unit and S-unit bases, central-conjugation relation argument, W resolvent and Hilbert-90 descent, arithmetic norm/cyclotomic tables, and the complete 3-adic seed appendix. The primary Prasad--Yeung minimum-discriminant table was checked directly.

`audit_arithmetic_independent.py` / `.json` independently reconstructs the cubic unit certificate using multiplication matrices, enumerates its 75 candidates, and checks the W identities and residue-cluster counts through degree 60 and exact root counts through degree 25.

## Additional cross-audit: complex Meixner/Krawtchouk Section 8

`meixner_section8_independent_audit.md` gives a complete **PASS** review of the all-shift strict-cutoff Krawtchouk theorem and all-complex nongrid-shift scopes in degrees 2 through 5. `audit_meixner_section8.py` / `.json` independently reconstructs the remainder certificates using polynomial content in `Q[a][B]`, verifies all three resultant gcds and all excluded shape factors, and checks the Jacobi recurrence and endpoint grids. The proof review confirms both power conventions, exact arithmetic descent, and standalone status within the manuscript and its retained exact certificate.

## Scope discipline

The current Atlas's complete positive-base zero-shift Wall theorem and transfers were recognized as prior inputs. None of these files asserts that a theorem is absent from all mathematical literature. The fixed-map theorem keeps its normal-generation and branch conditions visible; its Chebyshev corollary is for odd map degrees. The quadratic theorem fixes seed degree two but leaves total degree unbounded. The zero-shape big q-Laguerre theorem keeps repeated factors and joint-field intersections visible.

No repository files were edited. All deliverables are confined to this directory.
