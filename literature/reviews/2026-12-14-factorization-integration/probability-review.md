# Review of the whole-family probability deductions

Reviewed 14 December 2026 against the newly attached
`Factorization_research_sources_2026-12-14(1).zip` and the Atlas baseline
`a58db545eac722ffc776fc74025d1fe52774d16c`.

## Verdict and integration decision

The six probability deductions in this bundle are supported as implications
from the explicitly stated hypothesis

\[
\mathrm{ZF}_{1/32}:
\quad \zeta_K(s)\ne0
\quad\text{for every number field }K,
\quad\Re s>31/32,\ s\ne1.
\]

The review found no missing step in the supplied polynomial deductions after
checking the uniformity, repeated-factor treatment, endpoint laws, prime
scales, dimension boundaries, and cited finite-field results. This is a
mathematical review, not a Lean verification of these deductions.

The universal zero-free assertion itself is an external input. Its official
preprint and the separately posted repair have distinct provenance. Neither
this review nor the source bundle reconstructs the entire analytic proof and
its formal dependency graph. Consequently these probability deductions
alone do not promote the original unrestricted Atlas records to an
unconditional complete classification. The reader notes say exactly what
is proved under the hypothesis.

The separately attached Littlewood manuscript has an independent
unconditional irreducibility and symmetric-group argument, reviewed in
the companion integration work. That later edition completes **only the
Littlewood row**. Its sharp asymptotic expansions in the present note
still assume the zero-free strip. The other five probability rows remain
**Factors: Partial**. Across the 56 originally partial factorization
records, this gives **55 retained Partial records and one independent
completion**.

These eight probability manifests contain no Galois override. An estimate
for irreducibility probability is not an exact Galois-group determination.
It also does not factor every exceptional realization. The separate
Littlewood Galois conclusion rests on its independent proof, rather than
on the first-moment deductions reviewed here.

| Original ensemble | Supported deduction under the displayed hypothesis | Necessary boundary |
|---|---|---|
| Monic Kac coefficients | All-orders finite-cyclotomic-obstruction formula; irreducibility probability \(1-O_\mu(n^{-1/2})\) | Independent nonzero constant term; fixed nondegenerate law, or the separately stated uniform-law conditions |
| Independent fair signs | All degrees; exact parity obstructions and fixed-prime leading constants | Exact event counts are unconditional; their comparison with reducibility uses the hypothesis |
| Multiplicative signs | Both complete and squarefree-supported models; error \(O_\varepsilon(N^{-1/2+\varepsilon})\) | Remove the single forced factor \(X\); the residual is a unit when \(N=1\) |
| Full iid integer matrices | Error \(O_\mu(e^{-c_\mu n})\) for every fixed nondegenerate finite law | No symmetry or mean-zero restriction; constants depend on the fixed law |
| Anderson tridiagonal matrices | Error \(O(e^{-cn})\) for the complete logarithmic-tail class | Diagonal law is fixed, integer-valued and nonconstant; off-diagonal entries are one |
| Dyson hopping matrices | Error \(O(e^{-cn})\) for the even residual and the complete logarithmic-tail class | Nonzero hoppings, nonconstant absolute values; remove the simple parity-forced root in odd dimension |

The reader copies occupy
`content/named-updates/2026-12-14-factorization/`. Six family notes have
individual ownership, while the uniform transfer and the Jacobi mixing
arguments remain shared method notes. This review did not change registry,
organization, article, or first-glance files.

## 1. Uniform transfer: the arithmetic and analytic errors are controlled

The supplied `common_transfer.tex` proves the smoothed prime-ideal estimate
from a general fixed strip \(\mathrm{ZF}_\delta\). The following points were
checked directly.

1. The completed Dedekind zeta function is used with the elementary factors
   that remove the poles at zero and one. Its functional equation cancels
   the real Hadamard constant against the reciprocal-zero terms. Hence the
   real logarithmic derivative at \(2+it\) bounds the positive weighted zero
   sum with constants depending only on degree and logarithmic
   discriminant.
2. Subtracting logarithmic derivatives at \(2+it\) and
   \(1-\delta/2+it\) cancels the constant before estimating. The fixed
   horizontal distance from every zero makes the difference absolutely
   summable. No field-dependent zero-free constant is smuggled into the
   uniform error.
3. The compactly supported quadratic weight vanishes at both endpoints.
   Two integrations by parts give quadratic Mellin decay; bounded one-sided
   derivatives suffice. A global continuously differentiable extension of
   the weight is not required.
4. The contour crosses the pole at one and no zero. The prime-power
   coefficients satisfy the residue-degree bound even at ramified primes.
   Thus their contribution is bounded by
   \(O(d_Kx^{-1/2}\log x)\), without an omitted ramification term.

The resulting formula is

\[
\sum_p W_x(p)P_K(p)
=1+O_\delta\bigl((\log D_K+d_K)x^{-\delta/2}
                  +d_Kx^{-1/2}\log x\bigr).
\]

Hu–Tang, Lemmas 3.1–3.2, states this same estimate. The attached argument
supplies its proof from the explicit strip and classical completed-zeta
theory, so the use of Hu–Tang adds attribution rather than a second
unverified analytic assumption. The primary version was inspected at
<https://hexagonmath.org/pdf/2611.00927v1>.

For a realized polynomial, the discriminant used in the general argument is
the discriminant of its squarefree part. It is a nonzero integer even if the
original polynomial has repeated roots. The product discriminant formula
and the integer nonzero resultants give

\[
\sum_i\log D_{K_i}\le\log|\operatorname{disc}(\textstyle\prod_i g_i)|
\le n(n-1)\log(2R).
\]

At primes outside this discriminant, Dedekind factorization identifies
distinct polynomial roots with norm-prime ideals in the root fields. At the
remaining primes both counts are between zero and \(n\); the total weighted
error is at most \(3n\log|\Delta|/x\). This is why the stated error function
has a term \(nB/x\).

The first moment controls the number of **distinct** irreducible factors.
The extra double-root estimate is genuinely needed unless squarefreeness
or a proper-power bound is supplied separately. For a repeated rational
factor, its square divides the original polynomial integrally, and its
reductions contribute to common roots of the polynomial and its derivative
in every characteristic. Positivity of the weights then bounds the
repeated-factor event. The alternatives used in the three matrix settings
are also sufficient. None of these steps assumes independence between
different primes.

## 2. Scalar laws, endpoint conditioning and cyclotomic tails

The exact external polynomial input is Breuillard–Varjú, **Theorem 5**,
on page 5 of <https://arxiv.org/pdf/1810.13360>. Its hypothesis permits
independent endpoint laws, a common interior law with a fixed squared
\(\ell^2\) gap, a polynomial coefficient bound, and the specified shrinking
zero-free disk for every root field. It yields an irreducible core and a
small cyclotomic/power-of-\(X\) part. The group conclusion of their other
theorems is not imported.

For the varying-law result, choosing
\(\tau=\min(\eta/2,1/(2B))\), \(\alpha=5\), \(\beta=4\) satisfies
the coefficient and concentration hypotheses uniformly. The disk radius
\((\log n)^5/n\) eventually lies inside the fixed half-plane for every
possible root field at once. A nonzero constant term excludes the factor
\(X\). The resulting exceptional probability is smaller than every fixed
inverse power of \(n\).

The attached elementary concentration proof is uniform in the law. The
quantile-pair construction activates with probability at least
\(\min(1,2\eta)\); conditional active weights are positive, so the
subsets attaining a fixed sum form an antichain. This avoids selecting two
atoms whose masses could shrink with the degree. Adding an independent
endpoint variable cannot increase a maximum atom.

The cyclotomic-tail argument has two complementary bounds. Residue-class
sums give

\[
\Pr(\Phi_m\mid P_n)
\le (C_\eta\sqrt{m/n})^{\varphi(m)}\qquad(m\le n/4),
\]

while conditioning on all coefficients of degree at least
\(r=\varphi(m)\) gives \((1-\eta)^{r-1}\) for every \(r\le n\).
The loss of one exponent correctly accounts for the unrestricted endpoint
law. The elementary inequality \(m\le2\varphi(m)^2\) bounds the number
of possible orders. Splitting at a fixed large degree and at
\(n^{1/3}\) proves the claimed tail uniformly. The same large-degree
bound excludes a cyclotomic core of degree at least \(n/2\).

The low-degree obstruction is a proper factor only when
\(n\ge\max(R,2)\). That condition is present. The large noncyclotomic
core occurs with multiplicity one because the complementary factor is
cyclotomic.

Conditioning only the constant coefficient on being nonzero preserves
independence and leaves the interior law unchanged. The positive-moment
extension also checks out: with cutoff \(n^B\), the product-law total
variation cost is at most

\[
\bigl(n-1+(1-\mu(0))^{-1}\bigr)
\Pr(|A|>n^B).
\]

For each fixed requested accuracy, choosing \(B\) with
\(Bs>R/2+2\) makes this negligible. The cutoff is allowed to depend on
\(R\); no uniform estimate for growing \(R\) or arbitrary heavy tails
is asserted.

## 3. Littlewood parity and leading constants

The odd-degree linear event follows by separating even- and odd-indexed
sign sums. Its inclusion–exclusion overlap is present exactly when the
number of signs in each part is even. This gives the displayed exact
binomial count, independently of any zeta hypothesis.

For even degree, reduction modulo two is
\((X^{n+1}-1)/(X-1)\), a squarefree polynomial because \(n+1\) is
odd. If a cyclotomic factor occurs, its order is \(d\) or \(2d\), where
\(d>1\) is an odd divisor of \(n+1\). Repeated cyclotomic factors and
simultaneous partner factors are excluded by the same reduction. In
particular the only quadratic possibilities are the disjoint pair
\(\Phi_3,\Phi_6\) when \(3\mid n+1\).

For \(n+1=3q\), each residue-class sum uses exactly \(q\) independent
signs. Equality of the three sums gives the Franel count. The return walk
has covariance determinant \(3/16\), is symmetric and aperiodic, and
the fourth-order Fourier remainder gives the stated \(O(q^{-2})\)
error. More generally, the \((p-1)\)-dimensional walk has covariance
\((I+J)/4\); its determinant and lattice span produce the fixed-prime
constant without an extra period multiplier.

The asymptotic reducibility assertions use the scalar conditional theorem;
the exact counts and the characteristic-two restriction do not. This
distinction is now explicit in the standalone Littlewood note. The
constants for the least-prime-divisor hierarchy depend on the fixed prime
\(p\). In the initial degree \(n=p-1\), a cyclotomic polynomial may
occupy the whole degree, so its occurrence is not treated as a proper
factor. Degree two is handled explicitly and is always irreducible.

The supplied enumerator was read before execution and then copied into an
isolated scratch review directory. Its replay enumerated **65,532** sign
vectors in degrees **1–14**, passed every exact event-count assertion, and
reproduced the uploaded JSON certificate. This checks finite identities and
the covariance; it does not certify the asymptotic theorem.

## 4. Multiplicative coefficients and full iid matrices

The current primary author version of Varjú–Xu was inspected at
<https://arxiv.org/pdf/2511.04240> (v2, 13 August 2026).
**Proposition 4.1** controls both root and double-root expectations and
allows a fixed mixing parameter satisfying
\(\ell\ge\varepsilon^{-1}\log p/\log d\). The source applies to
both multiplicative models, including the squarefree-supported one.

Taking \(p\in[d^{256}/2,d^{256}]\) and a fixed sufficiently large
\(\ell\) satisfies that restriction for all sufficiently large \(d\).
The analytic error is \(O(d^{-2})\) because
\(\delta/2=1/64\). The actual residual degree may drop in the
squarefree-supported model, but it never exceeds \(d=N-1\). Its
nonzero leading coefficient is a sign, so normalization is legitimate;
the root bound is two. The residual is nonconstant for \(N\ge2\),
since its coefficient of \(X\) is \(f(2)\), and its constant term is
one. Thus the forced original factor occurs exactly once. The full input
remains a probability statement, not a deterministic factor list.

For iid matrices, Eberhard's primary author version
<https://arxiv.org/pdf/2008.01223> was checked at **Theorem 1.4** and
**Proposition 3.6**. The local nonsingularity theorem is uniform in the
field size and permits independent translated balanced laws. The simple
complex eigenvalue statement covers both zero and nonzero mean. These
are precisely the unconditional pieces needed here.

For a fixed bounded integer law, reduction modulo a sufficiently large
prime is uniformly balanced. Translating the diagonal preserves this
property. Summing the local estimate over eigenvalue candidates costs a
factor of \(p\), which is accommodated by \(x=e^{an}\) with
\(a<c_0/2\). The row-sum root bound \(nH\) gives a logarithmic
discriminant bound \(O(n^2\log n)\), so the fixed-strip error remains
exponentially small. A proper power has no simple complex root, and the
separate eigenvalue input rules it out with the required probability.

## 5. Anderson and Dyson, including unbounded logarithmic tails

Bary-Soroker–Garzoni–Sodin was inspected at
<https://arxiv.org/html/2502.17218v3>, especially **equation (22), Section
5**, and **Claim 7.2 and the discussion after Claim 7.3, Section 7**.
These supply the required one-prime transfer-matrix estimates; their
original arithmetic conclusions retain the hypotheses stated in that
paper. Breuillard–Gamburd's **Theorem 1.1 and Corollary 1.1** at
<https://arxiv.org/pdf/0911.3022> supply expansion outside a sparse set
of primes.

The direct generation argument in the attachment is valid. For Anderson,
two unipotents with different fixed points exclude a proper point
stabilizer, and their order excludes the other maximal subgroups for
large primes. For Dyson, the chosen ratio has order greater than five
away from a finite set of primes. Three conjugates exclude a common
fixed point or invariant pair; the nonsplit normalizer and exceptional
subgroups are excluded by the element's order. The restriction
\(\lambda\ne0\) is used. The passage from positive-negative words to
negative-positive words follows by conjugation and is sufficient for
the positive convolution operator.

The gap comparison only needs the masses of two fixed atoms. Its
constants do not deteriorate when other support values are added. The
total-variation estimate initially contains a polynomial factor in
\(p\); the condition \(n\ge A\log p\) absorbs it. Choosing
\(x=e^{\epsilon n}\) with a sufficiently small fixed \(\epsilon\)
therefore satisfies the local mixing range. The exceptional-prime error
retains the necessary logarithm:
\(O(n\log x/\sqrt x)\).

Every realized Jacobi matrix has simple spectrum, by the eigenvector
recurrence and real symmetry. For Dyson the recurrence gives the stated
parity and even-dimensional constant term. In odd dimension the forced
zero is simple. The arithmetic comparison correctly uses the
discriminant of the **full** centered polynomial. The identity

\[
\operatorname{disc}(YF_n)
=\operatorname{disc}(F_n)F_n(0)^2
\]

includes primes where a zero reappears in the residual reduction. The
even-dimensional argument also excludes such a prime outside the full
discriminant, since an even polynomial has derivative zero at zero.

For the unbounded Anderson law, the double-exponential cutoff
\(H=e^{e^{\kappa n}}\) is appropriate to the logarithmic tail. Its
exception probability is exponentially small. On the height event the
logarithmic discriminant grows like \(n^2e^{\kappa n}\); taking
\(\kappa=\epsilon/128\) leaves the strictly negative exponent
\(-\epsilon/128\) after the prime-ideal saving. The unrestricted
finite-field expectation is used; conditioning the law on the height
event is avoided legitimately by positivity.

For the unbounded Dyson law, prime-dependent replacement preserves the
two fixed positive atoms and invertibility modulo that prime. The
coupling loses at most \(n(n-1)\Pr(p\mid U_1)\). Averaging over
primes before estimating gives

\[
\sum_pW_x(p)\Pr(p\mid U_1)
\le3\log H/x+\Bigl(\sum_pW_x(p)\Bigr)\Pr(U_1>H),
\]

which is exponentially small at the chosen scale. No false assertion
that each individual prime has a small divisibility probability is
needed. The height comparison then concludes as above.

The dimension-two Dyson polynomial always splits; the probability bound
is allowed to be vacuous there after increasing its fixed prefactor.
Dimension one has a unit residual. Both cases are explicitly retained.
Because these two ensembles are real symmetric, all root fields involved
are totally real. The proof only needs the fixed strip for those fields;
this weakening is now stated as a direct consequence of the argument.

## 6. Analytic provenance and publication wording

The official Cureton–Thorner PDF at
<https://hexagonmath.org/pdf/2610.00200v2> states the universal strip in
**Theorem 1.1**. Tang's primary **Remark 1.3** at
<https://hexagonmath.org/pdf/2611.00135v3> reports written-proof gaps and
links a separate review/revision. The revised source and its provenance
were read through the public GitHub repository:

- <https://github.com/tqyqiqi1509/cureton-thorner-v2-review/blob/main/DedekindZeta-v2-local-revised.tex>
- <https://github.com/tqyqiqi1509/cureton-thorner-v2-review/blob/main/DedekindZeta-v2-local-revised.provenance.json>

The recorded replacement concerns the residual-norm paragraph. The
invariant-form comparison repairs the stated local continuity argument
provided the cited representation-theoretic realization is used: compact
types have multiplicity one, the spherical type generates, and the
intertwining eigenvalues give the needed polynomial Sobolev bound. This
targeted argument does not verify the preceding theta/Poisson estimates
or constitute an upstream Lean update. The earlier CI observation is
attributed to the supplied source review rather than presented as a new
formal replay.

The edited reader copies make the following corrections:

- Every standalone conditional theorem/corollary states its zero-free
  assumption locally. General transfer results retain the more general
  \(\mathrm{ZF}_\delta\), with applications at \(\delta=1/32\).
- Exact concentration, cyclotomic-tail and parity lemmas remain
  unconditional and are labelled accordingly.
- Assertions that no RH assumption remains, that this conditional work
  completes the factorization column, or that the original rows become
  Claimed have been removed. The five other original probability rows
  remain Partial. The Littlewood note links to its independent
  unconditional completion and explicitly separates that result from
  the conditional sharp asymptotics.
- Each note begins with its mathematical scope. The six family notes
  remain separate from the two shared method notes.
- The external preprint, the separate repair, and the reviewed
  conditional deduction are distinguished. No Galois conclusion is
  added or modified.

## 7. Verification of the reader copies

The copy/edit pass retained all **930 original mathematical expressions**
in their original order, all **79 anchors**, and all **143 links** across
the eight HTML notes. Added expressions state hypotheses or clarify
scope, and one new link leads to the independent Littlewood theorem.
The six early-edition manifest entries contain no Galois override keys
and all retain `irreducibilityStatus: Partial`; the later independent
Littlewood edition supplies that row's completion.

A strict KaTeX pass rendered **1,057** formula instances from the eight
HTML notes and eight JSON manifests without error. Searches found no
remaining Claimed-status promotion, unconditional-completion promise,
or assertion that the factorization column is completed in these edited
copies. The independent finite Littlewood replay is described above.

These checks cover the supplied probability material and its presentation.
The unrelated Lanneau–Thiffeault extension and the separately attached
Littlewood Galois manuscript are reviewed independently.
