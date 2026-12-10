# Completed-family exact certificates

Exact finite proof inputs for **Khai-Hoan Nguyen-Dang**’s 10 December 2026
completed-family manuscripts: nine Gould–Hopper verifiers, two third-derivative
verifiers, and three Bateman verifiers. The fourteen programs and all their
required data are copied without modification from the revised supplied
package. Their original paths and SHA-256 values are recorded in
[input-manifest.json](input-manifest.json).

These checks certify the stated finite inputs. The uniform mathematical proofs,
analytic prime-interval results, and cited literature remain explicit inputs;
this runner does not infer infinite results from sampled degrees or repeat the
published prime-gap computation through `4 × 10^18`.

## Run from the repository root

Use **Python 3.12**, with assertions enabled. Install the pinned exact-arithmetic
packages and run the complete collection:

```bash
python -m pip install -r scripts/completed_families/requirements.txt
python -B scripts/completed_families/run_certificates.py
```

The requirements pin `python-flint==0.9.0` and `sympy==1.14.0`. The runner checks
the Python version and the package versions required by the selected targets.
It stops with a failing exit status on the first failed verifier. Python `-O`
and an active `PYTHONOPTIMIZE` setting are rejected because assertions are part
of the proofs.

Inspect the complete target list or validate all packaged bytes without running
any verifier:

```bash
python -B scripts/completed_families/run_certificates.py --list
python -B scripts/completed_families/run_certificates.py --check-inputs
```

Those two modes use the standard library only. The input check verifies stored
and uncompressed SHA-256 values, byte counts, the complete input-file inventory,
and the temporary working paths. It restores both compressed ledgers to their
exact original bytes before reporting success.

Run selected targets or a group:

```bash
python -B scripts/completed_families/run_certificates.py --only norm_one_checks bateman_successor
python -B scripts/completed_families/run_certificates.py --group bateman
python -B scripts/completed_families/run_certificates.py --group third-derivatives
python -B scripts/completed_families/run_certificates.py --group gould-hopper
```

`--only` and `--group` are alternative selectors, each accepting several names.
They may be repeated. Selection preserves the manifest order. Every replay,
including a filtered one, checks the integrity of all 23 packaged input files.
The default executes all fourteen targets; continuous integration uses this
full default, with no filtering.

## Exact targets

| Target ID | Group | Finite proof inputs |
| --- | --- | --- |
| `gh2` | `gould-hopper` | Complete quadratic cores: 324 terminal-prime pairs, 15,224 prime-product bounds, and the exceptional radical obstructions |
| `gh5` | `gould-hopper` | Folded degree five: finite core-group and fixed-specialization certificates |
| `gh6` | `gould-hopper` | Folded degree six: finite prime-interval complement, factors, and exceptional local vectors |
| `gh78` | `gould-hopper` | Folded degrees seven and eight: finite complements and specialized local vectors |
| `gh64_specialization` | `gould-hopper` | Folded degrees 9–64: exact coprime-width specialization certificates |
| `gh128` | `gould-hopper` | Folded degrees 65–128: complete modular factor and local-cluster ledger |
| `gh256` | `gould-hopper` | Folded degrees 129–256: complete modular factor and local-cluster ledger |
| `gh_large` | `gould-hopper` | Recursive terminal-prime certificate and the 36 small Jordan-prime choices |
| `negative_lower_bands` | `gould-hopper` | Negative fixed-sign lower bands: finite terminal gaps and coprime local clusters |
| `cofactor_checks` | `third-derivatives` | All 145 fixed-cofactor finite cases, the 316 resultant entries, and the exceptional local character tables |
| `norm_one_checks` | `third-derivatives` | Norm-one character identities and 41 finite cases for the complete divisors-of-p+1 theorem |
| `bateman_uniform` | `bateman` | Uniform binary theorem: quartic base, small groups, and seed discriminants |
| `bateman_successor` | `bateman` | Successor theorem: exact symbolic transport and seed certificates |
| `bateman_odd_prime_obstruction` | `bateman` | Exact Newton polygons and normalized factorial units for the odd-prime local-divisibility counterexample |

The manifest records each script’s original filename and working directory.
The third-derivative helper `third_certificates.py` and its earlier finite-range
JSON are retained in the necessary sibling/dependency layout. Their bytes are
identical to the existing continuation-family inputs, as recorded in the
provenance fields.

## Compression and isolated execution

Two ledgers are stored as deterministic gzip files:

| Ledger | Original bytes | Stored bytes |
| --- | ---: | ---: |
| `gh128_certificates.json` | 3,458,858 | 344,045 |
| `gh256_certificates.json` | 16,167,686 | 1,818,503 |

Compression uses level 9, a zero timestamp, and an empty original filename.
The manifest’s `sha256` and `bytes` fields refer to the original uncompressed
bytes; `stored_sha256` and `stored_bytes` additionally check the repository
objects. No JSON is parsed and rewritten during restoration. Thus the ledger
digests printed by the unmodified verifiers remain the supplied digests.

Every run restores the programs and data into a `TemporaryDirectory`, checks
all hashes, and executes each unmodified program in its restored working
directory. The temporary directory is removed on success or failure. Generated
`gh2_verification_results.json`, the cofactor local-resultant JSON, and any other
program output files remain temporary. No verifier writes into the checked-in
input tree. No verifier or certificate data is downloaded during replay.

## Previously checked dependencies and publication boundaries

This is the gate for the **new fourteen programs**. The existing workflow jobs
remain in place for the previously audited selected-family, continuation-family,
five-family, and legacy exact-example checks. In particular, this runner does
not repeat the unchanged large C++ Gould–Hopper core/gap searches or the
middle-derivative sieve. Their original verifier programs and ledgers were
compared byte for byte during the mathematical review, and their existing CI
gates have not been removed or weakened. The previous prime-offset, sextic,
Pell-enumeration, and even-block verifiers remain in the continuation job.

See [the continuation-family instructions](../continuation_families/README.md)
and [the selected-family instructions](../selected_families/README.md) for those
separate replays. Discovery scripts and generated verification summaries are
not required inputs of this new runner and are not copied into its input tree.

The runner does not build or publish the website. It does not copy its sources,
inputs, or generated files into `dist`; the manuscript renderer and site build
handle publication separately. Both GitHub workflows run the new job named
**Completed families · exact finite proof inputs**, with read-only repository
permissions and a 60-minute timeout. Pages deployment requires this job in
addition to every existing gate.
