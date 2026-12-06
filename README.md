# Polynomial Arithmetic Atlas

© 2026 Khai-Hoan Nguyen-Dang. All rights reserved. See [LICENSE](LICENSE).

A reference website on polynomial irreducibility and Galois groups, with results,
methods, examples, and annotated sources. The edition updated on 6 December
2026 contains 68 articles, 121 questions, 411 references, and 20 connected diagrams
across 12 subjects.
The collection is selective; cited source versions and verification limits are
recorded in the entries.

## Build and check

Requires Node.js 22 or newer and npm.

```sh
npm ci
npm run build
npm run check
```

## Named polynomial families

The public [named-polynomial section](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html) contains the complete scoped catalogue, a contribution register and the authored proof notes of Khai-Hoan Nguyen-Dang. Source records and editable proof manuscripts are in `research/named-polynomials`. The contribution register distinguishes original results, proposed results, independent proofs, corollaries and finite certificates, with explicit priority comparisons.

After changing Markdown notes, run `python scripts/prepare-named-polynomials.py` (Pandoc required). The normal website build verifies source hashes and refuses stale fragments. Public PDF, CSV, JSON and certificate exports are listed and hashed in `research/named-polynomials/catalogue/public-release.json`.

Only `dist/` is published. The build includes individual HTML pages, CSS,
JavaScript, linked SVG diagrams, the favicon, fonts, and third-party licence notices. The owner authorized publication of the named-polynomial catalogue, proof volumes and verification package on 6 December 2026. These exact files are allowlisted by the public-release manifest. The older complete-handbook exports, unrelated author-only files, and unlisted source or archive files remain excluded; the release check rejects them. Search metadata includes headings and citation
keys, not duplicate full article bodies.

## Literature updates

Daily collection and a weekly editorial review keep track of new papers, revisions,
publication changes, and correction leads. See [LITERATURE_WATCH.md](LITERATURE_WATCH.md)
for the schedules, source coverage, review procedure, and failure reports. Candidate
records stay separate from website content; substantive changes require the owner's
review and merge.

## Editing articles

Edit `content/articles/*.json`, `content/references.json`, and the navigation or
subject records. Keep article and section IDs stable. Read [EDITORIAL.md](EDITORIAL.md)
before changing a theorem, source attribution, or problem status.

The diagrams are structured records in `content/diagrams/*.json`. Each has a
canonical article placement, linked nodes, typed arrows, exact source locators,
and a statement of scope. See [DIAGRAMS.md](DIAGRAMS.md) for the format and checks.

Unrelated author exports belong in `author-only/`, which is ignored by git and excluded from the deployment. The specifically authorized named-polynomial exports are maintained under `static/named-polynomials/` and copied according to the release manifest.
The generators enforce this separation. Third-party source links remain available
in the bibliography; their presence grants no republication rights.

## Verification

Install SymPy 1.14.0 to run the exact example checks:

```sh
python3 scripts/atlas_certificates.py --check
python3 scripts/review_certificates.py
python3 scripts/open_problem_certificates.py
python3 scripts/literature_certificates.py
python3 scripts/diagram_certificates.py
python3 scripts/generate_eulerian.py --check
```

Run the rendering, interaction, and content tests with:

```sh
node --test scripts/comments.test.mjs scripts/content-validation.test.mjs scripts/diagram-validation.test.mjs scripts/diagrams.test.mjs
```

The retained Eulerian computation record is `content/data/eulerian.csv`.
Blank witness or group entries make no assertion. These checks verify particular
examples, not results for an entire family.

## Publication and access

The GitHub Actions workflow builds, validates, and publishes only `dist/` to
GitHub Pages. A public website necessarily sends its displayed HTML, styles,
and scripts to readers. Copyright notices are not technical copy protection.

Removing files in a commit does not erase earlier commits, forks, caches, or
copies already downloaded. A public repository exposes its source and history.
Keeping the author repository private while using GitHub Pages requires an
eligible GitHub plan; check the account's Pages eligibility before changing
visibility so the website remains available.

## Moderated comments

GraphComment Basic is registered with site-wide pre-moderation. Guest submission, approval, replies, and rejection have been tested. Registered-user posting and edits remain untested; see [COMMENTS.md](COMMENTS.md) for the owner guide, verification scope, and configuration. When enabled, comments load only after a reader selects “Show comments”; articles and questions have separate, stable discussion IDs.
