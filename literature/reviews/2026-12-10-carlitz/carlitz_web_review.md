# Review of the converted Carlitz web chapters

**Date:** 10 December 2026.
**Scope:** source-to-web conversion integrity, rendered equation preservation, cross-references, figure normalization, mathematical scope, and attribution. Read-only review; no proof or manuscript file was edited.

## Verdict

**The conversion preserves the complete mathematical arguments. No missing equation, assumption, substantial proof paragraph, or altered theorem scope was found.** All source mathematics survives in the generated KaTeX pages. Two minor textual/navigation issues were identified; one was corrected in source during the review and awaits the final rebuild.

Reviewed source chapters:

- `repo/content/named-updates/2026-12-10-carlitz/carlitz-complete-irreducibility.html`
- `repo/content/named-updates/2026-12-10-carlitz/carlitz-complete-galois.html`

Reviewed generated pages:

- `repo/dist/named-polynomials/notes/carlitz-complete-irreducibility.html`
- `repo/dist/named-polynomials/notes/carlitz-complete-galois-groups.html`

## 1. Concrete issues identified

### A. Two legacy section-number references have no visible section number

The irreducibility chapter retains two references to `Section 4`, in the proof of the general two-layer criterion. The web headings are unnumbered, so the intended destination is less clear than it is in the PDF.

The correct target is:

```text
#carlitz-irr-proof-of-irreducibility
```

At the last source read, the references occurred in the paragraphs beginning:

- “Proof. The root construction and two-term calculation...” — “As in Section 4...”
- “We have shown that the only possible irreducible factor...” — “The coefficientwise descent argument in Section 4...”

Recommended correction: link these references to the named “Proof of irreducibility” section, preferably using that title instead of the old bare section number. No mathematical content changes.

### B. The denominator-bound example initially called Proposition 11 a corollary

The added example “Why the degree bound on the denominator is necessary” initially began “The corollary assumes...”, although the preceding statement is Proposition 11.

**Status during this review:** corrected in source to “The proposition assumes...”. The generated `dist` page still contained the previous wording at the last read. The final rebuild should propagate this already-applied correction.

Neither issue affects a theorem or proof. No additional mathematical repair was identified in the conversion.

## 2. Manuscript-to-source preservation

I parsed the original supplied LaTeX with Pandoc, omitted only the document abstract from the body comparison, and compared the ordered mathematical expressions with the source HTML. Equation tags and label commands were normalized solely to account for the new namespace prefixes.

| Chapter | Original body math expressions | Web-source expressions | Lost original expressions |
|---|---:|---:|---:|
| Irreducibility | 484 | 497 | 0 |
| Galois groups | 605 | 609 | 0, after the equivalent figure notation change |

The **ordered** expression comparison found no deletion or replacement in the irreducibility chapter. In the Galois chapter its sole replacement was the figure-caption notation

\[
\tau=1/\sigma\quad\longrightarrow\quad\tau=1/v(q).
\]

This is exactly equivalent because the proof defines `sigma=v(q)`.

The additional expressions belong to the explicit function-field scope notices, the denominator-bound counterexample, and bounded verification descriptions. They do not modify the original arguments.

I also compared the complete prose through the Pandoc abstract syntax trees, normalizing math nodes and cross-reference formatting. There was no deleted substantial paragraph. The only substantial replacement was the intentionally revised figure caption. The supplied proofs of the arithmetic lemma, both index-20 closures, the two-layer criterion and its corollaries, rational base change, signed kernel, residual quadratic, interval gluing, and all small cases remain present.

The two archived `.tex` files under `content/named-updates/2026-12-10-carlitz/source/` are byte-for-byte identical to their supplied counterparts. Their SHA-256 values are:

```text
carlitz_q_eulerian_irreducibility.tex
fdcd62b6a654018892efaebc9b2372f04dfdfd5b3e5a6fda3723548b304fd781

carlitz_q_eulerian_galois_groups.tex
61d2dbdd4929737f4e0cc759a0fcc67e58e3aea9319f8160e38e0db9c6bea1c0
```

## 3. Source-to-rendered mathematical preservation

The generated pages were inspected through their actual KaTeX MathML annotations, whose TeX payloads allow a direct comparison with the source expressions.

| Check | Irreducibility | Galois |
|---|---:|---:|
| Source math expressions | 497 | 609 |
| Rendered math annotations | 499 | 609 |
| Source expressions missing from rendering | 0 | 0 |
| KaTeX error elements | 0 | 0 |
| Duplicate HTML IDs | 0 | 0 |
| Broken same-page anchors | 0 | 0 |
| Missing relative-link destinations | 0 | 0 |
| Raw less-than characters inside source math | 0 | 0 |
| Unescaped ampersands inside source math | 0 | 0 |

The irreducibility page has two additional rendered expressions in its surrounding page material; every proof-source expression is represented.

There are **18** equation tags `CI.1` through `CI.18` and **57** Galois equation tags using the `I.`, `II.`, and `III.` prefixes. These avoid the repeated numbering of the separate manuscript parts. Every checked equation reference points to the correct numbered target, and every Galois prose reference using one of those prefixes has a corresponding tag. No unresolved `\ref`, `\eqref`, `\label`, or `\cite` command remains in the source HTML.

The equation and text payloads show no loss caused by HTML parsing of inequalities or aligned equations.

## 4. Figure normalization and geometry

The embedded SVG explicitly labels its parameters as

\[
n=12,\qquad p=11,\qquad r=1,\qquad m=5.
\]

The horizontal axis is `tau=1/v(q)` with `v(11)=1`; the vertical axis is the **normalized** valuation `v(z)/v(q)`. Consequently the four stationary values are `2,3,4,5` and the moving value is `1+tau`. These agree with formula (III.B.3).

I checked the SVG path and marker coordinates against its tick positions. The four crossing markers are at `tau=1,2,3,4` and normalized heights `2,3,4,5`. The moving line passes through each marker, and each horizontal path is at its stated normalized height. The title, description, legend, caption, and axis labeling consistently use this normalization. There is no confusion between raw valuation `r sigma+1` and normalized valuation `r+1/sigma`.

The SVG is embedded with a responsive view box, an accessible title, and an accessible description. All its internal IDs are unique on the generated page.

## 5. Scope and attribution improvements

The new overview correctly limits the main theorem to **indeterminate** `q` and explicitly says that individual numerical specializations require separate analysis. It retains the even-index forced factor and the natural opposite/reciprocal-pair action. It does not transfer the generic irreducibility assertion to the classical specialization `q=1`.

The rational base-change result retains all of its assumptions: `q=cs^r/B(s)`, `r>=1`, `c B(0)!=0`, and `deg B<=r`. The added counterexample lies explicitly outside the denominator-degree hypothesis. Its algebraic identity is correct:

\[
q=\frac{8s}{3-4s-4s^2}
\quad\Longrightarrow\quad
q^2+q+1=\left(\frac{3+4s^2}{3-4s-4s^2}\right)^2.
\]

The historical wording was improved appropriately:

- Reiffenstein is described as a modern statement of the classical Hermite–Biehler theorem.
- Micchelli–Sharma retain the precise root-location credit.
- Tzimbalario's equally spaced case is explicitly attributed **through Micchelli–Sharma**, with a clear statement that the original proof was not independently inspected in this review.
- The chapters identify the supplied construction and exposition with Khai-Hoan Nguyen-Dang, describe the Atlas proof as unrefereed and independently reviewed, and make no unrestricted priority claim.
- Bounded computational checks are distinguished from the unbounded arithmetic and analytic arguments. The independent Galois checker's displayed counts match its saved exact results.

The primary-source roles have not been expanded beyond what the audited proofs support.

## Conclusion for integration

The full web chapters retain the supplied mathematical content and the useful review additions. After resolving the two legacy section references and rebuilding to propagate the already-fixed proposition wording, this review has no remaining conversion-integrity objection.

## Final rebuild resolution

**Verified after the rebuild producing both pages at 02:17:43 UTC on 10 December 2026. Both identified issues are resolved in the generated pages.** The two old `Section 4` references now link to `#carlitz-irr-proof-of-irreducibility` with the visible text “the irreducibility proof.” The denominator-bound example now begins “The proposition assumes...”. Neither old wording remains in the rendered chapter.

I also repeated the math check after the Pandoc wrapper cleanup. This check compared each expression together with its **display-versus-inline status**, rather than comparing TeX strings alone:

| Final rendered check | Irreducibility | Galois |
|---|---:|---:|
| Source expressions | 497 | 609 |
| Rendered expressions | 499 | 609 |
| Source display equations | 77 | 86 |
| Rendered display equations | 77 | 86 |
| Missing expression or incorrect display status | 0 | 0 |
| `named-equation` anchors | 18 | 57 |
| Anchors without exactly one associated rendered equation | 0 | 0 |
| KaTeX errors | 0 | 0 |
| Duplicate IDs | 0 | 0 |
| Broken same-page anchors | 0 | 0 |
| Legacy Pandoc `math inline`/`math display` wrappers | 0 | 0 |

The renamed equation wrappers preserve every equation ID and its rendered display. The two added proof-section links and the corresponding navigation link all resolve. Removing the redundant Pandoc math wrappers did not remove mathematics, change display mode, or break equation references.

**Final status: no outstanding conversion-integrity issue from this review.**
