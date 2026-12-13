# Complete-family audit, 13 December 2026

This directory replays the exact certificates used in the family-separated edition of the two supplied complete-family bundles. It also retains the finite diagnostic programs, with their scope stated separately from the uniform proofs.

The public proof inputs are in [`content/named-updates/2026-12-13-complete-families/`](../../content/named-updates/2026-12-13-complete-families/). There are 22 proof chapters and 17 precisely scoped new catalogue records. The supplied round2 scope manifest itself has **22** records. [`scope-map.json`](../../content/named-updates/2026-12-13-complete-families/scope-map.json) maps all of them, plus the explicitly identified weighted structural supplement, round1 signed quintic theorem, and Meixner–Pollaczek affine corollary. Consequences repeated in several source sections are not counted as separate broad families.

## Reproduce the mathematical checks

Use Python 3.12. The audit was run with Python 3.12.16 and the exact package versions in `requirements.txt`.

```sh
python -m pip install -r scripts/complete_families_20261213/requirements.txt
python scripts/complete_families_20261213/verify.py --check-sources
python scripts/complete_families_20261213/verify.py
```

The first command below adds the original Meixner numerical diagnostics to the exact verifiers. The numerical integral values and collision approximations are explicitly diagnostic; the collision theorem is proved analytically in the note.

```sh
python scripts/complete_families_20261213/verify.py --diagnostics --report /tmp/atlas-complete-families-verification.json
python scripts/complete_families_20261213/verify.py --list
python scripts/complete_families_20261213/verify.py --only universal-certificates
```

Every verifier runs in its **own temporary copy** of the retained input tree. A generator therefore cannot overwrite the certificate that a later, independent reconstruction is meant to check. The repository inputs remain unchanged. A nonzero verifier exit is a failing check; the runner never turns an unsuccessful certificate into a successful report.

`verification-report.json` records the completed audit, package versions, command outputs and elapsed times. Timings describe this run, not a mathematical hypothesis.

## What the checks establish

| Check | Mathematical role |
| --- | --- |
| Thirteen continuous dual Hahn discriminant certificates | Reconstruct the recurrence and Sylvester coefficients over the stated finite fields; verify the exact Bezout obstruction. Together with the explicit degree bounds, these are universal statements in the shape parameter for the finite exceptional degrees. |
| Three Meixner integer-shape certificates | Independently reconstruct the coefficients obstructing perfect-power fibers at the remaining finite degree/shape pairs and verify their Bezout identities. |
| Meixner complex-shift resultants in degrees 2, 3, 4 | Compute exact bivariate polynomial identities, uniform in both the shape and shift. No floating point specialization is used. |
| Finite-sum and recurrence checks | Check the source algebra, reductions, endpoint identities and exceptional factorizations in their documented ranges. The unbounded statements are proved in the accompanying text. |
| Signed weighted-divisor checks | Check the quintic discriminant, the remaining wild-pair residue certificates, the three conductors in the example, the cubic resultant and parity identities. The all-weight and all-prime arguments are written proofs. |
| Numerical Meixner checks, optional | Check consistency of several integral and collision evaluations. They prove no uniform root-location or monodromy statement. |

The elementary Hahn replay uses exact integer convolution with a modulus and degree bound chosen so that the `int64` accumulations do not overflow. It reconstructs the relevant formal Sylvester series instead of accepting the stored obstruction coefficients on trust. The certificate notes state why coprimality of those obstruction polynomials excludes a square discriminant for every rational shape in the specified line.

## Source fidelity and reproduction

[`retained-originals.json`](../../content/named-updates/2026-12-13-complete-families/retained-originals.json) records the archive name, member name and SHA-256 of every retained original asset. The verifier checks all 70 original source/certificate assets, every proof hash listed in the supplied round2 scope manifest, and complete coverage by `scope-map.json`. The original uploads need not be downloaded again to run these checks.

The same `--check-sources` command also compares every leading-bracket field-degree expression with its corresponding display in the retained HTML, without invoking Pandoc. This guards six displays across the 22 notes. It rejects a missing left-hand side even when the remaining equation is valid TeX. During conversion, an in-memory empty math group protects a literal leading bracket from being consumed as an optional environment argument; the retained TeX bytes are unchanged.

The following commands reproduce the edited HTML, scoped catalogue manifests and source mapping. HTML reproduction uses **Pandoc 3.1.11.1**; this is an editorial conversion dependency, not a dependency of the certificate replay.

```sh
python scripts/complete_families_20261213/render_sources.py --check
python scripts/complete_families_20261213/write_manifests.py --check
python scripts/complete_families_20261213/write_scope_map.py --check
```

Omit `--check` to regenerate those authored outputs. The generators read the retained TeX, preserve the proof content, resolve cross-note references, give theorem environments visible labels, and attach one visible number to each aligned equation block. The original TeX remains byte-for-byte unchanged. Editorial additions consist of explicit scope/dependency introductions, the separate q-Charlier and q-Laguerre transformation proofs, the Meixner–Pollaczek affine corollary, and expansion of the ambiguous shorthand “Hahn” to “continuous dual Hahn” where appropriate.

After regeneration, run the repository’s ordinary build and link/math checks:

```sh
npm run build
npm run check
```

The chapter loader uses `chapters.json`; the family organization proposal is in `family-configuration-proposal.json`. Existing broader complex-parameter, generic-composition and translated-power records are preserved. In particular, the new positive-shape little q-Jacobi and q-Hahn records must not overwrite earlier broader group formulas.

## Scope boundaries retained in publication

The weighted prime-step formula includes all signs through an exact discriminant test; it does not assert a universally symmetric negative-weight degree-nine seed. The Meixner direct degree-one origin can factor. Continuous dual Hahn has an explicit split quadratic, and the sum-two line retains its denominator condition. Wilson’s nonreal-critical-value theorem retains the nonintegral shape-difference hypothesis. A generic translation stays independent. Function-field results do not imply the same Galois group after every numerical parameter specialization.

The detailed literature comparison and proof audit are in [`literature/reviews/2026-12-13-complete-families.md`](../../literature/reviews/2026-12-13-complete-families.md).
