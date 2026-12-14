# Attached families: continuation review, 14 December 2026

## Scope and outcome

This review starts from commit `684a27f6a021f1de66c8d5445e5537216de23592`.
All eight attachments match the published provenance hashes. They are the
rank-one supplement, the rounds 3–4 source bundles, the earlier continuation
and further-completion manuscripts, and their three explanatory text files.
The previous deployment and its live-publication checks completed successfully.

The additional mathematical review found one correction to the wording of
fixed-factor multiplicities in the all-complex-shape Laguerre pencil chapter.
It does not change the displayed factorization or any splitting-field or
Galois-group formula. The other statements reviewed below retain their exact
parameter restrictions. This is not a claim that every one of the catalogue's
839 scopes has been independently reproved in this continuation.

## Laguerre: exact fixed-root multiplicities

Use the monic normalization

\[
\mathcal L_j^{(\alpha)}(Y)=(-1)^j j!L_j^{(\alpha)}(Y).
\]

For \(\alpha=-m\), \(1\le m<n\), put \(r=n-m\). The pencil has
the exact factorization

\[
\begin{aligned}
&\mathcal L_n^{(-m)}(AX^d+B)
 -Dt^b\mathcal L_{n-1}^{(-m)}(AX^d+B)\\
&\qquad=(AX^d+B)^m H(AX^d+B,t),\\
&H(Y,t)=\mathcal L_r^{(m)}(Y)-Dt^b\mathcal L_{r-1}^{(m)}(Y).
\end{aligned}
\]

The original prose assigned multiplicity \(m\) to each irreducible factor
of \(X^d+B/A\). That sentence requires the multiplicities already present
in the binomial to be included. The corrected public edition states that
each multiplicity in the binomial is multiplied by \(m\).

The exact zero/nonzero-shift distinction is

| Spectral shift | Fixed roots | Multiplicity in the full pencil |
|---|---|---|
| \(B\ne0\) | The distinct roots of \(AX^d+B\) | \(m\) at every root |
| \(B=0\) | The single root \(X=0\) | \(dm\) |

These multiplicities are exact. From the finite Laguerre sum,

\[
H(0,t)=(-1)^r(m+1)_{r-1}(n+Dt^b)\ne0
\]

in \(k(t)\). Thus the moving factor is coprime to \(AX^d+B\).
For nonzero \(B\), the latter binomial is squarefree in characteristic
zero. At zero shift its \(m\)-th power is \(A^mX^{dm}\).
Repeated factors do not change the distinct roots or the splitting field,
so the existing joint arithmetic fiber product remains valid.

For example, \(n=3,m=1,A=D=1,B=0,d=2,b=1\) gives

\[
X^2\bigl[X^4-(t+6)X^2+2t+6\bigr].
\]

The fixed root has multiplicity two, although \(m=1\).

The uploaded TeX is unchanged. `source-edition.json` records the original
and corrected sentences and the mathematical reason. Rendering requires a
unique exact match and the same ordered formulas in both sentences; the
independent fidelity check verifies that the correction is present and that
all original formulas and source hashes are preserved. The family-specific
statement explicitly gives both multiplicities. The independent program
`check_laguerre_fixed_multiplicities.py` reconstructs the polynomials from their
finite coefficient formula and checks their actual factors and multiplicities.

## Additional mathematical review

The review reads the supplied proofs, rather than extrapolating their finite
certificates. Classical definitions and named field-theoretic inputs were
checked against the primary references below.

| Reviewed result | Boundary checked | Conclusion retained |
|---|---|---|
| Rank-one norm reduction | Odd-prime restriction, mixed root signs, diagonal radical relations, dyadic rational radicals | All powers for perturbation coefficients 1, 2 and 3; coefficient 4 retains its explicit counterexample |
| Positive-shape Meixner | Smooth spectral curve, radical trace, small-degree descent, native/direct parameter powers | Every positive shape and complex shift remains covered, with the direct linear exception and the distinct norm indices intact |
| Positive-shape Meixner–Pollaczek | Exact Meixner change of coordinates and both distinguished imaginary shifts | The general coefficient field contains \(i\); the imaginary-axis normalization retains its separate smaller-field arithmetic supplement |
| All-complex-shape Laguerre pencils | Nonsingular seed, shape \(\alpha=-n\), both quadratic exceptions, degree one, fixed/moving compositum | The stated factorization and Galois groups remain valid after the fixed-zero multiplicity correction |
| First-kind coefficient-two Chebyshev | Residual versus full polynomial, linear and quadratic boundaries, conductor doubling | The base modulus is \(m\) for the residual and \(2m\) when restoring \(X^m+1\); extraction divisors still divide \(m\) |
| Cyclic root blocks and full Carlitz/alternative-q-Charlier blocks | Direct versus reciprocal intersections, low orders, repeated full blocks | The reciprocal rotation character and possible nonsplit extension remain distinct from the direct case |
| Carlitz residual degrees 1, 2 and 3 | Private branch points and the cubic exceptional base | The written arguments cover every allowed primitive order; arbitrary higher residual degrees are not added |
| Big q-Laguerre at zero second shape | Repeated blocks at roots of unity, \(d=1\), \(q=1\), exact constants | Nonzero shift gives independent cyclic blocks; zero shift gives one joint geometric cyclic field |
| Wilson | Degree-loss inertia, private pole, dual projection, independent rational parameter changes | The full wreath groups remain valid on the stated real shape domain; the even-degree Morse condition and odd-degree counterexample are retained |

The Meixner and Laguerre proof review also distinguishes a parameter that
varies in the coefficient field from a fixed parameter in a numerical
specialization. The fixed-shape adjacent-pencil theorem does not replace
the Laguerre shape-variable rational-cover theorems. The positive Meixner
theorem does not replace arbitrary-complex-shape or fixed-native-parameter
arithmetic problems.

## Reading order and proof history

The main catalogue already puts selected classifications first within each
family. Family guides now use the same reading order. All definitions,
examples, attributions, references, scope IDs and old links remain available.
The first-glance selection is unchanged: 168 complete classifications or
substantial uniform scopes, with no finite seed table promoted by this review.

Eight narrower proof notes are assigned to their explicit containing result
and displayed in the existing earlier-proof disclosure: six positive-Meixner
notes, the earlier positive Meixner–Pollaczek note, and the old real-shape
adjacent Laguerre note. The integer-origin Meixner arithmetic supplement and
the Pollaczek imaginary-axis normalization remain current because they give
useful arithmetic descriptions that should stay easy to find. Generic
independent-shape, arbitrary-composition and numerical-specialization scopes
are not hidden by this supersession metadata.

The family statement typography now gives headings an appropriate text font
and line height and gives inline mathematics sufficient vertical room inside
horizontally scrollable paragraphs. The observed defect was a one- or two-pixel
vertical scrollbar in the Meixner statement; wide formulas retain horizontal
scrolling.

A postdeployment browser review confirmed the intended Meixner reading order,
six current and twelve earlier proof links, the corrected Laguerre statement,
and the retained Pollaczek arithmetic supplement. An old Meixner catalogue
link still opens its subject, collection and family and highlights the correct
scope. All thirteen measured headings and paragraphs in the open Meixner
record had no vertical overflow. Four direct section headings still had
two pixels of overflow with the inherited 1.08 line height; the follow-up
stylesheet raises only these headings to a 1.3 line height, preserving
horizontal scrolling for wide content.

## Verification for this continuation

- The independent Laguerre regression passed 67 exact cases: 32 zero shifts
  and 35 nonzero shifts.
- An independent reconstruction of the Meixner small-degree resultant step
  gives the monic gcds \(a(a+1)\), \(a^{16}(a+1)^3\), and
  \(a^{81}(a+1)^{25}(a+2)^3\) in degrees 2, 3 and 4. All discarded
  contents and denominators are nonzero for \(a>0\). These finite proof
  inputs do not replace the uniform argument.
- All 130 retained source/certificate files match their provenance hashes;
  22 source articles retain all 7,513 ordered formulas. Strict KaTeX parsing
  passed for the 7,836 expressions in the source editions and supplements.
- All 70 catalogue, family-organization, source-edition and record-preservation
  tests passed after rebuilding the site.
- The site validator passed for 1,670 pages, 83,063 local links/assets,
  citation keys and rendered mathematics. It also validated the syntax and
  recorded destinations of 16,117 external URL references; this is not a claim
  to have tested the availability of every external website.

The deployment retains all existing mathematical jobs and live-publication
checks. The new multiplicity regression is included in publication and pull
request validation. Pull request validation also checks the rounds 3–4 source
rendering and formula fidelity.

## Primary references

These references support classical normalizations and general tools; the
new classification claims retain the supplied manuscripts' attribution.
No historical priority or external peer review is inferred from web search.

1. [NIST DLMF §18.5](https://dlmf.nist.gov/18.5), equation 18.5.12, for
   the finite Laguerre formula used by the independent regression.
2. [NIST DLMF §18.20](https://dlmf.nist.gov/18.20), equations 18.20.7 and
   18.20.10, for the Meixner and Meixner–Pollaczek conventions.
3. [NIST DLMF §18.26](https://dlmf.nist.gov/18.26), equation 18.26.1,
   for the Wilson normalization.
4. [Koekoek–Swarttouw, *The Askey-scheme of hypergeometric orthogonal
   polynomials and its q-analogue*](https://tudelft.roelofkoekoek.nl/documents/as98.pdf),
   including the Laguerre, big q-Laguerre, Carlitz I and alternative q-Charlier
   finite definitions and recurrences.
5. [Lenstra, *Galois Groups of Radical Extensions*](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf),
   Theorem 1.1, for Kummer duality with the required roots of unity present.
6. [Conrad, *Quadratic characters associated to quadratic fields*](https://math.stanford.edu/~conrad/252Page/handouts/quadchar.pdf),
   for fundamental-discriminant conductors and cyclotomic characters.

Support from the Morningside Center of Mathematics is acknowledged in the
retained family edition and its review history.
