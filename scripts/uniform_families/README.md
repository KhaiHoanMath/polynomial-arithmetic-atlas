# Uniform-family proofs and verification

This directory accompanies the two supplied complete-family reports and the
separate Misiurewicz manuscript incorporated on 11 December 2026. The website
contains 35 chapters preserving the two reports, together with a separate
dynamical portrait note. The original TeX and recovered Markdown are in
`literature/manuscripts/2026-12-11-uniform-families`.

The verification has three different roles:

1. **Complete finite proof inputs.** The Laguerre arguments reduce all possible
   degrees to specified finite sets. Their verifiers regenerate the sets and
   check every required witness. Both the positive 2160 and earlier 1806
   arguments, and the negative 1806 triangle, are retained.
2. **Exact finite certificates and identities.** These check the exceptional
   cubics and quartics, q-family changes of coordinates, factorization formulas,
   and the four explicit dynamical group examples.
3. **Source fidelity.** Every mathematical expression in the two uploaded TeX
   files is compared with the corresponding website chapter. This is a
   transcription check, separate from the mathematical proof review.

An identity check at finitely many indices does not prove an unbounded theorem.
The algebraic, geometric and norm arguments in the chapters supply those
conclusions. The individual suite READMEs identify the role of each computation.

## Reproduce the checks

Use Python 3.12, a C++17 compiler (`g++` by default), and the pinned exact
arithmetic libraries:

```sh
python3 -m pip install -r scripts/uniform_families/requirements.txt
python3 -B scripts/uniform_families/check_render_fidelity.py
python3 -B scripts/uniform_families/run_certificates.py
```

The full runner uses temporary directories. It never overwrites a preserved
input or archived expected result. It requires no network after dependencies
are installed. Do not use Python's `-O` option or set `PYTHONOPTIMIZE`: the
original programs use assertions as mathematical checks, and the runner
rejects optimized execution.

Select one or more suites with repeated `--suite` arguments:

```sh
python3 -B scripts/uniform_families/run_certificates.py --suite algebraic --suite dynamics
```

| Suite | What is checked | Exact scope |
| --- | --- | --- |
| `laguerre` | Original-file hashes, complete Pell/smooth-number reductions, every candidate and prime witness, final residual certificates | Positive parameters through 2160; earlier positive proof through 1806; negative triangle through 1806 |
| `algebraic` | 17 unchanged recovered programs and an independent 20-check reconstruction | Newton, classical and q-family identities, low-degree obstructions, positive-pencil calculations |
| `necklace` | Two unchanged diagnostic programs with byte-for-byte report comparison, plus 124 independent identities | 11,232 original finite checks; the infinite conclusions use the written proofs |
| `sparse` | Three unchanged programs with exact report comparison | Stern transfer identities, Lucas trace factors, and the one-parameter quartic/octic diagnostic ranges |
| `dynamics` | Integer construction, eight finite-field factorizations, Frobenius/gcd irreducibility certificates, factor-degree intersections | Four quadratic portraits and the reduced sextic identity/discriminant |
| `structural` | Independent exact determinant and graph checks | 80 small graph examples, rational degree loss, and exact genus/pencil counterexamples delimiting the hypotheses |

The sparse integer diagnostic checks
`H_a=(X²+1)²−aX³` and `H_a(X²)` for `−500≤a≤500`. It does not sweep the entire
two-integer quartic theorem. The dynamical finite checks do not prove the
uniform all-period theorem; that manuscript retains its separate claim label.

## Important finite counts

| Input | Count |
| --- | ---: |
| Pell equations in the positive 2160 reduction | 16,383 |
| Consecutive 43-smooth pairs | 1,153 |
| Nonlinear candidates in that proof | 209,458 |
| Linear candidates in that proof | 29,332 |
| Surviving integer roots | 92 |
| Large-degree prime-interval inequalities | 423,694 |
| Earlier positive 1806 small-factor candidates | 2,007,108 |
| Earlier independent local exclusions | 21,103 |
| Earlier large-degree prime-product blocks | 295,970 |
| Negative-parameter triangle pairs | 1,628,110 |
| Negative-parameter prime witnesses | 6,184,009 |
| Negative pairs closed by Newton polygons | 1,627,861 |
| Negative residuals closed by positivity or the cubic argument | 244 |
| Final negative cases | 5 |

The positive interval and negative triangle have different endpoints. An
irreducibility result does not determine the full Galois group of a power or
rational composition.

## Source preservation and rendering

The recovered archives passed their complete original hash manifests, and
their assembled TeX files match the uploaded files byte for byte. Each suite
records the exact original members used. Large Laguerre ledgers use lossless,
deterministic gzip storage; both original and stored hashes are checked.

`check_render_fidelity.py` is independent of the renderer and requires only
the Python standard library. It checks all four preserved report source
hashes, the separate dynamical manuscript hash, all chapter anchors and all **6,452** mathematical expressions directly
against the two TeX files. Equivalent set-difference notation, declared
operator macros and one unsupported array spacing instruction are normalized.
Indices, coefficients, signs, exception values and equation tags are retained.

Regenerating the HTML requires Pandoc:

```sh
python3 scripts/render-uniform-family-manuscripts.py
python3 scripts/uniform_families/check_render_fidelity.py
```

The ordinary website build uses the checked HTML and does not require Pandoc
or a TeX installation. Repository research inputs remain outside the deployed
website. The deployment workflow retains all earlier certificate jobs and
adds this edition's checks as a required job.
