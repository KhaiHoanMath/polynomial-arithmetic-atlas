# Independent catalogue audit: family Galois updates

## Verdict and scope

I compared every entry patch in `content/named-updates/2026-12-12-family-groups/` with its corresponding family manuscript in `literature/manuscripts/2026-12-12-family-groups/`, and with the earlier catalogue fields that the patch retains. The pass also included the newly added independent-cell rook entry.

The current batch contains **29 entry patches**: **24 existing records upgraded to a complete scoped Galois classification, three new complete records, and two broader records correctly retained as Partial**. Thus 27 patches have `galoisStatus: Proved` and two have `galoisStatus: Partial`. The three new complete records are native-coordinate Charlier, native-coordinate Carlitz, and independent-cell rook polynomials.

The mathematical classifications agree with the manuscripts. I found no group-formula, constant-field, coefficient-field, compound-family, or status overclaim requiring a theorem to be withdrawn. The two scope clarifications concerning unit residuals and the Carlitz degree-zero definition were reported during the pass and have already been corrected by the integrating agent. One terminology correction remains identified below: the argument-coordinate q-Bateman entry calls an input-power substitution an “output power.” No main-repository file was edited by this reviewer.

This pass checks catalogue assertions against the complete arguments and exact scopes. It does not claim to re-prove all unrelated source manuscripts from scratch. The nine classical/orthogonal source proofs received the earlier full adversarial review and exact certificate replays recorded in `orthogonal-audit.md`. Rogers–Szegő, Stieltjes–Wigert, and native Charlier received the further full independent argument reconstruction recorded in `root-rogers-charlier-independent-audit.md`. The rank-two and q-Hermite source proofs had already passed the separate independent review reported by the integrating agent.

## Corrections found and their resolution

### 1. Rogers–Szegő and Stieltjes–Wigert: restrict the residual group formula to nonconstant residuals

The first version of each catalogue summary wrote the positive-degree residual formula after only `n=2m+δ`, whereas the manuscripts explicitly assume `m≥1`. The rows also include the residuals at `n=0,1`, which are units. Applying the unqualified displayed formula at those indices could assign a nontrivial arithmetic constant field to a unit; for Stieltjes–Wigert it could even assign a nontrivial geometric factor `C_e`.

**Verified correction:** both entries now begin the group formula with `n=2m+δ≥2` and explicitly state that the residuals at `n=0,1` are units with trivial groups. The original degree-one binomials retain their separately proved groups. The same correction appears in the duplicated `summary` field.

### 2. Carlitz: distinguish the `n≥3` residual formula from the low-degree boundary

The first definition applied `R_n=C_n/(1+q^{n/2}T)` at every even index, which would include `n=0`, when `C_0=1`. The order and constant-field formula also needed its manuscript restriction `n≥3`.

**Verified correction:** the quotient is now defined for even `n≥2`, with `R_0=1`; the group-order paragraph says `n≥3`; and the unit residuals at `n=0,1,2` are explicitly assigned trivial groups. The original `n=2` polynomial remains the fully classified binomial.

### 3. q-Bateman: power terminology

The entry `q-bateman-polynomials-terminating-22-sequence` has the note:

> The theorem holds for every output power in the algebraic polynomial variable, with q transcendental.

The family is `Z_n(X^d;q)`. The correct phrase is **“every input power”**, or more explicitly **“every substitution `Z=X^d`”**. Raising the output `Z_n(X;q)` to a power is a different operation. This is a terminology correction, not a defect in the theorem or proof.

## Record-by-record findings

| Catalogue record | Status | Checked scope and conclusion |
|---|---|---|
| `generic-generalized-laguerre-polynomial-with-squared-argument` | Proved | Stable ID retained; title and definition correctly expand to every input exponent. All `n,d≥1`, generic shape, characteristic-zero field. Geometric `C_d wr S_n`, common arithmetic cyclotomic action, exact `k(ζ_d)` constants; degree zero is a unit. |
| `gegenbauer-ultraspherical-generic-parameter` | Proved | Generic λ, every `n=2m+ε≥2,d≥1`; residual degree `2dm`, raw odd zero multiplicity `d`. Geometric `C_(2d) wr S_m`, exact `k(ζ_(2d))`; no fixed-parameter overclaim. |
| `hahn-fixed-edge-shapes-all-powers` | Proved | Eighteen ordered shapes `(j,0),(0,j)`, `1≤j≤9`, not nine shapes. Every degree and exponent, generic endpoint N. The two Jacobi exceptional inputs are handled in the manuscript. Geometric/arithmetic groups and constants agree with the complete proof and certificates. |
| `iliev-xu-diagonal-hahn-boundary` | Proved | Exactly `ℓ₁=ℓ₂=n`. Bivariate absolute irreducibility is distinguished from the parity factor. The noncentral action is `C₂ wr S_floor(n/2)` with rational constants; `n=0,1` are explicit. No assertion of the larger Iliev–Xu conjecture or all input powers. |
| `pasternack-polynomials-and-the-centered-gram-pencil` | Proved | Generic parameter, all input exponents, residual degree `2dm`; full geometric `C_(2d) wr S_m`, rational cyclotomic arithmetic extension. Unit and forced-zero boundaries are correct. The proof's finite computation is a bridge inside a proved all-degree argument. |
| `lommel-polynomials-with-free-order` | Proved | Free order and any nonzero constant scale γ are retained. The scaling does not introduce an extra algebraic constant. Residual degree, parity, `C_(2d) wr S_m` and constants agree with the proof. |
| `classical-q-lommel-polynomials` | Proved | The classical q-Lommel recurrence is explicitly stated with independent c,q. All powers, parity factor and unit boundaries are correct. The degeneration preserves the actual input-power coordinate. |
| `evenodd-q-lommel-polynomials` | Proved | The alternating recurrence is distinct from classical q-Lommel and type RI. All parameters, powers, groups, constants and parity boundaries match the proof. |
| `type-r-i-q-lommel-polynomials` | Proved | Independent c,q, every `n,d≥1`, no forced parity zero. Geometric `C_d wr S_n`, exact cyclotomic arithmetic extension, and the degree-one binomial are all correct. |
| `rogers-szego-residual-all-input-powers` | Proved | Positive-degree formula now explicitly has `n≥2`. Pair flips negate rotations. The odd raw factor raises the common arithmetic cyclotomic field from `Q(ζ_u)` to `Q(ζ_(2u))`; it is not treated as a disjoint factor field. |
| `stieltjes-wigert-residual-all-input-powers` | Proved | Positive-degree formula now explicitly has `n≥2`. The extra common parameter radical has order `u/gcd(u,2n)`, and restoring the odd factor changes it to `u/gcd(u,n)`. The specified flip action and exact constants agree with the joint-field proof. |
| `charlier-native-coordinate-power-groups` | Proved; new | All `n,a,b≥1`; the constrained rotation group for `n≥3`, the `n=2` parity split, the exact two-orbit action, and the degree-one binomial boundary are all supplied. The group is not inferred from order alone. |
| `charlier-coordinate-powers` | Partial | The original fixed affine substitutions remain in scope. The native theorem does not determine every affine-shifted group. Retaining Partial is necessary and correct. |
| `carlitz-native-coordinate-power-groups` | Proved; new | Exact affine images, not an unjustified split extension. The parity character and the common parameter radical are retained. The unique geometric reducibility case `n=4`, even a,b is explicit, while rational irreducibility persists. The low-degree correction is now applied. |
| `carlitz-simultaneous-coordinate-powers` | Partial | Arbitrary dominant mixed monomial pullbacks remain a broader scope than simultaneous coordinate powers. Their groups are not claimed by the new theorem. |
| `rank-two-symmetric-all-coordinate-powers` | Proved | Covers Hall–Littlewood, Jack, and Macdonald, each with a separate proof. The base field correctly includes Y when the polynomial variable is X. Residual formula has `m≥1`; odd whole-polynomial constants and root action retain the shared binomial field. Rectangle zeros and unit residuals are handled separately. |
| `q-hermite-three-integer-strong-residuals` | Proved | All integer r,b, positive s and every input power are retained. The three named q-Hermite systems have separate notes. The formula has `n≥2`; unit residuals and the fixed zero root do not acquire spurious groups. |
| `q-bateman-polynomials-terminating-22-sequence` | Proved | Every `n,d≥1`, generic q, full degree-nd action and exact `Q(ζ_d)`. The theorem itself is correct; change “output power” to “input power” in the catalogue note. |
| `q-bateman-and-q-pasternack-polynomials-multiplicative-fourier-coordinate` | Proved | Both A=1 and independent A,q are covered by separate proofs. The A=1 specialization is separable and degree-preserving. This is the algebraic Fourier coordinate `Y=X^d`, not an assertion for fixed q or an additive exponent. |
| `graph-schrodinger-all-coordinate-powers` | Proved | Fixed symmetric matrix, independent potentials, every exponent vector. No positivity restriction is silently needed. Connected size at least two has the full wreath group; both singleton branches and disconnected products are exact, with a shared arithmetic cyclotomic action. |
| `graph-schrodinger-independent-potentials-rational-compositions` | Proved | The fixed rational map's own monodromy H is retained as input. Every unpowered singleton is included. Potential powers on larger components preserve the full group; powered singletons have the separate intersection criterion. The arithmetic group is a fiber product, with no assumed splitting. |
| `matching-residual-arbitrary-coordinate-powers` | Proved | Signed matching normalization has positive norm. Unique maximum matching imposes exactly the stated sum-of-rotations congruence; nonunique maxima give the full wreath kernel. The forced zero is exact. Unsigned rook arithmetic is not identified with this formula. |
| `rook-independent-activity-power-groups` | Proved; new | Independent cell variables, every board, every activity and input power. The line-graph reduction, singleton binomials, empty-board unit, component product, unsigned norm sign and constants `k(μ_M)` all agree with the manuscript. The odd rotation congruence is well defined because `2h` divides M. |
| `multivariate-tutte-arbitrary-coordinate-powers` | Proved | Connectedness is matroid connectedness. Nontrivial components, rank one, singleton coloops, loops as units and direct sums are handled. Coloop constants correctly retain the negative-binomial sign. |
| `weighted-independence-arbitrary-coordinate-powers` | Proved | Arbitrary positive spectral weights and activity powers. The degree D, gcd g, and unique-maximum obstruction h match the proof. The arithmetic constants apply to coefficient-one activity monomials; arbitrary fixed nonzero complex multipliers retain only the stated geometric assertion. |
| `integral-sparse-quartic-complete` | Proved | Every integer pair. The even branch, repeated factors, two cyclic-cubic exceptions, discriminant/resolvent tests and absence of C₄ all match the theorem. D₄ is explicitly order eight and the natural root actions are supplied. |
| `integral-reciprocal-form-octic-complete` | Proved | Every integer coefficient. The seven ordered cases retain all exceptional intersections. Whole splitting fields are classified, not a product of the individual factor groups. No further arbitrary-power group theorem is claimed. |
| `necklace-level-three-two-three-indices` | Proved | Complete substantial subfamily at level three and indices `2^a3^b`, all `a,b,u≥1`. Every positive d occurs. The cyclotomic/discriminant and parity characters agree with the exact whole-polynomial affine action; residual-only parity is distinguished. |
| `dilcher-stolarsky-stern-at-most-five-terms` | Proved | Correct recurrence, ten odd seeds including the unit and cyclotomic cases, seven noncyclotomic residuals, every positive input exponent. The constant-product relation, fundamental-discriminant characters, conductor intersections and seed-17 cyclotomic companion are retained. This is distinct from ordinary Stern polynomials. |

## Cross-family decisions checked

1. **Complete means complete in the stated field and parameter range.** Generic deformation parameters remain independent; none of the new function-field theorems is promoted to all fixed numerical parameters.
2. **Arithmetic and geometric groups remain distinct.** The appropriate common cyclotomic scalar action is retained, and component fields share that action instead of receiving independent copies.
3. **Root actions are specified.** The exceptional Carlitz, Charlier, rank-two, reciprocal, necklace and Stern cases point to actual permutation prescriptions. An order alone is not used as the mathematical determination.
4. **Forced factors are not assumed independent.** The Rogers, Stieltjes, Carlitz, rank-two, necklace, and Stern descriptions compute their joint fields or explicitly constrain the common character. Graph and board factors use independent parameter sets, with their common constants retained.
5. **Complete native subfamilies do not upgrade larger unresolved rows.** Charlier affine shifts and Carlitz mixed monomial pullbacks remain Partial. This is consistent with displaying their new substantial complete subfamilies separately.
6. **The new independent-rook entry is mathematically separate from numerical rectangular-rook specializations.** No unsupported specialisation theorem has been introduced.

## Supporting review files

- `orthogonal-audit.md`: full nine-family audit, precise theorem statements, literature verification and proof-critical certificate replay results.
- `prepared/orthogonal/metadata.json`: stable IDs, exact scopes, source links and proof/certificate dependency paths for those nine records.
- `root-rogers-charlier-independent-audit.md`: independent reconstruction of Rogers squareclass and cyclotomic-residue steps, Stieltjes joint-field calculation, and the Charlier constant-extension argument and small-degree actions.

The actual source URLs and theorem dependencies remain in those reviews and in each manuscript. The present file records the catalogue-to-proof consistency review and the concrete corrections it produced.
