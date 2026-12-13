# Complete Galois groups in six uniform scopes

Research and review dated 13 December 2026; baseline commit `d0451a7`.

## Baseline and selection

The baseline catalogue had 714 scoped records. Filtering for proved
irreducibility/factorization and an incomplete Galois status yielded 76
records, preserved in the
[candidate inventory](../../scripts/galois_completion_20261213/baseline_candidate_inventory.json).
These are scoped records, not 76 distinct irreducible families: some entries
state a factorization criterion or retain a fixed factor.

The arithmetic candidates included Perron trinomials, Mignotte root-separation
polynomials, Schur falling-factorial perturbations, logarithmic Taylor
polynomials and third derivatives of geometric sums. The function-field
candidates included Laguerre compositions, exceptional fixed bases of big
q-Hermite polynomials and one moving graph potential. Six complete scoped
classifications are added below.

## 1. Perron coefficient valuation three

For every integer \(n\ge2\) and odd integer \(a\) with
\(\gcd(n,a)=1\), both
\[
 X^n+8aX+1,\qquad X^n+8aX^{n-1}+1
\]
are irreducible with group \(S_n\). The principal additional range has
common divisor eight and allows arbitrary odd multipliers. The smaller
dyadic degree valuations are also proved directly.

The mathematical review checked the transposition subgroup and block field;
the dyadic Eisenstein clusters; every root-distance polygon; the passage from
invariant balls to intermediate fields; all relative different exponents;
the tame normal closure of the deepest cluster; its wild uniformizer break;
and both conjugate-compositum Herbrand steps. Jones's slope convention is
explicitly distinguished from the standard upper-break convention.

Harbater's degree-272 theorem and the three unconditional root-discriminant
thresholds were checked in primary sources. A polynomial norm identity
modulo 16 excludes the only possible real quadratic block field. No finite
Galois-group list is needed for the unbounded theorem. Six Frobenius
certificates provide independent examples.

Full proof: [coefficient valuation three](../../scripts/galois_completion_20261213/classical/perron_common_eight.md).

### Additional complete Perron scope: coefficient sixteen

For every \(n\ge2\) with \(v_2(n)\ne4\), the polynomials
\(X^n\pm16X+1\) and their reciprocals have group \(S_n\). This
excludes precisely the residue class \(n\equiv16\pmod{32}\); no conclusion
is claimed there by this theorem.

The low dyadic degree valuations give last upper break at most three. For
\(v_2(n)\ge6\), the deepest cluster and three quadratic descents give
last upper break at most \(22/7\). The resulting root-discriminant bounds
put the transposition quotient below Harbater's threshold. At \(v_2(n)=5\),
the last upper break is at most \(10/3\) and tame inertia divides three.
Unconditional Odlyzko bounds leave only the non-2 orders 288 and 384;
Burnside's theorem and a faithful Sylow action exclude both. The remaining
real quadratic field is excluded by a complete integer coefficient tree for
all even \(n>26\), and five modular certificates handle the finite bridge.
The tree has exactly \(4,7,16,17,25,38,50,8,4,3,2,1,0\) surviving
prefixes through level 13. An independent enumeration using the other
coefficient variable reproduced every count and the unique level-12 prefix.
All 27 modular factors in the finite bridge were independently replayed.

Full proof: [coefficient sixteen](../../scripts/galois_completion_20261213/classical/perron_sixteen.md).

## 2. Laguerre and every normalized rational branch pair

Let \(\mathcal L_n(Y;s)=(-1)^nn!L_n^{(s)}(Y)\). The normalized
cyclic parameter covers
\[
 s=\lambda+t^b,
 \qquad s=\frac{\lambda-\mu t^b}{1-t^b}
\]
treat every pair of distinct rational branch points. The group of
\(\mathcal L_n(X^d;s)\) is the full cyclic wreath product for every
\(n\ge6\). A seven-row exception table determines every smaller degree,
all arithmetic actions and every constant field. The degree-one binomial
boundary is fully factored.

The proof derives the complete finite branch set from Schur's classical
discriminant, including its monic resultant derivation. It evaluates every
character of \(C_d^n\rtimes S_n\), including inertia at infinity, and
classifies those supported in two points. Explicit eigenvectors identify
every common quadratic or quartic subfield. Arithmetic degree bounds exclude
additional constants. The displayed normalization fixes the scalar
multiplier; arbitrary rational twists are not silently included.

For every \(m\ge1\), the polynomial
\[
 (1-t^{4m})^2X^8-2(1-t^{4m})X^4+t^{4m}
\]
is irreducible over \(\mathbb C(t)\), with geometric group \(Q_8\),
arithmetic order 16 and exact constants \(\mathbb Q(i)\). The proof
displays the full root permutations and quaternion relations.

Full proof: [normalized cyclic covers](../../scripts/galois_completion_20261213/geometric/laguerre_cyclic_covers.md).

## 3. Zero-base big q-Hermite: every shift and both powers

For \(R_j(Y)=U_j(Y/2)\), every
\[
 R_n(B+X^d)-t^bR_{n-1}(B+X^d),\qquad n\ge2,
\]
is geometrically irreducible. Its exact group is the \(S_n\) block
action with rotation sum zero modulo \(h\), where \(h=d\) at a
denominator zero, \(h=\gcd(d,b)\) at a numerator zero and \(h=1\)
otherwise. At every rational shift the arithmetic action and cyclotomic
constants are explicit; only \(0,1,-1\) can require exceptional rows.

The consecutive-degree rational-pencil lemma evaluates every multiplicative
relation from singleton or paired valuations at infinity. Cyclic eigenspace
descent proves necessity and sufficiency after the parameter power. No
unknown Kummer rank is left. The seed critical-point calculation and separate
binomial boundary were also checked.

Full proof: [all shifts and powers](../../scripts/galois_completion_20261213/geometric/zero_base_shifted_powers.md).

## 4. Central potentials on every even path

For \(P_j(Z)=U_j(Z/2)\), every
\[
 P_{2r}(X^a)-T^mP_r(X^a)P_{r-1}(X^a),\qquad r,a,m\ge1,
\]
is irreducible over \(\mathbb C(T)\). The seed group is
\((S_r\times S_r)\rtimes C_2\). Exactly one rotation-sum relation
occurs when \(r\) is odd, and one in each block when \(r\) is even.
Every arithmetic action and cyclotomic constant field is explicit.

A strict circle inequality separates the critical values of the inner
Chebyshev quotient from their negative reciprocals. The two splitting fields
are then disjoint, by their disjoint branch sets. Infinity valuations give
the complete radical relation module. The zero fiber is unramified, proving
preservation under every parameter power.

Full proof: [even paths and powers](../../scripts/galois_completion_20261213/combinatorial/central_path_power_groups.md).

## 5. Central odd-path moving factors

Put \(D_n(Z)=2T_n(Z/2)=P_n(Z)-P_{n-2}(Z)\). Every
\[
 D_n(B+X^d)-T^mP_{n-1}(B+X^d),\qquad n\ge2,
\]
is irreducible over \(\mathbb C(T)\), for every complex shift and both
positive powers. The full odd-path characteristic polynomial also has a
fixed Chebyshev factor, separately identified in the statement.

A positive-residue expansion puts each critical point and its value in the
same half-plane. A quadratic critical-point relation then proves that all
critical points are simple and have distinct values, giving seed group
\(S_n\). The complete valuation and cyclic-eigenvector argument gives
every shifted power group.

All rational exceptional shifts and signs are explicit. At denominator zeros
the exact constants are \(\mathbb Q(\zeta_d,(\pm2)^{1/d})\), of
degree \(d\varphi(d)/\kappa_d\), where \(\kappa_d=2\) exactly
when \(8\mid d\). The proof excludes fourth roots of \(\pm2\)
from abelian fields and evaluates the remaining quadratic characters.

Full proof: [odd-path moving factors](../../scripts/galois_completion_20261213/combinatorial/central_odd_path_power_groups.md).

## Shared half-plane criterion

For every \(n\ge2\), \(m\ge1\), and real
\(0\le c\le(2n+1)/(2n-1)\), the pencil
\(P_n(Z)-cP_{n-2}(Z)-T^mP_{n-1}(Z)\) has geometric group
\(S_n\); at rational \(c\), the arithmetic group is also \(S_n\).
The proof includes the endpoints and verifies the two unramified fibers.
The same appendix classifies the cubic for every complex \(c\): at
\(c=-1\) it splits as \((Z^2-1)(Z-T^m)\); at \(c=7\) it is
irreducible with group \(C_3\); all other parameters give \(S_3\).
The cyclic example is a moving factor for a tree with eight two-edge arms.
It obstructs extending the symmetric conclusion to arbitrary one-potential
trees. This is a shared proof method and boundary example, not an additional
catalogue-family claim.

Full proof: [half-plane criterion](../../scripts/galois_completion_20261213/combinatorial/half_plane_criterion.md).

## Rational cyclic-cover supplement

The zero-base theorem also extends to every rational coordinate shift and every normalized cyclic cover with two rational branch points. A finite branch pair gives the full semilinear wreath group unless the shift is a denominator zero. The exceptional affine pair is exactly \(\{P(B)/Q(B),\infty\}\). The proof evaluates the full geometric kernel and the constants \(K=\mathbb Q(\zeta_d,\epsilon^{1/h})\) for arbitrary nonzero rational \(\epsilon\), using a complete valuation-and-quadratic-conductor table. The corresponding Kronecker-character congruence gives every arithmetic permutation, including the negative half-power cancellation \((-4)^{1/4}=1+i\).

Full proof: [rational cyclic-cover supplement](../../scripts/galois_completion_20261213/geometric/zero_base_cyclic_cover_appendix.md).

## Primary sources and attribution

The individual proofs and their source-comparison notes record the precise
inputs. Primary sources inspected include:

- Osada, *The Galois groups of the polynomials x^n+ax^s+b, II*, Tohoku
  Mathematical Journal 39 (1987), 437-445: Lemmas 6-7 and the transposition
  subgroup method. [Primary PDF](https://www.jstage.jst.go.jp/article/tmj1949/39/3/39_3_437/_pdf/-char/en).
- Harbater, *Galois groups with prescribed ramification*, Contemporary
  Mathematics 174 (1994), 35-60, Theorem 2.25, preprint page 23.
  [Author's preprint](https://www2.math.upenn.edu/~harbater/amsppre.pdf).
- Jones, *Number fields unramified away from 2*, Journal of Number Theory
  130 (2010), 1282-1291: Proposition 1.2, Section 2 fact (3) and Table 1.
  [Author's PDF](https://hobbes.la.asu.edu/papers/awayfrom2.pdf).
- Odlyzko, *Discriminant bounds*, unconditional Table 2 and its description (ii): all-signature bounds at degrees 200, 260, 300, 360, 400, 480 and 600. [Primary table](https://www-users.cse.umn.edu/~odlyzko/unpublished/discr.bound.table2).
- Conrad, *Quadratic characters associated to quadratic fields*, Lemma 1.1 and Theorems 3.3–3.4: quadratic conductors and character actions. [Author's notes](https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf).
- Hajir, *On the Galois group of generalized Laguerre polynomials*, JTNB
  17 (2005), 517-525: equation (1.1), printed page 518, attributing the
  monic discriminant to Schur.
  [Primary PDF](https://ftp5.gwdg.de/pub/EMIS/journals/JTNB/2005-2/article6.pdf).
- Koekoek and Swarttouw, *The Askey-scheme of hypergeometric orthogonal
  polynomials and its q-analogue*: equation (3.18.4), printed page 104.
  [Authors' report](https://tudelft.roelofkoekoek.nl/documents/as98.pdf).
- Kempton, Lippner and Yau, *Perfect state transfer on graphs with a
  potential*, Quantum Information and Computation 17 (2017), 303-327:
  Lemma 3.2 and the path factorization.
  [Primary preprint](https://arxiv.org/pdf/1611.02093).
- NIST DLMF, Sections 18.2, 18.5, 18.8 and 18.9: classical identities and
  simple orthogonal-polynomial zeros. [DLMF](https://dlmf.nist.gov/18).
- Lenstra, *Galois Groups of Radical Extensions*, Theorem 1.1: Kummer
  duality. [Author's text](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf).

The added deductions are proved Atlas results in the stated scopes.
No claim of historical priority, external refereeing or Lean formalization
is made.

## Verification and publication

The [reproduction guide](../../scripts/galois_completion_20261213/README.md)
lists all exact checks. Every proof received additional independent
mathematical readings of its critical steps. The original five suites passed locally:
8,128 Perron binomial valuations, 96 dyadic polygons, six separate modular
certificates; 346,112 Laguerre character-intersection cases; 160 big-q-Hermite
arithmetic actions; and 174 central-path group cases, alongside the symbolic
identities, constant-field characters and exceptional-boundary checks.

Six new scoped entries and eight full proof chapters (including a shared method and the cyclic-cover supplement) are added, giving 720
catalogue records and 871 proof chapters at this baseline. Existing proofs
and anchors are retained. The two base fields, parameter transcendence and
every low-degree exception appear in the catalogue and family summaries.
Site build, link and mathematical-markup checks, catalogue interactions and
lossless family organization are validated separately. The coefficient-sixteen suite additionally verifies its complete coefficient tree and all five finite bridge certificates. The cyclic-cover supplement checks 28 binomial factorizations, 10,234 arithmetic cases and 1,311,586 cocycle identities. Both CI workflows
retain their previous gates and add the new exact suites.

## Remaining scope

No completion is claimed for all logarithmic Taylor polynomials, all Schur
falling-factorial perturbations, all third derivatives of geometric sums or
all Mignotte integral parameters. The unrestricted Perron problem, arbitrary
noncyclic Laguerre parameter maps, arbitrary fixed nonzero q-bases and
arbitrary graph vertices remain outside the additions. Numerical
specialization can lower a function-field group or cause reducibility.
