# Family classifications and proof review · 12 December 2026

## How to use this edition

Start with the [family directory](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/proofs.html).
A family can have several records, for example a theorem over a rational function field, an arithmetic theorem at a fixed parameter and a result for a residual after a forced factor is removed. Each statement names the field and the action being determined. The [scope index](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/scopes.html) places the two conclusions next to each other.

The two source collections refer to commit `a6664c6`. The comparison below uses the more recent public revision [`fb1c5de`](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/commit/fb1c5deceb611a309139bc26e0c5f21aacfb1f21). The first list has 22 group scopes, the second 16. The centered Hahn and integral dyadic records occur on both lists, leaving **36 distinct identifiers**. Of these, 23 already had a proved group entry in their earlier scope. For example, knowing the group on the roots of the original polynomial leaves the action on the preimages of a rational map to be proved.

This edition updates 58 of the 650 existing identifiers and adds eight separate records. The 72 edited proof chapters include shared arguments and proofs of extensions. Neither the number of chapters nor the number of entries measures historical priority.

## The mathematical boundaries

### Hahn polynomials

- [Iliev–Xu, Conjecture 4.5, p. 19](https://arxiv.org/pdf/2012.12168#page=19) concerns two variables. The [bivariate proof](../manuscripts/2026-12-12-classifications/iliev-xu-hahn-irreducibility.md) treats every admissible triple. After division by the forced central linear factor in odd symmetric degree, the residual is either a unit or absolutely irreducible. A numerical cutoff is a separate specialization.
- The [real-shape proof](../manuscripts/2026-12-12-classifications/hahn-fixed-shape-irreducibility.md) includes the interval $-2<\alpha+\beta<0$. The pivot estimate there replaces the monotonicity argument that suffices for nonnegative shape sum. The last section gives an explicit finite exceptional set for the input shift at any fixed unequal pair and degree. At degree two a square product of shifted roots shows why the group formula needs a restriction.
- The fifteen [centered shapes](../manuscripts/2026-12-12-classifications/centered-hahn-full-groups.md) and eighteen [ordered endpoints](../manuscripts/2026-12-12-classifications/hahn-endpoint-cutoff-powers.md) have separate complete group calculations. The cutoff power uses the coordinate $N-n+1$. The earlier endpoint and diagonal results are retained as inputs.
- For the [fixed-cutoff Hahn](../manuscripts/2026-12-12-classifications/hahn-fixed-cutoff-groups.md), [fixed-cutoff q-Hahn](../manuscripts/2026-12-12-classifications/q-hahn-fixed-cutoff-groups.md) and [fixed-third-parameter big q-Jacobi](../manuscripts/2026-12-12-classifications/big-q-jacobi-fixed-third-groups.md) families, the one finite root in a second degeneration supplies the quotient left after taking the normal closure of inertia at infinity. This permits every fixed nonconstant rational map in the spectral coordinate subject to the stated admissibility conditions.

### Generic groups and changes of variables

The [Newton pencil argument](../manuscripts/2026-12-12-classifications/newton-pencil-composition-groups.md) treats nineteen generic rational compositions. If the map has geometric group $H$, the geometric action is $H\wr S_n$ in the block representation. In the arithmetic action the block automorphisms must agree on the common constant field. Each chapter verifies its coordinates, degree and admissibility separately. The following table gives the normalization references in [Koekoek and Swarttouw, report 98-17](https://arxiv.org/abs/math/9602214).

Powers of an original parameter can behave differently from powers after translation or inversion. The individual chapters verify each permitted change of variable, including the degree-one cases. The free Laguerre and higher-order Eulerian entries retain partial group status for their wider ranges. The Fourier q-Bateman specialization and the independent q-Pasternack parameter have distinct catalogue records.

| Family proof | Equation |
|---|---|
| [Meixner under rational composition](../manuscripts/2026-12-12-classifications/meixner-rational-composition-groups.md) | 1.9.1 |
| [Krawtchouk under rational composition](../manuscripts/2026-12-12-classifications/krawtchouk-rational-composition-groups.md) | 1.10.1 |
| [Hahn under rational composition](../manuscripts/2026-12-12-classifications/hahn-rational-composition-groups.md) | 1.5.1 |
| [Continuous Hahn under rational composition](../manuscripts/2026-12-12-classifications/continuous-hahn-rational-composition-groups.md) | 1.4.1 |
| [Dual Hahn under rational composition](../manuscripts/2026-12-12-classifications/dual-hahn-rational-composition-groups.md) | 1.6.1 |
| [Continuous dual Hahn under rational composition](../manuscripts/2026-12-12-classifications/continuous-dual-hahn-rational-composition-groups.md) | 1.3.1 |
| [Wilson under rational composition](../manuscripts/2026-12-12-classifications/wilson-rational-composition-groups.md) | 1.1.1 |
| [Racah under rational composition](../manuscripts/2026-12-12-classifications/racah-rational-composition-groups.md) | 1.2.1 |
| [q-Meixner under rational composition](../manuscripts/2026-12-12-classifications/q-meixner-rational-composition-groups.md) | 3.13.1 |
| [Quantum q-Krawtchouk under rational composition](../manuscripts/2026-12-12-classifications/quantum-q-krawtchouk-rational-composition-groups.md) | 3.14.1 |
| [q-Hahn under rational composition](../manuscripts/2026-12-12-classifications/q-hahn-rational-composition-groups.md) | 3.6.1 |
| [Big q-Jacobi under rational composition](../manuscripts/2026-12-12-classifications/big-q-jacobi-rational-composition-groups.md) | 3.5.1 |
| [Affine q-Krawtchouk under rational composition](../manuscripts/2026-12-12-classifications/affine-q-krawtchouk-rational-composition-groups.md) | 3.16.1 |
| [Big q-Laguerre under rational composition](../manuscripts/2026-12-12-classifications/big-q-laguerre-rational-composition-groups.md) | 3.11.1 |
| [Dual q-Hahn under rational composition](../manuscripts/2026-12-12-classifications/dual-q-hahn-rational-composition-groups.md) | 3.7.1 |
| [Continuous dual q-Hahn under rational composition](../manuscripts/2026-12-12-classifications/continuous-dual-q-hahn-rational-composition-groups.md) | 3.3.1 |
| [Askey–Wilson under rational composition](../manuscripts/2026-12-12-classifications/askey-wilson-rational-composition-groups.md) | 3.1.1 |
| [q-Racah under rational composition](../manuscripts/2026-12-12-classifications/q-racah-rational-composition-groups.md) | 3.2.1 |
| [Continuous q-Hahn under rational composition](../manuscripts/2026-12-12-classifications/continuous-q-hahn-rational-composition-groups.md) | 3.4.1 |

### Fixed arithmetic parameters

- The [thirds and quarters](../manuscripts/2026-12-12-classifications/laguerre-third-quarter-groups.md) require particular care. The monic Laguerre cubic at $\alpha=-2/3$ has discriminant $784$ and is irreducible. Its group is cyclic of order three. The exception occurs in Lemma 2.3 of [Laishram](https://hrj.episciences.org/1317/pdf) but is absent from the list in Theorem 1.1. The proof checks it directly and describes the hypotheses used from the paper. The finite group and power calculations include low degrees and the exceptional split quadratic.
- The fixed rational Laguerre parameters comprise 64 half-integers and eight thirds or quarters. The integral parameter ranges have separate statements. The [Legendre shifts](../manuscripts/2026-12-12-classifications/legendre-shifted-power-groups.md) and [positive Gegenbauer shifts](../manuscripts/2026-12-12-classifications/gegenbauer-shifted-power-groups.md) use pairs of preimage blocks. For the thirteen negative half-integral parameters the endpoint identity transfers the power theorem at $n\ge2r$. The lower indices retain their original-variable group classification.
- The [signed product argument](../manuscripts/2026-12-12-classifications/taylor-signed-norm-groups.md) supplies a common description of the power action. The denominator-three, four and five cases cover sixteen reduced parameters with $0<|s|<1$. The two signs at denominator two complete the eighteen. The wider half-integral factorization theorem still has partial group status. The [central-binomial](../manuscripts/2026-12-12-classifications/taylor-central-binomial-powers.md) and [Catalan](../manuscripts/2026-12-12-classifications/taylor-catalan-power-groups.md) arguments allow every nonzero rational scaling in degrees at least two. The statements handle degree one separately. The alternating quartic requires a cubic compatibility condition of conductor 63. The credit to Wei is retained from the earlier chapter and the accessible [Nguyen-Dang preprint, version 3](https://hub.valency.io/works/W_mep2xkcu_v3). The original Wei deposit could not be inspected independently during this review.
- The [small-degree radical calculation](../manuscripts/2026-12-12-classifications/cubic-seed-radical-groups.md) treats arbitrary monic integral seeds of degree at most three. It gives a finite permutation algorithm. The [dyadic](../manuscripts/2026-12-12-classifications/dyadic-necklace-integer-groups.md) and ternary chapters give separate specializations, including a closed character formula where proved. General numerical levels remain partial.

### Symmetric polynomials

The Hall–Littlewood, Jack and Macdonald proofs now have separate binary, rank-three and higher-rank destinations. Common specialization lemmas and the joint finite tables are kept once. The [all-partition argument](../manuscripts/2026-12-12-classifications/monomial-symmetric-all-shapes.md) treats repeated exponents by comparing extremal Newton faces and then excluding two opposite simplex factors in the equal-middle case. The irreducibility theorem applies to all dominant monomial substitutions in the Laurent ring. The explicit cyclic and affine groups in the two-exponent case refer to independent coordinate powers.

## Correspondence of the two group lists

The status column records the earlier group status. Each linked revised record has a proved group in the scope stated there. “Both” counts one entry.

| Source list | Catalogue record | Earlier status | Revised proof |
|---|---|---|---|
| First | [`affine-q-krawtchouk`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-affine-q-krawtchouk) | Proved | [Affine q-Krawtchouk under rational composition](../manuscripts/2026-12-12-classifications/affine-q-krawtchouk-rational-composition-groups.md) |
| First | [`askeywilson`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-askeywilson) | Proved | [Askey–Wilson under rational composition](../manuscripts/2026-12-12-classifications/askey-wilson-rational-composition-groups.md) |
| First | [`big-q-jacobi`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-big-q-jacobi) | Proved | [Big q-Jacobi under rational composition](../manuscripts/2026-12-12-classifications/big-q-jacobi-rational-composition-groups.md) |
| First | [`big-q-laguerre`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-big-q-laguerre) | Proved | [Big q-Laguerre under rational composition](../manuscripts/2026-12-12-classifications/big-q-laguerre-rational-composition-groups.md) |
| Second | [`binomial-taylor-moving-diagonal-residuals`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-binomial-taylor-moving-diagonal-residuals) | Not determined | [The moving half-integral Taylor diagonal](../manuscripts/2026-12-12-classifications/taylor-moving-diagonal-groups.md) |
| First | [`continuous-dual-hahn`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-continuous-dual-hahn) | Proved | [Continuous dual Hahn under rational composition](../manuscripts/2026-12-12-classifications/continuous-dual-hahn-rational-composition-groups.md) |
| First | [`continuous-dual-q-hahn`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-continuous-dual-q-hahn) | Proved | [Continuous dual q-Hahn under rational composition](../manuscripts/2026-12-12-classifications/continuous-dual-q-hahn-rational-composition-groups.md) |
| First | [`continuous-hahn`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-continuous-hahn) | Proved | [Continuous Hahn under rational composition](../manuscripts/2026-12-12-classifications/continuous-hahn-rational-composition-groups.md) |
| First | [`continuous-q-hahn`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-continuous-q-hahn) | Proved | [Continuous q-Hahn under rational composition](../manuscripts/2026-12-12-classifications/continuous-q-hahn-rational-composition-groups.md) |
| First | [`dual-hahn-generic-parameters`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-dual-hahn-generic-parameters) | Proved | [Dual Hahn under rational composition](../manuscripts/2026-12-12-classifications/dual-hahn-rational-composition-groups.md) |
| First | [`dual-q-hahn`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-dual-q-hahn) | Proved | [Dual q-Hahn under rational composition](../manuscripts/2026-12-12-classifications/dual-q-hahn-rational-composition-groups.md) |
| Both | [`dyadic-necklace-every-integral-level-and-power`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-dyadic-necklace-every-integral-level-and-power) | Not determined | [Dyadic necklaces at all integral levels](../manuscripts/2026-12-12-classifications/dyadic-necklace-integer-groups.md) |
| Second | [`fifth-parameter-binomial-taylor-polynomials`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-fifth-parameter-binomial-taylor-polynomials) | Not determined | [Binomial Taylor sections at fifths](../manuscripts/2026-12-12-classifications/taylor-fifth-power-groups.md) |
| Second | [`five-halves-binomial-taylor-polynomials`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-five-halves-binomial-taylor-polynomials) | Proved | [Binomial Taylor sections at five halves](../manuscripts/2026-12-12-classifications/taylor-five-halves-power-groups.md) |
| Second | [`gegenbauer-five-halves-seven-halves`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-gegenbauer-five-halves-seven-halves) | Partial | [Positive half-integral Gegenbauer polynomials under every power](../manuscripts/2026-12-12-classifications/gegenbauer-positive-power-groups.md) |
| Both | [`hahn-centered-fixed-shapes-all-powers`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-hahn-centered-fixed-shapes-all-powers) | Partial | [Centered Hahn groups at fifteen symmetric shapes](../manuscripts/2026-12-12-classifications/centered-hahn-full-groups.md) |
| First | [`hahn-fixed-edge-shapes-all-powers`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-hahn-fixed-edge-shapes-all-powers) | Proved | [Endpoint Hahn groups after simultaneous powers](../manuscripts/2026-12-12-classifications/hahn-endpoint-cutoff-powers.md) |
| First | [`hahn-generic-parameters`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-hahn-generic-parameters) | Proved | [Hahn under rational composition](../manuscripts/2026-12-12-classifications/hahn-rational-composition-groups.md) |
| Second | [`half-integral-laguerre-fixed-band-powers`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-half-integral-laguerre-fixed-band-powers) | Not determined | [Laguerre polynomials at sixty-four half-integral parameters](../manuscripts/2026-12-12-classifications/laguerre-half-integral-groups.md) |
| First | [`krawtchouk-generic-parameters`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-krawtchouk-generic-parameters) | Proved | [Krawtchouk under rational composition](../manuscripts/2026-12-12-classifications/krawtchouk-rational-composition-groups.md) |
| First | [`meixner-generic`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-meixner-generic) | Proved | [Meixner under rational composition](../manuscripts/2026-12-12-classifications/meixner-rational-composition-groups.md) |
| Second | [`negative-half-integral-gegenbauer-residuals`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-negative-half-integral-gegenbauer-residuals) | Not determined | [Negative half-integral Gegenbauer polynomials and their endpoint factors](../manuscripts/2026-12-12-classifications/gegenbauer-negative-groups.md) |
| First | [`q-hahn`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-q-hahn) | Proved | [q-Hahn under rational composition](../manuscripts/2026-12-12-classifications/q-hahn-rational-composition-groups.md) |
| First | [`q-meixner`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-q-meixner) | Proved | [q-Meixner under rational composition](../manuscripts/2026-12-12-classifications/q-meixner-rational-composition-groups.md) |
| First | [`q-racah`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-q-racah) | Proved | [q-Racah under rational composition](../manuscripts/2026-12-12-classifications/q-racah-rational-composition-groups.md) |
| First | [`quantum-q-krawtchouk`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-quantum-q-krawtchouk) | Proved | [Quantum q-Krawtchouk under rational composition](../manuscripts/2026-12-12-classifications/quantum-q-krawtchouk-rational-composition-groups.md) |
| Second | [`quarter-parameter-binomial-taylor-polynomials`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-quarter-parameter-binomial-taylor-polynomials) | Not determined | [Binomial Taylor sections at quarters](../manuscripts/2026-12-12-classifications/taylor-quarter-power-groups.md) |
| First | [`racah-generic-parameters`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-racah-generic-parameters) | Proved | [Racah under rational composition](../manuscripts/2026-12-12-classifications/racah-rational-composition-groups.md) |
| Second | [`reflected-half-integral-taylor-polynomials`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-reflected-half-integral-taylor-polynomials) | Not determined | [Reflected half-integral Taylor sections](../manuscripts/2026-12-12-classifications/taylor-reflected-power-groups.md) |
| Second | [`square-root-taylor-polynomials`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-square-root-taylor-polynomials) | Proved | [Square-root Taylor sections under every power](../manuscripts/2026-12-12-classifications/taylor-square-root-power-groups.md) |
| Second | [`ternary-necklace-complete-prime-power-levels`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-ternary-necklace-complete-prime-power-levels) | Not determined | [Ternary necklaces and cubic trinomials under every power](../manuscripts/2026-12-12-classifications/ternary-necklace-coefficient-groups.md) |
| Second | [`ternary-necklace-two-three-smooth-levels`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-ternary-necklace-two-three-smooth-levels) | Not determined | [Ternary necklaces at prime powers with smooth exponent](../manuscripts/2026-12-12-classifications/ternary-necklace-smooth-groups.md) |
| Second | [`third-parameter-binomial-taylor-polynomials`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-third-parameter-binomial-taylor-polynomials) | Not determined | [Binomial Taylor sections at thirds](../manuscripts/2026-12-12-classifications/taylor-third-power-groups.md) |
| Second | [`third-quarter-laguerre-fixed-parameter-powers`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-third-quarter-laguerre-fixed-parameter-powers) | Not determined | [Laguerre polynomials at thirds and quarters under every power](../manuscripts/2026-12-12-classifications/laguerre-third-quarter-groups.md) |
| Second | [`three-halves-binomial-taylor-polynomials`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-three-halves-binomial-taylor-polynomials) | Proved | [Binomial Taylor sections at three halves](../manuscripts/2026-12-12-classifications/taylor-three-halves-power-groups.md) |
| First | [`wilson`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-wilson) | Proved | [Wilson under rational composition](../manuscripts/2026-12-12-classifications/wilson-rational-composition-groups.md) |

## Additional records

| Catalogue record | Group status | Proof |
|---|---|---|
| [`big-q-jacobi-fixed-third-rational-compositions`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-big-q-jacobi-fixed-third-rational-compositions) | Proved | [Big q-Jacobi polynomials with a fixed third shape](../manuscripts/2026-12-12-classifications/big-q-jacobi-fixed-third-groups.md) |
| [`gegenbauer-positive-band-all-coordinates`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-gegenbauer-positive-band-all-coordinates) | Proved | [Positive half-integral Gegenbauer residuals under both shifted powers](../manuscripts/2026-12-12-classifications/gegenbauer-shifted-power-groups.md) |
| [`hahn-fixed-unequal-real-shapes`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-hahn-fixed-unequal-real-shapes) | Partial | [Hahn polynomials with arbitrary real shapes in the orthogonality range](../manuscripts/2026-12-12-classifications/hahn-fixed-shape-irreducibility.md) |
| [`higher-order-eulerian-simultaneous-powers`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-higher-order-eulerian-simultaneous-powers) | Proved | [Higher-order Eulerian polynomials with simultaneous powers](../manuscripts/2026-12-12-classifications/higher-eulerian-native-power-groups.md) |
| [`iliev-xu-hahn-all-parameters`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-iliev-xu-hahn-all-parameters) | Partial | [The Iliev–Xu conjecture for bivariate Hahn polynomials](../manuscripts/2026-12-12-classifications/iliev-xu-hahn-irreducibility.md) |
| [`monic-cubic-seed-powers`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-monic-cubic-seed-powers) | Proved | [Powers of monic polynomials of degree at most three](../manuscripts/2026-12-12-classifications/cubic-seed-radical-groups.md) |
| [`monomial-symmetric-all-shapes`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-monomial-symmetric-all-shapes) | Partial | [Monomial symmetric polynomials for all partitions in rank at least three](../manuscripts/2026-12-12-classifications/monomial-symmetric-all-shapes.md) |
| [`q-bateman-multiplicative-fourier-coordinate`](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-q-bateman-multiplicative-fourier-coordinate) | Proved | [Fourier-coordinate q-Bateman polynomials with powers of the base and argument](../manuscripts/2026-12-12-classifications/q-bateman-fourier-native-groups.md) |

## Verification

The [source manifest](../manuscripts/2026-12-12-classifications/source-manifest.json) binds the revised Markdown, HTML inputs and catalogue IDs. The two archive manifests cover 133 and 219 files respectively. The [verification inventory](../../scripts/family_classifications/inputs.json) records the origins of the finite calculation inputs. The [replay guide](../../scripts/family_classifications/README.md) explains each finite range and its role.

Run these checks at the repository root.

```sh
python -m pip install -r scripts/family_classifications/requirements.txt
python -B scripts/check-family-group-fidelity.py --self-test
python -B scripts/check-family-group-fidelity.py
python -B scripts/check-family-group-fidelity.py --config scripts/classification-chapters.json --manifest literature/manuscripts/2026-12-12-classifications/source-manifest.json
python -B scripts/check_legendre_extensions.py
python -B scripts/family_classifications/verify_gegenbauer_shifts.py
python -B scripts/check_taylor_extensions.py
python -B scripts/family_classifications/run_checks.py --diagnostics --reports
npm ci
npm run build
npm run check
node --max-old-space-size=5120 --test scripts/*.test.mjs
```

The main replay has 37 finite checks, eight earlier inputs, one consistency check and eleven diagnostics. Three supplemental programs check the Legendre prime intervals, the Laguerre cubic, the shifted Gegenbauer data and the Taylor identities. Exact finite checks establish the cited finite steps. Source comparisons detect transcription and linking errors. Neither procedure supplies a formal verification of the infinite mathematical arguments.
