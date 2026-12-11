# Further-family integration review — 11 December 2026

## Scope and outcome

The two further reports were checked against the repository state at
`b6e665284b3469ce97157293b7b6e0a355a218b3`, the four newly supplied attachments,
the exact recovered source packages, and the primary literature specified
below. The web edition adds 45 complete proof chapters, 53 scoped catalogue
records and extensions to 33 existing records. It contains 593 scoped records,
266 proof chapters and 372 HTML pages. A scoped record is a particular field,
normalization and parameter range; these counts are not counts of distinct
named polynomial families or historically new theorems.

The review found no blocking gap in the submitted statements within their
explicit scopes. It combined independent readings of the mathematical
arguments, primary-source checks, complete finite-certificate replay, exact
identity diagnostics and a source-to-web transcription comparison. The
infinite arguments remain written mathematical proofs; the programs check
their stated finite inputs and identities, rather than supplying a formal
proof-assistant verification.

The two entry points are the
[composition report](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/further-composition-families.html)
and the
[arithmetic report](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/further-arithmetic-families.html).

## Source provenance

The referenced archives were recovered even though the new attachments
contained their summaries and standalone manuscripts rather than the ZIP
files themselves. Every one of their 67 and 79 checksum entries passed. The
standalone TeX files within the archives match the uploaded reports byte for
byte. The [source manifest](../manuscripts/2026-12-11-further/source-manifest.json)
retains the archive and manuscript hashes.

All 60 program and certificate inputs needed by the twelve replay targets are
preserved unchanged, with deterministic compression for the larger JSON
ledgers. Their original and stored hashes, lengths and member paths are in the
[input manifest](../../scripts/further_families/input-manifest.json). The runner
checks the entire inventory, bounds decompression, restores the original
layout in a temporary directory and rejects disabled assertions. Generated
records must match the supplied records byte for byte.

The arithmetic report was compiled directly from the exact uploaded standalone
TeX to regenerate its 132 reference labels. The web edition preserves source
numbers, including the otherwise unlabelled shared-counter statements.
Original source files are unchanged; all web adaptations are explicit in the
[renderer](../../scripts/render-further-family-manuscripts.py).

## Mathematical distinctions preserved

### Composition theorems

The 23-family rational-composition index has exactly nine classical families,
eleven basic hypergeometric families allowing every fixed nonzero base that
is not a root of unity, and three whose present proof requires transcendental
`q`. The other listed parameters remain algebraically independent. The fixed
nonconstant rational map has coefficients independent of them, and is substituted into
the stated polynomial or spectral coordinate. Denominator clearing gives the
exact degree `n max(deg U,deg V)`.

Fixed-cutoff Hahn and q-Hahn permit the stated rational substitutions, including
the endpoint `n=N`, while their two shape parameters remain independent. The
three-Newton-bases argument checks geometric irreducibility, constant fibers
including infinity, primitive content and exact degree.

Fixed-shape Meixner and fixed-cutoff Krawtchouk have a polynomial-composition
theorem. They are not silently included in a fixed-cutoff rational-composition
assertion. An independent degree-two counterexample is included as a preserved
[web supplement](../manuscripts/2026-12-11-further/krawtchouk-rational-boundary.html):

\[
Q_2(Y;p;-2)=Y^2-(1+2p)Y+2p^2,
\]
\[
(1+X^2)^2Q_2\!\left(\frac2{1+X^2};p;-2\right)
=2\bigl((1+X^2)p-1-X\bigr)\bigl((1+X^2)p-1+X\bigr).
\]

Charlier polynomial compositions are irreducible at degree one and at every
degree at least three. At degree two, the exact square obstruction is taken
in the stated constant field: `G=2X²` splits over `C(A)` but remains irreducible
over `Q(A)`. Laguerre has the analogous obstruction that `4G+1` is a square.
The signed-Hermite input, monodromy argument and infinity ramification are
separately justified. Coordinate powers use their further valuation argument;
the low-index Charlier and Krawtchouk binomial boundaries remain explicit.

### Arithmetic sequences

The positive half-integral Taylor scope is `s=a/2` with `a=1` or an odd prime.
The negative fixed band is `a=1,3,...,39`; the separate moving diagonal is
unbounded. The thirds, quarters and fifths have their complete listed
factorizations, including the linear power boundaries. Unit cases are not
called irreducible.

The half-integral Laguerre band has 64 parameters `alpha=u+1/2`,
`−18≤u≤45`; the eight third/quarter parameters give 72 fixed shapes altogether.
The positive-band cubic exception and the third/quarter low-index power
exceptions are displayed with every irreducible factor. The negative-band
argument needs the published square-composition input, not just ordinary
irreducibility. Only the ordinary-variable part of Laishram–Shorey's
third/quarter theorem is used: its unqualified fourth-power boundary at
`alpha=−3/4,n=1` would give `1/4−X⁴`, which factors. The supplied report already
handles this boundary correctly and proves its own power conclusions.

The fourteen positive Gegenbauer shapes have five base exceptions and a
separate power obstruction:

\[
G_{12,2}(X^d)=27X^{2d}-1,
\]

which is irreducible exactly when `3` does not divide `d`. For `d=3e`, its
complete factors are `(3X^(2e)−1)(9X^(4e)+3X^(2e)+1)`. The thirteen negative-half
shapes have complete base factorizations after exact central and endpoint
factor removal. Their low-index cyclotomic transforms are not asserted to be
strongly irreducible. Higher indices use the precise positive-parameter
transfer.

Both Hermite normalizations and conjugate partitions are distinguished. The
probabilists' initial residual `X^(2d)+1` is irreducible only for powers of two
`d`, whereas the corresponding nonconstant physicists' seed is strongly
irreducible. The general two-row record remains partial; the first two rows
and the sixteen diagonal squareclasses are separately stated complete scopes.
The diagonal all-power theorem has the narrower seven odd squareclasses and
odd-square-multiplier hypotheses; the two-row catalogue cross-reference now
explicitly distinguishes these power subfamilies from the full base theorem.
Arbitrary positive scaling is not inferred from the two conventional
normalizations.

Centered Hahn retains the previous `r=3/2` case alongside the new integer range
`0,...,13`, giving fifteen shapes in the combined record. The affine and
cutoff-power extension has its own fourteen-integral-shape scope. The split
fiber `N=n−1` is evaluated after monic polynomial continuation, which is regular
there even when the raw terminating hypergeometric denominator vanishes.

### Sparse, combinatorial and geometric families

All-integer Salem–Boyd and adjacent Chebyshev statements retain their complete
cyclotomic parts and low-degree degeneracies. The Stern results distinguish
the ordinary recurrence from the Dilcher–Stolarsky recurrence. A statement
about the nonreciprocal part uses removal of all reciprocal factors; a separate
argument is supplied when those factors are claimed to be cyclotomic.

The multiaffine theorem requires absolute irreducibility and at least three
monomials in characteristic zero. Its binomial boundary is treated separately.
Matroid connectedness is used for basis and spanning-tree polynomials; graph
connectedness alone does not remove bridge or block factors.

Higher-rank symmetric statements permit algebraic closure of the generic
parameter field. Rank-two statements instead use complex constants with
transcendental parameters, and give exact rectangular and cyclotomic factors.
Riley statements use the specified meridian-square and shifted-trace
coordinates and retain the off-diagonal/diagonal component distinctions.
Carlitz keeps the exact geometric exception at index four with both coordinate
exponents even, while arithmetic irreducibility survives.

The geometric Reeve family begins at dimension three. Its finite divisor set
classifies every integer height, with trivial splitting group at the split
heights and `C₂` otherwise. The Ihara–Bass records include multiplicities and
the precise full Paley groups: `C₂×C₂` at square orders, `C₄` at orders 5 and
125, and the dihedral group of order eight at other nonsquare Paley orders.

## Primary literature and attribution

The checked inputs include Koekoek–Swarttouw and the DLMF for exact
normalizations; Streeter's Lemma 2.8 for disjoint branch loci;
Grosu–Grosu's Wronskian and valuation theorems; Laishram–Nair–Shorey,
Nair–Shorey and Laishram–Shorey for their precise Laguerre scopes; Ramanujan,
Nagura, Breusch, Dusart and Bennett–Martin–O'Bryant–Rechnitzer for the exact
prime-interval cutoffs; and Bonneux–Stevens for conjugate partitions.

The sparse and geometric inputs include the original Ljunggren trinomial
scan, Filaseta–Solan, Bartholdi–Ceccherini-Silberstein, McKee–Smyth,
Brouwer–Haemers, Beck–Robins, Macdonald, Dvornicich–Zannier/Rajan and
Macasieb–Petersen–van Luijk. The exact theorem and page locators are recorded in
the chapters and annotated bibliography. McKee–Smyth's 2026 table already
contains the seed `t=2` with both signs; that attribution is retained.

The Koekoek–Swarttouw citation to report 98-17 now uses the authors' 1998 PDF.
The earlier 1996 reference remains separately identified because older Atlas
proofs cite its own page and equation numbers. Bartholdi–Ceccherini-Silberstein
uses the published title, with its arXiv title variant distinguished. Source
authorship and preprint/publication versions are not merged when their
metadata differ.

### An additional low-degree source boundary

The final primary-PDF check found a discrepancy outside the half-parameter
range used here. Laishram's 2014 Theorem 1.1 omits the pair
`(alpha,n)=(-2/3,3)` from its displayed exception list. Directly from the
standard finite sum,

\[
-162L_3^{(-2/3)}(Y/3)=Y^3-21Y^2+84Y-28.
\]

This cubic is Eisenstein at 7 and has discriminant `571536=756²`.
Its Galois group is therefore `A₃=C₃`, not `S₃`. The same paper's Lemma 2.3
already includes this square-discriminant case. The journal PDF was checked
visually as well as through its extracted text. The shared bibliography now
records this explicit boundary and links directly to the publisher's PDF.

A read-only review of all twelve assembled catalogue records citing this
source found no `S₃` assertion for this member. The new signed-Hermite proof
uses only the unaffected `alpha=±1/2` range. The new thirds/quarters
irreducibility theorem uses the separate Laishram–Shorey ordinary-variable
result, and its arbitrary-power Galois group remains “Not determined.” No
claim of a corrected all-parameter Galois classification is inferred from
this single cubic calculation.

## Verification and editorial repairs

All twelve recovered replay targets passed. Principal finite coverage includes
27,972 positive Gegenbauer cases, 156 negative Gegenbauer cases, 2,030 norm
records, 2,290 Taylor base cases, the 396,639-integer prime-interval bridge,
161 diagonal Wronskian indices and fifteen additional physicists' cases.
The source programs also verify their prime chains and modular factors.

The optional independent programs reconstruct 366 arithmetic identities and
2,313 norm dictionaries; 230 composition identities and boundaries; 2,112
dyadic factorizations, 79,377 Reeve discriminants, 70 Paley orders, 91 Riley
pairs, and Carlitz and Jack identities. These are diagnostics with stated
ranges, not experimental substitutes for the uniform arguments.

The independent web-transcription check compares all 6,182 original mathematical
expressions across 45 chapters, all 66 numbered theorem-style statements,
61 equation tags, 132 compiled labels and 148 displayed references. It found
two initial conversion defects: the coefficient-extraction operator
`[x^delta]` had been consumed as an alignment option, and italic Remark 18.3
had inherited Pandoc's unrelated default number. Both are corrected and now
guarded by a required CI check. The separate Krawtchouk supplement is compared
against its preserved source exactly once.

New records inherit their parent-family subjects. The subject filter is also
rebuilt from the final catalogue, so a later scoped addition cannot introduce
an unselectable subject. The 23 generic base-field and Galois blocks were
compared with the earlier build and remain unchanged. New irreducibility
scopes without a uniform exact group use “Not determined”; multivariate
formulations without a chosen finite cover use “Not applicable.”

The source audit and tests preserve earlier Jacobi fixed-shape results,
Laguerre power results, centered Hahn `r=3/2`, and older Wronskian scopes.
Links from the manuscripts to raw build inputs now point to their readable
published proof chapters, and the stale cube-root chapter URL is repaired.
All source and certificate inputs remain in the repository, outside the Pages
publication. Existing mathematical deployment gates remain required.
