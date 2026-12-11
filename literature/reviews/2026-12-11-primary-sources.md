# Primary-source and bibliography review — 11 December 2026

This review records the external inputs used when checking the attached complete-family and irreducibility reports. The bibliography changes preserve every existing citation identifier and number. Seven external primary references were added at numbers 510–516, followed by two records for the supplied reports at numbers 517–518. A subsequent related-preprint lead was added at number 519. The existing Bullock–Davis, Nagura and Nguyen-Dang Jacobi records were updated within the scopes below.

The mathematical audit of the attached arguments is separate from bibliographic verification. In particular, an externally cited theorem is credited to its original authors, and a version comparison does not turn an earlier proof audit into an audit of every page of a later version.

## Added references

| Citation identifier | Publication metadata | Input checked |
| --- | --- | --- |
| `Dimitrov2019SchinzelZassenhaus` (510) | Vesselin Dimitrov, *The Schinzel–Zassenhaus conjecture*, Annals of Mathematics, forthcoming | Explicit house bound; accepted publication status |
| `Faulkner1966SylvesterSchur` (511) | M. Faulkner, *On a theorem of Sylvester and Schur*, J. London Math. Soc. s1-41(1) (1966), 107–110 | Theorem formulation reproduced in Hanson (1973), p. 195 |
| `Hanson1973SylvesterSchur` (512) | Denis Hanson, *On a theorem of Sylvester and Schur*, Canad. Math. Bull. 16(2) (1973), 195–199 | Consecutive-product prime bound and its exceptions |
| `Hanson1972ProductPrimes` (513) | Denis Hanson, *On the product of the primes*, Canad. Math. Bull. 15(1) (1972), 33–37 | Theorem 1: explicit least-common-multiple estimate |
| `FilasetaSolan1999Ljunggren` (514) | Michael Filaseta and Ikhalfani Solan, *An extension of a theorem of Ljunggren*, Math. Scand. 84(1) (1999), 5–10 | Theorem 1 and the special cyclotomic-removal case following it |
| `ErdosSelfridge1975ConsecutiveProducts` (515) | Paul Erdős and John L. Selfridge, *The product of consecutive integers is never a power*, Illinois J. Math. 19(2) (1975), 292–301 | Theorem 1 and its implication for the gcd of prime valuations |
| `AllenFilaseta2003SecondSchur` (516) | Martha Allen and Michael Filaseta, *A generalization of a second irreducibility theorem of I. Schur*, Acta Arith. 109(1) (2003), 65–79 | Shifted-factorial irreducibility input, including its degree restrictions |

### Dimitrov: theorem and current publication status

The quantitative input is the bound

\[
\max_{\sigma}|\sigma(\alpha)|\ge 2^{1/(4d)}
\]

for a nonzero algebraic integer of degree \(d\) that is not a root of unity. Theorem 1 of the [2019 author preprint](https://arxiv.org/pdf/1912.12545) states this result. The [official Annals page](https://annals.math.princeton.edu/articles/22975) gives the equivalent reciprocal-polynomial form and records receipt on 25 December 2019, revision on 11 June 2026 and acceptance on 27 August 2026.

On the review date the journal page labels the article forthcoming and supplies no volume, pages, journal DOI or publication year. Those fields remain unassigned. The bibliography retains the 2019 preprint identifier and open manuscript link, records the accepted journal title, and makes the different dates explicit. The author preprint has the longer title *A proof of the Schinzel-Zassenhaus conjecture on polynomials*.

### Faulkner and Hanson: exact prime statements

Faulkner’s [publisher citation](https://doi.org/10.1112/jlms/s1-41.1.107) is verified, but the complete 1966 proof was not obtained during this review. The theorem used by the factorial-section proof was checked visually in the opening paragraph of [Hanson’s 1973 paper, printed p. 195](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7A13C0E854FA6A796BC3130C05497E18/S0008439500060100a.pdf/on-a-theorem-of-sylvester-and-schur.pdf).

If \(K\ge2\), \(p_K\) is the least prime exceeding \(2K\), and \(M\ge p_K\), then \(\binom{M}{K}\) has a prime divisor at least \(p_K\), with precisely the two stated exceptions \((M,K)=(9,2),(10,3)\). In the scanned formula both inequalities are non-strict where equality is allowed; text extraction alone can lose the equality marks. The bibliography therefore explicitly describes the access path through Hanson.

Hanson’s own theorem on the same page concerns a product of \(K\) consecutive integers, each greater than \(K\). It supplies a prime divisor exceeding \(3K/2\), apart from the three blocks \((3,4)\), \((8,9)\), and \((6,7,8,9,10)\). These exceptions must remain visible when that result is applied.

Hanson’s earlier [1972 paper, Theorem 1, printed p. 33](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EBCBB4096EBC2A145C743C4C0E123E69/S0008439500060835a.pdf/div-class-title-on-the-product-of-the-primes-div.pdf), establishes \(\operatorname{lcm}(1,\ldots,n)<3^n\). Its product runs over maximal prime powers at most \(n\), which is the form needed in the resultant estimates. The two papers have different theorems and separate bibliography entries. Their modern online release dates do not replace their original journal years.

### Filaseta–Solan: title and scope

The [printed article](https://journals.msp.org/mscand/article/download/968/967/999) and the [author’s bibliography](https://people.math.sc.edu/filaseta/FilasetaBibliography.pdf) use “of Ljunggren”; the [journal landing page](https://journals.msp.org/mscand/article/view/968) uses “by Ljunggren.” The bibliography follows the printed title and records the variant. The DOI is [10.7146/math.scand.a-13928](https://doi.org/10.7146/math.scand.a-13928).

Theorem 1, printed p. 6, treats Newman pentanomials after removing reciprocal irreducible factors. Immediately afterward the authors state a special case in which removal of only cyclotomic factors suffices: the largest exponent equals exactly one of the six specified doubles or pair sums of the three interior exponents. This includes the attached symmetric-outer family with its excluded central coincidence. It does not prove the unrestricted assertion that every Newman pentanomial has at most one noncyclotomic irreducible factor.

### Consecutive-product norms and shifted factorials

The [Erdős–Selfridge paper, Theorem 1, printed p. 292](https://www.renyi.hu/~p_erdos/1975-46.pdf), excludes perfect powers of exponent at least two among products of at least two consecutive positive integers. Hence the prime valuations of such a product have greatest common divisor one. This is the property required by the attached norm-degree argument. The inference applies to factorial ratios containing at least two consecutive factors. The seed polynomial must already be irreducible; the norm argument supplies the passage to all substitutions \(x\mapsto x^u\).

Theorem 2 on the same page gives a stronger valuation statement. For \(k\ge3\), \(\ell\ge2\), \(n\ge0\), and \(n+k\ge p(k)\), where \(p(k)\) is the least prime at least \(k\), some prime \(p\ge k\) satisfies

\[
v_p((n+1)\cdots(n+k))\not\equiv0\pmod\ell.
\]

The Zernike argument uses this large-prime conclusion. The source theorem concerns positive products. The application to signed products or root-of-unity multipliers uses the separate fact that roots of unity have zero finite-place valuations. The norm transfer retains its precise gcd hypothesis: for example, a rational norm of \(-4\) has valuation gcd \(2\) and does not pass the all-power test.

The [Allen–Filaseta publisher volume page](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/109) verifies the title, authors, year, pages and DOI. The [publisher PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/82507) supplies Theorem 2 and the Newton-polygon lemma used for the \((j+1)!\) denominators. Its leading-coefficient restriction and exceptional degrees are part of the input. The attached ternary and height-two classifications separately resolve their remaining coefficient patterns and degrees.

## Supplied reports and their web editions

Two records now identify the reports as research notes, reviewed on 11 December 2026, with author attribution to Khai-Hoan Nguyen-Dang:

- NguyenDang2026WholeFamilies (517), *Complete irreducibility in selected polynomial families*, links to the [necklace, factorial and Newman overview](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/whole-polynomial-families.html).
- NguyenDang2026CompleteIrreducibility (518), *Complete irreducibility results for selected polynomial families*, links to the [orthogonal-family overview](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/orthogonal-complete-irreducibility.html).

Titles and dates follow the uploaded sources. The records identify the stated parameter ranges, keep irreducibility separate from exact Galois groups, and do not imply irreducibility of every specialization of a generic parameter-field theorem. The Capelli article presents the norm criterion with a complete degree-and-norm proof; the Newman article presents the explicit divisor tests and all-power factorization for symmetric outer exponents. The unrestricted Newman question remains open.

## Existing records corrected or extended

### Bullock–Davis: published in 2012

`BullockDavis2011StrongIrreducibility` retains identifier and bibliography number 507. The record now describes the journal article in *Topology and its Applications* 159(1) (2012), 133–143, DOI [10.1016/j.topol.2011.08.019](https://doi.org/10.1016/j.topol.2011.08.019). The 2011 date belongs to the [open arXiv manuscript](https://arxiv.org/abs/1105.2590), which remains linked. Davis’s [university publication list](https://www.uwec.edu/profiles/daviscw) and [CV](https://people.uwec.edu/daviscw/CV/CV.pdf) confirm the January 2012 journal publication and DOI.

Corollary 4.2 was read in the [author PDF](https://arxiv.org/pdf/1105.2590). An irreducible primitive integer polynomial is strongly irreducible if some prime occurs exactly once in either its leading or its constant coefficient. The attached norm argument uses the gcd of the valuations of a rational root norm, and gives a distinct sufficient test. For example, \(2x^2+x+2\) satisfies Corollary 4.2, while its root norm is \(1\), so the norm test alone gives no all-power conclusion. Neither the bibliography nor the article attributes a new general criterion to the 2026 report.

### Nagura: explicit small threshold

The existing Nagura reference, number 491, retains its prime-interval use in the older proofs. The annotation now also records the theorem on [printed p. 180](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf): for every real \(x\ge8\), a prime satisfies \(x<p<3x/2\). This is the interval used in the all-residue factorial argument. The original \(6x/5\) interval and its endpoint check remain documented.

### Jacobi: current v2 and preserved v1 audit history

`NguyenDang2026Jacobi` retains identifier and number 236. The [current manuscript](https://arxiv.org/pdf/2611.35364v2) is arXiv v2, dated 10 December 2026. The record now points to that version while retaining the explicit [v1 PDF](https://arxiv.org/pdf/2611.35364v1), [v1 HTML](https://arxiv.org/html/2611.35364v1), and the earlier companion verification commit `4dcebb408099c46e16258b0129e8d108299f3a93`.

The version comparison covered Theorems 1.1–1.6, Corollary 1.7, Lemmas 2.2–2.7, Lemmas 3.2–3.3, Theorem 3.4, Lemma 5.11 and Lemma C.1. Their numbering and hypotheses agree between the compared versions; bracketed bibliography numbers changed. This finding preserves the validity of those statement locators. The record distinguishes that comparison from the earlier, specifically scoped proof and certificate audits and does not claim a new full audit of v2.

## Related preprint found by the restored collector

Reference 519 records [Wei Xie’s second Zenodo deposit](https://zenodo.org/records/25076675), dated 11 December 2026; the filename’s `v75` identifies an internal version. Only scoped preprint claims are listed. The Atlas’s proved statuses and proof dependencies are unchanged.

## Validation scope

The reference identifiers and numbers already present before this change were preserved. New numbers 510–519 were allocated after the previous maximum of 509, without filling old gaps. Only the three existing entries named above and the bibliography’s checked-through date were changed. The content validator checks the complete citation graph, duplicate DOI/arXiv identifiers, URLs, subject indices and escaped mathematical strings. The article edits cover `capelli-composition`, `newman-pentanomials` and `orthogonal-families`; their pre-existing sections and question identifiers remain available. This review does not change a theorem’s catalogue status by itself.
