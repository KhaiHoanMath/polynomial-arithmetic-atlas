# Editorial conventions

© 2026 Khai-Hoan Nguyen-Dang. All rights reserved.

The atlas is a curated mathematical handbook, not an exhaustive census of the literature or a certification of every cited proof. The [6 December literature review](literature/reviews/2026-12-06.md) and its [follow-up on correction coverage and question statuses](literature/reviews/2026-12-06-followup.md) record the evidence for this edition.

## Subject scope

The website concerns polynomial irreducibility and Galois groups. Include
factorization, arithmetic or geometric root actions, and supporting tools whose
actual use in such a proof is explained. Root locations, coefficients, Newton
polytopes, geometry and representation theory belong here when they establish a
polynomial arithmetic conclusion or serve an explicit step toward one.

A method highlight requires two separate assessments: an additional proof
construction and direct relevance to this subject. Authorship by a contributor,
polynomial notation, coefficient extraction or irreducibility in an operator
ring does not by itself establish that relevance. Do not add standalone support,
positivity, spectral-analysis or arithmetic-geometry articles without the stated
connection. Preserve useful background and applications of polynomial Galois
results where that connection is explicit.

## Statements and hypotheses

Record the ground field, polynomial normalization, parameters, quantifiers, assumptions, and exact conclusion. Distinguish irreducibility, containment of the alternating group, and equality with the symmetric group. For reciprocal polynomials, identify the natural wreath-product action first.

For asymptotic results, specify what tends to infinity and what remains fixed. Fixed-degree height counting, growing-degree random coefficients, finite-field limits, and random characteristic polynomials are different models. A conditional result retains its hypothesis wherever it is summarized.

## Family directory and selected results

Organize the catalogue by mathematical subject, related-family group, individual
family, and exact parameter scope. A complete collection of scoped records
belongs behind the compact subject overview. Preserve search, native disclosure
controls, and direct links to individual statements and proof sections.

“New results at a glance” selects complete irreducibility or factorization and
exact Galois-group classifications in substantial stated scopes. A complete
irreducibility theorem with a partial group classification remains on its family
page. An important fully determined subfamily may be selected, provided that
the restriction is explicit in its title and statement. Small fixed-degree
cases, finite seed lists, bounded diagnostic checks, provisional claims and
partial group bounds are not first-glance highlights.

Every standalone proof note defines its own polynomial, coefficient field,
parameter range, and notation. Split distinct families into separate notes;
keep reusable arguments together as shared methods with explicit dependency
links. The dated family curation and mathematical scope reviews record the
selection decisions and corrections for each edition.

## Attribution and source checks

1. Prefer the original paper or an authoritative exposition. Give a theorem, proposition, section, or page locator only after checking it.
2. A publisher page verifies bibliographic metadata; an abstract verifies only what its authors report there. Neither by itself verifies the proof or every hypothesis of a theorem.
3. Read the theorem and nearby definitions before writing a precise statement. Check errata and version history. Keep a version-specific link for unstable preprints and a stable DOI or journal link for published work.
4. Distinguish an explicit proof supplied by the atlas from a proof sketch, a published theorem, and a reported preprint claim. Do not imply that a proof was independently checked when it was not.
5. Test boundary cases: forced factors, zero discriminants, low-degree exceptions, symmetry, and changing parameter regimes.
6. Preserve indirect attribution. If an original historical text was not inspected, say which later source supplies its statement or metadata.

Each reference has a stable key, annotation, publication status, exact links, and a checked date. Section source lists state what their citations support. A reference may be further reading without a current explanatory article.

## Questions and conjectures

Use exactly four question statuses: **Settled** (proved in published work), **Claimed** (a proof given or claimed in a preprint or unpublished work), **Open** (an unresolved question or conjecture, whether its source is published or a preprint), and **Research direction** (a suggested topic for further study). Keep publication details and conjecture attribution in the citations and body. The source validator enforces these four labels.

An open problem is scoped to a dated source. A source reporting it open does not establish that no later paper resolves it. Attribute named conjectures, distinguish editorial research directions, and label proposed preprint resolutions without promoting them to settled results.

## Corrections

Record the article ID, section ID, old statement, corrected statement, reason, and exact source or counterexample. Update summaries, method tables, questions, bibliography annotations, author-only exports, and related pages together. Preserve public article IDs; version control retains earlier text.

The original 188-source PDF is a fixed historical reading guide retained only in author archives. Current pages supersede it where corrections or additions occur. In particular, the random-models article and BlacharBreuillardKozma2026 record identify the discriminant-zero scope obstruction in version 1; they do not claim to repair or independently certify the full preprint proof.

## Examples and software

An exact calculation concerns the stated example. Keep coefficient conventions, primes, factorizations, valuations, and group-theoretic inferences explicit. Separate a search finding no witness from a proof that none exists. Numerical approximation alone is not a Galois-group certificate.

The laboratory uses exact precomputed data, not a live remote algebra system. The verification script checks products, irreducible factors, factor-degree exclusions, and Newton polygons.

## Release checklist

- Run `npm run build` and `npm run check`.
- Run exact certificate scripts when examples change.
- Validate BibTeX with a standard parser when reference fields change.
- Inspect home, a long article, bibliography, questions, and laboratory at desktop and narrow widths.
- Check representative search, filter, sort, and citation paths. Verify that removed download paths remain unavailable.
- Check that author-only exports are absent from the deployed artifact.
- Preserve the existing public audience and URL when deploying an update.

Substantive updates are editorial. The literature collector prepares candidates separately; it does not change mathematical statements or question statuses automatically.

## Review of 12 November 2026

This pass added critical-point monodromy, residual-polynomial methods, restricted coefficient models, repeated-root results, power specialization, arboreal examples, and recent algorithmic developments. It checked selected theorem statements against primary sources, compared independent readings, and tested boundary examples. It is not a complete proof audit of every reference.

The Laguerre entry records the explicit degree-one obstruction to an unrestricted power-substitution assertion in the linked source. The Wronskian entry excludes a constant remainder from irreducibility. Both observations are documented beside the relevant theorem and reference. Historical citation-verification links retain their role throughout the site. Reading paths are validated as a data graph, including IDs not rendered as links.

## Final review for GitHub Pages

The standalone summaries now retain three assumptions already present in their full statements: degree at least two for the Selmer trinomial family, characteristic zero for the Morse criterion, and a monic integral polynomial with an odd prime in the discriminant-valuation-one criterion. This pass introduces no new theorem or change to a conjecture's status. The website is regenerated from the current source records. Author-only exports are optional and are never published by the website build.

## Writing

Use direct mathematical prose and short, descriptive headings. Prefer “Example”, “Proof”, and “Remark” where appropriate; distinguish a proof from a proof sketch. Define notation before using it and explain each logical step. Remove repetition, slogans, and commentary that does not help the reader understand the mathematics. Preserve hypotheses, exceptions, attribution, and publication status when shortening text.

The exposition review of 12 November revised all 37 articles, the reading and method guides, and reference annotations. Formula strings, citation records, public identifiers, and source metadata were compared with the preceding edition.

## Literature expansion of 12 November 2026

Added 49 references, three articles, and 13 questions after searching Hexagon, arXiv, Zenodo, journal sites, and author pages. The Taylor article records Nguyen-Dang’s version 3, with separate attribution to Wei, Seki, and Sun. The update also covers sparse algorithms, Ehrhart polynomials, primitive normal bases, dynatomic geometry, local specialization, trace forms, Jacobians, and discriminant counting.

Corrected the higher-level Maeda multiplicativity discussion and recorded the original eventual-stability counterexample. The Morgan–Mullen and strong van der Waerden updates retain their preprint status. Generalized Bessel references include the published corrigendum; parameter-dependent claims not checked in the correction are not asserted. Source review checks statements, hypotheses, versions, and selected examples; it does not certify every proof or establish bibliographic completeness.


## Review before announcement · 12 November 2026

Read all 53 articles and their 107 questions, along with reading paths and method summaries. Clarified separability and degree-preserving reduction, sparse input and output conventions, reciprocal and dynatomic group bounds, fixed-degree limits, and the precise ensembles in random-matrix statements. Preprint claims retain version-specific attribution; question statuses remain Settled, Claimed, Open, or Research direction.

The release includes canonical page URLs and sharing metadata. Exact example checks, formula rendering, citation IDs, internal links, and representative browser controls were checked. This is a statement and exposition review, not an independent proof verification of every source.

## Foundations and subject expansion · 12 November 2026

The current edition contains 68 articles, 116 questions, and 370 references. This revision adds 15 articles and 44 references, with extended treatments of field extensions, the Galois correspondence, several variables, composition and iteration, finite fields, and specialization. Every article overview and the reading and method guides were reviewed for direct, precise prose.

New exact checks cover finite-field arithmetic and bases, decomposition and iteration, Newton polytopes, specialization, and Gao’s differential equations. Existing article, question, and section links are preserved. Recent preprints remain identified as claims. The review checks statements, sources, and selected examples; it does not certify the proofs of all cited works or claim an exhaustive bibliography.

## Connected diagrams · 15 November 2026

Added 19 diagrams with 170 nodes and 170 connections, embedded in 17 articles.
The catalogue now contains 387 references. Every mathematical arrow has an
explanation and an exact source locator; definitions and combined inputs are
distinguished from deductions. Preprint-dependent arrows are dashed, and
conditional results retain their hypotheses. No question status changed.

The review checked source versions and selected proof bottlenecks, including
the reciprocal square-class criterion, the fixed-field Fekete equivalence,
Legendre/Jacobi local arguments, Catalan resultants and finite witnesses, and
the selected quadratic arboreal family. Exact example checks and bounded
computations supplement the source readings. They do not amount to a complete
independent proof audit of every source or an exhaustive literature search.

Two specific proof limitations are recorded publicly:

- `orthogonal-families#jacobi-trace-forms` previously summarized the 2026
  trace-form formulas without distinguishing the normalization problem. It
  now cites the power-sum-minor method separately and records that
  arXiv:2608.12019v1, Theorem 6, gives `D_0=n/(alpha+beta+2n+1)`, whereas its
  definition in §1.2 gives `D_0=Delta_1/Delta_0=n`. That displayed diagonal
  formula is not used by the atlas. The reference annotation matches this limit.
- `laguerre#diagram-laguerre-positive-complete-strip` presents the proposed
  all-degree classification as a claim. In arXiv:2610.10614v1, Lemma 6.1(iii),
  pp. 13–14, the statement imposes simultaneous valuation bounds where its
  proof derives alternatives; further proof branches are absent from the
  statement. The later finite pruning uses that lemma. Its exhaustiveness
  under the weaker restrictions has not been verified. The exact reducible
  examples are checked separately. This is a proof concern, not a counterexample
  to the classification.
  The independent 11 December uniform-family proof now establishes the
  larger positive integral band through 2160 without using this preprint's
  Lemma 6.1(iii). The old diagram remains a source-specific account; its
  notice links to the new theorem and complete certificate replay.

The Fekete fixed-field statement is explicitly presented as an elementary
corollary of a published recurrence, with its proof supplied. Its “Published”
label identifies the underlying source; it does not claim that the atlas's
formulation appeared there as a numbered theorem.


## Foundations and navigation follow-up · 15 November 2026

Moved the Diagrams and References catalogue links from the header to the lower-right
footer. Article diagrams remain beside the results they explain. Added Pálfy’s
arXiv:2611.06054v1 after the foundations article’s field–subgroup correspondence.
The classical subgroup theorem is distinguished from the preprint’s proposed
historical reconstruction. A new diagram proves the exact minimum degree for an
already-given PSL(2,p) extension, using simplicity, subgroup cores, the primitive
element theorem, and the natural projective-line action. It excludes p=2,3 and
does not make an inverse-Galois existence claim. The collection now has 20 diagrams
in 18 articles and 388 references. Existing preprint cautions and question statuses
are retained.


## Public named-polynomial edition · 6 December 2026

The owner explicitly authorized public publication of the scoped named-polynomial catalogue, contribution register, authored proof notes, and their reproducibility files. This authorization supersedes the previous exclusion of these particular documents. It does not authorize unrelated author-only exports. The release manifest lists each permitted public file and its digest; the build and live verification enforce that list.

The original research exposition and contributed arguments are credited to Khai-Hoan Nguyen-Dang. Cited theorems retain their source authors. Original contributions, proposed proofs, independent proofs, corollaries and finite certificates are classified separately from irreducibility and group status. A missing search result does not establish historical priority; the contribution register states the comparison actually completed.

The catalogue uses Proved / Claimed / Partial / Open / Not determined for the two mathematical columns. These are scoped determination labels, not the four publication-aware question labels used by the original articles. In particular, a complete proof in the companion is not automatically a settled published question. Generic parameter results, arithmetic versus geometric groups, removed factors and finite certificate ranges must remain explicit in summaries and linked articles.

## Method contributions and exact predecessor comparisons · 9 December 2026

Rechecked the proof mechanisms in all 39 families listed under “New results at
a glance”, and inspected additional polynomial-related public papers. The
methods index now contains twelve scoped constructions: nine from public
preprints and three from existing website proofs. The four earlier entries
retain their sharper hypotheses and attribution; eight articles are added.

The website constructions are Pasternack signed folded moments followed by
one-branch degree saturation, the uniform Bateman divided-power Wronskian
congruence followed by both local root-cluster calculations, and the
multiple-Hermite distant-center cubic branch separation. The preprint additions
are the Jacobi two-endpoint resultant comparison, the Laguerre complementary
Padé factor inequality, mixed-content Schur splitting with Dang Tuan Hiep,
and Chern-flow bundle assembly and finite-matroid Chern certificates with
Zhenpeng Wang. Joint authorship is explicit. The method articles identify the
added construction and the exact established inputs.

The Schur entry uses the corrected arXiv:2507.22528v3 statement; separate
pure-block inequalities are insufficient. The Chern entries use
arXiv:2609.02850v4. Generated algebraic models, finite factorial duals and
combinatorial Hodge certificates retain their distinct hypotheses and
conclusions. Hodge descent, volume preservation, incidence constructions and
classical flow theory receive their original attribution.

The public review records precise reasons for not promoting other inspected
mechanisms. It also checks the complete public weak-orthogonality manuscript
against Parlett–Strang, Benitez Monsalve and Kostant–Wallach–Colarusso, retaining
credit for the new dimension and scheme results without another method card.
The integral-basis periodicity citation now uses its verified journal record. The cubic-trinomial paper's two nonzero transverse identities are
verified and credited as additional formulas, but the earlier satellite and
holonomic-factor construction precludes an unsupported general method-priority
claim. For Kummer–Artin–Schreier–Witt, a small exact example disproves a stronger
printed coefficient inclusion inherited from Kedlaya. The review supplies a
weaker sufficient convergence estimate and withholds a method card pending a
complete corrected proof audit. This is not a counterexample to the main
lifting theorem. Neither decision describes the paper's new results as old.

All 59 exact-arithmetic workflow scripts passed with the workflow's actual
arguments. All 55 existing JavaScript tests passed. Additional checks include
the stated Pasternack bridge and Bateman coefficient/discriminant ranges,
52,377 direct hook-tableau content checks, and all 16 rational components of
the cubic-trinomial certificates. The latter two checks and outputs are saved
beside the dated review. Finite checks supplement the supplied proofs; the
review does not claim to have rerun every archived external computation or
audited every theorem in the author's arithmetic-geometry work.

The completed edition contains 79 articles, 121 questions, 477 references,
20 diagrams, 12 subject hubs, 479 scoped family records and 85 proof chapters.
Build checks validate citations, rendered mathematics and local destinations.
The public review contains the full 39-family assessment and the wider
section-specific source comparisons. The two 8 December reviews remain dated
historical records with links to the superseding review.

## Continued methods audit · 9 December 2026

The subsequent audit is recorded in literature/reviews/2026-12-09-methods.md.
It preserves the initial same-day review with its commit provenance, rechecks
the five additional Pasternack/Bateman/Hermite/Padé/Jacobi constructions against
their exact predecessors, and adds the Apéry bounded-certificate transfer and
the joint Lê–Nguyen-Dang equal-level spectral witnesses. Earlier version
counts in this log describe those versions. The README and current review
give the completed edition's counts and decisions.

## Subject-scope correction · 9 December 2026

At the owner's direction, the active website now retains nine method highlights
with direct polynomial irreducibility or Galois-group applications. Six unrelated
articles, their navigation and subject-guide entries, and exclusive bibliography
records were removed. The public review retains the 39-family assessment and the
cyclic-Galois-cover source check. The unrelated Stern unimodality question and
Eulerian limiting-zero-distribution subsection were also removed; root bounds
that enter irreducibility criteria remain. The Laurent interpolation article now
states its actual use in the Laguerre Galois block-field argument.

The release check explicitly requires the six removed article paths to return
404. The README and current method review supersede the broader subject choices
and numerical counts in the historical entries above.

## Carlitz completion and earlier-chapter recheck · 10 December 2026

The review in `literature/reviews/2026-12-10-carlitz-and-recheck.md` integrates
the supplied all-index Carlitz irreducibility and Galois proofs. Separate
readings checked the unbounded arithmetic lemma, both index-20 closures,
the even-index isolated pair interchange, every radial crossing quadratic,
and the totally split quotient used to identify one common transposition
orbit. The complete function-field theorem upgrades the existing Carlitz
record to Proved / Proved. Numerical specializations, including the ordinary
Eulerian polynomials, and the Shareshian–Wachs families keep their separate
scopes. These are Atlas proofs, not newly certified published
theorems, and no historical priority claim is made.

The same review rechecks the eight preceding completion chapters. Small
explanatory improvements distinguish the two matching discriminants, justify
the Jacobi moment valuation and local cycle action, and spell out the Lommel
complementary-cluster inertia argument. No reviewed theorem required a
status downgrade. Primary-source attribution now explicitly retains the
Micchelli–Sharma report of Tzimbalario's earlier equally spaced root-location
result and describes Hermite–Biehler theory as classical.

Two exact Carlitz checkers supplement the complete proofs and join the
publication workflow without removing existing gates. All mathematical
expressions, display equations and equation links in the two new chapters
were compared with their source. This first revision had 501 scoped
records and 120 proof chapters, with 226 HTML pages in the complete build.
The detailed review specifies the finite checks and the scope of the proof audit.

## Carlitz perturbations and one varying coefficient · 10 December 2026

The supplement adds two records with both statuses proved in their stated
scopes, bringing the catalogue to 503 records and 121 proof chapters on a
site of 227 HTML pages. Its first record takes a nonzero algebraic integer
multiplier and every integral exponent at an interior position. The second
uses an independent coefficient parameter and a strictly convex sequence of
coefficient valuations. The toric specialization result allows finitely
many exceptions. It has no separate blanket completion status.

The proof chapter and both earlier Carlitz chapters link to one another.
The supplement gives an algebraic argument for tracking blocks, a worked
degree-six comparison and four exact checkers. Its status and finite
inputs are documented in
[the supplement review](literature/reviews/2026-12-10-carlitz-perturbations.md).

## Borisov’s abc-polynomials, 10 December 2026

The [Borisov review](literature/reviews/2026-12-10-borisov.md) records the
computer-assisted proofs, their relationship to previous work,
and commands for the finite and interval checks. The irreducibility
criterion covers positive pairs of sum at least three. The Galois
classification is for the coprime family only. The earlier offset proofs
remain accessible under the catalogue entry.

The site has 503 records, 123 proof chapters and 229 HTML pages. Both
validation and release run the complete Borisov verifier. The public site
contains the proofs and reproduction instructions. The checker programs
and partition data stay in the repository.

## Five polynomial families, 10 December 2026

The [mathematical review](literature/reviews/2026-12-10-five.md) covers seven
chapters and the accompanying verification programs. The classification
of interior truncations through degree fifteen has no upper limit on the
binomial index. The unrestricted two-parameter question stays open.
The sextic conjecture is recorded as claimed in the question index,
consistent with the research-manuscript source.

The edition contains 505 scoped records, 130 proof chapters and 236 HTML
pages. The new-results list distinguishes 34 whole-family results, 25
subfamily results and 22 partial results. The deployment workflow reruns
the finite checks and independent comparisons. The scripts, unit data and
expected outputs stay in the repository.


## Selected-family manuscript revision · 10 December 2026

The [selected-family review](literature/reviews/2026-12-10-selected-families.md)
records the mathematical review, primary-source checks, proof simplifications,
and complete rerun of nineteen Python and four C++ verification programs.
The revised edition has 511 scoped records, 146 proof chapters, 474 references
and 252 HTML pages. Six new records preserve the distinction between the
complete subfamilies and the unrestricted partial problems.

References to the author's notes name Khai-Hoan Nguyen-Dang. Polynomial
Arithmetic Atlas remains the website title and venue. The requested source
descriptors are removed for the authored and checked work; this does not
change journal-publication metadata or the status of third-party claims.
The website publishes rendered pages and assets, with verification source
and necessary build inputs retained in GitHub. The new verification job is
a required dependency of deployment.


### Ore and further polynomial families · 10 December 2026

The [continuation review](literature/reviews/2026-12-10-ore-and-extensions.md)
records the audit of the second supplied archive and its accompanying summary.
All 52 archive hashes matched. The all-rank Ore proof was independently read
twice; the other chapters were reviewed with their exact finite certificates
and primary literature. Nine required programs and the 900-case diagnostic
passed. The uniform proofs and external published inputs are identified
separately from those computations.

The revision adds eleven pages and seven scoped records, expanding the
existing Ore record to every rank. The current totals are 518 catalogue
records, 157 proof chapters, 476 references and 263 HTML pages. All-index
third-derivative irreducibility is now an explicit corollary of the earlier
middle-derivative theorem. Full group conclusions are restricted to their
proved ranges; the broad third-derivative, Gould–Hopper and sine/cosine
records retain Partial group status. Standalone chapter notation, equation
numbers, author references and links to earlier results were checked.

## Uniform-family reports and dynamical portraits (11 December 2026)

The two supplied complete-family TeX reports are preserved unchanged and
rendered into 35 proof chapters. An independent source-to-page comparison
checks all 6,452 mathematical expressions, with only equivalent notation and
array spacing normalized. The separate portrait manuscript has its own
source record and expanded proof discussion.

Catalogue records keep their coefficient fields, fixed/free parameter
distinctions, normalization, exceptional factors and substitution hypotheses.
The positive Laguerre endpoint 2160 and negative endpoint 1806 are independent
bounds. A proof of irreducibility alone does not upgrade a full-group column.
The uniform dynamical manuscript remains labelled Claimed/Source checked;
its finite symmetric-group examples have independent published-local and
finite-field proofs. The general Misiurewicz conjectures remain Open.

The new required uniform-family CI job replays all retained finite proof
inputs and the named diagnostics, with their different roles documented.
Checks take place in temporary directories and validate original input
hashes. Existing deployment verification gates are retained. See
`literature/reviews/2026-12-11-uniform-families.md` and
`scripts/uniform_families/README.md` for the exact review and commands.
