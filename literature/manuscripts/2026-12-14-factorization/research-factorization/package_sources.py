"""Package authored sources, reviews and reproducible checks (no third-party PDFs)."""
from pathlib import Path
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "output"
paths = []
root_names = [
    "report_main.tex", "common_transfer.tex", "lt_trace_correspondence.tex",
    "provenance_and_boundaries.tex", "report_bibliography.tex",
    "build_report.py", "build_common_atlas.py", "prepare_atlas_patch.py",
    "integration_preflight.py", "validate_catalogue_statuses.py",
    "package_sources.py", "baseline.json", "baseline-all-statuses.json"]
arithmetic = [
    "scalar_whole_family.tex", "kac_littlewood_complete_probability_proof.md",
    "uniform_laws_moment_review.md", "analytic_weight_review.md",
    "lt_trace_factor_review.md", "classical_family_triage.md",
    "verify_littlewood_obstructions.py", "verify_littlewood_obstructions.json",
    "build_scalar_atlas.py", "lt_all_pairs_extension.md"]
combinatorial = [
    "jacobi_unconditional_factorization.tex",
    "jacobi_unconditional_factorization.md", "build_atlas_package.py",
    "littlewood_fixed_prime_audit.md", "deterministic_completion_barriers.md",
    "verify_deterministic_barriers.py"]
catalogue = [
    "whole-scope-audit-56.json", "whole-scope-audit-56.csv",
    "whole-scope-audit-56.md", "make_scope_audit.py",
    "baseline-assessment-data.tsv", "factorization-barriers.tsv",
    "baseline-primary-links.json", "ct-lemma8-review.md",
    "ct-quantitative-descent-review.md",
    "multiplicative-rademacher-independent-review.md",
    "wronskian-meixner-followup.md", "meixner-identity-checks.json",
    "misiurewicz-riley-final-followup.md", "lt-sturm-obstruction.json",
    "candidate-assessment.md"]
for folder, names in [
    ("", root_names), ("arithmetic", arithmetic),
    ("combinatorial", combinatorial), ("catalogue", catalogue)]:
    for name in names:
        p = ROOT / folder / name
        assert p.is_file(), p
        paths.append((p, "research-factorization/" + str(p.relative_to(ROOT))))
for folder in ["atlas", "arithmetic/atlas", "combinatorial/atlas"]:
    for p in sorted((ROOT / folder).iterdir()):
        if p.suffix in [".html", ".json"]:
            paths.append((p, "research-factorization/" + str(p.relative_to(ROOT))))

for name in [
    "Whole_family_factorization_2026-12-14.pdf",
    "Whole_family_factorization_2026-12-14.tex",
    "Whole_scope_audit_56_2026-12-14.csv",
    "Whole_scope_audit_56_2026-12-14.json",
    "Whole_scope_audit_56_2026-12-14.md",
    "Atlas_factorization_proposed_2026-12-14.patch"]:
    p = OUT / name
    assert p.is_file(), p
    paths.append((p, name))
paths.append((OUT / "README_factorization_research.md", "README.md"))
for p in [
    ROOT / "integration-preflight.json",
    ROOT / "catalogue-status-validation.json",
    OUT / "atlas_build_validation.json",
    OUT / "atlas_check.log",
    OUT / "atlas_tests.log",
]:
    assert p.is_file(), p
    paths.append((p, "validation/" + p.name))
assert len({name for _, name in paths}) == len(paths)
manifest = [
    {"path": name, "bytes": p.stat().st_size,
     "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
    for p, name in paths]
target = OUT / "Factorization_research_sources_2026-12-14.zip"
with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED,
                     compresslevel=9) as z:
    for p, name in paths:
        z.write(p, name)
    z.writestr("MANIFEST.json", json.dumps(manifest, indent=2) + "\n")
with zipfile.ZipFile(target) as z:
    assert z.testzip() is None
    assert len(z.namelist()) == len(paths) + 1
print(json.dumps({"archive": str(target), "files": len(paths)+1,
                  "bytes": target.stat().st_size,
                  "sha256": hashlib.sha256(target.read_bytes()).hexdigest()},
                 indent=2))
