# Family Galois groups: finite certificates and diagnostics

This directory preserves the finite inputs used by the reviewed family proofs,
their independent replay programs, and optional bounded diagnostics. The
all-index conclusions require the accompanying mathematical arguments as well
as the mandatory finite certificates. A successful bounded experiment alone
does not prove an infinite family theorem.

## Release commands

Use Python 3.12. The code requires Python 3.10 or later; the reviewed replay used
Python 3.12 and SymPy 1.14.0.

~~~sh
python -m pip install -r scripts/family_groups/requirements.txt
python scripts/family_groups/run_checks.py --suite quick
python scripts/family_groups/run_checks.py --suite hahn
~~~

The quick and Hahn commands are separate release gates. The quick suite does
not substitute for either Hahn replay.

The Hahn suite and the standalone Stern replay use only the Python standard
library. SymPy is needed for q-Bateman and the optional symbolic diagnostics.
No Sage, PARI/GP, network connection, or polynomial-factorization oracle is
needed to replay the Stern or Hahn certificates.

For a minimal Hahn CI job, omit the dependency-install command and run:

~~~sh
python scripts/family_groups/run_checks.py --suite hahn
~~~

Both suites work from any current directory: the runner and the imported
programs resolve their inputs relative to their own source files.

## Machine-readable results

The runner prints one JSON summary on standard output and progress on standard
error. It exits with code zero only when every selected check succeeds.

Default results are written under:

* runs/quick/summary.json
* runs/hahn/summary.json
* runs/diagnostics/summary.json

These paths are relative to this directory and are ignored by Git. Individual
fresh reports and captured verifier logs are stored beside the summary. They
are suitable CI artifacts. An alternate summary location can be selected with
the --output argument.

The summary records each script, role, elapsed time, fresh report hash,
verification counts, dependency versions, and mandatory checks not run by that
suite. A summary with status "passed" certifies the selected suite only.

Before execution, the runner checks the SHA-256 hashes in provenance.json.
It then copies the source artifacts into a temporary directory under its
result directory, removes the selected scripts' old reports, and requires
new reports with the complete expected counts. Committed certificates and
reference outputs remain unchanged. Assertions are required: do not use
Python's -O mode. The runner also clears PYTHONOPTIMIZE for its subprocesses.

List a suite without running it:

~~~sh
python scripts/family_groups/run_checks.py --suite hahn --list
~~~

The default timeout is 1,800 seconds per verifier. The full Hahn transitivity
replay took about ten minutes in the independent review environment; actual
CI timing depends on the runner. Increase --timeout explicitly for a slower
machine.

## Mandatory finite proof inputs

| Check | Role in the proof | Replay |
|---|---|---|
| Stern seed certificates | Seven finite seed polynomials, 25 finite-field factorizations, 57 certified irreducible factors, and 13 nonconstant Kummer witnesses used by the all-power reduction | sparse/verify_stern_certificates.py, in quick |
| q-Bateman fixed symbolic identities | Four exact fixed discriminant/reciprocal-gcd identities used in the group argument; the same program also checks bounded valuation and lattice examples | q/computations/sparse_q_bateman_wreath_audit.py, in quick |
| Hahn transitivity | Every one of 9,198 pairs with endpoint shape 1 through 9 and degree 2 through 1,023; 7,961 exact resultant inequalities, 1,236 modular cases, and the exceptional direct quadratic | orthogonal/computations/arithmetic_hahn_transitivity_replay.py, in hahn |
| Hahn group witnesses | The same 9,198 pairs, using 9,037 admissible-prime witnesses and 161 remaining cases, including 295 complete finite-field factorizations | orthogonal/computations/arithmetic_hahn_replay.py, in hahn |

The Hahn transitivity verifier independently checks all 4,056 finite-field
factorizations and 18,465 irreducible factors used in its modular cases.
The group verifier checks another 295 factorizations and 1,854 irreducible
factors. These are full finite replays, not samples or shortened substitutes.
The analytic tails and the deductions from these inputs remain in the proofs.

The large original Hahn transitivity certificate is stored only as
orthogonal/computations/arithmetic_hahn_transitivity_certificates.json.gz.
Its original uncompressed SHA-256 and the original archive member are retained
in provenance.json. There is no second uncompressed copy in the repository.

The Stern verifier performs exact integer and finite-field arithmetic without
a CAS. The Hahn verifier uses the adjacent arithmetic_polynomial_exact.py
module, including independent multiplication/remainder self-checks.

## Optional diagnostics

The quick suite also runs modest graph, weighted-independence, and q-Hermite
checks. Their finite ranges supplement their written proofs.

The complete optional diagnostic suite is available separately:

~~~sh
python scripts/family_groups/run_checks.py --suite diagnostics
~~~

| Directory/program | Diagnostic scope |
|---|---|
| combinatorial/combinatorial_graph_small_checks.py | Two-vertex determinant and double-root Jacobian identities; three exact arithmetic specializations |
| combinatorial/verify_weighted_independence.py | 42 arithmetic-action cases and 11 exact rational specializations |
| sparse/verify_quartic_octic.py | Symbolic formulas, 1,095 quartic examples, 1,031 octic parameters, and the displayed local elliptic-cover checks |
| sparse/verify_necklace_level_three.py | Fixed quartic/resolvent identities, finite cyclotomic/power examples, and arithmetic-character checks |
| orthogonal/diagnostics/verify_gegenbauer_generic.py | Recurrence, degeneration clusters, and boundary identities |
| orthogonal/diagnostics/verify_hahn_fixed_edge.py | 216 endpoint-shape/degree checks and four exceptional formulas |
| orthogonal/diagnostics/verify_hahn_boundary.py | 23 diagonal-boundary checks and a symbolic centered coefficient |
| orthogonal/diagnostics/verify_lommel_power_groups.py | Classical and basic recurrence/limit identities |
| q/verify_q_hermite_groups.py | Finite low-index root products, Hermite prime-chain inequalities, Frobenius rows, and squareclasses |
| q/verify_rogers_stieltjes_groups.py | Coefficient identities, q-Lucas fibers, and finite permutation actions |
| q/verify_carlitz_groups.py | New bounded simultaneous-power formula checks: 96 residual and 36 raw group cases, plus finite identities |

The Carlitz program here is the new finite formula diagnostic. The existing
all-index Carlitz baseline is not copied or rerun here. The existing
million-case Pasternack baseline is also not duplicated.

The supplied render-check.json is a historical rendering report for the
prepared mathematical notes. It is not a mathematical certificate and is not
executed by these suites. Current page rendering belongs to the site build.

## Discovery generators

The following optional generators are retained for provenance and future
review. They are not invoked by any replay suite:

* sparse/build_stern_certificates.py
* orthogonal/computations/arithmetic_hahn_generate.py
* orthogonal/computations/arithmetic_hahn_transitivity_generate.py

Regeneration additionally needs python-flint; the reviewed environment used
python-flint 0.9.0 and SymPy 1.14.0. The transitivity generator writes its large
output directly as deterministic gzip with timestamp zero. Replay does not
trust the generator's factorization output: it checks the displayed factors,
their products, primality/irreducibility criteria, and the required cycle or
degree restrictions independently.

Regenerated certificates are changes to proof inputs. Review their contents,
run the corresponding full replay, and update the recorded hashes deliberately.

## Provenance and attribution

provenance.json records the source attachment names and SHA-256 hashes, every
imported source member's original hash, the prepared review version's hash,
and each installed file's hash. For the compressed Hahn certificate it also
records the original uncompressed hash. The original user-supplied archives are:

* whole_family_sources_2026-12-12(1).zip
* atlas_proofs_and_certificates(1).zip

These are supplied research materials for the Polynomial Arithmetic Atlas.
Their proof-source attribution and primary literature are preserved in the
accompanying family chapters. Importing a verifier does not claim historical
priority for a mathematical theorem.

Source generator/replay logs are retained as historical records, not used as
evidence of a fresh run. Fresh success is recorded only by a new runner summary
and its newly generated per-check reports.
