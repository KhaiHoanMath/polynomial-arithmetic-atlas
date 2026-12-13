# Provenance: zero-base rational cyclic-cover appendix

The companion zero-base shifted-power note determines
`R_n(B+X^d)-t^b R_(n-1)(B+X^d)` for every complex coordinate shift,
including the complete arithmetic groups when B is rational. Its
exceptional rational norms are only +1 and -1.

The appendix `zero_base_cyclic_cover_appendix.md` retains the already
proved symmetric seed and Kummer descent and adds every normalized
two-point cyclic parameter cover with rational branch points. Parameter
translation to `R_n(B)/R_(n-1)(B)` can now create a norm equal to an
arbitrary nonzero rational number times `t^b`. The complete constant
degree and arithmetic action therefore require a general rational
radical calculation, supplied in Sections 2, 3 and 5.

The calculation is fully evaluated: writing `|epsilon|=q^g` with the
valuation gcd of q equal to one reduces every possible cyclotomic
radical to a rational or quadratic radical times a root of unity.
The two possibilities for cancellation when the sign is negative are
separated. The resulting group is given by an explicit congruence on
the sum of root rotations; no Galois group of an auxiliary number field
or unspecified Kummer rank is left as an input.

Brian Conrad's author-hosted primary lecture note, *Quadratic characters
associated to quadratic fields*, proves the only new external input:
quadratic cyclotomic inclusion and the corresponding Kronecker
character, in Lemma 1.1 and Theorems 3.3–3.4:
https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf
The source was directly opened and read on 13 December 2026.

The complete proof is unbounded. The checker independently factors
28 selected binomials over exact cyclotomic number fields, checks 10,234
parameter cases, 97,266 odd-lift identities and 1,311,586 cocycle
identities, and confirms the three explicit nonunit-norm examples.
These diagnostics do not replace any infinite-range proof step.

No historical-priority claim is made. The original recurrence, symmetric
seed, Kummer duality and quadratic character theory are established
results. The appendix is an explicit transfer and classification within
the newly stated normalized family. It does not assert the same
arithmetic constants for an arbitrarily rescaled parameter cover.
