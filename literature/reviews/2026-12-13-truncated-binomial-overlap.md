# Primary-literature overlap audit: truncated binomial groups

Checked 13 December 2026. This note concerns attribution and scope only; it does not change the frozen Daubechies theorems.

## Filaseta–Moy (2018): complete primary text inspected

Michael Filaseta and Richard Moy, *On the Galois group over Q of a truncated binomial expansion*, Colloquium Mathematicum 154 (2018), 295–308, DOI [10.4064/cm7474-3-2018](https://doi.org/10.4064/cm7474-3-2018). The complete author manuscript is available at [Moy's university page](https://webpages.leeu.edu/rmoy/files/2018/08/truncatedbinomialgaloisgroup.pdf) and [arXiv:1803.02754](https://arxiv.org/abs/1803.02754).

Their Theorem 1 fixes the degree r and proves a symmetric group for sufficiently large t, except for the separately analysed degree six. Their polynomial p_(r,t) is exactly our F_n when r=t=n. The odd-degree discriminant bound in Lemma 4 uses Siegel finiteness; Section 4 obtains the requisite prime valuation by fixed-r Thue finiteness. Neither argument gives a uniform bound t0(r) placing the diagonal t=r in the proven range. Thus the theorem does not imply the completed unbounded diagonal classes here. It can overlap individual low-degree cases, already known in the Atlas.

Their Lemma 3 gives a general discriminant formula. Substitution r=t=n yields exactly the discriminant used in our proof. This formula is prior work, not a new contribution. Their paper does not classify arbitrary input powers or their cyclotomic arithmetic intersections.

## Laishram–Yadav (2024): full results recovered through the author's thesis

Shanta Laishram and Prabhakar Yadav, *Irreducibility and Galois groups of truncated binomial polynomials*, International Journal of Number Theory 20(6) (2024), 1663–1680, DOI [10.1142/S1793042124500817](https://doi.org/10.1142/S1793042124500817). The [ISI repository record](https://digitalcommons.isical.ac.in/journal-articles/4864/) and publisher preview were accessible, but the article's full publisher PDF was not.

A complete primary substitute was obtained from Yadav's thesis, *On Some Algebraic and Dynamical Aspects of Families of Polynomials* (ISI, 2025): [repository record](https://digitalcommons.isical.ac.in/doctoral-theses/660/), [DSpace item](https://dspace.isical.ac.in/items/8121de24-58aa-4ee1-9fea-65669f8944fc), [public complete PDF](https://dspace.isical.ac.in/bitstreams/440f5167-898c-43ed-a25b-3edf1a38e9c6/download). The repository download worked directly without authentication. The reference PDF remains only in research scratch, not in the publication package.

The thesis explicitly identifies its Theorems 1–4 as the results of the 2024 paper, reference [76], and reproduces their proofs in Chapter 2. Its Theorem 4, printed page 4 (PDF page 15), identifies itself as [76, Theorem 1.4]. It assumes Baker's explicit abc-conjecture and, for fixed m at least 10, concludes S_m when the upper binomial index N satisfies

\[
N\ge (2.71851)^{3.5m}+m/2-1.
\]

The full proof appears on printed pages 41–42 (PDF pages 52–53). Their unconditional main statements concern irreducibility. The group bound is conditional and exponential in the fixed degree; it does not address arbitrary input powers.

For our diagonal N=2m+1, the displayed group hypothesis fails for every m at least 10. The remaining degrees are outside that theorem's hypotheses. Therefore this theorem does not provide the unbounded odd p^a q^b degree completion or the all-input-power classification. Its irreducibility result includes the diagonal, which was already covered by the cited Khanduja–Khassa–Laishram theorem.

## Elementary all-index irreducibility under every input power

For every `n,d>=1`, the polynomial
\[
F_n(X^d)=\sum_{j=0}^n\binom{n+j}{j}X^{dj}
\]
is irreducible over the rational numbers. This assertion is broader than
the exact Galois-group scope of the accompanying research theorem and
has a short norm proof.

The published Khanduja–Khassa–Laishram theorem gives irreducibility of
the seed `F_n`, via the truncated-binomial Möbius identity; the linear
case is immediate. If `alpha` is a seed root and `K=Q(alpha)`, then
\[
N_{K/\mathbb Q}(\alpha)=(-1)^n/\binom{2n}{n}=\nu.
\]
For `n>=2`, choose a Bertrand prime `n<q<2n`. Its valuation in
the central binomial coefficient is one, so `v_q(nu)=-1`.
For `n=1`, use `q=2`. Now choose `beta` with `beta^d=alpha`, and put
`e=[Q(beta):K]`. Since `beta` satisfies `X^d-alpha`, one has `e<=d`.
Taking norms to the rationals gives
\[
\bigl(N_{\mathbb Q(\beta)/\mathbb Q}(\beta)\bigr)^d=\nu^e.
\]
The rational `q`-adic valuation of this equality forces `d` to divide
`e`. Hence `e=d`, and `[Q(beta):Q]=nd`, proving irreducibility.
No assumption on the seed Galois group is used. Consequently the
substantive all-input-power completion in the main report is the exact
arithmetic group and irreducibility after cyclotomic base change.
The norm argument is elementary and is not asserted to be historically new.

Primary seed source: Khanduja–Khassa–Laishram,
*Some irreducibility results for truncated binomial expansions*,
J. Number Theory 131 (2011), 300–308,
[Theorem 1.1](https://arxiv.org/pdf/1306.0758),
[DOI](https://doi.org/10.1016/j.jnt.2010.08.004).

## Conclusion and limitation

Neither inspected group theorem subsumes the completed diagonal families or their all-input-power groups. Their methods and known discriminant formula are relevant prior work. This focused comparison does not establish historical priority for our results, and the publication makes no such claim. The former access limitation for the 2024 results is now resolved by the author's complete thesis reproduction.
