# Audit of the five earlier completion chapters

Reviewed repository: `atlas-review-2026-12-10/repo`, baseline commit `af7c58b2e948e0cd447004986014c839edf405f2`.

Scope: the six Stern seed families and Newman pentanomials under every positive power substitution; Jacobi and Zernike endpoint parameters 6, 7, 8, 9; matching and rook strips with offsets 2 through 10; and the four scoped windmill theorems. The earlier result summary supplied in `Pasted text (2)(20261210-014903).txt` was compared with the current theorem statements and manifests.

## Verdict

**No theorem-level error was found in these five chapters. No downgrade of their scoped complete classifications is recommended.** The arguments close their infinite ranges, and their exceptional cases are included explicitly. In particular, the Stern proof establishes cyclotomic saturation and the claimed splitting rather than assuming them; the matching and Zernike proofs identify actual subgroups and their orders rather than inferring a semidirect product from an exact sequence.

The unrestricted catalogue rows remain partial where they should. The complete records have explicit restricted parameter sets. The matching base definition already requires `n >= 2`, so its use of the consecutive-product nonsquare theorem does not accidentally include the false analogous assertion for `n = 1`.

No repository file was modified during this audit. The proposed changes below are explanatory polish only.

## 1. Stern seeds and all positive exponents

Files: `stern-even-towers.html`, `stern-even.json`, both Stern certificate JSON files, and `scripts/check_stern_even_towers.py`.

### Small exponent witnesses

The norm-residue computation (ST6)–(ST7) correctly determines the translation of a power of Frobenius. A squarefree factor of degree `b` has root norm `(-1)^b q(0)`. Because `p = 1 mod ell`, Frobenius fixes the chosen root of unity. Its `M`th power therefore translates every coordinate of that factor by `(M/b)c`. The factorization checks imply `p` does not divide the seed discriminant; the prime congruence also implies `p != ell`.

The argument that a nonconstant vector generates the augmentation module is valid in every characteristic, including when `ell` divides the seed degree. Subtracting a transposed vector gives a nonzero multiple of a coordinate difference. The possible quadratic intersection with the cyclotomic field does not prevent permutation invariance: a lift acts by a coordinate permutation times an invertible scalar, and every permutation lifts.

### Uniform large-prime argument

The strict bound on the roots is justified by Rouché: on the circle of radius two, the leading monomial strictly exceeds the sum of the remaining monomials. If a root `alpha` is an `ell`th power in its degree-`d` root field, its radical is an algebraic integer of the same degree and is not a root of unity. Dimitrov's bound then contradicts the strict radius-two bound for every prime `ell >= 4d`.

The subsequent norm descent is legitimate: the degree of `K(zeta_ell)` over the root field divides `(d-1)!(ell-1)`, which is coprime to `ell` in this range. The relation-space argument uses `ell > d` at the precise point where the all-ones vector must be independent of the augmentation module. Thus there is no omitted prime range between the finite certificates and the uniform theorem.

### Cyclotomic saturation

This is the most delicate step, and it checks out. For `F = K Q(zeta_m)` and `F_ell = K Q(zeta_ell)`, the group `Gal(F/F_ell)` is central in `Gal(F/Q)`: restriction embeds it as elements `(1,w)` in `S_d x U_m`. Consequently the common quotient associated to `E_ell intersect F` must be a trivial `A_d`-module.

The augmentation module has zero coinvariants under `A_d` for `d >= 4`. Transitivity on ordered distinct pairs identifies the images of all `e_i-e_j`; the relation `(e_i-e_j)+(e_j-e_k)=e_i-e_k` forces that common image to vanish. This works also in characteristic two and when `ell | d`. It proves that no additional first-prime radical relation appears after the full cyclotomic base change.

The prime-power induction also handles roots of unity correctly. After dividing the exponents by `ell`, the ambiguity in `mu_ell` is an `ell^(a-1)`th power in a field containing `mu_(ell^a)`. Applying this for each prime power dividing `m` gives exactly `m^(d-1)` radical degree.

### Conductor and splitting

All six discriminants are verified odd, squarefree, and congruent to one modulo four. Thus they are the fundamental discriminants of the sign fields. Ramification gives the necessary divisibility `|D| | m`, and the quadratic Gauss-sum embedding gives sufficiency. This establishes the precise fibre-product quotient.

The product-one normalization bounds the group by the explicit transformations in (ST3). The proven field degree equals the number of those transformations. Hence every permitted transformation occurs, including the zero-translation section of the quotient. This establishes the stated semidirect product and irreducibility; it is not an unsupported splitting assertion.

The reciprocal Newman family has the same splitting field and the corresponding inverse-root action. The six dyadic Stern towers follow from the stated recurrence. No other Stern index or general five-exponent Newman conjecture is promoted to a complete result.

## 2. Jacobi and Zernike parameters 6–9

Files: `jacobi-six-eight-complete.html`, `jacobi-seven-nine-complete.html`, the corresponding two manifests, four certificate files, and four checkers. The dependency actually linked by these chapters is `2026-12-09-completions/radau-complete.html`; the similarly named older continuation chapter is not the linked endpoint-one proof.

### Projective local estimate and real comparison

The general moment estimate is valid. For `j <= 2n-1`, the valuation of the denominator of `j! a!/(j+a+1)!` is bounded by `floor(log_p(2n+a+1))`. One direct justification is that every term

`floor((j+a+1)/p^e) - floor(j/p^e) - floor(a/p^e)`

is either zero or one. The alternative argument already stated in the parameter-7/9 chapter, expanding the polynomial weight and bounding the individual integral denominators, is also valid.

The reciprocal-root calculation in the linked Radau proof correctly includes roots of negative valuation. With `b = 1/z`, orthogonality gives `I(q) = b^n I(t^n q)`; the reciprocal derivative has valuation at most `L_p-v_p(b)`. Gauss multiplicativity identifies that derivative valuation with the same projective row sum. Thus no infinity class is omitted.

The large-prime exclusion uses integer totals of positive or negative root valuations in each primitive rational factor. A total at most one cannot be positive in both factors. For primes above the degree, the same argument at a possibly exceptional endpoint follows after translating the endpoint to zero. The parameter-dependent central numerator is precisely the retained cost where the zero class cannot be excluded.

The real energy identity and its integral give the stated constant `c_a`. The resultant derivative identity, Chebyshev–Hadamard bound, and endpoint bounds on the affine binary contents give the displayed integer criterion. The power of two in the primitive normalization and the binary resultant valuation cancel correctly; no factorial, odd content, or endpoint denominator has been lost.

### Infinite cutoffs and finite coverage

The cutoffs used in the chapters are sufficient:

| Parameter | Irreducibility from this degree onward | Uniform good-prime group argument from this degree onward |
|---|---:|---:|
| 6 | 500 | 500 |
| 7 | 540 | 300 |
| 8 | 620 | 600 |
| 9 | 660 | 512 |

The Hanson reduction is valid under `B >= 9` and `S <= 5B`; all four infinite ranges satisfy these conditions. The monotonicity arguments reduce each irreducibility inequality to its stated rational endpoint checks.

Ramaré–Rumely's estimates are genuinely maximum-error estimates on the common interval `1 <= y <= x`. This matters at the transition near `10^10`: the chapter is entitled to use a common endpoint, so there is no gap when one end of the required prime interval lies on the other side of that threshold. The polynomial size bounds ensure that the available distinct primes cannot all divide the two central obstructions.

The central numerator formulas are symbolic identities, not interpolation from the finite ranges. Their nonvanishing congruences are exact. The special prime shortcuts correctly exclude `13`, `151`, and `83` in the relevant parameter-six, -seven, and -nine cases and return them to the finite verification.

The modular irreducibility checker covers the whole remaining degree set by recomputing the linear, exceptional, Eisenstein, and integer-inequality partition. Each good reduction preserves degree; every monic factor is certified irreducible; distinct residue-class factors give squarefreeness; the subset-sum intersection eliminates every possible proper rational factor degree. The expensive finite irreducibility loops were reviewed but were not rerun in this audit, as requested.

### Exact groups and exceptional signed actions

At every good prime the Newton edge yields a prime cycle longer than half the degree, hence primitivity. The upper endpoint ensures at least three fixed points, so Jordan's prime-cycle theorem applies. The discriminant valuation formulas are odd in the stated intervals. The remaining small groups use a genuine `(1,n-1)` cycle and a transposition, with degrees two and three handled separately.

For the Zernike companions, the reciprocal Newton edge gives a supported tame `2 ell`-cycle. All complementary roots are unramified because the residual polynomial has simple nonzero roots and the residue characteristic is odd. The central opposite-root involution on that cycle is its `ell`th power. Thus the claimed supported sign vector is justified.

At parameters seven and nine its odd, nonconstant weight gives the full sign module. The missing prime interval at `(a,n)=(9,3)` has a correctly checked squarefree sextic Frobenius certificate providing a single pair flip.

At parameters six and eight the tame vector has even weight. The proof supplies the even-weight module and then decides the remaining character by comparing the norm and discriminant. The norm is nonsquare throughout the irreducible range. The good-prime valuation proves that the two squareclasses are different in the whole infinite range; the remaining exact square tests give precisely `(a,n)=(6,4),(6,10)` as the coupled cases. The group there is exactly

`H_n = {(v,sigma): sum(v_i) = parity(sigma)}`,

by inclusion and order equality, without assuming a splitting of `H_n` over `S_n`.

The reducible Jacobi case `(a,n)=(6,2)` and the two irreducible quadratic factors of its Zernike companion are correct. The latter generate independent quadratic fields, so the action is `C_2^2`. No additional exception emerged.

## 3. Matching and rook strips 2–10

Files: `matching-strips-complete.html`, its manifest and certificate, and `scripts/check_matching_strips_complete.py`.

The published Laguerre input is used within its exact parameter range: Banerjee–Filaseta–Finch–Leidy, Theorems 2.4 and 2.6 and Table 1, with `0 <= alpha <= 10`. The three reducibility exceptions and the degree-six projective quotient agree with that source. Erdős–Selfridge applies to the norm because the stated degree is at least two. The nonsquare norm proves the required quadratic composition irreducible whenever the quotient polynomial is irreducible.

### Signed-group lemma

The lemma's odd-degree root-field assumption is used only in the odd-degree cases. Its possible small stabilizers are treated correctly: `A_2` is trivial, `A_4` has no quadratic quotient, and `S_(n-1)` has its unique sign quotient in the required odd degrees. The norm contradiction in the symmetric case has squareclass `D` because the degree is odd.

In the even-degree coupled case, assuming a diagonal kernel makes the square of a transposition lift vanish, since it is supported on only two coordinates. The commutator with a disjoint transposition lift also vanishes, since its support has at most four coordinates whereas `n >= 6`. This forces the translation parity to be even, contradicting the character relation for a transposition. Hence the kernel contains the whole even-weight subspace. Degree four is correctly treated separately.

The uniform root-field obstruction also checks out. Lucas reduction gives `f_(n,r) = Z^p f_(n-p,r) mod p`; the residual factor has nonzero constant and discriminant modulo `p`. An unramified root-field place therefore makes `alpha/N` have odd valuation. Nagura's interval supplies such a prime for every `n >= 50` in the nine strips. The finite range omits only the separately proved sextic exception.

### All exceptional actions

- `(n,r)=(3,2)`: the relation with `15T^3-15T^2+2` identifies two `S_3` splitting fields; adjoining `sqrt(15)` gives the disjoint quadratic extension and exact group `C_2 x S_3`.
- `(6,3)`: the six-point `PGL_2(5)` action is sharply three-transitive. Every possible odd-weight sign vector generates all six sign coordinates under this action, giving the group of order 7680.
- `(4,5)`: the sextic has full signed `S_3` group. Its field already contains `sqrt(6)`, and the quadratic factor is acted on by the sum of total-flip parity and cubic permutation parity. The degree-eight action is therefore fully specified.
- Rank two: the stated `C_4`, `D_8`, and split-quadratic `C_2^2` cases follow from the exact root-field squareclasses. The two cyclic cases are exactly `r=3,8`.

The rook signed-reciprocal identity preserves the quotient splitting field, and its three exceptional factorizations agree with the matching quotient factorizations.

## 4. Windmill complete scopes

Files: `windmill-residue-complete.html`, its manifest and certificate, and `scripts/check_windmill_residue_complete.py`.

The prime-constant irreducibility argument is correct for every odd coefficient prime. The local decomposition group at that coefficient prime fixes one Hensel root and acts transitively on the roots of the Eisenstein factor. This proves double transitivity even in the wild cases.

The discriminant sign and exponent in (WR.10) follow from the exact resultant. A prime distinct from the coefficient prime with odd discriminant valuation is necessarily odd and prime to `n(n-1)`. There is then a unique double residual root; its ramified quadratic factor supplies a transposition while the other roots are unramified.

The `(n-1)`-cycle is invoked only when the coefficient prime does not divide `n-1`. The Jones–Müller exceptions have been excluded correctly: affine prime-power degrees, projective prime-plus-one degrees, and the Mathieu degrees 12 and 24. The cited classification has exactly these one-fixed-point alternatives. The argument explicitly acknowledges its use of finite simple group classification.

Every wild coefficient prime is handled arithmetically. The modulo-eight obstruction in the first two theorems is correct. The prime-power predecessor factor allocation is exhaustive because the two positive odd factors are coprime; its sole residual value `q=3` is directly excluded. In Corollary D, the two possible coefficient candidates at a prime-power degree are forced by the coprime allocation, are larger than the fixed divisors, and are composite by the displayed residues. The geometric family has no odd wild coefficient prime.

The integer-square selector is a complete classification on its specified even-degree scopes: alternating containment is established before the square test is applied. The unrestricted two-parameter windmill row correctly retains partial Galois status.

## 5. Independent verification performed

The following unchanged standard-library checkers were run successfully in the fresh clone:

| Verification | Result |
|---|---|
| `python scripts/check_stern_even_towers.py` | Six seed groups; 97 first-prime radical witnesses; 327 factors in the all-power data, in addition to 119 factors in the original seed/composition data; six exact discriminants; 60 recursive Lucas primality certificates |
| `python scripts/check_matching_strips_complete.py` | 215 odd-degree witnesses, including 172 prime-interval and 43 simple-root certificates; 63 exact resultant discriminants; every exceptional action and rank-two case |
| `python scripts/check_windmill_residue_complete.py` | 33 exact resultant discriminants; 67 and 94 wild-prime checks in the odd/even scopes; 184 predecessor checks; 23 local transposition certificates; 404 progression checks and 22 exact square identities |
| Jacobi `check_constants_and_zernike` and `check_groups`, parameters 6–9 only | All four passed; 171 complete small-group modular witnesses and 1,814 good-prime degrees, together with the symbolic central identities, exact cutoff constants, finite squareclass exceptions, and required Zernike local witnesses |

The four expensive Jacobi irreducibility replays were deliberately not duplicated. Their checker logic, finite coverage, symbolic coefficient reconstruction, and connection to the infinite proofs were reviewed. These statements distinguish the mathematical audit and fresh lightweight runs from the previously completed full CI runs.

## 6. Precise presentation improvements proposed

These are optional explanatory changes; they do not alter theorems or certificate data.

1. **Name the two sextic-exception discriminants explicitly.** In `matching-strips-complete.html`, replace “Their discriminants are 2700 and 10800” by “Here `disc(g)=2700` and `disc(f)=10800`, both of squareclass three.” This removes a possible ambiguity in the order of the two polynomials.

2. **Make the opposite-pair identification explicit once.** Immediately after the supported tame-cycle construction in the parameter-7/9 Zernike proof, add: “The map sending each root to its negative commutes with inertia; on the supported `2 ell`-cycle it is the unique fixed-point-free involution, the `ell`th power of that cycle.” The parameter-6/8 proof may refer to that sentence. This makes the passage from a long cycle to a prescribed pair-flip vector transparent.

3. **Optionally expand the moment estimate for the even parameters.** After (J68.9), add the displayed floor-sum explanation recorded in §2 above, or refer directly to the polynomial-weight expansion in (J79.3). The existing inference is correct, but one explicit sentence would make its validity for `a=6,8` immediately checkable without following the general preprint.

4. **Keep the square selectors described as exact decisions.** Retain the current explanatory paragraphs establishing alternating containment before the discriminant test. Replacing these with a bare “either `A_n` or `S_n`” would lose the completeness of the result. Similarly, retain the explicit action of `H_n` and the coupled degree-eight exception instead of only giving abstract group names or orders.

5. **Do not introduce a broader priority claim.** The current attribution correctly distinguishes the published Laguerre and group-theoretic inputs from the unrefereed fixed-family deductions. Dimitrov's Annals acceptance is already accurately recorded, so no bibliography update is needed there.

## 7. Primary sources reopened and checked

The following locators were verified against primary-author or publisher copies in this audit:

- V. Dimitrov, *A proof of the Schinzel–Zassenhaus conjecture on polynomials*, [arXiv:1912.12545](https://arxiv.org/pdf/1912.12545), Theorem 1, p. 1. It supplies precisely the bound used for a noncyclotomic algebraic integer of degree `d`. The [Annals acceptance record](https://annals.math.princeton.edu/articles/22975) confirms acceptance of the revised article on 27 August 2026.
- J. S. Milne, *Fields and Galois Theory*, version 5.10 (2022), [author PDF](https://www.jmilne.org/math/CourseNotes/FT.pdf), Theorem 5.30, pp. 75–76, and Remark 5.32. The chapter establishes its needed radical independence before applying the Kummer degree correspondence.
- B. Conrad, *Quadratic characters associated to quadratic fields*, [author handout](https://math.stanford.edu/~conrad/248APage/handouts/quadchar.pdf), Lemma 1.1, p. 1, and the character discussion. The odd fundamental-discriminant case used here is included.
- D. Hanson, *On the product of the primes*, Canadian Mathematical Bulletin 15 (1972), 33–37, [publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EBCBB4096EBC2A145C743C4C0E123E69/S0008439500060835a.pdf/on_the_product_of_the_primes.pdf), Theorem 1, p. 33. The least-common-multiple estimate has the stated strict inequality.
- O. Ramaré and R. Rumely, *Primes in arithmetic progressions*, Mathematics of Computation 65 (1996), 397–425, [author PDF](https://ramare-olivier.github.io/Maths/rumely.pdf), Theorems 1–2, p. 398. The modulus-one constants `2.072` and `0.000213`, and the common-endpoint maximum form, are as used.
- NIST DLMF [18.16.19](https://dlmf.nist.gov/18.16.E19), the Jacobi discriminant formula. Its specialization agrees with the powers in the chapters; the DLMF identifies Ismail (2009), (3.4.16), as the proof source.
- P. Banerjee, M. Filaseta, C. E. Finch, and J. R. Leidy, *On classifying Laguerre polynomials which have Galois group the alternating group*, Journal de Théorie des Nombres de Bordeaux 25 (2013), 1–30, [journal PDF](https://numdam.org/item/10.5802/jtnb.822.pdf), Theorem 2.4, p. 8, and Theorem 2.6 and Table 1, p. 9. Their full parameter range and all exceptions match the matching/rook use.
- P. Erdős and J. L. Selfridge, *The product of consecutive integers is never a power*, [author archive PDF](https://www.renyi.hu/~p_erdos/1975-46.pdf), Theorem 1, p. 292. The positive consecutive-product hypotheses apply to every stated matching degree.
- J. Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy 28 (1952), 177–181, [publisher PDF](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf), theorem on p. 180. The required interval and all cutoffs are compatible; the endpoint `x=25`, when used, also has the explicit prime 29.
- G. A. Jones, *Primitive permutation groups containing a cycle*, [author preprint](https://arxiv.org/pdf/1209.5169), Theorem 1.1, p. 1, and Theorem 1.2(2), p. 2. The first is the prime-cycle alternating-containment result; the second is the exact one-fixed-point classification used by the windmill proof. The paper's attribution to Müller and dependence on finite simple group classification are preserved.

The broader earlier catalogue assertions carried forward in the general rows were not all reproved from scratch. This audit concerns the five specified completion chapters, their required endpoint-one dependency, their precise finite inputs, and the restrictions of the source theorems used there.
