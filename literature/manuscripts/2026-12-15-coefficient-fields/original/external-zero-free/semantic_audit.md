# Independent semantic audit of the pinned Dedekind zero-free formalization

14 December 2026 UTC. This is a statement-and-definition audit, not a claim
that the pending local build or transitive kernel replay has succeeded.

## Verdict and verification boundary

The theorem in `Solution/DedekindZetaSolution.lean` at upstream commit
`15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4` has exactly the mathematical
strength of the Atlas hypothesis `ZF_(1/32)`: every number field has a
Dedekind zeta function with no zero in the open half-plane
`Re(s)>31/32`, with the pole at 1 excluded. I found no missing number-field
hypothesis, change of zeta function, restriction on height, or vacuity in
the target statement. Its existential formulation of analytic continuation
does not weaken this assertion.

The semantic comparison is complete. The execution gate is separate:
`verification-status.json`, as read at 17:15:24 UTC, still recorded a running
full build and no completed comparator or local axiom/type replay. Nothing
in this audit authorizes reporting those gates as passed. A successful
checked replay of this exact target would supply the external analytic
input to the five full-scope probability deductions listed below; it would
not itself formalize their probabilistic or algebraic arguments.

## 1. Exact quantifiers and conventional meanings

The source statement is:

```lean
theorem main (K : Type) [Field K] [NumberField K] :
    ∃ f : ℂ → ℂ,
      DifferentiableOn ℂ f ({1}ᶜ : Set ℂ) ∧
      (∀ s, 1 < s.re → f s = NumberField.dedekindZeta K s) ∧
      ∀ s, 31 / 32 < s.re → s ≠ 1 → f s ≠ 0
```

There are no preceding local hypotheses or unmentioned arguments in this
file. `NumberField` is the pinned standard Mathlib class: a characteristic
zero field finite dimensional over the rationals. It does not require the
field to be normal, totally real, totally complex, or to contain roots of
unity. The `Field` structure is nontrivial. Quantifying over `Type` rather
than an arbitrary universe does not omit mathematical number fields: each
has a usual small representative, for example a finite extension inside
the algebraic closure of the rationals. The expression `31 / 32` has the
real type forced by comparison with `s.re`; it is not natural-number
division.

The two half-plane conditions quantify over all complex numbers, with no
bound on imaginary part and no parameter depending on the field. The same
constant `31/32` therefore applies to all degrees and discriminants. The
statement says nothing about the boundary line `Re(s)=31/32`, and nothing
about the arbitrarily assigned finite value `f(1)`. Neither is needed by
the Atlas deductions.

The separate theorem `heckeCorollary` is not required for any of the five
probability implications. Its additional modulus and character arguments
do not become assumptions of `main`.

## 2. The function on Re(s)>1 is the actual Dedekind zeta series

At the pinned Mathlib revision
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, the file
`Mathlib/NumberTheory/NumberField/DedekindZeta.lean` defines

```lean
def dedekindZeta (s : ℂ) :=
  LSeries (fun n ↦ Nat.card {I : Ideal (𝓞 K) // absNorm I = n}) s
```

The coefficient is the number of integral ideals of absolute norm `n` in
the standard ring of integers. In
`Mathlib/NumberTheory/LSeries/Basic.lean`, `LSeries` is the infinite sum of
terms `f n / n^s`, with the zeroth term explicitly set to zero. Thus, on
the classical domain of absolute convergence `Re(s)>1`, this is

\[
  \sum_{n\geq 1}\frac{\#\{I\subseteq\mathcal O_K:N(I)=n\}}{n^s}
  =\sum_{0\ne I\subseteq\mathcal O_K}N(I)^{-s}.
\]

The standard `tsum` convention outside convergence is irrelevant: the
target requires agreement with this definition only on `Re(s)>1`.
Likewise, the zero ideal at norm zero contributes nothing, because the
zeroth L-series term is defined to be zero. The definition does not
substitute a completed zeta function, an incomplete Euler product, or an
abstract unspecified function.

The same pinned Mathlib file proves the positive class-number-formula
residue of this series at 1. This is additional confirmation of the
conventional normalization, although the semantic identification already
follows from the defining ideal sum.

## 3. Why the existential continuation is unambiguous

Let `f` be the function supplied by `main`, and let `zeta_K` denote the
classical meromorphic continuation of the ideal series. Both are
holomorphic on `C\{1}` and agree on the nonempty open half-plane
`Re(s)>1`. The punctured plane is connected, so the identity theorem gives
`f(s)=zeta_K(s)` for every `s != 1`. Consequently the nonvanishing assertion
for `f` is precisely the ordinary Dedekind zeta zero-free assertion.

This reasoning is also explicitly implemented in
`LFunctions/Dedekind/ContinuationUniqueness.lean`:

* `holomorphic_eqOn_of_open_agreement` applies analytic uniqueness on a
  preconnected open set;
* `puncturedPlane_isPreconnected` uses the real dimension two of the
  complex plane;
* `continuation_unique_off_one` takes the agreement set to be
  `{s : C | 1 < s.re}`, witnesses nonemptiness by `2`, and concludes
  equality on the complement of `{1}`.

There is therefore no freedom to select a different nonvanishing
continuation on the critical strip. Choosing a value at the excluded
point 1 cannot change the conclusion elsewhere.

## 4. The cyclotomic hypotheses are discharged internally

The forwarding theorem in
`Nonvanishing/Mellin/Quantitative/DedekindZetaNonvanishing.lean` has the same
unrestricted number-field quantifiers. Its proof obtains
`cyclotomic12_context K`, applies `mu12_continuation_ne_zero` to the
extension `CyclotomicField 12 K`, and then invokes
`dedekindZeta_zeroFree_of_abelian_extension` to descend to `K`.

The properties of being totally complex and containing a primitive
twelfth root are properties of this constructed extension. They are not
assumptions on `K`. In
`Nonvanishing/Descent/AbelianZeroTransfer.lean`, continuation uniqueness
identifies the two continuations of the extension's zeta function, and
the holomorphic quotient identity transfers nonvanishing to the base.
The needed extension is abelian over the original field; the original
field is not assumed abelian over the rationals.

I have checked this interface and the target meanings. This is not a
line-by-line informal audit of the large analytic proof or a substitute
for checking its transitive proof term and axiom closure.

## 5. Exact comparison with the Atlas hypothesis

`research-factorization/common_transfer.tex` defines `ZF_delta` by

\[
 \zeta_K(s)\ne0\qquad
 (\Re s>1-\delta,\ s\ne1)
\]

for every number field `K`, where `0<delta<=1/2`. Taking `delta=1/32`
matches the formal target exactly. In particular, no uniform height
bound, effective enumeration of root fields, or field-independent
construction of their continuations is additionally required.

The common transfer argument independently derives the uniform smoothed
prime-ideal average from this assertion and classical facts about the
completed Dedekind zeta function. Its constants may depend on `delta` but
not on the number field. The formal target supplies the uniform zero-free
location; it does not need to formalize those analytic estimates to be the
correct input to the written implication.

## 6. The five original probability scopes

| Original Atlas row | Required use of the zero-free assertion | Scope preserved by the existing implication |
|---|---|---|
| Kac polynomials with a fixed integer coefficient law | Breuillard–Varju requires no zero in a disk about 1 of radius `(log n)^5/n`; this disk lies in `Re(s)>31/32` for all sufficiently large `n`. | Every fixed nondegenerate finite integer law, conditioned on a nonzero constant term, and the full sequence of degrees. The conclusion includes the finite cyclotomic-obstruction expansion and irreducibility probability `1-O_mu(n^(-1/2))`. |
| Random multiplicative Rademacher polynomials | The common prime-ideal average with `delta=1/32` is used at `x=(N-1)^256`; the unconditional finite-field estimate is applied with a freely chosen fixed moment parameter. | Both the completely multiplicative and squarefree-supported models; for every positive epsilon, reducibility probability for `P_N/X` is `O_epsilon(N^(-1/2+epsilon))`. Repeated factors are included. |
| Dyson random-hopping Jacobi characteristic polynomials | The uniform prime average replaces the RH-dependent prime-average step; finite-field mixing is unconditional. | Every original bounded nonzero hopping law with nonconstant absolute values, every dimension, and the forced central factor in odd dimension. The residual irreducibility estimate is `1-O(exp(-cn))`; the dimension-one unit residual and always-split dimension-two case are explicitly covered. |
| One-dimensional Anderson characteristic polynomials | The same uniform prime average is combined with unconditional finite-field mixing at an exponential prime scale. | Every original bounded nondegenerate integer diagonal law and every dimension, with irreducibility probability `1-O(exp(-cn))`. |
| Babai–Vu–Wood nonsymmetric iid matrix characteristic polynomials | The uniform prime average and unconditional finite-field rank estimate give factor-count control; the separate simple-root input excludes proper powers. | Every fixed nondegenerate finitely supported integer entry law, including nonzero-mean laws, and every dimension, with irreducibility probability `1-O(exp(-cn))`. |

These are the five rows appearing in the preserved 53-row inventory. The
stronger moment or logarithmic-tail extensions in the written arguments
are additional statements, not replacements that narrow the original
finite-support scopes. The finite initial dimensions are absorbed in the
probability constants where appropriate; this is explicitly harmless for
an all-degree probability bound.

All five assertions are probability theorems of the same kind as their
original rows. They do not classify the factorization of every exceptional
realization, and they do not determine every exact Galois group. The
external formal target cannot be used to claim either stronger conclusion.

## 7. Source locations read for this audit

External pinned checkout:

* `Solution/DedekindZetaSolution.lean`;
* `DedekindZetaZeroFree/Main.lean`;
* `Nonvanishing/Mellin/Quantitative/DedekindZetaNonvanishing.lean`;
* `Nonvanishing/Mellin/Quantitative/TwelfthRootNonvanishing.lean`;
* `Nonvanishing/Descent/AbelianZeroTransfer.lean`;
* `LFunctions/Dedekind/AbelianContinuation.lean`;
* `LFunctions/Dedekind/ContinuationUniqueness.lean`;
* the pinned Mathlib `NumberField/Basic.lean`, `NumberField/DedekindZeta.lean`,
  and `LSeries/Basic.lean`.

Atlas implication sources under
`literature/manuscripts/2026-12-14-factorization/research-factorization`:

* `common_transfer.tex`;
* `arithmetic/kac_littlewood_complete_probability_proof.md`;
* `combinatorial/jacobi_unconditional_factorization.md`;
* `catalogue/multiplicative-rademacher-independent-review.md`;
* `catalogue/ct-quantitative-descent-review.md`;
* the preserved inventory in the Rudin–Shapiro completion directory.

The upstream source reference is
https://github.com/AxiomMath/DedekindZetaZeroFree/tree/15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4.
The execution evidence remains the responsibility of the separate local
verification log and its actual completed gates.
