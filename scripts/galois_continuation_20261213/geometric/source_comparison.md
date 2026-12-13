# Scope and source comparison for the geometric second-round results

Prepared 13 December 2026. These are scoped proof additions, with no
historical-priority claim. Broad predecessor records retain their
partial status outside the parameters treated here.

## The explicitly partial continuous big q-Hermite predecessor

The Atlas record
`continuous-big-q-hermite-fixed-complex-base-polynomial-compositions`
has irreducibility status **Proved** and Galois status **Partial**.
Its checked source is
`content/named-updates/2026-12-12-galois-ii/continuous-big-q-hermite-exceptional-bases.json`.
Its group statement excludes a finite exceptional set of fixed bases
and directs the reader to branch generators for the remaining cases.

The quadratic-seed proof now evaluates every rational fixed base
\(q\notin\{0,1\}\), every rational spectral shift, and every
positive coordinate and parameter power. It identifies both exact
exception mechanisms and proves the full Kummer relation module.
Every polynomial in the scope remains geometrically irreducible.
Constant fields and arithmetic actions are explicit, including the
distinction between geometric Klein-four and arithmetic dihedral
quartics. It does not claim a classification at higher seed degree
for every other nonzero base.

The all-degree base-minus-one companion starts from the known
periodic factorization. The predecessor complete-period record says
explicitly that the joint action with the residual at an incomplete
period requires a branch calculation. At order two the new note
performs that calculation uniformly, using a place unramified in one
splitting field and totally ramified in the other. It records the
shared cyclotomic multiplier, so the arithmetic answer is not merely
an unjustified product of the two separate arithmetic groups.

The recurrence is classical. Koekoek–Swarttouw equation (3.18.4),
printed page 104, and Floreanini–LeTourneux–Vinet equation (13)
were inspected for normalization. The current monic variable is
\(Y=2x\). Their papers are not cited as sources for the new scoped
group computations.

## Laguerre beyond the normalized multiplier-one predecessor

The first-round record `laguerre-normalized-cyclic-parameter-covers`
already gives the geometric character-support table for rational
branch pairs at multiplier one. The cyclic-cover note retains every
\(\eta\in\mathbb Q^*\), proves the rational normal form, and
handles conjugate nonrational branch points by branch disjointness.
The arithmetic additions are completely evaluated constants and
root actions, including negative-radical cancellation and arithmetic
irreducibility in geometrically split cases. The regular \(A_4\),
regular \(A_5\), and twisted quaternionic octics are explicit
consequences, with no claim of new inverse-Galois realizations.

The high-index corollary uses the branch-support method proposed in
the simultaneous Eulerian investigation. A nontrivial intersection
with a rational Galois closure would yield a cyclic rational subcover,
which must have two branch points. At index at least six the seed
has no such character. This covers every genus-zero geometric Galois
closure, and does not cover arbitrary rational parameter maps.

The Chebyshev companion determines every index for the exact parameter
\(T_b(t)\). Its dihedral normal closure shares only \(-1\) and
infinity with the seed branch set. The intersection is consequently
cyclic, and the exhaustive support table leaves only the specified
low-index quadratic drops. The constants and their conductor-eight
action are explicit. Rational source changes preserve this theorem;
arbitrary target changes require a separate branch comparison.

Schur's discriminant is taken from the inspected equation (1.1) of
Hajir, JTNB 17 (2005), printed page 518. Schur's original paper was
not inspected. Conrad's quadratic-character note supplies the exact
conductor criterion and Kronecker action. The degree-one binomial
boundary uses the classical Vahlen–Capelli criterion as stated in
Koley–Reddy, arXiv:2006.03787v1, Theorem 1; attribution is retained.

## Independent review and exact diagnostics

All four proof notes received independent audits from the combinatorial
agent. The reviews checked rational normal forms, every multiplier
constant, quartic actions, Kummer relations, complete exception loci,
joint-field disjointness, and arithmetic irreducibility. The one
wording correction made the unramified degree-one map explicit in
the nonrational-branch example. No substantive proof gap was found.

The standalone SymPy script `verify_geometric_round2.py` checks
Schur discriminants, the small-degree square classes, explicit
alternating examples, quaternionic permutations, exact finite relation
modules, recurrence and cyclotomic factorizations, and Chebyshev
identities. Its rational specialization computations concern only
their exact examples. Every unbounded conclusion rests on the written
proofs. The results are written to `geometric_round2_checks.json`.

`build_geometric_assets.py` creates four MathJax HTML fragments and
four draft catalogue records. It writes only inside this assigned
directory. Shared-site integration remains with the parent agent.
