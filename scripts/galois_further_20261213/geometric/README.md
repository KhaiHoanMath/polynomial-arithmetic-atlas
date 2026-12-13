# Meixner arithmetic supplement and Pollaczek corollary

Research continuation of 13 December 2026. The proof files determine
complete groups in explicitly stated scopes, with exact arithmetic
constants and irreducibility boundaries. A concurrent stronger upstream
Meixner theorem already contains the geometric ranges. It is preserved
as the main classification; this package retains a parallel proof and
explicit arithmetic evaluation. See `source_comparison.md`.

## Files

* `meixner_odd_power_completion.md`: full proof, rational-shape
  corollary, exact constant-field table, and complete linear boundary.
* `meixner_pollaczek_distinguished_powers.md`: separate Pollaczek
  theorem and exact transformation to Meixner.
* `meixner_square_fiber_certificates.json`: eight exact symbolic
  certificates, including all polynomial coefficient arrays and
  finite-field Bézout vectors.
* `verify_meixner_completion.py`: standalone reconstruction and
  verification using Python and SymPy. Its finite certificate checks
  are part of the square-fiber proof. Its bounded identity and prime
  checks are clearly labeled diagnostics for the uniform arguments.
* `build_meixner_assets.py`: Pandoc rendering and JSON catalogue
  construction, with anchor checks and MathJax delimiter preservation.
* `source_comparison.md`: previous scopes, concurrent overlap, and
  retained limitations.

## Reproduce

Run `python verify_meixner_completion.py` from any working directory.
The companion JSON is resolved relative to the script. Runtime is
approximately one to two minutes on the research machine. The script
rebuilds every finite-series obstruction and both exact resultants,
then checks the degree-preserving Bézout identities modulo 101.

Run `python build_meixner_assets.py` to regenerate the two HTML
fragments, the supplement-only Meixner JSON, and the credited Pollaczek
catalogue record in this folder.
It requires Pandoc. The public proof notes use only relative links to
the companion Meixner/Pollaczek note and established Atlas notes, plus
the explicitly cited primary sources.

## Independent review and verification

The main Wronskian argument, central-extension descent, saturated
Kummer lattice, direct parameter-power transfer, and arithmetic
constant normalization received independent reviews from the parent
researcher and the combinatorial researcher. No mathematical gap was
reported. A literal TeX typo was corrected, and the transposition-lift
normalization and the quadratic boundary were expanded in response
to review. All eight square-fiber certificates were reconstructed
exactly. The rational-shape count and finite-field identities in its
lemma were also replayed exactly.

The broad arbitrary-complex-shape catalogue entries remain partial.
The Pollaczek scope is explicit; the Meixner supplement adds no duplicate
record and must not downgrade the upstream 2,198-shape theorem.
