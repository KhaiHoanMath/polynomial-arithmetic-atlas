# Family edition and publication review · 13 December 2026

This edition reviews the three supplied archives, integrates their exact
parameter scopes, and changes the catalogue from a long succession of expanded
records to a subject and family browser. The mathematical comparison is against
commit `28b405798c46c0d9781b30aacadc05e4d4adab0f`.

The detailed proof reviews are [Complete families](2026-12-13-complete-families.md)
and [Galois Volume III](2026-12-13-galois-iii.md). Their verification guides are
[the complete-family suite](../../scripts/complete_families_20261213/README.md)
and [the Galois III suite](../../scripts/galois_iii/README.md).

## Inputs and preservation

| Uploaded archive | SHA-256 |
| --- | --- |
| `atlas_complete_families_sources_2026-12-13(1).zip` | `abe64c2d106d57bc52208f369d8427b98dece38aa59bb64bb01350a7c69f1f05` |
| `atlas_complete_families_round2_sources_2026-12-13(1).zip` | `3b4bcb527b0bd64274899cc3cdde9aaebba055e0513fa91f6fd19f2121afde90` |
| `Galois_III_sources(2).zip` | `dbdca68d9d022219d969b1b414e15952f661fd41a65635ede3d4825b8e50cba1` |

The two complete-family archives supply 22 separately presented proof chapters
and 17 new catalogue scopes. Galois III supplies 15 chapters, eight new scopes,
and updates to six existing records. All 689 prior record identifiers remain.
The resulting catalogue has **714 scoped records**; these are not 714 distinct
polynomial families. The source manifest from the second archive contains 22
results. Its scope map also identifies the weighted structural supplement,
the earlier quintic theorem and the Meixner–Pollaczek affine consequence.

Original retained TeX and certificate bytes have separate checksum manifests.
Editorial corrections are made by reproducible preparation scripts. Finite
verifiers run in temporary copies, so a generator cannot replace the input of
a later independent replay. Existing proof URLs and section anchors retain
their routes into the family organization.

## Reading the catalogue

The main browser has **11 subjects, 88 family or method headings and 714
compact scope records**. Its three levels are mathematical subject, related
family or family collection, and a record showing both mathematical statuses.
Opening the record gives its definition, coefficient field, exact conclusions,
exceptions and proof links. The family directory and the new-results view use
the same subject names. A family guide remains the canonical destination for
the complete set of its scopes and proofs.

Search reveals matching subject and family panels. Counts respond to the
filters. A direct link opens its containing panels and clears incompatible
filters. Native disclosure controls retain access without JavaScript. Mobile
layouts stack status badges and controls and allow wide formulas to scroll.

The result selection has **150 results in 103 family panels across nine
mathematical subjects**. The complete organization contains 248 family guides,
59 related-family collections, 54 shared method guides and 863 proof notes.
The existing 96 composite notes retain their 447 separated family/method
notes; this edition adds 37 further separately prepared notes. Eligibility is based on a complete answer to a stated
question over a whole family or a substantial uniform range. A complete
irreducibility theorem can qualify even if a separate Galois question remains
undetermined; its group column must say so. Partial bounds, isolated examples,
small fixed indices and finite seed lists are not promoted by a `Proved` label.

The twelve new selected complete-family results cover weighted prime steps,
Meixner shifts, the Meixner–Pollaczek consequence, Wilson powers and Morse
substitutions, the continuous dual Hahn sum lines and positive powers, and
five positive-base basic hypergeometric families. The uniform-matroid power
classification is added; the existing winding-five Jones result is expanded
to every coprime partner. Small Carlitz indices, the seven prime-leading seeds,
Stern offset eleven and Perron coefficient eight remain accessible in their
family guides without individual highlight cards.

The older odd-degree-trinomial highlight now leads with the prime-power levels
having a complete irreducibility decision. Its general power-transfer theorem
remains in the proof, with the seed-group assumptions preserved.

## Principal mathematical distinctions

| Family | Reviewed conclusion and retained boundary |
| --- | --- |
| Signed weighted divisors | All odd prime steps and coprime signed squarefree weights under every coordinate power; the group formula retains the seed discriminant and every relevant quadratic conductor. It does not assert that every negative-weight seed has symmetric group. |
| Meixner | Positive shape, all nonexceptional complex shifts and both parameter conventions give full wreath groups. Distinguished shifts have their own exact ranges. Six integral shapes have a complete separate classification, including the direct degree-one factorization. |
| Meixner–Pollaczek | The affine consequence is over the stated complex function field, with the angular coordinate transcendental. No rational arithmetic conclusion is inferred merely from a change involving `i`. |
| Continuous dual Hahn | Fifty-six entire rational sum lines, plus a denominator-restricted sum-two line, retain their exact split quadratic. Positive-shape power conclusions use those solved seed ranges. |
| Wilson | Every positive fixed pair is covered by the power theorem. Fixed Morse and nonreal-critical-value substitutions retain their distinct hypotheses; parameter powers are asserted only in their stated ranges. |
| Basic hypergeometric families | Wall, q-Charlier, q-Laguerre, little q-Jacobi and q-Hahn retain their base, shape and shift inequalities. Both coordinate and parameter powers, arithmetic semilinear actions and constants are explicit. Earlier wider translated-power formulas remain. |
| Uniform-matroid Tutte | Coordinate powers distinguish corank at least two, corank one, and the rank-one binomial boundary. The prior all-size seed attribution to Noel is retained. |
| Jones winding five | Even and odd coprime partners have complete actions, including exact integer square tests. The broader all-winding problem remains partial. |
| Other arithmetic scopes | Perron coefficient eight, Yamamura degrees `3 p^e`, Carlitz indices three and four, seven prime-leading shapes and Stern offset eleven have their own exact ranges. Their unrestricted parent records are not upgraded beyond what is proved. |

Here a function-field theorem does not assert the same group after every
numerical specialization. An alternating/symmetric discriminant test is an
exact determination for each input, without a further claim that one branch
never occurs.

## Corrections made during review

- The continuous dual Hahn positive-shape summary no longer says that all 57
  balanced rational sum lines are covered. It explicitly retains the
  denominator condition on the sum-two line; the denominator is that of `a`
  in lowest terms, equivalently that of `c` when `a+c=2`.
- The Wilson Morse summary quantifies the independent parameter powers and
  their function fields. Its arbitrary-polynomial extension uses `G(X)+h`
  with an independent translation; it is not a rational-map assertion.
- Splitting the positive-q notes exposed ambiguous equation and theorem
  numbers. These now link by descriptive text to the shared arithmetic,
  local-cluster and private-valuation statements.
- A nested inline delimiter in a displayed Meixner formula is rendered as
  equivalent separate text and mathematics. The original TeX is preserved.
- A final source comparison caught Pandoc treating the leading bracketed
  field degree in the quintic Kummer calculation as an optional argument.
  The complete expression is restored. A source-to-display guard checks all
  six leading-bracket degree expressions in the new edition.
- The odd-prime factor-constant identity has the required sign
  `((−1)^r b)^ell=a^r`. The Carlitz III cycle typo and Carlitz IV primitive
  coordinate notation are corrected.
- The Stern offset-eleven linear boundary uses the binomial correction at
  `8 | u`. The norm relation `6 | u` applies only to the nonlinear range.
- The Yamamura summary now says **odd powers of a prime**, as in Theorem 1
  of Cullinan–Gajek-Leonard, rather than the broader phrase “odd prime
  powers.” Its citation uses the published title, *On the Discriminants of
  Truncated Logarithmic Polynomials*. The separate `3 p^e` result keeps
  `p != 3`; no general square-prime-power conclusion is inferred.
- Existing full uniform-matroid, all-thickness bundled-cycle, multinacci and
  small Perron-coefficient conclusions are not counted again as newly solved
  problems. The stronger prior bundled-cycle range includes even thickness.

The previously recorded cyclic cubic in Laishram's printed Laguerre statement
remains an explicit source correction. This edition does not present that
already-recorded correction as a new discovery. Kummer citations distinguish
Sharifi's Proposition 2.5.10 from Theorem 2.5.13 and Remark 2.5.14.

## Follow-up review of all 150 highlights

The follow-up review compared every highlight with its linked theorem's
parameter range, coefficient field, exceptions and stated Galois conclusion.
The even–odd q-Lommel, free-shape Gegenbauer and free-order Lommel summaries now
state their characteristic-zero function fields explicitly. Their proofs and
group formulas are unchanged.

Additional reading concentrated on the uniform Fano and Heron arguments, the
all-coefficient geometric-sum classification, the all-level elliptic image
argument, and the positive-shape and coordinate-power extensions. The review
distinguishes a complete factorization theorem from a complete group formula;
explicit square-class, cube-class and trace tests are not described as universal
maximal-group theorems. Generic function-field statements are not asserted for
every numerical specialization. Kaneko–Zagier, the base Legendre results and
period-three multiplier irreducibility retain their cited preprint or published
attribution. This is a statement-and-proof review, not a formal verification of
every argument in the Atlas or a historical-priority certification.

## Verification and limits

The complete-family audit replayed thirteen targets, including all thirteen
continuous dual Hahn universal discriminant certificates and all three Meixner
integer-shape certificates. Its optional numerical Meixner checks are labeled
diagnostics. Galois III replayed thirteen new targets. The retained odd-Jones
bridge was also replayed for all 398 indices from 3 through 400, using 1,852
modular factors; the maximum witness prime was 151.

These computations establish the stated finite inputs, identities and
universal polynomial certificates. The unbounded theorems additionally use
the written arguments and their cited mathematical inputs. Historical complete
number-field enumerations remain external dependencies; their exhaustive
searches were not rerun. Noel's current author listing was checked, but the
direct Zenodo PDF was unavailable, so a fresh reading of that PDF is not
claimed.

Both publication and validation have required jobs for the two new suites.
Existing mathematical gates remain. Website validation covers strict math
rendering, internal destinations, citations, preservation of split proof text,
record ownership, filters, disclosure behavior and deep links. Deployment
retains the rendered-HTML and display-asset policy; manuscript and certificate
downloads are not added to the public website.

The repository [verification guide](../../docs/verification.md) gives all
commands. Detailed per-target outputs, package versions, source hashes and
primary-source locators are retained beside the two mathematical suites.
