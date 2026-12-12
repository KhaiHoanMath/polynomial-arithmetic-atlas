# Half-integral Taylor sections with fixed numerator

## 1. Exact factorization in two ranges {#taylor-half-integral-classification-theorem}

For the rising factorial \((s)_j\) write
\[
 B_{s,n}(Y)=\sum_{j=0}^n\frac{(s)_j}{j!}Y^j,\qquad n,d\ge1.
\]
Over \(\mathbb Q\), the following two ranges have complete factorizations.

* **Positive numerator.** If \(a=1\) or \(a\) is an odd prime, then
  \(B_{a/2,n}(X^d)\) is irreducible. The
  [positive-parameter proof](half-integral-taylor-powers.html#ffi-thm-taylor-positive)
  uses incompatible local factor degrees and the root product.
* **Negative numerator.** If \(a=1,3,\ldots,39\), then
  \(B_{-a/2,n}(X^d)\) is irreducible except when \(n=a>1\).
  In that case, with \(m=(a-1)/2\), the complete factorization is
  \[
    (X^d-2)R_m(X^d),\qquad
    R_m(Y)=\frac{B_{-m-1/2,\,2m+1}(Y)}{Y-2}.
  \]
  At \(a=n=1\) the whole section is \(-\tfrac12(X^d-2)\).
  The [negative-parameter proof](half-integral-taylor-powers.html#ffi-thm-taylor-negative)
  treats \(n\ge\max(26,2a+4)\) uniformly and supplies
  [exact certificates](half-integral-taylor-powers.html#ffi-subsec-taylor-replay)
  for the \(920\) remaining pairs.

The two-factor identity extends to every odd \(a>1\) on the diagonal
\(n=a\), by the [unbounded diagonal proof](half-integral-taylor-powers.html#ffi-thm-taylor-diagonal).

## 2. Known full permutation groups

The following are the all-power results used in these ranges.
Each link gives the action on the roots after substitution.

| Parameter | Indices | Group computation |
|:--|:--|:--|
| \(s=-1/2\) | all \(n\) | [Square root](taylor-square-root-power-groups.html) |
| \(s=1/2\) | all \(n\) | [Central binomial with \(c=1/4\)](taylor-central-binomial-powers.html) |
| \(s=3/2\) | all \(n\) | [Three halves](taylor-three-halves-power-groups.html) |
| \(s=5/2\) | all \(n\) | [Five halves](taylor-five-halves-power-groups.html) |
| \(s=-a/2\) | \(n=(a+1)/2\) | [Reflected sequence](taylor-reflected-power-groups.html) |
| \(s=-a/2\) | \(n=a>1\) | [Moving diagonal, including both factors](taylor-moving-diagonal-groups.html) |

At \(n=1\) the sole root before substitution is \(-1/s\), so the
[rational-seed test](taylor-local-and-radical-tests.html#rational-seeds)
also computes every group in that degree. A uniform all-power group
classification for the two entire numerator ranges is still missing.
