# Family organization and editorial policy

The public reading order is family, exact scope, proof, and shared method.
Report chronology belongs in the source correspondence and review history.

Within each family guide, scopes selected in the explicit highlights registry
precede the other records. Their full definitions and all other records remain
available. A proof is marked as superseded only when the `superseded` metadata
names a replacement that contains its stated scope.
Distinct parameter conventions and useful arithmetic supplements stay separate.

## Browsing hierarchy

The catalogue opens with a compact grid of mathematical subjects. An opened
subject uses the full reading width. Within it, a reader chooses a group of
related families, an individual polynomial family where the group has several
members, and then an exact scope. Thus the Jacobi collection keeps Jacobi,
Legendre, Gegenbauer, Chebyshev and the other specializations under their own
headings. Each closed scope shows its title and the separate irreducibility and
Galois statuses. Its full definition, statement, attribution and proof links
remain inside the disclosure.

The directory and highlights use the same subject structure. Highlighted
families are grouped under the same related-family collections as the catalogue;
closed family rows preview their selected theorem titles. Result scope remains
a secondary filter. Clearing a search restores the reader's previous disclosure
state, and empty subjects, collections and member families disappear together.

Native `details` and `summary` elements keep the hierarchy usable without
JavaScript. Search and filters expose matching ancestors. A direct scope or
proof link opens its containing disclosures before scrolling to the target.
Keep these behaviors when changing markup: a compact initial page must not
make an exact statement or an older anchor inaccessible.

## Canonical pages

- `named-polynomials/proofs.html` is the searchable directory of family guides.
- `named-polynomials/collections/<id>.html` compares related families. Each
  guide has one home. A row links to the guide that owns its exact statement.
  A record used by several guides in an overview appears there only once.
- `named-polynomials/families/<id>.html` collects one family's definitions,
  parameter fields, results, unresolved questions, and proof routes.
- `named-polynomials/notes/<slug>.html` contains a family proof or a shared
  argument. A family application states its own normalization and hypotheses
  before invoking a shared result.
- `named-polynomials/contributions.html#new-results` is the curated result list.
- `named-polynomials/scopes.html` compares exact scopes and conclusions.
- Old composite-note URLs are correspondence pages. Their existing section
  anchors route to the argument's current location. The old uniform scope URL
  opens the current index; its original dated comparison is retained once under
  `source-records/`.

## What belongs in “New results at a glance”

The highlight registry accepts exactly four categories:

| Category | Requirement |
|---|---|
| `whole-family` | Irreducibility or factorization and the exact Galois group are settled throughout the specified family. |
| `finite-exceptions` | The theorem is uniform outside an explicitly described finite exceptional set, whose factorization or status is supplied. |
| `uniform-classification` | The whole stated coefficient region or parameter class has an exact classification, including reducible, degenerate, and unit cases. |
| `major-subfamily` | The scope is a substantial uniform subfamily with a clear mathematical reason for separate treatment. |

Selection requires a complete irreducibility or factorization classification
and an exact Galois-group answer throughout the scope displayed on the card.
An irreducibility theorem whose group classification remains partial belongs
on its family page. A broad, fully determined subfamily can be selected when
its restriction is visible in the title and scope; for example, all prime
degrees do not imply an all-degree classification. Each card states
factorization and Galois conclusions separately.
Each card retains the coefficient field, exceptional cases and separate
factorization and group statements.

Small finite examples, isolated certificates, narrow exceptional subfamilies,
partial bounds, and provisional claims stay on their family pages. Being
unbounded in one iteration parameter does not automatically make a small finite
seed list a substantial subfamily. A record's `Proved` label alone is not a
selection rule. The list does not establish historical priority.

## Overviews and proof editions

`content/family-collections.json` gives the topic, descriptive heading and
ordered members of each overview. Every polynomial family must have exactly
one collection home; shared methods and source guides are separate. The builder
rejects missing, unknown or repeated members.
Search includes the names and record titles of all members. The family page
returns to its section of the overview.

For the Galois papers, `scripts/galois-action-chapters.json` gives the current
titles and individual proof inputs. In
`literature/manuscripts/2026-12-12-galois-actions/`, `references.json` records
the digests, original labels, bibliographic keys and line boundaries.
`editorial.json` contains corrections, introductions and expanded applications.
Each correction has to match exactly once. To update an affected chapter, edit
the relevant source or correction, then run

```sh
python -B scripts/render-galois-actions.py --write
python -B scripts/render-galois-actions.py
python -B scripts/galois_actions/run_checks.py --jobs 4
```

The eight supplementary notes are maintained directly as HTML with TeX in
`content/named-updates/2026-12-12-galois-actions/`. A test checks the exact
number of rendered formulas and the catalogue destinations in all 27 notes.
The [mathematical review](../literature/reviews/2026-12-12-galois-actions.md)
lists dependencies and exceptions.

## Editorial inputs

`content/family-organization.json`, `family-organization-classical.json`,
`family-organization-q.json`, `family-organization-groups.json`,
`family-organization-classifications.json` and
`family-organization-actions.json`, together with
`family-organization-ii.json`, `family-organization-20261213.json`,
`family-organization-galois-completion.json`,
`family-organization-omitted-20261213.json`,
`family-organization-galois-continuation.json`,
`family-organization-classical-omissions-20261213.json` and
`family-organization-completions-20261213.json` and
`family-organization-algebra-norms-20261213.json`, define family ownership and shared
methods.
Records with the same family ID are merged. Each family may declare:

- `entryIds` for exact catalogue ownership, and `entryPattern` for a controlled
  identifier prefix. Exact ownership takes precedence over pattern inference.
- `primary` for original single-family proof notes or composite source notes
  whose selected family sections become primary candidates.
- `sections` for source intervals. `from` and `to` refer to existing element IDs;
  `null` denotes the beginning or end of the original proof body. A unique
  `fromMatch` or `toMatch` is available for an unlabelled paragraph boundary.
- `introHtml` and section-level `introHtml` for local definitions, base fields,
  normalizations, and links to required lemmas.
- `shared` for method-guide IDs used by the family.
- `currentProofs` for current chapters that should be presented before
  historical arguments even if the scope is too narrow for a highlight.
- `applicationNotes`, each with `slug`, `title`, and `bodyHtml`, when a common
  theorem needs separate exact family statements and deductions. The generator
  owns these new notes automatically; their slugs do not belong in `primary`.

An edition can also declare `retiredHighlights`, with `id`, `family`,
`entryId` (or `entryIds`) and optional `aliases`. These records are excluded from
the result selection while their former catalogue, contributions and family
result anchors lead to the retained family scope. The original guide ownership
is preserved. Existing aliases transferred to a current highlight take priority.
Family-level `formerHighlights` use the same fields except `family`, which is
inherited from their containing guide. The two formats are merged by family and
result ID, with their scope IDs and aliases combined. Repeated retirement records
therefore create one compatibility route per former URL.

The `formerSections` map preserves section URLs when a previously combined
chapter is divided again. Directory searches cover definitions, identifiers
and earlier family names. Historical reports stay reachable from direct links
and the review history. They are excluded from the sitemap when the current
guide replaces them.

The `shared` top-level array defines methods. A common proof is preserved once;
do not duplicate its intervals into several family notes. The `superseded`
metadata identifies older proof scopes, with specific exceptions retained for
coordinate changes that do not preserve a parameter-power assertion.

An edition config can set `currentReviewHtml` to place its concise mathematical
review before the historical review sections. Links are relative to
`named-polynomials/review.html`. New family sources are registered through
`scripts/named-polynomial-updates.mjs`; the 13 December chapter registries are
`content/named-updates/2026-12-13-complete-families/chapters.json` and
`scripts/galois_iii/chapters.json`. Do not replace a stronger existing catalogue statement
with a narrower statement from a later report. Compare the complete current
record, including its attribution, before integrating any imported inventory.

`content/family-highlights.json` is a deliberate editorial registry. Every
entry has a family, category, selection reason, exact scope, separate
irreducibility and Galois conclusions, catalogue IDs, and proof links. Do not
construct this list by mechanically selecting all records with `Proved` in a
status column. The `scope`, `irreducibility` and `galois` fields accept text
with inline `\(...\)` and display `\[...\]` mathematics. Escape the backslashes
in JSON. Use a display for a polynomial quotient with a substantial numerator.
The renderer escapes prose, typesets formulas with KaTeX and keeps a TeX
annotation alongside MathML. Tests recover the statement from the browser DOM
and compare it with the registry across all summary views.

`content/family-typography.json` records reviewed literal spellings from older
editions. The typesetter works on visible text outside existing math, code
and metadata. Write new formulas with explicit delimiters.

## Mathematical boundaries

Every new statement or application must make these distinctions explicit when
they matter:

1. A transcendental parameter versus a numerical specialization.
2. The rational coefficient field, a complex-constant function field, and an
   algebraic closure of the full parameter field.
3. The original polynomial, a forced residual, a power composition, and a
   rational substitution after clearing denominators.
4. Irreducibility, full factorization, separability, and the action on all roots.
5. The original Galois group versus a larger composed root set.
6. An all-index theorem versus a certificate through a finite index.

A split proof must not begin with undefined “as above” notation. Supply the
normalization and an exact dependency link. Keep exceptional factors, units,
and degree-one cases visible in the stated scope. For example, the two elliptic
polynomial constructions use different scalar kernels, even though the torsion
image is a common input.

## Preservation and verification

The original source HTML and manuscripts are immutable inputs. The organizer
partitions the already rendered proof bodies into nonoverlapping intervals and
checks exact reconstruction before writing pages. Each interval appears once,
with its source and offset recorded in the generated HTML.

An interval inside a section or list receives only the structural ancestor tags
needed for valid HTML. Copied ancestors have no IDs. Integrity markers enclose
the exact original interval. Presentation may rebase links, normalize heading
levels, or hide a redundant compound source heading whose ID remains present;
it may not change proof prose or formulas.

After every relevant change run:

```sh
npm run build
npm run check
node --max-old-space-size=5120 --test --test-concurrency=1 scripts/*.test.mjs
```

The build creates `.build/family-organization-audit.json`. The migration tests
check complete source partitions, unique interval locations, proof fingerprints,
ordered TeX expressions, all anchors, ancestor-wrapper integrity, legacy
destinations, and direct internal routing. Both CI workflows run the generated
catalogue and migration tests after the build. Existing mathematical
certificate and manuscript-fidelity jobs remain required.
The [verification guide](verification.md) links every reproduction suite and
the complete release workflows.

The deployment contains rendered pages and display assets. Source inputs,
manuscripts, certificates, audit JSON, and downloadable exports are not public
website assets.
