# Carlitz completion and review of the preceding chapters

**10 December 2026.** This revision integrates the supplied Carlitz manuscripts,
rechecks their proofs and the eight preceding completion chapters, and updates
the affected catalogue, proof index, search records and review passages together.
The starting repository revision was
`af7c58b2e948e0cd447004986014c839edf405f2`.

The review is an AI-assisted mathematical and editorial audit, with separate
proof readings and independently reconstructed exact computations. It is not
external refereeing. The new complete proofs are identified as unrefereed Atlas
contributions by Khai-Hoan Nguyen-Dang; no historical priority is inferred from
the literature search. The audit does not claim to have independently reproved
every theorem on the entire website.

## 1. Complete generic Carlitz theorem

Put

\[
C_n(T,q)=\sum_{\pi\in S_n}T^{\operatorname{des}(\pi)}
q^{\operatorname{maj}(\pi)},\qquad
R_n(T,q)=\begin{cases}
C_n(T,q),&n\text{ odd},\\
C_n(T,q)/(1+q^{n/2}T),&n\text{ even}.
\end{cases}
\]

For every `n >= 3`, with `q` an indeterminate, the following conclusions are
proved in full:

1. `R_n` is absolutely irreducible. It is irreducible over `K(q)` for every
   characteristic-zero field `K`.
2. Its arithmetic group over `Q(q)` and its geometric group over `Qbar(q)`
   coincide and equal `C_2 wr S_m`, where `m=floor((n-1)/2)`, in the natural
   action on the reciprocal pairs `T <-> q^(-n)/T`.
3. The splitting field has constant field `Q`. All roots admit Laurent
   expansions in `Q((q))`.
4. For even `n >= 4`, the displayed linear factor and `R_n` give the entire
   factorization. The initial cases are `C_1=1` and `C_2=1+qT`.

The two public chapters are:

- [Irreducibility in every index](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/carlitz-complete-irreducibility.html).
- [Complete Galois groups](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/carlitz-complete-galois-groups.html).

The existing Carlitz catalogue record is now **Proved / Proved**, with no
finite upper bound on the generic index. This does not change the statements
about the ordinary specialization `q=1` or either Shareshian–Wachs family.
For example, `R_3(T,-1)=1-T^2`, so irreducibility at every numerical value of
`q` would be false.

### Irreducibility mechanism

The first two coefficient layers determine the inverse-root expansions

\[
-T_j^{-1}=\frac{n-j}{j}q^j+
\frac{n^2(n-2j)}{j^2(j+1)(n-j+1)}q^{j+1}+O(q^{j+2}).
\]

For a normalized integral factor omitting the first branch, integrality of
its first trace coefficients leaves only one arithmetic possibility:
`n=20`, with least branch 5 and branch 6 also present. The divisibility lemma
excluding every other index is proved without a search cutoff.

There are two valid closures at index 20. The original Carlitz residual
specializes, after translation, to a 19-Eisenstein polynomial. A separate
complementary-factor argument uses only the two prescribed coefficient
layers, which is essential for the more general criterion. Neither closure
is replaced by bounded factorization experiments.

The general criterion allows arbitrary integral higher `q` coefficients while
keeping `P(0,q)=1` and `deg_T(P)=n-1`. For odd `n`, the whole polynomial is
absolutely irreducible. For even `n`, it is either absolutely irreducible or
has exactly one linear factor `1+h(q)T` and an absolutely irreducible residual
of degree `n-2`, with `h=q^(n/2)+O(q^(n/2+2))`. The additional monomial leading
coefficient forces `h=q^(n/2)`. Algebraic-integer higher coefficients are also
allowed; arbitrary rational coefficients are not.

The perturbation corollary consequently proves absolute irreducibility of
the whole polynomial `C_n+c q^s T^j`, for nonzero algebraic-integer `c`,
`1<=j<=n-2`, and `s>=j(j+1)/2+2`, including even indices.

The base-change proposition is also preserved with its exact hypotheses:
`q=c s^r/B(s)`, `c B(0) != 0`, and `deg B <= r`. Eisenstein at the induced
`q`-adic place proves linear disjointness from the splitting field, preserving
the group and irreducibility. The added example

\[
q=\frac{8s}{3-4s-4s^2},\qquad
q^2+q+1=\left(\frac{3+4s^2}{3-4s-4s^2}\right)^2
\]

shows that the denominator-degree restriction matters: the quadratic `R_3`
splits over `Q(s)` after this excluded substitution. The website explains
the example beside the proposition.

### Full Galois-group mechanism

The first part proves an isolated interchange within a reciprocal pair.
For odd index, an endpoint double collision is transverse. For even index,
the full polynomial has an exactly triple central root at an interior
parameter; after removing the forced factor, the remaining quadratic has
discriminant of odd vanishing order. The proof checks that all other roots
are simple there. Transitivity then supplies every independent pair flip,
giving the full subgroup `C_2^m`.

For the permutation of pairs, choose `p>n/2` and put `r=n-p`. An exact
characteristic-`p` identity gives the complete radial Newton polygon. Along
the relevant interval of Gauss valuations, the pair-root valuations are
the stationary lines `j v(q)` for `j != r`, and the moving line `r v(q)+1`.
Every crossing gives one irreducible residual quadratic and a local group
generated by a single transposition.

The proof makes the global identification of these crossings explicit.
If `N` is the normal subgroup generated by transpositions, the quotient by
`N` is totally split at every point of the interval. Berkovich's local
isomorphism lemma makes this quotient a topological cover near the interval;
its restriction to the interval is trivial. Block-polynomial coefficients
are analytic on a chosen sheet, so their root valuations vary continuously.
At each crossing the irreducible quadratic belongs to one block, making
the block labels coherent across successive crossings. This is the step
that permits a conclusion about one common orbit from different local
decomposition groups.

Nagura's prime interval produces an orbit of more than half the pair degree
for every `n>=34`. Normality and transitivity force the whole orbit, and a
transitive group generated by transpositions is symmetric. The smaller
indices are handled by an explicit 26-entry prime table, prime-degree
arguments and one squarefree modulo-19 factorization at index 10. A figure
shows the valuation crossings for `n=12`, `p=11`, with the normalization
stated in the caption and accessible description.

## 2. Literature and attribution

The primary-source review separates the theorem proved here from its inputs:

- **Carlitz normalization:** Foata, [*Eulerian Polynomials: from Euler's Time
  to the Present*](https://irma.math.unistra.fr/~foata/paper/pub117EulerUlam.pdf),
  Sections 5–6, especially (5.5), provides the precise recurrence and
  descent–major-index convention. The 1954 Carlitz source supplies its
  historical context; no unread theorem from that scan is used as a proof
  input.
- **Earlier factor questions:** Carnevale–Voll,
  [*Orbit Dirichlet series and multiset permutations*](https://arxiv.org/pdf/1607.01292),
  Section 2, Lemma 2.7 and Remark 2.8, distinguish unitary factors and the
  separate ordinary Eulerian specialization. Carnevale's 2017
  [Euler–Mahonian paper](https://emis.de/ft/30228) gives further context.
- **Established arithmetic methods:** Belabas–van Hoeij–Klüners–Steel,
  [*Factoring polynomials over global fields*](https://doi.org/10.5802/jtnb.655),
  Sections 1–3, is the predecessor for local-factor recombination through
  power sums and logarithmic derivatives. The Carlitz Newton polygon is a
  decomposable zonotope, so the indecomposable-polytope criterion of
  [Gao–Lauder](https://doi.org/10.1007/s00454-001-0024-0) does not by itself
  establish this irreducibility result.
- **Root locations:** Micchelli–Sharma,
  [*Spline functions on the circle: cardinal L-splines revisited*](https://doi.org/10.4153/CJM-1980-115-9),
  Theorem 4, p.1467, and Example 2, p.1468, give the relevant root-ray
  antecedent. Their Example 1 credits the equally spaced case to
  J. Tzimbalario, *Interpolation by complex splines*, Trans. Amer. Math. Soc.
  243 (1978), 213–222. That attribution is explicitly indirect: Tzimbalario's
  original proof was not independently inspected in this review.
- **Half-plane theory:** Reiffenstein,
  [*Higher-order interlacing for matrix-valued meromorphic Herglotz functions*](https://arxiv.org/pdf/2108.10746),
  Theorem 1.1, is described as a modern statement of the classical
  Hermite–Biehler theorem. The required half-plane lemma is proved directly
  in the Atlas chapter.
- **Analytic gluing:** Berkovich,
  [*Vanishing cycles for formal schemes*](https://www.wisdom.weizmann.ac.il/~vova/Inven_1994_115_formal.pdf),
  Lemma 3.4, p.546, supplies the local isomorphism statement. Gaulhiac,
  [*Comparison between admissible and de Jong coverings of rigid analytic
  spaces in mixed characteristic*](https://arxiv.org/pdf/2201.08065), p.3,
  states the totally split finite-étale-cover consequence used here. The
  audit checks the Hausdorff, étale and completed-residue-field hypotheses.
- **Prime intervals:** the theorem on p.180 of
  [Nagura (1952)](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf)
  is applied at `x=3n/4>25` for `n>=34`. The separate transposition argument
  uses equation (18) of [Ramanujan's proof of Bertrand's postulate](https://ramanujan.sirinudi.org/Volumes/published/ram24.pdf).

The construction of the two-layer obstruction and the coherent interval
argument is supplied explicitly. This comparison supports precise attribution
of those steps; it is not a claim that all possible historical predecessors
have been excluded.

## 3. Review of the preceding eight chapters

No theorem-level error requiring a downgrade was found in the reviewed
chapters. The conclusions remain restricted to their stated parameters.

| Chapters | Main point rechecked | Editorial result |
| --- | --- | --- |
| Stern seeds and Newman pentanomials | Norm descent, cyclotomic intersection, prime-power Kummer induction and the quadratic conductor correction | Complete power-substitution statements retained |
| Jacobi and Zernike, endpoint parameters 7 and 9 | Two root clusters, symmetric pair action, discriminant and product characters | Explained why the opposite-root involution commutes with a supported `2 ell`-cycle and equals its `ell`th power there |
| Jacobi and Zernike, endpoint parameters 6 and 8 | Moment denominator bound, local cycles and exact square-class selectors | Added the Legendre-floor derivation of the moment valuation bound and the same explicit local-cycle explanation |
| Matching and rook strips | Exceptional degree-two case, discriminants, consecutive-product nonsquareness and transferred Laguerre theorem | Distinguished `disc(g)=2700` from `disc(f)=10800` in the exceptional case |
| Windmill residue classes | One-fixed-point cycle classification, excluded exceptional actions and residue coverage | Exact previously stated ranges retained |
| Half-order Lommel, even indices | Strong Bessel irreducibility theorem, complementary root clusters and exact sign characters | Explained why inertia fixes the algebraic residue field and preserves each complementary cluster of size at most three |
| Elliptic polynomials at every level | Joint level-72 image, primitive-vector transitivity, global-sign versus scalar kernels, even torsion and twists | Exact arithmetic quotient actions and twist scope retained |
| Frobenius–Euler cubics | Integral basis, class number, unit enumeration, descent kernel, halving obstruction and rational point exhaustion | Complete rational-shape classification retained, including every excluded or exceptional shape |

In particular, the Lommel and Jacobi chapters retain their discriminant
square-class tests. They are not shortened to an unrestricted full-wreath
assertion. The elliptic chapter proves the joint image modulo 72, rather
than inferring independence from the separate mod-8 and mod-9 projections.

## 4. Site consistency and presentation

The catalogue still has **501 scoped records**, and now has **120 proof
chapters**. The complete generated website has **226 HTML pages**. The
addition upgrades the existing Carlitz record rather than manufacturing
separate records for each of its two proof chapters.

Three older passages were updated: the finite Carlitz paragraph in the
combinatorial chapter, the current methods-assessment row, and the dated
research-additions row. The first and third retain their historical role,
with links to the completion. Both Shareshian–Wachs records keep their own
partial statuses and bounds. Obsolete finite cutoffs were removed from the
current Carlitz search text.

The conversion check compared the ordered manuscript formulas and prose
with the web sources and rendered pages. All 497 irreducibility expressions
and 609 Galois expressions in the web source survive rendering; all 77 and
86 display equations retain their display status. The 18 `CI` equation tags
and 57 `I/II/III` tags have correct destinations. No duplicate IDs, broken
local anchors or KaTeX errors remain. Both archived source manuscripts are
byte-for-byte copies of the supplied LaTeX files. The website adds explanatory
scope examples, source-attribution clarifications and the redrawn figure.

## 5. Exact verification and preserved review records

The two new scripts supplement the written unbounded proofs:

| Script | Checked inputs |
| --- | --- |
| `scripts/check_carlitz_irreducibility.py` | Permutation recurrence through 8; both boundary coefficients through 200; 19,899 independently lifted branches; the divisibility search through 4000 in both variables; exact factorizations through 12; both index-20 closures; eight symbolic identities; and the scope counterexamples |
| `scripts/check_carlitz_galois.py` | 38 integral pair quotients for indices 3–40; 94 full characteristic-`p` identities; 1,279 boundary coefficients; 1,140 radial Newton polygons; 570 complete crossing initial forms; all 26 small-prime entries; and the exceptional quartic modulo 19 |

The second checker was implemented independently from the coefficient
recurrence and uses only the Python standard library. The first extends
the reviewed supplied verifier with exact scope examples. Neither script
uses a Galois-group oracle, and no all-index result is inferred from a
finite search.

Both scripts passed locally and are added to the existing publication
workflow. The existing exact-arithmetic gates remain intact. The 55
JavaScript checks passed. The final mathematical-content rebuild and
`npm run check` validated all 226 pages, 18,869 local links/assets, 9,781
external URL references, citation keys and rendered mathematics. URL-reference
validation is not a claim that every external source was re-fetched.

Detailed audit records are retained in
[`2026-12-10-carlitz/`](2026-12-10-carlitz/): the irreducibility review,
Galois review, earlier-family review, Lommel review, elliptic/Frobenius
review, web-conversion review and final site-consistency review. Their
intermediate findings and appended resolutions distinguish a detected issue
from the corrected final state. Exact certificates are also stored beside
the two new proof-source manifests.

The build continues to publish reading pages and display assets only.
Repository proof sources and verification inputs remain outside the website
artifact. The release workflow checks the deployed build and the withdrawn
download/source paths; publication success is determined by that workflow,
not assumed by this prepublication review.
