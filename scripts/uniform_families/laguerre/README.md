# Integral Laguerre certificate replay

This directory preserves the exact finite proof inputs for three results in the
supplied 11 December 2026 manuscripts:

- all degrees for integral parameters `0 ≤ a ≤ 2160`, including the exact
  reducible exceptions;
- the earlier complete proof for `0 ≤ a ≤ 1806`, with both its principal
  verifier and its independent local/prime-block audit;
- the finite negative-parameter triangle `2 ≤ n < m ≤ 1806`, which combines
  with the identity `P_(n,−m)(X) = X^m P_(n−m,m)(X)` to cover every degree.

The independent checkers are preserved unchanged. The larger ledgers use
lossless deterministic gzip compression; the manifest records both original
and stored byte counts and SHA-256 digests. All 29 inputs are restored into a
temporary directory before execution, and no generated files alter the
repository inputs. These research inputs are not website downloads.

## Run the checks

Use Python 3.10 or later. The negative triangle also needs a C++17 compiler
(`g++` by default). The Python programs use only the standard library, and
none of these checks needs network access.

```sh
python3 scripts/uniform_families/laguerre/run_certificates.py
```

The following commands select a proof or check the stored input inventory:

```sh
python3 scripts/uniform_families/laguerre/run_certificates.py --only positive2160
python3 scripts/uniform_families/laguerre/run_certificates.py --only positive1806
python3 scripts/uniform_families/laguerre/run_certificates.py --only negative1806
python3 scripts/uniform_families/laguerre/run_certificates.py --check-inputs
```

A different C++17 compiler may be selected with `--cxx clang++`. Do not use
Python's `-O` option, and unset `PYTHONOPTIMIZE`: the original Python checkers
use assertions as mathematical checks, so the runner explicitly rejects
optimized execution.

## What is checked

The positive checker independently solves all 16,383 Pell equations in the
43-smooth reduction and compares every resulting pair and witness. It then
regenerates the possible factor-degree sets and verifies each certificate with
Legendre factorial valuations, direct polygon supporting lines, or a closed
finite-field polynomial evaluation. It checks:

| Finite input | Verified count |
|---|---:|
| Consecutive 43-smooth pairs | 1,153 |
| Nonlinear factor candidates | 209,458 |
| Linear-factor candidates | 29,332 |
| Exact surviving integer roots | 92 |
| Large-degree prime-interval inequalities | 423,694 |

The separately preserved positive-1806 verifier regenerates its entire
candidate inventory under Lehmer's published complete bound for consecutive
41-smooth integers. It checks:

| Earlier finite input | Verified count |
|---|---:|
| 41-smooth integers up to the bound | 2,026,471 |
| Consecutive 41-smooth pairs | 869 |
| Factor-degree 2 through 6 candidate triples | 2,007,108 |
| Triples excluded by a verified prime witness | 1,986,005 |
| Triples excluded by a local Newton polygon | 21,103 |
| Initial possible linear-factor index pairs | 123,203 |
| Root candidates before the last congruence filters | 102,792 |
| Nonzero modular evaluations after all filters | 311 |
| Large-degree finite prime-product blocks | 295,970 |

Its principal report must match the original in every mathematical field;
only the recorded elapsed time may differ. Its independent second program
recomputes every one of the 21,103 local exclusions using Legendre valuations
and exact rational slopes, checks their complete retained candidate list, and
independently reconstructs the 295,970 prime-product blocks. That report is
required to regenerate byte for byte. The principal program is responsible
for the complete large-prime witness coverage and the linear-root exclusions;
the second program is an independent audit of the local and bridge parts.

The negative checker reads every row in the complete bounded triangle, checks
its position, recomputes its polygon degree restrictions in the ordinary
coefficient orientation, and requires the exact final lists. Its outcomes are:

| Finite input | Verified count |
|---|---:|
| Parameter pairs | 1,628,110 |
| Prime witnesses | 6,184,009 |
| Pairs closed by Newton polygons | 1,627,861 |
| Pairs closed by positivity or the cubic argument | 244 |
| Final explicit cases | 5 |

The Python five-case checker verifies four pairs of integer signs and the
irreducibility certificate over `F_23` for `(n,r)=(9,47)`. Its regenerated
output must match the supplied JSON byte for byte.

The finite computations support the written proofs; they are not a substitute
for their infinite reductions. Those reductions use Laishram–Shorey's
factor-degree and prime-divisor theorems, Lehmer's finite Pell reduction,
Newton polygons, and the explicit root bound. Power substitutions additionally
use the norm valuation argument and Erdős–Selfridge. The parameter intervals
are bounded, while the resulting polynomial degrees and permitted power
exponents are unbounded. No new Galois-group classification is inferred.

## Provenance and regeneration

The two recovered source packages passed all of their original SHA-256 entries,
and their standalone TeX files matched the uploaded manuscripts byte for byte.
`input-manifest.json` gives the precise source member for each preserved input
and identifies those manuscripts by hash.

The preserved `laguerre_certificate_2160.py` and
`check_negative_laguerre.cpp` are the original generators. The normal command
runs the independently written checkers instead. The negative generator has a
compiled bound of 2000, sufficient for the stated bound 1806; it is not a
certificate for a larger negative band.

The positive range through 2160 extends the earlier range through 1806.
Both proofs remain reproducible here because both manuscripts are published
in the Atlas. Their finite candidate reductions differ, so their counts should
not be added or interchanged. The negative triangle remains the separate
`m ≤ 1806` result.
