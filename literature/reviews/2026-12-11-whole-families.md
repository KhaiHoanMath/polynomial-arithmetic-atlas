# Whole-family proofs and power substitutions

Review date: **11 December 2026**. This edition integrates the two supplied
reports, their exact finite verification packages, and the two accompanying
summaries. The reports' full arguments are rendered in 35 linked proof chapters.
This review records what was checked, what was added, and the mathematical
boundaries of the resulting catalogue entries. It makes no historical priority
claim.

## Edition and provenance

The edition contains 76 articles, 120 question records, 494 bibliography records,
20 diagrams, 540 scoped catalogue records and 221 proof chapters. There are
327 rendered HTML pages. The update adds 13 scoped catalogue records and revises
21 existing records; it does not identify the record count with a count of
distinct named families.

The two original mathematical sources are preserved byte for byte in
[`literature/manuscripts/2026-12-11`](../manuscripts/2026-12-11/README.md).
Their source manifest was checked directly against the original ZIP members.
The supplementary Hahn and Zernike deductions are separate files with separate
proofs. The site publishes the rendered HTML, while source manuscripts,
certificate ledgers and verification programs remain repository inputs.

The original reports were compared with the current repository, rather than
using their historical catalogue comparisons as the current status. In
particular, the Atlas already had complete base Pasternack, Radau, Legendre and
Jacobi endpoint results. This edition supplies alternative direct proofs and
precisely stated power-substitution extensions, preserving the stronger existing
base theorems and their Galois classifications.

## Mathematical audit

### Factorial multisections

The proof establishes irreducibility over the rationals of

\[
\sum_{j=0}^{m}\frac{b_jX^{uj}}{(dj+r)!},
\qquad d\ge2,\quad0\le r\le d,\quad m,u\ge1,
\]

for arbitrary integer middle coefficients and unit endpoints. The two exponent
steps are independent. The proof's local factor exclusion, prime-block argument,
folding step and norm argument were checked separately.

Faulkner's precise binomial theorem was checked in Hanson's 1973 paper, p. 195,
including the non-strict endpoints and the exceptional pairs `(9,2)` and `(10,3)`.
The report handles these pairs with a single dyadic Newton edge and a separate
prime-five argument. Nagura's `x>=8` interval and every small endpoint used in
the deduction were checked. The result does not extend without qualification to
`r>d`; the report's explicit reducible cubic at `(d,r,m)=(2,3,3)` is correct.

The wider factorial-ratio norm result is an equivalence between seed
irreducibility and irreducibility after every positive power substitution. It
does not establish seed irreducibility at arbitrary shifts. At least two
consecutive factors are required. The norm's prime valuations need gcd one;
they need not include an individual valuation equal to one. The product
`8·9=2³·3²` illustrates the distinction.

The ternary shifted class has exactly two cubic exceptions. The height-two
class has exactly eight cubic and sixty septic exceptions. Their displayed
factorizations, the quadratic exclusion at degree eight, the Mersenne-degree
congruences and the strong irreducibility of all remaining factors were checked.
The full lists and parameter rules are in the proof chapters.

### Necklace derivatives, signed sums and generic groups

For squarefree `m>1`, the proof establishes strong irreducibility of the necklace
derivative `P_m'`. The radical-index identity gives the complete factorization of
`P_n'` at every index. Its proof combines exact negative-valuation root counts,
a root-of-unity exclusion and a strict root-modulus bound with Dimitrov's
quantitative Schinzel–Zassenhaus theorem. Degree-one monic factors and the unit
derivative at index one are treated separately.

The critical-value proof contains the necessary field-degree argument;
irreducibility of the derivative alone would not prove distinct critical
values. It gives `Q(P_m(alpha))=Q(alpha)` and the irreducible squarefree-core
level discriminant. The all-index resultant formula, its sign, scalar and
multiplicities were checked directly. At nonsquarefree indices the discriminant
is generally reducible, with its complete factorization stated explicitly.

Three coefficient scopes remain separate:

| Scope | Conclusion | Restriction preserved |
| --- | --- | --- |
| Signed divisor derivatives, interior coefficients in `{-1,0,1}` and unit endpoints | Explicit simple cyclotomic part and one strongly irreducible residual | This permits zero interior coefficients; the broader critical-value theorem does not. |
| Full signed divisor sums, every divisor coefficient `±1` | Complete generic geometric and arithmetic groups after every positive power | The level parameter is transcendental; cyclotomic critical values may coincide. |
| Multiplicative signed operators with pairwise coprime squarefree steps | Morse property, derivative and discriminant irreducibility, complete generic power groups | Steps may be composite, and some divisor exponents may be absent. |

The arithmetic group is the natural affine group

\[
C_u^m\rtimes\bigl(S_m\times(\mathbb Z/u\mathbb Z)^\times\bigr).
\]

There is one common cyclotomic unit multiplier, not an independently chosen
unit in each block. The geometric group is `C_u^m ⋊ S_m`, and the exact constant
field is `Q(mu_u)`. None of these statements determines the fixed derivative's
splitting group or every rational level specialization.

The full-sign power proof genuinely needs its additional even-exponent
argument. For example,

\[
f=X+X^2+X^3-X^5-X^6-X^{10}-X^{15}+X^{30}
\]

has `gcd(f,f')=X-1`, `f''(1)=528` and `f'(0)=1`. Thus it has a double nonzero
zero and zero is not a regular value. The proof correctly handles this with
inertia, a commutator on three simple blocks and a discriminant-squareclass
obstruction. A regular-zero-only proof would not cover the displayed family.

The nonsquarefree-weight extension keeps all of its local valuation
coprimality hypotheses. Its permitted powers are restricted by the gcd of the
leading-coefficient valuations; the squarefree-weight theorem does not license
unrestricted higher weights.

A separate elementary supplement simplifies the indecomposability step. If a
degree-`N` polynomial has a nonzero linear coefficient and all other nonleading
terms have degree at most `N/2`, a triangular comparison of its highest
coefficients excludes every nontrivial composition over any characteristic-zero
constant extension. Every divisor-supported polynomial with nonzero endpoint
coefficients satisfies this criterion. This wider indecomposability observation
does not remove the critical-value hypotheses needed for the full group theorem.

### Newman pentanomials

For `P=1+X^a+X^b+X^(N-a)+X^N`, with `0<a<b<N-a` and `N!=2b`, the report gives
the exact squarefree cyclotomic part `gcd(P,X^|N-2b|-1)` and a strongly
irreducible residual. The reciprocal-support argument, the classification of
vanishing sums of at most five roots of unity and all three divisor-order tests
were checked. Cyclotomic dilation has its full factorization and no missing
multiplicity.

The underlying nonreciprocal irreducibility belongs to Filaseta–Solan's
published theorem. The new presentation credits that theorem, gives the
explicit cyclotomic description and includes a direct proof. It does not
claim that the unrestricted Newman conjecture has been settled. Existing
stronger group formulas for the two special sextic dilation families remain
separately linked.

### Orthogonal families and the new supplements

The direct Jacobi, Legendre, first-derivative and symmetric Jacobi arguments
were checked through their resultant identities, local inequalities, real
bounds, exact tails and exhaustive finite replays. In particular:

- the Jacobi endpoint proof covers parameters one through five, with finite
  indices through 1999 and an explicit tail from 2000;
- the direct Legendre proof covers its finite residual cases through degree 255
  and the stated tail;
- the first-derivative and higher half-integral Gegenbauer proofs use both
  parities through folded degree 999 and their exact tails from 1000;
- the genuine exception
  `C_2^(7/2)=(7/2)(3X-1)(3X+1)` is retained as a successful factorization case,
  not misreported as irreducible.

The norm and specialization lemmas were checked independently. Monicity and
degree preservation are essential in the irreducible-limit argument. The
simple rational split fiber forces factors after a constant extension to
descend. The signed consecutive-product result uses Erdős–Selfridge
**Theorem 2**, not merely its unsigned-product theorem.

Three supplementary proofs combine these lemmas with existing Atlas results:

1. **Uncentered Hahn endpoint shapes 1–9.** The only missing Jacobi-limit
   seeds occur at shape six and degree two. The two monic Hahn quadratics have
   common discriminant `(16N²+128N+81)/225`; its numerator has discriminant
   `11200`, so it has simple zeros and is not a square in `C(N)`. The monic
   constant term has a simple zero at `N=0`, giving every positive power.
2. **Centered Hahn shapes 0, 1, 3/2, 2, 3.** The additional rational shape follows
   from the existing complete Gegenbauer theorem at parameter two. The transfer
   and squarefree-constant lemmas apply at this rational shape as stated.
3. **Zernike powers through order nine.** The standard factorial and Jacobi
   normalizations agree. The sole positive-order exception is
   `R_10^6(X^d)=X^(6d)(3X^(2d)-2)(15X^(2d)-14)`. Both residual factors are
   irreducible for every `d>=1`, by Eisenstein at two and seven. Order zero has
   the separate Legendre decomposition; in odd Legendre degree the extra factor
   is `2X^(2d)-1`, not a radial zero-root factor.

The generic Lommel, three q-Lommel, q-Bateman, q-Pasternack and generic classical
shape proofs were checked with their exact normalizations. Their parameters
remain indeterminates. The Iliev–Xu theorem covers only the boundary
`ell_1=ell_2=n`, with its forced linear factor in odd degree; it does not resolve
the full conjecture. The Euclid chapter supplies the direct finite-field
iteration proof without altering the existing arboreal-group attribution.

## Exact computations and their limits

The complete replay command is documented in
[`scripts/whole_families/README.md`](../../scripts/whole_families/README.md).
All fifteen supplied targets passed during this review. The original 24 inputs
were compared directly with their ZIP members: 24,100,271 original bytes,
stored in 2,663,960 bytes after deterministic compression of ten large ledgers.

| Principal certificate family | Exhaustive proof cases |
| --- | ---: |
| Five Jacobi endpoint ledgers | 9,995 |
| Three symmetric Jacobi/Gegenbauer ledgers | 5,994 |
| Compact Gauss–Radau completion | 279 |
| Direct Legendre completion | 254 |
| **Total** | **16,522** |

These counts include overlap between alternative proof routes. They are not
counts of distinct polynomials. The optional Bessel check covers another 2,478
indices. Infinite assertions also require the written analytic tails and
transfer proofs. The sparse identity programs and disk diagnostic are formula
or counterexample checks, not substitutes for uniform proofs.

Additional independent consistency checks covered 176 signed-divisor patterns,
880 admissible Newman exponent triples, 280 Newman power compositions,
all 31,250 bounded-coefficient septic choices, 300 factorial exceptional-shape
examples, and the Hahn/Zernike supplementary identities. These finite checks
guard against normalization and transcription errors; they do not establish
the infinite theorems by themselves.

The replay wrapper checks the complete input inventory, stored and original
hashes, canonical relative paths, the exact target collection and regenerated
output bytes. It stages execution in a temporary directory and rejects disabled
Python assertions. Python 3.12, python-flint 0.9.0 and SymPy 1.14.0 are pinned. Both
CI workflows run the new collection, and deployment requires its success along
with every preceding proof gate.

## Rendering and editorial decisions

An independent comparison accounted for all 4,308 mathematical expressions in
the source reports: 2,071 in the orthogonal source and 2,237 in the sparse source.
Only whitespace, equation labels/tags and three explicitly defined macros were
normalized. The supplementary proofs are reviewed separately.

The review caught and corrected eleven missing certificate filenames caused by
Pandoc ignoring the LaTeX `path` command, one unlabelled remark number, four
links using source filenames instead of deployed chapter slugs, and stale
historical descriptions of the Atlas's status. The reader sees full filenames,
the original theorem numbers, valid crosslinks and explicit current scopes.

The cubic-step factorial record now includes all degrees and all four natural
shifts for irreducibility. Its Galois column remains partial, preserving the
earlier exact formulas only for their stated congruence and residue ranges.
The overview was changed accordingly. New derivative and discriminant rows
likewise retain their distinct group limitations.

The three Legendre question labels now follow the existing editorial convention:
**Claimed** identifies a resolving preprint or unpublished proof, while
**Settled** requires a published proof. Their affirmative theorem statements and
the catalogue's independently audited **Proved** status are unchanged. This is
a publication-status correction, not a retraction of the mathematics.

The source review distinguishes accepted/forthcoming work from publication,
updates Bullock–Davis to its 2012 journal article and the main Jacobi bibliography
record to arXiv v2, and preserves the original version-one locators and pinned
verification revision. See the separate
[primary-source review](2026-12-11-primary-sources.md).

The build now releases earlier catalogue strings after each integrated edition,
instead of retaining them through proof-page closures. The complete build fits
the ordinary Node heap without raising its memory limit. Rendered mathematical
content, link checks, catalogue filters, source identifiers and workflow gates
are validated before publication. The live verification also checks that the
new source and certificate paths remain absent from the website.

## Literature collector repair

The repository review also diagnosed the most recent incomplete-coverage alert
from the existing literature collector. Its candidate records had been saved
successfully. A narrow repair correctly classifies Dagstuhl DOIs as outside
Crossref coverage and spaces Crossref requests according to its current public
query limit. The automatically triggered
[live run 48727439128](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/actions/runs/48727439128)
then passed all 64 tests, collected **1,353 candidate records in 132 requests**,
and saved its state successfully. All 28 actively checked source/query entries
were complete, including the Crossref and HAL queries; that scan explicitly
marked 21 non-Crossref DOIs outside automatic coverage. The reference checks use rotating
batches, not a full bibliography review in one run. The incomplete-coverage
alarm remains in place. The separate
[operational review](2026-12-11-literature-watch.md#first-live-run-after-the-repair)
links the exact persisted digest and documents the checked batch sizes.
