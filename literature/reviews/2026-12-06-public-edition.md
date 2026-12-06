# Named polynomial catalogue: public edition

**Khai-Hoan Nguyen-Dang · 6 December 2026**

This revision publishes the named-polynomial catalogue and its research companion. The catalogue contains **479 scoped entries** within named families and classical constructions. The records distinguish base fields, parameter regimes, normalizations and residuals after forced factors have been removed. They are not a census of every named polynomial or a count of distinct discoveries.

## Public reading paths

- [Searchable catalogue](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html)
- [Contributions, proof status and priority](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/contributions.html)
- [Proof notes: 47 chapters](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/proofs.html)
- [Review scope and completed checks](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/review.html)
- [Source directory](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/sources.html)

The catalogue page also provides the two PDF volumes, CSV and JSON data, the contribution register, and the complete verification archive. The public release manifest records file sizes and SHA-256 digests. The original exposition and authored contributions are attributed to Khai-Hoan Nguyen-Dang. Earlier theorems and manuscript assertions retain their original attribution.

## Independent status columns

| Status in the stated scope | Irreducibility or factorization | Galois group |
|:--|--:|--:|
| Proved | 383 | 347 |
| Claimed | 16 | 17 |
| Partial | 60 | 102 |
| Open | 20 | 9 |
| Not determined | 0 | 4 |
| **Total** | **479** | **479** |

Both determinations are proved for 347 entries. A proved factorization can settle reducibility without proving an exact residual Galois group. “Proved” includes complete arguments supplied in the notes; it does not assert journal acceptance. “Claimed” preserves essential manuscript claims and proposed resolutions. “Not determined” describes the review's information, rather than a proof that no result exists.

## Contribution and priority corrections

The contribution register has fourteen highlighted subjects, with exact theorem scopes and links. Its classifications distinguish original theorems in the notes, proposed proofs, independent arguments, applications and finite certificates. A claim that no earlier proof was located is explicitly limited to the recorded search; it is not an unconditional historical-first assertion.

1. **Brioschi quintics.** The integer-parameter conclusion already follows from Michele Elia's 2006 nonsolvability theorem together with the factorization and discriminant arguments. The notes supply an independent proof. Priority for the finer rational stratification and height refinements remains unresolved pending a full-text comparison with the older papers. Sources: [Elia, publisher record and abstract](https://www.pphmj.com/abstract/412.htm); [Spearman, *Solvable Brioschi Resolvents* (2003)](https://doi.org/10.1007/s00200-002-0108-y).

2. **Multinacci and Stern polynomials.** Garmi's October 2026 preprint, Corollary 1.3, supplies the large-degree multinacci conclusion, with earlier small-degree results completing the range. The Stern subsequence at indices $2^k-3$ also falls under his Theorem 1.1 after taking a reciprocal residual. The companion's proofs of those assertions are independent arguments. The separate discriminant criterion and density theorem for indices $2^k+1$, $k\ge4$, have a different scope. [Garmi, arXiv:2610.22764v3, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/2610.22764v3).

3. **Bluher trinomials.** The splitting-field and semilinear root-action description is classical. Bluher's 2022 paper, §3, Theorems 3.1–3.2, explicitly credits the corresponding 2004 results and treats both characteristics. The notes give a direct exposition, count irreducible parameters for arbitrary exponent pairs, and derive an existence criterion from the primitive-divisor theorem. They make no first-priority claim for these deductions. [Bluher, author manuscript, pp. 8–9](https://arxiv.org/pdf/1610.05853); [published paper](https://doi.org/10.1016/j.ffa.2022.102012).

4. **Fekete polynomials.** The reciprocal discriminant identity is already Mináč–Nguyen–Tân, Proposition 4.4, with earlier references acknowledged there. The new certificate scope is all 686 primes in $[7,5178]$, plus eighteen individually listed primes through 5651. The 692 trace-table records and twelve small cases account for 704 distinct certified indices. The notes distinguish these certificates from the authors' separately reported irreducibility range $p<10^4$, and distinguish the full action on $2m$ roots from its induced $S_m$-action on the inverse pairs. The universal conjecture remains open. [Mináč–Nguyen–Tân, arXiv v3, Proposition 4.4, p. 30, and §4 tables](https://arxiv.org/pdf/2111.05256v3).

5. **Riley polynomials.** Irreducibility remains credited to Hoste–Shanahan. The proposed all-degree symmetric-group proof retains its proposed status. The local assertion is that inertia can move at most one pair; a repeated residue root need not imply ramification. The global argument uses the normal subgroup generated by all finite inertia groups. Kondo's criterion is cited precisely as Theorem 1 and Lemma 4, pp. 31 and 35; the real-root signature is credited to Dean–Tran. [Detailed fresh review](../../research/named-polynomials/review/2026-12-06-publication/riley-yamamura/evidence.md).

6. **Yamamura's logarithmic sections.** The notes distinguish published irreducibility and alternating-group containment, the authored density theorem, finite congruence certificates, and the still-open all-degree symmetric-group assertion. The analytic proof includes the exceptional-character correction and the precise quadratic large-sieve hypotheses. [Revised chapter](../../research/named-polynomials/proofs/38-watch.md).

7. **Heun, Adler–Moser and multiple Hermite.** Published sources supply the definitions, determinant constructions and recurrences; the group deductions in the notes are attributed separately. Shapiro's spectral determinant is located at §3, Lemma 1. The multiple-Hermite chapter now includes a sufficient geometric discriminant criterion in odd degree. It proves geometric $S_N$ whenever at least two multi-index entries equal two, while leaving the overall family classification partial. [Structural review](../../research/named-polynomials/review/2026-12-06-publication/structural/structural-audit.md).

8. **Kishi–Yamada quintics and truncated binomial expansions.** The integral classifications and finite bounds are stated exactly; published conditional group statements retain their attribution. All required Thue problems were rerun with unconditional PARI certification. The sextic bound $11\le n\le10^{1,000,000}$ remains a finite certificate, and the assertion for every $n\ge11$ remains open. [Kishi–Yamada review](../../research/named-polynomials/review/2026-12-06-publication/catalogue/kishi-yamada-proof-audit.md); [binomial review](../../research/named-polynomials/review/2026-12-06-publication/structural/binomial-arithmetic-audit.md).

## Verification record

The [public-edition review directory](../../research/named-polynomials/review/2026-12-06-publication/README.md) contains the mathematical audits, exact-check scripts and outputs. The fresh checks include:

- Every Yamamura degree through $10^9$, and all $10^8$ positive square degrees through $10^{16}$.
- 100,800 Riley reductions and 300 exact discriminant checks, including branch-point and index-prime cases.
- Every Fekete trace record's range and group conditions, plus full arithmetic reconstruction at seven selected prime indices.
- Heun norm-discriminant identities and the multiple-Hermite cluster-discriminant calculations.
- The required binomial and Kishi–Yamada Thue problems, the Pell streams and periodic covers, and the finite checks closing the necklace, Mirimanoff and Stern arguments.

The records identify which arguments were freshly checked and which were carried forward. They do not claim a fresh proof audit of every cited theorem. A source's identity or HTTP availability does not establish its mathematical content. Source versions, theorem locators, access outcomes and remaining comparisons are recorded separately.

The website build validates catalogue identifiers, proof anchors, source cross-references, mathematical rendering and downloadable-file digests. Interaction checks exercise both status filters independently, search, reset, empty results and direct entry links. Deployment verification compares the generated pages and six downloads with the live site.

The completed [source-access and deployment follow-up](2026-12-06-publication/endpoint-review.md) records direct checks of all 617 source URLs, the successful live deployment, the browser review, and an additional structural audit. Endpoint access remains separate from mathematical verification.
