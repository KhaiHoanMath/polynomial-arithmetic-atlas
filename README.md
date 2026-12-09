# Polynomial Arithmetic Atlas

© 2026 Khai-Hoan Nguyen-Dang. All rights reserved. See [LICENSE](LICENSE).

A reference website on polynomial irreducibility and Galois groups, with results,
methods, examples, and annotated sources. The edition updated on 9 December
2026 contains 82 articles, 121 questions, 500 references, and 20 connected diagrams
across 12 subjects.
The collection is selective; cited source versions and verification limits are
recorded in the entries.

## Method contributions · 9 December 2026

The [methods page](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/methods.html#new-methods)
explains fifteen specific proof constructions in the public work of Khai-Hoan
Nguyen-Dang and his coauthors,
with exact hypotheses, derivations and predecessor comparisons. The review adds
articles on the Jacobi two-endpoint resultant comparison, the Laguerre Padé
factor inequality, Pasternack’s signed folded moments, Bateman’s divided-power
Wronskian, and the constrained multiple-Hermite cubic deformation. The four earlier
entries receive sharper statements and attribution. Three further articles explain
mixed-content Schur splitting with Dang Tuan Hiep, and Chern-flow bundle assembly
and finite-matroid Chern certificates with Zhenpeng Wang. The continued audit adds the
Apéry transfer from bounded certificates to every admissible dyadic width,
equal-level spectral witnesses with Trí Minh Lê, and uniform quadratic
character compensation in marked semiabelian families. The satellite-identity
comparison keeps the cubic-trinomial formulas at result level.

The [public review](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/review.html#review-of-method-contributions)
covers every one of the 39 highlighted families. The detailed
[editorial record](literature/reviews/2026-12-09-methods.md) gives the decisive
literature comparisons, the additional public-paper inventory, and the completed
verification scope. A new theorem is not automatically classified as a new method;
classical inputs and the specific added construction are distinguished explicitly.

## Build and check

Requires Node.js 22 or newer and npm.

```sh
npm ci
npm run build
npm run check
```

## Polynomial Families

The public [named-polynomial section](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html) contains the complete scoped catalogue, a contribution register and the authored proof notes of Khai-Hoan Nguyen-Dang. The contribution register distinguishes theorems, proposed results, independent proofs, corollaries and finite certificates, with source attribution.

The current edition has 479 scoped family records and 85 proof chapters. The
8 December continuation adds four chapters with complete statements, proofs,
source locators, and exact verification scripts:

- [Borisov abc-polynomials](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/borisov-small-offset-groups.html):
  complete irreducibility for 25 offsets between 2 and 31, and complete groups
  for offsets 3, 4, 6, 10, 14, 22 and 26. The third offset includes its exact
  projective sextic exception; the other six always give the symmetric group.
  A general twice-prime group theorem and further prime-coordinate ranges
  are also proved.
- [Wronskian Hermite families](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/wronskian-hermite-hook-groups.html):
  complete groups for every residual at partitions (n,1), (n,2), and their
  conjugates. Both Hermite normalizations are treated, with the exact split
  quadratic and the two S4 sextic exceptions stated separately.
- [Apéry and Bateman families](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/apery-bateman-prime-ranges.html):
  every fixed-cofactor Bateman tower mp^e is eventually irreducible, with an
  explicit threshold. The towers 5·3^e and 7·3^e and both successor towers
  are irreducible for every exponent. A general odd-offset theorem covers
  further eventual towers under an explicit residue-seed condition. Three families below a prime have full symmetric Bateman groups;
  two further prime-offset Apéry families and five additional Apéry towers
  are proved irreducible.
- [Perron common-divisor ranges](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/perron-two-common-primes.html):
  complete symmetric groups when gcd(n,c) is 2, 3, 5, 6, 7, 11 or 13,
  apart from the cyclic cubic; every sextic is now classified. Further ranges
  include every composite degree with common divisor 17, and specified
  higher-valuation or two-prime cases. The proofs use local ramification,
  transposition blocks and unconditional discriminant bounds.

The general family entries remain partial wherever the new results cover only
specified parameters. Earlier chapters retain the complete generic Pasternack
classification, the previous Perron common-prime results, and the Bateman
prime-power, cofactor and two-power-sum theorems. The Apéry tower and successor
proofs remain available, as does the separate
[degree-250 symmetric-group certificate](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/apery-successor-families.html#apery-degree-250-group).
Irreducibility along a tower does not by itself determine its Galois groups.

The other 8 December chapters remain integrated:

- [Apéry dyadic irreducibility](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/apery-dyadic-irreducibility.html),
  [the missing quinary tower](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/apery-quinary-completion.html),
  [larger exact symmetric groups](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/apery-larger-symmetric-groups.html),
  and the predecessor and binary-gap theorems retain their complete statements.
- The [Bateman offset chapter](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/bateman-binary-obstruction-towers.html)
  supplies additional complete offset towers and uniform binary factor-degree obstructions.
- The [common-seventeen Perron chapter](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/perron-common-seventeen.html)
  proves the composite-degree valuation-one range; the newer common-prime theorem
  also covers higher coefficient valuations.
- The [Gould–Hopper band](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/gould-hopper-sixty-four-bands.html)
  and [Schur prime-degree results](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/schur-prime-residue-classes.html)
  retain their exact certificates and attributed density theorem.

Earlier chapters retain the complete generic Hall–Littlewood, Jack and
Macdonald classification in rank at least three, the alternating-or-symmetric
criterion for prime-degree all-odd quadrinomials and their power compositions,
and the Gould–Hopper theorem covering all but a power-saving number of orders
at each sufficiently large degree. Exact hypotheses, literature comparisons,
and remaining gaps are stated in the notes. The catalogue opens with a linked
list of polynomial families with results proved in the atlas; it makes no claim
that every question for those families is settled.

The existing named-section pages are stored under `publication/named-polynomials/` as numbered HTML fragments. Concatenating a page directory's fragments in numerical order reconstructs its rendered page. Reviewed continuations are maintained under `content/named-updates/`; `scripts/named-polynomial-updates.mjs` renders their mathematical notation and applies their explicitly scoped catalogue updates. These files are GitHub build inputs, as authorized by the owner. They are not copied into the website. Catalogue fragments end between complete entries; proof fragments end between complete HTML blocks.

Only `dist/` is published. The build includes individual HTML pages, CSS,
JavaScript, embedded diagrams, the favicon, fonts, and third-party licence notices.
Author PDFs, editable manuscripts, data exports, verification archives, and
standalone diagram files are excluded from the website. The release check permits
only rendered pages and the display assets needed by the site. Search metadata
includes headings and citation keys, not duplicate full article bodies.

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

Owner exports belong in `author-only/`, which is ignored by git and excluded
from the deployment. The named-polynomial section publishes finished HTML only.
The build and release checks enforce this policy.
Third-party source links remain available in the bibliography; their presence
grants no republication rights.

## Verification

Install SymPy 1.14.0 and python-flint 0.9.0 to run all exact checks. The new
Apéry irreducibility and Perron verifiers use only the Python standard library;
python-flint supplies exact arithmetic for the larger Apéry groups and the
Gould–Hopper certificates. Select SymPy's Python coefficient backend for the
older SymPy checks; direct FLINT arithmetic is unaffected:

```sh
export SYMPY_GROUND_TYPES=python
python3 scripts/atlas_certificates.py --check
python3 scripts/review_certificates.py
python3 scripts/open_problem_certificates.py
python3 scripts/literature_certificates.py
python3 scripts/diagram_certificates.py
python3 scripts/generate_eulerian.py --check
python3 scripts/research_sparse_certificates.py
python3 scripts/research_pade_certificates.py
python3 scripts/verify_small_symmetric_families.py
python3 scripts/research_pade_near_diagonals.py
python3 scripts/research_gould_hopper_band.py
python3 scripts/research_gould_hopper_quintic.py
python3 scripts/research_stern_octal_certificates.py
python3 scripts/research_stern_hexadecimal_certificates.py
python3 scripts/research_binary_stern_certificates.py
python3 scripts/research_balanced_symmetric_degenerations.py
python3 scripts/research_heron_certificates.py
python3 scripts/research_quadrinomial_inertia_certificates.py
python3 scripts/research_hall_odd_degenerations.py
python3 scripts/research_jack_coprime_shapes.py
python3 scripts/research_bateman_third.py
python3 scripts/research_bateman_successors.py
python3 scripts/research_geometric_third.py
python3 scripts/research_jack_third.py
python3 scripts/research_sparse_third.py
python3 scripts/research_hypergeometric_third.py
python3 scripts/research_bateman_fourth.py
python3 scripts/research_sparse_fourth.py
python3 scripts/research_sparse_apery_fourth.py
python3 scripts/research_gould_hopper_fourth.py
python3 scripts/research_geometric_fourth.py
python3 scripts/research_pasternack_fifth.py
python3 scripts/research_sparse_fifth.py
python3 scripts/research_perron_even_fifth.py
python3 scripts/research_bateman_fifth.py
python3 scripts/research_apery_fifth.py
python3 scripts/research_apery_dyadic_sixth.py
python3 scripts/research_apery_quinary_sixth.py
python3 scripts/research_apery_groups_sixth.py
python3 scripts/research_perron_seventeen_sixth.py
python3 scripts/research_gould_hopper_sixth.py
python3 scripts/research_schur_prime_classes_sixth.py
python3 scripts/research_schur_density_one_sixth.py
python3 scripts/research_bateman_cubic_offsets_sixth.py
python3 scripts/research_apery_predecessors_sixth.py
python3 scripts/research_apery_binary_gaps_sixth.py
python3 scripts/research_borisov_sixth.py
python3 scripts/research_borisov_cubic_sixth.py
python3 scripts/research_borisov_offsets_sixth.py
python3 scripts/research_families_sixth.py
python3 scripts/research_wronskian_two_sixth.py
python3 scripts/research_apery_bateman_sixth.py
python3 scripts/research_sparse_sixth.py
```

The exhaustive degree-257 quadrinomial discriminant certificate is reproduced by
`python3 scripts/research_sparse_third.py --full-discriminants`. It checks all
8,128 integer discriminants and records their ordered SHA-256 digest. The
publication workflow runs this longer check as well as the default certificates.

Run the rendering, interaction, and content tests with:

```sh
node --test scripts/comments.test.mjs scripts/content-validation.test.mjs scripts/diagram-validation.test.mjs scripts/diagrams.test.mjs scripts/named-polynomials.test.mjs
```

The retained Eulerian computation record is `content/data/eulerian.csv`.
Blank witness or group entries make no assertion. The finite checks verify exact
examples, identities and exceptional cases. Claims for unbounded families rely
on the proofs in the corresponding chapters, with those finite inputs explicitly
identified.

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
