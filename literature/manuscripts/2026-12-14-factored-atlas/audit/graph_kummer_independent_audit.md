# Independent audit: graph Kummer groups and positive rational constants

**PASS. No substantive mathematical correction needed.** The positive
arithmetic section now explicitly assumes a nonempty edge set; the
separate empty-graph statement gives the trivial group correctly.
Reviewed source: `../report/graph_kummer_method.tex`.

Private leaf valuations prove forest independence for composite as
well as prime radical degrees. Fundamental circulations telescope
to the cycle constants and have an identity submatrix on the chords.
Subtracting their chord coefficients from any relation leaves a
forest relation, hence zero. This gives every relation, not merely
a lower bound. Coincident parallel edges are correctly synchronized
by the cycle characters, including roots of unity in their chosen
labels; merging their factors preserves faithfulness.

The splitting field visibly contains the cyclotomic constants and
cycle radicals. Choosing forest roots and recovering every chord
from its cycle expresses the whole field with degree at most d^r
over those constants. Geometry attains that bound, excluding any
larger constant field. The affine cycle equations have exactly d^r
solutions over each constant automorphism, proving every stated action.

For positive rational cycle constants, the prime relation subgroup
is exact. A positive radical in a cyclotomic field generates a real
Galois subfield of an abelian extension. Its conjugates are real roots
of the same binomial and hence only itself and its negative. Its
square is rational. Thus d divides twice every reduced prime exponent:
all vanish for odd d; for even d each is zero or d/2. The remaining
relation is exactly a quadratic radical whose fundamental discriminant
divides d. Moree, arXiv:math/0405527, Lemmas 1-2 (pp.4-5), was
independently opened and confirms both the conductor criterion and
Kronecker character. Those lemmas are unconditional; no GRH is used.

The relative constant degree is therefore |B|/|B intersection R|,
equivalently |B+R|/|R|. Appending a basis of R and applying integer
Smith form is valid modulo every composite d: each nonzero Smith
entry s contributes d/gcd(d,s). In the prime-radical field the
conductor relations give exactly the affine parity conditions.
Restriction to cycle radicals is A^T on phases, with precisely the
stated kernel. Zero-row and zero-cycle cases are included.

The independent audit computes actual primitive-element degrees for
(d; constants)=(4;4,12), (8;4,9), (10;25,125),
(3;4/9,8/27), and (6;1), obtaining 16,32,20,6,2 respectively.
These match independent class enumeration and Smith forms. All
quotiented constant actions and their compositions are checked.
The combined Morse/graph audit passes **2,879 exact checks**, covering
cyclotomic quadratic relations, noninjective restriction, denominator
valuations, and the no-prime boundary. The written proof covers all
graphs and degrees independently of these finite diagnostics.
