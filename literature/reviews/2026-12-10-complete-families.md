# Complete fixed families and power compositions — 10 December 2026

This continuation supplies five proof chapters and twelve complete scoped
catalogue records. Records count parameter scopes and related normalizations;
they do not count distinct discoveries. In particular, the Newman pentanomial
theorem is the first of the six Stern seed composition theorems and its
reciprocal. The rook theorem transfers a published Laguerre theorem. The broader
arbitrary-parameter entries retain their existing partial statuses.

## 1. Every power substitution for six Stern seeds

For `h = 13,21,29,33,37,41`, put `d=(h-1)/2` and `f_h(X)=a(h;X)` in the
Dilcher–Stolarsky normalization. Every `f_h(X^m)`, `m>=1`, is irreducible. Its
translation subgroup is the kernel of the sum map `(Z/mZ)^d -> Z/mZ`.
The quotient is the compatible symmetric and cyclotomic action: it is
`S_d x (Z/mZ)^×` unless the quadratic discriminant conductor divides `m`,
when the sign of the permutation equals the quadratic character of the
cyclotomic component. The proof identifies every permitted root transformation,
so the claimed semidirect product is established by equality of orders.

The six exact fundamental discriminants are:

| Seed | Degree | Fundamental discriminant |
| ---: | ---: | ---: |
| 13 | 6 | -36235 |
| 21 | 10 | -37357124635 |
| 29 | 14 | -550035724545347 |
| 33 | 16 | 41573857690994994641 |
| 37 | 18 | -211452933725746484806451 |
| 41 | 20 | 198318926049858266569807861585 |

The proof uses exact norm-residue witnesses for every prime exponent below
`4d`. All larger primes are excluded as proper powers in the root field by
the strict root bound `|alpha|<2` and Dimitrov's lower bound
`house(beta)>=2^(1/(4d))`. Coprime-degree norm descent transfers this obstruction
to the splitting field with the relevant roots of unity. A separate centrality
argument and the vanishing of alternating-group coinvariants show that every
cyclotomic base change preserves the full radical rank. Prime-power Kummer
induction then covers arbitrary positive `m`.

The independently reviewed points were the norm-descent degree, the relation
module when the exponent prime divides the seed degree, the full cyclotomic
intersection, the root-of-unity ambiguity in higher-power induction, and the
quadratic-conductor correction. The discriminants are computed by exact
Sylvester determinants; squarefreeness is proved by complete factorizations
whose prime factors have recursive Lucas certificates.

Primary inputs:

- [Dimitrov, Theorem 1](https://arxiv.org/pdf/1912.12545), and the
  [Annals record](https://annals.math.princeton.edu/articles/22975), accepted
  27 August 2026. The precise bound used is unchanged between the stated
  primary theorem and the acceptance-page abstract.
- [Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf),
  Theorem 5.30 and Remark 5.32: the Kummer degree correspondence.
- [Conrad, quadratic characters](https://math.stanford.edu/~conrad/248APage/handouts/quadchar.pdf),
  Lemma 1.1 and section 3: the quadratic Gauss sum and conductor.
- [Dilcher–Ericksen (2014)](https://cm.osu.cz/sites/default/files/contents/22-1/cm022-2014-1_77-102.pdf),
  the defining recurrence and earlier Stern results. Their
  [2015 generalized-Stern paper](https://math.colgate.edu/~integers/p50/p50.pdf),
  section 2.4, includes the relevant pentanomial seed but supplies partial
  results in its broader parameter problem.

The complete Newman specialization is
`1+X^m+X^(2m)+X^(5m)+X^(6m)`, together with its reciprocal, for every `m>=1`.
The group order is `720 phi(m) m^5`, divided by two exactly when `36235 | m`.
No conclusion about arbitrary five exponent patterns is asserted.

## 2. Jacobi endpoint parameters six through nine

The new chapters complete parameters `6,7,8,9` in every degree, with both
orientations `(a,0)` and `(0,a)`. The only reducible quotient is the parameter-six
quadratic, whose two rational linear factors are displayed. Every other new
quotient has the full symmetric group. Combined with the preceding five
parameter chapters, this gives a complete classification at all endpoint
parameters one through nine.

The associated Zernike residuals at orders seven, eight and nine always have
the full signed symmetric group. At order six the quadratic quotient gives
`(3X^2-2)(15X^2-14)`, with group `C2 x C2`; the degree-eight and degree-twenty
residuals have the exact parity-coupled groups `H_4` and `H_10`; every other
residual has the full signed group. The common norm/discriminant squareclasses
at the two coupled cases are `4290` and `520030`.

The proof specializes the endpoint-one projective moment and real resultant
framework from [Arithmetic of Jacobi polynomials](https://arxiv.org/abs/2611.35364v1),
Lemmas 2.2–2.7, with the binary normalization made explicit in the earlier
Radau chapter. Cubic, quartic, and quadratic central numerators are retained in
the local resultant bound. Their full size cancels against the central-value
derivative estimate. The resulting rational inequalities give irreducibility
from degrees `500,540,620,660` at parameters `6,7,8,9`, respectively.

The group arguments use explicit prime intervals avoiding both central
numerators. At odd parameters the wider interval requires an additional
discriminant contribution, retained explicitly. At even parameters a narrower
interval simultaneously gives an odd discriminant valuation and an even norm
valuation. Supported tame cycles determine the sign kernels. Every exception
has its own exact proof.

Independent review checked the common-endpoint form of Ramaré–Rumely's
Theorems 1–2 directly, including intervals crossing `10^10`; the exact
infinite-range constants; the reciprocal-root step in the local moment bound;
the binary-content cancellation in the real resultant estimate; the finite
partitions; and all signed-group boundary cases. The parameter-six prime
degree thirteen is handled by endpoint Eisenstein at nineteen, even though
its central Eisenstein shortcut fails.

## 3. Nine complete matching and rook strips

For every `n>=2` and `2<=r<=10`, the matching residual of `K_(n,n+r)` is
`f_(n,r)(X^2)`, where `f_(n,r)=(-1)^n n! L_n^(r)`. Its exact factorization and
full signed group are proved. The only reducible pairs `(n,r)` are
`(2,2),(2,7),(4,5)`, with every irreducible factor displayed.

The quotient theorem is
[Banerjee–Filaseta–Finch–Leidy (2013)](https://numdam.org/item/10.5802/jtnb.822.pdf),
Theorem 2.4 and Table 1; their Theorem 2.6 explicitly records the irreducibility
exceptions, crediting Filaseta–Finch–Leidy. The discriminant is equation (1.1).
The rook classification follows by signed reciprocation and is attributed as
that transfer of the published theorem.

The additional matching proof determines the entire sign kernel. It uses the
nonsquare consecutive-product norm, a root-field obstruction at an unramified
place, and an elementary permutation-module argument. The even-dimensional
parity-coupled case includes a disjoint-transposition commutator proof. Degree
four is separated, since that commutator argument is not valid there.

The exceptional actions are proved explicitly:

- `(n,r)=(3,2)`: `C2 x S3` on six roots, using an exact cubic-square identity.
- `(6,3)`: `(C2)^6 semidirect PGL2(5)`, order `7680`, using the sharply
  three-transitive degree-six action.
- `(4,5)`: `C2 wr S3`, order `48`, on the irreducible sextic, with a specified
  character controlling the additional pair `+/-sqrt(6)`.

For every degree from fifty onward, Nagura supplies the needed unramified
prime. The full finite range contains 215 local witnesses. A further squareclass
cancellation proves that, at odd offsets `3,5,7,9`, the parity relation can occur
only at `n=r-2,r-1`; the reducible case is still handled separately. At even
offsets the square test reduces to a polynomial of degree at most five.

## 4. Four complete windmill degree ranges

The polynomial `(1+pX)^n+X`, for odd prime `p`, is transformed to
`Y^n-Y^(n-1)-p`. The proof supplies irreducibility and double transitivity in
every degree. It then gives complete exact groups on four explicit parameter
sets: odd non-prime-power degrees outside one residue class; an even-degree
prime-divisor residue condition; degrees one above odd prime powers; and four
further odd progressions/geometric families.

The arithmetic progressions `60s+47,120s+59,168s+5` and geometric family
`2^(6s+2)+1` have `S_n` for every odd coefficient prime. Other uniformly
symmetric examples include the progressions `24s+15,24s+21`, the displayed
odd-power predecessors, and `2^(2^s)` for `s>=2`. Where alternating groups
occur, the integer `p n^n+(n-1)^(n-1)` gives an exact square test after
alternating containment has been established.

The prime-power predecessor obstruction handles every wild coefficient prime
by factoring a difference of squares into relatively prime powers of one
prime. A second factor-allocation argument in odd prime-power degree gives
exactly two possible prime coefficients; fixed divisors exclude both in the
four new odd families.

The sole classification input is
[Jones, Theorem 1.2(2)](https://arxiv.org/pdf/1209.5169), with the precise affine,
prime-projective, and Mathieu exceptional degrees stated and excluded where
used. The dependence on the classification of finite simple groups is explicit.
The local-transposition arguments and all wild-prime treatments are elementary
and written in full. The unrestricted windmill problem remains partial.

## 5. Exact verification and publication gates

| Proof | Main exact finite inputs |
| --- | --- |
| Jacobi 6 | 149 modular irreducibility cases; 525 reductions; 2,618 factors; 49 group reductions; 472 good-prime degrees |
| Jacobi 7 | 135 cases; 470 reductions; 2,313 factors; 26 group reductions; 284 good-prime degrees |
| Jacobi 8 | 158 cases; 545 reductions; 2,797 factors; 60 group reductions; 567 good-prime degrees |
| Jacobi 9 | 153 cases; 518 reductions; 2,620 factors; 36 group reductions; 491 good-prime degrees |
| Matching | 215 local witnesses; 63 exact resultant discriminants; all exceptional identities and actions |
| Stern | 133 reductions; 446 factor checks; 97 radical witnesses; six exact discriminants; 60 recursive Lucas certificates |
| Windmill | 33 exact discriminants; 161 wild-prime checks; 184 prime-power predecessor checks; 23 transposition primes; 404 residue checks; 22 candidate-square identities |

All seven new verifiers use only the Python standard library. Every Jacobi
factor certificate is checked using multiplication, distinct residue classes,
Frobenius powers and gcds. Possible rational factor degrees are eliminated by
the exact intersection of subset-sum sets. The shared finite-field verifier
now compares factors modulo the reduction prime before deciding distinctness,
so noncanonical integer representatives cannot hide a repeated factor. A direct
regression checks both rejection of this malformed certificate and acceptance
of valid distinct factors.

The new verification programs run as seven independent jobs in both workflows;
publication waits for these and the existing complete build/check job. This
changes scheduling, not the mathematical checks or release requirements.
Local site verification checks 221 generated HTML pages, 497 scoped records,
115 proof chapters, 18,540 local links/assets, all mathematical rendering, and
55 content/interface tests. A separate read-only audit of the catalogue and
five new chapters found no missing local destinations, duplicate identifiers,
or mathematical-rendering errors.

Build inputs, certificates and scripts remain in GitHub. Website downloads
remain disabled. The written unbounded arguments establish the infinite
conclusions; finite data are used only for the precisely delimited finite
remainders and exact examples. These are unrefereed mathematical deductions
and attributed applications, with no unsupported claim of historical priority.
