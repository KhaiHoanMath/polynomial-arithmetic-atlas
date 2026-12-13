# Central-path proof: source and scope comparison

This note separates established ingredients from the deductions made in
`central_path_power_groups.md`. It makes no historical priority claim.

## Exact earlier Atlas scope

The entry `one-moving-graph-potential`, introduced in
`content/named-updates/2026-12-11-uniform-families/`, treats a fixed
matrix with one moving diagonal entry. The graph characteristic pencil
is linear in the independent potential; removing its polynomial gcd
determines every fixed factor and an irreducible moving factor. Its
general Galois-group record is partial. Later rational-substitution
entries provide structural procedures, without evaluating every group's
relations for every graph.

The present proof completes the central vertex on every even unweighted
path, every positive coordinate power, and every positive parameter
power. Its geometric and arithmetic actions, constant fields, and group
orders are explicit. It does not change the unresolved arbitrary-graph
scope. Rational numerical specializations of the potential are outside
the theorem; a reducible specialization is displayed in Section 8.

## Independently inspected primary sources

| Source | Exactly what it supports | What it does not supply here |
|---|---|---|
| NIST DLMF §18.9, Table 18.9.1, <https://dlmf.nist.gov/18.9> | Chebyshev recurrence, normalization, standard derivative background | The central-path Galois groups |
| H. W. Lenstra, *Galois Groups of Radical Extensions*, Theorem 1.1, <https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf> | Kummer duality once all multiplicative relations have been determined | The relation module for this family |
| M. Sawa and Y. Uchida, *Discriminants of classical quasi-orthogonal polynomials with application to Diophantine equations*, J. Math. Soc. Japan 71 (2019), 831–860, <https://doi.org/10.2969/jmsj/79877987> | Related earlier discriminant calculations for adjacent classical orthogonal polynomials | No central-path group theorem is attributed to it |
| R. Bacher, *Counting Invertible Schrödinger Operators over Finite Fields for Trees, Cycles and Complete Graphs*, Electron. J. Combin. 22(4) (2015), P4.40, <https://doi.org/10.37236/5183> | Introduction defines graph Schrödinger operators as diagonal perturbations of adjacency matrices | The paper's enumerative finite-field results do not establish the characteristic-zero Galois groups here |

Bacher's primary PDF was inspected at
<https://www.combinatorics.org/ojs/index.php/eljc/article/download/v22i4p40/pdf/>.
Its publication date is 11 December 2015. The relevant introduction is on
the first page. Lenstra's Kummer theorem is Theorem 1.1 on the first page.
The graph identity in Section 2 of the proof is instead derived directly:
determinants are affine in one diagonal entry, and deleting that central
vertex leaves paths of orders r and r−1. Hence its provenance is an
explicit elementary derivation, not an unverified citation.

## Deductions proved in the accompanying note

The proof derives the exact critical-point identity for the endpoint
Chebyshev ratio; its strict critical-value annulus; disjointness of the
two normal-closure branch sets; the full wreath action on the seed roots;
the complete valuation relation lattice for every coordinate exponent;
the arithmetic constant fields and congruences; and preservation under
every positive power of the parameter. The finite verifier is only a
replay of displayed identities and selected examples, not an input that
extrapolates to unbounded degree.

Searches for the characteristic polynomial of a path with one central
potential and for its Galois group did not identify a source stating
this precise theorem. This observation is not a claim of novelty; the
proof is presented as a self-contained completion of the recorded Atlas
scope with the established ingredients explicitly attributed.

## Additional central odd-path theorem

`central_odd_path_power_groups.md` treats the moving factor for every
central potential on an odd path. It includes arbitrary complex shifts
and both positive powers geometrically; for rational shifts it evaluates
every arithmetic action and constant field. The full graph
characteristic polynomial retains the explicitly displayed fixed factor.

The primary source M. Kempton, G. Lippner and S.-T. Yau, *Perfect state
transfer on graphs with a potential*, Quantum Information and Computation
17(3–4) (2017), 303–327, DOI
<https://doi.org/10.26421/QIC17.3-4-7>, supplies the already established
graph reflection factorization. Lemma 3.2, equations (3) and (5), of the
inspected author preprint <https://arxiv.org/pdf/1611.02093> give the
tridiagonal recurrence and odd-path factorization. The primary publisher
page <https://www.rintonpress.com/journals/doi/QIC17.3-4-7.html> confirms
the publication details. The Galois-group result is not attributed to
that paper.

DLMF <https://dlmf.nist.gov/18.8>, Table 18.8.1, row 5, provides the
Chebyshev first-kind differential equation. The accompanying proof
derives from it the rational critical equation and uses the positive
residues to exclude repeated critical values and higher ramification.
This gives the base group in all degrees. The complete radical relation
calculation is reproduced from the companion rational-pencil lemma;
the arithmetic radical constants of norm ±2 are evaluated directly,
including the exceptional parity condition precisely when 8 divides the
coordinate exponent. No unresolved constant-field or relation-rank
condition remains in the rational-shift theorem.
