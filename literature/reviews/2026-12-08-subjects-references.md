# Subject guides and references: review of 8 December 2026

## Scope

This review covers the twelve subject landing pages, the bibliography's annotations and navigation, and selected linked article statements. All 432 reference annotations were screened for scope, attribution, publication status and consistency. Fresh primary-source checks concentrated on the selected reading lists, disputed locators and statements requiring correction. This was not an independent verification of every proof in the 432 publications.

The edition adds twelve subject guides, with 37 reading steps, 24 hypothesis cautions and 54 selected-reference recommendations. Each guide explains how its sources are used and links to related subjects. Articles, named-polynomial records and proof chapters retain their existing identifiers. No new priority or novelty claim is introduced.

## Mathematical corrections and clarifications

### Discriminants in positive characteristic

The root-product definition remains valid over every field. If a polynomial of degree $n\geq1$ has leading coefficient $a_n$, and its nonzero derivative has actual degree $m$, then

$$
\Delta(f)=(-1)^{n(n-1)/2}a_n^{n-m-2}\operatorname{Res}(f,f').
$$

The familiar factor $a_n^{-1}$ applies when $m=n-1$, including characteristic zero. For example, over $\mathbf F_2(t)$, the polynomial $tx^2+x+1$ has derivative 1 and discriminant 1; its ordinary resultant with its derivative is also 1. Applying the characteristic-zero leading-coefficient factor would give the wrong value $1/t$.

The article now derives the formula from the ordinary, actual-degree resultant product formula, treats $f'=0$ separately, and restricts square-class language to separable polynomials. The reference is Milne's **2022 book**, Propositions 4.35(b) and 4.36, printed pp. 72–73; the frozen course notes have different pagination. The related Frobenius link now excludes primes dividing either the leading coefficient or the discriminant, so reduction preserves degree as well as squarefreeness.

Source: [Milne, *Fields and Galois Theory*](https://www.jmilne.org/math/Books/FT0.pdf), with the [author's errata](https://www.jmilne.org/math/Books/fterrata.html).

### Finite-field generators

Testing $x\bmod f$ as a multiplicative generator requires $f(0)\ne0$, in addition to irreducibility. The article now says so and excludes $f=x$. This also handles the degree-one case over $\mathbf F_2$, where the list of prime divisors of $q^n-1=1$ is empty. The group-theoretic criterion already assumed a nonzero element; the missing hypothesis was in its polynomial formulation.

### Coefficient fields for the symmetric-family summary

The Hall–Littlewood, Jack and Macdonald summary now names the coefficient fields $\mathbf Q(t)$, $\mathbf Q(\alpha)$ and $\mathbf Q(q,t)$, respectively. The linked proof chapter already uses characteristic zero. The explicit clause prevents the article's general-field heading from suggesting a positive-characteristic extension: in characteristic two, for example, the Jack polynomial $P_{(2)}^{(\alpha)}$ becomes $(x_1+\cdots+x_r)^2$.

### Exact group criteria and orbit primes

The period-four critical-parameter example now applies precisely the cited criterion: a transitive degree-six group with a 5-cycle and a transposition is $S_6$. The arithmetic certificate is unchanged. The locator is Conrad, *Galois groups as permutation groups: $S_n$ and $A_n$*, Theorem 3.1, p. 7. The quintic example cites that note's Theorem 2.1, p. 2, with proof on pp. 4–5. The note is no longer described as proving an unstated general primitivity criterion.

The orbit-prime discussion fixes an integral initial value and a level $n$ before excluding finitely many primes. It identifies the root $u_{m-n}\bmod p$ when $p\mid u_m\ne0$ and $m\ge n$. The density conclusion explicitly concerns prime divisors of nonzero terms.

Sources: [Conrad's cycle criteria](https://kconrad.math.uconn.edu/blurbs/galoistheory/galoisSnAn.pdf), Theorems 2.1 and 3.1; [Conrad's Frobenius note](https://kconrad.math.uconn.edu/blurbs/gradnumthy/galois-Q-factor-mod-p.pdf), Theorem 1; [Jones's orbit-prime paper](https://arxiv.org/abs/math/0612415), Theorems 1.1–1.2.

### Integrality and specialization hypotheses

The tame-inertia discussion now starts with a monic irreducible polynomial in $\mathbf Z[x]$, so its root $\alpha$ is integral and $[\mathcal O_K:\mathbf Z[\alpha]]$ is a finite index of orders. The earlier phrase “irreducible polynomial” alone did not imply this: for $2x-1$, the root is $1/2$ and $\mathbf Z[1/2]$ is not an order in $\mathbf Q$.

The definition of a generic polynomial no longer describes an arbitrary regular cover over $K$ as automatically providing full-group realizations over $K$. Regularity gives a specialization family; it does not by itself guarantee full-group specializations over every ground field or make the family parametric. Over an algebraically closed field, for example, a nontrivial regular cover has no nontrivial finite Galois specialization over that field. The article's Hilbertian specialization theorems retain their separate hypotheses.

A further scope review covered the open-family articles, irreducibility criteria, sparse factorization, specialization and monodromy, quartic resolvents, finite-field factorization statistics, and the algorithm and ramification articles. Primary checks included Conrad's quartic Theorem 4.1, Fieker–Klüners §§3 and 7.4–7.5, and Bank–Bary-Soroker–Rosenzweig Theorem 2.3 (arXiv v3, p. 5). These checks confirmed the corresponding statements; unavailable source endpoints were not recorded as freshly verified.

### Quadratic compositions and manuscript versions

The composition overview now restricts its quadratic discriminant square test to characteristic different from two. Capelli's lemma itself still holds over arbitrary fields. The restriction matters: over $\mathbf F_2$, the polynomial $x^2+x+1$ is irreducible, although its discriminant is the square 1.

The Doyle–Hindes semigroup statement and function-field example were checked against [arXiv:2408.14657v2](https://arxiv.org/pdf/2408.14657v2), Corollary 1.13, Theorem 6.1 and Remark 6.2, printed pp. 5 and 38. The article and bibliography now identify this manuscript version for those theorem numbers. The published-paper metadata remains separate.

## Bibliographic corrections

Twenty-eight existing records were revised, including access-date and typographical corrections. The material changes are:

| Record | Correction and source locator |
| --- | --- |
| Guardia–Montes–Nart | Distinguishes Ore's first-order theory and proposed higher-order program from Montes's later construction. [Author manuscript](https://arxiv.org/pdf/0807.2620), introduction, pp. 1–2. |
| Zarhin | States the degree, permutation-group and odd-prime hypotheses for the geometric endomorphism-ring theorem; records the corrected degree-five case. [MPIM manuscript](https://archive.mpim-bonn.mpg.de/id/eprint/5064/1/mpim-preprint_2024-12.pdf), Theorem 1.3 and Remark 1.4, pp. 3–4. Theorem 1.2 has different hypotheses. |
| Cullinan–Gajek-Leonard | Separates the nonsquare-discriminant conclusions from the earlier irreducibility and alternating-containment results. [Published paper](https://math.colgate.edu/~integers/z39/z39.pdf), Theorems 1 and 3, pp. 3–4; Proposition 2, p. 9. |
| Eberhard–Ford–Green | Attributes the earlier four-permutation transitivity result and states the bounded-positive-probability conclusion separately from the three-permutation obstruction. [Author manuscript](https://arxiv.org/pdf/1508.01870), Theorems 1.1–1.2, p. 2. |
| Pakovich | Maps published Theorems 6.1, 7.7 and 8.1 to arXiv version 1, Theorems 5.1, 6.7 and 7.1. The new guide uses the [published text](https://pakovich.github.io/mr.pdf), pp. 714 and 719–723; existing explicitly versioned article citations remain valid. |
| Charles–Poonen | Links the corrected author manuscript dated 3 May 2017 and records the erratum separately. The geometric-irreducibility statement is not promoted to a reducedness assertion. [Author manuscript](https://math.mit.edu/~poonen/papers/bertini_irred.pdf), Theorem 1.1. |
| Zieve–Müller | Distinguishes the 2008 arXiv record from the author manuscript dated 23 July 2009, retaining preprint status. |
| Nguyen-Dang, uniform Laguerre preprint | Separates the positive-integer parameter normalization, finite-fibre statements, geometric Laurent criterion, and additional arithmetic height and denominator estimates. The record does not claim an enumerated exceptional set. |
| Conrad's notes | Corrects the root-action locator to §2 and Theorem 2.9(b); separates Theorem 1 from Theorem 3 in the all-primes quartic example; names the actual cycle criteria; treats §5 of the finite-fields note as a mixture of lemmas and theorems. The finite-test notes are described by the tests they actually discuss. |

Milne, Lang, Cox and the other selected background sources are cited by edition and chapter or proposition. Revised-in-place online notes are distinguished from fixed editions. Software and database records identify official documentation; a documentation check is not reported as a certified computation.

### Klüners–Malle database and $M_{23}$

The database homepage retains an $M_{23}$ exclusion, while its degree-23 table lists entries for 23T5. The revised annotation states this inconsistency rather than silently choosing one page. It points separately to the already-catalogued [2026 preprint by Huang, Jackson, Lee, Poonen, Pries and Zhang](https://arxiv.org/html/2608.08538v2), version 2, Theorems 1.1 and 1.3 and Example 1.2. The atlas's earlier discussion of that preprint remains in place.

This review did not independently certify the database's individual records or establish their provenance. It does not infer certification from a table entry, nor claim a new $M_{23}$ result.

## Navigation and presentation

- A reference remains one bibliography record but can appear in every subject that cites or recommends it. Its original category is retained. Previously, the subject filter recognized only that original category.
- Bibliography details link back to the relevant articles and subject guides and distinguish publication status from source-check information.
- Subject pages provide a reading path, explicit scope cautions and selected sources with locators, replacing an arbitrary prefix of the reference list.
- Citation links have reliable spacing. Selected-reference styling no longer turns KaTeX's internal spans into block elements.
- CSS and JavaScript URLs include content hashes, so a newly published page requests the matching asset revision.
- Website downloads and author exports remain disabled. Source links to external publishers and author manuscripts are retained.

## Verification

Final local checks passed:

- `npm run build`: 71 articles, 12 subject hubs, 432 references, 121 questions, 20 diagrams, 479 named-family records and 85 proof chapters.
- `npm run check`: 186 pages, 16,123 local links and assets, all citation keys and rendered mathematics. The 8,661 external URL occurrences were inventoried; this check does not fetch every external endpoint.
- The seven JavaScript test files specified for the current content, comments, subjects, filters, diagrams and named catalogue: **55 tests passed**.
- `git diff --check`: passed.

The accompanying GitHub Pages workflow records deployment and remote verification. It retains all 59 exact-example script invocations and the live check for published pages and removed files. Its outcome is not presumed by these local results.

The checks validate rendering, links, citation identifiers, content constraints and specified arithmetic certificates. They do not turn every research claim in a cited source into an independently verified theorem.
