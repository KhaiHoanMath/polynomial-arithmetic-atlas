# Final review of the public contribution summaries

**6 December 2026.** The canonical files were read without modification. No material mathematical or attribution issue was found in the Yamamura or Riley contribution highlights. They correctly distinguish the complete density argument from the open all-degree conjecture, and the proposed all-degree Riley theorem from the published irreducibility input and finite certificates.

Two material precision corrections remain in the Fekete presentation. Exact structured replacements are in `contribution-summary-material-fixes.json`.

1. In `catalogue/contributions.json`, entry `fekete-prime`, the opening sentence says that the companion's certificates establish the finite range in both the irreducibility and Galois columns. The irreducibility column also includes the authors' separate reported range $p<10^4$, whereas the supplied extended group certificates cover all primes through 5178 and eighteen additional indices through 5651. The replacement explicitly separates these two sources and ranges. It also credits the published Proposition 4.4 and records the precise fresh audit scope.

2. In `content/articles/families.json`, article `fekete`, section `named-family-certificates`, the phrase “the full group $C_2\wr S_m$ on the $m$ inverse pairs” should read “the full group $C_2\wr S_m$ on the $2m$ roots arranged in $m$ inverse pairs.” The induced permutation group on the pairs alone is $S_m$; the full group includes the coordinate flips. The structured replacement changes only this phrase.

## Certificate counts

The counts are consistent once the twelve small indices are included explicitly:

$$535+157=692\quad\text{trace-table records},$$
$$157=139+18\quad\text{supplementary records},$$
$$535+139+12=686\quad\text{prime indices in }[7,5178],$$
$$692+12=704=686+18\quad\text{distinct certified prime indices in total}.$$

The twelve small indices are $7,11,13,17,19,23,29,31,37,41,43,47$. The four-prime table extends beyond these small cases and overlaps the main trace table, so its full row count must not simply be added to 692.

The exact chapter 28 patch is `chapter28-fekete.patch`. It passes `git apply --check` from the canonical repository directory. The complete proposed replacement and base/revised SHA-256 hashes are supplied beside it. The patch's new audit links require publishing `fekete-audit.md` and the `checks/fekete` output files in the indicated publication-review directory.
