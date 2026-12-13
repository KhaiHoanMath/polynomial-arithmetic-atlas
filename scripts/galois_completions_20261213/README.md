# Galois completions: exact verification and source integrity

This directory contains the verification programs and certificates supplied in
`Galois_completions_sources_2026-12-13(2).zip`, together with a reproducible runner
and an independent FLINT reconstruction of the extended Meixner inputs. The five
standalone proof articles are in
[`literature/manuscripts/2026-12-13-galois-completions/`](../../literature/manuscripts/2026-12-13-galois-completions/).

The written proofs establish the infinite statements. The checks below have two
different roles: some certify every member of a finite list required by a proof;
others check exact examples and identities in finite ranges. Passing the second
kind alone does not establish an infinite theorem.

## Exact scopes

| Article | Scope that the proof asserts |
| --- | --- |
| `chebyshev_uniform_all_powers.tex` | Over Q, every positive even raw index, both coefficients +2 and −2, and every positive input power, after removing the prescribed linear factor when the raw index is divisible by three. The quadratic boundary is proved separately. |
| `odd_coefficient_chebyshev_all_powers.tex` | Over Q, coefficients +3 and −3 in every positive degree and every positive input power, including separate linear and quadratic boundaries. The more general odd-coefficient theorem retains its explicit coprimality conditions. In odd degree both possible norm conductors must be retained. |
| `adjacent_classical_power_groups.tex` | Function-field adjacent pencils for Hermite, Laguerre with shape greater than −1, and Jacobi with both shapes greater than −1: every complex shift and both positive powers, with exact geometric actions and arithmetic constants. |
| `meixner_complete_groups.tex` | Every degree, shift and both powers for the 2,198 positive rational shapes A/B in lowest terms with B(A+21B) ≤ 1331; these include the integers 1 through 1310. Broader positive-shape results keep their stated shift, parity and degree restrictions. |
| `yamamura_fixed_primes.tex` | Symmetric groups for the fixed-prime degree classes at 3, 5, 7, 13, 17, 23 and 41 with the stated exclusions. The unrestricted all-degree conjecture remains open in this report. |

The function-field results keep the parameter indeterminate. They make no claim
that every numerical specialization has the generic group. The arithmetic
Chebyshev and Yamamura results are statements about the displayed polynomials
over Q.

## Run the checks

Use Python 3.12 with assertions enabled. From the repository root:

```sh
python -m pip install -r scripts/galois_completions_20261213/requirements.txt
python -B scripts/galois_completions_20261213/run_checks.py
```

The runner first verifies all 23 supplied programs and certificate files against
their original SHA-256 hashes. It copies them into a temporary directory, runs all
11 checks, and verifies the committed source bytes again. Programs that normally
write an adjacent JSON report therefore cannot overwrite the original evidence.
Two independent programs run at once by default; use `--jobs 1` for serial replay
or `--verbose` for their full output.

To check source integrity alone:

```sh
python -B scripts/galois_completions_20261213/run_checks.py --check-sources
```

### Complete finite proof inputs

| Check | What is established by the exact computation |
| --- | --- |
| `verification/verify_uniform_small_degrees.py` | In degrees 4, 6, 8, 10 and 12, reconstructs the Meixner finite sum and centered recurrence, the forced square-root coefficients, a Sylvester determinant, and the positive-coefficient factors excluding square fibers for every positive shape. |
| `verify_extended_coefficients.py` | Independently in FLINT, in degrees 14, 16, 18 and 20, reconstructs the finite sum, centered recurrence and forced square root, then checks all 14 stored necessary coefficients up to nonzero rational scalars. It uses no SymPy arithmetic. |
| `verification/replay_extended_certificates.py` | Recomputes both resultants in each extended degree from the recorded necessary coefficients and verifies every rational-polynomial Bezout identity. Together with the preceding check, it validates the complete stored obstruction, rather than only accepting a reported gcd. |
| `verification/verify_nonexceptional_small_degrees.py` | Reconstructs the degree 2, 3 and 4 remainder/resultant elimination and proves that every removed shape factor is nonzero for positive shape. |
| `verification/verify_yamamura_small_primes.py` | Proves closure of the three harmonic parent-and-child trees: 127 candidate children, and all 12 finite-field partial logarithms at 3, 5 and 7. The tree closure is exhaustive and imposes no upper bound on the theorem's degree. |
| `verification/verify_yamamura_harmonic_primes.py` | Proves the four additional harmonic trees: 372 candidate children, and all 90 partial logarithms at 13, 17, 23 and 41, including the stated odd-order exclusions. |

The large extended certificate is stored losslessly as
`verification/extended_square_certificates.json.gz`, with a deterministic gzip
header. `verification-manifest.json` records both its compressed storage hash and
the original uncompressed hash. The runner restores the original filename only
inside its temporary directory, so the original verification programs remain
byte-for-byte unchanged.

The costly original certificate generator is also included. It is optional
because the default run already reconstructs every necessary coefficient and
recomputes both resultants, then checks the stored Bezout identities independently.
To regenerate the degree 14, 16, 18 and 20 certificates in SymPy before replaying
them, run:

```sh
python -B scripts/galois_completions_20261213/run_checks.py --regenerate-extended
```

### Exact diagnostics in finite ranges

| Check | Diagnostic scope |
| --- | --- |
| `verification/check_arithmetic_chebyshev.py` | 1,161 exact recurrence, resultant, discriminant, sign, residue, low-degree group, character and sample irreducibility checks. The fractional-trace and Kummer arguments remain written proofs. |
| `verification/check_low_degree_boundaries.py` | 64 exact examples for the separate quadratic and linear boundary arguments, including actual quartic and sextic Galois-group computations. |
| `verification/check_adjacent_classical.py` | Exact normalizations, differential identities, parameter discriminants, resolvents and illustrative examples. |
| `verification/audit_adjacent_classical.py` | Independent FLINT identities from finite defining sums for Hermite, Laguerre and Jacobi in a finite degree and parameter range. |
| `verification/audit_meixner_power_obstruction.py` | Exact difference equations, endpoint factorizations, midpoint recurrences and generic Wronskian coefficients used as diagnostics for the higher-power proof. |

The Yamamura programs additionally accept `--discriminants-through N`. Those
optional rational-discriminant computations are diagnostics, separate from their
complete finite harmonic and finite-field proof inputs.

The additional `check_mixed_character_example.py` checks the coefficient-three
case of seed degree 3 and exponent 248. It proves the cubic seed irreducible,
recomputes discriminant 837, conductors 93, −24 and −248, and the exact
5,491,077,120-element affine action. A permitted triple distinguishes the
mixed character from an incorrect conductor-eight-only rule, even though the
two putative groups can have the same order. This diagnostic is separate from
the all-degree proof.

## Source rendering and readable references

The four single-family articles retain every one of the 2,390 mathematical
expressions in their original body, in order. An independent Pandoc JSON
comparison checks this without importing the renderer. It also checks the
original TeX hashes, every source label, local targets, readable appendix labels
and strict KaTeX parsing. The shared adjacent-pencil article is rendered into
one method note and four family applications, each with its own statement,
seed proof, arithmetic constants and degree-one factors.

With Pandoc **3.1.11.1**, Node dependencies installed by `npm ci`, and Python:

```sh
python -B scripts/galois_completions_20261213/render_sources.py --check
python -B scripts/galois_completions_20261213/render_adjacent.py --check
python -B scripts/galois_completions_20261213/verify_rendered_source_fidelity.py
```

The edition restores section-based theorem numbers and lettered appendix
references. Untagged equations use descriptive links. Bibliography entries and
source URLs remain clickable. Source files are unchanged; those editorial
transformations are reproducible. The CI installer pins the official Pandoc
release package and checks its SHA-256 digest.

## Publication gates

Both `.github/workflows/pages.yml` and `.github/workflows/validate.yml` run this
suite with pinned dependencies. The Pages deployment requires this new job in
addition to every existing gate. This directory is distinct from the earlier
singular `scripts/galois_completion_20261213/`, which retains the Perron, cyclic
Laguerre, zero-base q-Hermite and central-path proofs and their verification.
