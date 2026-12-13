# Further complete families and exact Galois groups

The PDF and self-contained LaTeX report are in output/. The scope
manifest lists each proved family, its hypotheses, coefficient fields,
exact group, prior overlap, and remaining larger scopes. The preserved
catalogue inventory contains all 150 selected records from the audited
689-entry snapshot. It does not assert that all 150 have been resolved.

## Rebuild

Run python assemble_round2_report.py at the bundle root, then
tectonic output/atlas_complete_families_round2_2026-12-13.tex.
The original build used tectonic -C --keep-logs with cached resources.
The small round2_assets files retain the prior preamble and complete
inventory appendix, so the earlier report is not needed to rebuild.
Run python build_round2_scope_manifest.py to refresh the scope manifest.

## Verify

Install requirements.txt and run commands from the bundle root.
Recommended independent certificate replays are:

    python round2_root/verify_hahn_certificate_elementary.py
    python round2_root/verify_meixner_integer_certificates.py

The first reconstructs all 13 Hahn certificates with Sylvester-series
coefficients using bounded integer arithmetic and NumPy, without
FLINT resultants. The second uses the Meixner three-term recurrence,
independently of the finite-sum certificate producer.

Further exact identity checks are:

    python round2_root/verify_positive_q_families.py
    python round2_arithmetic/verify_q_hahn_positive.py
    python round2_generic/verify_q_hahn_endpoint.py
    python round2_arithmetic/verify_weighted_prime_steps.py
    python round2_generic/verify_meixner_integer_shapes.py
    python classical_completion/verify_hahn_wilson.py

The retained output JSON files are beside the scripts. Full regeneration
is a separate task: the Meixner all-shifts producer computes large
rational resultants, and discriminant_square_locus.py reconstructs
large two-variable rational Hahn discriminants. Those computations may
take much longer than the independent replays. The modular producer
modular_sigma_two_square_locus.py gives a faster finite-field route.
The earlier Meixner verifier includes high-precision connection-integral
and representative collision checks in addition to exact identities.

The proof sources and exact certificates are included. Exploratory
searches, downloaded papers, scans, browser files, and transient TeX
outputs are excluded. SHA256SUMS.json hashes every bundled file.
The source proofs establish the all-index statements; finite checks
are not used to extrapolate unproved whole-family conclusions.
