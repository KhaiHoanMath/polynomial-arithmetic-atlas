# Private literature review · 6 December 2026

This is a local editorial revision prepared for private document review. No files were pushed or published. It updates two explanatory articles and the bibliography; it does not change the canonical verification catalogue, certificate archive, or any question-status label.

## Changes and evidence

| Location | Previous coverage | Revision and reason |
| --- | --- | --- |
| `touchard#known`, new `touchard#finite-fibers`, and `touchard-wilf` | The discussion stopped at the corrected 2016 bound on the zero fiber. | Added Campbell’s preprint result for every integer fiber of the complementary Bell sequence, with its preprint status. The possible extra Wilf zero remains unresolved. |
| `eulerian#prime-theorem`, `eulerian#scope`, and `eulerian-all-indices` | The article highlighted indices $p$ and $p+1$. | Included $2p-1$, for every odd prime $p$, with a complete shifted-Eisenstein proof of all three cases. The all-index conjecture remains Open. |
| `SharmaStraus1974`, `Heidrich1984Eulerian`, and `TaNgo2026MultipleEulerian` | The historical statements and accessible institutional attribution were already distinguished. | Added the exact Theorem 6 locator, clarified indirect attribution, and recorded a normalization mismatch in the institutional manuscript without transferring that observation to the unread final journal version. |
| New `JindalKhanduja2027ExtendedBessel` bibliography record | The newly located article was absent. | Added verified first-page metadata as a bibliography lead. No theorem or Galois conclusion was inferred from the abstract. |

### Touchard source

John M. Campbell, *The finitude of the fibers of the complementary Bell numbers*, [arXiv:2608.00575v1](https://arxiv.org/abs/2608.00575v1), submitted 1 August 2026. **Theorem 1, printed pp. 10–11**, gives finite fibers; **§1, p. 3**, distinguishes this from the exact zero-set problem. Canonical search metadata and the version marker agree. Direct arXiv access failed; the [complete primary manuscript](https://borowiecki.dev/pdf/2608.00575) was read from a mirror. The article and bibliography retain the preprint label.

### Eulerian proof and source scope

For the constant-term-one Eulerian polynomial $A_n$, Fermat’s congruence gives
\[
 A_{n+p-1}(x)\equiv(1-x)^{p-1}A_n(x)\pmod p.
\]
Using $A_1=1$, $A_2=x+1$, and deleting the forced factor at even index, the translated residuals at $n=p,p+1,2p-1$ reduce to their leading monomials. Their constants are $p!,(p+1)!/2,(2p-1)!$, each of valuation one. The article supplies this proof directly and makes no novelty-priority claim. The resulting tame full-degree cycle does not by itself determine the full signed-permutation group.

Sharma–Straus, *Canadian Mathematical Bulletin* **17** (1974), 265–273, [DOI 10.4153/CMB-1974-052-x](https://doi.org/10.4153/CMB-1974-052-x), **Theorem 6 at $r=1$, printed p. 268**, supports the prime-index case. The [primary PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C8F1019355B9DAEDF0FC0F60677DEAC7/S0008439500070818a.pdf/div-class-title-on-the-irreducibility-of-a-class-of-euler-frobenius-polynomials-div.pdf) was inspected.

Heidrich’s 1984 full text remains unread. Its large-factor bound is attributed through Ta–Ngo’s [institutional manuscript](https://math.ac.vn/uploads/files/IMH20230604.pdf), **introduction, p. 2**; the atlas supplies an independent Newton-polygon proof. In that manuscript, **(1.5)** prints the exponent $\operatorname{des}(\sigma)+1$, although **(1.1)–(1.2)** use the constant-term-one normalization. Already at $n=1$, these displays differ by a factor $x$. This observation is confined to that manuscript. Other online Eulerian-family claims have not been imported.

### Extended-Bessel access limit

Ankita Jindal and Sudesh Kaur Khanduja, *On the irreducibility of extended Bessel polynomials*, [DOI 10.1142/S0219498827501970](https://doi.org/10.1142/S0219498827501970). The [publisher-supplied preview](https://www.researchgate.net/publication/403269418_On_the_irreducibility_of_extended_Bessel_polynomials), **p. 2750197-1**, gives online publication on **16 April 2026**, a **2027** article header, and **29 pages**. Direct publisher requests failed. The polynomial class and main theorem were not available, so this remains a bibliography lead without a mathematical status change.

## Validation

- Content graph: **68 articles, 414 references, 20 diagrams**; all IDs, citations, source URLs, and question-status labels valid.
- `node --test scripts/content-validation.test.mjs`: passed.
- `npm run build`: passed; **121 questions**, with existing article and section IDs preserved.
- `npm run check`: passed; **93 pages, 20 SVG files, 8,439 local links/assets, 4,176 external URL references**, citation keys, and rendered mathematics checked. This validates URL syntax and local links, not remote-link availability.
- Exact Eulerian checks for $p=3,5,7,11,13$: all three shifted-Eisenstein patterns passed using the existing arithmetic audit program.
- Regenerated the author-only BibTeX export; Pandoc’s BibTeX parser read all **414 records**, with matching IDs and the new authors and titles.

The bibliography grew from 412 to 414 records. These are targeted source and exposition updates, not an exhaustive literature survey or a certification of every cited proof.
