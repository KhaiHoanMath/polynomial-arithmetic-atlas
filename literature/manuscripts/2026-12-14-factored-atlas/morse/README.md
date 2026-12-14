# Complete groups of scaled rational fibers

Theorem 4.1 of `morse_scaled_fibers.tex` and its PDF treats every
rational map `G=U/V` of degree `d>=2` for which each finite branch
fiber has exactly one ramified point of index two, provided a
nonzero finite branch value exists. For levels in the coefficient
field whose pairwise ratios are not roots of unity, and every
positive `s`, the complete displayed factors `U-delta_i*t^s*V`
are geometrically irreducible of degree `d`, their joint group is
`S_d^r`, and the coefficient field is the exact field of constants.
This includes every simply branched rational map of degree at least
three and every infinite-order base `q` with any finite set of
distinct integer exponents in the levels `D*q^m`.

The proof orders the levels by a real character on a finitely
generated multiplicative group modulo its torsion. Every next level
then has a private nonzero branch. Its inertia is a transposition,
whose normal closure in `S_d` is the whole group. This proves both
independence of the factor fields and persistence under every
parameter power, even when the other branch values overlap or zero
is a critical value.

For example, every
`product_j (X^3+X-2^j*t^s*(X^2+2))` has full group `S_3^n` and
exact constants Q. The proof includes source-infinity branch points,
generic degree and coprimality, and the complete arithmetic action.

`morse_scaled_fibers.tex` and `morse_scaled_fibers.pdf` classify

\[
\prod_{j=0}^{n-1}(X^d-X+c-Dq^jt^s)
\]

for every `c in Q`, `q,D in Q*`, `d>=2`, and `n,s>=1`.

Outside `(d,c)=(2,1/4)`, every distinct displayed factor is
geometrically irreducible. Their joint group is the full product of
the symmetric groups, except that `c=0`, odd `d`, `q=-1`, `n>=2`
has two opposite factors sharing a single symmetric splitting field.
All these fields have exact constants Q. The quadratic-square
boundary includes complete odd/even parameter-power cases, exact
constant fields, every rational factor, and all sign actions.

The additional argument for finite-order rational bases is that a
nontrivial rational ratio of two
critical values at nonzero rational `c` would put all conjugates of
a pure radical on two distinct circles. Their intersection gives
degree at most two, excluded by a norm calculation. This removes
all size restrictions on `q` and `c`.

The regular Morse-product theorem is credited to Serre and to
Nguyen-Dang, *Galois groups of Taylor polynomials: prescriptions and
arithmetic families*, Lemma 2.4(i). The report reproduces the needed
proofs, and states the precise map into the Atlas zero-shape big
q-Laguerre record: its indexing starts at 1, whereas this chapter
starts at 0, so take `a=D*q^(-1)*t^s`.

`verify_morse_scaled_fibers.py` records exact finite diagnostics in
`morse_scaled_fibers_certificates.json`:

- 15 symbolic discriminant identities;
- 360 scaled-branch checks and 312 further small-coefficient,
  near-one-base, and shared-field checks;
- 10 source fractional-linear identities;
- 8 quadratic-square boundary factorization checks;
- 5 independently calculated specialized pairs with joint groups
  `S_d x S_d`, for `d=2,...,6`.

`verify_morse_extremal_branches.py` additionally certifies 32 private
branch steps in eight examples with overlapping branch sets or a
zero critical value, and the exact critical/branch polynomials of
the nonpolynomial rational example. Its output is
`morse_extremal_branch_certificates.json`.

These computations test formulas; the unbounded results are proved
in the report. The final artifact manifest records the hashes of
the current manuscript, PDF, verifier, and certificates.
