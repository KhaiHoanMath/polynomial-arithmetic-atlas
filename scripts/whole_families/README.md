# Whole-family certificates and exact checks

This directory preserves the verification material from the two research
packages supplied on 11 December 2026:

- `complete_irreducibility_sources_and_certificates(1).zip`;
- `complete_polynomial_families_sources(1).zip`.

All **24 original input files** are retained byte for byte. Ten larger JSON
ledgers use deterministic gzip storage. The
[input manifest](input-manifest.json) records the original archive names and
digests, original member paths, original and stored byte counts, and both
SHA-256 digests. The 24,100,271 original bytes occupy 2,663,960 stored bytes.
The source scripts are unmodified.

## Run the complete default collection

Use **Python 3.12**, with assertions enabled, and the pinned dependencies:

```bash
python -m pip install -r scripts/whole_families/requirements.txt
python -B scripts/whole_families/run_certificates.py
```

The requirements pin `python-flint==0.9.0` and `sympy==1.14.0`. The runner
checks the package versions needed by the selected targets. It rejects
Python `-O` and any defined `PYTHONOPTIMIZE` environment variable because
the source programs use assertions for their verification conditions.

The default runs all **13 principal targets**: ten orthogonal-polynomial
certificate replays, the ordered-recurrence counterexample, and two sparse
polynomial identity checks. Two further diagnostics are optional. Each child
process must exit successfully; the runner stops with a failing exit status
on the first failure.

To list all targets or check the entire supplied input inventory without
executing any verifier:

```bash
python -B scripts/whole_families/run_certificates.py --list
python -B scripts/whole_families/run_certificates.py --check-inputs
```

These two modes require only the Python standard library. The input check
restores compressed files, verifies both digests and byte counts, and checks
the complete input-file inventory and temporary relative paths. A filtered
replay still checks every packaged input before executing the selection.

## Groups and optional targets

```bash
python -B scripts/whole_families/run_certificates.py --group orthogonal
python -B scripts/whole_families/run_certificates.py --group sparse
python -B scripts/whole_families/run_certificates.py --only jacobi_a5 radau
python -B scripts/whole_families/run_certificates.py --only bessel_finite derivative_disk
python -B scripts/whole_families/run_certificates.py --include-optional
```

`--only` and `--group` are alternative selectors; each accepts several names
and may be repeated. An explicitly named optional target runs with `--only`.
`--include-optional` adds optional targets within the selected groups; with
no selection it runs all fifteen targets. Execution follows manifest order.

## Orthogonal-polynomial certificate replays

| Target | Polynomial range | Finite certificate coverage |
| --- | --- | --- |
| `legendre` | Legendre parity residuals | Every `2 <= n <= 255`: 160 integer inequalities, 53 Eisenstein cases, 41 modular cases |
| `radau` | Uniform-weight Gauss–Radau interior polynomial | Every `1 <= n <= 279`: one linear case, 116 Eisenstein cases, 162 modular cases |
| `jacobi_a1` | Jacobi shape `(1,0)` | Every `1 <= n <= 1999`: 1,888 inequalities, 110 modular cases, one linear case |
| `jacobi_a2` | Jacobi shape `(2,0)` | Every `1 <= n <= 1999`: 1,801 inequalities, 197 modular cases, one linear case |
| `jacobi_a3` | Jacobi shape `(3,0)` | Every `1 <= n <= 1999`: 1,771 inequalities, 227 modular cases, one linear case |
| `jacobi_a4` | Jacobi shape `(4,0)` | Every `1 <= n <= 1999`: 1,722 inequalities, 276 modular cases, one linear case |
| `jacobi_a5` | Jacobi shape `(5,0)` | Every `1 <= n <= 1999`: 1,675 inequalities, 323 modular cases, one linear case |
| `gegenbauer_r1` | Gegenbauer parameter `3/2` | Both parities `n=2m+delta`, every `1 <= m <= 999`: 1,918 inequalities, 80 modular cases |
| `gegenbauer_r2` | Gegenbauer parameter `5/2` | Both parities, every `1 <= m <= 999`: 1,894 inequalities, 104 modular cases |
| `gegenbauer_r3` | Gegenbauer parameter `7/2` | Both parities, every `1 <= m <= 999`: 1,866 inequalities, 131 modular cases, one explicit reducible case |

The modular replays reconstruct their input polynomials from exact
recurrences and contiguous identities. They verify every supplied
finite-field factor with Rabin's irreducibility criterion, multiply the
factors back, check good reduction, and intersect the possible rational
factor degrees. They do not call a polynomial factorization oracle.
The direct Legendre replay also checks the Eisenstein coefficients
explicitly. The Radau replay checks the indices and primes for the
Eisenstein cases, whose uniform coefficient argument is in the written
proof. All ten replays check that their stated finite ranges are exhausted.

The analytic tails remain mathematical arguments in the accompanying
proofs: `n >= 256` for the direct Legendre proof, `n >= 280` for the
dedicated Radau proof, `n >= 2000` for the five Jacobi shapes, and
`m >= 1000` for the three Gegenbauer families. Some rational numerical
bounds at the start of a tail are checked by the source scripts; the
runner does not turn a finite sample into an infinite theorem.

The Gegenbauer exception is retained as a successful **reducible** case:
`C_2^(7/2)(X) = (7/2)(3X−1)(3X+1)`. A successful replay does not assert
irreducibility at that index. Reflected Jacobi shapes, Zernike and Hahn
transfers, generic Pasternack, and power-substitution results use separate
arguments in the proof chapters; these are not additional certificate
families silently tested here.

`ordered_recurrence_counterexample` is a default exact rational calculation
of the displayed degree-six recurrence factorization. It refutes the
overly general ordered-recurrence criterion identified in the supplied
notes. It neither refutes nor proves the specifically stated Hahn and
Pasternack results.

## Sparse-polynomial identity checks

| Target | Scope |
| --- | --- |
| `sparse_identities` | The two ternary cubic exceptions, all eight height-two cubic and sixty height-two septic exception formulas, representative Newman cyclotomic identities, necklace index identities, and the factorial theorem's small valuation row and shift-boundary counterexample |
| `sparse_discriminants` | The all-index necklace discriminant identity at six selected indices, and the printed full-sign quartic discriminant example |

These are exact checks of formulas and exceptional patterns. They are
**illustrative checks**, not a finite reduction proving the uniform
necklace, factorial, Newman, or signed-divisor theorems. Those statements
have the written uniform arguments and their explicitly cited inputs,
including Dimitrov, Faulkner, Nagura and Hanson. The symbolic
discriminant program uses exact SymPy arithmetic.

The two programs regenerate their JSON reports in a temporary copy.
The runner then compares the regenerated reports with the original
records byte for byte, in addition to requiring every assertion to pass.

## Atlas supplementary identities

The separate SymPy script below checks identities and normalizations in the
three orthogonal supplements added by this Atlas edition. It reconstructs
the two exceptional Hahn quadratics from their terminating hypergeometric
sums; checks the centered shape
`r=3/2` through degree eight, including its recurrence, split fibers,
squarefree residual constants and Jacobi–Gegenbauer relation; and compares
210 radial Zernike factorial expansions with the Jacobi normalization.
It also checks ten exceptional Zernike power factorizations and their
Eisenstein factors. It rejects disabled assertions and prints compact JSON.

```bash
python -B scripts/whole_families/check_atlas_supplements.py
```

These are exact finite identity checks, **not uniform irreducibility
proofs**; the infinite conclusions use the arguments in the supplementary
chapters. This script is independent of the 24 original input files and
does not alter the fifteen original replay targets.

## Optional diagnostics

| Target | Scope |
| --- | --- |
| `bessel_finite` | The finite `2 <= n <= 2479` witness audit from the Filaseta–Trifonov argument; the separate infinite-range estimates remain external inputs |
| `derivative_disk` | Exact Schur reductions at `m=6,30,42,70,105,210`; at `m=210` the reciprocal gcd separates failure of strict disk stability from a unit-circle root |

The Bessel audit uses exact integer-power comparisons and a deterministic
prime sieve. Its regenerated CSV and JSON must match the supplied records.
The disk diagnostic must reproduce its original JSON record. It explains
why a proposed proof that all necklace-derivative roots lie in the unit
disk would fail; it is not an irreducibility test and is not an input to
the uniform derivative proof.

## Original bytes and isolated execution

Compression uses gzip level nine, timestamp zero, and an empty original
filename. The manifest's `sha256` and `bytes` describe the original
uncompressed bytes; `stored_sha256` and `stored_bytes` describe the
repository file. Restoration does not parse or rewrite JSON.

Every replay restores all scripts and data into a `TemporaryDirectory`
with the required sibling-import layout. Scripts run in their restored
directories. Generated reports and bytecode do not enter the checked-in
input tree, and the temporary directory is removed on success or failure.
Replay does not download verifier programs or certificate data.

This runner does not publish files or build the website. The repository
keeps these verification inputs; the website renderer uses the separate
mathematical proof chapters and catalogue records.
