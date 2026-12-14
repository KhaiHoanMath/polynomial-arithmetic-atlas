## Outcome

I spent more than 100 minutes auditing the original scopes, checking the literature, developing proofs, and independently reviewing the arguments.

**I did not obtain an unconditional, complete factorization classification for a previously partial deterministic family.** I therefore have **not** marked any such family “Proved.”

The work produced three substantial deliverables:

1. **An unconditional theorem for every Lanneau–Thiffeault polynomial**, including noncoprime parameters: every irreducible factor is self-reciprocal of even degree, and factorization corresponds exactly to factorization of a polynomial of half the degree. This is a complete structural theorem, although the remaining trace factors are not classified in all parameters.
2. **Complete conditional irreducibility-probability theorems for six full random ensembles**, retaining their original coefficient laws and entire degree sequences. These include precise Littlewood asymptotics and extensions to unbounded coefficient distributions.
3. **An audit of all 56 original “Factors: Partial” records**, stating the exact remaining problem for each. The proposed changes leave 50 records “Partial” and designate the six probabilistic conclusions “Claimed,” with their external analytic dependency explicit.

That distinction matters here: proving a probability tends to one does not classify every exceptional polynomial, and proving a theorem under an unverified external input does not justify an unconditional “Proved” label.

## Files

| Deliverable | File |
|---|---|
| **Proof report — 27 pages** | Whole_family_factorization_2026-12-14.pdf[Whole_family_factorization_2026-12-14.pdf](sandbox:/workspace/scratch/c443f6b07f96/output/Whole_family_factorization_2026-12-14.pdf) |
| Standalone LaTeX source | Whole_family_factorization_2026-12-14.tex[Whole_family_factorization_2026-12-14.tex](sandbox:/workspace/scratch/c443f6b07f96/output/Whole_family_factorization_2026-12-14.tex) |
| **Complete 56-record audit** | Whole_scope_audit_56_2026-12-14.csv[Whole_scope_audit_56_2026-12-14.csv](sandbox:/workspace/scratch/c443f6b07f96/output/Whole_scope_audit_56_2026-12-14.csv) · Whole_scope_audit_56_2026-12-14.json[Whole_scope_audit_56_2026-12-14.json](sandbox:/workspace/scratch/c443f6b07f96/output/Whole_scope_audit_56_2026-12-14.json) |
| Lanneau–Thiffeault extension to **all** positive parameter pairs | lt_all_pairs_extension.md[lt_all_pairs_extension.md](sandbox:/workspace/scratch/c443f6b07f96/research-factorization/arithmetic/lt_all_pairs_extension.md) |
| Proposed Atlas changes | Atlas_factorization_proposed_2026-12-14.patch[Atlas_factorization_proposed_2026-12-14.patch](sandbox:/workspace/scratch/c443f6b07f96/output/Atlas_factorization_proposed_2026-12-14.patch) |
| **Complete source bundle**, including proofs, reviews, computations, and validation records | Factorization_research_sources_2026-12-14.zip[Factorization_research_sources_2026-12-14.zip](sandbox:/workspace/scratch/c443f6b07f96/output/Factorization_research_sources_2026-12-14.zip) |

The patch is prepared and tested locally. **The live website has not been changed.**

---

# 1. An unconditional theorem for the entire Lanneau–Thiffeault family

Let
\[
L_{a,b}(X)
=
X^{2b}-X^{b+a}-X^b-X^{b-a}+1,
\qquad 0<a<b,
\]
where \(a,b\) are integers. No coprimality assumption is needed.

Define
\[
S_0(Y)=2,\qquad S_1(Y)=Y,\qquad
S_{j+1}(Y)=YS_j(Y)-S_{j-1}(Y).
\]
Then
\[
S_j(X+X^{-1})=X^j+X^{-j}.
\]
Put
\[
Q_{a,b}(Y)=S_b(Y)-S_a(Y)-1.
\]
Thus
\[
L_{a,b}(X)=X^bQ_{a,b}(X+X^{-1}).
\]

### Theorem

For every pair \(0<a<b\):

1. Every irreducible factor of \(L_{a,b}\) over \(\mathbb Q\) is self-reciprocal and has even degree.
2. If
   \[
   Q_{a,b}(Y)=\prod_{i=1}^{r}q_i(Y)^{e_i}
   \]
   is its monic irreducible factorization over \(\mathbb Q\), and \(d_i=\deg q_i\), then
   \[
   \boxed{
   L_{a,b}(X)=
   \prod_{i=1}^{r}
   \left[X^{d_i}q_i(X+X^{-1})\right]^{e_i}
   }
   \]
   is the monic irreducible factorization of \(L_{a,b}\).
3. In particular,
   \[
   \boxed{
   L_{a,b}\text{ is irreducible}
   \iff
   Q_{a,b}\text{ is irreducible}.
   }
   \]

The point requiring proof is that **every irreducible trace factor lifts irreducibly**. This fails for reciprocal polynomials in general.

### Proof of reciprocity outside two exceptional ratios

For a polynomial \(f\), write
\[
f^*(X)=X^{\deg f}f(X^{-1}).
\]

Filaseta–Solan’s signed pentanomial theorem says that, for a five-term polynomial with coefficients \(\pm1\), the condition
\[
\|ff^*\|_1=25
\]
forces at least one factor in every integral factorization to be reciprocal up to sign. Here \(\|\cdot\|_1\) denotes the sum of the absolute values of the coefficients. [journals.msp.org](https://journals.msp.org/mscand/article/download/968/967/999?utm_source=chatgpt.com)

Our polynomial satisfies \(L_{a,b}^*=L_{a,b}\). In its square, negative contributions occur at
\[
b-a,\ b,\ b+a,\ 3b-a,\ 3b,\ 3b+a,
\]
whereas positive contributions occur at
\[
0,\ 2b-2a,\ 2b-a,\ 2b,\ 2b+a,\ 2b+2a,\ 4b.
\]

An opposite-sign collision is possible only when
\[
b=2a\qquad\text{or}\qquad b=3a.
\]
Otherwise there is no cancellation between positive and negative contributions, and
\[
\|L_{a,b}^2\|_1=25.
\]

Suppose an irreducible factor \(g\mid L_{a,b}\) were not reciprocal up to sign. Write
\[
L_{a,b}=gh.
\]
The cited theorem makes \(h\) reciprocal up to sign:
\[
h^*=\varepsilon h,\qquad \varepsilon\in\{\pm1\}.
\]
But then
\[
gh=L_{a,b}=L_{a,b}^*
=g^*h^*=\varepsilon g^*h,
\]
so \(g=\varepsilon g^*\), a contradiction.

### The exceptional ratios

They reduce to
\[
L_{a,2a}(X)=L_{1,2}(X^a),\qquad
L_{a,3a}(X)=L_{1,3}(X^a).
\]

The two trace polynomials are
\[
Y^2-Y-3,\qquad Y^3-4Y-1.
\]
They are irreducible over \(\mathbb Q\), respectively by the discriminant and rational-root tests. Both have a real root \(y\in(-2,-1)\).

For such a root, \(\mathbb Q(y)\subset\mathbb R\), while
\[
X^2-yX+1
\]
has nonreal roots of absolute value one. It is therefore irreducible over \(\mathbb Q(y)\). The tower formula proves that \(L_{1,2}\) and \(L_{1,3}\) are irreducible and have unit-circle roots.

Now use the following power-substitution lemma, which is already published as Banerjee–Kundu’s Theorem 1. [sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0022314X23001907?utm_source=chatgpt.com)

> If \(f\in\mathbb Q[X]\) is irreducible and has a root on the unit circle, every irreducible factor of \(f(X^m)\), for every \(m\ge1\), is reciprocal up to sign.

There is a short direct proof. If \(\beta\) is a root of such a factor, an embedding sending \(\beta^m\) to a unit-circle conjugate extends to \(\mathbb Q(\beta)\). Its image \(\beta'\) satisfies \(|\beta'|=1\). Complex conjugation then gives the inverse root \(1/\beta'\). Thus the irreducible factor and its reciprocal share a root and are associates.

This settles both exceptional ratios for every \(a\).

Finally,
\[
L_{a,b}(1)=-1
\]
and
\[
L_{a,b}(-1)=
\begin{cases}
-1,&a,b\text{ both even},\\
1,&a,b\text{ both odd},\\
3,&a\text{ odd},\ b\text{ even},\\
5,&a\text{ even},\ b\text{ odd}.
\end{cases}
\]
An anti-reciprocal polynomial vanishes at \(1\); a self-reciprocal polynomial of odd degree vanishes at \(-1\). Hence every irreducible factor is self-reciprocal of even degree.

### Proof of the exact trace correspondence

Let \(q\) be an irreducible factor of \(Q_{a,b}\), of degree \(d\), and set
\[
\widetilde q(X)=X^dq(X+X^{-1}).
\]
Choose an irreducible factor \(h\mid\widetilde q\). Since \(h\mid L_{a,b}\), the theorem just proved gives
\[
\deg h=2r,\qquad h^*=h.
\]
Every such polynomial has a unique expression
\[
h(X)=X^rH(X+X^{-1})
\]
with \(H\in\mathbb Z[Y]\) monic of degree \(r\).

If \(\alpha\) is a root of \(h\), then \(\alpha+\alpha^{-1}\) is a common root of \(H\) and \(q\). Consequently \(q\mid H\). On the other hand,
\[
2r=\deg h\le\deg\widetilde q=2d.
\]
Thus \(r=d\), \(H=q\), and \(h=\widetilde q\). This proves irreducibility of every lift; the polynomial identity preserves all multiplicities.

**What remains:** determining the \(q_i\) for arbitrary \(a,b\). The theorem halves the degree of the arithmetic problem, but does not supply an explicit factor list for every parameter pair. The Atlas row therefore remains **Partial**.

---

# 2. Six complete probability theorems—and their precise dependency

The analytic hypothesis used in the report is
\[
\tag{\(\mathrm{ZF}_{1/32}\)}
\zeta_K(s)\ne0
\quad
\text{for every number field }K
\text{ and }\Re s>\frac{31}{32},\ s\ne1.
\]

Cureton–Thorner’s version 2 states this assertion without an RH assumption. Its provenance page also describes the role of AxiomProver and the extent of human understanding of the contribution. [Hexagon](https://hexagonmath.org/2610.00200v2?utm_source=chatgpt.com)

There is an additional reason to retain the dependency explicitly. Tang’s subsequent paper reports gaps in the written proof, a separately posted revision, and a further review of that revision. I checked the targeted residual-norm repair and the final analytic descent, but did **not** independently reconstruct the entire preceding theta-function argument or replay its complete Lean dependency graph. [hexagonmath.org](https://hexagonmath.org/pdf/2611.00135v3?utm_source=chatgpt.com)

Accordingly, the results below are presented as **proved implications from \(\mathrm{ZF}_{1/32}\)**. Their unconditional use depends on the external theorem.

### Results under \(\mathrm{ZF}_{1/32}\)

| Original Atlas ensemble | Scope retained | Reducibility bound |
|---|---|---|
| **Monic Kac polynomials** | Every fixed nondegenerate, finitely supported integer coefficient law, conditional on nonzero constant coefficient | \(O_\mu(n^{-1/2})\), with arbitrarily precise cyclotomic refinements |
| **Littlewood polynomials** | Independent fair signs, through every degree | \(O(n^{-1/2})\), with explicit parity and fixed-prime asymptotics |
| **Multiplicative Rademacher polynomials** | Both the completely multiplicative and squarefree-supported models; remove the forced factor \(X\) | \(O_\varepsilon(N^{-1/2+\varepsilon})\) |
| **Full iid integer matrices** | Every fixed nondegenerate bounded integer entry law, without a symmetry assumption on the matrix | \(Ce^{-cn}\) |
| **Anderson tridiagonal matrices** | Every fixed nonconstant bounded integer diagonal law; off-diagonal entries \(1\) | \(Ce^{-cn}\) |
| **Dyson hopping matrices** | Every fixed bounded law of nonzero hoppings with nonconstant absolute value; remove the forced central factor in odd dimension | \(Ce^{-cn}\) |

Constants may depend on the fixed law. The full proofs also handle the low-dimensional conventions: for example, the Dyson residual is the unit polynomial in dimension one and is always reducible in dimension two.

The finite-field inputs are attributed separately to Breuillard–Varjú, Varjú–Xu, Eberhard, and Bary-Soroker–Garzoni–Sodin. The report does not claim their local results as new. In particular, the published multiplicative and tridiagonal conclusions retain their stated zeta-function hypotheses; the work here supplies a common fixed-strip deduction with explicit uniformity and error estimates. [arxiv.org](https://arxiv.org/pdf/1810.13360?utm_source=chatgpt.com)

---

# 3. The common method: recover rational factors from prime averages

The central mechanism is a quantitative relation between the number of rational irreducible factors and the average number of roots modulo primes.

Choose
\[
w(u)=48(u-\tfrac12)(1-u)\mathbf1_{[1/2,1]}(u),
\qquad
W_x(p)=\frac{\log p}{x}w(p/x).
\]
Then
\[
w\ge0,\qquad \int_0^\infty w(u)\,du=1.
\]

For a number field \(K\), let \(P_K(p)\) count prime ideals of norm \(p\). From \(\mathrm{ZF}_\delta\), the report proves
\[
\sum_pW_x(p)P_K(p)
=
1+
O_\delta\!\left(
(\log D_K+[K:\mathbb Q])x^{-\delta/2}
+[K:\mathbb Q]x^{-1/2}\log x
\right),
\]
**uniformly in the field**.

The proof uses the completed Dedekind zeta function, its Hadamard product, a uniform logarithmic-derivative estimate inside the zero-free strip, and Mellin inversion. The contribution of higher prime powers is bounded explicitly. Thus the needed uniform prime-ideal estimate is proved in the report, rather than left as an additional unchecked lemma.

Now let \(F\in\mathbb Z[X]\) be monic, of degree at most \(n\), with all roots in \(|z|\le R\). Let \(k(F)\) be the number of its **distinct** rational irreducible factors, and define
\[
B=n(n-1)\log(2R).
\]
Then
\[
\boxed{
\sum_pW_x(p)\#\{z\in\mathbb F_p:F(z)=0\}
=
k(F)+
O_\delta\!\left(
(B+n)x^{-\delta/2}
+nx^{-1/2}\log x
+\frac{nB}{x}
\right).
}
\]

Here is why the discriminant control is sufficient. If
\[
F=\prod_i g_i^{e_i},\qquad h=\prod_i g_i,
\]
then
\[
\sum_i\log D_{\mathbb Q(\alpha_i)}
\le \log|\operatorname{disc}h|
\le B.
\]
The first inequality follows from the discriminant-index formula and the squared integral resultants between distinct factors. Away from the discriminant primes, Dedekind’s factorization theorem identifies the root counts with the sum of the \(P_{K_i}(p)\). The remaining primes contribute at most \(3nB/x\).

### Why repeated factors need separate treatment

A polynomial \(g^2\) has only one distinct irreducible factor. Therefore \(k(F)\approx1\) alone does not prove irreducibility.

The report supplies a second estimate using
\[
b_F(p)=\#\{z\in\mathbb F_p:F(z)=F'(z)=0\}.
\]
If \(F\) has a repeated rational factor, the product of its distinct repeated factors divides both \(F\) and \(F'\) modulo every prime. Its weighted root average is consequently at least \(1-o(1)\).

Thus small first moments for both ordinary roots and double roots control reducibility. For Jacobi matrices, deterministic simplicity of the spectrum removes this issue. For full iid matrices, a separate small probability of having no simple complex eigenvalue controls the proper-power case; the relevant input is Eberhard’s Proposition 3.6. [arxiv.org](https://arxiv.org/pdf/2008.01223?utm_source=chatgpt.com)

This distinction prevents a common gap in prime-average irreducibility arguments.

---

# 4. Scalar laws: identifying every obstruction to fixed polynomial accuracy

Consider
\[
F_n(X)=X^n+\sum_{j=0}^{n-1}A_jX^j.
\]

A stronger version of the scalar theorem allows the law to vary with \(n\), provided
\[
\operatorname{supp}\mu_n\subseteq[-n^B,n^B],
\qquad
\max_a\mu_n(a)\le1-\eta,
\]
for fixed \(B,\eta>0\). The interior coefficients are independent with law \(\mu_n\); the constant coefficient is independent, nonzero, and satisfies the same height bound.

Under \(\mathrm{ZF}_{1/32}\), for every fixed positive integer \(R\),
\[
\begin{aligned}
0\le {}&
\Pr(F_n\text{ reducible})\\
&-\Pr\!\left(
F_n(\zeta)=0
\text{ for some root of unity }\zeta
\text{ with }[\mathbb Q(\zeta):\mathbb Q]<R
\right)
\le C_{\eta,B,R}n^{-R/2}
\end{aligned}
\]
for sufficiently large \(n\).

This is stronger than a single \(1-o(1)\) statement: **to any prescribed polynomial accuracy, reducibility is accounted for by finitely many cyclotomic obstructions.**

The proof has two different ingredients.

First, the Breuillard–Varjú theorem gives a factorization into a large irreducible part and a comparatively small cyclotomic part, with a very small exceptional probability under the required zero-free input. The report checks that the fixed strip supplies that input uniformly for the laws above. [arxiv.org](https://arxiv.org/pdf/1810.13360?utm_source=chatgpt.com)

Second, the cyclotomic part must be controlled over **all possible orders**, not merely a predetermined finite list. If \(r=\varphi(m)\), grouping coefficients by residue classes modulo \(m\), and choosing \(r\) independent cyclotomic coordinates, gives
\[
\Pr(\Phi_m\mid F_n)
\le
\left(C_\eta\sqrt{\frac mn}\right)^r
\qquad(m\le n/4).
\]
A complementary bound comes from exposing independent coefficients:
\[
\Pr(\Phi_m\mid F_n)\le(1-\eta)^{r-1}.
\]

Splitting the possible orders according to \(r\), and using
\[
\varphi(m)^2\ge m/2,
\]
makes the sum over all \(r\ge R\) at most \(O_{\eta,B,R}(n^{-R/2})\).

The concentration estimate underlying this argument is proved by representing an integer-valued variable through paired quantiles, extracting independent fair choices with uniformly positive probability, and applying Sperner’s antichain bound.

### Extension to unbounded fixed laws

The same conclusion holds for every fixed nondegenerate integer law satisfying
\[
\mathbb E|A|^s<\infty
\]
for some \(s>0\), after conditioning the constant coefficient to be nonzero.

For each desired accuracy \(n^{-R/2}\), truncate at \(n^B\). Choosing
\[
Bs>R/2+2
\]
makes the total truncation error negligible at that accuracy. The atom bound remains uniformly separated from one.

---

# 5. Littlewood polynomials: explicit leading terms

Let
\[
L_n(X)=\sum_{j=0}^{n}\varepsilon_jX^j,
\qquad
\Pr(\varepsilon_j=1)=\Pr(\varepsilon_j=-1)=\tfrac12.
\]

All reducibility asymptotics in this section assume \(\mathrm{ZF}_{1/32}\). The displayed counts of the specified cyclotomic events are exact and unconditional.

## Odd degree

Write \(n=2m-1\). The exact probability of a linear factor is
\[
2\frac{\binom{2m}{m}}{2^{2m}}
-
\mathbf1_{2\mid m}
\left(\frac{\binom m{m/2}}{2^m}\right)^2.
\]
The subtraction is the probability that both \(1\) and \(-1\) are roots.

The scalar theorem gives
\[
\Pr(L_n\text{ reducible})
=
2\frac{\binom{2m}{m}}{2^{2m}}
-
\mathbf1_{2\mid m}
\left(\frac{\binom m{m/2}}{2^m}\right)^2
+O(n^{-1}).
\]
Consequently
\[
\boxed{
\Pr(L_n\text{ reducible})
=
2\sqrt{\frac{2}{\pi(n+1)}}+O(n^{-1}).
}
\]

The linear-event count is classical and is credited to the existing literature. The deduction here establishes its dominance under the stated analytic input. [people.math.harvard.edu](https://people.math.harvard.edu/~pmwood/Publications/RandPoly5.pdf?utm_source=chatgpt.com)

## Even degree

Put \(t=n+1\), which is odd. Modulo \(2\),
\[
L_n(X)\equiv\frac{X^t-1}{X-1}.
\]
This polynomial is squarefree over \(\mathbb F_2\).

It follows that a cyclotomic divisor must have order
\[
m=d\quad\text{or}\quad m=2d,
\]
where \(d>1\) is an odd divisor of \(t\). These cyclotomic factors occur simply; \(\Phi_d\) and \(\Phi_{2d}\) cannot both occur.

If \(n\equiv2\pmod6\), set \(q=(n+1)/3\). The exact probability of a quadratic cyclotomic factor is
\[
2\cdot8^{-q}\sum_{j=0}^{q}\binom qj^3.
\]
Hence, along this sequence,
\[
\boxed{
\Pr(L_n\text{ reducible})
=
\frac{4\sqrt3}{\pi(n+1)}+O(n^{-2}).
}
\]

If \(n\equiv0\) or \(4\pmod6\), the quadratic obstruction is absent, giving
\[
\Pr(L_n\text{ reducible})=O(n^{-2}).
\]

## A fixed least prime divisor

More generally, fix an odd prime \(p\), and let \(n\to\infty\) through even degrees for which \(p\) is the least prime divisor of \(n+1\). Then
\[
\boxed{
\Pr(L_n\text{ reducible})
=
\frac2{\sqrt p}
\left(\frac{2p}{\pi(n+1)}\right)^{(p-1)/2}
+
O_p\!\left(n^{-(p+1)/2}\right).
}
\]

The leading events are divisibility by \(\Phi_p\) and \(\Phi_{2p}\). With \(q=(n+1)/p\), each has exact probability
\[
2^{-pq}\sum_{j=0}^{q}\binom qj^p.
\]
A local central limit calculation gives the displayed constant. The remaining cyclotomic factors have larger degree and are absorbed by the all-orders estimate.

**The prime \(p\) is fixed in this statement.** The proof does not provide a uniform asymptotic when \(p\) grows with \(n\).

---

# 6. A useful extension for unbounded Dyson hoppings

The tridiagonal arguments extend beyond bounded laws to
\[
\Pr(|Z|\ge t)\le B_0(\log t)^{-\beta},
\qquad t\ge3,
\]
for some \(B_0,\beta>0\).

For Anderson matrices, \(Z\) is the diagonal variable. For Dyson matrices, it is the hopping variable, with \(Z\ne0\) almost surely and \(|Z|\) nonconstant.

The finite-field mixing framework comes from Bary-Soroker–Garzoni–Sodin and strong uniform expansion results. [arxiv.org](https://arxiv.org/html/2502.17218v3?utm_source=chatgpt.com)

The extra difficulty for unbounded Dyson laws is that, for a prime \(p\), a hopping coefficient can vanish modulo \(p\). I handle this by a coupling that depends on the averaging prime.

Let \(U=|Z|\), and choose a fixed positive atom \(u\) of its law. Define
\[
U^{(p)}=
\begin{cases}
u,&p\mid U,\\
U,&p\nmid U.
\end{cases}
\]
For sufficiently large \(p\), the modified law retains two fixed distinct atoms and is supported on nonzero residues. It therefore fits the mixing argument with uniform constants.

Write \(a_p=\Pr(p\mid U)\). The coupling changes the expected number of roots by at most
\[
n(n-1)a_p.
\]
The important estimate is on its **prime average**:
\[
\sum_pW_x(p)a_p
\le
\frac{3\log H}{x}
+
\left(\sum_pW_x(p)\right)\Pr(U>H).
\]
Indeed, on \(U\le H\),
\[
\sum_{p\mid U}\log p\le\log H.
\]

Taking
\[
x=e^{an},
\qquad
H=\exp(\exp(\kappa n)),
\qquad 0<\kappa<a/64,
\]
makes the coupling error, the tail error, and the analytic transfer error exponentially small.

This supplies the logarithmic-tail extension while keeping the original independence of the matrix entries intact. No independence between reductions at different primes is needed.

---

# 7. What remains among the 50 deterministic records

The accompanying audit retains each original ID and parameter range. It does not count a strict subfamily, a finite computation, a generic-parameter theorem, or a root-location theorem as a full factorization classification.

The 50 records divide as follows:

| Records | Families represented | Remaining issue |
|---:|---|---|
| **16** | Exponential Padé; four Wronskian/generalized Hermite–Okamoto records; \(\xi\)-Jensen; Jacobi, two Gegenbauer records, Zernike; Meixner and Krawtchouk; two Bateman records, Sylvester; truncated binomial | Complete arithmetic factorization throughout the original unbounded index and parameter ranges |
| **6** | Prime Fekete, Rudin–Shapiro, Ramanujan, and three necklace records | Classification of residual factors beyond the established cyclotomic or restricted-parameter results |
| **5** | Two Apéry, two Cauchy–Liouville–Mirimanoff, and Nanninga records | Full-index factorization of the specified residual polynomials |
| **3** | Three Stern polynomial constructions | A uniform classification covering every original index |
| **2** | Newman pentanomials; Lanneau–Thiffeault | Remaining reciprocal/trace factors; the structural theorem above does not enumerate them |
| **12** | Touchard, Fubini; four Bernoulli/Euler/Frobenius–Euler records; six Eulerian/derivative-polynomial records | Complete rational factorization, including exceptional parameters and degrees |
| **3** | Ehrhart; complete-bipartite matching; rectangular rook | All original combinatorial parameters |
| **3** | Quadratic Misiurewicz; parabolic Riley; variable-meridian-trace Riley | Remaining portraits or knot parameters and complete rational factorization |

Two concrete checks illustrate why I retained these statuses.

**First, root geometry does not settle the Lanneau–Thiffeault problem.** For \((a,b)=(1,7)\), the trace polynomial is
\[
Y^7-7Y^5+14Y^3-8Y-1.
\]
A Sturm computation gives five real roots and two nonreal roots. Thus an argument assuming that all the trace roots lie on the real line cannot cover the full family.

**Second, a single modular factorization cannot classify the Riley family.** The audit records
\[
R_{9,1}(X)=(X+1)(X^3+6X^2+9X+1)
\]
and
\[
R_{9,5}(X)=X^4-X^3+3X^2-2X+1.
\]
The second polynomial is irreducible over \(\mathbb Q\), but both reduce modulo \(2\) to
\[
(X+1)(X^3+X+1).
\]
Thus the same mod-\(2\) factorization occurs for a reducible and an irreducible rational polynomial.

These are specific limitations of proposed proof routes, not assertions that the remaining questions cannot be solved.

---

# 8. Atlas validation and exact status

The proposed patch was checked against the snapshot
\[
\texttt{a56765ba3ac82ad14179f15a36c8af72f97e5ebf}.
\]

It preserves:

- All **839 catalogue records** and their original IDs.
- Every Galois status.
- The original parameter scopes.
- The distinction between proved conditional deductions and externally claimed unconditional conclusions.

Verification completed successfully:

- Full site build.
- Site checks covering **1,679 HTML pages** and **83,507 local links and assets**.
- All **46 targeted tests**, with zero failures.
- Rendering and structural checks for the eight proposed proof notes.
- Exact comparison confirming the six proposed `Partial → Claimed` changes and no unintended status changes.

The resulting research record is therefore precise: **six fully developed conditional probability results, one unconditional structural theorem valid for every Lanneau–Thiffeault parameter pair, and no unsupported claim that the remaining deterministic families have been completely factored.**

