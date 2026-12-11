# Completed-family website review · 11 December 2026

This follow-up reviews the integration and presentation of the five revised
manuscripts published at commit
[9a5ce068](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/commit/9a5ce068034fc02d11ca88ac07dc107479cc2aa0).
Their mathematical review and exact finite certificates remain the basis of the
proved scopes. This update corrects navigation, summary coverage and reproduction
instructions; it introduces no new theorem or expanded parameter range.

## Catalogue and entry points

The prominent results overview omitted all nine newly added scoped records.
It now lists eight under complete subfamilies: four Gould–Hopper ranges, two
third-derivative ranges and two Bateman tower collections. The ninth record,
universal fixed-sign Gould–Hopper irreducibility, appears under partial results
because its unrestricted Galois classification remains partial.

The curated overview therefore has **37 whole-family entries, 45 complete
subfamily entries and 23 partial entries**. These are selected contribution
records, not a count of distinct polynomial families. The complete catalogue
still contains **527 scoped records**.

The proof directory, contribution register and review page now begin with
direct links to the five current reports: 19 Gould–Hopper pages, seven
third-derivative pages and three Bateman pages. Earlier Gould–Hopper and
geometric-derivative entry points now link to the current scopes. The
Gould–Hopper method-review row retains its classical attribution and adds a
link to the complete report.

The three Bateman notes have mutual companion navigation, and the successor
note's bibliography links directly to the binary theorem it uses. The four
third-derivative appendices are designated Appendix A–D consistently in their
navigation and headings.

## Scope and attribution

The fixed-sign Gould–Hopper catalogue entry now expressly identifies the
diagonal geometric group as the group of the **generic pencil**. The fixed
arithmetic-rule chapter specifies that the remaining large-order core problem
concerns the **Galois group**, avoiding ambiguity with universal core
irreducibility.

The folded-cubic and folded-quartic overview label now includes both fixed
signs. The exact-conductor regions, full-group regions, quadratic exceptions,
third-derivative sextic exception and even-square alternating cases retain
their existing hypotheses. The Bateman obstruction remains a statement about
local factors, with no inference of rational reducibility.

All self-reference authors in the completed-family metadata are
**Khai-Hoan Nguyen-Dang**. The website name is retained as a publication title.
There is no “Unrefereed” descriptor on these checked reports. The bibliography
contains 484 records and no record uses the website name as its author.

Two primary sources were reopened for the attribution and scope check:

- [Bullock–Davis, *Strong coprimality and strong irreducibility of Alexander
  polynomials*, Corollary 4.2](https://arxiv.org/pdf/1105.2590), the cited
  strong-irreducibility criterion.
- [Unger, *Fast detection of giant permutation groups*, Theorem 3](https://arxiv.org/pdf/1905.09431),
  the cited collection of cycle and fixed-point conditions, with its classical
  attributions.

The existing source credits and hypotheses are retained.

## Reproduction and rendering

The Gould–Hopper verification page distinguishes the supplied manuscript package
from the public repository. It now gives the repository runner command, which
checks hashes and restores the two compressed ledgers before executing the nine
new verifiers. Earlier checks link to the selected- and continuation-family
guides. The standalone TeX compilation instruction is explicitly scoped to the
manuscript package.

The third-derivative irreducibility appendix links to its actual inherited
verification collection. The Bateman local-obstruction note gives the runner's
exact target command. No certificate input or verifier program was modified.

These adaptations are declared in the manuscript renderer, with exactly-one
source-passage guards. All 29 proof fragments reproduce from the prior edition
using those declared adaptations and the corrected appendix designations.
All **2,165 mathematical expressions in the nine edited proof fragments** are
unchanged, and every existing anchor is retained. The rendered anchor inventory
agrees with all 29 pages.

## Local validation and publication

After the final build completed:

- **npm run build** produced 76 articles, 12 subject hubs, 484 references,
  120 questions, 20 diagrams, 527 catalogue records and 186 proof chapters.
- **npm run check** verified **292 HTML pages**, **24,165 local links and
  assets**, citation keys, sharing metadata, author metadata and rendered
  mathematics. It also counted 10,825 external URL references; this is not a
  claim that every external URL was fetched.
- **node --test scripts/*.test.mjs** passed **all 57 tests**.
- The final contribution overview and report panels were inspected in the
  generated HTML, and **git diff --check** passed.

Publication continues to require every existing CI proof gate, including the
fourteen completed-family programs. The Pages workflow also checks the
deployed pages against the build and verifies the withdrawn source paths.
The website's rendered-page and display-asset publication boundary is unchanged.
