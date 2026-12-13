# Six complete Galois classifications

Research and review dated 13 December 2026. The baseline is commit `d0451a7`.
The written proofs establish the infinite statements. The Python programs
check exact identities, finite permutation actions, local polygons and separate
modular examples; finite samples do not infer an infinite theorem.

## Complete scopes and proof sources

| Family | Written proof | Exact scope |
| --- | --- | --- |
| Perron | [Coefficient valuation three](classical/perron_common_eight.md) | Every `n >= 2`, odd integer `a`, `gcd(n,a)=1`: `X^n+8aX+1` and its reciprocal have group `S_n`. |
| Perron coefficient sixteen | [Complete dyadic degree ranges](classical/perron_sixteen.md) | Every `n >= 2` with `v2(n) != 4`: `X^n ± 16X + 1` and its reciprocal have group `S_n`. |
| Generalized Laguerre | [Normalized cyclic parameter covers](geometric/laguerre_cyclic_covers.md) | Every rational branch pair, both powers, all degrees, exact low-degree exceptions and arithmetic constants. |
| Continuous big q-Hermite | [Zero base, all shifts and both powers](geometric/zero_base_shifted_powers.md) | Every complex shift geometrically, every rational shift arithmetically, and all positive powers. |
| Even central paths | [Complete powered groups](combinatorial/central_path_power_groups.md) | Every even path size and both positive powers, with exact imprimitive groups and constants. |
| Odd central paths | [Complete moving-factor groups](combinatorial/central_odd_path_power_groups.md) | Every moving-factor degree, complex shift and both powers; all rational arithmetic actions and radical constants. |

The [translated-shape Laguerre proof](laguerre/shifted_shape_powers.md) is an
independent treatment of the affine parameter subfamily, subsumed by the
normalized cyclic-cover theorem. The source-comparison notes identify the
earlier Atlas scopes and classical inputs. No historical-priority assertion
is made.

## Reproduce the computations

Use Python 3.12 with assertions enabled. From the repository root:

```sh
python -m pip install -r scripts/galois_completion_20261213/requirements.txt
python -B scripts/galois_completion_20261213/run_checks.py
```

Each individual checker can also be run directly. It writes the adjacent JSON
report and prints its verified counts. The graph reports include elapsed
runtime, so their bytes can change between successful runs.

| Checker | What it verifies |
| --- | --- |
| `classical/verify_perron_common_eight.py` | Integer binomial valuations, exact Newton polygons, different towers, Herbrand bounds, strict root-discriminant inequalities, the modulo-16 obstruction, and six independent Frobenius certificates. Each modular factor is replayed with an integer Rabin irreducibility test. |
| `classical/verify_perron_sixteen.py` | The complete 13-level coefficient tree and five exact modular certificates are proof inputs. Exact Odlyzko inequalities and an exhaustive inertia-order enumeration are also checked; local polygons and Herbrand identities support the infinite ramification argument. |
| `geometric/check_laguerre_cyclic_covers.py` | Recurrence and derivative identities, local fibers, direct discriminants, character-support diagnostics, exceptional square classes and the quaternionic octic action. |
| `geometric/check_zero_base_shifted_powers.py` | Recurrence/Riccati identities, branch discriminants, rational exceptional-shift patterns, complete arithmetic permutation actions, binomial boundaries and separate numerical examples. |
| `combinatorial/verify_central_path.py` | Independent tridiagonal determinants, Chebyshev identities, branch separation checks, norm signs and explicit geometric/arithmetic groups. |
| `combinatorial/verify_central_odd_path.py` | Odd-path factorization, differential identities, rational exceptional shifts, branch discriminants, explicit group actions and cyclotomic characters. |

The all-degree arguments remain visible in the proofs: the dyadic normal
closure calculation; exhaustive support of wreath-product characters; the
full Kummer relation subgroup; branch separation by a strict annulus; and the
half-plane proof of simple distinct critical values.

## Catalogue and publication

The public proof inputs and exact catalogue statements are in
`content/named-updates/2026-12-13-galois-completion/`. The six entries are new
scopes. The broader records for Perron, arbitrary Laguerre substitutions,
arbitrary fixed q-bases and one moving matrix potential keep their earlier
status and quantifiers. The graph results concern an indeterminate potential;
the odd-path theorem concerns its moving factor.

`baseline_candidate_inventory.json` records 76 baseline entries with proved
irreducibility/factorization and an incomplete Galois status. These are scoped
records, not 76 distinct irreducible families: some records are factorization
criteria and some have prescribed fixed factors.

The shared [half-plane criterion](combinatorial/half_plane_criterion.md) is a separate method page and report appendix. Its checker is `combinatorial/verify_half_plane.py`.

The [rational cyclic-cover appendix](geometric/zero_base_cyclic_cover_appendix.md) extends the zero-base result to every rational two-point branch cover and evaluates every rational radical constant field. Its standalone checker is `geometric/check_zero_base_cyclic_covers.py`. The seven exact Odlyzko comparisons and exhaustive inertia enumeration are also independently replayed by `classical/verify_dyadic_tame_three.py`.

The six theorem scopes are selected in `highlights.json` and included in the
public highlight registry. Both publication and pull-request validation run
the exact diagnostics. Existing website and proof-preservation gates remain.
