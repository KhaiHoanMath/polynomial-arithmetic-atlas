---
title: "Complete irreducibility in selected polynomial families"
subtitle: "Necklace derivatives, factorial sections, critical-value discriminants, and Newman residuals"
date: "11 December 2026"
fontsize: 11pt
geometry: margin=1in
colorlinks: true
toc: true
toc-depth: 2
header-includes:
  - \usepackage{xurl}
  - \usepackage{amsmath,amssymb,mathtools}
  - \newcommand{\Disc}{\operatorname{Disc}}
  - \newcommand{\Res}{\operatorname{Res}}
  - \newcommand{\rad}{\operatorname{rad}}
---

# Results and their relation to the Atlas

This report gives complete proofs for the parameter families stated below.
Every irreducibility assertion is over \(\mathbb Q\), unless a different
field is displayed. A polynomial is **strongly irreducible** if
\(f(X^u)\) is irreducible for every positive integer \(u\).
Multiplication by a nonzero rational constant is immaterial.

The principal whole-entry result concerns the
[necklace derivative residual](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-necklace-derivative-residual).
The current Atlas labels its uniform irreducibility assertion as claimed
in a supplied manuscript. The proof here establishes the assertion for
every parameter, and also proves weighted and signed extensions.
The prior manuscript attribution is retained: an independent proof does
not establish historical priority.

## Four complete conclusions

**1. Necklace derivative residuals.** Put
\[
P_n(X)=\sum_{d\mid n}\mu(d)X^{n/d}.
\]
For every squarefree \(m>1\) and every \(u\ge1\),
\[
P_m'(X^u)\quad\text{is irreducible.}
\]
Thus, if \(m=\rad(n)\) and \(u=n/m\), the complete derivative
factorization is
\[
P_n'(X)=uX^{u-1}P_m'(X^u).
\]
The nonzero residual is a single irreducible factor for every \(n>1\).

**2. Every factorial multisection in every natural residue class.**
Let \(d\ge2\), \(0\le r\le d\), \(m,u\ge1\), and let
\(b_0,\ldots,b_m\) be integers with \(|b_0|=|b_m|=1\). Then
\[
\boxed{\sum_{j=0}^{m}\frac{b_jX^{uj}}{(dj+r)!}
\text{ is irreducible.}}
\]
Every middle coefficient is arbitrary, including zero. There are no
exceptional degrees, signs, or power substitutions. Thus the theorem
includes every natural residue \(0\le r<d\), and also the endpoint
\(r=d\). It gives complete irreducibility of the integer-parameter
Mittag--Leffler sections in this range.

For the Atlas's
[cubic-step exponential entry](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-cubic-step-exponential-residuals),
the theorem removes the folded-degree congruence condition from the
irreducibility assertion, covers all residues \(r=0,1,2,3\), and
permits arbitrary integer middle coefficients. Its assertion concerns
irreducibility; the Galois-group conclusions in that entry retain their
own stated hypotheses.

**3. Necklace level-discriminants.** For every squarefree \(m>1\),
\[
\Delta_m(T)=\Disc_X(P_m(X)-T)
\]
is irreducible of degree \(m-1\). More precisely, if \(P_m'(\alpha)=0\),
then
\[
\mathbb Q(P_m(\alpha))=\mathbb Q(\alpha).
\]
The critical values are distinct. An explicit formula gives the complete
factorization of \(\Delta_n\) for every nonsquarefree \(n\) as well.

**4. Newman pentanomials with symmetric outer exponents.** Let
\[
P(X)=1+X^a+X^b+X^{N-a}+X^N,
\qquad 0<a<b<N-a,\quad N\ne2b.
\]
Its noncyclotomic residual is strongly irreducible for every admissible
triple. All cyclotomic factors and their multiplicities are given by
explicit divisibility conditions. In the particularly simple family
\[
1+X^m+X^{2m}+X^{(b-1)m}+X^{bm},\qquad b\ge5,\ m\ge1,
\]
the whole polynomial is irreducible exactly when \(b\not\equiv4\pmod5\).
When \(b\equiv4\pmod5\), division by \(\Phi_5(X^m)\) leaves a single
irreducible factor. This assertion extends a family already proved in
the Atlas. Its irreducibility is also covered by earlier work of
Filaseta and Solan; the elementary proof and explicit factor description
are supplied here in full.

## Further complete extensions

For every integer \(t\ge1\), the weighted theorem proves strong
irreducibility of
\[
\sum_{I\subseteq\{1,\ldots,t\}}
(-1)^{t-|I|}\Bigl(\prod_{i\in I}a_i\Bigr)
X^{u(\prod_{i\in I}q_i-1)}
\]
for every \(u\ge1\), when the \(q_i\ge2\) are pairwise coprime and
the \(|a_i|\ge2\) are pairwise coprime squarefree integers. The signs
of the \(a_i\) are unrestricted. A further valuation condition allows
nonsquarefree weights.

For an arbitrary signed divisor sum
\[
f(X)=\sum_{d\mid m}\epsilon_dX^d,
\quad m>1\text{ squarefree},\quad
\epsilon_d\in\{-1,0,1\},\quad \epsilon_1,\epsilon_m=\pm1,
\]
the derivative has exactly one noncyclotomic irreducible factor, and
that factor is strongly irreducible. All its other factors are distinct
cyclotomic polynomials. A finite formula in Ramanujan sums identifies
every one of them for every coefficient choice.

The denominator-step-one boundary has its own complete classification.
For \(n\ge1\), \(a_0=1\), \(a_n=\pm1\), and
\(a_j\in\{-1,0,1\}\), the polynomial
\[
f(X)=\sum_{j=0}^n\frac{a_jX^j}{(j+1)!}
\]
is strongly irreducible except for exactly
\[
1-\frac{X^2}{6}\pm\frac{X^3}{24}.
\]
For every \(u\ge1\), their complete factorizations are
\[
1-\frac{X^{2u}}6+\epsilon\frac{X^{3u}}{24}
=\frac{(\epsilon X^u+2)(X^{2u}-6\epsilon X^u+12)}{24},
\qquad\epsilon=\pm1,
\]
and both displayed factors are irreducible. In particular, for every
finite \(S\subseteq\mathbb Z_{\ge0}\) containing 0 and at least one
positive integer, and all \(d,u\ge1\),
\[
\sum_{j\in S}\frac{X^{uj}}{(dj+1)!}
\]
is irreducible, without exceptions.

Further chapters give the complete five-valued coefficient classification
at denominator step one, the zeroth factorial theorem, irreducible
critical-value cores for arbitrary full divisor-sign patterns, and an
alternative proof of the generic necklace-level groups already recorded
in the Atlas. The full divisor-sign family also has generic arithmetic
and geometric group \(S_m\), even when its cyclotomic critical values
coincide. Every auxiliary result states its exact parameter range.

## Proof inputs and attribution

The necklace and weighted arguments use Dimitrov's proved quantitative
Schinzel--Zassenhaus theorem. The principal factorial argument uses
Faulkner's binomial prime-divisor theorem and Nagura's prime-interval
theorem; the denominator-step-one classification uses Hanson's
refinement of Sylvester--Schur. Their precise statements are recorded
before use. The separate arbitrary-shift factorial-norm corollary uses
the Erdős--Selfridge theorem on products of consecutive integers.
The remaining specialized arguments are
proved in the report using valuations, norms, cyclotomic traces,
coefficient identities, and standard field and monodromy theory.

The parameter ranges of the earlier Atlas entries and the primary
literature are distinguished in the source audit at the end. The
necklace statement covers the entire derivative-residual entry. The
factorial theorem and the explicitly defined Newman family are complete
over all parameters in their displayed definitions. Historical priority
is separate from mathematical completeness and is not asserted here.

All finite calculations used for verification are exact. The main
proofs do not depend on a numerical root plot, an unverified cutoff, or
an exhaustive computer factorization. Section, equation, and theorem
numbers are local to the named chapters.


\clearpage

# Strong irreducibility of every necklace derivative residual

## Status and scope

This note gives a complete proof for every parameter in the Atlas entry
“Necklace, derivative residual.” It also proves a broader weighted family.
The Atlas already attributes the all-parameter assertion to a supplied
manuscript. The present argument is an independent proof; no first-in-the-
literature priority claim is made.

The only deep external ingredient is Dimitrov’s proved Schinzel–Zassenhaus
bound:

> If a nonzero algebraic integer \(\alpha\) of degree \(d\) is not a root
> of unity, then its house satisfies
> \[
> \max_{\sigma}|\sigma(\alpha)|\ge 2^{1/(4d)}.
> \tag{SZ}
> \]

Primary source: V. Dimitrov, *A proof of the Schinzel–Zassenhaus conjecture
on polynomials*, arXiv:1912.12545, Theorem 1;
https://arxiv.org/abs/1912.12545 . The Annals of Mathematics acceptance
record is https://annals.math.princeton.edu/articles/22975 .
The primary theorem is stated in degree greater than one. In degree one,
the displayed extension follows immediately because a nonzero integer
other than \(\pm1\) has absolute value at least two. In the main proof,
degree-one monic factors are excluded before this theorem is applied.

All other ingredients are proved below, using elementary valuation and
cyclotomic-trace arguments. The argument is uniform: it leaves no unverified
finite range, prime support, or power-substitution exponent.

## 1. The exact necklace statement

Use the integral normalization
\[
P_n(X)=\sum_{d\mid n}\mu(d)X^{n/d}=nM_n(X).
\]
For every squarefree integer \(m>1\), define
\[
D_m(X)=P_m'(X)
=\sum_{d\mid m}\mu(d)\frac md X^{m/d-1}.
\tag{1.1}
\]

**Theorem 1.** For every squarefree \(m>1\) and every integer \(u\ge1\),
\[
\boxed{D_m(X^u)\text{ is irreducible over }\mathbb Q.}
\tag{1.2}
\]

If \(n>1\), \(m=\operatorname{rad}(n)\), and \(u=n/m\), then
\[
P_n(X)=P_m(X^u),\qquad
P_n'(X)=uX^{u-1}D_m(X^u).
\tag{1.3}
\]
Consequently (1.3) is the complete factorization of the derivative over
\(\mathbb Q\), up to a nonzero rational scalar: the zero root has
multiplicity \(u-1\), and the remaining degree-\(n-u\) factor is
irreducible. This includes every positive integer \(n>1\), without an
exception. When \(n=1\), the derivative is the unit \(1\).

The degree-one case \(m=2,u=1\) is included. More generally, the prime
case is \(D_p(X^u)=pX^{u(p-1)}-1\), whose reciprocal is Eisenstein at
\(p\). The uniform argument below includes these cases too.

## 2. A general weighted family

Let \(t\ge1\), let \(q_1,\ldots,q_t\ge2\) be pairwise coprime integers,
and let
\(a_1,\ldots,a_t\ge2\) be pairwise coprime squarefree integers.
Put
\[
M=\prod_{i=1}^tq_i,\qquad A_0=\prod_{i=1}^ta_i.
\]
For a subset \(I\subseteq\{1,\ldots,t\}\), write
\(q_I=\prod_{i\in I}q_i\) and \(a_I=\prod_{i\in I}a_i\), with empty
products equal to one. Define
\[
F(X)=\sum_{I\subseteq\{1,\ldots,t\}}
 (-1)^{t-|I|}a_I X^{q_I-1}.
\tag{2.1}
\]
Its leading coefficient is \(A_0\), its constant coefficient is
\((-1)^t\), and its degree is \(M-1\).

**Theorem 2.** For all such data and every integer \(u\ge1\),
\[
\boxed{F(X^u)\text{ is irreducible over }\mathbb Q.}
\tag{2.2}
\]

Taking the \(q_i\) to be the distinct prime divisors of \(m\), and
setting \(a_i=q_i\), proves Theorem 1, because substituting
\(q_I=m/d\) in (2.1) recovers (1.1).

## 3. Cyclotomic trace lemmas

For an integer \(q\ge2\), let \(T_q f(X)=f(X^q)\).

**Lemma 3.1.** Let \(q\) be prime, let \(a\) be an integer with
\(|a|\ge2\), and let
\(f\in\mathbb Q[X]\) be supported on positive exponents not divisible
by \(q\). If \(\zeta\) is a root of unity and
\[
a f(\zeta^q)=f(\zeta),
\tag{3.1}
\]
then \(f(\zeta)=0\).

**Proof.** Let \(h\) be the order of \(\zeta\).

If \(q\nmid h\), the map \(\sigma_q(\zeta)=\zeta^q\) is an
automorphism of \(\mathbb Q(\zeta)\) of some finite order \(e\).
Writing \(v=f(\zeta)\), (3.1) says \(v=a\sigma_q(v)\).
Iteration gives \(v=a^ev\), so \(v=0\), since \(|a|^e>1\).

Suppose \(q^2\mid h\). The extension
\(\mathbb Q(\zeta)/\mathbb Q(\zeta^q)\) has degree \(q\), and
\[
\operatorname{Tr}_{\mathbb Q(\zeta)/\mathbb Q(\zeta^q)}(\zeta^j)=0
\quad\text{whenever }q\nmid j.
\]
Taking the relative trace of (3.1) gives
\(0=qa f(\zeta^q)\). Equation (3.1) now gives \(f(\zeta)=0\).

Finally suppose \(q\mid h\) and \(q^2\nmid h\). Write
\(h=qv\), with \((q,v)=1\), and uniquely write
\(\zeta=\eta\xi\), where \(\eta\) has order \(v\) and \(\xi\)
has order \(q\). The extension
\(\mathbb Q(\eta,\xi)/\mathbb Q(\eta)\) has degree \(q-1\).
Because every exponent of \(f\) is coprime to \(q\),
\[
\operatorname{Tr}(f(\eta\xi))=-f(\eta).
\]
Since \(\zeta^q=\eta^q\), tracing (3.1) therefore gives
\[
-f(\eta)=a(q-1)f(\eta^q).
\]
The map \(\sigma_q(\eta)=\eta^q\) is a finite-order automorphism
of \(\mathbb Q(\eta)\). Iterating the last equality forces
\(f(\eta)=0\), because \(|a(q-1)|\ge2\). Hence
\(f(\eta^q)=0\), and (3.1) gives \(f(\zeta)=0\).
This also handles \(q=2\): then \(\xi=-1\), the relative extension
has degree one, and the same trace formula is valid. \(\square\)

**Lemma 3.2.** Lemma 3.1 remains true when \(q\ge2\) is any integer,
provided every exponent \(j\) of \(f\) satisfies \((j,q)=1\).

**Proof.** Let \(h\) be the order of \(\zeta\). Factor
\(h=h_0h_1\), where \((h_0,q)=1\) and every prime divisor of
\(h_1\) divides \(q\). Write \(\zeta=\eta\xi\), with
\(\eta\) of order \(h_0\) and \(\xi\) of order \(h_1\).

Suppose first that \(h_1\) is not squarefree. Choose a prime
\(p\mid q\) with \(p^e\mid h\), \(e=v_p(h)\ge2\).
The extension \(\mathbb Q(\zeta)/\mathbb Q(\zeta^p)\) has degree
\(p\). For every exponent \(j\) of \(f\), its \(p\) conjugates
are a common nonzero multiple of all \(p\)-th roots of unity,
because \(p\nmid j\). Thus their sum is zero. Since \(p\mid q\),
one has \(\mathbb Q(\zeta^q)\subseteq\mathbb Q(\zeta^p)\).
Trace transitivity gives
\[
\operatorname{Tr}_{\mathbb Q(\zeta)/\mathbb Q(\zeta^q)}
   (\zeta^j)=0.
\]
Tracing \(f(\zeta)=a f(\zeta^q)\) gives
\(0=a[\mathbb Q(\zeta):\mathbb Q(\zeta^q)]f(\zeta^q)\),
and hence \(f(\zeta)=0\). The prime \(p=2,e=2\) is included:
the trace from \(\mathbb Q(i)\) to \(\mathbb Q\) is zero on
\(\pm i\).

If \(h_1\) is squarefree, then \(\xi^q=1\), while
\(\eta\mapsto\eta^q\) is a finite-order automorphism of
\(\mathbb Q(\eta)\). Relative trace gives
\[
\operatorname{Tr}_{\mathbb Q(\zeta)/\mathbb Q(\eta)}f(\zeta)
=\mu(h_1)f(\eta),
\]
because the trace of each primitive \(h_1\)-th root is
\(\mu(h_1)\). The extension has degree \(\varphi(h_1)\), so
\[
\mu(h_1)f(\eta)=a\varphi(h_1)f(\eta^q).
\]
Here \(\mu(h_1)=\pm1\), and the multiplier on the right has
absolute value at least two. Iterating the finite-order automorphism
forces \(f(\eta)=0\), hence \(f(\zeta^q)=0\) and
\(f(\zeta)=0\). This includes \(h_1=1\) and \(h_1=2\),
with their usual values of \(\mu\) and \(\varphi\).
\(\square\)

**Corollary 3.3.** The polynomial \(F\) in (2.1) has no root of unity.
The same is true of \(F(X^u)\) for every \(u\ge1\).

**Proof.** Put
\[
J(X)=XF(X)=\prod_{i=1}^t(a_iT_{q_i}-1)X.
\tag{3.2}
\]
The operators commute. If \(J(\zeta)=0\), choose any index \(i\)
and remove its operator. The resulting polynomial is supported on
products of the other \(q_j\), hence on exponents coprime to
\(q_i\). Lemma 3.2 shows that this smaller operator product also
vanishes at \(\zeta\). Repeat until the product is empty. The
conclusion is \(\zeta=0\), a contradiction.

If \(F(\zeta^u)=0\) for a root of unity \(\zeta\), then
\(\zeta^u\) is a forbidden root of unity of \(F\). \(\square\)

## 4. Local valuations force almost the entire degree into one factor

Set \(G(X)=F(X^u)\), of degree \(N=u(M-1)\). Its constant coefficient
is \(\pm1\), so every primitive integral factor has constant
coefficient \(\pm1\). Its leading coefficient \(A_0\) is squarefree.
Normalize all primitive irreducible integral factors to have positive
leading coefficient, placing any sign in the overall unit.

Fix an index \(i\), and choose a prime \(\ell\mid a_i\). Pairwise
coprimality and squarefreeness imply
\[
v_\ell(a_I)=
\begin{cases}1,&i\in I,\\0,&i\notin I.\end{cases}
\]
The rightmost coefficient which is an \(\ell\)-adic unit occurs at
\[
X^{u(M/q_i-1)}.
\]
All nonzero coefficients to its right have valuation one, including the
leading coefficient. Put
\[
d_i=u(M/q_i-1),\qquad N=u(M-1),
\tag{4.1}
\]
and
\[
L_i=N-d_i=uM(1-1/q_i).
\tag{4.2}
\]
For a root \(\alpha\), let \(v=v_\ell(\alpha)\). One cannot have
\(v>0\), because the constant term would then have uniquely
smallest valuation in \(G(\alpha)\). If \(v<0\), the unique
smallest-valuation term among coefficients of valuation zero is the
term of exponent \(d_i\), with value \(d_iv\). The unique
smallest-valuation term among coefficients of valuation one is the
leading term, with value \(1+Nv\). Cancellation requires these
two valuations to be equal. Thus
\[
v_\ell(\alpha)\in\{0,-1/L_i\}.
\]
The product of all roots has valuation \(-1\), because the constant
coefficient is a unit and the leading coefficient has valuation one.
Consequently precisely \(L_i\) roots, with multiplicity, have
valuation \(-1/L_i\), and the others have valuation zero. This is
also the direct description of the final Newton edge from
\((d_i,0)\) to \((N,1)\), but no general Newton-polygon theorem
is needed for the argument.

Let \(H\in\mathbb Z[X]\) be a primitive rational factor whose
leading coefficient is divisible by \(\ell\). Because the leading
coefficient of \(G\) is squarefree, the leading coefficient of \(H\)
has \(\ell\)-valuation one. Its constant coefficient is a unit.
The product of its roots therefore has valuation \(-1\). As the
available root valuations are only \(0\) and \(-1/L_i\), it follows
that \(H\) contains exactly \(L_i\) roots of the latter kind. In
particular,
\[
\deg H\ge L_i\ge uM/2>N/2.
\tag{4.3}
\]
No separability assumption is needed for this degree count.

Every nonmonic irreducible rational factor has a prime divisor of
its integral leading coefficient, and every such prime divides one
of the \(a_i\). Thus (4.3) shows that there can be at most one
nonmonic irreducible factor. There is at least one, because the
leading coefficient of \(G\) is \(A_0>1\).

Let \(Q=\max_i q_i\). The unique nonmonic factor contains every
prime divisor of \(A_0\) in its leading coefficient. Applying (4.3)
at the index with \(q_i=Q\), its degree is at least
\(uM(1-1/Q)\). Therefore, if \(G\) is reducible, it has a monic
irreducible factor of positive degree \(d\) satisfying
\[
\boxed{d\le u(M/Q-1)<uM/Q.}
\tag{4.4}
\]
When \(t=1\), the left bound is zero and already proves
irreducibility. We may henceforth suppose such a positive-degree
monic factor exists, which automatically implies \(t\ge2\).

## 5. A uniform product estimate

**Lemma 5.1.** If \(p\) is prime, then
\[
\prod_{\ell\le p,\ \ell\text{ prime}}(1+1/\ell)-1
<2^{p/8}.
\tag{5.1}
\]

**Proof.** At \(p=2,3,5,7\), the left sides are respectively
\[
\frac12,\quad1,\quad\frac75,\quad\frac{61}{35}.
\]
The first two cases are immediate. For \(p=5\), use
\(7/5<\sqrt2<2^{5/8}\). For \(p=7\), use
\[
61/35<7/4<2^{7/8},
\]
where the final inequality follows from
\(7^8=5\,764\,801<8\,388\,608=2^{23}\).

Suppose (5.1) holds at a prime \(p\ge7\), and let \(q\) be the next
prime. Then \(q\ge p+2\) and \(q\ge11\). Put \(t=2^{p/8}\ge1\).
Writing \(B_p=\prod_{\ell\le p,\ \ell\text{ prime}}(1+1/\ell)\),
\[
\begin{aligned}
B_q
&=B_p(1+1/q)\\
&<(1+t)(1+1/q)\\
&\le1+t(1+2/11)\\
&<1+t2^{1/4}\\
&\le1+2^{q/8}.
\end{aligned}
\]
The strict penultimate inequality follows from
\(13^4=28\,561<29\,282=2\cdot11^4\).
This completes the induction. \(\square\)

Set
\[
B=\prod_{i=1}^t(1+1/a_i)-1.
\tag{5.2}
\]
Choose one prime divisor \(\ell_i\mid a_i\) for each \(i\). These
primes are distinct by pairwise coprimality. If \(p_t\) is the
\(t\)-th prime, ordering the \(\ell_i\) gives
\[
\prod_i(1+1/a_i)
\le\prod_i(1+1/\ell_i)
\le\prod_{\ell\le p_t}(1+1/\ell).
\]
Choosing one prime divisor of each pairwise coprime integer \(q_i\)
gives \(t\) distinct primes at most \(Q\); hence \(Q\ge p_t\).
Lemma 5.1 therefore gives
\[
\boxed{B<2^{Q/8}.}
\tag{5.3}
\]

## 6. Complex size and the contradiction

Suppose that \(G\) has a monic irreducible factor of degree \(d>0\),
and let \(\alpha\) be one of its roots. Its constant coefficient is
\(\pm1\), so \(\alpha\ne0\). By Corollary 3.3, \(\alpha\) is not
a root of unity. A degree-one monic factor would have root \(\pm1\),
so necessarily \(d\ge2\). The external theorem (SZ) supplies a conjugate
\(\beta\) satisfying
\[
R:=|\beta|\ge2^{1/(4d)}>1.
\tag{6.1}
\]
Every conjugate is still a root of \(G\).

Let \(q_0=\min_iq_i\). The largest exponent of a nonleading term
of \(G\) is \(u(M/q_0-1)\). The sum of the absolute values of all
nonleading coefficients is
\[
\prod_i(a_i+1)-A_0=A_0B.
\]
Because \(R>1\), evaluating \(G(\beta)=0\) and taking absolute
values gives
\[
A_0R^{u(M-1)}
\le A_0B R^{u(M/q_0-1)}.
\]
Thus
\[
R^{uM(1-1/q_0)}\le B.
\tag{6.2}
\]
If \(B\le1\), this already contradicts \(R>1\). Otherwise, since
\(q_0\ge2\), (5.3) and (6.2) give
\[
\log R
\le\frac{\log B}{uM(1-1/q_0)}
\le\frac{2\log B}{uM}
<\frac{Q\log2}{4uM}.
\tag{6.3}
\]
But (4.4) and (6.1) give
\[
\log R\ge\frac{\log2}{4d}
>\frac{Q\log2}{4uM},
\tag{6.4}
\]
a contradiction. Therefore no monic irreducible factor exists.
There is only one nonmonic irreducible factor, so \(G\) itself is
irreducible. This proves Theorem 2 and hence Theorem 1. \(\square\)

### Signed weights

**Corollary 6.1.** Theorem 2 also holds for arbitrary signed integer
weights \(a_i\) satisfying \(|a_i|\ge2\), with the integers
\(|a_i|\) squarefree and pairwise coprime.

Indeed Lemma 3.1 already permits signed multipliers. The local
argument uses only valuations of the coefficients, which are unchanged
by signs. In the size estimates replace \(A_0\) by
\(\prod_i|a_i|\) and \(B\) by
\(\prod_i(1+1/|a_i|)-1\). Every displayed bound is unchanged.
The same contradiction proves the corollary. \(\square\)

## 7. Why a simpler unit-disk argument is insufficient

The proof does not assert that all complex roots lie inside the unit
disk. That assertion is false, already for \(P'_{210}\). An exact
Schur reduction certifies failure of strict disk stability, and the
polynomial is coprime to its reciprocal, so at least one root lies
strictly outside. The file `derivative_disk_check.py` records this
check. Numerical roots suggest a largest modulus of approximately
\(1.0008619901\), but this numerical value is not used in any proof.

For completeness, the exact reduction has a short justification. Let
\(f\in\mathbb R[X]\) have degree \(n\ge1\), leading coefficient
\(a\), constant coefficient \(b\), and reciprocal
\(f^*(X)=X^n f(1/X)\). If \(|b|<|a|\), put
\[
g(X)=\frac{a f(X)-b f^*(X)}{X}.
\]
The numerator has zero constant coefficient and leading coefficient
\(a^2-b^2\), so \(g\) has degree \(n-1\). On the unit circle,
\(|f|=|f^*|\). If all roots of \(f\) lie strictly inside it,
Rouché's theorem applied to \(af-bf^*\) shows that all roots of
\(Xg\), and hence of \(g\), do too. Conversely,
\[
(a^2-b^2)f=aXg+b g^*,
\qquad g^*(X)=X^{n-1}g(1/X).
\]
If \(g\) has all its roots strictly inside, then
\(|b g^*|<|aXg|\) on the unit circle; another application of
Rouché's theorem gives the same conclusion for \(f\). If instead
\(|b|\ge|a|\), the product of the root moduli equals
\(|b/a|\ge1\), which excludes strict stability. Iterating this
criterion gives the exact rational-arithmetic test used in the file;
removing a nonzero scalar at any stage does not change its conclusion.
Finally, a unit-circle root of a real polynomial is also a root of its
reciprocal. Thus the independently computed reciprocal gcd equal to one
excludes the boundary, turning failure of strict stability into the
claimed existence of a root strictly outside the disk.

The essential argument is more precise: local valuations constrain a
possible monic factor to such a small degree that Dimitrov’s lower
bound for its house exceeds the upper bound for every root of the
original polynomial. The cyclotomic trace lemma removes exactly the
exception to Dimitrov’s lower bound.

## 8. Dependency and attribution record

1. The necklace normalization and the radical identity (1.3) are
   immediate from the Möbius formula.
2. The root-of-unity exclusion, the weighted generalization, and the
   uniform prime-product inequality are proved in full in this note.
3. The local root valuations follow from the elementary fact that a
   vanishing nonarchimedean sum cannot have a uniquely smallest
   term valuation. The complete valuation argument is displayed.
4. Dimitrov’s theorem (SZ) is an external proved theorem, not an
   assumption or conjecture.
5. No finite irreducibility computation is needed to cover the
   parameter range. The optional computations check formulas and
   guard against incorrect auxiliary assertions.
6. The Atlas already reports the all-parameter necklace-derivative
   statement as a manuscript claim. This note supplies an independent
   complete argument, and makes no assertion of priority over that
   manuscript or other literature not located in this search.


\clearpage

# Critical values and discriminants of necklace polynomials

This note is a consequence of the complete derivative theorem proved in
the necklace derivative chapter. It contains complete results, without
a degree cutoff or unverified finite range. No assertion of priority is
made.

Write
\[
P_n(X)=\sum_{d\mid n}\mu(d)X^{n/d}.
\]
The preceding theorem states that for squarefree \(m>1\) and every
\(u\ge1\), the polynomial \(P_m'(X^u)\) is irreducible over
\(\mathbb Q\).

## 1. Every nonzero necklace root is simple

**Proposition 1.** For squarefree \(m>1\), the polynomial \(P_m\)
is squarefree. For arbitrary \(n>1\), put
\(m=\operatorname{rad}(n)\) and \(u=n/m\). The zero root of
\(P_n\) has multiplicity \(u\), and every nonzero root is simple.

**Proof.** The irreducible polynomial \(P_m'\) has degree \(m-1\)
and constant coefficient \(\mu(m)\ne0\). If \(P_m\) and
\(P_m'\) shared a root, irreducibility would imply
\[
P_m(X)=(X/m+b)P_m'(X)
\]
for some rational \(b\). Constant coefficients give \(b=0\).
The coefficient of \(X\) on the two sides would then give
\(\mu(m)=\mu(m)/m\), impossible. Hence \(P_m\) is squarefree.

The identity \(P_n(X)=P_m(X^u)\), together with
\(P_m'(0)=\mu(m)\ne0\), gives the remaining assertions by the
chain rule. \(\square\)

## 2. A complete rational-level separability classification

**Proposition 2.** If \(m>2\) is squarefree, then
\(P_m(X)-c\) is squarefree for every \(c\in\mathbb Q\).
For \(m=2\), its only nonsquarefree rational level is
\[
P_2(X)+1/4=(X-1/2)^2.
\]

**Proof.** A repeated root would force the irreducible polynomial
\(P_m'\) to divide \(P_m-c\), so
\[
P_m(X)-c=(X/m+b)P_m'(X).
\tag{2.1}
\]
For \(m>2\), the coefficient of \(X^{m-1}\) in \(P_m\) is zero,
because \(m-1\) is not a divisor of \(m\). The coefficient of
\(X^{m-2}\) in \(P_m'\) is consequently also zero. Comparing
\(X^{m-1}\) in (2.1) gives \(b=0\), and comparing \(X\) gives
the same impossible equality \(\mu(m)=\mu(m)/m\).
For \(m=2\), direct completion of the square proves the statement.
\(\square\)

For arbitrary \(n>1\), the chain rule now gives the following exact
classification. Write \(n=mu\) as above.

* If \(m>2\), the polynomial \(P_n-c\) is squarefree except when
  \(c=0\) and \(u>1\). At that level, only the zero root is repeated,
  with multiplicity \(u\).
* If \(m=2\), there is the additional exceptional level
  \(c=-1/4\), at which
  \[
  P_n(X)+1/4=(X^u-1/2)^2.
  \]
  Its \(u\) distinct roots all have multiplicity two.

Thus every nonzero integral level \(P_n-c\), \(c\in\mathbb Z\setminus
\{0\}\), is squarefree, for every \(n\ge1\). This is a separability
statement; it does not assert irreducibility of every integral level.

## 3. Critical values generate the full critical-point field

**Theorem 3.** Let \(m>1\) be squarefree. If \(\alpha\) is a root of
\(P_m'\), then
\[
\boxed{\mathbb Q(P_m(\alpha))=\mathbb Q(\alpha).}
\tag{3.1}
\]
In particular, the \(m-1\) critical points of \(P_m\) are simple,
and their critical values are pairwise distinct.

**Proof.** Put
\[
N=m-1,\qquad h=\gcd_{p\mid m}(p-1).
\tag{3.2}
\]
Every divisor of \(m\) is congruent to one modulo \(h\). Therefore
there are integral polynomials \(R,B\) such that
\[
P_m(X)=XR(X^h),\qquad
P_m'(X)=B(X^h),\qquad B(Z)=R(Z)+hZR'(Z).
\tag{3.3}
\]
The polynomial \(B\) is irreducible over \(\mathbb Q\), because
a proper factorization would give one for \(P_m'\). Its degree is
\(N/h\).

For a critical point \(\alpha\), set
\[
z=\alpha^h,\quad K_0=\mathbb Q(z),\quad
\beta=P_m(\alpha)=\alpha R(z),\quad
w=\beta^h=zR(z)^h\in K_0.
\tag{3.4}
\]
Proposition 1 shows \(\beta\ne0\); in particular \(R(z)\ne0\).
Let
\[
c=[K_0:\mathbb Q(w)].
\tag{3.5}
\]
We prove \(c=1\) by counting negative valuations in the conjugates.

Fix a prime \(p\mid m\), and put
\[
L_p=m-m/p.
\tag{3.6}
\]
The local calculation in the derivative proof gives exactly \(L_p\)
roots \(\alpha_i\) of \(P_m'\) with
\(v_p(\alpha_i)=-1/L_p\); its other roots have valuation zero.
Each root \(z_i\) of \(B\) has exactly \(h\) distinct \(h\)-th
roots among the \(\alpha_i\), all with equal valuation. Thus
exactly \(L_p/h\) roots of \(B\) have negative valuation.
The integer \(L_p/h\) is well defined because \(h\mid p-1\).

For a negative-valuation critical point \(\alpha_i\), the leading
term \(\alpha_i^m\) of \(P_m(\alpha_i)\) has strictly smaller
valuation than every other term: all nonzero coefficients of \(P_m\)
are \(\pm1\), and every other exponent is less than \(m\).
There is therefore no cancellation at the smallest valuation, and
\[
v_p(P_m(\alpha_i))=m v_p(\alpha_i)
=-\frac{m}{L_p}=-\frac{p}{p-1}.
\tag{3.7}
\]
For a valuation-zero critical point, all terms of \(P_m(\alpha_i)\)
are integral at \(p\), so its value has nonnegative valuation.
Consequently, among the \(N/h\) images of \(w\) obtained by the
embeddings \(K_0\hookrightarrow\overline{\mathbb Q}_p\), exactly
\(L_p/h\) have negative valuation. Their valuation is precisely
\(-hp/(p-1)\).

Every embedding of \(\mathbb Q(w)\) into
\(\overline{\mathbb Q}_p\) extends to exactly \(c\) embeddings of
\(K_0\), since these number fields are separable. Hence each image
of \(w\) occurs exactly \(c\) times in that list. It follows that
\[
c\mid L_p/h\quad\text{for every }p\mid m,
\qquad c\mid N/h.
\tag{3.8}
\]

The elementary identity
\[
\gcd\bigl(m-1,\{m-m/p:p\mid m\}\bigr)
=\gcd_{p\mid m}(p-1)=h
\tag{3.9}
\]
now gives \(c=1\). To verify (3.9), the right side divides every
number on the left. Conversely, a common divisor \(g\) on the left
is coprime to \(m\), and reducing \(m-m/p\) modulo \(g\) gives
\(p\equiv1\pmod g\) for every \(p\mid m\). Thus \(g\mid h\).

Therefore \(K_0=\mathbb Q(w)\subseteq\mathbb Q(\beta)\). From
\(\alpha=\beta/R(z)\) and \(R(z)\ne0\), we obtain
\(\alpha\in\mathbb Q(\beta)\). The opposite inclusion is
immediate from the definition of \(\beta\), proving (3.1).

Since \(P_m'\) is irreducible in characteristic zero, its roots are
simple and \([\mathbb Q(\alpha):\mathbb Q]=N\). Equation (3.1)
shows that \(\beta\) also has degree \(N\). The \(N\) critical
values, counted using the \(N\) embeddings of \(\mathbb Q(\alpha)\),
are thus pairwise distinct. \(\square\)

## 4. A second complete irreducibility family

Define the level-discriminant polynomial
\[
\Delta_m(T)=\operatorname{Disc}_X(P_m(X)-T).
\tag{4.1}
\]

**Theorem 4.** For every squarefree \(m>1\), the polynomial
\(\Delta_m(T)\) is irreducible over \(\mathbb Q\) and has degree
\(m-1\).

**Proof.** The usual discriminant/resultant identity gives
\[
\Delta_m(T)
=(-1)^{m(m-1)/2}\,m^m
  \prod_{P_m'(\alpha)=0}\bigl(P_m(\alpha)-T\bigr).
\tag{4.2}
\]
By Theorem 3, the product in (4.2) is a nonzero rational multiple of
the minimal polynomial of one critical value, whose degree is \(m-1\).
This proves irreducibility. Multiplication by the displayed nonzero
rational constant does not affect irreducibility in \(\mathbb Q[T]\).
\(\square\)

For arbitrary \(n=mu>1\) with \(m=\operatorname{rad}(n)\), there is
the exact factorization
\[
\boxed{
\Delta_n(T)=
(-1)^{\binom n2+(n+1)(u-1)+u\binom m2}
u^n T^{u-1}\Delta_m(T)^u.
}
\tag{4.3}
\]
Indeed, writing \(F(X)=P_m(X^u)-T\), one has
\[
F'(X)=uX^{u-1}P_m'(X^u),
\]
\[
\operatorname{Res}(F,X)=(-1)^{n+1}T,
\]
and
\[
\operatorname{Res}(F,P_m'(X^u))
=\operatorname{Res}(P_m(Z)-T,P_m'(Z))^u.
\]
Substitution in \(\operatorname{Disc}F=(-1)^{\binom n2}
\operatorname{Res}(F,F')\) proves (4.3).

Proposition 1 gives \(\Delta_m(0)\ne0\), so the factors \(T\)
and \(\Delta_m\) in (4.3) are distinct. Thus (4.3) is a complete
factorization, including multiplicities, for every index \(n>1\).
In particular,
\[
\boxed{\Delta_n(T)\text{ is irreducible over }\mathbb Q
\iff n>1\text{ is squarefree}.}
\]
At \(n=1\), the discriminant is the unit one.

## 5. Scope of the deductions

The irreducibility of the derivative residual is the input proved in the
companion note. The field-generation theorem, the critical-value
distinctness, and the complete level-discriminant factorization are
proved above. They do not assert irreducibility of all specialized
integral-level polynomials \(P_n(X)-c\); such an assertion is false in
general, and is not needed here.


\clearpage

# All factorial residue classes

## Theorem

Let \(d,m,u,r\) be integers with
\[
d\ge2,\qquad m,u\ge1,\qquad 0\le r\le d.
\]
Let \(b_0,\ldots,b_m\in\mathbb Z\) satisfy \(|b_0|=|b_m|=1\); the middle coefficients are arbitrary integers, including zero. Then
\[
\boxed{\displaystyle
F_{d,r,m,u}(X)=\sum_{j=0}^{m}b_j\frac{X^{uj}}{(dj+r)!}
\quad\text{is irreducible over }\mathbb Q.}
\tag{1}
\]
Thus every natural exponential residue class \(0\le r<d\) is covered, as is the next shift \(r=d\). Denominator step \(d\), exponent step \(u\), degree \(m\), signs, and all middle coefficients are unrestricted within the stated hypotheses. There are no exceptional degrees or coefficient patterns.

For example, this proves complete irreducibility of every section of the integer-parameter Mittag–Leffler series \(\sum_{j\ge0}X^j/\Gamma(dj+r+1)\), throughout \(d\ge2,0\le r\le d\), and of every power substitution of each section. It also covers arbitrary integer perturbations of all its middle coefficients while preserving unit endpoints.

The proof below is standalone, apart from the stated classical prime theorems and the usual elementary facts about algebraic integers, valuations, and field norms. No computer search or finite-degree irreducibility certificate is used.

## 1. The prime inputs

We use the following theorem of M. Faulkner. For an integer \(K\ge2\), let \(p_K\) be the least prime greater than \(2K\). If \(M\ge p_K\), then
\[
\binom{M}{K}
\]
has a prime divisor at least \(p_K\), except for
\[
(M,K)=(9,2),\ (10,3).
\tag{2}
\]
The source is M. Faulkner, *On a theorem of Sylvester and Schur*, Journal of the London Mathematical Society **41** (1966), 107–110, DOI [10.1112/jlms/s1-41.1.107](https://doi.org/10.1112/jlms/s1-41.1.107). The exact endpoint/binomial formulation above is stated in the opening paragraph of D. Hanson's primary paper, *On a theorem of Sylvester and Schur*, Canadian Mathematical Bulletin **16** (1973), 195–199, DOI [10.4153/CMB-1973-035-3](https://doi.org/10.4153/CMB-1973-035-3), [publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7A13C0E854FA6A796BC3130C05497E18/S0008439500060100a.pdf/on-a-theorem-of-sylvester-and-schur.pdf). “At least \(2K\)” and “greater than \(2K\)” define the same \(p_K\), because \(K\ge2\).

We also use the following part of J. Nagura's theorem: for every real \(x\ge8\), a prime exists strictly between \(x\) and \(3x/2\). This is the \(n=2,a_2=8\) case of the theorem on page 180 of Jitsuro Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy **28** (1952), 177–181, DOI [10.3792/pja/1195570997](https://doi.org/10.3792/pja/1195570997), [original PDF](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf).

**Short interval consequence.** For every integer \(M\ge5\), there is a prime \(q\) such that
\[
\frac{2M}{3}<q\le M.
\tag{3}
\]
For \(M\ge12\), apply Nagura with \(x=2M/3\ge8\). For \(M=5,6,7,8,9,10,11\), choose respectively \(q=5,5,5,7,7,7,11\). This proves (3) in every case. In particular, applying (3) with \(M=3K\) gives
\[
p_K\le3K\qquad(K\ge2).
\tag{4}
\]

**Prime-block lemma.** Suppose
\[
K\ge2,\qquad 0\le r\le K,\qquad M\ge2K+r.
\]
Unless \((M,K)\) is one of the two pairs in (2), the product
\[
M(M-1)\cdots(M-K+1)
\tag{5}
\]
has a prime divisor \(p>K+r\).

If \(M\ge p_K\), Faulkner gives a prime divisor \(p\ge p_K>2K\ge K+r\) of \(\binom{M}{K}\), hence of (5). If \(M<p_K\), then (4) gives \(M<3K\). For \(M\ge5\), choose \(q\) as in (3). We have
\[
q>\frac{2M}{3}>M-K,
\qquad
q>\frac{2M}{3}\ge\frac{4K+2r}{3}\ge K+r.
\]
Thus \(q\) itself occurs among the integers in (5), and it is large enough. The only possible remaining case \(M=4\) has \(K=2,r=0\), when \(p=3\) suffices. This proves the lemma.

## 2. A shifted local factor-exclusion lemma

Let
\[
f(T)=\sum_{j=0}^{n}a_j\frac{T^j}{(j+r)!},
\qquad a_j\in\mathbb Z,\quad |a_0|=|a_n|=1,
\]
where \(r\ge0\). Suppose \(1\le K\le n/2\), and suppose a prime
\[
p\ge K+r+1
\tag{6}
\]
divides
\[
(n+r)(n+r-1)\cdots(n-K+r+1).
\tag{7}
\]
Then \(f\) has no rational factor of degree \(K\).

To prove this, normalize to the monic integer polynomial
\[
G(T)=a_n(n+r)!f(T).
\]
Every coefficient of degree \(j\le n-K\) is divisible by \(p\), by (7). Hence
\[
\overline G(T)=T^{n-K+1}R(T),\qquad \deg R=K-1
\]
over \(\mathbb F_p\). A monic rational factor \(g\) of degree \(K\) is integral. If \(p\nmid g(0)\), its reduction is coprime to \(T\) and would divide \(R\), impossible by degree. Consequently
\[
p\mid g(0).
\tag{8}
\]

On the other hand, every root \(\alpha\) of \(G\) in \(\overline{\mathbb Q}_p\) satisfies
\[
0\le v_p(\alpha)<1/K,
\tag{9}
\]
where \(v_p(p)=1\). Nonnegativity follows from monicity and integrality. For the strict upper bound, note that \(p>r\) and, for every \(j\ge1\),
\[
v_p\left(\frac{(j+r)!}{r!}\right)<\frac{j}{K}.
\tag{10}
\]
Indeed, if \(j+r<p\), the left side is zero. Otherwise \(j\ge p-r\ge K+1\); Legendre's formula gives
\[
v_p\left(\frac{(j+r)!}{r!}\right)
=v_p((j+r)!)
\le\frac{j+r-1}{p-1}
\le\frac{j+r-1}{K+r}
<\frac{j}{K}.
\]
The final inequality follows from \(K(r-1)<jr\); it holds for \(r=0\) as well. If \(v_p(\alpha)\ge1/K\), (10) makes every nonconstant term of \(r!f(\alpha)\) have positive valuation, while its constant term has valuation zero. A vanishing sum cannot have a unique term of smallest valuation, proving (9).

The constant coefficient of a degree-\(K\) monic factor is, up to sign, the product of \(K\) roots. By (9) its valuation is strictly less than one, contradicting (8). The local lemma is proved.

## 3. Irreducibility before power substitution

Put
\[
F(Y)=\sum_{j=0}^{m}b_j\frac{Y^j}{(dj+r)!},\qquad
H(T)=F(T^d),\qquad N=dm.
\]
If \(m=1\), \(F\) is linear and hence irreducible. Assume \(m\ge2\), and suppose that \(F\) is reducible. It then has a rational factor of degree \(e\) with \(1\le e\le m/2\). Substitution gives a factor of \(H\) of degree
\[
K=de,\qquad 2\le d\le K\le N/2.
\]
We have \(0\le r\le d\le K\). Set
\[
M=N+r\ge2K+r.
\]
Apply the prime-block lemma to the product (5). Any supplied prime \(p>K+r\) satisfies the shifted local lemma and excludes the degree-\(K\) factor of \(H\). Therefore only the two exceptional pairs (2) need attention.

If \((M,K)=(10,3)\), the equality \(de=3\), with \(d\ge2\), forces \(d=3,e=1\). Because \(N=dm=10-r\) is divisible by three and \(0\le r\le3\), we must have \(r=1,N=9,m=3\). The product (5) is \(8\cdot9\cdot10\), which has prime divisor \(p=5=K+r+1\). Thus the local lemma excludes this case too.

If \((M,K)=(9,2)\), then \(d=2,e=1\). Divisibility of \(N=9-r\) by two and \(0\le r\le2\) force
\[
d=2,\quad r=1,\quad m=4,\quad N=8.
\tag{11}
\]
We settle (11) directly for every choice of integer middle coefficients. The polynomial \(H\) is even. Its monic integer normalization \(G=b_m9!H\) has coefficient valuations
\[
\begin{array}{c|ccccc}
\text{exponent}&0&2&4&6&8\\\hline
v_2(\text{coefficient})&7&\ge6&\ge4&\ge3&0.
\end{array}
\tag{12}
\]
The endpoint values are exact, and all interior points lie strictly above the line from \((0,7)\) to \((8,0)\). Directly, every root \(\alpha\in\overline{\mathbb Q}_2\) has \(v_2(\alpha)=7/8\): a smaller value makes the degree-eight term uniquely smallest in valuation, while a larger value makes the constant term uniquely smallest. Both are impossible at a root.

A monic rational factor of \(G\) is integral. If its degree is \(k\), the valuation of its nonzero constant coefficient is \(7k/8\), an integer. Thus \(8\mid k\); no proper nonconstant factor is possible. Consequently \(H\), and therefore \(F\), is irreducible in (11).

All cases have now been covered, so \(F\) is irreducible for every parameter in the theorem.

## 4. Every power substitution

We use the following elementary norm criterion.

**Norm lemma.** Let \(A(Y)\in\mathbb Q[Y]\) be irreducible, with nonzero leading and constant coefficients. Put
\[
c=(-1)^{\deg A}\frac{A(0)}{\operatorname{lc}(A)}.
\]
If the nonzero prime valuations \(v_p(c)\) have greatest common divisor one, then \(A(X^u)\) is irreducible for every integer \(u\ge1\).

Let \(\alpha\) be a root of \(A\), choose \(\beta^u=\alpha\), and put \(K_0=\mathbb Q(\alpha)\subseteq L=\mathbb Q(\beta)\), \(h=[L:K_0]\le u\). Taking field norms to \(\mathbb Q\) gives
\[
N_{L/\mathbb Q}(\beta)^u=c^h.
\]
The norm on the left is rational, so \(u\mid h v_p(c)\) for every prime \(p\). The gcd assumption gives \(u\mid h\), hence \(h=u\). Therefore \([L:\mathbb Q]=u\deg A\), the degree of \(A(X^u)\), proving irreducibility.

For the polynomial \(F\), the absolute value of the constant coefficient of its monic normalization is
\[
C=\frac{(dm+r)!}{r!}.
\tag{13}
\]
Let \(M=dm+r\ge2\). For \(M\ge5\), (3) gives a prime \(p\) with \(M/2<p\le M\); for \(M=2,3,4\), take respectively \(p=2,2,3\). Since \(dm\ge d\ge r\), we have \(M/2\ge r\). Thus \(p>r\), and \(p\) occurs exactly once in (13). The norm criterion applies, proving irreducibility of \(F(X^u)\) for every \(u\ge1\). This completes the theorem.

## 5. Why the shift hypothesis matters

An unrestricted extension to all \(r>d\) would be false, even with unit endpoints. For \(d=2,r=3,m=3\), the coefficient vector \((b_0,b_1,b_2,b_3)=(1,0,-6,1)\) gives
\[
F(X)=\frac1{3!}-\frac{6X^2}{7!}+\frac{X^3}{9!},
\]
and the exact factorization is
\[
9!F(X)=X^3-432X^2+60480
=(X-12)(X^2-420X-5040).
\tag{14}
\]
Thus the uniform theorem reaches a genuine boundary: already the next shift beyond \(r=d\) can admit reducible members. This does not claim that every family with \(r>d\) is reducible or unclassifiable.

## Attribution

The local argument is in the classical Schur–Newton-polygon tradition; its unit-endpoint shifted form is closely related to the lemma in M. Allen and M. Filaseta, *A generalization of a second irreducibility theorem of I. Schur*, Acta Arithmetica **109** (2003), 65–79, [author PDF](https://people.math.sc.edu/filaseta/papers/schurpap2.pdf). The prime-once sufficient condition for strong irreducibility also appears as Corollary 4.2 of E. M. Bullock and C. W. Davis, *Strong coprimality and strong irreducibility of Alexander polynomials*, Topology and its Applications **159** (2012), 133–143, [arXiv:1105.2590](https://arxiv.org/abs/1105.2590). The elementary norm proof above makes the power-substitution step explicit.

The complete parameter combination, proof, and boundary example are supplied here without any assertion of historical priority. Every exceptional case in the cited prime theorem is explicitly resolved, and every integer degree and power substitution in (1) is included.


\clearpage

# Zeroth factorial sections and an elementary norm principle

## The norm principle

Let \(G\in\mathbb Q[X]\) be irreducible, with nonzero constant
coefficient. Let \(\alpha\) be a root and put
\[
c=N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)
=(-1)^{\deg G}\frac{G(0)}{\operatorname{lc}(G)}.
\]
Suppose the nonzero integers \(v_p(c)\), over all rational primes,
have greatest common divisor one. Then \(G(X^u)\) is irreducible
for every \(u\ge1\).

Indeed, choose \(\beta\) with \(\beta^u=\alpha\), and put
\(h=[\mathbb Q(\beta):\mathbb Q(\alpha)]\le u\). Taking norms in
\(\beta^u=\alpha\) gives
\[
N_{\mathbb Q(\beta)/\mathbb Q}(\beta)^u=c^h.
\]
Prime valuations imply \(u\mid h v_p(c)\) for every prime \(p\).
The gcd condition gives \(u\mid h\), hence \(h=u\). Therefore
\([\mathbb Q(\beta):\mathbb Q]=u\deg G\), exactly the degree of
\(G(X^u)\), proving irreducibility.

This elementary argument does not require a monic normalization or
integrality of \(\alpha\). For a monic integer polynomial, it applies
whenever the absolute constant coefficient is greater than one and is
not a perfect power. A prime occurring once is a sufficient special
case. Related established substitution criteria appear in Bullock--Davis,
Corollary 4.2, and norm obstructions are used in Abbott, Lemma 8.1.
No novelty claim is attached to this principle.

## A complete zeroth-factorial theorem

**Theorem.** Let \(n\ge2\), let \(a_0,a_n\in\{-1,1\}\), and
let \(a_1,\ldots,a_{n-1}\) be arbitrary integers. Then
\[
\sum_{j=0}^n\frac{a_jX^{uj}}{j!}
\]
is irreducible for every positive integer \(u\).

We include the proof of the initial irreducibility, the unit-endpoint
case of Schur's theorem. Suppose
\(f(X)=\sum a_jX^j/j!\) has a factor of degree
\(1\le k\le n/2\). The polynomial \(G=a_nn!f\) is monic
integral. The Sylvester--Schur theorem supplies a prime \(p>k\)
dividing
\[
n(n-1)\cdots(n-k+1),
\]
because all \(k\) consecutive integers are greater than \(k\).
For \(k=1\), the assertion simply uses a prime divisor of \(n\).

Every coefficient of \(G\) of degree at most \(n-k\) is divisible
by \(p\). Thus modulo \(p\),
\[
\overline G=X^{n-k+1}H,\qquad\deg H=k-1.
\]
A monic integral factor \(g\) of degree \(k\) cannot have constant
coefficient prime to \(p\), since then its reduction would be a
degree-\(k\) divisor of \(H\). Hence \(v_p(g(0))\ge1\).

Every root \(\alpha\) of \(G\) is \(p\)-integral. Also
\[
v_p(j!)=\frac{j-s_p(j)}{p-1}<\frac{j}{p-1}\le\frac jk
\quad(j\ge1),
\]
where \(s_p(j)\) is the sum of the base-\(p\) digits. If
\(v_p(\alpha)\ge1/k\), the constant term is the unique summand
of smallest valuation in \(G(\alpha)\), which is impossible.
Thus all roots have \(0\le v_p(\alpha)<1/k\). The product of the
\(k\) roots of \(g\) has valuation less than one, contradicting
\(v_p(g(0))\ge1\). This excludes every possible proper factor.

The monic normalization has constant coefficient \(\pm n!\).
For every \(n\ge2\), Bertrand's postulate supplies a prime
\(n/2<p\le n\); the cases \(n=2,3\) are immediate. This prime
occurs once in \(n!\). The norm principle proves every power
substitution, completing the theorem.

More generally, let \(d,m,u\ge1\), let
\(a_0,a_m=\pm1\), and let the other \(a_j\) be arbitrary
integers. If \(dm\ge2\), then
\[
\boxed{\sum_{j=0}^m\frac{a_jX^{uj}}{(dj)!}
\text{ is irreducible.}}
\]
First apply the theorem to the degree-\(dm\) polynomial with
coefficients zero outside multiples of \(d\). Its folded degree-\(m\)
polynomial is then irreducible, and its monic constant coefficient is
\(\pm(dm)!\). Apply the norm principle again.

The remaining case \(d=m=1\) is completely explicit. Up to sign,
the polynomial is \(1-X^u\) or \(1+X^u\). The former is irreducible
exactly when \(u=1\). The latter is irreducible exactly when \(u\)
is a power of two, including \(u=1\). Indeed, an odd divisor of \(u\)
gives a proper factorization, while for \(u=2^v\), the translate
\((X+1)^{2^v}+1\) is Eisenstein at 2. Their full cyclotomic
factorizations are respectively
\[
X^u-1=\prod_{h\mid u}\Phi_h(X),\qquad
X^u+1=\prod_{\substack{h\mid2u\\h\nmid u}}\Phi_h(X).
\]


\clearpage

# Factorial-ratio norms and all powers

## Statement

Let \(r\ge0\), \(N\ge2\) be integers, and let \(A(Y)\in\mathbb Q[Y]\) be a nonconstant polynomial satisfying
\[
\left|\frac{A(0)}{\operatorname{lc}(A)}\right|
=\frac{(r+N)!}{r!}.
\tag{1}
\]
Then, for every positive integer \(u\),
\[
\boxed{A(X^u)\text{ is irreducible over }\mathbb Q
\quad\Longleftrightarrow\quad
A(Y)\text{ is irreducible over }\mathbb Q.}
\tag{2}
\]
Consequently irreducibility and strong irreducibility are equivalent for every polynomial satisfying (1), at every nonnegative shift \(r\). No bound relating \(r\) to \(N\) is required.

In particular, take arbitrary integers \(d,m\ge1\), \(r\ge0\), with \(dm\ge2\), and coefficients \(b_j\in\mathbb Q\) with \(|b_0|=|b_m|=1\). Then
\[
F(Y)=\sum_{j=0}^{m}b_j\frac{Y^j}{(dj+r)!}
\]
satisfies (2), because its endpoint ratio is \((dm+r)!/r!\). Middle coefficients need not even be integers for this implication. The result supplies every power substitution once initial irreducibility has been established; it does not claim initial irreducibility for arbitrary shifts or coefficients.

## The classical product theorem

Erdős and Selfridge proved that a product of at least two consecutive positive integers cannot be a perfect power with exponent at least two. Explicitly,
\[
(r+1)(r+2)\cdots(r+N)=z^\ell
\]
has no integer solution with \(r\ge0,N\ge2,\ell\ge2,z\ge1\). This is Theorem 1 on page 292 of P. Erdős and J. L. Selfridge, *The product of consecutive integers is never a power*, Illinois Journal of Mathematics **19** (1975), 292–301, [primary author-archive PDF](https://www.renyi.hu/~p_erdos/1975-46.pdf).

If \(C=(r+N)!/r!\), this implies
\[
\gcd\{v_p(C):p\mid C\}=1:
\tag{3}
\]
a gcd \(g>1\) would express \(C\) as a perfect \(g\)-th power. Notice that (3) does not require any individual prime exponent to equal one. For example, \(8\cdot9=72=2^3 3^2\) has exponent gcd one.

## Proof of the equivalence

If \(A\) factors into two positive-degree rational polynomials, substitution \(Y=X^u\) preserves that factorization. Thus irreducibility of \(A(X^u)\) implies irreducibility of \(A\).

Conversely, assume \(A\) is irreducible, let \(e=\deg A\), and let \(\alpha\) be a root. Set
\[
c=N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)
=(-1)^e\frac{A(0)}{\operatorname{lc}(A)}.
\]
By (1) and (3), the nonzero prime valuations of \(c\) have gcd one. Choose \(\beta\) with \(\beta^u=\alpha\), and put
\[
K=\mathbb Q(\alpha)\subseteq L=\mathbb Q(\beta),\qquad h=[L:K]\le u.
\]
Field norms give
\[
N_{L/\mathbb Q}(\beta)^u
=N_{L/\mathbb Q}(\alpha)
=N_{K/\mathbb Q}(\alpha)^h=c^h.
\]
Since \(N_{L/\mathbb Q}(\beta)\in\mathbb Q^\times\), taking prime valuations yields
\[
u\mid h v_p(c)\qquad\text{for every prime }p.
\]
The gcd-one condition forces \(u\mid h\), and hence \(h=u\). Therefore
\[
[\mathbb Q(\beta):\mathbb Q]=eu=\deg A(X^u).
\]
The polynomial \(A(X^u)\) annihilates \(\beta\), so this equality proves its irreducibility. This establishes (2).

This is a general method for passing from a proved seed to all monomial substitutions. When \(r\le N\), a prime occurring once in the factorial ratio already gives the required gcd condition by an elementary prime-interval argument; the Erdős–Selfridge theorem extends the norm conclusion uniformly to every \(r\ge0\). The present note makes no historical-priority claim.


\clearpage

# The complete ternary-coefficient classification

## The theorem

Let \(n\ge1\), let \(a_0=1\), let \(a_n\in\{-1,1\}\), and let \(a_j\in\{-1,0,1\}\) for \(1\le j<n\). Define
\[
f(X)=\sum_{j=0}^{n}a_j\frac{X^j}{(j+1)!}.
\]

**Theorem 1.** The polynomial \(f\) is irreducible over \(\mathbb Q\) except for exactly the two polynomials
\[
f_\epsilon(X)=1-\frac{X^2}{6}+\epsilon\frac{X^3}{24},
\qquad \epsilon\in\{-1,1\}.
\tag{1.1}
\]
Both have the exact irreducible factorization
\[
f_\epsilon(X)=\frac{(\epsilon X+2)(X^2-6\epsilon X+12)}{24}.
\tag{1.2}
\]
Every nonexceptional \(f\) is strongly irreducible: \(f(X^u)\) is irreducible for every integer \(u\ge1\). At the two exceptions, the complete factorization for every \(u\ge1\) is
\[
f_\epsilon(X^u)
=\frac{(\epsilon X^u+2)(X^{2u}-6\epsilon X^u+12)}{24},
\tag{1.3}
\]
and each displayed factor is irreducible.

This classifies every degree, every coefficient choice in the stated range, and every power substitution. The normalization \(a_0=-1\) is covered after multiplication by \(-1\).

## 1. The local factor-exclusion input

We recall the direct local argument from the chapter on all factorial residue classes. Let \(a_j\in\mathbb Z\), \(|a_0|=|a_n|=1\). If \(1\le k\le n/2\) and a prime \(p\ge k+2\) divides
\[
(n+1)n\cdots(n-k+2),
\tag{1.4}
\]
then \(f\) has no rational factor of degree \(k\).

Indeed, \(G=a_n(n+1)!f\) is monic and integral. A monic integral degree-\(k\) factor \(g\) has constant coefficient divisible by \(p\): reduction modulo \(p\) gives \(\overline G=X^{n-k+1}H\), with \(\deg H=k-1\), so a degree-\(k\) divisor coprime to \(X\) is impossible. On the other hand, every root \(\alpha\) of \(G\) has
\[
0\le v_p(\alpha)<1/k.
\]
For if \(v_p(\alpha)\ge1/k\), Legendre's bound
\[
v_p((j+1)!)\le j/(p-1)<j/k\qquad(j\ge1)
\]
makes the constant term the unique term of smallest valuation in \(G(\alpha)\). The product of any \(k\) roots therefore has valuation strictly less than one, contradicting divisibility of \(g(0)\) by \(p\).

Hanson's theorem says a block of \(k\) consecutive positive integers all greater than \(k\) has a prime factor greater than \(3k/2\), except for \((3,4)\), \((8,9)\), and \((6,7,8,9,10)\). For \(k\ge3,n\ge2k\), the block (1.4) starts at \(n-k+2\ge k+2\), so no exception occurs; its prime is at least \(k+2\). Consequently **every factor of degree between 3 and \(n/2\) is excluded**.

Primary source: D. Hanson, *On a theorem of Sylvester and Schur*, Canadian Mathematical Bulletin **16** (1973), 195–199, DOI [10.4153/CMB-1973-035-3](https://doi.org/10.4153/CMB-1973-035-3). The shifted-factorial theorem and related local lemma occur in M. Allen and M. Filaseta, *A generalization of a second irreducibility theorem of I. Schur*, Acta Arithmetica **109** (2003), 65–79, [author PDF](https://people.math.sc.edu/filaseta/papers/schurpap2.pdf). The bounded-coefficient argument below closes their unit-leading exceptional degrees.

## 2. Every possible linear factor

If \(n+1\) has an odd prime factor, the local lemma with \(k=1\) excludes linear factors. Thus only \(n+1=2^v\) remains. Degree one is irreducible, so assume \(v\ge2\).

A rational root \(t\) is an integer because \(G=a_n(n+1)!f\) is monic. No odd prime divides \(t\): if \(p\mid t\), \(p\ge3\), then
\[
jv_p(t)-v_p((j+1)!)\ge j-j/(p-1)>0
\]
for every \(j\ge1\), so the constant term has uniquely smallest valuation.

Also \(v_2(t)=1\). Since \(n+1=2^v\), Legendre's formula gives \(v_2((n+1)!)=n\), and \(v_2((j+1)!)\le j\). Hence \(2^{-n}G(2Z)\) is a monic integer polynomial with odd constant coefficient. All its roots are 2-adic units, so \(t/2\) is a 2-adic unit. Therefore \(t=2\) or \(t=-2\).

For \(v\ge3\), we have \(n\equiv7\pmod8\). The odd number \(n\) has a prime factor \(p\ge5\): otherwise it would be a power of three, hence congruent to 1 or 3 modulo 8. All coefficients of \((n+1)!f\) below degree \(n-1\) are divisible by \(p\). Thus
\[
(n+1)!f(t)\equiv t^{n-1}\bigl((n+1)a_{n-1}+a_nt\bigr)
\equiv t^{n-1}(a_{n-1}+a_nt)\pmod p.
\tag{2.1}
\]
For \(t=\pm2\), the last parenthesis is one of \(\pm1,\pm2,\pm3\), so it is not divisible by \(p\ge5\). Both roots are excluded.

The only remaining degree is \(n=3\). Directly,
\[
3f(2)=3+3a_1+2a_2+a_3,
\qquad
3f(-2)=3-3a_1+2a_2-a_3.
\]
With ternary \(a_1,a_2\) and \(a_3=\pm1\), vanishing occurs only for \(a_1=0,a_2=-1\), with \(a_3=-1\) for \(t=2\) and \(a_3=1\) for \(t=-2\). These are (1.1). The quadratic in (1.2) has discriminant \(-12\), proving its irreducibility.

## 3. Every possible quadratic factor

For \(n\ge4\), the local lemma with \(k=2\) excludes quadratic factors unless \(n(n+1)\) has only prime factors 2 and 3. The only such consecutive pair with \(n\ge4\) is \((8,9)\).

For completeness, consecutive 2,3-smooth integers are coprime; their odd member is \(3^c\) and their even member is \(2^a\). If \(3^c-1=2^a\), odd \(c\) gives \(a=1,c=1\) modulo 8; even \(c=2b\) gives \((3^b-1)(3^b+1)=2^a\), hence the two factors are 2 and 4, giving \((a,c)=(3,2)\). If \(3^c+1=2^a\), positive even \(c\) is impossible modulo 8, while odd \(c\) gives \(a=2,c=1\). Together with \((1,2)\), the complete pairs are \((1,2),(2,3),(3,4),(8,9)\).

We now exclude quadratic factors at \(n=8\), uniformly for all coefficients.

### 3.1 Only twelve possible quadratic factors

Write a hypothetical monic integral quadratic factor as \(q(X)=X^2+BX+C\). All roots of \(G=a_8 9!f\) are algebraic integers. Legendre's bound gives:

- For each prime \(p\ge5\), every root \(\alpha\) has \(0\le v_p(\alpha)<1/2\), because \(v_p((j+1)!)\le j/4<j/2\). Thus \(v_p(C)=0\).
- Every root has \(v_3(\alpha)=1/2\). If larger, the constant term is uniquely minimal; if smaller, the degree-eight term is uniquely minimal, using \(v_3((j+1)!)\le j/2\) and \(v_3(9!)=4\). Hence \(v_3(C)=1\) and \(3\mid B\).
- Every root has \(0\le v_2(\alpha)\le1\), since \(v_2((j+1)!)\le j\). Also \(\overline G=X^7(X+\overline{a_7})\) over \(\mathbb F_2\). A quadratic with odd constant coefficient is coprime to \(X\) and cannot divide this reduction. Thus \(1\le v_2(C)\le2\). If \(v_2(C)=2\), both roots have valuation one, giving \(2\mid B\).

Therefore
\[
C\in\{6,-6,12,-12\},\quad 3\mid B,
\quad 6\mid B\text{ when }|C|=12.
\tag{3.1}
\]
Every complex root of \(f\) has modulus greater than one: for \(|z|\le1\),
\[
\left|\sum_{j=1}^8 a_j\frac{z^j}{(j+1)!}\right|
\le\sum_{j=1}^8\frac1{(j+1)!}
<\sum_{j=1}^\infty 2^{-j}=1.
\]
The quadratic roots \(\alpha,\beta\) thus satisfy
\[
|B|\le|\alpha|+|\beta|<|\alpha\beta|+1=|C|+1.
\tag{3.2}
\]
Replacing \(X\) by \(-X\) preserves the hypotheses and changes \(B\) to \(-B\), so assume \(B\ge0\). There remain exactly twelve candidates:
\[
C=\pm6:\ B=0,3,6;
\qquad C=\pm12:\ B=0,6,12.
\tag{3.3}
\]

### 3.2 Reduction modulo seven leaves only four candidates

Reduction of the monic normalization modulo seven gives
\[
\overline G=X^6\bigl(X^2+2a_7a_8X+2a_6a_8\bigr).
\tag{3.4}
\]
Every candidate in (3.3) has constant coefficient coprime to seven. Thus \(\overline q\) is coprime to \(X\) and divides the displayed monic quadratic. Equality of these degree-two monic polynomials gives
\[
B\equiv2a_7a_8\pmod7,
\qquad C\equiv2a_6a_8\pmod7.
\tag{3.5}
\]
Both right sides belong to \(\{0,2,-2\}\) modulo seven. This excludes \(C=\pm6\), since these are congruent to \(\pm1\). With \(C=\pm12\), the remaining possibilities \(B=0,6,12\) are reduced to \(B=0,12\), because \(6\equiv-1\pmod7\). Therefore every hypothetical quadratic has
\[
B\in\{0,12\},\qquad C\in\{12,-12\}.
\tag{3.6}
\]

### 3.3 A uniform 2-adic contradiction excludes the last four

Let \(c_j\) be the constant coefficient of the remainder of \(X^j\) modulo \(q=X^2+BX+C\). Then
\[
c_0=1,\qquad c_1=0,\qquad
c_j=-B c_{j-1}-C c_{j-2}\quad(j\ge2).
\tag{3.7}
\]
For (3.6), \(v_2(B)\ge2\) (with \(v_2(0)=+\infty\)) and \(v_2(C)=2\). Induction in (3.7) proves
\[
v_2(c_j)\ge
\begin{cases}
j,&j\text{ even},\\
j+1,&j\text{ odd}.
\end{cases}
\tag{3.8}
\]
Indeed, for even \(j\), the two summands have valuations at least \(j+2\) and \(j\); for odd \(j\), both are at least \(j+1\).

The constant remainder of \(E(X)=9!f(X)\) is
\[
R_0=9!+\sum_{j=1}^{8}a_j\frac{9!}{(j+1)!}c_j.
\tag{3.9}
\]
If \(j\) is odd, \(v_2((j+1)!)\le j\), so (3.8) shows that its nonconstant contribution in (3.9) has valuation at least \(7-j+(j+1)=8\). If \(j\ge2\) is even, the odd integer \(j+1>1\) has at least two nonzero binary digits, and Legendre's formula gives
\[
v_2((j+1)!)=j+1-s_2(j+1)\le j-1.
\]
Its contribution therefore also has valuation at least \(7-(j-1)+j=8\).

Every term of the sum in (3.9) is divisible by \(2^8\), whereas \(v_2(9!)=7\). Hence \(R_0\ne0\). This contradicts \(q\mid E\), and rules out every quadratic factor at degree eight.

All possible proper factor degrees are now excluded except the two cubic cases already factored. This completes the irreducibility classification. No finite coefficient-pattern enumeration or modular factorization certificate is needed.

## 4. All power substitutions and the exceptional factorizations

We use an elementary norm fact. If an irreducible \(G\in\mathbb Q[X]\) has a root \(\alpha\) whose norm \(c=N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)\) has prime valuations of gcd one, then \(G(X^u)\) is irreducible for every \(u\ge1\). For \(\beta^u=\alpha\), put \(h=[\mathbb Q(\beta):\mathbb Q(\alpha)]\le u\). The identity
\[
N_{\mathbb Q(\beta)/\mathbb Q}(\beta)^u=c^h
\]
implies \(u\mid h v_p(c)\) for every prime \(p\). The gcd hypothesis gives \(u\mid h\), so \(h=u\).

For nonexceptional \(f\), the monic normalization \(G=a_n(n+1)!f\) has constant coefficient \(\pm(n+1)!\). Bertrand's postulate supplies a prime occurring exactly once in \((n+1)!\), since \(n+1\ge2\). This proves strong irreducibility.

For (1.3), the degree-\(u\) factor comes from the irreducible linear polynomial \(X+2\epsilon\), whose constant coefficient is divisible by 2 exactly once. The degree-\(2u\) factor comes from the irreducible quadratic \(X^2-6\epsilon X+12\), whose constant coefficient is divisible by 3 exactly once. The norm fact proves that (1.3) is the complete irreducible factorization for every \(u\).

## 5. Arbitrary sparse multisections

Let \(d,m,u\ge1\), let \(b_0=1,b_m=\pm1\), and let \(b_j\in\{-1,0,1\}\). Then
\[
\mathcal F_{d,m,u}(X)=\sum_{j=0}^{m}b_j\frac{X^{uj}}{(dj+1)!}
\tag{5.1}
\]
is irreducible except when
\[
d=1,\quad m=3,\quad b_1=0,\quad b_2=-1,
\quad b_3=\epsilon\in\{-1,1\}.
\tag{5.2}
\]
At those parameters, its complete factorization is (1.3).

Apply Theorem 1 first to \(\sum b_jX^{dj}/(dj+1)!\), a ternary section of degree \(dm\). An exception has degree three and a nonzero \(X^2\) coefficient, forcing \(d=1,m=3\). Outside (5.2), folding \(X^d\) into a new variable preserves irreducibility: a factorization of the folded polynomial would give a factorization of the original. Its monic normalization has constant coefficient \(\pm(dm+1)!\), so the norm fact proves (5.1) for every independent exponent step \(u\).

In particular, **every sparse positive first multisection**
\[
\boxed{\sum_{j\in S}\frac{X^{uj}}{(dj+1)!}}
\]
is irreducible for every finite set \(S\subseteq\mathbb Z_{\ge0}\) containing 0 and at least one positive integer, and all \(d,u\ge1\). This entire positive family has no exceptions.

Taking \(b_j=\epsilon^j\) also recovers every alternating or nonalternating multisection in the companion theorem. The proof establishes arithmetic irreducibility and complete factorization; it makes no claim about full Galois groups or historical priority.

## 6. Every irreducible factor remains irreducible under power substitution

The norm argument gives a statement without any bound on the middle coefficients.

**Theorem 2.** Let \(n\ge1\), let \(a_j\in\mathbb Z\), and suppose \(|a_0|=|a_n|=1\). Every irreducible factor over \(\mathbb Q\) of
\[
f(X)=\sum_{j=0}^n a_j\frac{X^j}{(j+1)!}
\]
is strongly irreducible. Consequently, if
\[
f(X)=c\,g_1(X)\cdots g_s(X)
\]
is its irreducible factorization, then
\[
f(X^u)=c\,g_1(X^u)\cdots g_s(X^u)
\]
is its irreducible factorization for every \(u\ge1\). In fact \(s\le2\).

**Proof.** Multiplying \(f\) by \(-1\) if necessary, assume \(a_0=1\), and use the monic normalization \(G=a_n(n+1)!f\). The local lemma, Hanson, and the consecutive-smooth-number argument show that:

- If \(n\ne8\) and \(n+1\) is not a power of two, \(G\) is irreducible.
- If \(n=2^v-1\ge3\), every possible rational root is \(\pm2\), and every factor degree from 2 to \(n/2\) is excluded when \(n\ge7\). Thus a reducible \(G\) has one linear factor \(X\pm2\) and one irreducible cofactor of degree \(n-1\). For \(n=3\), a split cubic would have all three roots in \(\{2,-2\}\), contradicting \(|G(0)|=24\), so the same conclusion holds.
- If \(n=8\), linear factors and factor degrees 3 and 4 are excluded. A reducible \(G\) therefore has one irreducible quadratic and one irreducible sextic. Two quadratic factors would yield a prohibited degree-four factor. The valuation argument in §3.1, which does not use the coefficient bound, proves that the quadratic constant coefficient is \(\pm6\) or \(\pm12\).

When \(G\) is irreducible, its constant coefficient \(\pm(n+1)!\) has a prime occurring exactly once, so it is strongly irreducible. In the linear-factor case, \(X\pm2\) is strongly irreducible by its constant coefficient, and the monic cofactor has constant coefficient of absolute value \((n+1)!/2\). Since \(n+1\ge4\), a Bertrand prime above \((n+1)/2\) is odd and occurs once in this quotient, proving strong irreducibility of the cofactor.

In degree eight, the quadratic constant coefficient \(\pm6\) or \(\pm12\) has 3 exactly once. The sextic constant coefficient has absolute value \(9!/6\) or \(9!/12\), and both 5 and 7 occur once. Thus both factors are strongly irreducible. Degree one is immediate from its monic constant coefficient \(\pm2\). This proves every assertion. \(\square\)

This last theorem is a factorization-preservation result, not a claim that every shifted Schur polynomial with unbounded integer coefficients is irreducible. The exact irreducibility classification for bounded ternary coefficients is Theorem 1.


\clearpage

# The complete height-two classification

## Statement

Let \(n\ge1\), \(a_0=1\), \(a_n\in\{-1,1\}\), and \(a_j\in\{-2,-1,0,1,2\}\) for \(1\le j<n\). Put
\[
f(X)=\sum_{j=0}^n a_j\frac{X^j}{(j+1)!}.
\tag{1}
\]

**Theorem.** Every polynomial (1) is irreducible over \(\mathbb Q\), apart from exactly eight cubics and sixty septics specified below. Each exception has exactly one rational root \(t\in\{-2,2\}\), and its quotient by \(X-t\) is irreducible. Every irreducible factor occurring here remains irreducible after replacing \(X\) by \(X^u\), for every \(u\ge1\).

The eight cubic exceptions are the four coefficient triples \((a_1,a_2,a_3)\) in the table, together with their reflections \((-a_1,a_2,-a_3)\).

| \((a_1,a_2,a_3)\) | Root | Monic quadratic cofactor of \(a_3\,24f\) |
|---|---:|---|
| \((-2,1,1)\) | 2 | \(X^2+6X-12\) |
| \((0,-2,1)\) | 2 | \(X^2-6X-12\) |
| \((-2,2,-1)\) | 2 | \(X^2-6X+12\) |
| \((0,-1,-1)\) | 2 | \(X^2+6X+12\) |

For the sixty septic exceptions, choose
\[
\tau,e,s\in\{-1,1\},\qquad b_1,b_2,b_3\in\{-2,-1,0,1,2\}
\]
satisfying
\[
3b_1+2b_2+b_3=-3-s.
\tag{2}
\]
Set
\[
b_0=1,\quad b_4=2s,\quad b_5=(3s+e)/2,\quad b_6=-2e,\quad b_7=e,
\qquad a_j=\tau^j b_j.
\tag{3}
\]
These and only these are the septic exceptions. Their unique rational root is \(t=2\tau\). Equation (2) has seven solutions when \(s=1\) and eight when \(s=-1\). The choices of \(e\) and \(\tau\) give \(2\cdot2\cdot(7+8)=60\) distinct septics.

For an exceptional cubic or septic, put
\[
H_t(X)=\frac{a_n(n+1)!f(X)}{X-t}\in\mathbb Z[X].
\]
The full irreducible factorization for every \(u\ge1\) is
\[
\boxed{f(X^u)=\frac{a_n}{(n+1)!}(X^u-t)H_t(X^u).}
\tag{4}
\]
The two irreducible factors have degrees \(u\) and \((n-1)u\). Outside the 68 stated exceptions, \(f(X^u)\) is irreducible for every \(u\ge1\). Multiplication by \(-1\) covers \(a_0=-1\). No unverified degree, coefficient pattern, or substitution exponent is omitted.

## 1. The previously proved arithmetic reductions

The local factor-exclusion lemma and Hanson theorem in the ternary-coefficient chapter apply to arbitrary integer middle coefficients with unit endpoints. They show:

1. Every factor degree \(3\le k\le n/2\) is excluded.
2. Linear factors can occur only when \(n+1\) is a power of two; then every rational root is \(2\) or \(-2\).
3. For \(n\ge4\), quadratic factors can occur only at degree eight.
4. A reducible polynomial at a Mersenne degree \(n=2^v-1\ge3\) has exactly one linear factor and an irreducible cofactor. At degree eight it has one irreducible quadratic and one irreducible sextic.

That note proves all details, including consecutive 2,3-smooth integers and degree three. The external prime theorem is D. Hanson, *On a theorem of Sylvester and Schur*, Canadian Mathematical Bulletin **16** (1973), 195–199, DOI [10.4153/CMB-1973-035-3](https://doi.org/10.4153/CMB-1973-035-3). The classical framework is M. Allen and M. Filaseta, *A generalization of a second irreducibility theorem of I. Schur*, Acta Arithmetica **109** (2003), 65–79, [author PDF](https://people.math.sc.edu/filaseta/papers/schurpap2.pdf). We supply all arguments changed by increasing the coefficient bound to two.

## 2. No linear factor in degree at least fifteen

Suppose \(n=2^v-1\ge15\), \(t=\pm2\), and \(f(t)=0\). Put \(E=(n+1)!f\). Modulo the odd integer \(n\),
\[
0\equiv E(t)\equiv t^{n-1}(a_{n-1}+t a_n)\pmod n.
\]
Since \((t,n)=1\), \(n\mid a_{n-1}+t a_n\). Its absolute value is at most four, so
\[
a_{n-1}=-t a_n.
\tag{5}
\]
The two top terms of \(E(t)\) now sum to \(-n a_n t^n\). Divide the equation by \(n\), and reduce modulo \(h=(n-1)/2=2^{v-1}-1\ge7\). All terms below degree \(n-2\) vanish, leaving
\[
0\equiv t^{n-2}\bigl((n+1)a_{n-2}-a_nt^2\bigr)
\equiv2t^{n-2}(a_{n-2}-2a_n)\pmod h.
\]
As \(h\) is odd and the parenthesis has absolute value at most four,
\[
a_{n-2}=2a_n.
\tag{6}
\]

The three top terms of \(E(t)\) consequently sum exactly to \(2n(n-1)a_n t^{n-2}\). Divide by \(n(n-1)\), and reduce modulo the odd integer \(n-2\). All terms below degree \(n-3\) vanish, giving
\[
0\equiv t^{n-3}(3a_{n-3}+2t a_n)\pmod{n-2}.
\]
The parenthesis has absolute value at most ten, while \(n-2\ge13\). Hence \(3a_{n-3}+2t a_n=0\), impossible because \(2t a_n=\pm4\) is not divisible by three.

## 3. Exact cubic and septic exceptions

For \(n=3\), a root \(2\) is equivalent to \(3+3a_1+2a_2+a_3=0\). Solving for \(-2\le a_1,a_2\le2\), \(a_3=\pm1\), gives the four table rows. Reflection gives four roots at \(-2\). The quadratic discriminants are 84 or \(-12\), both nonsquares.

For \(n=7\), write \(t=2\tau\), \(b_j=\tau^ja_j\), \(e=b_7\). Multiplying \(f(t)=0\) by \(8!/2^7\) gives
\[
315+315b_1+210b_2+105b_3+42b_4+14b_5+4b_6+e=0.
\tag{7}
\]
Modulo seven the coefficient bounds force \(b_6=-2e\). Substitute and divide by seven:
\[
45+45b_1+30b_2+15b_3+6b_4+2b_5-e=0.
\]
Modulo three, the range of \(b_5\) forces \(b_5=(3s+e)/2\) for a unique \(s=\pm1\). Substitute and divide by three:
\[
15+15b_1+10b_2+5b_3+2b_4+s=0.
\]
Modulo five, the coefficient bound forces \(b_4=2s\). Substitution and division by five yield (2). All steps are reversible, so the parametrization is necessary and sufficient.

For \(s=1\), the values \(b_1=-2,-1,0\) give respectively 3, 2, and 2 solutions for \((b_2,b_3)\). For \(s=-1\), the values \(b_1=-2,-1,0,1\) give respectively 2, 2, 3, and 1 solutions. These are seven and eight solutions. The parameters are recoverable from the coefficients and the unique root sign, so the sixty septics are distinct.

## 4. Uniform exclusion of degree-eight quadratics

The valuation argument in §3.1 of the ternary note did not use its coefficient bound. A hypothetical monic quadratic \(q=X^2+BX+C\) still satisfies
\[
C\in\{6,-6,12,-12\},\quad 3\mid B,
\quad 6\mid B\text{ if }|C|=12.
\tag{8}
\]
For \(|z|\le3/4\),
\[
\left|\sum_{j=1}^{8}a_j\frac{z^j}{(j+1)!}\right|
\le2\sum_{j=1}^{\infty}\frac{(3/4)^j}{(j+1)!}
\le\frac34+\frac3{16}+\frac{9/256}{1-3/20}
=\frac{1065}{1088}<1.
\tag{9}
\]
The tail bound uses the ratio at most \(3/20\) after its first term at \(j=3\). All roots of \(f\) therefore have modulus greater than \(3/4\). For the two quadratic roots,
\[
|B|<\frac43|C|+\frac34.
\tag{10}
\]
Combining this with (8), and replacing \(X\) by \(-X\) to arrange \(B\ge0\), leaves the same twelve candidates:
\[
C=\pm6:\ B=0,3,6;
\qquad C=\pm12:\ B=0,6,12.
\]

Modulo seven, the monic normalization is
\[
\overline G=X^6\bigl(X^2+2a_7a_8X+2a_6a_8\bigr).
\]
As \(7\nmid C\), the quadratic factor equals the parenthesized quadratic modulo seven. Both \(B\) and \(C\) must belong to \(\{0,\pm2,\pm4\}\) modulo seven. This excludes \(C=\pm6\) and \(B=6\), leaving
\[
B=0\text{ or }12,\qquad C=12\text{ or }-12.
\]

The final 2-adic contradiction from §3.3 of the ternary note applies unchanged. The constant remainder \(c_j\) of \(X^j\) modulo \(q\) satisfies
\[
c_0=1,\quad c_1=0,\quad c_j=-Bc_{j-1}-Cc_{j-2}.
\]
As \(4\mid B\), \(v_2(C)=2\), induction gives \(v_2(c_j)\ge j\) for even \(j\), and at least \(j+1\) for odd \(j\). Every nonconstant contribution to the constant remainder of \(9!f\) is then divisible by \(2^8\), while \(v_2(9!)=7\). The remainder cannot vanish, so no quadratic factor exists.

All proper factors are now excluded except the explicitly listed cubic and septic linear factors. This completes the classification.

## 5. All powers and arbitrary multisections

The universal strong-factor theorem in §6 of the ternary note applies without a coefficient bound. Directly, a nonexceptional polynomial has monic constant coefficient \(\pm(n+1)!\), with a prime occurring once. At an exception, the linear factor has constant coefficient \(\pm2\), and the cofactor has constant coefficient of absolute value \((n+1)!/2\), equal to 12 for a cubic and 20160 for a septic. Each has a prime occurring once. The elementary norm argument proves strong irreducibility of each factor and the complete factorization (4).

For independent denominator and exponent steps, consider
\[
\sum_{j=0}^{m}b_j\frac{X^{uj}}{(dj+1)!},
\qquad d,m,u\ge1,\quad b_0=1,\quad b_m=\pm1,\quad |b_j|\le2.
\tag{11}
\]
For \(d\ge2\), **every polynomial (11) is irreducible**, for every parameter. Its full section in exponents \(dj\) cannot be an exceptional cubic, since each listed cubic has a nonzero exponent relatively prime to 3. Nor can it be an exceptional septic, since each septic exception has nonzero coefficients at both exponents 6 and 7. Therefore an exception forces \(d=1\). Folding the full section and applying the factorial norm prove irreducibility for every independent \(u\). For \(d=1\), the 68 exceptions and their complete factorizations are those above.

A further exact positive-coefficient corollary is useful. If \(a_0=a_n=1\) and every \(a_j\in\{0,1,2\}\), the unique reducible polynomial is
\[
1+X+\frac{X^2}{3}+\frac{X^3}{24}
=\frac{(X+2)(X^2+6X+12)}{24}.
\tag{12}
\]
Indeed, it is the only positive-coefficient cubic in the table and its reflections. A positive-coefficient septic cannot have root 2, so \(\tau=-1\) and \(e=b_7=-1\). Since \(b_4=a_4=2s\ge0\), one has \(s=1\), giving \(b_5=1\) and hence \(a_5=-1\), a contradiction. Thus no septic exception has nonnegative coefficients. Every power substitution of (12) has its displayed two strongly irreducible factors; every other member remains irreducible under every power substitution. Restricting to coefficients 0 and 1 gives a whole family with no exceptions.

## 6. A secondary effective result for arbitrary coefficient height

Let \(A\ge1\), assume \(|a_j|\le A\) for middle coefficients, and keep unit endpoints. Then
\[
\boxed{n>\max\{8,3A+6\}\quad\Longrightarrow\quad f(X^u)
\text{ is irreducible for every }u\ge1.}
\]
The local arithmetic reductions leave only Mersenne-degree linear factors. The three congruences in §2 force the same impossible third relation because
\[
n>A+2,\qquad (n-1)/2>A+2,\qquad n-2>3A+4.
\]
The norm argument gives every power substitution. This is an effective large-degree corollary, separate from the preceding complete classification at height two.

No claim of historical priority is made for any result in this note.


\clearpage

# Newman pentanomials with symmetric outer exponents

## 1. The full parameter range and exact factorization

Let \(a,b,N\) be positive integers with
\[
0<a<b<N-a,\qquad N\ne2b,
\tag{1.1}
\]
and define
\[
P(X)=1+X^a+X^b+X^{N-a}+X^N.
\tag{1.2}
\]
Put \(K=|N-2b|>0\). For every positive divisor \(h\mid K\), define
\[
u_h=\frac{h}{\gcd(h,b)},\qquad
v_h=\frac{h}{\gcd(h,b-a)}.
\]
Let \(\mathcal D\) consist of exactly those divisors \(h\mid K\) satisfying at least one of the following three explicit conditions:

1. \(u_h=5\), and either \(h\mid a+b\) or \(h\mid a-3b\).
2. \(\{u_h,v_h\}=\{3,4\}\).
3. \(\{u_h,v_h\}=\{2,6\}\).

Define
\[
C(X)=\prod_{h\in\mathcal D}\Phi_h(X),\qquad
R(X)=P(X)/C(X).
\tag{1.3}
\]
An empty product is one.

**Theorem.** For every triple satisfying (1.1), \(R\in\mathbb Z[X]\) is nonconstant and
\[
\boxed{R(X^m)\text{ is irreducible over }\mathbb Q
\text{ for every integer }m\ge1.}
\tag{1.4}
\]
The polynomial \(R\) is nonreciprocal and has no root of unity. The complete factorization of every power substitution is
\[
\boxed{P(X^m)=R(X^m)
\prod_{\substack{e\mid mK\\e/\gcd(e,m)\in\mathcal D}}\Phi_e(X).}
\tag{1.5}
\]
Every factor on the right is irreducible and occurs once. In particular,
\[
P(X^m)\text{ is irreducible}\iff\mathcal D=\varnothing,
\]
independently of \(m\).

All divisibility and order tests defining \(\mathcal D\) are explicit integer conditions. There is no unresolved parameter range or conjectural residual factor in (1.5).

### Attribution

The irreducibility assertion lies within a class already stated by Michael Filaseta and Ikhalfani Solan, *An extension of a theorem of Ljunggren*, Math. Scand. **84** (1999), 5–10. Their introduction specifies the case where the largest exponent equals exactly one of six indicated sums or doubles. Here the largest exponent is the sum \((N-a)+a\), and (1.1) excludes the other five possibilities. Their Theorem 1 also states that a Newman pentanomial has at most one nonreciprocal irreducible factor. The proof below is independent and elementary, and includes a fully explicit cyclotomic classification. No claim of first discovery is made.

Primary source: https://journals.msp.org/mscand/article/download/968/967/999 . The atlas's exponent patterns \((0,1,2,5,6)\) and \((0,1,4,5,6)\) are included. The proof does not settle arbitrary Newman pentanomials outside (1.1).

## 2. A direct rigidity proof

For a degree-\(d\) polynomial \(f\) with nonzero constant coefficient, write
\[
f^*(X)=X^df(1/X).
\]
We have \((fg)^*=f^*g^*\) and
\[
[X^d](ff^*)=\sum_j f_j^2.
\]
A factorization \(P=gh\) therefore produces \(q=gh^*\) with
\[
qq^*=PP^*.
\tag{2.1}
\]

**Lemma 2.1.** Any integral degree-\(N\) polynomial \(q\) satisfying (2.1) is one of \(\pm P,\pm P^*\).

**Proof.** The endpoint coefficient identity gives \(q(0)\operatorname{lc}(q)=1\). Normalize by a sign so both endpoints are 1. Comparing the middle coefficients of the reciprocal products gives \(\sum_jq_j^2=5\). Thus \(q\) has five coefficients equal to \(\pm1\), with its two endpoint coefficients positive. Evaluating (2.1) at 1 gives \(q(1)^2=25\). This forces \(q(1)=5\), so all five coefficients are positive.

The coefficients of \(P(X)P(X^{-1})\) are the difference multiplicities of its support. Consequently the five-point support of \(q\) has the same difference multiset as
\[
A=\{0,a,b,N-a,N\}.
\]
Its endpoints are 0 and \(N\). The largest distance other than \(N\) in \(A\) is \(D=N-a\), and it occurs exactly twice. Thus every interior point of the competing support lies in \([a,N-a]\): otherwise its distance from an endpoint would exceed \(D\). Distances between interior points are at most \(N-2a<D\). The two occurrences of \(D\) must therefore be the endpoint pairs \((0,N-a)\) and \((a,N)\). The competing support has the form
\[
\{0,a,r,N-a,N\},\qquad a<r<N-a.
\]

Remove from each difference multiset the six distances contributed by the fixed outer four points. The remaining multisets are
\[
\{r,N-r,r-a,N-a-r\}
\quad\text{and}\quad
\{b,N-b,b-a,N-a-b\}.
\]
Their respective maxima are \(\max(r,N-r)\) and \(\max(b,N-b)\). Equality forces \(r=b\) or \(r=N-b\), so the two supports are equal or reflected. This proves the lemma. \(\square\)

The same proof applies verbatim after multiplying all exponents by any positive integer \(m\).

## 3. A self-contained lemma on five roots of unity

**Lemma 3.1.** Every minimal vanishing sum of at most five roots of unity is, after multiplication by a common root of unity, one of
\[
1+(-1)=0,\qquad 1+\omega+\omega^2=0,\qquad
1+\xi+\xi^2+\xi^3+\xi^4=0,
\]
where \(\omega\) and \(\xi\) are primitive third and fifth roots. Here minimal means that no nonempty proper submultiset has sum zero.

**Proof.** Normalize one summand to 1 and let \(n\) be the least common multiple of the orders of the summands. Suppose \(p^2\mid n\), and write \(p^s\Vert n\), with \(s\ge2\). A primitive \(p^s\)-th root \(\theta\) generates an extension of degree \(p\) over \(\mathbb Q(\zeta_{n/p})\). Grouping the summands according to their powers of \(\theta\) modulo \(p\), the linear independence of \(1,\theta,\ldots,\theta^{p-1}\) over that field forces every group to have sum zero. Minimality forces all summands into one group. Since one summand is 1, that group has exponent class zero, so all orders divide \(n/p\), contradicting the definition of \(n\). Thus \(n\) is squarefree.

Fix a prime \(p\mid n\). Group the summands as
\[
\sum_{j=0}^{p-1}A_j\zeta_p^j=0,
\]
where each \(A_j\) is a sum of roots of unity of orders dividing \(n/p\). Since \(p\nmid n/p\), the minimal polynomial of \(\zeta_p\) over \(\mathbb Q(\zeta_{n/p})\) is \(1+T+\cdots+T^{p-1}\). Thus all \(A_j\) are equal. Their common value cannot be zero: minimality would then force all summands into the class of 1, contradicting \(p\mid n\). Hence all \(p\) groups are nonempty, and \(p\) is at most the number of summands.

The largest prime divisor of \(n\) is therefore 2, 3, or 5. If it is 5, there must be exactly five summands, one in each group, and equality of the \(A_j\)'s gives a regular pentagon. If the largest prime is 3, squarefreeness gives \(n\mid6\). The entries of the three groups are then \(\pm1\). Minimality forbids opposite signs in any group, since they would form a proper vanishing pair. Equality of the three nonzero group sums makes their lengths equal. At most five summands therefore forces one entry in each group, a regular triangle. If the largest prime is 2, all normalized summands are \(\pm1\), and minimality gives one antipodal pair. The case \(n=1\) cannot vanish. \(\square\)

The cyclotomic degree facts used here follow from \([\mathbb Q(\zeta_n):\mathbb Q]=\varphi(n)\): adjoining the missing prime-power factor has the stated degree. The argument includes \(p=2\).

**Lemma 3.2.** For roots of unity \(u,v\),
\[
1+u+u^{-1}+v+v^{-1}=0
\tag{3.1}
\]
if and only if one of the following holds:

1. \(u\) has order 5 and \(v=u^2\) or \(v=u^{-2}\).
2. The unordered pair of orders of \(u,v\) is \(\{3,4\}\).
3. The unordered pair of orders of \(u,v\) is \(\{2,6\}\).

**Proof.** If the five summands form a minimal vanishing sum, Lemma 3.1 says they are a rotated regular pentagon. Because one summand is 1, their multiset is exactly the fifth roots of unity, which gives case 1.

Otherwise the five summands split into an antipodal pair and a triangle. If the antipodal pair contains 1, another summand is \(-1\). One inverse pair is then \((-1,-1)\), and the remaining relation is \(-1+v+v^{-1}=0\); the other root has order 6. This gives case 3.

If the antipodal pair does not contain 1 and draws one member from each inverse pair, the two unused inverses are also antipodal. The sum would then be 1, impossible. Therefore the antipodal pair is one complete inverse pair. Its root has order 4, and the remaining relation \(1+v+v^{-1}=0\) makes the other root have order 3. This gives case 2. Direct substitution verifies all three cases. \(\square\)

## 4. Exact reciprocal gcd and cyclotomic factors

The reciprocal of (1.2) has the same outer four terms and middle exponent \(N-b\). Thus
\[
P-P^*=X^b-X^{N-b}.
\]
Since \(P(0)=1\),
\[
\gcd(P,P^*)=\gcd(P,X^K-1).
\tag{4.1}
\]
In particular this gcd is squarefree and all of its roots are roots of unity.

Let \(\zeta\) be a primitive \(h\)-th root, where \(h\mid K\). Then \(\zeta^N=\zeta^{2b}\), so division by \(\zeta^b\) transforms \(P(\zeta)=0\) into
\[
1+\zeta^b+\zeta^{-b}+\zeta^{b-a}+\zeta^{a-b}=0.
\]
Apply Lemma 3.2 with \(u=\zeta^b\) and \(v=\zeta^{b-a}\). Their orders are precisely \(u_h,v_h\). In the order-five case, \(v=u^2\) is equivalent to \(h\mid a+b\), and \(v=u^{-2}\) is equivalent to \(h\mid a-3b\). Therefore the three cases in Lemma 3.2 are exactly the integer conditions defining \(\mathcal D\).

This proves
\[
\gcd(P,P^*)=\prod_{h\in\mathcal D}\Phi_h(X)=C(X).
\tag{4.2}
\]
Every cyclotomic factor of \(P\) also divides \(P^*\), because cyclotomic polynomials are reciprocal (the possible sign for \(X-1\) is harmless). Hence (4.2) contains all cyclotomic factors, with their full multiplicities.

Since a polynomial Bezout identity remains a Bezout identity after substituting \(X^m\), taking monic gcds commutes with this substitution. Consequently
\[
\gcd(P(X^m),P^*(X^m))=C(X^m).
\tag{4.3}
\]

## 5. The remaining factor is irreducible at every power

Write \(P_m=P(X^m)\) and \(C_m=C(X^m)\). The polynomial \(P_m\) is not reciprocal up to sign because \(N\ne2b\), while all irreducible factors of \(C_m\) are cyclotomic and reciprocal. Thus \(P_m\) has a nonreciprocal monic irreducible factor \(g\), necessarily coprime to \(C_m\).

Factor \(P_m=gh\) over \(\mathbb Z[X]\), with both factors monic. The reflected polynomial \(q=gh^*\) satisfies \(qq^*=P_mP_m^*\), so Lemma 2.1 gives \(q=\pm P_m\) or \(q=\pm P_m^*\). The latter would force \(g=\pm g^*\), impossible. The former gives \(h=\pm h^*\). Hence \(h\) divides both \(P_m\) and \(P_m^*\), so \(h\mid C_m\).

Conversely \(C_m\mid gh\) and \(\gcd(C_m,g)=1\), so \(C_m\mid h\). Monicity gives \(h=C_m\), proving
\[
R(X^m)=P_m/C_m=g
\]
irreducible.

Finally, a primitive \(e\)-th root \(\zeta\) satisfies \(C(\zeta^m)=0\) exactly when its power \(\zeta^m\) has order \(e/\gcd(e,m)\) in \(\mathcal D\). Such an \(e\) necessarily divides \(mK\). Since \(C(X^m)\) is squarefree, this gives exactly the product in (1.5). This completes the theorem. \(\square\)

## 6. A simpler free-ratio family with only fifth-root factors

Let \(a\ge1\) and \(B>3a\) be arbitrary integers, and put
\[
Q_{a,B}(X)=1+X^a+X^{2a}+X^{B-a}+X^B.
\]
If \(B=4a\), then \(Q_{a,B}=\Phi_5(X^a)\). Writing \(a=5^e s\), with \(5\nmid s\), its complete factorization is \(\prod_{d\mid s}\Phi_{5^{e+1}d}(X)\). In particular this central polynomial is irreducible exactly when \(a\) is a power of 5, including \(a=1\).

Suppose \(B\ne4a\), and set \(g=\gcd(a,B)\). Then
\[
\gcd(Q_{a,B},Q_{a,B}^*)
=\gcd\bigl(\Phi_5(X^a),X^{|B-4a|}-1\bigr)
=\begin{cases}
\Phi_5(X^g),&5\mid(B-4a)/g,\\
1,&5\nmid(B-4a)/g.
\end{cases}
\tag{6.1}
\]
For the first equality reduce \(Q_{a,B}\) modulo \(X^{|B-4a|}-1\); the same congruence works whether \(B>4a\) or \(3a<B<4a\). To check the second, put \(d=|B-4a|\), so \(g=\gcd(a,d)\). For any \(h\mid d\), one has \(\gcd(h,a)=\gcd(h,g)\). Thus a primitive \(h\)-th root has its \(a\)-th power of order 5 exactly when its \(g\)-th power has order 5. Such an order requires \(v_5(d)>v_5(g)\), equivalently \(5\mid d/g\). When that holds, all of \(\Phi_5(X^g)\) divides \(X^d-1\), proving (6.1).

The general theorem, with middle exponent \(2a\), now proves that the quotient by the factor in (6.1) is irreducible and remains irreducible under every positive power substitution. This covers every \(a,B\) with \(B>3a\); the sole central case \(B=4a\) has the explicit entirely cyclotomic factorization above.

The earlier two-parameter family \(1+X^m+X^{2m}+X^{(b-1)m}+X^{bm}\), \(b\ge5\), is recovered by \(a=m\), \(B=bm\). Then \(g=m\), and the exceptional condition is exactly \(b\equiv4\pmod5\).


\clearpage

# Signed divisor derivatives

The necklace derivative theorem is part of a broader structural result. In this extension, the cyclotomic part can be nontrivial, but it has an exact finite formula, and the entire remaining factor is strongly irreducible.

## 1. Complete statement

Let \(m>1\) be squarefree. Choose
\[
\varepsilon_d\in\{-1,0,1\}\qquad(d\mid m),
\qquad \varepsilon_1,\varepsilon_m\in\{-1,1\},
\]
and put
\[
f(X)=\sum_{d\mid m}\varepsilon_dX^d,
\qquad F(X)=f'(X).
\]
Let \(P\) be the largest prime divisor of \(m\), and define
\[
k=m/P-1.
\]
For \(h\ge1\), let \(c_h(r)\) denote the Ramanujan sum
\[
c_h(r)=\sum_{\substack{1\le j\le h\\(j,h)=1}}
e^{2\pi i jr/h}
=\sum_{\delta\mid\gcd(h,r)}\delta\mu(h/\delta).
\]
Define the integer
\[
S_h=\sum_{d,e\mid m}de\,\varepsilon_d\varepsilon_e\,c_h(d-e),
\]
the finite set
\[
\mathcal H=\{h\in\mathbb Z_{\ge1}:h\le2k^2\text{ and }S_h=0\},
\]
and the explicit cyclotomic product
\[
C(X)=\prod_{h\in\mathcal H}\Phi_h(X).
\]
If \(k=0\), the set \(\mathcal H\) is empty and \(C=1\).

**Theorem.** For every permitted squarefree \(m\) and every permitted choice of coefficients,
\[
\boxed{F(X)=C(X)H(X),}
\]
where \(H\in\mathbb Z[X]\) is irreducible over \(\mathbb Q\), has leading coefficient \(m\varepsilon_m\), and has constant coefficient \(\pm1\). It is the unique noncyclotomic irreducible factor of \(F\). Moreover,
\[
\boxed{H(X^u)\text{ is irreducible over }\mathbb Q
\quad\text{for every integer }u\ge1.}
\]
All factors of \(F\) occur once. The degree of \(H\) is
\[
m-1-\sum_{h\in\mathcal H}\varphi(h),
\]
and \(H\) has no root on the complex unit circle.

Consequently, for every \(u\ge1\), the complete factorization is
\[
\boxed{
F(X^u)=H(X^u)
\prod_{h\in\mathcal H}
\prod_{\substack{r\mid hu\\r/\gcd(r,u)=h}}\Phi_r(X).
}
\tag{1}
\]
Every displayed factor is irreducible, and every multiplicity is one. In particular, \(F\) and all its positive power substitutions are irreducible exactly when \(\mathcal H\) is empty.

This is a complete residual factorization for the stated coefficient family. It does not assert that every derivative in the family is itself irreducible. For example,
\[
f(X)=X^6-X^3-X^2-X
\]
has \(F(1)=6-3-2-1=0\), so its cyclotomic part contains \(X-1\).

## 2. Local valuations force one nonmonic factor

Set \(N=m-1\). The polynomial \(F\) is primitive because its constant coefficient is \(\varepsilon_1=\pm1\). Its leading coefficient is \(m\varepsilon_m\), whose absolute value is squarefree.

Fix a prime \(p\mid m\), and put
\[
d_p=\max\{d\mid m:p\nmid d,\ \varepsilon_d\ne0\}.
\]
The set is nonempty because \(d=1\) belongs to it. Moreover, \(d_p\le m/p\). Every nonzero coefficient of \(F\) has \(p\)-adic valuation zero or one. The last coefficient of valuation zero has degree \(d_p-1\), while the leading coefficient has degree \(N\) and valuation one.

Normalize \(v_p(p)=1\). A root \(\alpha\) cannot have positive valuation: the constant term would be uniquely of least valuation. If \(s=v_p(\alpha)<0\), the uniquely smallest valuation among the coefficient-unit terms is \((d_p-1)s\), and among the valuation-one terms it is \(1+Ns\). Cancellation forces
\[
(d_p-1)s=1+Ns,
\qquad
s=-\frac1{m-d_p}.
\]
Thus every root has valuation zero or \(-1/L_p\), where
\[
L_p=m-d_p\ge m-m/p\ge m/2>N/2.
\]
The product of all roots has valuation \(-1\), so exactly \(L_p\) roots have the negative valuation.

Factor \(F\), up to an overall sign, into primitive integral irreducible factors with positive leading coefficients. Each factor has constant coefficient \(\pm1\). Any factor whose leading coefficient is divisible by \(p\) has leading-coefficient valuation exactly one, so its root product has valuation \(-1\). It must therefore contain all \(L_p\) negative-valuation roots and have degree at least \(L_p>N/2\).

Every nonmonic factor has such a prime divisor in its leading coefficient. There can consequently be only one nonmonic irreducible factor, and it occurs once. All prime divisors of \(m\) occur in that factor's leading coefficient. Taking \(p=P\) shows that its degree is at least \(m-m/P\), leaving the total degree of all monic factors at most
\[
k=m/P-1<m/P.
\tag{2}
\]

## 3. Every monic factor is cyclotomic

We use the proved house bound of Dimitrov: a noncyclotomic monic irreducible integer polynomial of degree \(r>1\) has a root of modulus at least \(2^{1/(4r)}\). See Theorem 1 of

<https://arxiv.org/pdf/1912.12545>.

The elementary prime-product estimate proved in the main derivative note is
\[
\prod_{p\mid m}(1+1/p)-1<2^{P/8}.
\tag{3}
\]
For reference, it follows by bounding the product over all primes at most \(P\): the cases \(P=2,3,5,7\) are immediate, and between consecutive primes \(p\ge7<q\), the gap \(q-p\ge2\) and \(13^4<2\cdot11^4\) give the induction.

Suppose \(G\) is a monic irreducible noncyclotomic factor of \(F\), of degree \(r\). Its constant coefficient is \(\pm1\). Therefore \(r=1\) is impossible, since its root would be \(\pm1\), so \(r>1\). Choose a root \(\beta\) of \(G\) with
\[
R=|\beta|\ge2^{1/(4r)}>1.
\]
Let \(p_0\) be the smallest prime divisor of \(m\). Every proper divisor of \(m\) is at most \(m/p_0\). The equation \(F(\beta)=0\) and the triangle inequality yield
\[
R^{m(1-1/p_0)}
\le\sum_{\substack{d\mid m\\d<m}}\frac d m|\varepsilon_d|
\le \prod_{p\mid m}(1+1/p)-1=:B.
\]
If \(B\le1\), this is already impossible. Otherwise (3) gives
\[
\log R\le\frac{2\log B}{m}<\frac{P\log2}{4m},
\]
whereas (2) and Dimitrov's theorem give
\[
\log R\ge\frac{\log2}{4r}>\frac{P\log2}{4m}.
\]
This contradiction shows that every monic irreducible factor is cyclotomic. The unique nonmonic irreducible factor is therefore the unique noncyclotomic factor, denoted by \(H\).

## 4. All cyclotomic factors are simple

For \(|z|\ge1\), the leading term of \(f''\) has modulus \(m(m-1)|z|^{m-2}\). The sum of the moduli of all other terms is at most
\[
|z|^{m-2}
\sum_{\substack{d\mid m\\1<d<m}}d(d-1).
\]
Writing \(s=m/d\ge2\), one has
\[
\frac{d(d-1)}{m(m-1)}<\frac1{s^2}.
\]
Furthermore,
\[
\sum_{s=2}^{\infty}\frac1{s^2}
<\sum_{s=2}^{\infty}\frac1{s(s-1)}=1.
\]
Thus the leading term strictly dominates, and \(f''(z)\ne0\) whenever \(|z|\ge1\). In particular, no root of unity can be a multiple root of \(F=f'\). Every cyclotomic factor occurs once. The nonmonic factor also occurs once by the squarefree leading coefficient, so \(F\) is squarefree.

The noncyclotomic factor \(H\) has no root on the unit circle. Indeed, a unit-circle root \(\alpha\) would satisfy \(\overline\alpha=\alpha^{-1}\). Since \(H\) has real coefficients and is irreducible, it would then share a root with its reciprocal and be proportional to it. Comparing leading and constant coefficients would force equal absolute values for them. Here those values are \(m\) and \(1\), a contradiction.

## 5. Explicit finite identification of every cyclotomic factor

For each \(h\ge1\),
\[
S_h
=\sum_{\substack{\zeta^h=1\\\operatorname{ord}(\zeta)=h}}
|F(\zeta)|^2.
\tag{4}
\]
This follows by expanding the squares; the exponent differences are \((d-1)-(e-1)=d-e\), giving exactly the Ramanujan sum in the definition. In particular, \(S_h\) is a nonnegative integer and
\[
S_h=0\quad\Longleftrightarrow\quad\Phi_h\mid F.
\tag{5}
\]

Every cyclotomic factor has degree at most \(k\), by (2). For every positive integer \(h\),
\[
\varphi(h)^2\ge h/2.
\tag{6}
\]
To see this, use multiplicativity and compute, for a prime power \(p^a\),
\[
\frac{\varphi(p^a)^2}{p^a}=p^{a-2}(p-1)^2.
\]
This is at least one except at \(p^a=2\), where it equals \(1/2\). Multiplying proves (6), including \(h=1\) separately.

Therefore \(\Phi_h\mid F\) implies \(\varphi(h)\le k\), hence \(h\le2k^2\). Equations (5) and (6), together with the already-proved simplicity of cyclotomic factors, give exactly
\[
C=\prod_{h\in\mathcal H}\Phi_h.
\]
This proves the stated complete formula for \(F=CH\).

## 6. Strong irreducibility and every power substitution

Normalize the reciprocal of \(H\) by
\[
J(X)=\frac{X^{\deg H}H(1/X)}{H(0)}.
\]
It is monic, integral and irreducible, with constant coefficient \(\pm m\). Suppose \(\beta\) is a root of \(J(X^u)\), let \(\alpha=\beta^u\), and put
\[
e=[\mathbb Q(\beta):\mathbb Q(\alpha)]\le u.
\]
Taking field norms to \(\mathbb Q\) gives
\[
N(\beta)^u=N(\alpha)^e.
\]
For any prime \(p\mid m\), the valuation of \(N(\alpha)\) is one. Since \(N(\beta)\) is rational, its valuation is an integer, and the norm identity forces \(u\mid e\). Hence \(e=u\). The degree of \(\beta\) is the full degree of \(J(X^u)\), proving that polynomial irreducible. Taking reciprocals proves that \(H(X^u)\) is irreducible for every \(u\ge1\).

Finally,
\[
\Phi_h(X^u)=\prod_{\substack{r\mid hu\\r/\gcd(r,u)=h}}\Phi_r(X),
\]
because a root of unity of order \(r\) has its \(u\)-th power of order \(r/\gcd(r,u)\). All roots are simple, and different values of \(h\) cannot yield the same \(r\). This proves the full factorization (1). \(\square\)

## 7. Necklace specialization

Taking \(\varepsilon_d=\mu(m/d)\) gives \(f=P_m\). The cyclotomic trace argument in the main necklace-derivative proof shows directly that no root of unity is a root of \(P_m'\). Thus \(\mathcal H\) is empty and this broader theorem specializes to the strong irreducibility of \(P_m'\).

The broader coefficient family needs no trace argument to obtain its complete residual factorization; the exact cyclotomic test replaces the exclusion step.

## 8. Explicit subfamilies with no cyclotomic testing

If
\[
\sigma(m)<2m,
\tag{7}
\]
then the leading term of \(F\) strictly dominates the sum of the moduli of all other terms on the unit circle:
\[
m>\sum_{\substack{d\mid m\\d<m}}d\ge
\sum_{\substack{d\mid m\\d<m}}d|\varepsilon_d|.
\]
Thus \(F\) has no root of unity. The theorem then says that \(F(X^u)\) itself is irreducible for every \(u\ge1\), for every allowed coefficient choice.

This gives two particularly simple complete conclusions.

### 8.1. Odd squarefree indices with at most four prime factors

For every odd squarefree \(m>1\) having at most four prime factors,
\[
\frac{\sigma(m)}m
\le\left(1+\frac13\right)
\left(1+\frac15\right)
\left(1+\frac17\right)
\left(1+\frac1{11}\right)
=\frac{2304}{1155}<2.
\]
Consequently **every** permitted signed divisor-supported derivative at these indices is strongly irreducible. The assertion allows arbitrary zero or signed interior coefficients; no multiplicative sign condition is needed.

### 8.2. Every product of two distinct primes, with exactly two normalized exceptions

Let \(m=pq\), where \(p<q\) are distinct primes. If \((p,q)\ne(2,3)\), then
\[
(1+1/p)(1+1/q)<2,
\]
so all permitted derivatives are strongly irreducible.

At \(m=6\), multiply \(f\) by an overall sign to normalize \(\varepsilon_1=1\). There are exactly two reducible derivatives, arising from
\[
f_s(X)=X+sX^2+X^3-sX^6,\qquad s\in\{-1,1\}.
\]
Their full nonconstant factorization is
\[
\boxed{
f_s'(X)=(1-sX)
\bigl(6X^4+6sX^3+6X^2+3sX+1\bigr),
}
\tag{8}
\]
and the quartic factor remains irreducible after every substitution \(X\mapsto X^u\).

To prove exhaustiveness, suppose a permitted derivative at \(m=6\) vanishes at a unit-circle point \(\zeta\). Its leading coefficient has modulus 6, while all other coefficient moduli sum to at most \(1+2+3=6\). Equality is therefore required throughout the triangle inequality. In particular \(|\varepsilon_2|=|\varepsilon_3|=1\), and the three terms \(1\), \(2\varepsilon_2\zeta\), and \(3\varepsilon_3\zeta^2\) must all point in the positive real direction. Thus
\[
\zeta=\varepsilon_2=s,\qquad
\varepsilon_3=1,\qquad
\varepsilon_6=-s.
\]
These are exactly the two patterns above, and their unique unit-circle root is \(s\). Conversely (8) verifies that both patterns occur. The general theorem proves irreducibility of every other derivative and strong irreducibility of the two displayed quartic residuals. After a power substitution, the remaining factor \(1-sX^u\) has the usual complete cyclotomic factorization.


\clearpage

# Critical values for every divisor-sign pattern

This corollary extends the discriminant theorem from multiplicative sign patterns to **every** full sign pattern. Its derivative input is the complete factorization established in the signed divisor derivative chapter.

## Statement

Let \(m>1\) be squarefree, choose \(\varepsilon_d\in\{-1,1\}\) for every \(d\mid m\), and put
\[
f(X)=\sum_{d\mid m}\varepsilon_dX^d.
\]
Write the already-proved complete derivative factorization as
\[
f'(X)=C(X)H(X),
\]
where \(C\) is the explicit product of all cyclotomic factors and \(H\) is the unique noncyclotomic irreducible factor. Set \(D=\deg H\). Then for every root \(\alpha\) of \(H\),
\[
\boxed{\mathbb Q(f(\alpha))=\mathbb Q(\alpha).}
\]
The \(D\) corresponding critical values are nonzero and distinct. None is an algebraic integer, so none coincides with a critical value arising from a root of \(C\).

Consequently the integer polynomial
\[
\boxed{
\Delta_f^{\mathrm{nc}}(T)=
\frac{\operatorname{Disc}_X(f(X)-T)}
{\operatorname{Res}_X(C(X),f(X)-T)}
}
\]
is irreducible over \(\mathbb Q\), of degree \(D\). The denominator is interpreted as one when \(C=1\). This is a complete irreducibility statement for the displayed residual-discriminant family, over every squarefree index and every full sign choice.

## Proof

Let
\[
h=\gcd_{p\mid m}(p-1),\qquad L_p=m-m/p.
\]
Every divisor \(d\mid m\) satisfies \(d\equiv1\pmod h\). Hence
\[
f(X)=XR(X^h),\qquad f'(X)=B(X^h).
\]
The roots of \(f'\) that are roots of unity are stable under multiplication by \(h\)-th roots of unity. They are nonzero and simple, so their orbits all have size \(h\). Because \(C\) is monic, this shows
\[
C(X)=C_0(X^h),\qquad H(X)=H_0(X^h).
\]
The polynomial \(H_0\) is irreducible, of degree \(D/h\).

No root \(\alpha\) of \(H\) has \(f(\alpha)=0\). For \(m>2\), the derivative theorem gives
\[
D\ge m-m/P>m/2,
\]
where \(P\ge3\) is the largest prime divisor of \(m\). If \(H\mid f\), then \(H\mid f'\) and separability of \(H\) imply \(H^2\mid f\), contradicting \(2D>m\). At \(m=2\), direct calculation gives the unique critical value \(-\varepsilon_2/4\ne0\).

Fix a prime \(p\mid m\). Since every divisor coefficient is nonzero, the last \(p\)-adic unit coefficient of \(f'\) occurs at degree \(m/p-1\). The local argument in the derivative theorem therefore gives exactly \(L_p\) roots of valuation \(-1/L_p\), with all others of valuation zero. All the negative-valuation roots belong to \(H\), since roots of unity have valuation zero. At such a root, the leading term of \(f\) is uniquely of least valuation, so
\[
v_p(f(\alpha))=m v_p(\alpha)<0.
\]
At a valuation-zero root, its value under \(f\) has nonnegative valuation.

Set
\[
z=\alpha^h,\quad \beta=f(\alpha)=\alpha R(z),\quad
w=\beta^h=zR(z)^h,\quad K_0=\mathbb Q(z).
\]
If \(c=[K_0:\mathbb Q(w)]\), the same conjugate-counting argument as in the necklace theorem gives
\[
c\mid L_p/h\qquad(p\mid m).
\]
Indeed, exactly \(L_p/h\) embeddings of \(K_0\) send \(w\) to a negative-valuation value, and each embedding of \(\mathbb Q(w)\) extends to exactly \(c\) embeddings of \(K_0\).

Here the stronger elementary identity
\[
\gcd_{p\mid m}L_p=h
\]
is decisive. Its left side is coprime to \(m\), since \(p\nmid L_p\) for each prime \(p\mid m\). Thus a common divisor of the \(L_p=(m/p)(p-1)\) divides every \(p-1\); the reverse divisibility is immediate. Hence \(c=1\), so \(K_0=\mathbb Q(w)\subseteq\mathbb Q(\beta)\). Since \(\beta\ne0\), one has \(R(z)\ne0\), and recovering \(\alpha=\beta/R(z)\) proves the field equality.

It follows that the \(D\) critical values from \(H\) are the distinct conjugates of one degree-\(D\) algebraic number. Their orbit has a negative-valuation conjugate, so they are not algebraic integers. Values \(f(\zeta)\) at roots of unity are algebraic integers, proving the asserted separation from the cyclotomic critical values.

Finally, multiplicativity of the resultant shows that the displayed quotient \(\Delta_f^{\mathrm{nc}}\) is, up to sign, the integer polynomial \(\operatorname{Res}_X(f(X)-T,H(X))\). It is a nonzero rational constant times the product of \(T-f(\alpha)\) over the roots of \(H\). The field equality identifies that product with one irreducible minimal polynomial of degree \(D\), completing the proof. \(\square\)

## Example

For
\[
f(X)=X+X^2+X^3-X^6,
\]
the derivative has cyclotomic part \(C=X-1\), and its cyclotomic critical value is \(f(1)=2\). Exact calculation gives
\[
\operatorname{Disc}_X(f(X)-T)
=(2-T)\bigl(46656T^4+58320T^3+33804T^2+9423T+1150\bigr).
\]
The theorem proves that the displayed quartic is irreducible. This example illustrates why the explicit cyclotomic critical-value factor must be removed in the general sign family.

## Rational-level separability, allowing zero coefficients

The degree argument also applies to the broader coefficient range \(\varepsilon_d\in\{-1,0,1\}\), with the endpoint coefficients nonzero. For every squarefree \(m>2\), every rational critical value of \(f\) is an integer: a rational value at a root of \(H\) would force \(H^2\mid f-c\), impossible because \(2\deg H>m\); all other critical points are roots of unity and have algebraic-integer values. In particular,
\[
\boxed{f(X)-c\text{ is squarefree for every }c\in\mathbb Q\setminus\mathbb Z.}
\]
Any repeated roots at a rational level are roots of the explicitly known cyclotomic part \(C\), and each has multiplicity exactly two because \(f''\) has no zeros on the unit circle. This statement concerns separability of the level polynomial, not its irreducibility.


\clearpage

# Generic symmetric groups for full divisor-sign patterns

This is a consequence of the complete critical-value field theorem in
the chapter on critical values for every divisor-sign pattern. It does not require all critical
values to be distinct: the cyclotomic critical values may collide.

## Theorem

Let \(m>1\) be squarefree and let
\[
f(X)=\sum_{d\mid m}\epsilon_dX^d,
\qquad \epsilon_d\in\{-1,1\}\ \text{for every }d\mid m.
\]
For an indeterminate \(T\), both the arithmetic Galois group of
\(f(X)-T\) over \(\mathbb Q(T)\) and its geometric Galois group over
\(\overline{\mathbb Q}(T)\) are exactly \(S_m\), in their natural actions
on the \(m\) roots. The splitting field over \(\mathbb Q(T)\) has constant
field exactly \(\mathbb Q\).

This statement concerns the generic level parameter \(T\); it does not
assert a symmetric Galois group at every rational specialization.

## Inputs from the critical-value theorem

Write \(f'=CH\), where \(C\) is the complete cyclotomic part and \(H\)
is the irreducible noncyclotomic factor. For \(m>2\), the preceding proofs
give:

- \(D=\deg H>m/2\);
- for every root \(\alpha\) of \(H\),
  \(\mathbb Q(f(\alpha))=\mathbb Q(\alpha)\), so
  \([\mathbb Q(f(\alpha)):\mathbb Q]=D\);
- each such critical point is simple, its critical value is distinct
  from those of all other roots of \(H\), and its critical value is not
  the value at any root of \(C\).

Thus at least one critical value of \(f\) has precisely one critical
point above it, and that critical point has ramification index two.

## 1. There is no rational polynomial decomposition

Suppose, to the contrary, that
\[
f=g\circ h,\qquad g,h\in\mathbb Q[X],\qquad
a=\deg g\ge2,\quad b=\deg h\ge2.
\]
Then \(ab=m\), and
\[
f'=(g'\circ h)h'.
\]
Since \(H\) is irreducible and
\[
\deg h'=b-1\le m/2-1<D,
\]
it cannot divide \(h'\). Therefore \(H\mid g'(h(X))\).

Choose \(H(\alpha)=0\), and put \(\gamma=h(\alpha)\) and
\(\beta=f(\alpha)=g(\gamma)\). The equality \(g'(\gamma)=0\) implies
\[
[\mathbb Q(\beta):\mathbb Q]
\le[\mathbb Q(\gamma):\mathbb Q]
\le\deg g'=a-1\le m/2-1.
\]
This contradicts \([\mathbb Q(\beta):\mathbb Q]=D>m/2\). Hence no
such decomposition exists.

## 2. Arithmetic primitivity follows over the rational field

Let \(L\) be the splitting field of \(f(X)-T\) over \(\mathbb Q(T)\),
and write \(G=\operatorname{Gal}(L/\mathbb Q(T))\). The polynomial is
irreducible: in \(\mathbb Q[X,T]\) it has degree one in \(T\), and any
factor independent of \(T\) would have to divide its coefficient
\(-1\) of \(T\). Gauss's lemma then gives irreducibility over
\(\mathbb Q(T)\). Thus \(G\) is transitive.

If this action were imprimitive, the stabilizer of a nontrivial block
would lie strictly between a point stabilizer and \(G\). The Galois
correspondence would give a proper intermediate field
\[
\mathbb Q(f(X))\subsetneq E\subsetneq\mathbb Q(X).
\]
By the classical Lüroth theorem, \(E=\mathbb Q(h(X))\) for a rational
function \(h\in\mathbb Q(X)\). Hence \(f=g\circ h\) for another
\(g\in\mathbb Q(X)\), with both degrees greater than one.

These rational functions can be made polynomials over \(\mathbb Q\).
Indeed, the polynomial \(f\) has only one pole, namely infinity. Every
pole of \(g\) has a preimage under the nonconstant map \(h\), so \(g\)
has exactly one pole, whose entire preimage under \(h\) is infinity.
Because \(g\) is rational over \(\mathbb Q\), its unique pole is a
rational point of \(\mathbb P^1\). A rational Möbius transformation
sends that point to infinity. Composing \(h\) with that transformation
and \(g\) with its inverse gives two rational functions whose only pole
is infinity, hence two polynomials in \(\mathbb Q[X]\). This contradicts
part 1. Consequently \(G\) is primitive.

## 3. A transposition forces both groups to be symmetric

Choose a root \(\alpha\) of \(H\) and put \(\beta=f(\alpha)\). The
critical-value theorem ensures that no other critical point has value
\(\beta\). Since \(\alpha\) is a simple zero of \(f'\),
\[
f(X)-\beta=\frac{f''(\alpha)}2(X-\alpha)^2
 +O((X-\alpha)^3),\qquad f''(\alpha)\ne0.
\]
Local inertia above \(T=\beta\) therefore exchanges the two roots
coalescing at \(\alpha\) and fixes every other root. Equivalently, the
two local branches use \((T-\beta)^{1/2}\), while all other branches
are unramified. This gives a single transposition in the geometric
Galois group \(G_{\rm geom}\), and hence in \(G\).

A primitive permutation group containing a transposition is symmetric.
For completeness, take all conjugates of that transposition in \(G\),
and form the graph whose edges are their exchanged pairs. Its connected
components are a \(G\)-invariant partition. An edge exists, so primitivity
forces the graph to be connected. The transpositions along a connected
graph generate the full symmetric group. Thus \(G=S_m\).

The geometric group is normal in the arithmetic group. Since
\(G_{\rm geom}\) contains one transposition and is normal in \(S_m\),
it contains every conjugate transposition; these generate \(S_m\).
Therefore \(G_{\rm geom}=S_m\) as well. The standard constants exact
sequence then shows \(L\cap\overline{\mathbb Q}=\mathbb Q\).

For the omitted degree \(m=2\), one has
\(f=\epsilon_1X+\epsilon_2X^2\). Its discriminant in \(X\) is
\(1+4\epsilon_2T\), which is nonsquare over both \(\mathbb Q(T)\)
and \(\overline{\mathbb Q}(T)\). Both groups are \(S_2\), and the
constant field is again \(\mathbb Q\). This completes every degree.



\clearpage

# Generic groups after every power substitution

This appendix extends the generic symmetric-group theorem for full signed
divisor sums. It permits coincident cyclotomic critical values and double
cyclotomic zeros. It does not assert that every critical value is distinct,
and it makes no historical-priority claim.

Let \(m>1\) be squarefree, let
\[
f(X)=\sum_{d\mid m}\epsilon_dX^d,\qquad \epsilon_d\in\{\pm1\},
\]
and let \(u\ge1\). Using the complete critical-core and generic \(S_m\)
theorems, the argument below proves
\[
G_{\rm geom}(f(X^u)-T)=C_u^m\rtimes S_m,
\]
\[
G_{\rm arith}(f(X^u)-T)
=C_u^m\rtimes\bigl(S_m\times(\mathbb Z/u\mathbb Z)^\times\bigr),
\]
with the natural affine action on the \(m\) blocks of \(u\) roots and
constant field exactly \(\mathbb Q(\mu_u)\).

When \(u=1\), the assertion is precisely the already proved generic
\(S_m\) theorem and its constant-field conclusion. Henceforth assume
\(u\ge2\). These statements concern a transcendental parameter \(T\),
not every rational specialization of it.

The extra point, compared with the Morse case, is that \(f\) can have
double cyclotomic zeros. Thus an inertia element at zero need not initially
be an isolated \(u\)-cycle.

## Geometric kernel

Work over \(\mathbb C(T)\). Let \(y_1,\ldots,y_m\) be the roots of
\(f(Y)-T\), let \(E\) be their splitting field, and choose
\(\alpha_i^u=y_i\). Let \(L\) be the splitting field after the power
substitution. The already proved generic theorem gives
\(\operatorname{Gal}(E/\mathbb C(T))=S_m\). Consequently
\[
G=\operatorname{Gal}(L/\mathbb C(T))
\le A\rtimes S_m,\qquad A=(\mathbb Z/u\mathbb Z)^m,
\]
and its projection onto \(S_m\) is surjective. Write
\(N=\operatorname{Gal}(L/E)\le A\).

Use the convention
\[
(v,\sigma)(w,\rho)=(v+\sigma w,\sigma\rho),
\qquad (\sigma w)_j=w_{\sigma^{-1}(j)}.
\]
Conjugation on the translation subgroup depends only on the permutation,
so \(N\) is invariant under the full coordinate-permutation action of
\(S_m\).

The derivative factorization \(f'=CH\) gives
\(\deg C\le m/P-1\), where \(P\) is the largest prime dividing \(m\).
Every multiple zero of \(f\) is a cyclotomic critical point: the
noncyclotomic critical values are nonzero. Such a zero is exactly double,
because \(f''\) is nonzero on the unit circle. If there are \(k\) double
zeros, then \(k\le\deg C\); all remaining zeros are simple. For \(m>2\),
there are therefore at least
\[
m-2k\ge m-2(m/P-1)\ge3
\]
simple zeros. One of them is zero, since the coefficient of \(X\) in
\(f\) is \(\pm1\).

Choose the local labels at \(T=0\) as follows. The branch \(y_i\)
through zero is unramified and has a simple zero, so adjoining its
\(u\)-th roots gives one \(u\)-cycle. Each double nonzero zero exchanges
two core branches; a single analytic \(u\)-th root function in a small
disk around that nonzero zero gives compatible labels on the two
branches. Simple nonzero zeros are unramified. Thus local inertia has an
element
\[
t=(e_i,\tau),
\]
where \(\tau\) is a product of disjoint transpositions and fixes all
the simple-zero blocks. In particular, \(\tau(i)=i\) and
\[
t^2=(2e_i,1).
\]
Conjugating by elements projecting to \(S_m\) gives
\(2A\subseteq N\). For odd \(u\), this already gives \(N=A\).

Suppose \(u\) is even. Reduce \(N\) modulo two, obtaining an
\(S_m\)-invariant subspace \(\overline N\le\mathbb F_2^m\). Choose
two further simple-zero blocks \(j,k\), distinct from \(i\). Let
\(g=(w,\sigma)\in G\) project to \(\sigma=(ij)\). Since \(\tau\)
fixes \(i,j\), these permutations commute. Direct multiplication gives
\[
\begin{aligned}
tgt^{-1}&=(e_i+\tau w-e_j,\sigma),\\
[t,g]=tgt^{-1}g^{-1}&=(e_i-e_j+(\tau-1)w,1)\in N.
\end{aligned}
\]
Its coordinates at \(i,j,k\) are \(1,-1,0\), so its reduction modulo
two is nonconstant. Any permutation-invariant binary subspace containing
a nonconstant vector contains every vector \(e_a+e_b\): subtract the
image of that vector under a transposition exchanging unequal
coordinates, then conjugate. Hence \(\overline N\) contains the
even-sum subspace.

It cannot equal that even-sum subspace. Otherwise
\[
\delta=\prod_{i=1}^m\alpha_i^{u/2}
\]
would be fixed by \(N\), and hence would belong to \(E\). But
\(\delta^2=\prod y_i=cT\) for a nonzero constant \(c\), so
\(\sqrt T\in E\). The unique quadratic subfield of an \(S_m\)
splitting field is generated by the square root of its discriminant:
the Vandermonde product transforms by the sign character, and the sign
character is the unique nontrivial map \(S_m\to C_2\), since all
transpositions are conjugate and generate \(S_m\).
Thus \(\operatorname{Disc}_Y(f(Y)-T)/T\) would be a square in
\(\mathbb C(T)\). This is impossible: any noncyclotomic critical value
\(\beta\ne0\) is a simple zero of that discriminant, because it has
exactly one simple critical point above it. The quotient has odd
valuation at \(T=\beta\), whereas every rational-function square has
even valuation at every point.

Therefore \(\overline N=\mathbb F_2^m\). Together with \(2A\subseteq N\),
this gives \(N=A\). Since \(G\) projects onto \(S_m\) and contains
the whole translation kernel, its order is the order of the ambient
\(A\rtimes S_m\); hence it is that entire group.

For \(m=2\), both zeros of \(f\) are simple, so \(\tau=1\) and
\(t=(e_i,1)\) itself lies in the kernel. Conjugation immediately gives
the full kernel for every \(u\). This handles the only degree omitted
by the three-simple-zero argument.

## Arithmetic group and constants

The arithmetic group embeds in
\[
A\rtimes\bigl(S_m\times(\mathbb Z/u\mathbb Z)^\times\bigr),
\]
since an automorphism permutes the \(m\) core roots and acts on all
\(u\)-th roots of unity by one common unit exponent. The splitting field
contains \(\mu_u\), as ratios of the roots in any one block. Restriction
onto \(\mathbb Q(\mu_u)\) is surjective, so the arithmetic group has
order at least
\[
|G_{\rm geom}|\varphi(u)=u^m m!\varphi(u).
\]
This is the order of the displayed ambient group. Equality follows,
and the quotient by the geometric group has order \(\varphi(u)\).
Consequently the full constant field is exactly \(\mathbb Q(\mu_u)\).

## An abstract form of the argument

The same geometric proof applies to any polynomial \(f\) of degree
\(m\ge3\) over an algebraically closed field of characteristic zero,
provided its generic group is \(S_m\), zero is a simple root, every
multiple zero is double, at least three zeros are simple, and
\(\operatorname{Disc}(f(X)-T)/T\) is nonsquare in the rational function
field. It then gives \(C_u\wr S_m\) for every \(u\ge1\).
For a polynomial defined over \(\mathbb Q\), the same arithmetic order
argument gives the displayed affine group and constant field.
An isolated nonzero simple critical value suffices for the nonsquare
condition. The full signed divisor-sum family satisfies every one of
these hypotheses by the preceding irreducibility and critical-core
theorems. Over an arbitrary algebraically closed characteristic-zero
constant field, the local labeling is obtained by formal power-series
and Puiseux expansions: units at a nonzero root have formal \(u\)-th
roots, a double root uses \(T^{1/2}\), and the simple zero branch uses
\(T^{1/u}\). These give the same inertia element without an analytic
embedding into \(\mathbb C\).



\clearpage

# Weights with higher prime valuations

This note extends the weighted theorem proved in the necklace derivative chapter. The squarefree-weight theorem remains the main statement because its hypotheses are simpler and give irreducibility after every power substitution directly.

## 1. A norm lemma for power substitution

**Lemma.** Let \(H\in\mathbb Z[X]\) be monic and irreducible, of positive degree \(d\), with nonzero constant coefficient. Let
\[
g=\gcd\{v_\ell(H(0)):\ell\mid H(0)\}.
\]
Assume \(|H(0)|>1\). If \(u\ge1\) and \(\gcd(u,g)=1\), then \(H(X^u)\) is irreducible over \(\mathbb Q\). In particular, \(g=1\) implies irreducibility for every \(u\ge1\).

**Proof.** Let \(\beta\) be a root of \(H(X^u)\), set \(\alpha=\beta^u\), \(K=\mathbb Q(\alpha)\), and \(L=\mathbb Q(\beta)\). Then \([K:\mathbb Q]=d\), while
\[
h=[L:K]\le u
\]
because \(\beta\) satisfies \(X^u-\alpha\) over \(K\). Taking field norms to \(\mathbb Q\) gives
\[
N_{L/\mathbb Q}(\beta)^u
=N_{L/\mathbb Q}(\alpha)
=N_{K/\mathbb Q}(\alpha)^h
=\bigl((-1)^dH(0)\bigr)^h.
\]
The norm on the left is a nonzero rational number; indeed it is an integer because \(\beta\) is integral. Taking the \(\ell\)-adic valuation shows that
\[
u\mid h\,v_\ell(H(0))
\qquad(\ell\mid H(0)).
\]
Consequently \(u\mid hg\). The hypothesis \(\gcd(u,g)=1\) implies \(u\mid h\), whence \(h=u\). Thus \([L:\mathbb Q]=du=\deg H(X^u)\), proving irreducibility. \(\square\)

The same proof works for an irreducible polynomial with nonzero constant and leading coefficients by using the prime valuations of the rational norm of a root. The monic formulation above is sufficient here.

## 2. Weighted theorem with nonsquarefree coefficients

Let \(t\ge1\). Let \(q_1,\ldots,q_t\ge2\) be pairwise coprime integers. Let \(a_1,\ldots,a_t\) be nonzero integers such that \(|a_i|\ge2\) and the integers \(|a_i|\) are pairwise coprime. Define
\[
M=\prod_{i=1}^tq_i,\qquad A_0=\prod_{i=1}^ta_i,
\qquad
F(X)=\sum_{I\subseteq\{1,\ldots,t\}}
(-1)^{t-|I|}\left(\prod_{i\in I}a_i\right)
X^{\prod_{i\in I}q_i-1}.
\]
In particular, \(F(0)=(-1)^t\) and \(\deg F=M-1\). Put
\[
L_i=M-M/q_i.
\]
Assume that, for every \(i\) and every prime \(\ell\mid a_i\),
\[
\boxed{\gcd\bigl(v_\ell(a_i),L_i\bigr)=1.}
\tag{1}
\]
Then \(F\) is irreducible over \(\mathbb Q\).

More generally, write
\[
g=\gcd\{v_\ell(A_0):\ell\mid A_0\}.
\]
For every \(u\ge1\) satisfying \(\gcd(u,g)=1\), the polynomial \(F(X^u)\) is irreducible. Thus \(g=1\) gives strong irreducibility of \(F\).

### Proof of irreducibility at \(u=1\)

The cyclotomic trace argument in the main theorem does not require squarefree weights: \(|a_i|\ge2\) is enough. Hence \(F\) has no root of unity. Likewise, its complex root bound and the estimate
\[
B:=\prod_i(1+1/|a_i|)-1<2^{Q/8},\qquad Q=\max_iq_i,
\tag{2}
\]
require only the pairwise coprimality of the absolute weights and of the exponent steps. It remains to replace the local valuation argument that used squarefreeness.

Fix \(i\), a prime \(\ell\mid a_i\), and set \(e=v_\ell(a_i)\). Every nonzero coefficient of \(F\) has valuation either \(0\) or \(e\): the latter occurs exactly when its subset contains \(i\). The highest degree carrying a valuation-zero coefficient is
\[
d_i=M/q_i-1,
\]
while the leading degree is \(N=M-1\). At any root \(\alpha\), a positive value of \(v_\ell(\alpha)\) is impossible because the constant coefficient would be the unique term of least valuation. If \(s=v_\ell(\alpha)<0\), the unique least valuation among the coefficient-unit terms is \(d_is\), and the unique least valuation among the valuation-\(e\) terms is \(e+Ns\). Cancellation forces
\[
d_is=e+Ns,\qquad s=-e/L_i.
\]
Thus all roots have valuation either \(0\) or \(-e/L_i\). Their product has valuation \(-e\), so exactly \(L_i\) roots, counted with multiplicity, have negative valuation.

By Gauss's lemma factor \(F\), up to its overall sign, into primitive integral irreducible factors with positive leading coefficients. Each factor has constant coefficient \(\pm1\). Let such a factor have leading coefficient of \(\ell\)-adic valuation \(k\), where \(0\le k\le e\). Its root product has valuation \(-k\), so the number of its roots of valuation \(-e/L_i\) is
\[
\frac{kL_i}{e}\in\mathbb Z.
\]
Hypothesis (1) gives \(e\mid k\), and therefore \(k=0\) or \(k=e\). A factor whose leading coefficient is divisible by \(\ell\) consequently contains all \(L_i\) negative-valuation roots. Its degree is at least
\[
L_i\ge M/2>(M-1)/2=N/2.
\]
There can be only one nonmonic irreducible factor. Every prime in the leading coefficient \(A_0\), with its full exponent, must occur in that same factor. Taking \(i\) with \(q_i=Q\) shows that it has degree at least \(M-M/Q\), leaving every monic factor with degree
\[
d\le M/Q-1<M/Q.
\tag{3}
\]

The remainder of the main proof now applies without alteration. For completeness, a monic irreducible factor of degree one would have root \(\pm1\), already excluded. For a monic irreducible factor of degree \(d>1\), Dimitrov's house bound gives a root \(\beta\) with
\[
R=|\beta|\ge2^{1/(4d)}>1.
\]
Let \(q_0=\min_iq_i\). The triangle inequality in \(F(\beta)=0\) gives
\[
R^{M(1-1/q_0)}\le B.
\]
If \(B\le1\), this is impossible. Otherwise, using (2),
\[
\log R\le \frac{2\log B}{M}<\frac{Q\log2}{4M},
\]
whereas (3) and the house bound give
\[
\log R\ge\frac{\log2}{4d}>\frac{Q\log2}{4M}.
\]
This contradiction excludes every monic factor. The unique nonmonic factor is therefore all of \(F\), proving irreducibility.

### Proof after power substitution

The reciprocal polynomial
\[
H(X)=\frac{X^{M-1}F(1/X)}{F(0)}
\]
is monic, integral, and irreducible, with constant coefficient \(A_0/F(0)\). Apply the norm lemma, then take reciprocals. This proves the assertion for every \(u\) with \(\gcd(u,g)=1\). \(\square\)

## 3. A nonsquarefree example

Take \((q_1,q_2)=(2,3)\) and \((a_1,a_2)=(4,27)\). Here
\[
M=6,\quad L_1=3,\quad L_2=4,
\quad v_2(a_1)=2,\quad v_3(a_2)=3.
\]
The required coprimalities are \(\gcd(2,3)=\gcd(3,4)=1\), and the gcd of the leading-coefficient valuations is \(\gcd(2,3)=1\). Hence
\[
\boxed{108X^{5u}-27X^{2u}-4X^u+1}
\]
is irreducible over \(\mathbb Q\) for **every** positive integer \(u\).

This extension is a sufficient criterion. It makes no assertion that its valuation coprimality assumptions are necessary.


\clearpage

# Signed divisor operators and their discriminants

This is a concise extension of the necklace critical-value chapter, using the signed version of the weighted irreducibility theorem. It does not require a separate argument for each sign choice.

## Statement

Let \(t\ge1\), and let \(q_1,\ldots,q_t\ge2\) be pairwise coprime squarefree integers. Thus
\[
M=\prod_{i=1}^tq_i
\]
is squarefree, although the individual steps \(q_i\) may be composite. Choose arbitrary signs \(\sigma_i\in\{-1,1\}\), and put
\[
q_I=\prod_{i\in I}q_i,\qquad
\sigma_I=\prod_{i\in I}\sigma_i,
\qquad
f(X)=\sum_{I\subseteq\{1,\ldots,t\}}\sigma_I X^{q_I}.
\]
The empty subset contributes \(X\). An overall sign may also be applied to \(f\) without changing any conclusion below.

Then:

1. \(f'(X^u)\) is irreducible over \(\mathbb Q\) for every \(u\ge1\).
2. For every critical point \(\alpha\) of \(f\),
   \[
   \mathbb Q(f(\alpha))=\mathbb Q(\alpha).
   \]
3. \(f\) has \(M-1\) simple critical points with distinct, nonzero critical values. In particular, \(f\) is Morse and all its zeros are simple.
4. \(\operatorname{Disc}_X(f(X)-T)\) is irreducible in \(\mathbb Q[T]\), of degree \(M-1\).

The generic group conclusion in the generic necklace group chapter also applies to \(f(X^u)-T\), with \(m\) replaced by \(M\): its geometric group is \(C_u^M\rtimes S_M\), its arithmetic group is \(C_u^M\rtimes(S_M\times(\mathbb Z/u\mathbb Z)^\times)\), and its constant field is \(\mathbb Q(\mu_u)\).

## Proof of the extension

For part 1, use the weighted theorem with
\[
a_i=-\sigma_iq_i.
\]
Its polynomial is \((-1)^t f'(X)\). The absolute weights \(|a_i|=q_i\) satisfy all the squarefreeness and coprimality requirements. Hence the entire derivative is strongly irreducible.

The remaining argument uses exactly the field-degree mechanism of the necklace critical-value theorem. We record the quantities that make it work for composite steps. Put
\[
h=\gcd_{1\le i\le t}(q_i-1),\qquad
L_i=M-M/q_i.
\]
Every \(q_I\equiv1\pmod h\), so
\[
f(X)=XR(X^h),\qquad
f'(X)=B(X^h),\qquad
B(Z)=R(Z)+hZR'(Z).
\]
The derivative irreducibility implies that \(B\) is irreducible of degree \((M-1)/h\).

First, a critical point \(\alpha\) cannot have \(f(\alpha)=0\). Otherwise irreducibility of \(f'\) would imply
\[
f(X)=(X/M+b)f'(X).
\]
Constant coefficients force \(b=0\), while the coefficients of \(X\) would give \(1=1/M\), impossible. Thus \(f\) is squarefree and every critical value is nonzero.

Fix a prime \(\ell\mid q_i\). The derivative coefficients have \(\ell\)-adic valuation one exactly when their subset contains \(i\), and valuation zero otherwise. The local argument in the weighted theorem therefore gives exactly \(L_i\) critical roots of valuation \(-1/L_i\), with all the others of valuation zero. At a negative-valuation root, the leading term of \(f\) is uniquely of least valuation because every nonzero coefficient of \(f\) equals \(1\) or \(-1\). Hence
\[
v_\ell(f(\alpha))=M v_\ell(\alpha)<0.
\]
At a valuation-zero critical root, the critical value has nonnegative valuation.

Now set
\[
z=\alpha^h,\quad \beta=f(\alpha)=\alpha R(z),\quad
w=\beta^h=zR(z)^h,\quad K_0=\mathbb Q(z),
\]
and let \(c=[K_0:\mathbb Q(w)]\). Among the \((M-1)/h\) conjugates of \(z\), exactly \(L_i/h\) give negative valuation for the corresponding conjugate of \(w\). Since every embedding of \(\mathbb Q(w)\) extends to precisely \(c\) embeddings of \(K_0\),
\[
c\mid (M-1)/h,\qquad c\mid L_i/h\quad(1\le i\le t).
\]
The elementary identity
\[
\gcd(M-1,L_1,\ldots,L_t)=h
\]
now gives \(c=1\). To verify the identity, note that \(h\) divides every displayed integer. Conversely, any common divisor \(g\) is coprime to \(M\); the congruences \(M\equiv M/q_i\equiv1\pmod g\) force \(q_i\equiv1\pmod g\), so \(g\mid h\).

Thus \(K_0=\mathbb Q(w)\subseteq\mathbb Q(\beta)\). Since \(\beta\ne0\), one has \(R(z)\ne0\), and
\[
\alpha=\beta/R(z)\in\mathbb Q(\beta).
\]
This proves part 2. Because \(f'\) is irreducible of degree \(M-1\), each critical value has that same degree; its \(M-1\) conjugates are precisely the values at the \(M-1\) critical points. They are therefore distinct, proving part 3. The resultant expression for the discriminant is a nonzero rational constant times the product of \(T-f(\alpha)\) over critical points; that product is one irreducible minimal polynomial, proving part 4.

The generic-group proof uses only the Morse property and the fact that zero is a regular value with a simple preimage at \(X=0\). Both properties have just been proved, so that result follows as stated.

## Two concrete specializations

For a squarefree integer \(m>1\), take its prime factors as the steps and take every sign positive. This gives the divisor-sum polynomial
\[
A_m(X)=\sum_{d\mid m}X^d.
\]
The complete conclusions include
\[
\boxed{\sum_{d\mid m}dX^{u(d-1)}
\text{ is irreducible for every }u\ge1,}
\]
and irreducibility of \(\operatorname{Disc}_X(A_m(X)-T)\) for every squarefree \(m>1\). The squarefree restriction is part of this statement; no claim is made here for divisor-sum polynomials at arbitrary nonsquarefree indices.

For a composite-step example, take \((q_1,q_2)=(6,35)\) and \(\sigma_1=\sigma_2=-1\). Then
\[
f(X)=X^{210}-X^{35}-X^6+X.
\]
Its derivative remains irreducible after every positive power substitution; its 209 critical values are distinct and each generates the field of its corresponding critical point; and its discriminant in the level parameter is irreducible of degree 209.


\clearpage

# Generic necklace groups

The atlas already labels the complete generic-group statement below as proved. This note supplies an alternative proof from the derivative and critical-value theorems established in the accompanying notes. It makes no priority claim, and it does not identify the splitting group of the derivative polynomial itself.

Let
\[
P_n(X)=\sum_{d\mid n}\mu(d)X^{n/d},
\qquad m=\operatorname{rad}(n),\qquad u=n/m.
\]
Write \(C_u=\mathbb Z/u\mathbb Z\), with \(C_1\) the trivial group.

**Theorem.** For every \(n>1\), the geometric and arithmetic Galois groups of \(P_n(X)-T\), where \(T\) is transcendental, are respectively
\[
\boxed{G_{\mathrm{geom}}=C_u^m\rtimes S_m,}
\]
\[
\boxed{G_{\mathrm{arith}}=
C_u^m\rtimes\bigl(S_m\times(\mathbb Z/u\mathbb Z)^\times\bigr).}
\]
Here \(S_m\) permutes the \(m\) cyclic coordinates, while a unit modulo \(u\) multiplies all coordinates by the same unit. The constant field of the arithmetic splitting field is exactly \(\mathbb Q(\mu_u)\). At \(n=1\), the polynomial is \(X-T\) and both groups are trivial.

## 1. Squarefree cores

The preceding critical-value theorem proves that, for every squarefree \(m>1\), \(P_m\) has \(m-1\) simple critical points with distinct critical values. Thus \(P_m\) is a Morse polynomial. The classical Morse-monodromy theorem gives
\[
\operatorname{Gal}(P_m(X)-T/\overline{\mathbb Q}(T))=S_m.
\tag{1}
\]
For a published formulation and proof, see D. Kreso, *On common values of lacunary polynomials at integer points*, New York J. Math. **21** (2015), 987–1001, Theorem 2.6 and the discussion following it:

<https://nyjm.albany.edu/j/2015/21-45p.pdf>.

For clarity, the characteristic-zero monodromy argument is short. The map \(P_m:\mathbb P^1(\mathbb C)\to\mathbb P^1(\mathbb C)\) gives a connected covering away from its branch values. Each finite branch value has exactly one ramified preimage, of ramification index two, and hence its local monodromy is a transposition. The loops around finite branch values generate the fundamental group of the affine line minus those values. Their monodromy permutations therefore generate the whole transitive monodromy group. A group generated by transpositions is the product of symmetric groups on the connected components of the graph whose edges are those transpositions; transitivity makes that graph connected. The group is consequently \(S_m\). The equivalence of complex monodromy and the geometric Galois group yields (1).

Since the arithmetic group acts on the same \(m\) roots and contains the geometric group, the arithmetic group is also \(S_m\).

## 2. A single local cycle gives every cyclic coordinate

Use \(P_n(X)=P_m(X^u)\). Let \(y_1,\ldots,y_m\) be the roots of \(P_m(Y)-T\), choose \(x_i\) with \(x_i^u=y_i\), and fix a primitive \(u\)-th root of unity \(\zeta\). The roots of \(P_n(X)-T\) are
\[
x_{i,j}=\zeta^j x_i,
\qquad 1\le i\le m,\quad j\in\mathbb Z/u\mathbb Z.
\]
The geometric group preserves the \(m\) blocks indexed by \(i\), acts within each block by a cyclic translation, and induces the full \(S_m\) on the blocks by (1). Thus
\[
G_{\mathrm{geom}}\le C_u^m\rtimes S_m,
\]
with surjective projection to \(S_m\).

The earlier squarefreeness proposition proves that all zeros of \(P_m\) are simple. In particular, \(P_m(0)=0\), \(P_m'(0)=\mu(m)\ne0\), and zero is not a critical value. Near \(T=0\), exactly one root of \(P_m(Y)-T\) has the form
\[
y_1(T)=T/\mu(m)+O(T^2).
\]
Its \(u\)-th roots are cyclically permuted by a small loop around \(T=0\). Each other root \(y_i(T)\) is a nonvanishing analytic function near zero and has \(u\) locally single-valued analytic \(u\)-th roots. The loop therefore acts as one \(u\)-cycle in the first block and fixes every point of every other block. For \(u=1\), this says that the cyclic coordinate is trivial.

Conjugate this single-coordinate cycle by group elements sending the first block to each of the other blocks. This produces a generator of the cyclic group in each coordinate. Their supports are disjoint, so they generate the full direct product \(C_u^m\). Together with the surjective block action, this proves
\[
G_{\mathrm{geom}}=C_u^m\rtimes S_m.
\tag{2}
\]

## 3. Arithmetic group and exact constants

Let \(L\) be the splitting field over \(\mathbb Q(T)\). It contains \(\zeta\), because the ratio of two adjacent roots within any block is \(\zeta\). Every arithmetic automorphism acts on the labels above as
\[
(i,j)\longmapsto\bigl(\sigma(i),a j+k_i\bigr),
\]
where \(\sigma\in S_m\), \(k_i\in\mathbb Z/u\mathbb Z\), and one common unit \(a\in(\mathbb Z/u\mathbb Z)^\times\) records its action on \(\zeta\). Hence
\[
|G_{\mathrm{arith}}|\le u^m m!\varphi(u).
\tag{3}
\]

The restriction map to \(\mathbb Q(\zeta)\) is onto its Galois group, which has order \(\varphi(u)\). Its kernel contains the geometric subgroup, whose order is \(u^m m!\) by (2). Thus the reverse inequality holds in (3). Equality forces the arithmetic group to be the full group of the displayed affine block permutations, namely
\[
C_u^m\rtimes\bigl(S_m\times(\mathbb Z/u\mathbb Z)^\times\bigr).
\]
It also forces the kernel of the cyclotomic restriction map to be precisely the geometric group. By the standard constant-field exact sequence for a finite Galois extension of \(\mathbb Q(T)\), its fixed constants are therefore exactly \(\mathbb Q(\zeta)\). This proves the theorem.

## 4. Scope of the conclusion

Generic irreducibility itself is elementary: for any nonconstant \(f\in\mathbb Q[X]\), \(f(X)-T\) is irreducible in \(\mathbb Q(T)[X]\), since a factorization in \(\mathbb Q[X,T]\) would have one factor independent of \(T\), which would then divide its coefficient \(-1\). The stronger result above determines the full splitting groups for this particular family.

The parameter \(T\) remains transcendental throughout. No statement here asserts that all rational or integral specializations \(P_n(X)-c\) are irreducible, or that the derivative has symmetric splitting group.


\clearpage

# Sources, scope, and verification

## Correspondence with the Atlas

The [Polynomial Families catalogue](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html) was read on 11 December 2026. The following distinctions are relevant to the complete proofs in this report.

| Atlas entry | Status of the displayed assertion there | Exact conclusion proved here |
|---|---|---|
| [Necklace, derivative residual](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-necklace-derivative-residual) | Uniform strong irreducibility attributed to a supplied manuscript, “Attachment 8” | An independent proof for every index, together with weighted and signed extensions |
| [Cubic-step exponential sections](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-cubic-step-exponential-residuals) | Irreducibility and group conclusions stated for \(m\equiv2\pmod4\), \(r=0,1\) | Irreducibility for every \(m\ge1\), every denominator step \(d\ge2\), every \(0\le r\le d\), every power substitution, and arbitrary integer middle coefficients with unit endpoints |
| [Cosine and hyperbolic cosine sections](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-cosine-and-hyperbolic-cosine-taylor-polynomials) and [sine and hyperbolic sine sections](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-sine-and-hyperbolic-sine-taylor-polynomials) | Irreducibility already proved for every stated index | Included as specializations of the uniform factorial theorem |
| [Factorial trinomials at prime indices](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-factorial-trinomials-prime-index) | Irreducibility already proved in the stated prime-index range | The factorial theorem allows arbitrary denominator step, every natural residue, and an arbitrary integer middle coefficient |
| [Newman pentanomials](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials.html#item-newman-pentanomials) | A general family, with particular complete subfamilies | Complete factorization for every polynomial with support \(\{0,a,b,N-a,N\}\), \(0<a<b<N-a\), \(N\ne2b\), including every power substitution |

The necklace derivative assertion already has manuscript provenance in the Atlas. No public title or accessible copy identifying “Attachment 8” was located in this search. The proof supplied here is therefore described as independent. A complete proof and an assertion of first discovery are different matters.

The factorial theorem extends the exact irreducibility ranges above. It does not change the hypotheses of their separate Galois-group theorems. The Newman theorem concerns the full displayed three-parameter family; its irreducibility assertion is already covered by Filaseta--Solan, and its elementary proof and exact cyclotomic factor description are supplied here.

## External theorems actually used

**Dimitrov's house bound.** Vesselin Dimitrov, *A proof of the Schinzel--Zassenhaus conjecture on polynomials*, [arXiv:1912.12545](https://arxiv.org/abs/1912.12545), Theorem 1. A nonzero noncyclotomic algebraic integer of degree \(d>1\) has house at least \(2^{1/(4d)}\). The [Annals acceptance record](https://annals.math.princeton.edu/articles/22975) records acceptance on 27 August 2026. This is the deep input for the necklace, weighted, and signed derivative arguments. Degree one is handled directly.

**Faulkner's prime divisor theorem.** M. Faulkner, *On a theorem of Sylvester and Schur*, Journal of the London Mathematical Society **41** (1966), 107--110, DOI [10.1112/jlms/s1-41.1.107](https://doi.org/10.1112/jlms/s1-41.1.107). If \(K\ge2\), \(p_K\) is the least prime greater than \(2K\), and \(M\ge p_K\), then \(\binom{M}{K}\) has a prime divisor at least \(p_K\), apart from \((M,K)=(9,2),(10,3)\). The full original article was not accessible in this session; this exact formulation was checked in the opening of Hanson's primary paper and independently against P. Erdős, *Some problems in number theory*, printed p. 407, [author archive PDF](https://www.renyi.hu/~p_erdos/1971-23.pdf). The condition \(M\ge p_K\) is retained throughout the proof.

**Nagura's prime interval theorem.** Jitsuro Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy **28** (1952), 177--181, DOI [10.3792/pja/1195570997](https://doi.org/10.3792/pja/1195570997), [original PDF](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf). The theorem on p. 180 includes the assertion that for every real \(x\ge8\), some prime lies strictly between \(x\) and \(3x/2\). The proof uses precisely this case. The short interval assertion for the seven smaller integers is checked explicitly.

**Hanson's prime divisor theorem.** D. Hanson, *On a theorem of Sylvester and Schur*, Canadian Mathematical Bulletin **16** (1973), 195--199, DOI [10.4153/CMB-1973-035-3](https://doi.org/10.4153/CMB-1973-035-3), [publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7A13C0E854FA6A796BC3130C05497E18/S0008439500060100a.pdf/on-a-theorem-of-sylvester-and-schur.pdf). A block of \(k\) consecutive integers greater than \(k\) has a prime factor greater than \(3k/2\), apart from the three blocks \((3,4)\), \((8,9)\), and \((6,7,8,9,10)\). This is used in the denominator-step-one classification, with every exception checked. The principal all-residue theorem uses Faulkner and Nagura instead.

**Classical background inputs.** The zeroth-factorial and denominator-step-one chapters use Bertrand's postulate to find a prime occurring once in a factorial. The principal all-residue proof obtains its prime directly from the interval consequence of Nagura already established there. The zeroth-factorial chapter also uses the Sylvester--Schur theorem: the product of \(k\) consecutive integers greater than \(k\) has a prime divisor greater than \(k\). Gauss's lemma, Legendre's formula, field norms, cyclotomic field degrees, and resultant identities are used in their standard forms. The optional group corollaries use Lüroth's theorem and standard monodromy and constant-field theory; the disk diagnostic uses Rouché's theorem. All specialized deductions from these inputs are displayed in the proofs.

**Erdős--Selfridge's product theorem.** P. Erdős and J. L. Selfridge, *The product of consecutive integers is never a power*, Illinois Journal of Mathematics **19** (1975), 292--301, Theorem 1, [author archive PDF](https://www.renyi.hu/~p_erdos/1975-46.pdf). The general factorial-ratio norm corollary uses their theorem that a product of at least two consecutive positive integers is not a perfect power. It follows that an irreducible polynomial whose absolute endpoint ratio is such a product remains irreducible after every monomial substitution. This separate corollary handles arbitrary shifts; the principal irreducibility theorem retains its elementary prime-once step.

## Related primary literature and attribution

1. **Martha Allen and Michael Filaseta**, *A generalization of a second irreducibility theorem of I. Schur*, Acta Arithmetica **109** (2003), 65--79, [author PDF](https://people.math.sc.edu/filaseta/papers/schurpap2.pdf). This gives the classical factorial-basis setting and a substantially more general shifted-factorial theorem. Its unit-endpoint specialization omits degree eight and the Mersenne degrees. The bounded-coefficient chapters resolve these cases in their full stated coefficient ranges.

2. **Anuj Jakhar and Ravi Kalwaniya**, *An extension of a second irreducibility theorem of I. Schur*, [arXiv:2306.03294](https://arxiv.org/abs/2306.03294). Theorem 1.1 records Schur's shifted theorem with those exceptional degrees. The paper studies a different composition extension. Its cubic example is consistent with the exceptions classified here.

3. **Evan M. Bullock and Christopher W. Davis**, *Strong coprimality and strong irreducibility of Alexander polynomials*, Topology and its Applications **159** (2012), 133--143, DOI [10.1016/j.topol.2011.08.019](https://doi.org/10.1016/j.topol.2011.08.019), [arXiv:1105.2590](https://arxiv.org/abs/1105.2590). Corollary 4.2 gives the prime-once sufficient condition for strong irreducibility. The norm proof in this report is explicit, and also permits a gcd-one collection of norm valuations.

4. **John Abbott**, *Bounds on factors in* \(\mathbb Z[x]\), [arXiv:0904.3057](https://arxiv.org/abs/0904.3057), Lemma 8.1. This provides related established norm obstructions for power substitutions. The norm principle is not presented as historically new.

5. **Michael Filaseta and Ikhalfani Solan**, *An extension of a theorem of Ljunggren*, Mathematica Scandinavica **84** (1999), 5--10, DOI [10.7146/math.scand.a-13928](https://doi.org/10.7146/math.scand.a-13928), [publisher PDF](https://journals.msp.org/mscand/article/download/968/967/999). Theorem 1 gives at most one nonreciprocal irreducible factor of a Newman pentanomial. The introduction specifies the symmetric-support class treated here. Our argument proves its conclusion directly and identifies its entire cyclotomic part.

6. **Trevor Hyde**, *Cyclotomic factors of necklace polynomials*, Acta Arithmetica **204** (2022), 287--316, DOI [10.4064/aa210304-11-5](https://doi.org/10.4064/aa210304-11-5), [arXiv:1811.08601](https://arxiv.org/abs/1811.08601). This is primary context for necklace operators and cyclotomic factors. It is not invoked as a source for derivative irreducibility.

7. **Sunil K. Chebolu, Jan Mináč, Tung T. Nguyen, and Nguyễn Duy Tân**, *Analytic Properties of Necklace Polynomials*, [arXiv:2605.11445](https://arxiv.org/abs/2605.11445). The paper studies real analytic properties of necklace polynomials and their logarithmic derivatives. It provides relevant context, rather than the arithmetic derivative theorem proved here.

8. **Dijana Kreso**, *On common values of lacunary polynomials at integer points*, New York Journal of Mathematics **21** (2015), 987--1001, Theorem 2.6, [journal PDF](https://nyjm.albany.edu/j/2015/21-45p.pdf). This states the classical Morse-polynomial monodromy conclusion used in the optional generic-group corollary. The short complex-monodromy proof is also included.

9. **Khai-Hoan Nguyen-Dang**, *Galois groups of Taylor polynomials: prescriptions and arithmetic families*, [Valency version 3](https://hub.valency.io/works/W_mep2xkcu_v3), §6.15. This treats related Mittag--Leffler sections. Its shifted statement retains exceptional indices; the all-residue theorem here supplies a uniform irreducibility result with the larger coefficient range stated above.

Focused searches did not locate the exact all-residue and bounded-coefficient theorems in the same forms proved here. This is a record of what was located, and does not establish priority over all existing literature.

## What was checked

The central arguments were independently reviewed for their full quantifiers. Particular attention was given to the composite-step cyclotomic trace, normalization of primitive factors, strictness of the house comparison, the degree of a folded factor, both Faulkner exceptions, the shift endpoint \(r=d\), and field generation from the critical-value valuation counts.

The accompanying standard-library script `verification/verify_illustrative_identities.py` uses exact integer arithmetic to check the transcription of illustrative identities. Its JSON output records both ternary cubic exceptions, all eight height-two cubics, all sixty height-two septics, representative Newman cyclotomic order types, the fifth-cyclotomic dilation identity, necklace index identities, and the factorial theorem's small exceptional valuations and boundary factorization. These are checks of formulas. The uniform proofs do not rely on enumerating polynomials up to a finite degree.

The separate script `verification/verify_discriminant_formulas.py` uses exact SymPy polynomial arithmetic to check the discriminant formula at six indices and the printed full-sign quartic example. It independently checks the signs and scalar factors in the displayed identities.

The archive README identifies the proof sources and the exact verification scripts. The assembled report is the definitive statement of the results. Its complete proof text is present in both the PDF and editable LaTeX source.
