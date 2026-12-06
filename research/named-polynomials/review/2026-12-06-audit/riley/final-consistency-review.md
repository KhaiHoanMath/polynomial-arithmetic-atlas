# Final consistency review

Date: 2026-12-06. Scope: `research/root/multiple_hermite.md`; all 15 rows in `research/coverage/all_coverage_additions.json` against the seven proof notes in its manifest; `research/riley/new-family-additions.json` and `existing-row-updates.json`; the ordinary Hermite foundation; and the Fekete finite-range alignment. No canonical files were edited by this reviewer.

**Verdict.** The substantive scope and group assertions are consistent with their proofs. Four small wording/metadata corrections should accompany integration; the parent has acknowledged all four. No change to the 15 coverage rows' mathematical status counts is required.

## Corrections requested

1. **Variable-trace Riley recurrence.** The JSON object currently applies the recurrence only for \(q\ne0\). The recurrence at \(q=0\) is needed to determine \(H_{-1}\) from \(H_0,H_1\). State the recurrence for every integer \(q\), then restrict the catalogue members to \(q\ne0\). The proof note already says that the recurrence is used in both directions.
2. **Variable-trace Riley field/status presentation.** The row's field lists both \(\mathbb Q(t)\) and \(\overline{\mathbb Q}(t)\), while its independently published-input `Proved` irreducibility argument establishes only the first. Geometric irreducibility follows from the unpublished companion group argument that is deliberately retained as `Claimed`. Restrict the principal field display to \(\mathbb Q(t)\), and keep the geometric conclusion explicitly in the `Claimed` group column. This changes presentation, not the audited mathematics.
3. **Hermite unit endpoints.** In the preliminary paragraph of `multiple_hermite.md`, qualify ordinary Hermite residual irreducibility by \(s\ge2\). For \(s=0,1\) the indicated residual is the unit polynomial. The actual multiple-Hermite theorem already assumes \(r\ge2\), positive indices, and therefore \(N\ge2\); its proof is unaffected.
4. **Pollaczek proof link.** The coverage JSON lacks `proofSection` for `pollaczek-and-associated-generic`. All other 14 supplied sections match actual headings. Set this to the exact section used in the assembled chapter; the standalone heading is “Generic Pollaczek and associated Pollaczek polynomials.”

Optional precision: add \(n\ge1\) explicitly to the Gončarov object; change “For even \(m\)” to “For positive even \(m\)” in the diagonal Euler row; and replace “one simple square-root becomes zero” in the squared-Laguerre explanations by “one simple root in the square variable becomes zero.” None changes a conclusion.

## Coverage rows: scope/status crosscheck

| Rows | Scope checked | Result |
|---|---|---|
| Exceptional Coxeter–Narayana | Exactly six listed types, Fuss parameter 1, over \(\mathbb Q\); \(X+1\) removed in \(E_7,H_3\) | Complete factorizations and all six groups match the note. Fixed rational roots are explicitly distinguished. Six exact certificates replayed successfully. |
| Dihedral Coxeter–Narayana | Integer \(m\ge3\), over \(\mathbb Q\) | Discriminant inequality and \(C_2\) conclusion are valid at the endpoint \(m=3\); reducible \(m=2\) is excluded. |
| Diagonal higher-order Euler | \(n\ge2\), over \(\mathbb Q\) | `Partial/Partial` is correct. Filaseta–Luckner Theorems 1–2 were reopened: the positive-even/odd-prime criterion and lower density \((\log2)/2\) are exact. The odd-degree factor and the split \(n=3\) example prevent any residual irreducibility overstatement. |
| Multiple Laguerre I, Jacobi–Piñeiro, multiple Laguerre II | Independent parameters, both \(\mathbb Q\) and \(\overline{\mathbb Q}\) constants; \(r\ge2,n_j\ge1\) | All three `Proved/Proved` rows match the full generic \(S_N\) deductions. The continued Rodrigues formula, rather than uniqueness at coalesced weights, is the stated object. No degree-zero endpoint is included. |
| Little \(-1\), big \(-1\) Jacobi, Bannai–Ito | Independent parameters, arithmetic and geometric, \(n\ge1\) | All three `Proved/Proved` rows match. Degree one is handled as linear and degree two separately where needed. No finite-grid truncation is imposed. |
| Complementary Bannai–Ito | \(m\ge1\), degree \(2m\) residual, both constant fields | The odd linear factor is removed explicitly; its root is fixed. The \(W_m\) action is on the residual, and the note proves the complete generic factorization. |
| Chihara/generalized Gegenbauer | \(m\ge1\), independent \(\alpha,\beta,\gamma\), plus the explicitly proved \(\gamma=0\) subfamily | Both fields and both scopes are justified. The odd factor \(X-\gamma\) specializes to \(X\). No unit residual is called irreducible. |
| Dual \(-1\) Hahn | Two separate rational continuations, independent cutoff \(N\), \(m\ge1\) | The table does not assign a parity to an indeterminate. Both forced factors agree with their respective source formulas. Fixed integral finite grids are explicitly excluded, so the splitting boundary polynomial causes no contradiction. |
| Apéry \(a_n,A_n\) | \(n\ge1\), over \(\mathbb Q\) | `Open/Partial` correctly separates the universal irreducibility conjectures from the proved infinite subfamilies and exact \(S_n\) range \(1\le n\le60\). Degree one has \(S_1\). All 120 certificates were independently replayed. |
| Pollaczek types 2–3 | Independent \(\lambda,a,b\), with independent \(c\) for type 3; both constant fields; \(n\ge1\) | `Proved/Proved` matches the regular generic Laguerre limit. Fixed-\(\lambda\) type 1 and arbitrary numerical specializations are excluded. Only the proof-link metadata is missing. |

The combined list contains 15 distinct IDs and equals the concatenation of its seven component JSON files. All manifest hashes match the files inspected. Irreducibility statuses are 12 `Proved`, 1 `Partial`, 2 `Open`; group statuses are 12 `Proved`, 3 `Partial`.

## Multiple Hermite: preserve the arithmetic/geometric distinction

The note proves irreducibility over \(\mathbb Q(a_1,\ldots,a_r)\) for every positive multi-index with \(r\ge2\). Its all-zero specialization argument is arithmetic and must not be promoted to geometric irreducibility for arbitrary multi-indices.

The exact groups supported by the note are:

- Arithmetic \(S_N\) whenever \(N\) is odd.
- Arithmetic \(W_m\) for the balanced two-center index \((m,m)\).
- Arithmetic **and geometric** \(S_N\) whenever some index equals one.

The overlap \((1,1)\) is consistent because \(W_1=S_2\). Other even-index patterns, and geometric groups outside the index-one case, remain without a uniform exact determination in this note. Thus the proposed family status `Proved/Partial` is correct. Numerical centers are excluded throughout.

## Ordinary Hermite foundation: no hidden degree gap found

I reopened Laishram's [Theorem 1.1](https://hrj.episciences.org/1317/pdf), which gives \(S_m\) for generalized Laguerre at both parameters \(\pm1/2\) in every degree, and Cullinan–Hajir's [Theorem 1](https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf), which supplies the claimed primes in prescribed classes modulo 4 for \(m\ge106706\). The standard-library `previous/verification/root/check_hermite.py` replay passed every prime-chain, residue, and exceptional square-class check.

The local sign-kernel argument is valid. For \(m<p\le2m+\delta\), the zero cluster in the square variable has size \(k=(p+1-2\delta)/2\); the ordinary-coordinate cluster is Eisenstein of degree \(2k=p\pm1\), hence tame. Inertia supplies a \(2k\)-cycle. Negation commutes with it and is a fixed-point-free involution on the cluster, so it is the \(k\)-th power of that cycle. This gives the required kernel vector of weight \(k\). Proper odd weights generate the full flip space under \(S_m\); the finitely many exceptional weights are handled by the explicitly checked residues and norm/discriminant square classes. The chain and large-prime ranges overlap with no gap.

The physicists' statement is therefore justified for every \(N\ge2\). Keep the probabilists' exception \(\operatorname{He}_2=X^2-1\), and describe \(N=0,1\) as unit residual endpoints. The multiple-Hermite note uses the physicists' normalization, so that exception does not enter its proof.

## Fekete continuous range and individual extras

I independently checked the index sets, without repeating the parent's already successful full arithmetic replays:

- The 535 main rows cover every prime from 53 through 4000.
- The 157 supplementary rows comprise all 139 primes from 4001 through 5178 and 18 additional primes from 5501 through 5651.
- The twelve primes from 7 through 47 are supplied by the existing small-case argument and four-prime table, with \(p=7\) handled separately.
- Therefore the continuous assertion is valid for **every prime \(7\le p\le5178\)**. The next prime, **5179**, is absent. Do not turn the individual maximum 5651 into a continuous bound.

Every recorded main and supplementary row has a prime-cycle witness longer than half the trace degree and at most the degree minus three. Thus the existing long-cycle primitivity/Jordan proof applies throughout the enlarged continuous range; the more general block-exclusion supplement is not needed to bridge a missing long cycle in these frozen records. The row, proof, index, and summary should all cite the supplement when changing 4000 to 5178. The all-prime assertion remains open, and the finite-range row status remains partial.
