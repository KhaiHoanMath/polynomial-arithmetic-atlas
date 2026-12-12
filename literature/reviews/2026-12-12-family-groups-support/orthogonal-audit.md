# Mathematical audit: nine orthogonal-family Galois completions

Review date: 12 December 2026 (Asia/Shanghai).

## Decision

The nine stated generic or diagonal family scopes below are supported by complete proofs after the clarifications in this audit. Their group status can be upgraded to **Proved**, provided the exact parameter fields, parity residuals, arithmetic constants, and computational dependencies are retained. These are upgrades of nine existing catalogue records; they are not nine new catalogue records.

The review reconstructed the mathematical arguments, inspected the executable certificate verifiers before running them, replayed all proof-critical bounded computations in scope, and checked the relevant primary literature. The supplied files labelled “independent audit” were treated as explanations to investigate, rather than as proof certificates. No counterexample or unresolved mathematical gap was found in the accepted scopes. This conclusion does not extend any generic theorem to every numerical parameter specialization.

Nine revised family chapters are prepared in `attachment-review/prepared/orthogonal/`. They remove the attachment chronology and separate the four Lommel systems. The two parity q-Lommel chapters cite the complete classical Lommel chapter as an explicit proved input, avoiding three repetitions of its local-cycle argument. The fixed-endpoint Hahn chapter includes the longer independent Jacobi/resultant proof and its exact finite certificates. The Pasternack chapter includes the full base proof before the all-power extension.

## 1. Exact scopes and catalogue correspondence

Write

\[
\Gamma_r(k)=\operatorname{Gal}(k(\zeta_r)/k)
\subseteq(\mathbb Z/r\mathbb Z)^\times,
\qquad
W(r,s)=C_r^s\rtimes S_s.
\]

In every arithmetic group below, the symmetric group permutes the cyclic coordinates and the cyclotomic subgroup multiplies all coordinates by the same unit. This is a single simultaneous cyclotomic action, not a separate cyclotomic action on each block. For a generic polynomial with nonzero root blocks, the exact constant field is part of the theorem.

| Stable catalogue ID | Prepared family chapter | Accepted completed scope |
|---|---|---|
| `generic-generalized-laguerre-polynomial-with-squared-argument` | `generic-laguerre-complete-groups.md` | Every `n,d≥1`, with shape `α` transcendental; full degree `nd` |
| `gegenbauer-ultraspherical-generic-parameter` | `gegenbauer-generic-complete-groups.md` | Every `n≥2,d≥1`, with `λ` transcendental, after the exact parity factor |
| `hahn-fixed-edge-shapes-all-powers` | `hahn-fixed-endpoint-complete-groups.md` | Every `n,d≥1`, every ordered shape `(j,0),(0,j)`, `1≤j≤9`, with `N` transcendental |
| `iliev-xu-diagonal-hahn-boundary` | `iliev-xu-diagonal-hahn-complete-groups.md` | Every original index `n`, with `ℓ₁=ℓ₂=n` and `y` transcendental; exact odd linear factor |
| `pasternack-polynomials-and-the-centered-gram-pencil` | `pasternack-complete-groups.md` | Every `n≥2,d≥1`, with `u` transcendental, after the exact parity factor |
| `lommel-polynomials-with-free-order` | `lommel-free-order-complete-groups.md` | Every `n≥2,d≥1`, every nonzero constant scale `γ`, and free order `a` |
| `classical-q-lommel-polynomials` | `q-lommel-classical-complete-groups.md` | Every `n≥2,d≥1`, with `c,q` algebraically independent, after the parity factor |
| `evenodd-q-lommel-polynomials` | `q-lommel-evenodd-complete-groups.md` | The same complete scope for the distinct even–odd recurrence |
| `type-r-i-q-lommel-polynomials` | `q-lommel-type-ri-complete-groups.md` | Every `n,d≥1`, with `c,q` algebraically independent; no forced central factor |

The old Laguerre stable ID contains “squared argument”; keep that ID for incoming links while displaying the title “Generic Laguerre: complete groups under every input power.” The operation is an **input power** `X↦X^d`, not an output power `f↦f^d`.

### Generic Laguerre

For every characteristic-zero constant field `k`, every `n,d≥1`, and `α` transcendental over `k`,

\[
L_n^{(\alpha)}(X^d)
\]

is irreducible of degree `nd`. Its geometric group is `W(d,n)`, its arithmetic group is

\[
C_d^n\rtimes\bigl(S_n\times\Gamma_d(k)\bigr),
\]

and its exact constant field is `k(ζ_d)`. The case `n=0` is the unit `1`. This theorem concerns the free shape parameter; it is separate from the finite integral-parameter Laguerre bands elsewhere in the Atlas.

### Gegenbauer

Let `n=2m+ε≥2`, `ε∈{0,1}`, `d≥1`, and let `λ` be transcendental. The residual

\[
\frac{C_n^{(\lambda)}(X^d)}{X^{d\varepsilon}}
\]

is irreducible of degree `2dm`. Its geometric group is `W(2d,m)`, its arithmetic group over `k(λ)` is

\[
C_{2d}^m\rtimes\bigl(S_m\times\Gamma_{2d}(k)\bigr),
\]

and its constants are exactly `k(ζ_{2d})`. For odd `n`, the raw polynomial has the zero factor `X^d` and this residual. At `n=0,1`, the residual is a unit; in particular `C_1^(λ)(X^d)=2λX^d` has trivial splitting field. Fixed integral, half-integral, or other specialized values of `λ` are outside this generic classification.

### Fixed-endpoint Hahn

There are **nine endpoint parameters and eighteen ordered shapes**, not nine ordered shapes. For

\[
Q_n(X;a,b,N)
={}_3F_2(-n,n+a+b+1,-X;\ a+1,-N;\ 1),
\]

with `(a,b)=(j,0)` or `(0,j)`, `1≤j≤9`, the polynomial `Q_n(X^d;a,b,N)` is irreducible for every `n,d≥1` over both `Q(N)` and `C(N)`. The exact groups are

\[
W(d,n),\qquad
C_d^n\rtimes\bigl(S_n\times(\mathbb Z/d\mathbb Z)^\times\bigr),
\]

respectively, and the arithmetic constants are exactly `Q(ζ_d)`. The degree-zero polynomial is a unit. The monic polynomial model extends to fibers where the raw hypergeometric normalization has a pole; all specializations used in the proof are explicitly taken in that monic model.

### Iliev–Xu diagonal boundary

For the original finite-sum normalization,

\[
(n-y)\mathcal R_n(x;n,n,y)
=(x-y)_{n+1}-(x-n)_{n+1}.
\]

For even `n=2m≥2`, this is absolutely irreducible as a two-variable polynomial, and its groups over `Q(y)` and `C(y)` are both `C₂ wr S_m`. For odd `n=2m+1≥3`, its complete factorization is `2x−y` times one absolutely irreducible factor of degree `2m`, with the same group on the noncentral roots. The full polynomial and the residual have the same splitting field. At `n=1`, the polynomial is `2x−y`; at `n=0`, it is `1`. All arithmetic constant fields are `Q`.

This is the significant full diagonal subfamily `ℓ₁=ℓ₂=n`. It does not solve Iliev–Xu Conjecture 4.5 for arbitrary `ℓ₁,ℓ₂`, and it does not establish every composition `x↦x^d` for the uncentered diagonal family. The family label and display card must keep that boundary visible.

### Pasternack / centered Gram

For

\[
F_n^u(X)={}_3F_2(-n,n+1,(X+u+1)/2;\ 1,u+1;\ 1),
\]

with `u` transcendental, `n=2m+ε≥2`, and `d≥1`, the residual `F_n^u(X^d)/X^{dε}` is irreducible of degree `2dm`. Its groups over `C(u)` and `Q(u)` are respectively

\[
W(2d,m),\qquad
C_{2d}^m\rtimes\bigl(S_m\times(\mathbb Z/2d\mathbb Z)^\times\bigr).
\]

The arithmetic constants are exactly `Q(ζ_{2d})`; the raw odd polynomial has zero multiplicity `d`; the residuals at `n=0,1` are units. The prepared theorem retains precisely the rational and complex base fields proved in the attached Pasternack source.

### Classical Lommel and the two parity q-Lommel systems

For the classical normalization

\[
h_{-1}=0,\quad h_0=1,\quad
h_{n+1}(X;a)=2X(a+n)h_n(X;a)-h_{n-1}(X;a),
\]

the residual `h_n(γX^d;a)/X^{dε}` has geometric group `W(2d,m)`, arithmetic group `C_{2d}^m ⋊(S_m×Γ_{2d}(k))`, and exact constants `k(ζ_{2d})`, for every `n=2m+ε≥2`, `d≥1`, and `γ∈k×`, with `a` transcendental. No extra root of `γ` is asserted to be a constant of the splitting field.

The classical q-Lommel and even–odd q-Lommel systems use the two distinct Kim–Stanton parity recurrences, and their residuals `P_n(X^d;c,q)/X^{dε}` have exactly the same groups and constants over `k(c,q)`, with `c,q` algebraically independent. Their raw odd polynomials have the factor `X^d`, and their residuals at `n=0,1` are units. These do not imply identical behavior for all fixed numerical `q`, at `q=0`, or at roots of unity.

### Type-RI q-Lommel

For Kim–Stanton's Definition 2.4 recurrence, `r_n(X^d;c,q)` has degree `nd`, is irreducible, and has geometric group `W(d,n)`, arithmetic group `C_d^n ⋊(S_n×Γ_d(k))`, and constants `k(ζ_d)` for every `n,d≥1`. The parameters `c,q` are independent. There is no parity factor. The explicit linear boundary is `r_1(X^d)=X^d−1/(1−c)`; `r_0=1`.

## 2. Proof audit: why the all-index statements are supported

### 2.1 Laguerre and Gegenbauer

The Laguerre coefficient formula and the identity

\[
(-1)^n n!L_n^{(-i)}(Y)
=Y^i(-1)^{n-i}(n-i)!L_{n-i}^{(i)}(Y)
\]

put exactly `i` roots at zero at `α=−i`, while the residual has nonzero simple roots. The constant coefficient has valuation one. The local Hensel factor is Eisenstein of degree `i`; after a tame `i`-th root of the local parameter, its inertia is an isolated `i`-cycle, with every other root fixed. The `n`-cycle, `(n−1)`-cycle, and transposition prove the symmetric base group, with `n=1,2` treated directly. At `α=−1`, exactly one root has valuation one in the unramified base splitting field. Its full `d`-th radical inertia, together with permutation conjugation, gives every independent cyclic coordinate for arbitrary composite `d` as well as prime `d`.

For Gegenbauer, the analogous collisions occur at infinity in the folded variable. At `λ=−(n−j)`, the degree drops by exactly `2j`; the generating-function reflection identity identifies the remaining degree, and the differential equation rules out repeated nonendpoint roots. The endpoints are nonzero by the exact endpoint formula. Reversing the folded polynomial gives an isolated Eisenstein cluster of size `j`, for every `j=1,…,m`. At `λ=1−n`, one original folded root has a simple pole and the others are units. This proves the full `2d`-radical kernel. Removing the coefficient-field scalar and the parity factor does not affect the splitting fields.

In both families, the arithmetic upper bound is obtained by writing every automorphism on labelled radical roots. Root ratios force all relevant roots of unity into the splitting field; the full geometric group attains the entire remaining order. Thus the semidirect product and exact constants are proved, rather than inferred from geometric irreducibility alone.

### 2.2 Fixed-endpoint Hahn: an independent complete proof

The short newer proof transfers the existing Jacobi endpoint classifications through the `N=∞` limit and repairs the two exceptional Jacobi configurations. Its transfer mechanism is valid, but the prepared chapter uses the longer older proof, which establishes the required Jacobi input independently and includes all finite certificates.

I checked the root identity `z(z+1)J_n′(z)V_n(z)=−1`, its projective valuation interpretation including nonintegral roots, the exact set of large primes that can contribute to a factor resultant, and the Chebyshev/Hadamard real lower bound. The central coefficient formula supplies the nine numerator polynomials. The infinite irreducibility bound holds for every `n≥1024`; it is not inferred from a numerical sample. Hanson's `lcm(1,…,r)<3^r` is the only imported estimate in that tail.

The group argument uses an explicit prime satisfying `(2n+a)/3<p≤n−3`, a local degree-`p` factor, and odd valuation of the Jacobi discriminant. Transitivity plus a cycle of prime length greater than `n/2` gives primitivity. Jordan's prime-cycle theorem and the odd permutation give `S_n`. Rosser–Schoenfeld's explicit prime-count bounds prove that an acceptable prime exists for every `n≥1024`; the argument excludes the finitely many prime divisors of the central numerators by a product bound. The smaller cases are exhaustively certified.

The monic Hahn fiber at `N=n−1` is exactly `X(X−1)…(X−n+1)`. Its rational Hensel lifts establish regularity, so arithmetic and geometric base groups coincide. The root lifting zero has derivative `(a+1)_n/(n+a+b+1)_n≠0` in the parameter, yielding the isolated valuation needed for every input power.

The exceptional shape-six Jacobi quadratic is reducible, but both Hahn quadratics have discriminant `(16N²+128N+81)/225`, whose numerator has discriminant `11200≠0`, so they remain generically irreducible. The shape-four Jacobi cubic has cyclic group; its Hahn fiber at `N=0` is `X(5X²±6X+3)/5`, with quadratic discriminant `−24`, supplying a transposition. These exceptions are dealt with in the prepared chapter.

### 2.3 Iliev–Xu: the projection issue is handled, not assumed

This proof cannot simply import the full group of a generic higher-parameter Hahn polynomial or a difference polynomial. The relevant parameter is a fixed difference of two arguments. I reconstructed the smooth-plane projection lemma in the supplied later proof.

For a smooth plane curve `F(w,s)=0` of total degree and monic `w`-degree `m`, with distinct finite slopes at infinity, an imprimitive projection would give an intermediate field. The first `a−1` relative traces of powers of `w` are regular away from infinity and have bounded poles. The plane-curve restriction sequence represents them by polynomials of the same degree bound. A positive `w`-degree would contradict the minimal degree `a`, so these traces are in `k[s]`. Newton identities then give a polynomial inner factor `f(w,s)`; the outer coefficients have the appropriate degree bounds from the distinct infinity branches. The leading homogeneous part consequently becomes a genuinely decomposable one-variable polynomial.

The relevant binomial leading polynomials are indecomposable. For one parity their critical values are all distinct. For the other parity the explicit critical-value modulus is decreasing then increasing, so a right component has degree at most two. A quadratic right component would force a centered even polynomial, contradicted by the nonzero `X^(m−3)` coefficient for even `m≥4`; the small degrees are separate. Thus the folded projection is primitive.

The split fiber at `d=1/2` proves regularity. The fiber at `d=3` consists of rational grid factors and one irreducible quadratic whose discriminant is `(4N⁴−35N²+112)/9`; its numerator lies strictly between consecutive specified squares. This gives a transposition and hence `S_m`. The base change `s=d²` cannot remove this group, because the base splitting field is unramified at `s=0`, whereas the quadratic parameter extension is ramified there. Finally, the even and odd sign-kernel arguments each produce exactly one simple folded zero with all other roots distinct and nonzero. The argument-of-product calculation in odd degree was checked, including the cubic order at zero and the small case `m=1`. Permutation conjugation supplies all independent sign changes.

The exact polynomial identities were replayed through degree 24, but the theorem is supported by the all-index arguments just described. The bounded identity checks are diagnostics only.

### 2.4 Pasternack: the infinite bridge and its bounded remainder are both proved

The signed moment argument is valid. For `|v|<1`, the imaginary-variable recurrence has positive coefficients and hence a positive infinite-support measure. The hyperbolic-sine identity decomposes the folded moment functional at `u=v+2k`. Depending on the sign and parity, multiplication by `Z` or `Z²` gives a positive measure. The folded polynomial is orthogonal or quasi-orthogonal of order one, `P_m+cP_{m−1}`; strict interlacing gives real simple roots in either case. The integer fibers are a real grid times an imaginary orthogonal tail. Their only possible overlap is zero, and folding makes that zero simple.

The even folded constant has the stated explicit simple zeros. For odd degree, sign changes at integer parameters give exactly `m` simple positive zeros in `u²`, one in each specified interval. The largest folded root stays positive on the required interval and yields a single analytic branch meeting the line `X=u−1` at too many points for a proper factor. The exact line identity rules out the line factor. This proves absolute irreducibility, rather than assuming it from numerical root locations.

The Gauss prime reduction `F_n^u≡F_(q−1−n)^u mod q` has an isolated reciprocal cluster of width `2r<q`, yielding the claimed tame supported cycle on opposite pairs. The block-size criterion was reconstructed. Jones's Corollary 1.3 applies only after primitivity is established, and its classification dependency remains explicit.

The Ramaré–Rumely bounds are **maximum-over-smaller-endpoints bounds**; this matters at intervals crossing `10¹⁰`. Their exact constants `2.072` and `0.004560` cover every modulus used. The Montgomery–Vaughan interval Brun–Titchmarsh bound supplies the exclusion of a common prime divisor of the witness indices. The final elementary large-divisor estimate and every cutoff endpoint were checked. Below `P=2²⁰`, the standard-library program exhausts all `1,048,573` required degrees, proves `1,048,549` successes, and handles the remaining 24 degrees explicitly. The last required degree is `1,048,574`; there is no cutoff gap.

At the chosen simple folded constant zero, the entire folded fiber is separable. This stronger assertion is necessary: squarefreeness of the constant coefficient alone would not exclude another collision. It gives the single coordinate of full order `2d`; permutation conjugation and the arithmetic degree calculation finish every power.

### 2.5 Four Lommel systems, four family pages

The classical proof's exact negative-order reflection identity was checked coefficientwise. Positive-order interlacing makes its residual specializations simple. Every folded reciprocal cluster gives the required isolated cycle. The single simple pole at order zero supplies the entire radical kernel, including arbitrary nonzero constant scale `γ`. The proof is independent of finite computations.

For the two parity q-systems, the degeneration `q=1−T^d`, `c=1−aT^d` is essential. The exponent `d` ensures that the rescaled polynomial is related by the actual base-field input scaling `X↦X/T`; it avoids assuming a new radical coordinate. Each rescaled recurrence coefficient tends to `1/((a+j−1)(a+j))`. The monic specialization is degree preserving, separable, and has the full classical group. The finite extension and specialization lower bounds attain the parity/power upper bound. Each q-system now has its own definition and proof page.

For type RI, the Morse polynomial `Z+⋯+Z^n` has simple critical points and distinct critical values, proving base group `S_n`. Its scaled roots have conjugate valuation vectors `(0,−1,…,−1)` at `A=0` and vector `(1,…,1)` at `A=∞`. These force independent root classes modulo every `d`-th power, including composite `d`. The degeneration `q=T^d`, `c=A T^(d(1−n))` preserves the input-power coordinate and reaches this full group.

I also checked the newer independent type-RI single-pole proof at `c=1`. Its residue-polynomial coefficients have exact q-valuations `k(k+1)/2` and leading signs `(-1)^k`, so the Newton polygon has only width-one edges and nonzero simple residue roots. Precisely one original root has pole order one. This is a valid alternative proof of the radical kernel. The prepared family chapter uses the complete geometric-sum proof to keep the exposition focused; the alternative remains available in the audited attachment sources.

## 3. Exact replay results and required files

All these programs were read before execution. All listed replays completed successfully in this review.

| Replay | Verified result | Mathematical role |
|---|---|---|
| `verify_gegenbauer_generic.py` | 23 indices, degrees 2–24; 144 exact cluster checks | Supplementary checks of identities used in an all-index proof |
| `verify_hahn_fixed_edge.py` | All 18 ordered shapes, degrees 1–12: 216 family checks and four exception checks | Supplementary normalization, split-fiber, derivative, and Jacobi-limit checks |
| `verify_lommel_power_groups.py` | Classical recurrence degrees 0–24, 144 clusters, 96 parity-q limits, 468 type-RI limits | Supplementary exact identity diagnostics |
| `verify_hahn_boundary.py` | 23 indices 2–24; split fibers, leading polynomials, quadratic fibers, and symbolic centered coefficient | Supplementary checks of the all-index Iliev–Xu argument |
| `research_pasternack_fifth.py` | 68 exact normalization/line/orthogonality checks; 1,048,549 finite bridge successes; 24 explicit exceptions; final degree 1,048,574 | The complete finite bridge and small group exceptions are proof dependencies; the 68 identity samples are diagnostics |
| `arithmetic_hahn_replay.py` | 9,198 pairs: 9,037 prime witnesses and 161 remaining pairs; 295 factorizations and 1,854 irreducible factors | Proof-critical exhaustive finite base-group remainder |
| `arithmetic_hahn_transitivity_replay.py` | 9,198 pairs: 7,961 exact inequalities, 1,236 modular cases, one direct quadratic; 4,056 factorizations and 18,465 irreducible factors, largest degree 261 | Proof-critical exhaustive finite transitivity remainder; completed in 589.07 seconds |

The Pasternack witness SHA-256 is

```text
d3cddc14ecbf700c594ee357c5323a55f5c4f0648c601ac88e39fa61c7226b05
```

The repository's `scripts/research_pasternack_fifth.py` equals the inspected/replayed attached script apart from one terminal newline. It can remain the canonical executable dependency.

For the self-contained Hahn chapter, retain all of these files together and add the two replays to an appropriate mathematical verification gate:

- `atlas/computations/arithmetic_hahn_certificates.json`
- `atlas/computations/arithmetic_hahn_replay.py`
- `atlas/computations/arithmetic_hahn_verification.json`
- `atlas/computations/arithmetic_hahn_transitivity_certificates.json`
- `atlas/computations/arithmetic_hahn_transitivity_replay.py`
- `atlas/computations/arithmetic_polynomial_exact.py`
- `atlas/computations/arithmetic_hahn_transitivity_verification.json`

These paths are relative to `attachment-review/`. The replay directory structure must be preserved or adjusted consistently because the programs resolve their certificate directory from `__file__`. Generator programs are useful provenance but are not needed to verify the proof. The verifiers use deterministic primality trial division, exact integer/rational arithmetic, explicit finite-field factors, the Frobenius/gcd irreducibility criterion, and full product/coverage checks. The faster multiplication module uses exact Kronecker packing and checks reduction against a separate elementary implementation.

For integration, all twelve Hahn certificate/provenance files are copied to `prepared/orthogonal/certificates/computations/`. The 17,091,892-byte transitivity JSON is represented there only by deterministic gzip, with empty stored filename and `mtime=0`; its replay reads the compressed file with `gzip.open`. The decompressed contents were checked byte for byte against the fully replayed original. Only certificate loading changed; the mathematical verifier is unchanged. The compressed size is 1,698,033 bytes.

```text
Compressed SHA-256:
2fda64c1f84ef048d3d1a799e069d06f546414c123b1d2883ad6a17357bfd7a7
Decompressed SHA-256:
b545a0cc36dd22ae24116fcaa2642f93bb968e764e137f97842f61b31fe064b6
```

The integration metadata includes the hash, size, and role of every packaged file. The two transitivity generator files remain provenance: if rerun, their uncompressed output can be recompressed with the documented deterministic settings before replacing the packaged certificate.

## 4. Corrections incorporated into the prepared chapters

1. “Nine endpoint shapes” is replaced by **eighteen ordered endpoint shapes**, with nine underlying endpoint values.
2. “Output powers” is replaced by **input powers** throughout.
3. The full geometric group and the larger arithmetic group are displayed separately; their simultaneous cyclotomic action and exact constant field are explicit.
4. Every parity residual specifies its raw zero factor, multiplicity, low-degree unit cases, and nonzero residual degree. The type-RI family has no parity factor.
5. The generic-parameter hypotheses remain in the theorem headers, not merely in footnotes. No all-specialization claim is implied.
6. Iliev–Xu absolute irreducibility is identified as a two-variable statement; the diagonal boundary and its remaining broader conjecture are distinct. Its monic folded normalization and the symbol `≐` are defined consistently.
7. The Pasternack integer-grid count is explicitly restricted to `1≤k≤n`; beyond the last constant zero, root signs stay fixed. This removes a potentially misleading unrestricted phrase in the supplied audit prose.
8. A damaged LaTeX `\text{--}` in the longer Hahn note is replaced by `\longrightarrow`.
9. The type-RI second Kummer valuation uses the unramified `A=∞` fiber, making its normalization especially transparent. The older ramified `A=1` proof is also valid when its valuation is normalized in the splitting field, but it is unnecessary here.
10. Attachment chronology, references to agent activity, stale “group not yet determined” remarks, and source-report completion claims are removed from the public-facing family chapters. Attribution of the underlying methods is retained.

## 5. Organization and display recommendations

Each accepted scope belongs under one canonical family chapter. The combined orthogonal report, the old Pasternack/Hahn mixture, and the combined q-Lommel chapter can retain short navigation or historical provenance, but their authoritative theorem and current group fields should point to the corresponding family chapter. Keep stable old anchors as links or redirects where incoming links already exist.

The results panel should state each complete family scope in its own row, with both fields and the residual convention. The diagonal Iliev–Xu theorem and the eighteen fixed Hahn shapes are substantial subfamilies and should be labelled explicitly as such. Generic Laguerre, Gegenbauer, Pasternack, and each Lommel system should not be folded into a generic “uniform method” record: the methods are shared, but the completed mathematical families are distinct.

These nine updates should not inflate the catalogue-record total. Their existing irreducibility results are now accompanied by complete group statements; any counts of completed group scopes can change, while the number of mathematical records need not. The number of proof chapters depends on which old mixed chapters become navigation-only pages and should be computed from the build manifest.

The prepared parity q-Lommel notes link to `lommel-free-order-complete-groups.html`. Preserve that sibling filename or rewrite both links during integration. The public certificate links and executable paths should be adjusted to the repository's chosen research/certificate directory consistently.

## 6. Primary literature checked

- NIST DLMF, Laguerre expansion 18.5.12, Gegenbauer expansion 18.5.10, Jacobi formulas, classical differential equations, and Gegenbauer generating function: <https://dlmf.nist.gov/18.5>, <https://dlmf.nist.gov/18.8>, <https://dlmf.nist.gov/18.12>. These support normalizations and elementary identities, not the newly completed group statements.
- NIST DLMF, Hahn definition and Jacobi discriminant: <https://dlmf.nist.gov/18.20>, <https://dlmf.nist.gov/18.16.E19>.
- J. S. Kim and D. Stanton, *Three families of q-Lommel polynomials*, Séminaire Lotharingien de Combinatoire **87B** (2023), article 8, Definitions 2.1–2.4. All four recurrence normalizations were compared with the primary text: <https://www.mat.univie.ac.at/~slc/wpapers/lattpath/KimStanton/KimStanton.pdf>.
- P. Iliev and Y. Xu, *Hahn polynomials for hypergeometric distribution*, Advances in Applied Mathematics **139** (2022), 102364. The original finite-sum family and Conjecture 4.5 were checked in the preprint, printed page 19: <https://arxiv.org/pdf/2012.12168>, <https://doi.org/10.1016/j.aam.2022.102364>.
- G. A. Jones, *Primitive permutation groups containing a cycle*, Theorem 1.1 for Jordan's prime-cycle input; Theorem 1.2 and Corollary 1.3 for the general-cycle input. The latter's classification-of-finite-simple-groups dependency is explicit in the paper: <https://arxiv.org/pdf/1209.5169>.
- O. Ramaré and R. Rumely, *Primes in arithmetic progressions*, Mathematics of Computation **65** (1996), 397–425. Theorems 1–2, printed page 398, explicitly give the two constants and their maximum-endpoint form: <https://ramare-olivier.github.io/Maths/rumely.pdf>.
- H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika **20** (1973), 119–134. Theorem 2, equation (1.10), printed page 121, gives the interval bound used in the Pasternack bridge: <https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf>.
- D. Hanson, *On the product of the primes*, Canadian Mathematical Bulletin **15** (1972), 33–37, Theorem 1: <https://doi.org/10.4153/CMB-1972-007-7>. Its primary text states `lcm(1,…,n)<3^n`.
- J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois Journal of Mathematics **6** (1962), 64–94, Corollary 1, equations (3.5)–(3.6): <https://doi.org/10.1215/ijm/1255631807>, <https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf>. The needed bounds are `π(x)>x/log x` for `x≥17` and `π(x)<1.25506 x/log x` for `x>1`.
- Z. Deng, *A proof of the irreducibility conjecture for Legendre polynomials*, v2, 27 September 2026: <https://arxiv.org/abs/2609.22336v2>.
- K.-H. Nguyen-Dang, *Arithmetic of Jacobi polynomials*, v2, 10 December 2026: <https://arxiv.org/abs/2611.35364v2>. These last two sources are acknowledged antecedents of the resultant approach; the prepared Hahn proof derives its own required estimates and does not assume their main theorems.
