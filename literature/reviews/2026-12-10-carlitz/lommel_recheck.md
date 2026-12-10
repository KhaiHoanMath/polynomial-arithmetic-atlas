# Independent recheck of the even-index Lommel theorem

**Date:** 10 December 2026.
**Reviewed source:** `repo/content/named-updates/2026-12-10-important/lommel-half-even-complete.html`, its certificate file, and the relevant functions in `repo/scripts/check_lommel_half_even_complete.py`.

## Verdict

**The proof passes this recheck. No hidden cluster, inertia, permutation-group, or sign-kernel gap was found. No change to the theorem's scope is required.**

The stated outcome is an exact all-index classification by two explicitly computable integer square tests. The argument does not prove that the full wreath product occurs at every index, nor does it claim that each of the three possible branches occurs infinitely often. Its separate progression `m == 2 (mod 4)` does unconditionally have the full wreath product.

The main reviewer had already checked the coefficient bridge, prime supplies, and dyadic argument. This recheck independently scrutinized the differential-equation multiplicity bound, Hensel factors, inertia powers, group actions, and completeness of the finite exceptional range. It also reopened the primary Bessel irreducibility theorem and Jordan statement.

## 1. Irreducibility and the reciprocal-square quotient

Filaseta–Trifonov's main theorem really does allow **arbitrary integer coefficient multipliers**, including zero, provided the constant and leading multipliers have absolute value one. Thus using zero multipliers on the odd Bessel coefficients is permitted. The application would not follow merely from irreducibility of the unmodified Bessel polynomial, but it does follow from the actual stronger theorem. [Primary author PDF, theorem on p.1](https://people.math.sc.edu/filaseta/trifmaterial/papers/besselconj.pdf).

At Bessel degree `2m`, the nonzero multipliers `a_(2j)=(-1)^(m+j)` give exactly `h_(2m)(X;1/2)`. The reciprocal identity

\[
f_m(X^2)=(-1)^mX^{2m}H_m(1/X)
\]

therefore proves irreducibility of both `f_m(X^2)` and `f_m(Y)`. No specialization or inheritance of irreducibility from an even part is being assumed.

The positive three-term recurrence coefficients provide a real symmetric irreducible tridiagonal matrix. Its eigenspaces have dimension at most one by forward substitution, and symmetry then gives distinct real eigenvalues. The constant coefficient of `H_m` is a unit, so the roots are nonzero. Consequently the roots of `f_m` are positive and distinct, and `D_m` is a positive integer.

## 2. The fourth-order equation and its reduction

I independently expanded the parity elimination. With

\[
L=X^2\partial^2+2X\partial-\nu,
\qquad \nu=2m(2m+1),
\]

the Bessel equation gives `LE=-2O'` and `LO=-2E'`. Differentiating the latter identity gives

\[
(X^2\partial^2+4X\partial+2-\nu)O'=-2E'',
\]

and hence

\[
(X^2\partial^2+4X\partial+2-\nu)LE=4E''.
\]

Expansion and `H_m(X)=(-1)^mE(iX)` give exactly

\[
X^4H_m^{(4)}+10X^3H_m^{(3)}
+((24-2\nu)X^2+4)H_m''
+(12-6\nu)XH_m'+\nu(\nu-2)H_m=0.
\]

In particular, the coefficient of `H_m''` has `+4` after the imaginary change of variable; its sign is correct. The ordinary Bessel input is [DLMF 18.34.7](https://dlmf.nist.gov/18.34.E7), and the displayed elimination independently verifies the equation in the normalization used.

Now reduce modulo an odd prime `q>2m`. The reduction of `H_m` is not the zero polynomial because its constant coefficient is `(-1)^m`. Its degree can drop, but is still at most `2m<q`. If a nonzero root `b` had multiplicity `d>=4`, the fourth derivative term would have a nonzero coefficient of order `d-4`, namely a nonzero scalar times

\[
b^4d(d-1)(d-2)(d-3).
\]

All other terms have order at least `d-3`. The inequality `d<q` is essential and is satisfied. The claimed contradiction therefore remains valid even though the leading coefficient of `H_m` vanishes modulo the chosen prime.

For the reciprocal polynomial `f_m(X^2)`, inversion preserves multiplicity at every **nonzero** residue root. The zero root of this reciprocal reduction is deliberately excluded from the bound and can have multiplicity `2r`. This distinction is correctly maintained in the proof.

## 3. Hensel separation does not require a squarefree complement

For the prime `q` chosen in (LE.16), the exact coefficient valuations imply

\[
\overline{f_m(X^2)}=X^{2r}\overline{G}(X),
\qquad \overline{G}(0)\ne0,
\]

and the full constant coefficient has valuation one.

Over the maximal unramified henselian base, the factors `X^(2r)` and `Gbar` are coprime. Hensel's factorization lemma therefore separates them even if `Gbar` has repeated roots. The monic factor reducing to `X^(2r)` has degree `2r`, all of its nonleading coefficients lie in the maximal ideal, and its constant coefficient has valuation one: the complementary lifted factor has unit constant coefficient. Thus this factor is Eisenstein.

Likewise, after passing to the algebraically closed residue field, the factors corresponding to the different nonzero residue roots are pairwise coprime. They lift to separate factors of degree equal to their multiplicities. The multiplicity bound gives degrees at most three. Neither step requires the whole nonzero complementary reduction to be squarefree.

## 4. Inertia and the exponent 3r

The global splitting group embeds faithfully in `S_(2m)`. Since `q>2m`, its order is prime to `q`. Its local inertia group therefore has no wild part and is cyclic. Let `tau` be a generator of its image in the splitting group.

The degree-`2r` Eisenstein factor remains irreducible over the maximal unramified henselian base and defines a totally ramified extension. Therefore inertia acts transitively on its `2r` roots. Since inertia is cyclic, its generator acts on that root set as a single `2r`-cycle.

Inertia acts trivially on the algebraically closed residue field. It consequently preserves **each** geometric nonzero residue cluster, rather than merely permuting a collection of clusters. Each such cluster has at most three roots, so the order of its inertia permutation divides six. This is the relevant statement; a decomposition-group element containing a Frobenius component would not have the same cluster-preservation property.

The opposite-root involution preserves the large zero cluster and commutes with every Galois permutation. In the centralizer of a `2r`-cycle, the unique order-two element is its `r`th power. The opposite-root involution is fixed-point-free on this cluster, so its restriction is exactly that element.

The chosen congruence gives `r` even and `0<r<m`. Hence `3r` is divisible by six while

\[
3r\equiv r\pmod{2r}.
\]

Thus `tau^(3r)` kills every complementary cluster action and is the opposite-root involution on the large cluster. It flips exactly `r` opposite pairs and fixes every other root. In particular, it belongs to the kernel of the action on the squares and has nonzero, nonconstant, even support.

No simultaneous choice of different local inertia generators is involved. A single generator of the whole tame inertia image is used throughout, and its one power performs all the required operations.

## 5. The sign module and exact ambient subgroup

Let `V=Gal(K/L)` be the sign kernel. As a subgroup of the elementary abelian sign group it is an `F_2`-vector space. Its conjugation action factors through the pair group; this does not require a splitting of the Galois extension.

The group `A_m` acts transitively on the `r`-element subsets for every `0<r<m` at issue. A permutation carrying one subset to another can have its parity corrected by a transposition inside a subset or its complement. Here `m>=4` and `r>=2`, so this correction is always available. In particular `A_4` is transitive on the six two-element subsets.

Conjugating the inertia vector therefore gives every indicator of an `r`-subset. For distinct indices `i,j`, choose a common `(r-1)`-subset avoiding them; this is possible because `r<=m-1`. The sum of the two resulting indicators is `e_i+e_j`. These vectors span the entire even-weight space `E_m`. The proof thus establishes `E_m<=V` with no missing characteristic-two module assumption.

The product of the chosen square roots is a square root of `N_m`. Since `K^V=L`, an odd vector exists exactly when this square root is not in `L`. If the pair group is `A_m`, it has no quotient `C_2`, including the case `m=4`; its generating 3-cycles are killed by every map to `C_2`. If the pair group is `S_m`, its unique quadratic subfield is the discriminant field. This proves exactly the two square tests stated.

When `V` is the full sign group, the subgroup equals the full inverse image of its pair group in the ambient wreath product, by equality of orders. When `N_mD_m` is square, the product-square-root/Vandermonde identity forces the relation

\[
\sum_i v_i=\operatorname{par}(\sigma).
\]

Again the proven kernel and quotient give the full order of the subgroup satisfying that relation. There is no assumed semidirect-product decomposition in this parity-coupled case.

## 6. Quotient-group argument and coverage of the finite exceptions

The uniform Newton polygon argument uses a prime `p>m/2` and a root valuation whose denominator is `p`. This forces divisibility of the splitting-group order by `p`; Cauchy's theorem then supplies an element of order `p`. Because `m<2p`, it is a single `p`-cycle.

A transitive group with such a cycle is primitive: in any nontrivial block system both the number of blocks and the size of each block are below `p`. An element of order `p` could act nontrivially neither on the blocks nor inside them. With `p<=m-3`, Jordan's theorem applies. [Jones, Theorem 1.1, p.1](https://arxiv.org/pdf/1209.5169) states exactly the prime-cycle/fixed-three-points version needed; the proof does not require the classification-dependent extension later in that paper.

The finite certificates cover **every** integer `8<=m<=74`, with no omitted endpoint. The verifier asserts equality with that full list, independently computes the coefficient valuations and the lower hull, and checks a slope of reduced denominator `p` together with `m<2p` and `p<=m-3`.

I checked the remaining group arguments individually:

- `m=4`: transitivity and a 3-cycle imply group order divisible by 12, hence the subgroup of `S_4` is `A_4` or `S_4`.
- `m=5`: prime-degree transitivity gives primitivity; cubing the `(2,3)` permutation yields a transposition, so the group is `S_5`.
- `m=6`: a 5-cycle fixes a point and is transitive on the other five. Together with transitivity this gives double transitivity. Cubing the `(1,2,3)` permutation gives a transposition, hence `S_6`.
- `m=7`: prime-degree transitivity gives primitivity; squaring the `(1,1,2,3)` permutation gives a 3-cycle fixing four points, so Jordan applies.
- `m=1,2,3`: transitivity already gives containment of the corresponding alternating group. The separate explicit signed arguments settle the small total groups.

The small signed arguments use `q=7` for `m=2` and `q=11` for `m=3`. Their complementary factors in `Y` are squarefree and nonzero at zero. Since `q` is odd, substitution `Y=X^2` preserves simplicity at every nonzero root. Thus the unique two-root zero cluster gives a single pair flip, and conjugation gives the full sign kernel.

## 7. Targeted replay performed

I ran only the finite group bridge, the explicit small signed checks, and a short direct cluster check. No enormous or extended finite range was run.

The existing verifier returned:

```text
finite_group_bridge: (67 Newton polygons, 5 factorizations, 13 irreducible factors)
small_signed_groups: PASS
```

This completed in approximately 0.05 seconds. I additionally computed the cluster coefficient valuations and the successive gcds with the first three derivatives for these small cases:

| m | q | r | Degree of nonzero complement |
|---:|---:|---:|---:|
| 4 | 13 | 2 | 4 |
| 5 | 13 | 4 | 2 |
| 6 | 17 | 4 | 4 |
| 7 | 17 | 6 | 2 |
| 8 | 29 | 2 | 12 |
| 9 | 29 | 4 | 10 |
| 10 | 29 | 6 | 8 |
| 11 | 29 | 8 | 6 |
| 12 | 29 | 10 | 4 |

All coefficient valuations matched (LE.18), and all these small complements happened to be squarefree. The uniform proof appropriately allows multiplicities two and three instead of extrapolating squarefreeness from these examples.

## 8. Suggested clarification, without theorem changes

The present proof already contains the needed ingredients. If revising for readability, the most useful addition would be one explicit sentence after Hensel separation:

> Inertia fixes the algebraically closed residue field, hence preserves each nonzero residue cluster separately; the Hensel factors are coprime across distinct residue roots even when roots inside a cluster are repeated.

One can also state that the `2r`-cycle follows from irreducibility of the Eisenstein factor over the maximal unramified henselian base and cyclicity of tame inertia. These are clarifications of the valid argument, not repairs to a missing hypothesis.

The proof and its exact integer-test classification remain supported after this recheck.
