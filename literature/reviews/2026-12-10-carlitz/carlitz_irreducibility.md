# Independent audit of the Carlitz irreducibility proof

**Reviewed:** 10 December 2026.
**Scope:** `carlitz_q_eulerian_irreducibility.tex`, the associated statements in `README.md` and `SOURCES.md`, and the reviewed verification program `verify_carlitz.py`. The full-wreath-product proof in the separate Galois manuscript is outside this audit.

## Verdict

**The irreducibility theorem, the general two-layer criterion, its algebraic-integer extension, the perturbation corollary, the power-substitution corollary, and the stated rational-base-change proposition pass this audit. I found no mathematical gap or counterexample within their stated hypotheses.**

The proof is uniform in the index. The arithmetic lemma does not depend on the finite search, and the exceptional case at index 20 has two valid independent closures. The general two-layer theorem uses the closure that genuinely depends only on those two layers.

The principal editorial requirement is to retain the exact scopes. In particular:

1. The main theorem concerns an indeterminate `q`, rather than every numerical specialization.
2. The general two-layer theorem fixes the degree in `T` and the constant coefficient in `T`. “Arbitrary higher coefficients” means coefficients above the two prescribed `q` layers, within those fixed `T` degrees.
3. For even index, the general theorem allows one central linear factor; it fixes that factor to `1 + q^(n/2) T` only under the additional monomial-leading-coefficient hypothesis.
4. The rational-base-change theorem requires its displayed conditions on the numerator and denominator. It must not be shortened to a statement about arbitrary rational substitutions.

The explicit counterexample in §6 below shows why the last distinction matters. No correction to the proposition as actually written is needed.

## 1. Exact theorem audited

With

\[
C_n(T,q)=\sum_{\pi\in S_n}T^{\operatorname{des}(\pi)}q^{\operatorname{maj}(\pi)},
\qquad
R_n=\begin{cases}C_n,&n\text{ odd},\\
C_n/(1+q^{n/2}T),&n\text{ even},\end{cases}
\]

the proof establishes that `R_n` is irreducible in `K(q)[T]` for every characteristic-zero field `K` and every `n >= 3`. In particular, it is absolutely irreducible as a bivariate polynomial. For even `n >= 4`, the displayed linear factor and `R_n` are distinct and give the complete factorization of `C_n`. The stated small cases `C_1 = 1` and `C_2 = 1 + q T` are correct.

The claims do not imply irreducibility after every numerical specialization. For example,

\[
R_3(T,-1)=1-T^2.
\]

The complete Galois-group classification requires the separate Galois argument. Neither this irreducibility audit nor the base-change proposition alone certifies that classification.

## 2. Main proof: checks of the logical dependencies

### 2.1 Normalization, forced factor, and the two boundary layers

The recurrence in the manuscript agrees with Foata's equation (5.5). The first examples agree with both Foata and Carnevale–Voll. Complementing letters and reversing positions give the stated coefficient reciprocity, including its power of `q`. At even index, the substitution `T = -q^(-n/2)` changes the reciprocal multiplier to `-1`. The recursive division then takes place in `Z[q,T]`; no division by a nonunit coefficient is being silently used.

The two combinatorial counts are correct. The least descent-position sum is `e_k = k(k+1)/2`; the unique descent set at this sum is `{1,...,k}`. At the next sum the unique set is `{1,...,k-1,k+1}`. Counting the latter by the two failed inequalities gives exactly

\[
c_k=\binom{n-1}{k},\qquad
d_k=(n+1)\binom{n-1}{k}-\binom{n+1}{k+1}.
\]

The endpoint cases `k = 0` and `k = n-1` have `d_k = 0` and are handled correctly.

### 2.2 Formal branches and their first two terms

After the substitution `T = q^(-j) U`, the exponent of the `k`th term is

\[
\frac{(k-j)(k-j+1)}2.
\]

This is nonnegative for every integer `k`, and it vanishes precisely for `k = j-1,j`. The nonzero residual root `-j/(n-j)` is simple. Formal Hensel lifting therefore gives one root in `Q((q))` of each valuation `-j`, for `1 <= j <= n-1`.

The coefficient calculation for the inverse roots

\[
y_j=-1/T_j=r_jq^j+b_jq^{j+1}+O(q^{j+2})
\]

is correct, including both endpoints:

\[
r_j=\frac{n-j}{j},\qquad
b_j=\frac{n^2(n-2j)}{j^2(j+1)(n-j+1)}.
\]

Only the first two coefficient layers of the polynomial are used here. Distinct valuations give distinct roots and identify the removed even-index root with the central branch.

### 2.3 The arithmetic lemma is an all-index proof

I checked the divisibility reduction and both estimates. With

\[
m=k+1,\quad d=(a-1)k+1,\quad M=(k-1)^2(k+1),
\]

integrality first gives `d | a^2 m`, hence `d | M`. Thus `D = M/d` is a positive integer satisfying `D = 1 (mod k)`.

For `epsilon = 0`, the argument `0 < r` and `k | r`, followed by `r < a^2/(k+1)`, forces `a >= k+1`. This yields `0 < D < k`, so `D = 1`; the ensuing congruence gives only the excluded value `a = k = 2`.

For `epsilon = 1`, the integer `s = (r+a)/k` is positive. The stated upper bound implies `a > k/2`. The displayed identity then proves `D < 2k+1`, so `D` is either `1` or `k+1`. The first case is impossible modulo `k+1`; the second gives `a = k-1` and `k+1 | 6`. Under `a >= 3`, this leaves exactly `(a,k,epsilon) = (4,5,1)`.

There is no unexamined tail in either variable. The search through 4000 is a check of this proof, rather than its justification.

### 2.4 Integral factors and the exceptional index

Because the polynomial has constant coefficient 1 in `T`, its nonconstant factors over `Q(q)` can be normalized in `Z[q,T]` with constant coefficient 1. The least branch `k` of a factor omitting branch 1 forces `k | n` from the leading trace coefficient. A least branch above `n/2` is impossible, and the central branch has already been removed from `R_n`. The next trace coefficient therefore invokes the arithmetic lemma with precisely its hypotheses.

At `n = 20`, the ordinary Eulerian identity yields

\[
E_{20}(T)\equiv(1+T)(1-T)^{18}\pmod{19}.
\]

Consequently `R_20(1+Y,1)` is monic of degree 18, all its nonleading coefficients are divisible by 19, and its constant coefficient is `20!/2`, with 19-adic valuation one. The Eisenstein argument is correct. Specialization preserves the degrees of both hypothetical factors: their leading coefficients multiply to `q^180`, so each is a signed power of `q`.

### 2.5 Absolute irreducibility does not conceal a constant-field assumption

For every characteristic-zero `K`, a normalized factor over `K(q)` has coefficients in `K[q]`. Every root belongs to `Q((q))`, and the normalized factor is a product over a subset of the inverse-root branches. Its coefficients consequently lie in

\[
K[q]\cap\mathbb Q[[q]]=\mathbb Q[q]
\]

inside `K[[q]]`. This proves descent to `Q(q)` even when `K` contains transcendental elements over `Q`. The argument is stronger than checking only algebraic number fields.

## 3. The general two-layer criterion, with its exact even-index conclusion

The hypotheses are:

\[
P(T,q)=\sum_{k=0}^{n-1}a_k(q)T^k\in\mathbb Z[q,T],\qquad P(0,q)=1,
\]

and

\[
a_k(q)=q^{e_k}\bigl(c_k+d_kq+O(q^2)\bigr)
\quad(0\le k\le n-1),
\]

with the `c_k,d_k` just displayed. These conditions fix `deg_T P = n-1`. They do not permit new terms of degree `T^n` or above, and the condition `P(0,q)=1` must remain in force.

The conclusion is exactly:

- **Odd `n`:** the whole polynomial `P` is absolutely irreducible, of degree `n-1` in `T`.
- **Even `n`:** either the whole polynomial is absolutely irreducible, or
  \[
  P=(1+h(q)T)Q,
  \]
  where `h` is an integer polynomial satisfying
  \[
  h(q)=q^{n/2}+O(q^{n/2+2}),
  \]
  and `Q` is absolutely irreducible of degree `n-2` in `T`. These two factors are distinct. There are no additional nonconstant factors.
- **Additional leading-coefficient hypothesis:** if `a_(n-1)(q)=q^(n choose 2)`, then necessarily `h(q)=q^(n/2)`.

Thus the unrestricted two-layer criterion does not always identify the possible linear factor with the original Carlitz factor. The manuscript correctly includes the extra hypothesis that does identify it.

### 3.1 Why the exceptional two-layer closure works

The proof at `n = 20` uses only the rational first two terms of the branches. If the factor contains branches 5 and 6, the coefficient of `T^2 q^12` is `45/7` or `12`; integrality forces branch 7 into the same factor. If it also contains branch 8, its least `T^4` coefficient is `39/2`, impossible. Hence the complementary factor has initial branch indices `1,2,3,4,8`.

The coefficient of `T^5 q^19` of that complementary factor is

\[
\frac{3433490+184756\delta}{39},\qquad\delta\in\{0,1\}.
\]

The numerator is 8 modulo 13 in either case. There is no contribution from an unprescribed third root coefficient: the least total valuation of these five branches is 18, so valuation 19 involves only one first-order correction or the replacement of branch 8 by branch 9. This is the key point needed for the general theorem, and it is valid.

If the least branch is the central one, every additional branch has a leading inverse-root coefficient strictly between 0 and 1. The leading coefficient of the entire factor would then have a least `q` coefficient in `(0,1)`, contradicting integrality. Hence this factor is linear. All other irreducible factors must contain branch 1, so at most one such other factor exists. The absolute-descent argument applies to each factor separately.

### 3.2 A central factor can vary without the monomial hypothesis

For example,

\[
P_4=(1+(q^2+q^4)T)
\bigl(1+(3q+4q^2+3q^3)T+q^4T^2\bigr)
\]

satisfies both prescribed layers for `n = 4`. Its leading coefficient is `q^6+q^8`, and its central factor is `1+(q^2+q^4)T`, not `1+q^2T`. This is consistent with the theorem and makes the extra hypothesis transparent.

### 3.3 Algebraic integers and perturbations

The number-field extension is valid even when `O_K` is not a unique factorization domain. Taking reciprocal polynomials produces a monic factor of a monic polynomial. Its coefficients are integral over `O_K[q]` and belong to `K(q)`; normality of `O_K[q]` places them in `O_K[q]`. Every coefficient that creates an obstruction in the proof is rational, and

\[
\mathcal O_K\cap\mathbb Q=\mathbb Z.
\]

The same contradictions therefore apply. Formal lifting gives all roots in `K((q))`, so normalized factors over `overline K(q)` descend coefficientwise to `K[q,T]`. The conclusion is absolute irreducibility in the corresponding coefficient field. Finitely many algebraic-integer coefficients lie in one number field, as required.

For the perturbation

\[
C_n(T,q)+c q^sT^j,
\quad 1\le j\le n-2,\quad s\ge j(j+1)/2+2,
\]

with nonzero integer or algebraic-integer `c`, the conclusion concerns the **whole perturbed polynomial**, including when `n` is even. The index range preserves the leading `T` monomial; the bound on `s` preserves the two layers. At even index, evaluating at `T=-q^(-n/2)` gives the nonzero Laurent monomial `c(-1)^j q^(s-nj/2)`. This rules out the only possible linear factor. No additional lower bound on `s-nj/2` is needed.

The manuscript's nonintegral `n = 5` counterexample was checked independently and is correct. The integrality assumption cannot be replaced by arbitrary rational higher coefficients.

## 4. Power substitutions

The power-substitution proof is valid. After replacing `q` by `q^r`, all inverse-root branches lie in `Q[[q^r]]`. A normalized polynomial factor over `K(q)` has coefficients in

\[
K[q]\cap\mathbb Q[[q^r]]=\mathbb Q[q^r].
\]

The complementary factor has the same property. Replacing `q^r` by an independent variable yields a forbidden factorization of `R_n`. The proof works for every integer `r >= 1` and every characteristic-zero `K`.

## 5. Rational base change: expanded proof suitable for integration

The proposition is correct as stated. The following slightly expanded version makes the valuation and degree argument explicit.

Let `k = overline K`, let `F = k(q)`, and let `L/F` be the splitting field of `R_n(T,q)`. Choose its embedding in `k((q))` supplied by the formal branches. The restricted `q`-adic valuation `v` on `L` has value group `Z`: it is a subgroup of the Laurent-series value group `Z` and contains `v(q)=1`. Its valuation ring is therefore a discrete valuation ring with uniformizer `q`.

Suppose

\[
\phi(s)=\frac{cs^r}{B(s)},\qquad
c\in k^\times,\quad r\ge1,\quad B(0)\ne0,\quad\deg B\le r.
\]

Write `b_r = 0` when `deg B < r`. The polynomial

\[
f(U)=cU^r-qB(U)
\]

has leading coefficient `c-q b_r`, of valuation zero. Every lower coefficient has valuation at least one; its constant coefficient `-q B(0)` has valuation exactly one. Dividing by the leading unit makes it a monic Eisenstein polynomial in this valuation ring. Thus `f` is irreducible over `L`.

The same Eisenstein argument over `F` gives `deg f = [k(s):k(q)] = r`, with `q = phi(s)`. Irreducibility over `L` then gives

\[
[Lk(s):L]=r=[k(s):k(q)].
\]

Hence `L` and `k(s)` are linearly disjoint over `k(q)`. The splitting field after base change is `Lk(s)`, and restriction identifies its Galois group over `k(s)` with the original group over `k(q)`, preserving the permutation action on roots. Transitivity, and hence irreducibility, is preserved as well.

This argument is independent of any proposed identification of the original group as a wreath product. It preserves whatever that geometric group is. In website prose, the precise conclusion belongs to `overline K(s)[T]`; if denominators are cleared to form a bivariate polynomial, take the primitive numerator rather than retaining artificial denominator factors.

## 6. Explicit counterexample outside the rational-base-change hypotheses

Set

\[
D(s)=3-4s-4s^2,\qquad
\phi(s)=\frac{8s}{D(s)}.
\]

Here the numerator has the prescribed form with `r = 1`, and `D(0)=3`, but `deg D=2 > r`. The exact identity

\[
\phi(s)^2+\phi(s)+1
=\left(\frac{3+4s^2}{D(s)}\right)^2
\]

gives the factorization

\[
\begin{aligned}
R_3(T,\phi(s))
&=\left(1+\frac{16s(3+2s)}{D(s)^2}T\right)
  \left(1+\frac{32s^2(1-2s)}{D(s)^2}T\right).
\end{aligned}
\]

This is a factorization in `Q(s)[T]`. The original `R_3` is irreducible, so arbitrary rational base changes do not preserve the conclusion. Both displayed identities were checked exactly by symbolic rational-function simplification, independently of the attachment's verifier.

This is a scope illustration, not a counterexample to the proposition in the attachment: that proposition explicitly excludes this denominator degree.

## 7. Exact verification and provenance

I read the complete verification program before execution. It imports standard Python modules and SymPy, constructs exact integers/rationals, performs symbolic assertions, and prints JSON. It has no network or publication operations and does not edit the attachment files.

The rerun passed and its output is preserved in `carlitz_verification_rerun.json`. It confirms:

| Check | Verified scope or output |
|---|---|
| Recurrence versus permutation enumeration | Every index 1 through 8 |
| First two boundary coefficients | Every index 1 through 200 |
| Independent formal two-term lifting | 19,899 branches, indices 3 through 200 |
| Arithmetic-condition search | `3 <= a <= 4000`, `2 <= k <= 4000`; only `(4,5,1)` |
| Exact bivariate factorizations | Every index 3 through 12 |
| Index-20 specialization | All 19-Eisenstein conditions; constant `20!/2` |
| Index-20 third-layer check | Both trace coefficients nonintegral |
| Index-20 two-layer closure | `45/7` versus `12`, then `39/2`, then the two nonintegral complementary coefficients |
| Symbolic all-index identities | Eight exact zero differences |
| First-layer-only counterexample | Correct |

The additional review program `check_carlitz_scope_examples.py` verifies the manuscript's rational-coefficient counterexample, the variable-central-factor example above, the rational-base-change splitting identity, and the specialization `q=-1`. Its output is `carlitz_scope_checks.json`.

These computations support the written proof. The all-index conclusion does not rest on the search bound, the bounded factorizations, or extrapolation from numerical examples. The attachment originals were not edited.

## 8. Primary sources checked and editorial suggestions

### Sources

- **Foata, author PDF:** [Eulerian Polynomials: from Euler's Time to the Present](https://irma.math.unistra.fr/~foata/paper/pub117EulerUlam.pdf). Section 5, equations (5.1), (5.4), and (5.5) give the generating identity and recurrence; Section 6 identifies the descent–major-index distribution. These are the exact normalization used here. The relevant locations are PDF pages 15–18, with printed manuscript page numbers 15–18.
- **Carnevale–Voll, primary preprint:** [Orbit Dirichlet series and multiset permutations](https://arxiv.org/pdf/1607.01292). Section 2.2, equation (2.2), gives the same bivariate definition; Example 2.6 agrees with the small examples. Lemma 2.7 classifies the unitary factor, and Remark 2.8 concerns the separate classical specialization question. It does not already prove complete generic irreducibility. These items are on printed pages 5–6.
- **Gao–Lauder, primary preprint:** [Decomposition of Polytopes and Polynomials](https://arxiv.org/pdf/math/0012099). Corollary 2, printed page 5, is correctly cited. The Carlitz zonotope is decomposable, so that sufficient criterion is inconclusive here.
- **Carlitz's original combinatorial paper:** the publisher confirms [A Combinatorial Property of q-Eulerian Numbers](https://doi.org/10.1080/00029890.1975.11993769), *American Mathematical Monthly* 82 (1975), 51–54. Adding this alongside the 1954 analytic source would make the provenance of the permutation interpretation more explicit. Foata also identifies this later combinatorial source.

The supplied Carlitz 1954 scan was not directly retrievable through the document-opening service in this pass. Its bibliographic identity was confirmed, and the exact identities needed for this audit were read in Foata's derivation and Carnevale–Voll. No step of the audit is justified by an unread theorem in that scan.

### Suggested polishing, with no change of theorem

1. Use the exact Foata equation numbers and the Carnevale–Voll lemma/remark numbers above instead of only broad section references.
2. State the even-index two-layer conclusion explicitly near any summary of the method. The linear factor is optional and may vary unless the leading coefficient is the specified monomial.
3. Retain the word “algebraic-integer” when describing freely chosen higher coefficients, and make clear that `P(0,q)=1` and `deg_T P=n-1` remain fixed.
4. In the base-change proof, say “Eisenstein in the valuation ring of the induced `q`-adic place of `L`.” The expanded proof in §5 supplies this wording and the degree argument.
5. Put the explicit denominator-degree condition next to the base-change statement. The example in §6 provides a short explanation if desired.
6. Keep irreducibility, the exact Galois-group identification, historical priority, and external refereeing as separate claims. This audit confirms the first and the stated base-change invariance; it does not certify the separate monodromy manuscript or establish a priority claim.

**Recommendation:** the irreducibility theorem and its stated extensions are suitable for integration as complete, explicitly attributed Atlas proofs after the editorial clarifications above. No mathematical repair is required within this audit's scope.
