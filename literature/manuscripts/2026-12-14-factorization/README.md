# Whole-family factorization research — 14 December 2026

## Mathematical status

Baseline: Polynomial Arithmetic Atlas commit
a56765ba3ac82ad14179f15a36c8af72f97e5ebf; 839 records, including 56
original Factors: Partial scopes.

The report proves complete implications for six original probability
ensembles from the explicit hypothesis ZF_(1/32): every number-field
Dedekind zeta function is nonzero when Re(s)>31/32, excluding the pole at 1.
The ensembles are monic Kac, Littlewood, both multiplicative Rademacher
models, full iid integer matrices, Anderson tridiagonal matrices, and
Dyson hopping matrices. Every original fixed law and the entire
degree/dimension sequence are retained. Exceptional individual
realizations are not classified.

An unconditional Lanneau–Thiffeault theorem also proves that every rational
irreducible factor is reciprocal of even degree and that irreducible
trace factors lift irreducibly with multiplicities preserved. It does not
classify the trace factors at all parameters.

No deterministic whole-original-scope classification is claimed for the
other fifty rows. The audit states the precise remaining question for each.
Finite certificates, strict subfamilies, generic-parameter results and
root-simplicity theorems do not count as full arithmetic classifications.

## External analytic provenance

Cureton–Thorner v2 states ZF_(1/32). A separate Tang source repairs the
residual-norm paragraph of Lemma 8.1. This research checked that repair
and the final Mellin/abelian descent, but did not reconstruct the entire
preceding theta/Poisson argument or independently replay the Lean
dependency graph. The implications here are complete; the unconditioned
original catalogue conclusions are proposed as **Claimed**, not Proved.
Every Galois status is retained.

The uniform weighted prime-ideal estimate is proved directly in the report
from the explicit strip and classical Dedekind-zeta analytic properties.
Hu–Tang is credited for stating the same estimate.

## Contents

- The 27-page PDF report and its standalone LaTeX source.
- The 56-row audit in CSV, JSON and Markdown. JSON retains every complete
  original search scope and separates independently read primary sources
  from references extracted from the catalogue.
- A private proposed Git patch against the exact baseline, with eight proof
  chapters, explicit family ownership, provenance and six Partial-to-Claimed
  recommendations. It makes no Galois change and adds no exact-group highlight.
- The research-factorization directory: source fragments, generators,
  source reviews, exact checks, and audit inputs.
- The supplementary proof arithmetic/lt_all_pairs_extension.md removes the
  coprimality condition from the Lanneau–Thiffeault structural theorem.
  This extension is in the archive; the PDF states the original coprime scope.
- The validation directory: rendering, status, build and test records.

The archive excludes downloaded third-party papers and their source files.
Primary URLs are in the bibliography and reviews. No preparation script
pushes changes or publishes the website.

## Rebuilding

Compile the standalone source with a standard TeX installation. The supplied
PDF was built with Tectonic:

    tectonic --keep-logs Whole_family_factorization_2026-12-14.tex

Reassemble the source from the fragments:

    python research-factorization/build_report.py

This writes to output/. To review or apply the proposed Atlas patch, start
with a fresh checkout at the baseline commit and use its package lock:

    git apply --check Atlas_factorization_proposed_2026-12-14.patch
    git apply Atlas_factorization_proposed_2026-12-14.patch
    npm ci
    npm run build
    npm run check
    node --max-old-space-size=5120 --test --test-concurrency=1 scripts/named-polynomials.test.mjs scripts/family-organization.test.mjs

Alternatively, put that checkout in atlas-factorization/ beside
research-factorization/, then run:

    python research-factorization/prepare_atlas_patch.py

The HTML generators additionally use Pandoc. The rendering preflight uses
Node and the checkout's KaTeX dependencies. The small exact algebra checks
use Python and SymPy.

## Verification and limits

The eight HTML fragments and eight manifests pass a strict preflight of
992 formulas, 89 local links and 21 section targets. It rejects control
characters, unmatched delimiters, unresolved references, duplicate IDs,
Pandoc math wrappers and internal h1 headings.

The Littlewood enumerator checks 65,532 sign polynomials in degrees 1–14,
verifying the stated event-count identities. The Sturm and Frobenius–Euler
scripts check explicit algebraic identities and proof obstructions.
These computations do not replace the all-degree proofs.

Independent reviews cover the uniform scalar-law argument, the
positive-moment extension, the prime-ideal estimate, the fixed-prime
Littlewood asymptotic, the multiplicative-model transfer, and the
Lanneau–Thiffeault reciprocity and trace correspondence.

## Acknowledgement

Prepared with AI-assisted literature review, proof development and
independent cross-checks. Support of the Morningside Center of Mathematics,
Chinese Academy of Sciences, is acknowledged for Khai-Hoan Nguyen-Dang's
research programme.
