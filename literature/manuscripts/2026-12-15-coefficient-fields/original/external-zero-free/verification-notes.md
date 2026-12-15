# Independent local verification attempt: Dedekind zeta zero-free region

## Final execution checkpoint — 17:45:09 UTC

The full local build was interrupted cleanly with exit code 130 at the
parent's requested checkpoint. It had completed **370 source modules**:
**57 project modules and 313 vendored class-field modules**, each with its
compiled olean and successful trace. No compiler error was observed. All
completed compiler artifacts and all pinned dependencies were retained.

The full theorem target did **not** finish building. The sandboxed
comparator and the independent explicit-type/axiom wrapper were **not
run**. No local proof-verification success and no promotion of the five
conditional probability rows is claimed. The absence of a compiler error
in this partial build is not a proof of the final theorem.

`local-verification-manifest.json` records the exact status/log files and
their SHA256 hashes; `completed-module-manifest.json` records the retained
compiled modules. The resumption command below restarts the incremental
build and then runs every pending verification gate.

## Scope and status

This work checks the public AxiomMath/DedekindZetaZeroFree source at commit
`15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4`, which was also the remote HEAD
on 2026-12-14 at about 17:09 UTC. The current status is in
`verification-status.json`; build and replay success must not be inferred
from this source review or from upstream CI.

The isolated source checkout is `research/external/DedekindZetaZeroFree`.
All generated dependencies and compiled objects are in a dedicated build
cache on the otherwise available writable volume, linked through `.lake`.
No atlas source and no unrelated cache was removed or changed.

## Exact statement and semantic audit

The Challenge and Solution both state, for `(K : Type) [Field K]
[NumberField K]`, existence of `f : Complex -> Complex` such that:

1. `f` is complex differentiable on the complement of `{1}`;
2. for every `s` with `1 < s.re`, `f s = NumberField.dedekindZeta K s`;
3. for every `s` with `(31 : Real)/32 < s.re` and `s != 1`, `f s != 0`.

The Solution imports the proved `HeckeCorollary` development, not the
Challenge's intentional `sorry` declarations. Its `main` is supplied by
`DedekindZetaZeroFree.dedekindZeta_ne_zero K`. The library theorem imports
its quantitative theorem, which obtains the twelfth-cyclotomic extension
and descends the zero-free continuation through an abelian extension.

At the exact pinned Mathlib revision
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, the referenced definition is

    NumberField.dedekindZeta K s =
      LSeries (fun n => Nat.card {I : Ideal (RingOfIntegers K) // absNorm I = n}) s.

`LSeries f s` is the infinite sum of the terms `f n / n^s`, with the
zero-th term set to zero. Thus this is the actual ideal-counting Dedekind
zeta series, not an abstract function merely given that name. Agreement
on Re(s)>1 and holomorphy on the connected punctured plane identify `f`
with the classical analytic continuation by the identity theorem. Its
arbitrary assigned value at 1 is excluded from the zero-free assertion.
The proposition has no additional number-field or analytic hypothesis.

The separate Hecke theorem is also included in upstream comparator.json;
it is not needed for the five random-polynomial deductions under review.

## Source and executable provenance

The required compiler is Lean 4.36.0. No matching compiler was initially
on PATH. The official Linux release was downloaded from
https://github.com/leanprover/lean4/releases/tag/v4.36.0
and its 607649028-byte archive was independently hashed. SHA256 agrees
with the official release asset digest:

    2b7ab1ed8b92d2e6abfaf41344823b510064dbc9c0260cac73eb496ab2dea6eb

The executable reports Lean 4.36.0, commit
`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.
Every Git package was fetched at its exact manifest revision and checked
with `git rev-parse HEAD`. The vendored class-field source remains exactly
as committed. The main project contains 3867 Lean modules (757466 lines),
and the vendored class-field library 1658 modules (532254 lines).

The official Mathlib cache was fetched using this pinned checkout's
`lake exe cache get`: all 9117 selected files downloaded and decompressed.
The proposed local rebuild deliberately uses `lake --no-cache build` so
that project and non-Mathlib library proofs are compiled locally. Cached
Mathlib artifacts are standard imported dependencies; the subsequent
sandboxed comparator is intended to export the transitive proof terms,
check theorem types against the Challenge, police the axiom allowlist,
and replay them in Lean's kernel. Successful imports alone are not that
kernel replay.

## Pending execution gates

1. Full default `lake --no-cache build` of library, Challenge and Solution.
2. `lake comparator --config comparator.json`, with the default bwrap
   sandbox and only `propext`, `Quot.sound`, `Classical.choice` permitted.
3. Independent `Audit.lean` wrapper with the explicit Real constant 31/32,
   theorem type replay and `#print axioms` for the wrapper and both targets.

The local bwrap namespace smoke check passed. The packaged comparator
provides a real kernel replay, unlike an ordinary source grep. Do not
change an atlas probability theorem to unconditional until the actual
results of these gates are recorded.

## Relation to the written-proof repair

The existing atlas provenance distinguishes official Cureton--Thorner v2
from Tang's separate local revised TeX. The latter repairs the residual
norm argument in Lemma 8.1 by an invariant-form comparison. A successful
formal replay at the pinned upstream commit would establish the exact
zero-free mathematical statement independently of whether that separate
TeX repair was incorporated upstream; it would not establish a line-by-line
identification of the informal and formal arguments.

## Primary locations

- https://github.com/AxiomMath/DedekindZetaZeroFree/tree/15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4
- `Challenge/DedekindZetaChallenge.lean`
- `Solution/DedekindZetaSolution.lean`
- `DedekindZetaZeroFree/Main.lean`
- `formalization.yaml`
- Pinned Mathlib `Mathlib/NumberTheory/NumberField/DedekindZeta.lean`
- Pinned Mathlib `Mathlib/NumberTheory/LSeries/Basic.lean`

This is a verification log, not a new analytic proof or a claim of
independent historical priority for the external theorem.


## Resuming this exact checkpoint

After the stopped build session, run:

    python /workspace/scratch/6234145f322c/research/external/verify_external.py

The script checks the source commit, tracked source cleanliness, exact
compiler version/commit, and every Git dependency revision. It then runs
the full incremental default build, sandboxed comparator, and independent
Audit.lean wrapper sequentially. Every stage gets its own timestamped log
and JSON exit status. No optional verification gate is skipped. The script
was syntax/CLI checked only during this attempt; its three verification
stages have not yet been completed.

A storage detail matters for continuation: Lean's generated `.setup.json`
files duplicate an import map of several megabytes per module. The resume
script can remove a consumed setup file after the same module has both
a compiled olean and a newer successful trace. It does this if free cache
space falls below 3GB, and after a successful full build. This is permitted
by the pinned `Lake.Build.Module.buildLean` implementation: the setup is
created only inside a rebuild action, is consumed by the compiler, and is
not an output artifact or a dependency of an up-to-date build. No olean,
private proof data, IR, generated C, source, hash or trace is removed.
The pruning counts are recorded. This housekeeping has not been run over
the stopped build attempt; it exists to make a long resumption feasible
without removing unrelated files or changing proof sources.
