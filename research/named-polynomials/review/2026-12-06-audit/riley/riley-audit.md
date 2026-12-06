# Parabolic Riley polynomials of twist knots: independent audit

**Review date:** 6 December 2026.  **Scope:** the all-degree Galois-group argument in `proofs/41-round2-geometry.md`, its adjacent variable-trace consequence, and `review/source-checks/riley-discriminants.md` in the supplied private archive.

## Conclusion and editorial recommendation

The Laurent identity and ramification argument withstand this independent audit. They give a complete argument for the symmetric group, conditional only on the published irreducibility theorem of Hoste and Shanahan. There is no conjectural arithmetic input. The delicate points are characteristic two, the branch points of the quadratic substitution in odd characteristic, and the passage from inertia to the full Galois group; all three are justified below.

This is an **unpublished companion argument**, not a theorem attributed to Hoste--Shanahan or Le--Palmer. Keep the catalogue's Galois status **Claimed** under its current publication-sensitive convention, and describe it as “complete companion proof, independently audited here.” The literature search found no subsequent published all-degree solution, but does not establish bibliographic exhaustiveness or priority.

The old finite certificate program was replayed successfully: 250 groups for `0 < |q| <= 125`, through degree 250. An independently written local-reduction check passed 100,800 reductions: `0 < |q| <= 300` at all 168 primes at most 1000. It found 649 reductions with a double root and 817 simple roots lying over a branch point. All 100 tested integral Laurent and derivative identities passed. These computations support the audit; the proof does not use a finite search.

## Normalization and published input

Define polynomials in `Z[u]` for all integer indices by

\[
 P_0=1,\qquad P_1=1-u,\qquad
 P_{q+1}=(u^2+2)P_q-P_{q-1}.
\]

For `q != 0`, their constant coefficient is 1, their leading coefficient is a unit, and

\[
 d=\deg P_q=\begin{cases}2q-1,&q>0,\\-2q,&q<0.\end{cases}
\]

The recurrence, including the reverse direction, proves these assertions. Hoste--Shanahan prove irreducibility for the twist-knot trace-field polynomial. The precise match to the directly inspected Le--Palmer convention is

\[
 \Lambda_d(z)=P_q(-z).
\]

Indeed, [LP, equation (3)] gives `Lambda_{j+2}=(z^2+2)Lambda_j-Lambda_{j-2}` with initial values `Lambda_{-1}=Lambda_0=1`, `Lambda_1=z+1`, `Lambda_2=z^2-z+1`. These are exactly the two parity sequences above. [LP, p. 5 of arXiv v2] explicitly attributes the degree and minimal-polynomial result to [HS, Theorem 1]. The case `q=1` is the linear trefoil polynomial and has the trivial group `S_1`; `q=0` is constant and is excluded.

The paper by Le and Palmer is **Totally geodesic surfaces in twist knot complements**, not *Trace fields of twist knots*. Its §5.1, Questions 5.1 and 5.2, asks for the absence of intermediate trace fields and for `Gal(Lambda_j)=S_j`, respectively. It records computations for `2 <= j <= 99`. Those are the exact questions addressed by this proposed argument.

## A local-reduction lemma

Put `h=4q-1` and work with the Laurent variable `v`, setting

\[
 u=v-v^{-1}.
\]

The recurrence gives the identity in `Z[v,v^{-1}]`

\[
 (v^2+1)v^{2q-1}P_q(v-v^{-1})
       =(v+1)-(v-1)v^h. \tag{1}
\]

For completeness, after division by `v^{2q-1}`, the right side is a linear combination of `v^{2q}` and `v^{-2q}` with coefficients independent of `q`. Both satisfy the recurrence with multiplier `v^2+v^{-2}=u^2+2`. Direct substitution verifies the initial cases `q=0,1`, so the identity holds in both index directions.

**Lemma.** At every rational prime `p`, the reduction of `P_q` has at most one repeated root over an algebraic closure of `F_p`, and any repeated root has multiplicity exactly two. It is squarefree for `p=2` and for primes dividing `h(h^2+1)`.

**Proof at two.** In characteristic two, (1) cancels to

\[
 v^{2q-1}P_q(v-v^{-1})=\frac{1-v^h}{v+1}. \tag{2}
\]

This identity is valid also for negative `h`, as an identity of Laurent polynomials. Since `h` is odd, every zero of `1-v^h` in the multiplicative group is simple. Division removes its simple zero at `v=1`; the quotient has value 1 there. Away from `v=1`, the map `v -> v-v^{-1}` is unramified: its derivative is `(v+1)^2/v^2`. Every possible root of `P_q` has a nonzero lift, and `u=0` is not a root because `P_q(0)=1`. Thus `P_q` has no repeated root modulo two.

**Proof at odd primes.** Work over an algebraic closure of `F_p`. Above any root of `P_q`, choose a nonzero lift `v`. Neither `v=1` nor `v=-1` can occur, because the right side of (1) is 2 at both points. Set

\[
 R(v)=v^h\frac{v-1}{v+1},\qquad
 \frac{R'(v)}{R(v)}=
 \frac{h(v-v^{-1})+2}{v^2-1}. \tag{3}
\]

At a root under consideration, `R=1`. If `v^2 != -1`, both the factor `v^2+1` in (1) and the derivative `du/dv` are units. The multiplicity of the root of `P_q` equals that of `R-1`. A multiple root requires

\[
 hu+2=0. \tag{4}
\]

If `p|h`, this is impossible. Otherwise (4) selects one value `u=-2/h`. At a nonbranch lift its numerator in (3) has a simple zero, and the denominator is a unit; hence `R'` has order one. For a function with a zero of order `m`, its derivative has order at least `m-1`, including in positive characteristic. Consequently `m<=2`.

It remains to exclude a repeated root at a branch point `v_0^2=-1`. Here the map `u=v-v^{-1}` has ramification index two, since `p` is odd. The factor `v^2+1` has order one. If `P_q` had root multiplicity `m>=2`, (1) would therefore give

\[
 \operatorname{ord}_{v_0}(R-1)=2m+1\ge5,
 \qquad \operatorname{ord}_{v_0}R'\ge4.
\]

But the numerator of (3) has order either zero or two at a branch point, or is the nonzero constant 2 when `p|h`. Its denominator is the nonzero value `-2`. Since `R(v_0)=1`, this gives `ord R'<=2`, a contradiction. Branch points can be simple roots, and must not be excluded altogether.

Thus there is at most one multiple root, necessarily double. If `p|(h^2+1)`, equation (4) would force `u^2+4=0`, precisely the branch case just excluded for multiple roots. This proves the additional squarefreeness assertion. ∎

**Positive-characteristic detail.** The proof uses the inequality `ord(F') >= ord(F)-1`, never an equality that fails when the characteristic divides the multiplicity. This resolves the potential inseparability issue. No prime is omitted from the lemma.

## From reduction to the symmetric group

Let `L` be the splitting field over `Q`, and `G=Gal(L/Q)` acting on the `d` roots. Multiplying `P_q` by a sign makes it monic without changing its roots or discriminant. Hence all roots are integral. For a prime `P` of `L` above `p`, the inertia group fixes their residues. A simple root of the reduction has exactly one root of `P_q` above it, and that root is therefore fixed by inertia. The local lemma shows that every inertia group is either trivial or the order-two group interchanging one pair of roots.

This argument does **not** assume that `Z[alpha]` is the full ring of integers. Some double roots modulo `p` can result solely from an index divisor and can have trivial inertia. The argument needs only the upper bound on possible inertia permutations.

Let `N` be the subgroup generated by the inertia groups at **all** finite primes of `L`. Conjugation carries one such inertia group to another, so `N` is normal in `G`. The fixed field `L^N` is unramified at every finite rational prime. Its absolute discriminant is therefore 1. Minkowski's discriminant theorem implies `L^N=Q`, so `N=G`.

Thus `G` is generated by transpositions. It is transitive by the published irreducibility theorem. The graph whose edges are those transpositions is connected: its connected components are exactly the orbits of the generated group. Transpositions along the edges of a connected graph generate `S_d`. Therefore

\[
 \boxed{\operatorname{Gal}(P_q/\mathbb Q)=S_d\quad(q\ne0).}
\]

For `d>=2`, the point stabilizer `S_{d-1}` is maximal, so a root field has no field strictly between it and `Q`. This supplies the proposed affirmative answers to [LP, Questions 5.1--5.2]. The conclusion for the Galois closure is independent of whether the root field itself is normal.

## The variable-meridian-trace consequence

The same audit verifies the adjacent consequence for the one-variable polynomial over `Q(t)` defined by

\[
 H_0=1,\quad H_1=t^2-3-u,\quad
 H_{q+1}=(u^2+(4-t^2)u+2)H_q-H_{q-1}.
\]

It has degree `d` in `u` and unit leading coefficient. The specialization `t=2` is `P_q`, so its arithmetic generic group contains `S_d` and equals `S_d`.

At `t=0`, direct recurrence comparison gives

\[
 H_q(0,v+v^{-1}-2)=-\frac{v^{2q}-v^{1-2q}}{v-1}.
\]

Writing `N=|4q-1|=2d+1`, the roots are `-2+zeta_N^k+zeta_N^{-k}` for nontrivial inverse pairs. The splitting field is `K_0=Q(zeta_N)^+`, ramified only at primes dividing `N`. The parabolic splitting field `K_2` is unramified at each prime dividing `N`, by the lemma. Hence `K_0 intersection K_2` is unramified at every finite prime and equals `Q`.

Both specializations are separable and preserve degree. Their simple roots lift by Hensel's lemma into `K_a[[t-a]]`, for `a=0,2`, so the generic splitting field embeds into `K_a((t-a))`. The elements of that Laurent-series field algebraic over `Q` belong to `K_a`. The generic algebraic constant field is normal over `Q`, so its images at the two specializations identify with one and the same normal number field. It lies in the intersection just computed, and is therefore `Q`. Arithmetic and geometric generic Galois groups consequently both equal `S_d`.

This is a statement about the variable-trace family of **twist knots**. It should not be summarized as an all-family determination for every two-bridge knot.

## Discriminant supplement

The discriminant identities in the supplied supplement also check out. Differentiating (1) at a root and using (3) gives

\[
 P_q'(u)=-\frac{(hu+2)v^{3-2q}}{(v-1)(v^2+1)^2},\qquad
 u(u^2+4)^2P_q'(u)^2=(hu+2)^2.
\]

Over characteristic zero the excluded denominators cannot vanish at a root: the recurrence gives `P_q(2i)=(-1)^q(1-2q+2qi)`, and the conjugate expression at `-2i`. Taking products of the squared derivative identity, using the root product 1 and

\[
 \prod_{P_q(u)=0}(u^2+4)
   =P_q(2i)P_q(-2i)=\frac{h^2+1}{2},
\]

gives

\[
 |\operatorname{disc}P_q|
   =\frac{2|h^dP_q(-2/h)|}{h^2+1}.
\]

There is exactly one real root for positive `q` and none for negative `q`: use the unique positive real lift `v` and compare `v^h` with `(v+1)/(v-1)`. This yields sign `(-1)^{floor(d/2)}`. The displayed asymptotic in the supplement then follows from `log v=-arsinh(1/h)` at `u=-2/h`.

Every nontrivial finite inertia group is a transposition and ramification is tame, because two is unramified. The exponent of a ramified prime in the root-field discriminant is `d-(d-1)=1`. Thus its signed discriminant is the signed squarefree part `D` of the polynomial discriminant. For `d>=2`, the sign field is `E=Q(sqrt(D))`; `L/E` has group `A_d` and is unramified at every finite prime. If `D>0` and `d>=2`, the real places ramify, since complex conjugation is a nontrivial even permutation. These are standard consequences of the inertia condition; [Kondo, Theorems 1--2 and Lemma 4] is the precise background reference.

One extra uniform consequence, useful as a check, is

\[
 \gcd(\operatorname{disc}P_q,\,2h(h^2+1))=1.
\]

The new audit verified this with full integer discriminants for `0 < |q| <= 80`. The supplied discriminant program was replayed independently for its default range.

## Primary sources inspected

1. J. Hoste and P. D. Shanahan, *Trace fields of twist knots*, Journal of Knot Theory and Its Ramifications **10** (2001), no. 4, 625--639. DOI: <https://doi.org/10.1142/S0218216501001049>. The original publisher full text was not accessible in this pass. Bibliographic metadata was checked in the authors' institutional record, and the precise minimal-polynomial assertion was checked in [LP, p. 5], which cites [HS, Theorem 1].
2. K. Le and R. Palmer, *Totally geodesic surfaces in twist knot complements*, Pacific Journal of Mathematics **319** (2022), no. 1, 153--179. DOI: <https://doi.org/10.2140/pjm.2022.319.153>. Full author version: <https://arxiv.org/pdf/2009.04637v2>. Inspected equation (3), the paragraph following Theorem 2.1 identifying the degree and minimal polynomial, and §5.1, Questions 5.1--5.2 (printed p. 21 of arXiv v2).
3. J. C. Dean and A. T. Tran, *On nonabelian representations of twist knots*, Involve **9** (2016), no. 5, 831--838. DOI: <https://doi.org/10.2140/involve.2016.9.831>. Full text: <https://msp.org/involve/2016/9-5/involve-v9-n5-p10-s.pdf>. Theorem 2 gives a second published irreducibility proof, in a different trace coordinate. Do not silently identify its displayed polynomial with `P_q`; the authors explicitly distinguish it.
4. T. Kondo, *Algebraic number fields with the discriminant equal to that of a quadratic number field*, Journal of the Mathematical Society of Japan **47** (1995), no. 1, 31--36. DOI: <https://doi.org/10.2969/jmsj/04710031>. Full text: <https://www.jstage.jst.go.jp/article/jmath1948/47/1/47_1_31/_pdf/-char/ja>. Inspected Theorems 1--2 and Lemma 4, including the inertia characterization and the distinction between polynomial and field discriminants.

## Tool reference IDs for the parent

The parent should reopen before using web citations. Le--Palmer full text: `turn919013839view0`; targeted questions: `turn514624101view0`. Dean--Tran full text: `turn292808233view1`. Kondo full text: `turn442242384view0`. Hoste--Shanahan institutional metadata: `turn655729879search3`.
