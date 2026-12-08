# Polynomial Arithmetic Atlas

© 2026 Khai-Hoan Nguyen-Dang. All rights reserved. See [LICENSE](LICENSE).

A reference website on polynomial irreducibility and Galois groups, with results,
methods, examples, and annotated sources. The edition updated on 8 December
2026 contains 68 articles, 121 questions, 414 references, and 20 connected diagrams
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

## Polynomial Families

The public [named-polynomial section](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html) contains the complete scoped catalogue, a contribution register and the authored proof notes of Khai-Hoan Nguyen-Dang. The contribution register distinguishes theorems, proposed results, independent proofs, corollaries and finite certificates, with source attribution.

The current edition has 479 scoped family records and 77 proof chapters. The
latest continuation completes irreducibility and both Galois groups of the
generic Pasternack noncentral residual in every degree n≥2. It proves full symmetric Perron groups when the greatest
common divisor of degree and coefficient is a prime at most thirteen dividing
the coefficient exactly once, apart from the known cyclic cubic. The continuation on 8 December also completes every composite degree with
common prime seventeen and coefficient valuation one. The common-prime-nineteen
range still requires its square to divide the degree.
Within the Perron family X^n+cX+ε, with |c|≥3 and ε=±1, every coefficient
is also covered at each regular prime degree p≥5 with p≠1 modulo eight. New Bateman results include full symmetric groups
at sums of two powers of an odd prime whose exponents have opposite parity,
together with small-offset families and exact local discriminant formulas.
A uniform binary obstruction now shows that every factor of Z_n over Q₂ has
degree divisible by k whenever k divides n, for k=4 and k=8. It proves complete symmetric
groups in further offset towers, including every Z_(11^(2r)+3) and
Z_(19^(2r)+3) for r≥1, and every Z_(89^e+3), Z_(53^e+7), Z_(89^e+7) and
Z_(29^e+11) for e≥1. The general theorem uses two residue factors whose degrees
are one and two modulo four.
The broader small-offset criterion proves every Z_(p^(2r)+3), p≥7, and every
Z_(p^(2r)+7), p≥17, irreducible for r≥1. It also gives full symmetric groups
throughout the towers Z_(19^(2r+1)+5), Z_(17^(2r+1)+7), and Z_(29^(2r)+7),
with r≥0 in the first two and r≥1 in the last. All primes in these statements
are odd, and the proof retains the exact local discriminant conditions.
The Apéry proofs close the missing ternary irreducibility tower and determine
full symmetric groups in further prime-power successor families, including
every degree 5^e+1 for ζ(2) and 7^e+1 for ζ(3), for e≥2.
A further unramified-seed criterion proves entire prime-power multiple towers,
including every ζ(3) polynomial of degree 2·5^r. Two exact Frobenius certificates
also prove the [full symmetric group in degree 250](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/apery-successor-families.html#apery-degree-250-group) for the ζ(3) family.
A uniform second-valuation argument now proves every ζ(3) Apéry polynomial
of degree 2^e irreducible even over Q₂. This is an irreducibility theorem;
it does not claim the full Galois groups of that dyadic tower.
A second local proof now completes every degree 6·5^r, removing the exceptional
prime five from the successor towers: A_((p+1)p^r) is irreducible for every odd
prime p and every r≥0. Its binary width-sixteen lemma has a uniform continuity
proof and sixteen exact residue-class certificates.
Nine further exact certificates determine the full symmetric groups in degrees
64, 128, 150, 256, 512, 750, 1024, 1250 and 3750. They use explicit prime-degree
Frobenius factors and nonsquare modular discriminants after the uniform
irreducibility theorems.
A further binary proof shows that every local factor of A_n has degree divisible
by four when 4 divides n. This completes A_((p−1)p^r) for every odd prime
p≢1 modulo eight, including every A_(4·5^r). The added predecessor range is
an irreducibility theorem; its full groups are not asserted uniformly.
A uniform weighted congruence also transfers the dyadic local certificate to
degrees n≡Q modulo 16Q, where Q is a power of two at least four, and to
n≡8 modulo 64. This adds predecessor towers for primes p≡9 modulo 64 and
p≡Q+1 modulo 16Q with Q≥16. Together with the smaller cases, it proves the
predecessor tower for every Fermat prime, including any further such prime.
The complete Gould–Hopper band now extends from folded degree eight to
sixty-four, for every order d≥2, with the quadratic-conductor exception retained
in folded degree two. Its proof gives the arithmetic and geometric groups,
the full constant field, and explicit rational specializations.
For the two Schur unit perturbations of falling factorials, exact discriminant
tests at two, three and five prove full symmetric groups in 426 of the 480
reduced prime residue classes modulo 1800. The proof states its dependency on
the classification of finite simple groups and gives the complete semilinear
parity argument. It credits the earlier MathOverflow proposal and does not
claim historical priority.
A separately attributed unpublished note of 3 December 2026 proves the same
group for a set of prime degrees of relative density one, with a quantitative
exceptional-prime bound. Its local formulas and sieve argument were independently
checked; the website states the source and its unpublished status explicitly.

The seed criterion establishes irreducibility throughout its stated towers;
the individual full-group certificates make no assertion about full symmetric
groups at every degree in those towers.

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
