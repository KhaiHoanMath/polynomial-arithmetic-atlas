# Further-family proofs and exact verification

This directory preserves the finite verification material for the two further
research reports supplied on 11 December 2026. The source archives referenced
in the attachments were recovered, their complete `SHA256SUMS` inventories
were checked, and their standalone TeX reports were compared with the uploaded
files byte for byte.

The [input manifest](input-manifest.json) records both archive hashes and the
original member paths, byte counts and hashes of all **60 retained inputs**.
The source programs are unchanged. Larger JSON records are stored with
deterministic gzip compression: 92,172,252 original bytes occupy 18,652,581
stored bytes. The original proof sources and the web adaptation record are in
[`literature/manuscripts/2026-12-11-further`](../../literature/manuscripts/2026-12-11-further).

## Run all twelve targets

Use Python **3.12** with assertions enabled:

```bash
python -m pip install -r scripts/further_families/requirements.txt
python -B scripts/further_families/run_certificates.py
```

The dependencies are pinned to `python-flint==0.9.0` and `sympy==1.14.0`.
The runner rejects `-O` and any defined `PYTHONOPTIMIZE`, checks the complete
stored inventory and every original hash, restores the original layout in a
temporary directory, and stops on any failed child process. Decompression is
bounded by the declared original size. Generated reports are compared with
the supplied records byte for byte. The working tree is not modified.

```bash
python -B scripts/further_families/run_certificates.py --list
python -B scripts/further_families/run_certificates.py --check-inputs
python -B scripts/further_families/run_certificates.py --group composition
python -B scripts/further_families/run_certificates.py --group arithmetic
python -B scripts/further_families/run_certificates.py --only classical taylor
```

The list and inventory modes need only the standard library. All twelve
targets are required by the publishing and pull-request validation workflows.
The older certificate jobs remain required independently.

## Check the complete web transcription

```bash
python -B scripts/further_families/check_render_fidelity.py
```

This independent standard-library check reads the preserved sources without
calling the renderer. It compares all 3,524 arithmetic and 2,658 composition
mathematical expressions in order, checks all 66 shared-counter statements,
61 equation tags, 132 compiled labels and 148 references, and verifies exact
inclusion of the separately preserved Krawtchouk counterexample. It caught and
now guards a lost coefficient-extraction operator and a misnumbered remark.
Both publication workflows require it.

## Proof certificates and their exact scope

| Target | What is verified |
| --- | --- |
| `signed_hermite` | Signed-Hermite prime, modular and discriminant inputs used by the Laguerre composition argument. |
| `wronskian_probabilists` | All 161 finite diagonal-Wronskian indices, a 43-prime chain, 617 modular witnesses and 5,049 Rabin factor checks; the final finite index is 999. |
| `wronskian_physicists` | All 15 additional finite cases required after the physicists' normalization and squareclass transfer. |
| `classical` | All 27,972 positive-half Gegenbauer finite cases, all 156 low negative-half cases, 2,030 rational norm records, the corrected Hahn witnesses and the cubic trace-prime cases. |
| `taylor` | All 2,290 finite Taylor base cases, the complete exception factorizations and power obstructions, and the 396,639-integer prime-interval bridge. |

The Gegenbauer and Taylor replayers reconstruct coefficients independently
of the supplied certificates. Modular factorizations are multiplied back,
their factors are checked by Rabin's criterion, and possible rational factor
degrees are intersected. Taylor Newton polygons include the denominator
conditions. Each required finite range is checked for completeness. A
successful reducible case means that its stated factorization is verified;
it does not convert that case into an irreducibility assertion.

The arithmetic replay also checks two repaired Hahn witnesses and a retained
earlier Meixner repair. The new all-shape Meixner theorem uses its separate
uniform argument. The published large-prime estimates, resultant arguments,
ramification calculations and infinite tails are proved or cited in the
chapters; a finite replay is only the finite part of that proof.

## Exact identity diagnostics

The other seven targets are `salem_boyd`, `quasi_chebyshev`, `stern`,
`generic_powers`, `denominator_templates`, `coordinate_identities`, and
`fixed_cutoff_hahn`. They check the displayed normalizations, exceptional
factorizations, finite-series identities and limiting formulas exactly.

These are useful independent diagnostics, but they are not finite reductions
of the uniform rational-composition, Salem–Boyd, Chebyshev or Stern theorems.
Those conclusions rest on their written arguments. In particular, a range of
small examples never substitutes for a proof for every degree or power.

Three further optional programs reconstruct delicate formulas independently
of the source archive's generators and replayers:

```bash
python -B scripts/further_families/review/check_arithmetic_identities.py
python -B scripts/further_families/review/check_composition_boundaries.py
python -B scripts/further_families/review/check_sparse_identities.py
```

They print results without writing into the tree. Their ranges include 366
arithmetic identities and 2,313 norm dictionaries; 230 composition identities
and scope boundaries; and 2,112 dyadic factorizations, 79,377 Reeve discriminant
cases, 70 Paley orders, 91 Riley pairs, Carlitz exceptions and Jack identities.
The Reeve diagnostic also tests the algebraic quadratic formula in dimension
two; the geometric Reeve-pyramid theorem and catalogue correctly begin at
dimension three.

## Mathematical boundaries retained by the website

- The 23 generic rational-composition families comprise nine classical
  families, eleven allowing any fixed nonzero non-root-of-unity base, and
  three whose present proof requires transcendental `q`.
- Fixed-cutoff Hahn and q-Hahn permit the stated rational substitutions.
  Fixed-cutoff Krawtchouk and fixed-shape Meixner have the stated polynomial
  composition theorem; arbitrary rational composition is not inferred.
- Charlier's degree-two square criterion is taken over the specified
  constant field. The analogous Laguerre obstruction is that `4G+1` is a
  square. Both degree-two factorization formulas are displayed.
- Positive-half Gegenbauer has a complete power exception list.
  Negative-half Gegenbauer has a complete base factorization after the
  stated endpoint and central factors; no unrestricted low-index power
  theorem is inferred.
- Existing Galois-group conclusions keep their original hypotheses. New
  irreducibility scopes do not silently inherit a larger group statement.

The complete public proofs begin at
[composition families](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/further-composition-families.html)
and [arithmetic families](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/further-arithmetic-families.html).
