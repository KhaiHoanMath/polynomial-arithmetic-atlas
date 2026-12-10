# Generated-site consistency audit: Carlitz completion

Scope: the generated `repo/dist` edition containing the two new Carlitz chapters, inspected before the parent agent's subsequent editorial corrections. This is a presentation, scope, link, and count audit; the new Carlitz proofs themselves have separate mathematical reviews.

## Verdict

The **current catalogue article and both new chapters agree on the all-index generic result**. The catalogue has the correct coefficient fields, complete factorization statement, arithmetic and geometric groups, and separation from numerical specializations and the Shareshian–Wachs families.

Three older passages should receive explicit updates. They do not make a false new mathematical assertion, but their descriptions of the available Carlitz conclusions can be mistaken for the present state of the atlas. The first two should be corrected in place; the third belongs to an explicitly dated historical table and needs a brief update note.

No changes to the Shareshian–Wachs or ordinary `q=1` theorem ranges are recommended. No repository file was edited in this audit.

## Method and coverage

All **226 generated HTML pages** were scanned using an HTML DOM parser. Scripts, style elements, page-head metadata, and `noscript` elements were excluded from the readable-text extraction. Each rendered KaTeX expression was replaced by its single TeX annotation for analysis, preventing the visual and accessibility copies from being counted twice.

The scan collected paragraphs, list entries, headings, captions, and table cells mentioning Carlitz, Shareshian–Wachs, or the former bound 420. The relevant review rows were also inspected as whole table rows, with their preceding headings and ancestor IDs. Unrelated occurrences of the number 420 in coefficients, equations, or other polynomial families were not classified as Carlitz statements.

The intermediate extraction and link inventory preceded the final corrections recorded below.

## 1. Current catalogue record: consistent

Location: `dist/named-polynomials.html#item-carlitz-q-eulerian-polynomials`.

| Item | Observed value | Assessment |
|---|---|---|
| Definition | `C_n(T;q) = sum q^maj(pi) T^des(pi)`, `n >= 3`, `m=floor((n-1)/2)` | Correctly fixes the Carlitz descent–major-index normalization |
| Field | `Q(q)` and `Qbar(q)`, with `q` an indeterminate | Correct generic scope; no numerical-parameter assertion |
| Irreducibility status | `Proved` | The text applies it to the indicated residual and gives the complete even-index factorization |
| Galois status | `Proved` | Both arithmetic and geometric groups are stated |
| Review status | `Proof audited` | The new review text is present rather than the old carried-forward review |
| Root action | `C_2 wr S_m`, on the pairs `T <-> q^(-n)/T` | Specifies the actual paired-root action |
| Even index | Remove the factor `1+q^(n/2)T` | Prevents an incorrect claim that the full even-index polynomial is irreducible |
| Constant field | `Q` | Agrees with the equality of arithmetic and geometric groups |
| Search data | All-index absolute irreducibility and full generic group | Contains no obsolete `n <= 420` limitation |

The note explicitly says that numerical specializations remain separate, gives the counterexample `R_3(T,-1)=1-T^2`, and retains the separate scopes of the ordinary `q=1` and Shareshian–Wachs families. This is the right distinction: the two different generic q-Eulerian families agree at the ordinary specialization without being the same polynomial over `Q(q)`.

The current attribution describes an unrefereed complete Atlas proof and credits its classical inputs at their point of use. It does not claim that Carlitz, Foata, or the older specialization theorem already proved the new all-index conclusion. The detailed references and the fresh proof-review paragraph are present.

The short references inherited above the detailed references still include Foata and Sharma–Straus. They are not accompanied by an obsolete finite-only claim. The detailed references and links to both new proofs make the new provenance clear. No separate stale catalogue provenance row was found.

## 2. The three older passages requiring a surgical update

### A. Older Carlitz specialization paragraph in the combinatorial chapter

Generated page: `named-polynomials/notes/combinatorial.html`.

Stable container: `#proof-combinatorial`.

Nearest preceding heading:

`#proof-combinatorial--eulerian-quasisymmetric-functions-before-and-after-specialization`

Unique paragraph prefix: **“The distinct Carlitz polynomial”**.

Its final mathematical sentence currently reads, after normalizing the rendered mathematics:

> After its removal the signed upper bound again agrees with the q=1 group throughout 3≤n≤420.

The preceding part of this paragraph establishes the correct reciprocal symmetry and the forced even-index root. These deductions remain useful. The finite-range conclusion is also true, but the paragraph is not locally labeled as an earlier route and gives no immediate indication that generic Carlitz groups are now settled in every index.

**Recommended treatment:** preserve the finite-specialization assertion and label it explicitly as the earlier specialization argument. Immediately add the current generic conclusion and links to the two complete chapters. State that the old `q=1` scope is unchanged. Do not replace 420 by infinity in the sentence about the ordinary specialization.

Source fragment carrying this paragraph: `publication/named-polynomials/notes/combinatorial/002.html`. A build-time replacement can select the unique paragraph prefix and the stable containing section without editing the inherited mathematical fragments wholesale.

### B. Current methods-assessment row

Generated page: `named-polynomials/review.html`.

Section: `#review-of-method-contributions`; subsection `#method-review-families`.

Table: `.method-table`, inside `details.method-review-details`.

The exact first cell is:

> 7. Carlitz q-Eulerian polynomials

The exact second cell is:

> Explicit width-one Newton edges give rational Laurent expansions and equality of the arithmetic and geometric groups.

The third cell contains the exact stale assessment:

> These calculations do not themselves settle unrestricted generic irreducibility.

This row is in a current methods-assessment section, rather than the later “Earlier recorded verification” section. The statement is defensible if interpreted narrowly as referring only to the old Laurent-series calculation, but it no longer describes the present Carlitz contribution completely.

**Recommended treatment:** replace the second and third cells to distinguish the earlier regularity calculation from the new complete proofs. The new description should mention the two coefficient layers and integrality obstruction for irreducibility, and the independent pair interchanges plus coherent orbit labels for the full group. It should link directly to the complete chapters and retain the conventional attribution of Newton, Hensel, and local-covering tools. This update must name Carlitz specifically and must not assert the same completion for other q-Eulerian normalizations.

Source: `publication/named-polynomials/review/001.html`. The entire `<tr>` is uniquely selectable by the exact first-cell text; it has no individual row ID.

### C. Dated research-additions row

Generated page: `named-polynomials/review.html`.

Heading: `#research-additions-7-december-2026`.

The first cell links with exact text:

> Carlitz and Shareshian–Wachs

Its target is:

`notes/combinatorial.html#proof-combinatorial--local-expansions-and-constant-fields-of-generic-q-eulerian-families`

The second cell currently says:

> Rational Laurent expansions and equality of arithmetic/geometric Carlitz groups at every index; exact Chebyshev collision limits for the other two families

The final cell is exactly:

> The full-group and irreducibility bounds retain their stated ranges

**Classification:** this is already under an explicitly historical date, so it is a preserved earlier result rather than a current theorem error. Its shared final-cell wording is nevertheless easy to misread after the new completion.

**Recommended treatment:** retain the historical description, but append a short update explaining that Carlitz now has complete all-index generic irreducibility and groups, with the new links. Explicitly state that the Shareshian–Wachs ranges remain those displayed in their own records. This avoids making a shared group claim across distinct normalizations.

Source: `publication/named-polynomials/review/001.html`. The row has class `even` but no individual ID; the exact first-cell link text and target identify it uniquely.

## 3. Correctly preserved weaker statements

The following should remain unchanged:

- The all-index rational Laurent expansions and constant-field deduction in the older combinatorial note. These are valid structural facts used by the new development, even though they alone do not prove the full generic theorem.
- The Shareshian–Wachs q-Eulerian catalogue record: partial statuses; residual irreducibility through 420 and its recorded prime-index extensions; full signed group through 420; reciprocal upper bound at other ranks.
- The Shareshian–Wachs q-derangement record: partial statuses; units at indices 2 and 3; the stated finite and prime-index irreducibility ranges; finite full-group range through 420.
- The ordinary Eulerian specialization `q=1`. The new irreducibility chapter explicitly identifies it as a separate question and uses only the separately justified index-20 specialization in its proof. The new group chapter's small-index ordinary specializations are likewise local proof inputs, not a claim of an all-index ordinary theorem.
- Other 420-bounded results in the guide or catalogue, including older Narayana/Gauss–Lobatto discussion. They are outside this Carlitz consistency update and should not be changed by a broad text replacement.

The defining distinction remains clear in the rendered records:

| Family | Enumerator | Pairing/scope relevant here |
|---|---|---|
| Carlitz | `sum T^des q^maj` | `T <-> q^(-n)/T`; generic all-index completion |
| Shareshian–Wachs | `sum T^exc q^(maj-exc)` | Its own reciprocal normalization and recorded ranges |
| Ordinary Eulerian | Set `q=1` | A numerical specialization whose arithmetic conclusions require their own proof |

In particular, the new Carlitz theorem cannot be transferred to the other two rows merely because their specializations agree at `q=1`.

## 4. Other visible uses of the name Carlitz

The remaining mentions concern different mathematics or are navigation/bibliography labels:

- Bernoulli/Euler irreducibility and the 1952 Carlitz criterion, including the related article, question page, and bibliography;
- Al-Salam–Carlitz I and II;
- Carlitz cyclotomic and Drinfeld-module polynomials in characteristic p;
- Brawley–Carlitz composed sums and products;
- Carlitz's relation between Touchard/Bateman polynomial normalizations;
- citations to classical Schur–Carlitz arguments in the Bateman material.

None of these denotes the descent–major-index Carlitz q-Eulerian family. None should receive a blanket all-index update from this theorem.

The contributions, proofs, sources, and review pages all contain the two newly appended completion cards. Their all-index generic wording is consistent with the current catalogue. The proofs index lists the new chapters as **119 and 120**.

## 5. Links, anchors, rendering, and counts

All **67 local links** checked across the Carlitz catalogue article and the main content of both new proof chapters resolve to an existing local file and, when supplied, an existing anchor. This includes all six new catalogue proof anchors, the two retained older proof anchors, the chapter cross-links, and the links back to the catalogue.

Both new proof pages have:

- no duplicate IDs;
- no `katex-error` elements;
- the expected theorem definitions and index range;
- valid links to each other and to their catalogue record.

The numerical presentation is consistent with the DOM and generated files:

| Count | Actual | Displayed/current result |
|---|---:|---|
| Catalogue articles | 501 | 501 scoped entries |
| Unique catalogue IDs | 501 | No duplicated Carlitz record |
| Named proof chapter files | 120 | 120 proof chapters; proof index 120 |
| Generated HTML pages | 226 | Matches this build's page inventory |

The catalogue's current status totals are:

| Status | Irreducibility | Galois group |
|---|---:|---:|
| Proved | 418 | 393 |
| Partial | 60 | 93 |
| Open | 16 | 9 |
| Claimed | 7 | 2 |
| Not applicable | 0 | 1 |
| Not determined | 0 | 3 |
| **Total** | **501** | **501** |

The all-index Carlitz update changes the classification of an existing entry; it does not create a duplicate catalogue family. Its two new proof chapters account for the chapter additions.

## Recommended final verification after the editorial replacements

After the parent agent rebuilds, check the three target passages in place and confirm that their new all-index statements explicitly concern generic Carlitz only. Preserve the old finite specialization sentence with its historical label, preserve both Shareshian–Wachs records and all `q=1` ranges, and rerun the small local anchor/count check if the new explanatory links introduce new targets. No large mathematical certificate replay is needed for these wording changes.

## Resolution after the final rebuild

**All three findings above are resolved in the rebuilt `dist` edition.** This recheck inspected the regenerated DOM, not just the replacement code. The rebuilt catalogue file had modification time `2026-12-10 02:17:42 UTC`.

1. The combinatorial paragraph now explicitly says “In the earlier finite specialization comparison” before retaining the original `q=1`, `3 <= n <= 420` assertion. Its immediately following paragraph is headed **Current generic theorem** and states absolute irreducibility and the full arithmetic/geometric wreath product for every `n >= 3`, with links to both complete proofs. It separately preserves the ordinary and Shareshian–Wachs scopes.
2. The methods-assessment row now describes the two coefficient layers, all-index integrality obstruction, independent pair flips, and coherent block labels. It links to both complete proofs and credits the classical inputs. The obsolete assessment sentence is absent.
3. The dated research-additions row now identifies itself as recording the earlier local-expansion result and points to the new all-index Carlitz proof. It explicitly retains the separate bounds of the two Shareshian–Wachs families.

The current Carlitz article remains **Proved / Proved / Proof audited**. Neither its visible text nor its `data-search` text contains `420`; the search text states the all-index generic completion. Both Shareshian–Wachs records remain **Partial / Partial**, with their original ranges through 420. The six local links in the revised paragraph and table rows resolve. The rebuilt counts remain **501 entries and 120 proof chapters**.

No repository changes were made by this auditing agent. No outstanding Carlitz presentation inconsistency remains among the targets and search fields checked here.
