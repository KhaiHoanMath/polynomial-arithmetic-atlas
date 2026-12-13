# Literature check of the two catalogue records labelled Open

Checked on 13 December 2026, Asia/Shanghai. The reference catalogue remains commit `28b405798c46c0d9781b30aacadc05e4d4adab0f`.

## 1. Logarithmic Taylor polynomials

For \(F_n(X)=1+\sum_{j=1}^n X^j/j\), the catalogue's stated known ranges agree with the published paper by John Cullinan and Rylan Gajek-Leonard, *On the Discriminants of Truncated Logarithmic Polynomials*, **Integers 25 (2025), A39**, published 25 April 2025. The paper states irreducibility and alternating containment in every degree, proves nonsquare discriminant for \(n\not\equiv1\pmod4\) and odd prime powers, and treats \(n=mq\) for fixed \(m\) and all sufficiently large primes \(q\). Proposition 2 treats every prime \(q\) for \(m=3,5,7\). Its final section explicitly leaves the all-degree conjecture unresolved. Searches of current primary-source records and author publication pages found no later all-degree resolution.

The exact per-input rule “\(A_n\) if the discriminant is square, \(S_n\) otherwise” is already available. It must not be described as a proof of Yamamura's conjecture that \(S_n\) always occurs. No correction to the overview's unresolved mathematical scope is needed; the final journal article is the preferred citation over the 2024 arXiv version.

Primary sources:

* [Published article](https://math.colgate.edu/~integers/z39/z39.pdf), particularly Theorems 1, 3, 5 and Proposition 2; [DOI](https://doi.org/10.5281/zenodo.15283716).
* [Gajek-Leonard's publication page](https://www.math.union.edu/~gajekler/), listing the final journal publication.
* [Original arXiv record](https://arxiv.org/abs/2401.14138).

## 2. Ordinary Tutte polynomials

Goodall–Jouve–Sereni's [arXiv:2510.05658](https://arxiv.org/abs/2510.05658) is a material later source absent from the catalogue's summary. Its unrestricted connected-matroid statement remains Conjecture 1.1. Its uniform-matroid theorem has the qualification “sufficiently large size for each fixed rank”; it is a theorem over \(\mathbb Q(Y)\), not just a theorem about a fixed specialization.

The direct proof in `uniform_tutte_complete.md` now removes that qualification: every connected uniform matroid has geometric and arithmetic group \(S_r\) over every characteristic-zero field. The main audit can therefore add a fifth progress notice, while retaining the unrestricted connected-matroid record's unresolved scope. This is a completed subfamily, not a completion of the entire catalogue record.

## 3. Caution when using the retrieved Tutte preprint

The arXiv v1 PDF, printed page 17, Remark 3, contains a general assertion that a finite extension of the constant field preserves the Galois group. That assertion is false without a regularity hypothesis. A direct counterexample, independent of this literature, is
\[
 X^3-Y:
 \quad \operatorname{Gal}_{\mathbb Q(Y)}=S_3,
 \qquad
 \operatorname{Gal}_{\mathbb Q(\zeta_3)(Y)}=C_3.
\]
Indeed, the splitting field is \(\mathbb Q(\zeta_3,Y^{1/3})\); its arithmetic degree is six and its degree after adjoining \(\zeta_3\) is three. The polynomial is absolutely irreducible in two variables, so absolute irreducibility does not repair the general assertion. This does not disprove the Tutte-family conclusions, but a constant-field claim relying solely on that remark requires an additional argument.

Our uniform-matroid proof avoids the issue by establishing \(S_r\) geometrically before identifying the arithmetic group. The author's currently retrieved publication page lists the paper as to appear in *Algebraic Combinatorics*; no claim about an unseen revised journal text is made here.

## Exact diagnostic result for the new uniform proof

`verify_uniform_tutte.py` independently checked both differential identities, four endpoint identities, and the hyperbola identity for all **190** pairs \(1\le r<N\le20\). It directly computed **45** discriminants for \(N\le10\), confirming squarefreeness and degree \((N-r)(r-1)\). The critical-value collision identity was checked symbolically with free parameters. All checks passed in **2.926 seconds**. These diagnostics check the derivation; the infinite theorem is proved independently of them.
