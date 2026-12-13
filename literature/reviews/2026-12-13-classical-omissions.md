# Classical polynomial omissions: complete scoped classifications

The [algebra-norm continuation](2026-12-13-algebra-norms.md) subsequently extends the central-immanant, fixed-alpha, fixed-species and sparse cycle-weight results below to every characteristic, with complete separable-pullback and inseparable forced-numerator proofs. Ordinary and monomial character corollaries retain characteristic zero. The current records and proof notes incorporate that strengthening.

13 December 2026. Baseline: commit
`009b90e82a175f1e10605b3131c2d43a8aee1153`, containing 745 catalogue records.

This continuation adds **20 precisely scoped records, 15 complete proof chapters
and 13 family guides**, and extends the existing simplicial-face and generic-matrix guides.
The existing Frobenius group-determinant record is updated without duplication. The
resulting build contains **778 records, 920 proof chapters, 283 family guides
and 193 selected results**. Records count parameter regimes and normalizations,
not distinct discoveries.

Before publication, the three concurrent commits through `04c0a8e` were retained.
They add 13 other records and ten proof chapters, documented in their separate
[Galois-continuation review](2026-12-13-galois-continuation.md). The totals above
include both editions; the present contribution remains 20 new records and
one existing-record extension.

The search compared definitions and coefficient fields, not just names. It
included older invariant theory, Witt extensions, finite-field transform
constructions, root-system folding, affine Coxeter equations, immanants and
weighted combinatorial enumerators. It does not claim that all important
polynomials in mathematics have now been enumerated. No historical-priority
claim is made for a construction or a supplied deduction.

## What is added

| Family or scope | Complete conclusion | Full proof input |
| --- | --- | --- |
| Fixed-determinant Dickson equations | For every nonzero fixed determinant coefficient: geometric SL and PSL, exact arithmetic descent and constants. The zero-coefficient inseparable factors are separately classified. | [Dickson](../../content/named-updates/2026-12-13-classical-omissions/determinant-fixed-dickson.html) |
| Unitriangular and Heisenberg equations | Every rank and defining prime power; irreducible generic equation, faithful unitriangular root action and exact semilinear arithmetic group. | [Unitriangular](../../content/named-updates/2026-12-13-classical-omissions/unitriangular.html) |
| Upper-triangular flag equations | Complete factorization into flag-orbit factors; each factor has its exact Borel group, while their joint field has the largest Borel group. | [Flags](../../content/named-updates/2026-12-13-classical-omissions/borel.html) |
| Hermitian unitary equations | All nonzero Hermitian levels, vector and projective equations, exact constant fields, and the zero-level degeneration. | [Unitary](../../content/named-updates/2026-12-13-classical-omissions/unitary-isotropic.html) |
| Ternary orthogonal equations | Every odd prime power and fixed quadratic level, including zero: exact vector and projective groups, semilinear constants, and the complete zero orbit-product boundary. | [Orthogonal](../../content/named-updates/2026-12-13-classical-omissions/ternary-orthogonal.html) |
| Artin–Schreier–Witt last-coordinate eliminants | Every field of characteristic p, length and datum: exact irreducibility criterion, complete coset factorization with repetitions, and cyclic splitting group. | [Witt](../../content/named-updates/2026-12-13-classical-omissions/artin-schreier-witt-eliminants.html) |
| Weyl folding inverse fibres | Every reduced root system and every index in every characteristic: exact separable group and constants, and the full inseparable factor with its multiplicity. | [Weyl groups](../../content/named-updates/2026-12-13-classical-omissions/weyl-folding.html) |
| Type-A multivariate Dickson inverse traces | Every rank at least two and every index, including the exact inseparable factor and multiplicity in bad characteristic. | [Trace families](../../content/named-updates/2026-12-13-classical-omissions/folding-trace-families.html) |
| Type-C symmetric Chebyshev inverse traces | Every rank at least two and every index; signed permutation action, real cyclotomic constants, index-two kernel, and all inseparable boundaries. | [Trace families](../../content/named-updates/2026-12-13-classical-omissions/folding-trace-families.html) |
| Affine Coxeter polynomials | All untwisted and twisted types and every affine-A Coxeter ordering: complete cyclotomic factors, exact splitting fields, and every finite-characteristic multiplicity. | [Affine Coxeter](../../content/named-updates/2026-12-13-classical-omissions/affine-coxeter.html) |
| Rédei generic levels and iterates | Every index over every admissible base field: irreducibility, exact constant-character kernel and root action, with inseparable indices explicitly distinguished. | [Rédei](../../content/named-updates/2026-12-13-classical-omissions/redei-complete.html) |
| Rédei finite-field seed transforms and Cohen R-towers | Every irreducible seed and every index: all factor degrees, counts and multiplicities; exact irreducibility and all-height criteria. | [Rédei](../../content/named-updates/2026-12-13-classical-omissions/redei-complete.html) |
| Q-transform towers | Every finite field and height: quadratic-step factorization, two-trace criterion in characteristic two, finite critical-orbit criterion in odd characteristic, and exact splitting field. | [Q-transform](../../content/named-updates/2026-12-13-classical-omissions/q-transform-complete.html) |
| Order-ideal partition polynomials | Every finite poset over every field: connected-component factors, their full symmetric groups, and all separable rational pullbacks, including wild ramification. | [Order ideals](../../content/named-updates/2026-12-13-classical-omissions/order-ideal-groups.html) |
| Central and ordinary immanants | Every nonzero central class function in characteristic zero: complete matrix-entry irreducibility classification, exact spectral degree and symmetric group. | [Immanants](../../content/named-updates/2026-12-13-classical-omissions/immanant-groups.html) |
| Monomial immanants | Spectral degree exactly the number of unit parts of the indexing partition, and full symmetric group in that degree; zero-degree units are explicit. | [Immanants](../../content/named-updates/2026-12-13-classical-omissions/immanant-groups.html) |
| Alpha-permanents, alpha-determinants and fermionants | Every fixed parameter in the stated characteristic-zero spectral scope; native cycle/species parameter in every characteristic; all sparse directed supports and active cycle weights. | [Alpha-permanents](../../content/named-updates/2026-12-13-classical-omissions/alpha-permanent-fermionant-groups.html) |
| Matroid independent sets, unrooted forests, spanning sets and reliability odds | Exact native factors and symmetric groups over every field, plus all separable rational pullbacks. This strengthens the existing simplicial-face scope. | [Matroids](../../content/named-updates/2026-12-13-classical-omissions/matroid-independence-spanning-groups.html) |
| Frobenius group determinants in every characteristic | All finite groups and all fields: complete factors, projective-cover multiplicities, exact symmetric-product groups and trace-value constants. This extends an existing record. | [Group determinants](../../content/named-updates/2026-12-13-classical-omissions/group-determinants-all-fields.html) |

The [machine-readable scope manifest](../../content/named-updates/2026-12-13-classical-omissions/scope-manifest.json)
gives the individual record IDs and coefficient fields. Monomial immanants are
a subfamily, fermionants a named normalization, and fixed-determinant Dickson
equations a restriction requiring a separate proof from the earlier GL theorem.
None of these is counted as an independent newly invented construction.

## Principal complete statements

### 1. Witt eliminants: a primitive coordinate for every Artin–Schreier–Witt extension

Let $K$ have characteristic $p>0$, let $n\ge1$, and let
$\boldsymbol a\in W_n(K)$. The finite étale Witt algebra is

$$
 A_{\boldsymbol a}=K[Z_0,\ldots,Z_{n-1}]/(F\boldsymbol Z-\boldsymbol Z-\boldsymbol a).
$$

Define the actual monic degree-$p^n$ polynomial

$$
 \mathcal W_{n,\boldsymbol a}(T)
   =\operatorname{Norm}_{A_{\boldsymbol a}/K}(T-Z_{n-1}).
$$

It is irreducible exactly when $a_0\notin\{b^p-b:b\in K\}$. In this
case any root generates its splitting field and the group is $C_{p^n}$.
For arbitrary data the exact group is $C_{p^m}$, where $p^m$ is the
order of the Witt class modulo $F-1$. Every distinct irreducible factor
has degree $p^m$; the proof gives all factors and their possible repetitions.

The essential elementary observation is that every nontrivial subgroup of
$W_n(\mathbb F_p)\cong C_{p^n}$ contains the order-$p$ subgroup acting
by nonzero translations on the last coordinate. Thus no nontrivial stabilizer
can fix that coordinate. This proves the primitive-coordinate assertion,
rather than assuming a generic primitive element.

For $p=2,n=2$, the eliminant is explicitly

$$
 T^4+(1+a_0)T^2+a_0T+a_1^2+a_0a_1+a_0^3.
$$

It is irreducible precisely when $a_0\notin\{b^2+b\}$, with group $C_4$.
The function-field specialization $(a_0,a_1)=(t,0)$ is regular over
$\mathbb F_2$. The superficially similar independent-constant
unitriangular quartic instead has dihedral group of order eight.

The classical degree criterion is checked against Pop, *The Oort Conjecture
on lifting covers of curves*, §2.B, Fact 2.1, citing Witt's 1937 theory.
The norm normalization and full last-coordinate factorization are proved in
the accompanying note.

### 2. Rédei transforms: a signed Frobenius calculation

For distinct rational or quadratic-conjugate branch points $a,b$, set
$\phi(X)=(X-b)/(X-a)$ and $R_N=\phi^{-1}\circ X^N\circ\phi=A_N/B_N$,
with $A_N$ monic. For a separable index $N$, put

$$
 E=k(a,b,\mu_N),\qquad \lambda=\epsilon\chi_N,
 \qquad C=E^{\ker\lambda}.
$$

Here $\epsilon$ records exchange of the branch points and $\chi_N$
is the cyclotomic character. The exact generic groups are $C_N$ and
$C_N\rtimes\operatorname{im}\lambda$, and the exact constants are $C$.
The proof does not assume that the quadratic and cyclotomic fields are disjoint.
For $N=p^sM$ in characteristic $p$, replace $N$ by $M$ in the
root action and constants: the full splitting field is $C(x)$, its maximal
separable subextension is $C(x^{p^s})$, and the remaining degree is purely
inseparable $p^s$.

For an irreducible finite-field seed $f$ of degree $n$, with nonbranch
root $\alpha$, set

$$
 e=\operatorname{ord}(\phi(\alpha)),\quad
 v=\epsilon_0q,\quad u=v^n,\quad Q=|u-1|,
$$

where $\epsilon_0=1$ for a split pair and $-1$ for a nonsplit pair.
Writing $N=p^sM$, the complete factorization of $B_N^nf(A_N/B_N)$
has, for every $h\mid eM$ satisfying $h/\gcd(h,M)=e$, exactly

$$
 \frac{n\varphi(h)}{\varphi(e)\operatorname{ord}_h(v)}
$$

distinct factors of degree $\operatorname{ord}_h(v)$, each with
multiplicity $p^s$. Its splitting field has degree the least common multiple
of those factor degrees. Irreducibility is equivalent to all four conditions

$$
 p\nmid N,\qquad \operatorname{rad}(N)\mid e,\qquad
 \gcd(N,Q/e)=1,\qquad 4\mid N\Longrightarrow u\equiv1\pmod4.
$$

The proof identifies Frobenius with exponentiation by the signed multiplier
$v$, counts primitive-root fibres, and proves the affine-cycle criterion
prime by prime. The branch seeds are separately factored as pure powers.
Thus a cyclic-group containment is strengthened to every actual finite-field
factor and its precise multiplicity.

One explicit consequence is an irreducible tower of degrees $3^j$ over
$\mathbb F_2$. Start $A_0=X,B_0=1$, and put

$$
 A_{j+1}=A_j^3+A_jB_j^2+B_j^3,\qquad
 B_{j+1}=A_j^2B_j+A_jB_j^2.
$$

Every $A_j$ is irreducible and has splitting field
$\mathbb F_{2^{3^j}}$. This uses the nonsplit quadratic pair and signed
multiplier $-2$; omitting the sign would give an incorrect criterion.

### 3. Q-transforms: every height and every reducible member

Let $f$ be monic irreducible of degree $n\ge1$, and define
$Qf=X^nf(X+X^{-1})$. A root above $\alpha$ satisfies
$X^2-\alpha X+1=0$, so the complete next step is either one factor of
degree $2n$, two factors of degree $n$, or the explicitly identified
repeated linear case.

In characteristic two, apart from the seed $X$, put
$a=\operatorname{Tr}(\alpha)$, $b=\operatorname{Tr}(\alpha^{-1})$,
with absolute trace to $\mathbb F_2$. The first transform is irreducible
exactly when $b=1$. Every transform of height at least two is irreducible
exactly when $a=b=1$.

For odd $q$, use the finite projective orbit
$t_0=2, t_{j+1}=t_j+t_j^{-1}$, with $0\mapsto\infty\mapsto\infty$.
The first test is the quadratic character of $f(2)f(-2)$; all later tests
are the character of $(-1)^nf(t_j)f(-t_j)$, with value $1$ at infinity.
A height is irreducible exactly when every preceding test equals $-1$.
All-height stability therefore needs only a finite orbit calculation. In characteristic five, $t_1=0$ and $-1$ is a square, so the second test is never $-1$: every second transform of a positive-degree seed is reducible. Reducible seeds remain reducible because $Q$ is multiplicative.

For reducible members, repeated quadratic steps give every factor and its
multiplicity. All factor degrees have the form $n2^s$, so the exact splitting
degree is their maximum. This is a complete recursive classification, not an
assertion of a closed divisor formula analogous to the Rédei formula.
The seed $X^2+X+2$ over $\mathbb F_3$ produces irreducible polynomials
of every degree $2^{j+1}$; the first transform is $\Phi_5(X)$.

#### A complete characteristic-five explanation

There is also a direct group-theoretic explanation of the characteristic-five
obstruction. For every field $k$ of characteristic five, including imperfect
fields, the generic quartic

$$
 P_T(X)=X^4-TX^3+3X^2-TX+1
$$

is geometrically irreducible over $k(T)$ and has regular exact group $V_4$.
Its splitting field is $k(x)$ with

$$
 T=R(R(x))=\frac{x^4+3x^2+1}{x^3+x},\qquad R(x)=x+x^{-1}.
$$

**Proof.** The two Möbius maps

$$
 I(x)=x^{-1},\qquad J(x)=-\frac{x+2}{2x+1}
$$

are distinct nonidentity involutions. Their matrices satisfy $M_J^2=2I_2$
and $M_IM_J=-M_JM_I$, so they commute projectively and generate $V_4$.
Direct calculation gives $R(I(x))=R(x)$ and $R(J(x))=R(x)^{-1}$.
Both therefore fix $R(R(x))$. Its displayed numerator and denominator
are coprime, so the rational-function extension has degree four. The four
automorphisms attain that degree: the extension is Galois, with group exactly
$V_4$, and it is the splitting field of $P_T$. Rationality of $k(x)$ proves
that its exact constants are $k$. All arguments persist over an algebraic
closure of $k$, proving geometric irreducibility.

Over any finite extension of $\mathbb F_5$, the unramified fibres are
$V_4$-torsors. Frobenius acts by a translation of order at most two and
cannot act transitively on four points. The three ramified finite fibres are
explicitly

$$
 P_0=(X^2-1)^2,\quad
 P_2=(X^2-X+1)^2,\quad
 P_{-2}=(X^2+X+1)^2.
$$

These are exactly the finite branch values: the critical points of $R$
are $\pm1$, their images are $\pm2$, and $R(2)=R(-2)=0$ in
characteristic five; the poles are simple. Thus every finite-field fibre is
reducible. For an irreducible seed of degree $n$, an irreducible second
$Q$-transform would require degree four over its root field
$\mathbb F_{q^n}$, a contradiction. Reducible seeds follow by multiplicativity.
This proves the obstruction independently of the quadratic-character test.
No historical-priority claim is made for this deduction.

### 4. Natural combinatorial variables and rational pullbacks

For a finite poset $P$, the independent-activity polynomial

$$
 J_P(T)=\sum_{I\text{ order ideal}}z_IT^{|I|}
$$

factors exactly over connected components of the Hasse diagram. Each component
of size $n$ has group $S_n$, arithmetically and geometrically over every
field. Multiaffinity proves factorization. An extremal non-cut vertex gives a
separable specialization with one isolated root and an $S_{n-1}$ action;
transitivity then forces $S_n$.

For a matroid $M$, the independent-set polynomial has analogous component
factors, with group $S_r$ in rank $r$. Tutte's connected-minor lemma and
deletion–contraction replace the poset extremal lemma. Duality gives the
spanning-set and reliability-odds statements, including exact forced factors
and cancellation of loop factors. Forest component polynomials follow by
reciprocity, with the exact power $T^{c(G)}$.

For every nonconstant separable rational map $R=A/B$, let $G,H,C$ be its
arithmetic group, geometric group and exact constants, and write
$\chi:G\twoheadrightarrow\operatorname{Gal}(C/k)$. A connected outer
factor of degree $r$ gives a geometrically irreducible pullback with group
$H\wr S_r$, constants $C$, and exact arithmetic group

$$
 \{((g_1,\ldots,g_r),\sigma)\in G^r\rtimes S_r:
       \chi(g_1)=\cdots=\chi(g_r)\}.
$$

The proof isolates every branch inertia group on one root block. Explicit
divisors handle zero and infinity, and a valuation-one local coordinate
preserves wild as well as tame inertia. A common constant quotient is essential:
one cannot replace this group by unrestricted $G\wr S_r$ when $C\ne k$.

### 5. Immanants and the correct spectral degree

For a nonzero class function $c:S_n\to k$ in characteristic zero, let
$I_c(A)=\sum_\sigma c(\sigma)\prod_i a_{i,\sigma(i)}$, with independent
entries, and $P_c(T)=I_c(TI-A)$. If $c(1)\ne0$ and some nonidentity
coefficient is nonzero, the exact group is $S_n$. Identity-only support gives
a completely split product. If $c(1)=0$, let $m$ be the minimum moved
support of a supported permutation. Then the exact spectral degree is
$D=n-m$; for $D>0$, the polynomial is irreducible with group $S_D$,
and for $D=0$ it is a nonzero coefficient-field unit.

The proof constructs explicit generic-polynomial sections, including a
Lagrange-basis section in the zero-identity case. Stembridge's path-cover
formula then proves that a monomial immanant has spectral degree exactly
$m_1(\lambda)$, rather than the matrix size. For a full independent matrix of size $n\ge2$, the cycle-count variable in
an alpha-permanent has a forced factor $U$ and an irreducible residual of
degree $n-1$ with group $S_{n-1}$ over every field. At $n=1$, the residual is a unit. The proof distinguishes
this parameter from the spectral variable and covers all directed supports.

### 6. Orthogonal levels and modular group determinants

The ternary orthogonal proof derives the Kemper–Mattig polynomial as the orbit
product of the nonzero isotropic linear forms on the rational quadric
$x_1^2-x_2^2+x_3^2=s$. For odd $q$ and every fixed $s$, including zero, with the other two parameters
independent, its exact groups
are $\mathrm O_3(q)$ in degree $q^2-1$ and $\mathrm{PGL}_2(q)$ in degree
$q+1$. Both constant fields are $k\mathbb F_q$. At $s=0$, preservation of
the second invariant excludes extra similitudes. At the zero orbit-product
boundary with $s\ne0$ the residual groups become affine, and the vector equation can
acquire $\sqrt{s}$ while its projective quotient does not. The chapter also
classifies the inseparable zero corner completely.

For every finite group $G$ and every field $k$, let $S_i$ be the absolute
simple modules, $d_i=\dim S_i$, and $m_i$ their regular-module multiplicities.
The group-algebra radical filtration proves

$$
 \Theta_G=\prod_i\Phi_i^{m_i},\qquad
 D_G(T)=\prod_iP_i(T)^{m_i},\qquad m_i=\dim Q_i,
$$

where $Q_i$ is the projective cover. The factors are absolutely irreducible
over $C=k(\operatorname{tr}(g\mid S_i):g,i)$. Over $k$ the irreducible
factors are exactly the Galois-orbit products. The joint exact groups are

$$
 \prod_iS_{d_i},\qquad
 \left(\prod_iS_{d_i}\right)\rtimes\operatorname{Gal}(C/k).
$$

Trace functions on separate matrix blocks are linearly independent even when
the characteristic divides a module dimension. Their generic linear forms
recover precisely $C$. Descent from the prime-field group algebra handles
imperfect fields. Both whole polynomials are irreducible exactly for the
trivial group; the principal conclusion is their complete factorization and
exact joint splitting field. Frobenius and Dickson remain explicit historical
predecessors.

### 7. Weyl folding in inseparable characteristic

For rank $r$, characteristic $p$, and $m=p^eh$ with $p\nmid h$, the norm of
the generic linear form satisfies

$$
 \overline{\mathcal P}_{W,m}(X;\mathbf c,\mathbf b)
 =\mathcal P_{W,h}(X^{p^e};\mathbf c,\mathbf b^{p^e})^{p^{e(r-1)}}.
$$

The displayed base factor is geometrically irreducible of degree $p^eh^r$,
with inseparability degree $p^e$. Its distinct-root automorphism groups and
constants equal those for index $h$. The proof combines the torus-fibre
length $p^{er}$, the necessary Frobenius twist of the auxiliary coefficients,
and a nonzero coordinate derivative excluding a further $p$th power.
The splitting field adjoins the unique $p^e$th roots of all separable roots.
The stronger explicit pure splitting-degree formulas are stated separately
for the type A/C traces.

## Source comparisons and exact boundaries

Primary sources read include:

- Kemper–Mattig, *Generic Polynomials with Few Parameters*, JSC 30 (2000),
  843–857, §2.2, Theorem 12, Propositions 14–16,
  [DOI 10.1006/jsco.1999.0385](https://doi.org/10.1006/jsco.1999.0385).
- Pop, *The Oort Conjecture on lifting covers of curves*, Annals 180 (2014),
  285–322, §2.B, Fact 2.1,
  [DOI 10.4007/annals.2014.180.1.6](https://doi.org/10.4007/annals.2014.180.1.6).
- Bassa–Menares, *The R-transform as power map and its generalisations to
  higher degree*, [arXiv:1909.02608](https://arxiv.org/abs/1909.02608), and
  Ding–Zieve, *Low-degree permutation rational functions over finite fields*,
  [arXiv:2010.15657](https://arxiv.org/abs/2010.15657), Definition 3.1 and Lemma 3.2.
- Ugolini, *On an iterated construction of irreducible polynomials over finite
  fields of even characteristic by Kyuregyan*, Czech. Math. J. 66 (2016),
  243–250, [DOI 10.1007/s10587-016-0253-2](https://doi.org/10.1007/s10587-016-0253-2),
  for the historical Q-transform statements and trace conventions.
- Bowman, *Iterated monodromy groups of Chebyshev-like maps on C^n*, GGD 15
  (2021), 639–653, [DOI 10.4171/GGD/609](https://doi.org/10.4171/GGD/609),
  Definition 1.5 and Theorem 4.1. The notes additionally prove the finite
  arithmetic constant-field quotient and characteristic-dependent factors.
- Damianou–Evripidou, *Characteristic and Coxeter polynomials for affine Lie
  algebras*, [arXiv:1409.3956v1](https://arxiv.org/abs/1409.3956v1), Table 2 and
  §§5–7. The extra printed exponent on $\Phi_4$ in the $E_7^{(1)}$ row is
  corrected only for the inspected version: direct matrix multiplication gives
  $\Phi_1^2\Phi_2^2\Phi_3\Phi_4$, of degree eight.
- Jing–Misra, *Vertex Operators for Twisted Quantum Affine Algebras*, §2,
  [arXiv:q-alg/9701034](https://arxiv.org/abs/q-alg/9701034), and Kojima,
  *Quadratic Relations of the Deformed W-Algebra for the Twisted Affine Lie Algebra*,
  SIGMA 18 (2022), 072, §2.2, [DOI 10.3842/SIGMA.2022.072](https://doi.org/10.3842/SIGMA.2022.072):
  the explicit twisted Cartan matrices used in the matching-determinant proof.
- Conrad, *The Origin of Representation Theory*, L’Enseignement Mathématique
  44 (1998), 361–392, Sections 5–6, [author manuscript](https://kconrad.math.uconn.edu/articles/groupdet.pdf):
  Frobenius’s 1896 factorization, Dickson’s 1907 modular theory, and the composition-series argument.
  The all-field constants are established in the supplied proof.
- Stanley, *Two Poset Polytopes*, DCG 1 (1986), 9–23, Corollary 1.3,
  [DOI 10.1007/BF02187680](https://doi.org/10.1007/BF02187680).
- Stembridge, *Some Conjectures for Immanants*, CJM 44 (1992), 1079–1099,
  Proposition 1.1 and §§1.1–1.3,
  [DOI 10.4153/CJM-1992-066-1](https://doi.org/10.4153/CJM-1992-066-1).
- Bohn–Cameron–Müller, *Galois groups of multivariate Tutte polynomials*,
  J. Algebraic Combin. 36 (2012), 223–230,
  [DOI 10.1007/s10801-011-0332-2](https://doi.org/10.1007/s10801-011-0332-2),
  the explicit connected-minor and specialization predecessor for the matroid
  argument in a different polynomial variable.

Historical references not inspected in their original form are identified
through the inspected modern sources. Every proof note has its own source list
and states which inputs are classical and which deductions are supplied there.

Generic independent coefficients, matrix entries and activities are part of
the theorems. Equal weights, integer specializations, constrained physical
matrices, arbitrary central immanants in positive characteristic, and other
unlisted root-system trace coordinates do not inherit these conclusions.
The inseparable sections use automorphism groups and explicitly identify the
maximal separable subextension; they do not call an inseparable extension Galois.

## Verification and publication repair

The [nine exact verification suites](../../scripts/classical_omissions/README.md)
replay symbolic identities, finite group actions and the enumerated finite
examples. Separate mathematical readings checked the full proofs, including
wild inertia, the matroid infinity divisor, monomial-immanant spectral degree,
Witt-coordinate primitivity, and signed Frobenius. These are research proofs,
not Lean formalizations or a claim of external peer review.

The preceding publication run failed after its exact calculations because
`verify_rational_torus_thue_audit.py` attempted to write a JSON report to a
machine-specific scratch path. The redundant write is removed; its JSON output
is still captured by the existing runner. All seven preceding suites now pass.
No mathematical check or deployment gate was removed. The new runner executes
each of its nine suites in an isolated temporary directory to check portability.

Required commands:

```sh
npm run build
npm run check
node --max-old-space-size=5120 --test --test-concurrency=1 scripts/*.test.mjs
python scripts/omitted_families/run_checks.py
python scripts/classical_omissions/run_checks.py
```

The build and all proof inputs remain in GitHub; the website publishes rendered
pages under the existing stable URL. The work acknowledges the support of the
Morningside Center of Mathematics, Chinese Academy of Sciences.
