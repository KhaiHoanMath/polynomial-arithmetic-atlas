# Catalogue attribution review — 6 December 2026

This overlay covers all **479 scoped catalogue records**. It distinguishes a theorem's mathematical status, its publication status, authorship of a new proof or certificate, and historical priority. These are separate questions. The count is not a claim that mathematics contains exactly 479 named polynomial families: several records concern the same named family over different fields, at different parameter specializations, or after different forced factors are removed.

## Files

- `attribution.json`: metadata keyed by the exact 479 family IDs; every record has proof anchors and source locators.
- `catalogue-corrections.json`: proposed field-level replacements; no source catalogue has been edited.
- `coverage.json`: counts and explicit limits of the audit.
- `build_attribution.py`: reproducible construction of the overlay.

## Necessary priority corrections

### Brioschi's integer theorem is earlier literature

Michele Elia's *Solvable Brioschi Quintics over Q*, **JP Journal of Algebra, Number Theory and Applications 6(1) (April 2006), 117–127**, has a [primary publisher abstract](https://www.pphmj.com/abstract/412.htm) stating that every integer-coefficient Brioschi quintic is unsolvable by radicals. The [publisher's issue table](https://www.pphmj.com/journals/articles/61.htm) verifies the page range.

For the nonsingular nonzero integer parameters in the atlas, this already implies the stated $S_5$ theorem. A reducible quintic over $\mathbb Q$ has factors of degree at most four, hence a solvable splitting group. Thus Elia's quintic is irreducible. A transitive nonsolvable subgroup of $S_5$ is $A_5$ or $S_5$; the discriminant square class $5$ excludes $A_5$. This last implication is a deduction, not a claim that the publisher abstract explicitly writes $S_5$.

Blair K. Spearman's [*Solvable Brioschi Resolvents*](https://doi.org/10.1007/s00200-002-0108-y), **Applicable Algebra in Engineering, Communication and Computing 13 (2003), 447–452**, gives the earlier solvable-resolvent parametrization. Both papers must be compared in full before the rational seven-group stratification and height estimates are advertised as historically new. Their full texts were not obtained in this review. The atlas can confidently credit its **independent proof**, and it should credit Elia for the earlier integer result.

### Multinacci's all-degree conclusion is already implied by Garmi

Garmi's [arXiv:2610.22764v3](https://arxiv.org/pdf/2610.22764v3), **23 October 2026**, Corollary 1.3, printed p. 2, applies to the multinacci polynomial after setting $n=d+1$, $k=d$, for every $d\ge8$. Martin's [2004 paper](https://doi.org/10.1016/j.jpaa.2003.10.028) covers the remaining degrees. The companion's direct inertia proof is worth retaining, explicitly as an **independent proof**. Its two-block extension has its own exact scope and exceptional small sextics.

Garmi's Theorem 1.1 also supplies the group for the Stern subsequence $S_{2^k-3}$ in degrees at least eight: its reciprocal residual is obtained from $X^{d+1}+X^d-2$ after removing $X-1$. The small cases are checked explicitly. Its companion inertia argument is accordingly an **independent proof**, not a new first determination.

### Apéry: independent proof and new certificates, with prior project reports

The two infinite Apéry irreducibility families are also reported on Arthur Collé's [A005258 research page](https://mathematics.distributed.systems/problems/open-analytic-algebraic-nt.html) and [A005259 research page](https://mathematics.distributed.systems/problems/open-polynomial-galois-supercongruences.html). The atlas gives independent elementary proofs and exact $S_n$ certificates for $1\le n\le60$. This is a concrete contribution; it does not support a claim to have first discovered or first proved the infinite families. The general irreducibility questions remain open.

### Legendre and related Jacobi transformations

Deng's [Legendre irreducibility preprint](https://arxiv.org/abs/2609.22336v2) first appeared in September 2026; v2 is dated 27 September. Nguyen-Dang's [*Arithmetic of Jacobi polynomials*](https://arxiv.org/abs/2611.35364) is v1 of 26 November 2026. The atlas should continue to label the all-degree assertions as **manuscript claims**, with the original author and theorem locator. In particular, an all-degree irreducibility first-priority claim by Nguyen-Dang would conflict with the chronology of Deng's separate argument.

The Narayana and Gauss–Lobatto entries transfer these assertions through explicitly invertible transformations. A transferred preprint assertion has the same source status. Independently verified finite ranges should be identified separately, as the current catalogue does.

## Smaller scope and bibliographic corrections

1. The `hamming-weight` record needs the hypotheses $q=p^a$ a prime power and $m\ge2$ in the object statement. The proof already states them. At $m=1$ the Hamming code degenerates and the displayed residual interpretation does not apply as written.
2. The 2025 bibliographic year for Chidambaram–Mináč–Nguyen–Tân is correct. The [primary journal PDF](https://jexpmath.org/index.php/jem/article/download/Vol-1Issue-1Paper-4/Vol-1Issue-1Paper-4/54417) identifies **Journal of Experimental Mathematics 1(1) (2025), 51–93**, DOI [10.56994/JXM.001.001.004](https://doi.org/10.56994/JXM.001.001.004). A registry record created in 2026 is not a reason to change that publication year.
3. An `Open` status should be reserved for an identified unresolved question. `Not determined` means the review did not locate a determination; it is not evidence of a recognized conjecture.
4. `Proved` in the irreducibility column includes an exact factorization or reducibility criterion. It must not be displayed as a synonym for “irreducible.”
5. Independent-parameter theorems over rational function fields do not assert the same group at every rational specialization. This is particularly important for the generic Askey, minus-one, multiple-orthogonal, and spectral rows.
6. No author is inferred for the ten supplied attachments: the attachment list supplies titles and numbers, but not sufficient author metadata. New companion arguments and certificates can nevertheless be credited to **Khai-Hoan Nguyen-Dang** as requested.

## What the author credit means

“New result in these notes — Khai-Hoan Nguyen-Dang; no earlier proof located in the cited review” is appropriate only for the exact scoped assertion, accompanied by its proof and a bounded priority statement. It does not mean the named polynomial is new, the classical tools are new, the result is journal-published, or a historical-priority search is exhaustive.

The generic Askey-scheme conclusions and many finite-field and geometric group calculations are credited as **corollaries/applications**. This records the author's actual deduction without counting every change of polynomial normalization as a separate breakthrough. Finite modular witnesses are labeled **finite certificates** and retain their exact numerical ranges. Existing November/October Nguyen-Dang manuscripts are credited to their author while remaining **pre-existing manuscript claims**, not new results first proved by the December atlas revision.

## Review limits

Every record has been covered by the metadata crosswalk, and the attribution-sensitive families have targeted literature checks. This is not a fresh independent reproof of all 479 records. Riley/Yamamura, Heun, Adler–Moser and multiple-Hermite highlights are receiving separate proof audits; their final metadata must be reconciled with those findings before publication. The mathematical status counts are preserved by this overlay.

## Additional independent proof audits

The uniform necklace and Mirimanoff arguments received a separate critical audit, with exact replay of the finite ranges that close their theorem bounds. See `uniform-necklace-mirimanoff-audit.md` and `chapter-patches.json` for the mathematical checks, precise limits, and the correction of the class-number-formula attribution to Yichao Tian. These results retain their separate irreducibility and Galois scopes.

The Kishi–Yamada all-integral irreducibility classifications were reduced to finite unconditional Thue computations and then independently replayed with PARI/GP 2.19.1. The first family has precisely the integral exceptional parameter $b=-2$; the second has precisely $b=0,2$. Every remaining integral specialization has group $D_5$. The prior Kishi–Yamada and Komatsu papers classify the group assuming irreducibility. The companion supplies the all-integral classification and the first family's rational reducible locus; no earlier proof of these exact additions was located in the cited review. See `kishi-yamada-proof-audit.md` and `kishi-yamada-replay.log`.
