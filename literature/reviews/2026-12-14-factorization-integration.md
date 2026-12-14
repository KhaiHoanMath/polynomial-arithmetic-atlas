# Factorization and Littlewood edition: integration review

14 December 2026. Baseline: `a58db545eac722ffc776fc74025d1fe52774d16c`.

This review records the mathematical and editorial decisions for the newly
attached factorization source archive, accompanying outcome report, and
Littlewood manuscript. The source files remain unchanged in
[`../manuscripts/2026-12-14-factorization/`](../manuscripts/2026-12-14-factorization/).
The individual proof reviews are in
[`2026-12-14-factorization-integration/`](2026-12-14-factorization-integration/).

## Decisions at the original scopes

| Family or model | Irreducibility / factorization | Galois group | First-glance selection |
|---|---|---|---|
| Independent fair-sign Littlewood polynomials, all positive degrees | Proved: reducibility probability at most $Cn^{-c}$ | Proved: probability of $S_n$ tends to one | Whole-family probability theorem |
| Kac polynomials with an arbitrary fixed nonconstant finite-support integer law | Partial: the general asymptotic irreducibility problem remains | Partial: the unconditional additive comparison with irreducibility is proved | No |
| Kac polynomials with any fixed uniform interval law of length at least 35, conditioned on a nonzero constant term | Proved: probability tends to one, by BSKK | Proved: probability of $S_n$ tends to one | Substantial complete subfamily |
| Multiplicative Rademacher polynomials, both models | Partial: the new whole-model estimates retain the displayed zero-free hypothesis | Original status retained | No |
| Full iid integer matrix characteristic polynomials | Partial: the new whole-law estimate retains the displayed zero-free hypothesis | Original status retained | No |
| Anderson characteristic polynomials | Partial: the new logarithmic-tail estimate retains the displayed zero-free hypothesis | Original status retained | No |
| Dyson hopping characteristic polynomials | Partial: the new residual estimate retains the displayed zero-free hypothesis | Original status retained | No |
| Lanneau–Thiffeault polynomials | Partial: exact all-pairs trace correspondence is proved | Partial: an exact field reduction is provided, without evaluating every square-class rank | No |

The attached proposed patch was reviewed against the current catalogue and
was not applied as a status-changing patch. Its six conditional analytic
deductions do not by themselves justify replacing all six original partial
scopes with unconditional complete results. The independent Littlewood
manuscript supplies a different proof that does complete its original model.
Among the 56 originally partial factorization records in the supplied audit,
55 retain both original determination statuses; Littlewood alone receives
the independent completion. The interval-law row is a new explicitly scoped
record and does not replace the arbitrary-law Kac record.

## 1. The all-degree Littlewood theorem

For

\[
F_n(X)=X^n+\sum_{j=0}^{n-1}\varepsilon_jX^j,
\qquad \mathbb P(\varepsilon_j=1)=\mathbb P(\varepsilon_j=-1)=\tfrac12,
\]

the reviewed manuscript proves

\[
\mathbb P(F_n\text{ reducible over }\mathbb Q)\le Cn^{-c},
\qquad
\mathbb P(\operatorname{Gal}(F_n/\mathbb Q)=S_n)\longrightarrow1.
\]

Here $c,C>0$ are absolute, the first inequality holds for every positive
degree after enlarging $C$, and the limit runs through all positive
integers. Multiplication by an independent leading sign identifies this
model with the existing catalogue model in which all $n+1$ signs are fair
and independent. The irreducibility error is polynomial; the final group
limit is qualitative. Neither assertion uses a universal Dedekind zero-free
half-plane.

Two independent reviews checked the factor-reversal engine. The complete
proof is not an application of the binary theorem with signs substituted
informally. It uses a modulo-four lift count, the self-orthogonality of a
projected cyclic-code dual, the exact squared-coefficient norm budget, and
an exposure argument for autocorrelations with exceptional coefficients.
The lift argument compares cardinalities; it does not assume that the
pushforward of uniform lift pairs is a uniform random polynomial. The
exposure argument conditions only on earlier bits and tests a rank-three
four-sign hyperplane whose largest atom is $3/4$. The divisor count of

\[
\Sigma_n=1+X+\cdots+X^n\in\mathbb F_2[X]
\]

is subexponential, including its repeated factors. This absorbs the union
over balanced reductions. Bary-Soroker–Koukoulopoulos–Kozma, Theorem 2,
excludes small factors with polynomially small error and completes the
irreducibility deduction.

The group proof was independently checked in full. The local argument
produces an inertia transposition for independent bounded integer
coefficients with a fixed positive nonconcentration bound at each interior
position and an independent nonzero bounded constant term. The interior
laws in that statement may vary with the position and degree. Primitivity
uses the separate fixed-interior-law hypothesis. Its three block ranges,
fixed-cutoff four-prime sieve, bounded-degree subfield enumeration,
exceptional-zero term in effective Chebotarev, and deterministic-weight
root-count second moment are retained in the reader edition.

In particular, the proof uses the **unconditional Proposition 34** of
Breuillard–Varjú, not an unqualified import of that paper's conditional
main theorem. The bounded-subfield argument uses the integral-generator
bound of Pazuki–Widmer and retains the exceptional zero in the
Chebotarev input recorded by Thorner–Zaman.

The separate detailed assessments are
[`littlewood-manuscript-review.md`](2026-12-14-factorization-integration/littlewood-manuscript-review.md)
and
[`littlewood-factor-reversal-review.md`](2026-12-14-factorization-integration/littlewood-factor-reversal-review.md).
These are written proof reviews. They do not assert external peer review,
Lean formalization, or an unrestricted historical-priority claim.

## 2. What the general-law comparison does and does not supply

Let the interior law be any fixed nonconstant finite-support integer law,
and let the constant term be independently sampled from the permitted
bounded nonzero laws. With $J_n$ denoting irreducibility, the theorem is

\[
\mathbb P(J_n\cap\{G_n\ne S_n\})=o(1),
\qquad
\mathbb P(G_n=S_n)=\mathbb P(J_n)+o(1).
\]

The estimates are uniform over the permitted endpoint laws. A conditional
statement given $J_n$ needs a positive lower limit for

\[
\mathbb P(J_n).
\]

The general-law page says this explicitly. The comparison alone does not
establish asymptotic irreducibility for every coefficient law.

For each fixed interval $I=\{a,a+1,\ldots,a+L-1\}$, $L\ge35$,
conditioning the original iid model on a nonzero constant coefficient
leaves the interior coefficients iid uniform on $I$, and makes only the
constant coefficient uniform on $I\setminus\{0\}$ when necessary.
BSKK Theorem 1(a) gives irreducibility with probability tending to one in
this exact model, so the new comparison proves the full symmetric-group
limit. Every fixed translate and width at least 35 is included. The record
does not assert uniformity for intervals that change with the degree.

The prior full symmetric-group result of Blachar–Breuillard–Kozma,
Corollary 1.2, already treats fixed interval lengths $L>e^{12}$ with error

\[
O_\mu(1/\log n).
\]

Its credit is included next to the new interval consequence and in the
manifest. The new qualitative range extends to all fixed $L\ge35$.
BSKK Theorem 6 gives alternating-group containment in this range; it is not
itself a full symmetric-group theorem. The fixed-endpoint binary consequence
is retained with its separate dependence on Kogler's version-2 preprint.
The Eisenstein consequence is also retained in the method chapter. Neither
is inflated into an additional headline in this edition.

## 3. The six conditional probability deductions

Every affected theorem retains the displayed hypothesis

\[
\mathrm{ZF}_{1/32}:
\quad\zeta_K(s)\ne0
\quad\text{for every number field }K,
\quad\Re s>31/32,\quad s\ne1.
\]

The common transfer was checked with uniform degree, discriminant,
coefficient-height and prime-scale dependence. Its first moment counts
distinct irreducible factors. Repeated factors or proper powers require
the additional estimates supplied in the individual models. No group
determination follows merely from this factor-count transfer.

The official Cureton–Thorner preprint and the separately posted repair of
Lemma 8.1 have distinct provenance. The supplied source review records an
upstream declaration and compilation result. This integration did not
rebuild the entire theta/Poisson development or replay its full Lean
dependency graph. The reader edition therefore states the analytic input
locally, with exact source credit.

The conditional Littlewood refinements include the leading odd-degree
term $2\sqrt{2/(\pi(n+1))}$, the quadratic cyclotomic term

\[
\frac{4\sqrt3}{\pi(n+1)}
\]

in even degrees congruent to two modulo six, and the stated smaller
remainders in the other cases. The exact finite obstruction counts are
unconditional; identifying them with the reducibility asymptotics uses the
displayed hypothesis. Fixed-prime leading constants are not promoted to
uniform estimates when that prime grows.

The multiplicative models remove exactly one forced factor $X$ and keep
the residual-unit boundary at $N=1$. The iid matrix statement includes
nonzero-mean laws with constants depending on the fixed law. The Anderson
model has adjacent off-diagonal entries equal to one. The Dyson model has
nonzero hopping coefficients and a nonconstant absolute hopping law; the
simple parity-forced central root is removed in odd dimension. All these
conditions are visible in their dedicated notes.

See the complete
[`probability-review.md`](2026-12-14-factorization-integration/probability-review.md).

## 4. Lanneau–Thiffeault: all pairs, with the old coprime boundary preserved

For every pair of integers $0<a<b$, define

\[
L_{a,b}(X)=X^{2b}-X^{b+a}-X^b-X^{b-a}+1,
\qquad Q_{a,b}(Y)=S_b(Y)-S_a(Y)-1,
\]

where $S_j(X+X^{-1})=X^j+X^{-j}$. Every rational irreducible factor
of $L_{a,b}$ is self-reciprocal of even degree. If

\[
Q_{a,b}=\prod_iq_i^{e_i},\qquad d_i=\deg q_i,
\]

then its exact irreducible factorization lifts to

\[
L_{a,b}(X)=\prod_i\bigl(X^{d_i}q_i(X+X^{-1})\bigr)^{e_i}.
\]

Each displayed factor is irreducible and multiplicities are preserved.
The proof checks the signed Filaseta–Solan criterion and treats the two
exceptional ratios $b=2a,3a$ separately by a unit-circle embedding
argument. No coprimality is needed for this correspondence.

If $E$ is the splitting field of the trace polynomial, the full field is
obtained by adjoining the square roots of $y_i^2-4$. The Kummer kernel is
determined by those square classes over $E$. The note does not silently
replace that kernel by a full elementary two-group or assert that the
extension splits.

The older catalogue definition and cyclotomic list remain coprime. Extending
the list $\Phi_6,\Phi_{10},\Phi_{12}$ to all pairs would be false:

\[
\Phi_{18}\mid L_{3,18},\qquad\Phi_{30}\mid L_{5,30}.
\]

This is why the all-pairs structural theorem belongs in the family guide
with the original **Partial / Partial** status. See
[`lt-all-pairs-review.md`](2026-12-14-factorization-integration/lt-all-pairs-review.md).

## 5. Reader organization and source preservation

Thirteen proof chapters were integrated: six dedicated probability-family
notes, two shared analytic-method notes, the Lanneau–Thiffeault all-pairs
note, and four full Littlewood/general-group chapters. Five dedicated
family guides distinguish Kac, multiplicative Rademacher, full iid matrix,
Anderson and Dyson models. Two shared method guides contain the prime
average/finite-field arguments and the inertia/primitivity arguments.

The random subject has separate collections for coefficient polynomials
and characteristic polynomials of random matrices. Both the main catalogue
and the selected-results display retain the subject → collection → family
hierarchy, closed initially and searchable. Only the two complete scopes
identified above are added to the first-glance registry. The broader
original records and conditional refinements remain accessible in their
family guides.

The source manifest records exact byte lengths and SHA-256 hashes for all
76 supplied text files. The redundant PDF in the ZIP is identified as
omitted; its complete standalone TeX is retained. The canonical original
Littlewood source has SHA-256

`317ad4da54f50e96305bd21ea91da217788329ad0a2fe31cdda866bb0e853cb8`.

The original proposed patch and the original scope audit are retained as
source documents. They are not substituted for the final reviewed state.
The renderer retains complete source Sections 2, 3, 4, 5.1 and 5.2 in
order, their theorem numbering, formulas and proof cross-references.

## 6. Reproducible checks

The exact diagnostic runner checks all source hashes and executes four
programs in temporary copies. It verifies:

- 229,504 modulo-four lift pairs, 84 binary splits, 52 projected cosets,
  156 exact rational moment evaluations, and all 32 fresh-bit hyperplanes;
- all 65,532 sign polynomials in degrees one through fourteen for the
  finite cyclotomic obstruction counts;
- the supplied Frobenius–Euler, discriminant and Sturm diagnostics;
- 496 Lanneau–Thiffeault pairs through $b=32$, including 173 noncoprime
  pairs, and 124,750 sparse-support collision checks through $b=500$.

These finite checks passed. They are diagnostics of the proofs and their
boundary cases; they do not replace the arguments in unbounded degree.
The eight analytic reader notes preserve all 930 original mathematical
expressions, 79 original anchors and 143 original links. The four
Littlewood chapters reproduce from the canonical source with the renderer's
`--check` option. Strict mathematical rendering, catalogue scopes, exact
proof destinations, original-status preservation and family ownership are
also checked by the site build and integration tests.

Reproduction commands:

```bash
python -B scripts/factorization_20261214/run_checks.py
python -B scripts/factorization_20261214/verify_source_fidelity.py
python -B scripts/littlewood_20261214/render_sources.py --check
npm run build
npm run check
node --max-old-space-size=2048 --test --test-concurrency=1 scripts/factorization-edition.test.mjs
```

Both validation and publication workflows include the new exact checks.
The publication workflow retains all existing mathematical gates and runs
the live-page and source-exclusion audit after deployment.

## Primary literature checked

- Bary-Soroker–Koukoulopoulos–Kozma, *Irreducibility of random polynomials:
  general measures*, Theorems 1(a), 2 and 6, Proposition 2.3 and the cited
  sieve lemmas: <https://dms.umontreal.ca/~koukoulo/documents/publications/irreducible.pdf>.
- Breuillard–Varjú, *Irreducibility of random polynomials of large degree*,
  especially Proposition 34 and the separately conditional Theorem 5:
  <https://arxiv.org/pdf/1810.13360>.
- Pazuki–Widmer, *Bertini and Northcott*, Lemma 7.1:
  <https://www.ma.rhul.ac.uk/mwidmer/Publications/Bertini-Northcott.pdf>.
- Thorner–Zaman, *A unified and improved Chebotarev density theorem*,
  equations (1-2) and (1-4): <https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf>.
- Blachar–Breuillard–Kozma, *Galois groups of random polynomials of large
  degree*, Corollary 1.2, version 1: <https://arxiv.org/html/2609.40123v1>.
- Kogler, *The Odlyzko–Poonen conjecture on irreducibility of random
  polynomials*, version 2: <https://arxiv.org/html/2609.26771v2>.
- Filaseta–Solan, *An extension of a theorem of Ljunggren*, Theorem 2:
  <https://journals.msp.org/mscand/article/download/968/967/999>.
- Banerjee–Kundu, *Factorization of composition of reciprocal polynomials
  with monomials*: <https://doi.org/10.1016/j.jnt.2023.09.001>.
- Milne, *Fields and Galois Theory*, Theorem 5.30:
  <https://www.jmilne.org/math/CourseNotes/FT.pdf>.

The dedicated reviews give the additional probability and analytic
references, their exact hypotheses, and the separately attributed repair.
The Atlas and the supplied research acknowledge support from the
Morningside Center of Mathematics, Chinese Academy of Sciences.
