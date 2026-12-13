# Completion proofs and a family-first catalogue

Review date: **13 December 2026**. Starting commit:
`009b90e82a175f1e10605b3131c2d43a8aee1153`.

This edition reviews the supplied classifications and reorganizes the catalogue
and selected results. The starting catalogue had 745 scoped records, 270
family guides, 62 related-family collections and 167 selected results.
A parameter scope is not a separate polynomial family.

The reviewed completion build at `8a672bd` contains **787 scoped records, 283 family guides,
69 related-family collections, 65 shared methods, 945 proof chapters and
161 selected classifications**. Every record and proof note has an assigned
home; each family appears in exactly one related-family collection. The
catalogue and selected-results pages both begin with subject groups, then
related families, before exposing individual statements.

The preservation audit covers **102 composite source notes and 453 extracted
family sections**. The extracted sections retain their formulas, proof text
and original anchors. Current proof links use the family-specific pages;
compatibility routes keep earlier bookmarks usable.

## Sources and proof organization

The [attachment provenance](../manuscripts/2026-12-13-galois-completions/attachment-provenance.json)
records filenames, byte lengths and SHA-256 hashes. The five completion TeX
sources and the earlier classification TeX are retained unchanged. The earlier
Perron, normalized cyclic Laguerre, zero-base big q-Hermite and central-path
statements were already present at the baseline. They were rechecked, rather
than duplicated as new families.

The five new sources become **nine proof notes**: four full single-family
articles, one common adjacent-pencil method, and four adjacent-family
applications. Each application includes its normalization, complete statement,
seed-monodromy proof, arithmetic constants and linear boundary. The common
Kummer calculation appears once.

All **2,390 source-body mathematical expressions** in the four full articles
are preserved in order. An independent verifier compares a fresh Pandoc JSON
parse with the HTML without importing the renderer. Source hashes, every label,
local targets and strict KaTeX parsing are checked separately. Including the
editorial introductions gives **2,397** strict KaTeX checks. The five adjacent
proof pages contain another **685** checked expressions.

The rendering review corrected lost appendix letters, section-based theorem
numbers, headings referenced by numbers, and equation links whose placeholder
numbers were not displayed on the formulas. Untagged equations now use
descriptive links. The Yamamura bibliography URLs are clickable. CI pins the
converter version and the official release-package digest.

## Exact new mathematical scopes

| Scope | Factorization | Full group conclusion |
| --- | --- | --- |
| Coefficient-two Chebyshev residuals | Every even raw index, both signs and every positive power; remove the prescribed linear factor | Exact affine action, both character constraints and order |
| Coefficient-three Chebyshev | Every positive degree, both signs and every positive power | Exact affine action, mixed quadratic character and low-degree boundaries |
| Adjacent Hermite | Every complex shift and both powers, seed degree at least two | Three-case rotation subgroup, arithmetic action and constants |
| Adjacent Laguerre | The same, for fixed real shape greater than minus one | Complete geometric and arithmetic actions |
| Adjacent Jacobi | The same, with both fixed real shapes greater than minus one | Complete geometric and arithmetic actions |
| Adjacent Chebyshev | All four kinds, every complex shift and both powers | Full action and explicit family constants |
| Meixner at 2,198 rational shapes | Every degree, shift and both powers in both parameter conventions; direct linear factors explicit | Norm-index groups, exact radical constant fields and arithmetic actions |
| Yamamura fixed-prime degree classes | Established all-degree irreducibility applies | Symmetric groups in seven explicit unbounded degree classes |

### Arithmetic Chebyshev

Write \(D_0=2,D_1=Y,D_{j+1}=YD_j-D_{j-1}\). At coefficient two,
\[
R(Y)=\frac{D_n(Y)-2\varepsilon D_{n-1}(Y)}{(Y-\varepsilon)^\delta},
\quad n\ge2\text{ even},\quad\varepsilon=\pm1,\quad
\delta=\mathbf1_{3\mid n},\quad d=n-\delta.
\]
The residual degree need not be even. Every \(R(X^m)\) is irreducible over
\(\mathbb Q\). Put \(c=2(-1)^{n/2}\varepsilon^\delta\), and let
\(D\) be the fundamental discriminant of
\(\mathbb Q(\sqrt{\operatorname{disc}R})\). The exact affine triples have
only the conditions
\[
\operatorname{sgn}\pi=\chi_D(u)\quad(D\mid m),\qquad
(-1)^{\sum v_i}=\chi_{4c}(u)\quad(8\mid m).
\]
Their order is \(m^dd!\varphi(m)/2^{\mathbf1_{D\mid m}+\mathbf1_{8\mid m}}\).
The source treats the quadratic boundary separately. The broader catalogue
record allowing every integer adjacent coefficient remains **Partial** for
its full Galois action.

At coefficient three, every \(f(X^m)\),
\(f=D_n-3\varepsilon D_{n-1}\), is irreducible and has an explicit group.
The linear member is \(X^m-6\varepsilon\). Odd degrees require the mixed
norm conductor when present. For example,
\[
f=Y^3-3Y^2-3Y+6,\quad\Delta=837,\quad D=93,\quad A=-24,\quad B=-248.
\]
At \(m=248\), the condition is
\[
(-1)^{v_1+v_2+v_3}=\operatorname{sgn}(\pi)\chi_{-248}(u),
\]
with no separate seed-character constraint. The group order is
\(5{,}491{,}077{,}120\). It is a subgroup of the ambient affine semidirect
product; it need not split over the seed–cyclotomic quotient. The independent
example check distinguishes actions that have the same order.

### Adjacent classical pencils

For \(f=P_n,g=P_{n-1}\), with \(n\ge2\) and the fixed shapes specified
in each note, every
\[
f(a+X^r)-T^sg(a+X^r),\qquad r,s\ge1,
\]
is irreducible over \(\mathbb C(T)\). Its geometric group is
\[
\{v\in(\mathbb Z/r\mathbb Z)^n:\sum v_i\equiv0\pmod h\}\rtimes S_n,
\quad
h=\begin{cases}1&f(a)g(a)\ne0,\\\gcd(r,s)&f(a)=0,\\r&g(a)=0.\end{cases}
\]
The exact radical constant and every compatible arithmetic permutation over
\(k(T)\) are specified. Each separate degree-one section gives its complete
factorization. The coefficient \(T\) stays indeterminate; arbitrary numerical
specializations need not preserve the generic group.

### Meixner

The complete shape set is
\[
\mathcal R=\{A_0/B_0>0:\gcd(A_0,B_0)=1,\ B_0>0,
\ B_0(A_0+21B_0)\le1331\}.
\]
For denominators 1 through 7 the counts are
\(1310,312,254,124,129,32,37\), totaling **2,198**; every integer from 1
through 1310 is included. For
\[
Q_{n,a}(Y,p)=\sum_{j=0}^n\binom njY^{\underline j}(a+j)_{n-j}p^{n-j},
\]
the theorem treats \(Y=AX^d+B\) and both \(p=Dt^b/(Dt^b-1)\) and
\(p=Dt^b\). The geometric rotation sum vanishes modulo \(J\): it is 1
at an ordinary shift, \(\gcd(d,n)\) at distinguished shifts, except for
direct parameter powers at \(B=0\), where \(J=\gcd(d,bn)\).
The theorem evaluates the exact radical constant and arithmetic action.

For direct parameter powers at \(n=1,B=0\), there are
\(g=\gcd(d,b)\) geometric factors; the arithmetic factorization is governed
by \(Z^g+aD/A\). Hence the all-degree catalogue outcome is **Factored as
specified**. For arbitrary positive shapes, the additional distinguished-shift
range is \(n\le21\), or odd seed degree \(n\), or odd spectral exponent
\(d\). Odd parameter exponent \(b\) alone is not the criterion. General
even/even cases outside these ranges are not declared complete.

### Yamamura

For \(F_n=1+\sum_{j=1}^nX^j/j\), the new classes require odd \(v_p(n)\)
at one of \(p=3,5,7\); at \(p=13,17\) with \(3\nmid n\); at
\(p=23\) with \(11\nmid n\); or at \(p=41\) with \(5\nmid n\).
There is no degree cutoff. The isolated local case \((p,n)=(3,21)\) is
resolved at seven. The all-degree symmetric-group conjecture remains open.

## Earlier attachment recheck

The independent review reconfirms these boundaries:

- Perron coefficient valuation three requires the odd multiplier to be coprime
  to the degree.
- Perron coefficient sixteen covers \(v_2(n)\ne4\), including every degree
  divisible by 32. The omitted stratum \(n\equiv16\pmod{32}\) is outside
  this proof, not an asserted exceptional smaller group.
- The cyclic Laguerre theorem fixes its displayed branch-pair normalization;
  arbitrary twists and noncyclic maps are not silently included.
- Big q-Hermite is specialized at \(q=0\); the cyclic-cover supplement also
  fixes rational shifts and rational branch points.
- The odd central-path theorem classifies the moving factor. The full graph
  polynomial has an additional fixed Chebyshev factor. Central-path theorems
  do not classify arbitrary vertices in arbitrary graphs.

A fresh enumeration of all 247 integer pairs in the Perron coefficient-sixteen
coefficient ellipse independently reproduces the prefix counts
\[
4,7,16,17,25,38,50,8,4,3,2,1,0.
\]
Its depth-13 obstruction is exhaustive for every even degree greater than 26,
not a finite-degree sample. The five finite bridge cases remain separate.
Odlyzko's bounds used here are unconditional and valid for all signatures.
The proof correctly converts Jones's shifted slope convention to upper
ramification breaks with tame break zero.

## Catalogue and highlight organization

The catalogue opens by **subject → related-family collection → individual
family → exact scope**. Large collections no longer flatten all member records
into a single list. The desktop subject grid is compact, while an opened
subject occupies the full reading width. Search, filters, deep links and native
no-JavaScript disclosures remain available.

Selected results use the same related-family groups; closed family rows preview
their theorem titles. A selected record must have both proved
factorization/irreducibility and a determined Galois action. The builder checks
both status fields. Mathematical scope review remains necessary: labels alone
do not verify headline quantifiers.

The initial curation moved twenty-seven incomplete, procedural, small or
redundant highlight objects out of the selection while retaining their records
and proofs. Their former result URLs route to the retained family scope.
Overlapping Taylor and big q-Jacobi highlights were combined. Specific
corrections include:

- prime degree and the explicit irreducible-level restriction for the
  prime-power-level trinomial highlight;
- coprime parameters for Borisov's group classification;
- at most four distinct prime divisors for the explicit necklace-derivative
  group formula;
- translated powers, rather than every polynomial map, in the one-free-shape
  little q-Jacobi component;
- independent coordinate powers, without adding the general Laurent monomial
  claim to the Hall–Littlewood, Jack and Macdonald group scopes;
- a separate complete prime-degree Daubechies record, with the unrestricted
  family remaining partial.

The eight attachment-derived additions brought the initial selection to
**148 scopes**. The concurrent continuation edition was subsequently integrated
and curated to **156 selected scopes**. The second concurrent integration of
fifteen classical families, documented below, brought the selection to
**171 scopes** at that stage. The third integration applies the stricter
concurrent curation and leaves **161 selected scopes**. Substantial natural
families with unbounded degree remain eligible; isolated small-degree seeds do not become headline results.
All eight attachment-derived cards state their coefficient fields explicitly.

## Verification and primary sources

The [reproduction guide](../../scripts/galois_completions_20261213/README.md)
distinguishes finite proof inputs from diagnostics. All 23 supplied programs
and certificates are hashed. They run in a temporary copy, so report-writing
programs cannot overwrite the originals. The large extended Meixner certificate
is stored as deterministic, lossless gzip.

The default eleven-suite replay includes independent FLINT reconstruction of
all 14 necessary coefficients in degrees 14, 16, 18 and 20, followed by fresh
resultant and Bézout checks. It also checks lower-degree square obstructions,
nonexceptional shifts, both complete harmonic-tree computations, and separately
labelled arithmetic and classical-polynomial diagnostics. The harmonic-tree
checks exhaust 127 and 372 candidate children, and 12 and 90 finite-field
logarithm polynomials. These computations supply their precise finite inputs
to the written infinite proofs.

Independent additional checks include 28 Chebyshev/Jacobi normalization
identities, 81 degree-one cyclotomic products, 484 rational-radical
factorizations over cyclotomic fields, and the mixed-character example above.
The final website build, local links, source preservation, scope regressions
and live release are checked separately.

Primary references inspected include:

1. Sawa–Uchida, *Discriminants of classical quasi-orthogonal polynomials with
   application to Diophantine equations*, JMSJ 71 (2019), 831–860,
   [doi:10.2969/jmsj/79877987](https://doi.org/10.2969/jmsj/79877987).
   Corollary 3.4, equation (3.4), in the published version gives the odd-coefficient article's
   discriminant identity after the monic variable change. This is credited as
   classical input, distinct from the additional arithmetic power theorem.
   The preprint numbers the same statement as Corollary 4.6, equation (4.11);
   the website citation uses the published numbering.
2. Brian Conrad, *Quadratic characters associated to quadratic fields*,
   [Theorems 3.3–3.4](https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf).
3. Lenstra, *Galois Groups of Radical Extensions*,
   [Theorem 1.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf).
4. [NIST DLMF §18.9](https://dlmf.nist.gov/18.9),
   [§18.19](https://dlmf.nist.gov/18.19),
   [§18.20.7](https://dlmf.nist.gov/18.20#E7), and
   [§18.22](https://dlmf.nist.gov/18.22), for the classical definitions and
   identities, not the new group conclusions.
5. Cullinan–Gajek-Leonard, *On the Discriminants of Truncated Logarithmic
   Polynomials*, Integers 25 (2025), A39,
   [primary PDF](https://math.colgate.edu/~integers/z39/z39.pdf).
6. Boyd, *A p-adic study of the partial sums of the harmonic series*,
   Experimental Mathematics 3 (1994), 287–302,
   [article](https://emis.de/ft/52006).
7. Jones, [*Number fields unramified away from 2*](https://hobbes.la.asu.edu/papers/awayfrom2.pdf),
   Proposition 1.2 and Table 1; Harbater,
   [*Galois groups with prescribed ramification*](https://www2.math.upenn.edu/~harbater/amsppre.pdf),
   Theorem 2.25; and Odlyzko's
   [unconditional Table 2](https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.table2).

No substantive gap was found in the newly reviewed statements within their
declared scopes. This records mathematical and computational review, not
external refereeing, Lean formalization or historical priority. The infinite
conclusions rest on the written arguments and their stated inputs, not on
finite examples.

## Independent check of source numbering and headline boundaries

A separate audit compiled the three automatically numbered completion
manuscripts with LaTeX in a temporary directory and compared their actual
`.aux` labels with the renderer and the generated HTML. This check does not
reuse the renderer's numbering algorithm. The
[complete numbering evidence](2026-12-13-completions-source-numbering.json)
records the source labels, local links and results.

| Source note | LaTeX labels | Numeric local references checked | Mismatches |
| --- | ---: | ---: | ---: |
| Even-index coefficient-two Chebyshev residuals | 10 | 12 | 0 |
| Odd-coefficient Chebyshev powers | 41 | 57 | 0 |
| Meixner at 2,198 rational shapes | 24 | 16 | 0 |
| **Total** | **75** | **85** | **0** |

All 75 source labels have rendered anchors. All 85 numeric local references
agree with LaTeX, including appendix letters and the shared theorem, lemma and
corollary counters. Untagged Meixner equations use descriptive links to the
correct equation anchors. Yamamura's manually numbered headings do not use
this automatic numbering path. These checks cover the current source
manuscripts; they do not assert support for arbitrary LaTeX documents.

The same audit reconciled the initial 148 selected summaries with their source
quantifiers before the concurrent continuation was integrated. The
incomplete-beta summary now separates the power-map
boundaries \(a=1\) or \(b=1\) from the wreath formulas for \(a,b\ge2\).
The Moore summary and source metadata restrict the nontrivial constant-field
formulas to rank at least two and state the trivial linear case separately.
The windmill summary displays the necessary integer-square test and links the
final nonsquare completion. The Semaev summary specifies \(m\ge2\),
independent input coordinates and weights on the input points. The Potts
summary distinguishes the empty graph from the nonempty zero-root boundary.
These are corrections to summaries of complete source statements; all five
remain selected results.

## Concurrent continuation integration

While this edition was being prepared, the upstream repository advanced to
`fd17601c117a490ccb1a95b6439c5db6adbb42fd`. Its continuation proofs, scoped
catalogue records and verification work were retained when the local edition
was rebased. The continuation supplied eleven additional selected objects,
temporarily giving 159. A separate source-scope review then made three
selection changes, leaving **156 selected scopes at that stage**.

The quadratic-seed continuous big q-Hermite result and the base-minus-one
periodic result remain on their family page with their complete proofs. They
do not receive separate global highlights. The first fixes the seed degree at
two. In the second,
\[
P_{2m}=A^m,\qquad P_{2m+1}=A^mC,
\]
with one quadratic block and at most one linear residual; increasing the index
changes multiplicities rather than the distinct-root group. Both former result
IDs are retained as routes to the corresponding family scopes. Together with
the initial curation, the configuration now preserves 29 retired result routes.

The normalized cyclic Laguerre highlight was consolidated into the broader
all-cyclic rational-parameter highlight. The earlier result ID is an active
alias on the surviving card, and its proof link and catalogue record remain.
This alias is not also listed as a retired result, avoiding competing routes.
The combined synopsis covers every \(n,d\ge1\), all rational twists, and
both rational and nonrational branch pairs. At \(n=1\), it explicitly retains
the exceptional branch pair \(\{-1,\infty\}\), the binomial
\(X^d-\eta z^b\), the Vahlen–Capelli irreducibility conditions, the complete
lifted factors from \(Z^{\gcd(d,b)}-\eta\), and the exact radical constants
and arithmetic action. It does not extend the quadratic-only reducibility
synopsis into the linear boundary.

The binomial-tree highlight now matches the full theorem named in its title:
\[
P_r(B+X^d)-T(t)Q_r(B+X^d),\qquad r,d,b\ge1,
\]
with real shifts and normalized real cyclic branch pairs geometrically, and
rational displayed data for the arithmetic statement. Its degree is
\(2^r d\), and its geometric group is \(V\rtimes W_r\). The synopsis
distinguishes the block-sum relations at pole shifts, the total-sum relation at
a matching affine cover, and unrestricted rotations in the ordinary case.
The exact cyclotomic or radical constant field and its evaluated character are
included. The unpowered group \(W_r\) is not used as the group of the whole
powered family.

The retained continuation highlights include both substantial Perron ranges,
the Laguerre cyclic and Chebyshev parameter families, the binomial-tree
function-field and numerical-unit families, the Eulerian genus-zero-cover
range, and the two perfect modular-cover applications. The common-sixteen
Perron theorem covers \(n=16m\) with \(\gcd(m,83!)=1\) and its stated
coefficient conditions; it does not resolve the unrestricted previously
omitted stratum. The modular map's degree eight is a parameter-cover degree:
the Laguerre and Eulerian seed degrees remain unbounded. All these selected
scopes have complete stated groups, with their numerical and function-field
hypotheses kept distinct.


## Second concurrent integration: classical families

The upstream repository then advanced to
`3dbfaf20f52651a565e2a64f83d87df665ec76b3`. Its classical-omissions edition,
verification inputs, portability correction and inventory updates were retained
in the second rebase. It adds twenty scoped catalogue records and fifteen
selected family summaries. All fifteen are substantial uniform families and
remain selected, giving **171 selected scopes**. The earlier 156 summaries,
their IDs and aliases, and all 29 retired routes remain unchanged by this
second curation.

The new selection covers fixed-determinant Dickson equations, unitriangular
and Borel equations, the Hermitian unitary and ternary orthogonal families,
Artin–Schreier–Witt eliminants, Weyl folding, affine Coxeter polynomials,
Rédei and Q-transform towers, order-ideal polynomials, immanants,
alpha-permanents and fermionants, the matroid independent-set/spanning/reliability
families, and Frobenius group determinants. The fixed-rank unitary and
orthogonal constructions vary over every admissible prime power and field;
they are uniform families, not a finite list of numerical seeds.

Fourteen of the fifteen incoming summaries were reconciled with their full
source statements. The affine Coxeter summary already states its complete
scope. The corrections to the other summaries make the following distinctions
explicit:

- Generic function-field assertions require algebraically independent
  parameters. Prime powers, ranks, characteristic restrictions, normalization
  conventions and coefficient fields are now stated in the cards.
- Fixed-determinant Dickson and Hermitian unitary equations include their
  zero-parameter factorizations, exact constant fields and distinct-root
  automorphism groups. Their inseparable splitting extensions are not silently
  treated as separable Galois extensions. The one-root projective boundaries
  have trivial group and constants equal to the base field.
- Rédei and Q-transform finite-field towers start from a monic irreducible
  seed. Rédei branch seeds and inseparable indices have separate factor and
  group descriptions. The Q-transform criterion distinguishes characteristic
  two, the seed \(X\), and the odd-characteristic orbit conditions.
- Immanant summaries distinguish the identity-only split case, the
  two-letter matrix-factor exception, zero-identity spectral degrees and
  degree-zero units. Monomial immanants use their actual spectral degree,
  not automatically the matrix size.
- Alpha-permanent, alpha-determinant and fermionant conventions are displayed
  separately. Fixed nonzero spectral parameters use characteristic zero;
  the variable cycle-count or species residual has the stated symmetric group
  over every field. Empty, one-letter, zero-polynomial and forced linear
  parameter factors remain explicit.
- Matroid component factors use matroid ranks, with dual ranks for spanning
  and reliability residuals. Forced zero roots, original loop cancellation
  and unit cases do not add spurious splitting-field extensions.

The order-ideal, immanant, alpha-permanent and matroid cards highlight their
explicit native groups. Their proof notes also contain general rational-map
transfer results expressed through an inner group \(H_R\) and a constant
field \(C_R\). Those formulas require the inner map's monodromy as input;
they do not themselves evaluate it for every rational map. Accordingly,
those procedural extensions are retained in the proof notes without being
counted in the selected scope. The order-ideal title now refers to complete
factors and symmetric groups. The four source JSON definitions describe the
native polynomials, so their proved statuses remain appropriate.

All original incoming IDs and proof links are preserved. The source-synopsis
checks verified 23 proof routes and anchors and rendered 392 mathematical
expressions with strict KaTeX settings. This second pass reconciles the
selection with the source theorems and their stated coefficient fields; it
does not claim a new independent replay of every classical-omissions proof.
The edition's mathematical verification suite and the complete website build
are recorded by their separate checks.


## Third concurrent integration: stricter family curation

Upstream advanced again to
`50f809f820c61c54213dce70d1c6a295ca4e0a66`, with a stricter selection,
additional family applications, mathematical boundary corrections and a
family-first navigation revision. The semantic merge retains those changes
and the eight attachment-derived completion summaries. The resulting
selection has **161 scopes**:

\[
157\text{ incoming selections}+8\text{ attachment completions}
-4\text{ duplicates or previously excluded small scopes}=161.
\]

Equivalently, the previous local selection of 171 loses seventeen additional
summaries under the incoming curation and gains seven incoming summaries.
Those seven are the six complete cluster, torus-knot, simplicial-face,
edge-cover, hafnian and hyperpfaffian classifications, together with the
modular-polynomial card separated from the primitive elliptic-division card.
Their precise generic-line and coefficient-field assumptions remain visible.

The seventeen additional exclusions include the procedural Iliev–Xu group
summary, the secondary Perron-sixteen and restricted necklace/trinomial
ranges, narrower fixed-parameter bands, and cubic/quartic constructions.
Their full records, proofs and former result routes remain available.
Accepting the stricter overview policy does not change the mathematical
status of a complete theorem within one of those narrower scopes.

The four incoming cards not restored as separate highlights are:

- the normalized cyclic Laguerre card, already consolidated into the broader
  all-cyclic classification;
- the fixed-third big q-Jacobi card, already included in its combined family
  classification;
- the integer sparse-quartic and integer octic cards, already excluded from
  the first-glance selection as small-degree constructions.

The all-cyclic Laguerre card retains its complete degree-one binomial
boundary, rational twist formulas, exact factors and constants, and the old
normalized result ID as an active alias. The binomial-tree card now follows
the incoming narrower independent-root-potential synopsis; the proved
shifted-power and cyclic-cover classification remains on the family guide.
The little q-Jacobi card likewise follows the incoming two-independent-shape
scope rather than adding the separate one-shape result to the same summary.

The merge preserves the explicit windmill integer-square condition, the
independent-coordinate-power restriction for Hall–Littlewood, Jack and
Macdonald groups, and the standalone complete prime-degree Daubechies record.
It adopts the incoming Gould–Hopper quadratic-core character condition,
clearer coefficient fields and normalizations, separate elliptic and modular
root actions, and family-specific application links. The four new native
classical cards continue to exclude unevaluated arbitrary-inner-map groups
from their selected scope. Their zero, unit, seed and inseparable boundaries
remain explicit.

Retirement metadata is retained in both compatible source conventions:
29 edition retirement objects and 43 incoming family-owned former-result
objects have 26 identical IDs on the same owning families. Their union is
**46 distinct retired result IDs**. There are **three active result aliases**,
including the consolidated normalized Laguerre ID, and no retired ID overlaps
an active ID or active alias. The renderer normalizes and deduplicates both
retirement conventions while preserving the original routes.

The complete merged registry renders 2,497 expressions under strict KaTeX.
A separate application of all edition updates produced 787 catalogue records;
all 190 record references from the 161 highlights have both irreducibility
and Galois status Proved, with no missing or partial references. A narrower
theorem is not allowed to borrow the status of a broader partial record.
Full-page generation, canonical proof links, preservation checks and
deployment remain separate release checks.

## Local release checks at `8a672bd`

The merged edition builds successfully. Its generated organization audit
assigns all **787 records** and all proof notes, with no unassigned items.
It reports 283 family guides, 69 collections, 65 shared methods, 945 proof
chapters and 161 selected classifications. The 102 composite source notes
produce 453 preserved family or method sections. Compatibility routing has
145 distinct former routes and 1,604 routes in total.

The site checker validates **1,592 pages and 79,828 local links/assets**,
including citation keys, mathematical rendering and heading structure. The
53 general site tests and 52 serial catalogue, organization and completion
tests all pass: **105 tests, no failures and no skipped tests**. The latter
include all 46 retired-result IDs, collection aliases, source-interval
preservation, exact record accounting, strict selection eligibility, nested
family disclosures, search/reset behavior and the nine new proof notes.

The manuscript renderers, independent source-fidelity comparison, original
certificate hashes, eleven completion verification suites and the independent
mixed-character example also pass. The release workflow retains its separate
mathematical certificate jobs and exact-example gate; deployment additionally
checks the public pages against the built edition. The workflow's recorded
outcome, rather than a local build alone, determines publication success.


## Fourth concurrent integration: native algebra-norm classifications

The direct descendant `e6763039562a8a76bdee99dd7a38de41d0fa3c81`
retains the completion edition and adds three generic algebra-norm families,
four proof notes, and an all-characteristic extension of the central-immanant
and cycle-weighted spectral arguments. The separable associative-algebra
classification has unbounded algebra degrees and remains eligible for the
selection. The fixed native Albert cubic and octonion quadratic remain on
their family pages. The selected registry now contains **162 scopes**.

Three incoming summaries also included general rational-pullback formulas
whose inner arithmetic and geometric groups are input data. The first-glance
scope is restricted again to the explicit native classifications: central
immanants and their actual spectral degrees; fixed and variable cycle/species
parameters and sparse active-cycle components; and generic associative norms
and principal polynomials with their center-embedding root action. All
rational-transfer statements and their proof links remain on the family
pages. No source theorem or catalogue record was removed.

The immanant review checks the positive-characteristic argument separately
from the ordinary-character corollaries, which still require characteristic
zero. Generic polynomial indecomposability follows from the proper dimension
of every normalized composition locus. The critical-point incidence bounds
are taken in the full coefficient space before restricting to monic
polynomials. At a unique ordinary double root, Hensel factorization gives a
separable Eisenstein quadratic and hence transposition inertia, including
characteristic two. Primitive monodromy then gives the symmetric group.
This argument also handles degrees divisible by the characteristic.

The primary Geyer appendix in
[Jarden–Razon](https://www.cs.tau.ac.il/~jarden/Articles/paper74.pdf),
Definition 4.1 and Proposition 4.2, was checked directly: its global Morse
theorem requires tame poles. The supplied indecomposability argument is
therefore needed for the additional generic polynomial range. The native
spectral summaries keep algebraically independent matrix entries and use the
actual nonzero class-function support in positive characteristic.

The 162-card registry passes **2,520 strict KaTeX expression checks**. The
three revised scopes contain no unevaluated inner-map group as their selected
conclusion. The complete descendant build and publication remain covered by
the unchanged release workflow.
