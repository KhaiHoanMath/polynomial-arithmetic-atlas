# Final literature and attribution check: Radau and three half-integral Taylor families

Date: 9 December 2026. Scope: the all-degree rational irreducibility and exact Galois determinations for `P_n^(0,1)` (equivalently its reflected Radau family), and `B_{s,n}` for `s=-1/2,3/2,5/2`. This is a targeted predecessor search, not a proof of historical priority.

## Conclusions for publication

1. **Radau:** the closest complete primary theorem located is Nguyen-Dang's eventual theorem for fixed unequal nonnegative integral Jacobi parameters. The Atlas argument specializes its resultant comparison, obtains explicit infinite cutoffs, and supplies the finite completion. I did not locate an earlier all-degree theorem for `(0,1)` or `(1,0)`. That absence does not establish priority. The current wording “unrefereed Atlas proof ... completes the eventual theorem for the fixed parameters” is accurate; a claim of the first Radau theorem or a new general method is not established by this search.

2. **Square-root sections:** Katz and Rivin explicitly reported the `S_n` pattern for truncations of `(1-4x)^(1/2)`. Their source says the relevant evidence is experimental and normally extends through degree 2000. Thus the new complete proof should credit an already observed pattern. Wei's general theorem and Nguyen-Dang's Taylor theorem already give eventual alternating/symmetric classification for this fixed parameter; the all-degree completion is the narrower addition. I did not locate an earlier complete all-degree theorem for this particular square-root sequence, but cannot certify first priority.

3. **Positive half-powers:** all-degree irreducibility of `B_{3/2,n}` and `B_{5/2,n}` is **already a theorem of Dongsheng Wei**. More generally, his Theorem D(i) covers `B_{p/2,n}` for every odd prime `p`. The Atlas must claim only the completed exact Galois determination for these two fixed parameters, using the earlier all-degree irreducibility and eventual group results. The alternating-degree formulas are specializations of the earlier discriminant criterion, not a new discriminant formula.

4. These are fixed-family completions using existing proof mechanisms. None needs a new-method card. “No historical-priority claim is made” remains appropriate.

## Exact directly relevant primary sources

### Nguyen-Dang: eventual Jacobi theorem

Khai-Hoan Nguyen-Dang, *Arithmetic of Jacobi polynomials*, arXiv:2611.35364v1, submitted 26 November 2026, 57 pages. Primary record: <https://arxiv.org/abs/2611.35364v1>. Earlier Hexagon version: <https://hexagonmath.org/2610.00468v2>.

Theorem 1.3, introduction p. 2, fixes distinct nonnegative integers `a,b` and proves irreducibility and group `S_n` for all sufficiently large `n`, with effective threshold. It additionally gives eventual disjointness from each fixed number field. It does not state the all-degree Radau specialization. The local moment comparison in §2, the unequal-integral-parameter argument in §3, and the prime-cycle arguments in §5 are the direct method sources for the Atlas proof. The earlier resultant-comparison precedent for Legendre is Deng's *A proof of the irreducibility conjecture for Legendre polynomials*, arXiv:2609.22336v2; the present argument uses Nguyen-Dang's Jacobi extension.

### Wei: all-degree half-prime irreducibility and eventual groups

Dongsheng Wei, *Prime Witnesses and Eventual Alternating–Symmetric Galois Groups in a Jacobi Family*, Zenodo, DOI <https://doi.org/10.5281/zenodo.23115023>.

I reconfirmed the official source through <https://zenodo.org/api/records/23115023>. It is the latest record in concept record 22057088, version relation index 1. The deposit publication date is **3 October 2026**; the PDF title page is dated **1 October 2026**. The API has no `metadata.version` string for this record, so “second deposited version” is safer than inventing a numbered manuscript version. The official `main.pdf` is 534,841 bytes with MD5 `ab9757614a3648ef9dd86f1652571285`; the local file `research-2026-12-09-continuation/wei-v2.pdf` matches that size and checksum exactly. The complete fetched metadata is saved as `hypergeometric/wei-latest-source-record.json`.

The distinction between source and Atlas parameter letters matters. Wei defines

\[
J_n(x,y)=\sum_{j=0}^n\binom{y+j}{j}x^j,
\qquad B_{s,n}(x)=J_n(x,s-1).
\]

His **Theorem D(i), p. 4**, says that `J_n(x,(p-2)/2)` is irreducible over `Q` for every odd prime `p` and every degree `n>=1`. Thus it is exactly the all-degree irreducibility statement for `B_{p/2,n}`. The proof in **§4.1, p. 9** uses the three-prime witness criterion, endpoint witnesses for `n<p`, and the explicit small-degree table. Its exceptional cubic is translated to an Eisenstein polynomial. I checked the theorem, proof, and all relevant `p=3,5` cases directly.

His **Theorem A, p. 3**, is eventual: for every fixed nonintegral rational `y`, the group contains `A_n` once `n` is sufficiently large. Odd degrees then give `S_n`; even degrees are determined by the explicit square-discriminant criterion. His **Proposition 5.1, pp. 11–12**, supplies the discriminant formula, and **Corollary 9.4, p. 23**, describes the quadratic exceptional-degree parametrization. These give the eventual predictions for all three fixed `s` values in the Atlas chapter. They do not themselves close every small Galois degree for `s=3/2` or `5/2`.

The final discussion in **§10.2–10.3, pp. 24–25**, still treats the finite initial range as a further check and does not assert complete groups for these specializations. The all-degree central-binomial irreducibility in Theorem B(i) is a separate parameter `s=1/2` and should not be confused with the square-root parameter `s=-1/2`.

### Nguyen-Dang: uniform half-integral group bound

Khai-Hoan Nguyen-Dang, *Galois groups of Taylor polynomials: prescriptions and arithmetic families*, Hexagon 2610.00527v3, <https://hexagonmath.org/2610.00527v3>, PDF <https://hexagonmath.org/pdf/2610.00527v3>.

Theorem C provides the eventual fixed-parameter classification and credits Wei's rational-field predecessor. The directly applied explicit bound is **Appendix A.2, Lemma A.3, pp. 48–49**. The group criterion is **Lemma 3.3, pp. 15–16**. These are the source of the large-degree part of the Atlas half-integral completion. The source's all-degree theorems for central-binomial and Catalan polynomials do not automatically transfer to derivatives or to a square-root Taylor polynomial; the chapter correctly supplies separate local arguments.

### Katz–Rivin: exact square-root experimental predecessor

Nicholas M. Katz and Igor Rivin, *Speculations in Galois theory*, primary author PDF:
<https://web.math.princeton.edu/~nmk/kGalois_9ter.pdf>.

At the beginning of **§2, p. 2**, the authors state that the subsequent evidence is experimental, ordinarily through degree 2000. On **p. 3**, they explicitly list `(1-4x)^(1/2)` among the input series whose tested truncations always gave the symmetric group. Since these truncations equal `B_{-1/2,n}(4x)`, this is precisely the square-root family in the Atlas after rational scaling of the variable. This is a direct predecessor for the observed group pattern, even though it is not an all-degree theorem. A short citation in the new chapter is warranted.

## Nearby literature checked and why it does not already give these completions

**Cullinan–Hajir–Sell (2009)**, *Algebraic properties of a family of Jacobi polynomials*, J. Théor. Nombres Bordeaux 21, 97–108, DOI <https://doi.org/10.5802/jtnb.659>; primary author PDF <https://faculty.bard.edu/cullinan/papers/jacobi.pdf>. Its Theorem 1 fixes the degree and allows the rational parameter of `J_n(x,y)` to vary, giving all but finitely many irreducible specializations and a finite/thin exceptional set for the group. It does not uniformly resolve any of the fixed half-integral parameters as the degree varies. The special Jacobi realization is `(-1)^n P_n^(-n-1,y+1)(1-2x)`, with a parameter depending on the degree; it is not the fixed-parameter Radau family.

**Rabarison–Pazuki–Molin (2024)**, *Exponentielle tronquée et autres contes galoisiens*, Publications mathématiques de Besançon, 105–117, DOI <https://doi.org/10.5802/pmb.57>; primary PDF <https://www.numdam.org/item/10.5802/pmb.57.pdf>. Its **§4.1, printed p. 113**, gives finite computations for inverse-square-root truncations and explicitly says the alternating/symmetric property has not been proved there. The subsequent theorem concerns Padé approximants and cyclotomic fields, which are different polynomials. It supplies no all-degree square-root or positive-half-power group theorem.

**Filaseta–Moy (2018)**, *On the Galois group over Q of a truncated binomial expansion*, Colloquium Mathematicum 154, 295–308, DOI <https://doi.org/10.4064/cm7474-3-2018>; <https://arxiv.org/abs/1803.02754>, primary author PDF <https://webpages.leeu.edu/rmoy/files/2018/08/truncatedbinomialgaloisgroup.pdf>. Theorem 1 fixes the truncation degree and lets a positive integral binomial exponent vary. It does not apply to fixed nonintegral exponents.

**Laishram–Yadav (2024)**, *Irreducibility and Galois groups of truncated binomial polynomials*, International Journal of Number Theory, 1663–1680, DOI <https://doi.org/10.1142/S1793042124500817>; primary institutional record <https://digitalcommons.isical.ac.in/journal-articles/4864/>. Its stated input is likewise the positive integral exponent family `sum_{j=0}^m binom(n,j)x^j`; its ranges and conditional effective results do not include the fixed half-integral inputs here.

Searches also returned Render's paper on harmonic divisors and rationality of Jacobi zeros and Luca–Zudilin's paper on the poor man's adèle ring. I checked their relevant statements: the former addresses exclusions of particular rational/quadratic zeros, while the latter uses square-root truncations as congruence examples for evaluated sequences. Neither states the full arithmetic group determination under review.

## Search extent and limitation

I used both available search engines, with the stronger engine for the main comparison, and read the primary sources above rather than relying on aggregator summaries. Searches covered the Radau name, both Jacobi parameter orders, consecutive Legendre sums, half-integral and truncated-binomial terminology, square-root sections, and the exact positive half-powers. I also checked current 2026 preprint results and the cited older binomial literature.

This supports precise attribution and the narrower description “complete proof added in the Atlas.” It cannot rule out an unindexed older theorem or an equivalent result under another normalization. The website should therefore retain its explicit avoidance of historical-priority claims.
