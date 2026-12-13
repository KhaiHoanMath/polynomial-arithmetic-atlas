# Independent proof audits during research round two

## Higher-order Eulerian parameter covers

Audited `eulerian/eulerian_rational_parameter_groups.md` through every
theorem, including the later natural Chebyshev corollary. No substantive
gap found.

Checked the linear-parameter coefficient identity and Newton-polygon
prime-cycle argument, the transition from arithmetic primitivity and
a geometric transposition to both symmetric groups, the singleton
pole giving full Kummer independence, and every mixed character in
the branch-support argument. The no-perfect-quotient lemma and the
Lüroth intersection criterion are valid. The three index-three
constant square classes are exactly \(2\eta,2\eta,\eta\); their
normalizations and conductor actions are correct.

For the later natural Chebyshev corollary at indices two and three,
the powered seed branch set and the dihedral normal-closure branch
set meet only at infinity. Their Galois intersection would thus be
a one-branch cover of a rational curve, excluded by Riemann–Hurwitz.
The full groups and constants persist in every index at least two.

## Binomial-tree rational-potential theorem

Audited `combinatorial/binomial_tree_groups.md`, including all real
shifts in the geometric theorem. The newest critical value supplies
a single child transposition and the induction gives the full binary
tree group. The pole-pair orbit graph is connected exactly inside
the canonical minimal-pole-depth blocks; its edge relations force
the entire Kummer relation module. Cyclic descent, all rational-shift
cases and the common block norm give the asserted exact arithmetic
actions and constants. The only requested correction was the real
parameter-domain wording in the geometric normal form; it was made.

## Binomial-tree unit potentials and every dyadic input power

Audited `combinatorial/binomial_unit_potentials.md`, including the
final extension to every \(d=2^k\). No substantive gap found.

The pairwise coprime critical norms give independent rational square
classes. The invariant-vector lemma for a transitive two-group makes
the norm test sufficient, and the abelianization of the complete
binary tree group lists all possible quadratic subfields at each
induction stage. This proves the full arithmetic tree group.

The modulo-two child equations stay separable and nonzero, so the
spectral splitting field is unramified at two. Its intersection with
the totally ramified dyadic cyclotomic field is therefore rational.
Every representative square relation after cyclotomic base change
would descend to one of \(1,-1,2,-2\) times a square. Unit valuations
exclude the two classes involving two, and independent real signature
changes exclude the remaining nonempty relations. Surjectivity of
the dyadic Kummer subgroup modulo two implies the whole group, by
the finite abelian two-group version of Nakayama's argument. Thus
the degree is exactly \(d^{N/2}\). Pair products are primitive
\(2d\)-th roots of unity and give precisely the displayed common
sibling-sum condition. The order comparison, faithfulness and
transitivity are correct; the plus and minus splitting fields coincide.

The Jones–Manes primary paper was independently opened at the
publisher URL <https://ems.press/content/serial-article-files/43345?nt=1>.
Corollary 5.14 explicitly includes \(k=1\), and Proposition 4.1
identifies the first-level kernel with the full subtree automorphism
group. Lemma 3.6 explicitly credits the two-group invariant-vector
lemma to Stoll. The conjugacy \(H(iX)=i(X+X^{-1})\) and removal
of the rational first-level split yield the unpowered unit-potential
theorem as claimed. The self-contained proof remains useful without
a novelty claim.
