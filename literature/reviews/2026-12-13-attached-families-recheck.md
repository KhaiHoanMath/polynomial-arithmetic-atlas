# Recheck of the attached polynomial families

13 December 2026. Reviewed baseline: `06e90f10eba1bcbb95a2dd0412c652c9572027e2`.

The attachment describes 23 scoped records already present in this baseline,
with the modular Frobenius group determinant extending an existing record.
This pass checks their arguments, hypotheses, attribution and presentation.
Later Galois completions in the repository are preserved. The attachment's
old global counts are historical; the generated catalogue supplies current counts.

## Corrections and clarifications

| Location | Change and reason |
| --- | --- |
| Associative norm proof | Replace the incomplete diagonal-only substitution by the full automorphism $Y\mapsto TI-Y$, including negation of all off-diagonal entries. |
| Associative pullback constants | Specify the regular extension $E_RC/CD_R$ and compatibility on $C\cap D_R$. The new quadratic-center/cubic-map example has arithmetic group order 18; independent constant actions would incorrectly give 36. |
| Albert and octonion proofs | Display the independent diagonal specializations used in the shared proof. Keep all generic coordinates and the split-constant-field step explicit. |
| Rational-pullback summaries | Describe exact transfers whose inner arithmetic/geometric groups and constants are inputs. No separate selected-result card is created for an arbitrary-map transfer. |
| Order-ideal titles | Replace “all rational pullbacks” by “separable rational pullbacks” in the guide, chapter registry and summary; the full theorem already required it. |
| Stanley attribution | Explain that Corollary 1.3 uses filters of $Q$, so $Q=P^{\mathrm{op}}$ gives order ideals of $P$. |
| Immanants | Add modular reductions showing spectral degree loss or a vanishing class function. Preserve characteristic zero in the ordinary and monomial character corollaries. |
| Sparse cycle weights | Specify supported cycle generators and their common diagonal-root labels. A zero-diagonal directed triangle explains why independent diagonal entries are required. |
| Catalogue CSS | Close the missing 620px media-query brace, restoring desktop member styling and independent responsive/print rules. |
| Filtered counts | Update each count's noun together with its number on initial rendering, filtering and reset. Extend the existing interaction tests for these regressions. |

The [algebra review](2026-12-13-algebra-norms-independent-review.md) and
[immanant review](2026-12-13-immanant-independent-review.md) give the detailed
independent readings and source comparisons. These repairs do not create new
family counts or historical-priority claims. No partial group result is promoted.

## Other proof checks

**Order ideals and matroids.** The multiaffine factor arguments, extremal-vertex
and connected-minor lemmas, and degree-preserving separable specializations give
the stated symmetric groups. Matroid components, rather than graph connected
components, index the factors. Loops, coloops, bridges and articulation remain
explicit. Reliability uses independent failure odds, not equal probabilities.
The rational-transfer arguments isolate finite, zero and infinite branch values;
the matroid basis divisor has a circuit specialization with separable residual.
This supplies the required isolated inertia in wild characteristic as well.

**Witt eliminants.** The last coordinate generates the cyclic splitting field:
a nontrivial stabilizer would contain the order-$p$ subgroup, which translates
that coordinate nontrivially. A coordinate norm can have repeated factors even
when its defining algebra is étale. The first-coordinate Artin–Schreier condition
and finite-field Witt trace retain their exact factorization and group roles.

**Rédei and Q-transform towers.** The signed Frobenius multiplier, shared
quadratic/cyclotomic constants, branch seeds and inseparable multiplicities
remain explicit. The numerator tower for $(X^3+X+1)/(X^2+X)$ over $\mathbb F_2$
has degrees $3^j$. For the Q-transform, the two-trace criterion in characteristic
two and the finite critical-orbit criterion in odd characteristic check out.
In characteristic five every second transform of a positive-degree finite-field
seed is reducible. Cohen's half-scaled R-transform is a different normalization.

**Weyl folding and affine Coxeter polynomials.** The integral distinct-orbit
invariant argument has leading coefficients one. The stabilizer core determines
the faithful action, including the index-two and inversion/cyclotomic kernels.
For $m=p^e h$, the coefficient twist and multiplicity $p^{e(r-1)}$ are necessary.
The base factor, maximal separable field and purely inseparable part remain
separate. At $h=1$ the field is a single root extension, not the whole torus.
Affine Coxeter factors retain all multiplicities and exact cyclotomic fields.

**Finite classical groups.** The Moore-level proof and determinant cocycle give
Dickson's vector and projective constants. At zero determinant, the residual
root extensions are inseparable; the rank-one projective residual at $n=2$
has trivial automorphism group and constants $k$. The triangular proofs retain
the linear $q=2$ boundary. Unitary projectivization removes the quadratic
unitary constant extension, while ternary orthogonal projectivization retains
$k\mathbb F_q$. The orthogonal statement requires odd $q$, and the zero level
uses the separate invariant to exclude extra similitudes. “Inseparability degree
$q$” describes the residual polynomial/root extension, not necessarily the
entire splitting extension.

**Modular group determinants.** Radical composition multiplicities are
$m_i=\dim Q_i$. Independent trace functionals recover the absolute-simple
trace-value field; a larger representation field is unnecessary. The modular
$p$-group and $S_3$ examples and the nonsplit quaternion example retain their
separate multiplicity and constant-field conclusions.

## Primary-source comparisons

The detailed source roles remain in each proof note and the two linked
independent reviews. Additional direct readings in this pass include:

- Stanley, [Two Poset Polytopes](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf), Definition 1.1 and Corollary 1.3: filters and dual-poset convention.
- Bohn–Cameron–Müller, [Galois groups of multivariate Tutte polynomials](https://arxiv.org/pdf/1006.3869v4), Theorem 1, Proposition 4 and Lemma 6: independent activities, connected minors and specialization. Their rank variable differs from the independent-set variable in this edition.
- Pop, [The Oort Conjecture on lifting covers of curves](https://annals.math.princeton.edu/wp-content/uploads/annals-v180-n1-p06-p.pdf), Section 2.B and Fact 2.1: the Witt degree criterion.
- Bassa–Menares, [The R-transform as power map and its generalisations to higher degree](https://arxiv.org/html/1909.02608v2), Sections 1, 2 and 5: power conjugacy, Cohen's normalization and predecessor attribution.
- Ding–Zieve, [Low-degree permutation rational functions over finite fields](https://arxiv.org/html/2010.15657v2), Definition 3.1 and Lemma 3.2: the nonsplit Rédei construction.
- Bowman, [Iterated monodromy groups of Chebyshev-like maps](https://ems.press/content/serial-article-files/30029): distinct-orbit construction and complex affine-Weyl monodromy; arithmetic constants are proved separately in the Atlas.
- Kemper–Mattig, [Generic Polynomials with Few Parameters](https://www.math.cit.tum.de/fileadmin/w00ccg/algebra/people/kemper/kem.generic_few.pdf), Section 2.2, Theorem 12 and Propositions 14–16: finite classical-group polynomial constructions. Their generic-specialization definition requires the receiving field to be infinite; the Atlas's fixed-level field proofs are separate arguments.
- Conrad, [The Origin of Representation Theory](https://kconrad.math.uconn.edu/articles/groupdet.pdf), Sections 5–6: ordinary and modular determinants, with Frobenius–Dickson attribution.

These references support their stated construction or proof-input roles;
they are not presented as proving every subsequent Atlas deduction.

## Organization

The subject → collection → family → exact scope hierarchy is retained.
Monomial immanants remain within immanants; fermionants within alpha-permanents;
Rédei seed pullbacks and Cohen towers within their common family. Algebra
families keep separate notes with a shared rational-transfer proof. Small
examples remain in those notes and do not enlarge the first-glance selection.

## Verification

The coordinated build and verification passed:

| Check | Result |
| --- | --- |
| Full site build | 1,612 HTML pages; 798 scoped records; 959 proof chapters |
| Organization audit | 286 families; 70 collections; 67 shared methods; 164 selected results |
| Source partitions | 102 composite sources preserved in 453 family-note intervals |
| Formula, citation and local-link validation | 80,771 local links/assets; all citation keys and rendered mathematics passed |
| JavaScript test suite | 105 passed; zero failed, skipped or canceled |
| Classical/algebra exact replay | All 10 existing suites passed, including 23 norm identities |
| Independent immanant replay | 37 interpolation sections, 6 companion sections, 868 conjugacy/support checks, and both modular character tables reproduced |
| Patch whitespace | `git diff --check` passed |

Commands: `npm run build`; `npm run check`;
`node --max-old-space-size=5120 --test --test-concurrency=1 scripts/*.test.mjs`;
`python -B scripts/classical_omissions/run_checks.py`.
The independent immanant program is included in its linked review.

The interaction suite covers the desktop CSS rule scope, singular counts,
search/reset, nested disclosures, direct scope links and legacy destinations.
The publication workflow retains every existing mathematical and post-deployment
gate. Finite checks verify their stated identities and examples; unbounded
claims rely on the written proofs and cited inputs.
