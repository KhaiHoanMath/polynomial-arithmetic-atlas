# Root-of-unity blocks: completed continuation results

All parameters below are fixed complex constants except the indeterminate `t`. The base arithmetic field `k` contains those fixed constants. The results determine geometric groups over `C(t)` and exact arithmetic groups over `k(t)`; they do not assert unchanged groups after a numerical specialization of `t`.

The repository snapshot inspected for this continuation was `dc68dc0`, in `/tmp/atlas-factors-round2-20261214`. No repository files were edited.

## Primary proof chapters

| Chapter | Complete new factor scope | Uniform coverage | Own verification |
|---|---|---|---|
| `carlitz_quadratic_residual_all_shifts.tex` | Al-Salam–Carlitz I/II, `n=mℓ+2` | Every primitive order `ℓ≥3`, every shift, both coordinate powers | PASS, 92,462 checks |
| `alternative_q_charlier_quadratic_residual.tex` | Alternative q-Charlier, `n=mℓ+2` | Every primitive order `ℓ≥3`, every shift, both coordinate powers | PASS, 547 checks |
| `carlitz_cubic_all_orders_all_shifts.tex` | Al-Salam–Carlitz I/II, `n=mℓ+3` | Every primitive order `ℓ≥4`, every shift, both coordinate powers | PASS, 278 checks |
| `alternative_q_charlier_cubic_all_shifts.tex` | Alternative q-Charlier, `n=mℓ+3` | Every primitive order `ℓ≥4`, every shift, both coordinate powers | PASS, 201 checks |

Each chapter has a compiled PDF, a standalone Python verifier, a source-hashed JSON certificate, and an independent proof audit under `../rational_exceptions/`. The proofs are uniform; the finite checks verify explicit identities, algebraic certificates, and concrete group constructions.

The separate `carlitz_cubic_fourth_root_all_shifts.tex` is an earlier completed special case retained unchanged. Its theorem is subsumed by the all-order cubic chapter. It has its own PDF, independent audit, and 6,353-check verification certificate.

## Shared notation

Write `Y=A X^d+B`, with `A,D≠0`, `d,s≥1`, and `a=D t^s`. Let `W(r,d)=C_d^r⋊S_r`; the full block has cyclic top `C_ℓ`, not `S_ℓ`. Let `H(r,d;h)` be the phase-sum subgroup `Σv_i=0 mod h`.

### Cubic Carlitz joint theorem

The exact factorization is

`U_(mℓ+3)(Y;a,q) = (Y^ℓ-a^ℓ-1)^m U_3(Y;a,q)`.

The two factors have degrees `ℓd` and `3d` and are geometrically irreducible. They are geometrically linearly disjoint for every `B≠1`. At `B=1`, put

`hℓ=gcd(d,sℓ)`, `h3=gcd(d,3s)`, `e=gcd(ℓ,3)`, `g=gcd(d,se)`.

Their geometric intersection is `C(t^(1/E))`, where `E=d/lcm(hℓ,h3)`. The joint geometric group has order `6ℓ d^(ℓ+2)/g`. This is an exact fiber product, with the full permutation action printed in the chapter.

For the exceptional joint constants, choose integers `u,v` with `u(ℓ/e)+v(3/e)=1`. The exact constant field is

`k(ζ_d, κ, λ)`, with `κ=1` for odd `ℓ`, `κ=ζ_(2d)` for even `ℓ`, and

`λ^g = (-1)^(u(ℓ−1)) q^(3v) (D/A)^e`.

The paper specifies both phase characters and proves every permitted arithmetic permutation occurs. At `q=i`, `A=D=B=1`, `d=8`, `s=1`, the component constants are both `Q(ζ_8)` while the compositum constants are `Q(ζ_16)`.

### Cubic alternative q-Charlier joint theorem

Put `u=-q^3 D t^s`. Its exact factors are

`K_(mℓ+3)(Y;a,q)=(-1)^m ((1-u^ℓ)Y^ℓ-1)^m K_3(Y;a,q)`.

The residual has full group `C_d wr S_3` for every shift. The two geometric splitting fields are linearly disjoint for every shift, with no exceptional intersections. Their joint orders are

| Shift | Geometric order | Exact constants |
|---|---:|---|
| `B=0` | `6ℓ d^4` | `k(ζ_(ℓd))` |
| `B≠0`, `B^ℓ≠1` | `6ℓ d^(ℓ+3)` | `k(ζ_d)` |
| `B^ℓ=1` | `6ℓ d^(ℓ+3)/gcd(d,ℓ)` | `k(ζ_d,κ)`, `κ^gcd(d,ℓ)=(-1)^(ℓ−1)` |

The last full factor group is the actual subgroup `J={(v,b):Σv_i=b mod gcd(d,ℓ)}`. Its full arithmetic action is printed explicitly.

The independent audit found a gap in an initial fourth-root boundary argument at `B=±1`: zero is not always a private branch point. The final proof compares the two inertia orders instead. For a purported common cyclic quotient of order `f|4`, residual zero inertia has order `f`, while full zero inertia has order `f/gcd(f,2)`. The mismatch excludes every nontrivial quotient. The final verifier includes 12 actual quotient-inertia comparisons and the corresponding group relations.

## Attribution and limits

The family normalizations are from Koekoek–Swarttouw, and the arguments use standard Kummer theory and ramification theory. Earlier Atlas component results are credited and the needed proofs are reproduced. The new derivations are not asserted to have historical priority.

These results complete the residual-two and residual-three scopes stated above. Together with the previously completed residual-zero and residual-one scopes, all indices are covered at primitive orders three and four. Residual degrees four and higher at larger orders are outside these chapters.
