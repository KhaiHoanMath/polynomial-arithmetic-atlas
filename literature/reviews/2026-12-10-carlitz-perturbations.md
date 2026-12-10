# Carlitz perturbations and coefficient variation

**10 December 2026.** This supplement follows the
[first review](2026-12-10-carlitz-and-recheck.md) at
`a3a8e4f833908e9e9bf9e403df22e04cfeebca87`. It is an AI-assisted
research note developed during the review. The mathematical arguments are
unrefereed. No claim of historical priority is made.

[Read the chapter](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/carlitz-perturbations.html)
or inspect [its HTML source](../../content/named-updates/2026-12-10-carlitz/carlitz-perturbations.html).

## What the two catalogue records cover

* Theorem 6 treats the full descent–major-index polynomial with one added
  monomial at a strictly interior position. It works over the rational
  function field for every integral exponent and every nonzero algebraic
  integer multiplier. For negative exponents one must use Laurent coefficients.
  The group is symmetric except at the middle coefficient, where it is the
  full group preserving the reciprocal pairs. Both arithmetic and geometric
  groups are determined. The result survives every power substitution in the
  parameter. The example in Section 5 and its reflection at index three
  explain why dropping the multiplier hypothesis altogether is false.
* Theorem 2 treats an independently varying coefficient at any position
  under strict convexity of the coefficient valuations. Its base valuation
  is nonarchimedean, real-valued and trivial on the rationals. The possible
  involution is determined by comparing the Laurent coefficients at opposite
  positions. The two groups coincide in degree two.

Theorem 1 provides an alternative argument for a restricted exponent range
and permits some higher terms. Theorem 4 concerns primitive monomial curves
over the complex numbers and allows finitely many exceptional triples for
each fixed index and position. No effective classification of those triples
is asserted. None of the records settles a numerical specialization of the
Carlitz parameter.

## Points checked in the proof

1. The strict inequalities for the two Newton edges at infinity give
   coprime cycle lengths. At zero the reciprocal roots have distinct
   valuations. The product of any candidate factor from the first edge
   would have incompatible orders at those two places.
2. The moving coefficient argument includes the two endpoints. The two
   simple critical points on the width-two edge have distinct critical
   values, even though their valuations agree. Every finite inertia
   generator moves at most four letters. This forces any nontrivial
   partition by transposition orbits to consist of pairs.
3. For the toric application the full ordering cover is restricted to
   reciprocal orderings when necessary. The pullback by the power map of
   degree equal to the group order in each coordinate is checked using
   unramifiedness at the free parameter zero. The exceptional directions
   left by Fuchs–Mantova–Zannier, Theorem 1.5, require their own argument.
   A completely split Laurent place gives regularity and distinguishes
   the weighted ordering sums. Homogenization then handles specialization.
4. The ordered-pair product counts diagonal pairs with multiplicity.
   Conserving its counts and those of the complementary product proves
   the passage from a specialized double point to a Gauss cluster.
   This step prevents unrelated local choices of root labels from being
   mistaken for a global transposition graph.
5. Reflection gives the required coefficient gap for every exponent in
   Theorem 6. In the asymmetric case the two displacements have unequal
   valuations, separating the two inertia actions. The two-block argument
   uses invariant sums, without assuming either block is individually
   fixed. The six residual index and size cases are settled in the text.
6. In the middle position the pair swaps supply all even flips. The final
   odd permutation comes from a residual quadratic. In characteristic two
   its Artin–Schreier equation has a right side with a simple pole.
   Opposite valuations give the same sign on the two complementary sets.
   The small degrees are treated separately with explicit resolvents.

## Exact checks and reproduction

Run from the repository root with Python 3.12 and SymPy 1.14.0. The scripts
work independently of the HTML. Keep assertions enabled.

```sh
python scripts/check_perturbed_carlitz.py --output /tmp/perturbed_carlitz.json
python scripts/check_carlitz_middle.py > /tmp/perturbed_middle.json
python scripts/check_perturbed_blocks.py > /tmp/perturbed_blocks.json
python scripts/check_perturbed_small.py > /tmp/perturbed_small.json
```

[Stored verification inputs and outputs](../../content/named-updates/2026-12-10-carlitz/)
include the four correspondingly named JSON files.

| Calculation | Exact verification |
| --- | --- |
| Coefficient boundaries and branch points | 946 polygons, 188 normalized charts at 94 index–prime pairs for the first crossing, 52 lifted branch pairs and 57 simple discriminant zeros |
| Middle coefficient | All 49 odd indices from 5 through 101, including eight dyadic cases, and 35 signed graph orders |
| Residual block systems | 64 partitions across six cases. The first elementary symmetric function excludes 60, the second excludes three and the two-block obstruction excludes one |
| Degrees two through four | Candidate linear factors, cubic discriminant and square tests, quartic resolvent and the three remaining coefficient obstructions |

The finite partition enumeration is exhaustive for its stated residual
cases. The chapter also gives hand calculations for them. The other finite
experiments check identities or examples and impose no upper bound on the
theorems. All four scripts join the existing release workflow.

## Web checks

The new chapter links to both companion chapters. Its eight sections,
11 numbered equations and eight source entries have direct links. The page
contains a worked example comparing the two groups in degree six. At widths
390 and 1340 pixels the chapter displayed 831 mathematical expressions,
including 54 displays, with no page overflow or overlapping equation tags.
The table of contents displays each section number once.

The rebuilt site has 503 scoped records and 121 proof chapters. The local
validation covered 227 pages, 19,009 local links and assets, 9,812 external
URL references, citation keys and math rendering. All 55 JavaScript tests
passed. The URL counts measure references in the build. They do not imply
that every external page has been fetched. The release verifier separately
compares all deployed HTML and five display assets with the build and
requires 404 responses for 332 paths excluded from the website.
