# Review of the two attached family editions

**14 December 2026 — mathematical review and publication integration**

The review supports the completed scopes in both attached editions. No theorem-level error was found within the reviewed domains. The integration preserves the distinction between a complete stated subfamily and its broader unresolved parent. It is not formal proof verification, a fresh audit of the entire Atlas, or a historical-priority claim. The completed local build and checks are recorded below; the linked publication workflow records the later CI and live-deployment outcome.

## Scope and organization

| Item | Integration decision |
|---|---|
| New catalogue records | **20**, comprising ten from each edition |
| Existing record completed | The full fixed-cutoff Krawtchouk coordinate-power row, including its reducible degree-one boundary |
| Original Partial scopes | Both original statuses of all **114** rows retained |
| Original broad factored scopes | The **16** encompassing records retain their prior scope and status, apart from the separately justified Krawtchouk completion |
| Factored edition | Eight completed source scopes represented by ten records; eleven full proof articles and two separate Carlitz reader notes |
| Partial-completions edition | Seven proof notes, bringing the combined addition to **20 notes** |
| First-glance results | Six added cards and five existing cards revised or expanded; **174 cards** total |

Related results sit under established families. The new Newton guide joins the existing Polynomial bases and interpolation collection. The shared genus and graph–Kummer arguments are methods, not extra polynomial families. Carlitz I and II have separate definitions and reader notes. Newton's quadratic boundary retains its complete record and family guide but is omitted from first-glance results because it is narrower than the selected major scopes.

## Mathematical findings

### Rational fibers and joint fields

The quadratic rational-map classification includes nonsplit forms over characteristic-zero coefficient fields. Its discriminant collision graph consists of paths and complete cycles. Leaf valuations prove independence along paths; cycles supply all relations. Multiple odd cycles can introduce one shared quadratic constant, rather than independent constants for each cycle. The power boundary and its purely constant even-exponent case are explicit.

The cyclic theorem handles composite radical degrees. Over a general coefficient field its arithmetic statement requires the split form \(G=M(H^d)\), with both Möbius maps defined over that field. Over algebraically closed characteristic-zero constants this includes every cyclic rational map. Cycle products determine exact constants and phase equations; the power boundary has one common moving cyclic field.

Dickson fibers have the proved dihedral action. Opposite levels share their entire geometric field, while distinct sign classes are independent from the whole preceding compositum. Real-cyclotomic constants, the even-level carry in the arithmetic action, low degrees and rational full-orbit descent are retained.

The rational simple-branch theorem requires exactly one point of ramification index two in each finite branch fiber, a nonzero finite branch value, and pairwise level quotients that are not roots of unity. Branching over infinity is unrestricted. Ordering levels in a torsion-free multiplicative quotient supplies a private transposition relative to the entire earlier compositum, proving a product of symmetric groups even when branch sets overlap. The all-rational-base conclusion belongs to the separately proved \(X^d-X+c\) family, with its opposite-level and quadratic-square exceptions.

### Rational moving shapes and Krawtchouk

Laguerre and generalized Bessel require degree at least six. Jacobi requires degree at least four and its explicit fixed-shape exclusions. The singular Jacobi endpoint extension has residual degree zero or at least four; residual degrees one through three are excluded.

The common genus proof addresses every proper intermediate field. Two disjoint generating collections give the main index bound. An unused odd inertia class supplies the extra contribution; at degree six the global sign relation forces it. The special Jacobi degree-four and degree-five collections were checked. Positive genus excludes rational intermediate fields by Lüroth, preserving the full wreath group under every nonconstant rational shape substitution. Root ratios and matching degree bounds identify exact arithmetic constants.

For saturated Krawtchouk, square and cube trace obstructions close the previously restricted interior-grid cases. Local trace regularity, nonvanishing radical sums and bounded-pole contradictions avoid an unsupported squarefree-discriminant assumption. Ratio descent includes the degree-four central-extension issue. The remaining relations are exactly diagonal norm relations. Parameter-cover intersections give the distinct direct and transformed indices

\[
\gcd(d,j,b(n-j)),\qquad \gcd(d,n,b(n-j)).
\]

The retained strict-cutoff proof was read and its small-degree certificate replayed. Thus the entire original fixed-cutoff row is covered. Its degree-one geometric factors share one cyclic splitting field; independent multiplication of factor-group orders would overcount.

### Root-of-unity blocks, Meixner and Newton

Carlitz I and II cover residues zero and one modulo every primitive order \(\ell\ge2\), hence every index at \(q=-1\). Unit, residual-only and \(q=1\) cases are separate. Reader tables distinguish the full block alone from its joint field with the residual. At the unit shift, the joint phase relation can enlarge constants beyond the individual constant fields; the checked example with geometric order 32 and arithmetic order 128 illustrates this.

Alternative q-Charlier is evaluated after coefficientwise cancellation. Its higher-order residual uses \(-qDt^s\), which must be included in the coefficient-field hypothesis. Higher-order joint fields are disjoint. Order two has genuine intersections at the half shift for even powers and at the unit shift for powers divisible by four. Their character constraints and potentially nonsplit groups remain explicit.

Singular rational-affine Meixner covers every **nonpositive** integral shape, including zero. Fixed-grid and moving factors are treated through their actual joint constants. The signed Kummer calculation retains the sign coordinate and the exceptional fourth-power relation involving \(-4\). Absent and degree-one moving factors remain explicit. Newton's two quadratic boundary factors likewise share a splitting field; the arithmetic action exchanges them when the defining constant is nonsquare.

### Dyadic Daubechies and Ihara subdivisions

The integrating review checked Daubechies against its primary inputs. Khanduja–Khassa–Laishram, Theorem 1.1, supplies irreducibility. A tame cycle fixing one root gives primitivity. Jones's Theorem 1.2(2), dependent on the classification of finite simple groups, lists the remaining alternatives. The discriminant and a second prime producing unequal fixed-point-free cycles exclude them, including the projective case. Nagura's \(6x/5\) interval is used with its threshold \(x\ge25\); small degrees are separate.

For reciprocal filters, the valuation parity vectors have one zero and all other entries odd. Their matrix has full rank over \(\mathbb F_2\) in even degree, yielding the full sign kernel; degree one is direct. Every dyadic exponent is settled, while the broader all-index group question remains partial.

The Ihara proof derives Bass's identity through incidence matrices in its loop and multiedge conventions. Uniform subdivision replaces \(X\) by \(X^\ell\), and \(t\) pendant edges contribute \(X^{2t}\). Positive radicals in real abelian extensions have degree at most two; quadratic conductors then give the exact remaining Kummer relations. The complete-bipartite restriction kernel is explicitly identified. Theta and bouquet degenerations, repeated factors and simultaneous root actions are retained.

## Literature and attribution

Classical definitions and established inputs remain credited separately from the supplied joint-group deductions:

- [Koekoek–Swarttouw's 1998 report](https://tudelft.roelofkoekoek.nl/documents/as98.pdf) supplies the Meixner, Krawtchouk and q-family conventions. Its equation numbering differs from the earlier arXiv edition.
- [Hajir–Wong (2006)](https://www.numdam.org/item/10.5802/aif.2208.pdf), Lemma 14 and Proposition 5(a), already provide the unpowered Laguerre genus antecedent. [Cullinan–Hajir–Sell (2009)](https://www.numdam.org/item/JTNB_2009__21_1_97_0.pdf) concerns a different fixed Jacobi locus. [Cullinan (2022)](https://arxiv.org/pdf/2212.07539) fixes binary probability and varies the Krawtchouk cutoff; those specialization questions remain distinct.
- [Milne, Theorem 5.30 and Remark 5.32](https://www.jmilne.org/math/CourseNotes/FT.pdf) supplies the Kummer correspondence. [Serre's notes, §4.4](https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf) gives classical simple-branch input. [Zieve's manuscript](https://websites.umich.edu/~zieve/papers/biv.pdf) records the Dickson identity and orbit-factor framework.
- [Moree, Lemmas 1–2](https://arxiv.org/pdf/math/0405527) and [Conrad, Theorem 3.4](https://math.stanford.edu/~conrad/248APage/handouts/quadchar.pdf) provide quadratic conductor and character criteria; unrelated conditional results are not imported.
- Daubechies uses [Khanduja–Khassa–Laishram](https://arxiv.org/pdf/1306.0758), [Jones](https://arxiv.org/pdf/1209.5169) and [Nagura](https://doi.org/10.3792/pja/1195570997). The graph identity retains classical attribution including [Foata–Zeilberger](https://doi.org/10.1090/S0002-9947-99-02234-5).

Supporting reviews identify the primary statements inspected and distinguish bibliographic evidence from a readable theorem check. An unsuccessful search is never used to infer priority. The supplied classification deductions remain attributed to their author.

## Source fidelity and corrections

The integration preserves and SHA256-hashes **118 source files**. The factored fidelity inventory records **4,468 mathematical expressions in their original order**. Reproducible rendering and exact exception ledgers distinguish retained source content from public-edition changes.

Two missing Ihara TeX backslashes and two Pandoc BEL-control artifacts were repaired through the ledgers. Strict rendering checks found four unbraced algebraic-closure accents: one in the Morse note and three in the Newton note. The public expressions use the equivalent braced form `\overline{\mathbb Q}`. The wrapper permits only these two exact notation replacements, verifies their occurrence counts, records them in the source edition and source map, and recalculates each HTML hash. The original sources, numbering and expression fingerprints remain preserved. All **10,316 formula instances** in the new notes, metadata and current highlight registry then passed strict KaTeX parsing. This preflight result is separate from the complete site build.

Verified literature-context additions are separately documented. Editorial corrections distinguish nonsingular Jacobi irreducibility from forced-zero factors, Carlitz full-block groups from joint groups, nonpositive Meixner shapes from strictly negative shapes, and Newton's common field from independent factor fields. No source theorem was changed. Headline cards retain exact restrictions and link to complete family statements. The big q-Laguerre overview states characteristic zero explicitly, and the Carlitz factor counts are explicitly geometric: for example, the residual X²−2t² has two geometric factors but is irreducible over the rational function field.

## Exact execution evidence

The root replay reports that all **20 distinct factored mathematical programs** and all **five partial-completion programs** passed. Two additional programs are byte-identical duplicates and explicitly inventoried. Two excluded programs inspect PDF layout and a merged PDF; neither artifact is the HTML publication target. The inventory checks that every supplied verification or audit program is accounted for.

Programs run in temporary copies, preserving their originals. The checks reconstruct recurrence identities, radical relations, Smith forms, discriminants, finite group actions, conductor tests and factor orbits. The retained degree-two, -three and -four nongrid elimination certificates were also replayed independently, including the admissibility of every removed factor. Separate boundary checks verify the Krawtchouk quadratic parametrization, 408 relation modules and arithmetic degree-one factorizations.

Finite elimination certificates are genuine proof inputs. Diagnostic examples support normalization and action formulas; they do not replace the written arguments for unlimited parameters. Passing these programs also does not establish formal verification of the proofs.

Detailed evidence is preserved in the [covers review](2026-12-14-family-integration/factored-covers-review.md), [blocks review](2026-12-14-family-integration/factored-blocks-review.md), [moving-shapes review](2026-12-14-family-integration/partial-moving-shapes-review.md), [factored execution report](2026-12-14-family-integration/factored-execution-report.json), and [partial execution log](2026-12-14-family-integration/partial-execution.log).

## Required commands and publication gates

The exact-program replays above are complete. Local integration verification also passed:

| Check | Observed result |
| --- | --- |
| Full site build | 859 scoped records, 287 families, 1,025 proof chapters and 174 selected results |
| Public page checker | 1,694 HTML pages and 84,687 local links/assets; rendered mathematics and all citation keys valid |
| Core JavaScript suite | 53 tests passed |
| Catalogue, ownership and edition suites | 85 tests passed, including the 15 new edition regressions |
| Live-verifier harness | 8 Python tests passed |
| Immutable uploads | All 118 SHA256 comparisons passed |
| New source fidelity | All eleven factored articles and all seven partial-completion notes passed their exact correspondence checks |
| Previous edition fidelity | Both preceding renderer checks and both independent source-fidelity checks passed |
| Workflow definitions | Both YAML files parse; both new exact replay jobs are required deployment dependencies |

The first build exposed an unbraced field accent; strict preflight found all four such occurrences and the documented equivalent notation fixes resolved them. A subsequent build exposed four forward continuation insertions in the new chapter metadata. Those insertions were adjusted to respect the builder's established order. All family links, full proof hyperlinks and later-to-earlier continuation links remain; the complete build and link checker passed after the correction.

These results are local pre-publication evidence. The [Pages workflow](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/actions/workflows/pages.yml) reruns the existing mathematical gates together with both new jobs before deployment, and then compares the live pages and assets. Its commit-specific run is the record of the subsequent remote outcome.

```sh
python -B scripts/factored_atlas_20261214/run_checks.py
python -B scripts/partial_completions_20261214/run_checks.py
python -B scripts/factored_atlas_20261214/run_checks.py --check-sources
python -B scripts/factored_atlas_20261214/render_sources.py --check
python -B scripts/partial_completions_20261214/verify_source_fidelity.py
npm run build
npm run check
node --max-old-space-size=2048 --test --test-concurrency=1 scripts/named-polynomials.test.mjs scripts/family-organization.test.mjs scripts/galois-completions-edition.test.mjs scripts/galois-rounds34-edition.test.mjs scripts/partial-completions-edition.test.mjs scripts/factored-atlas-edition.test.mjs scripts/catalogue-index.test.mjs
python -B scripts/test_verify_live.py
```

The edition tests protect original status pairs, factor boundaries, exact coefficient fields, family ownership, source anchors, retained proof routes and the distinction between selected results and unresolved parent records. The live-verifier test checks the verification harness; deployed-page checks and the deployment result require their own recorded outcome.
