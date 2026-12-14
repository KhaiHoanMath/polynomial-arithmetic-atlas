# Final deterministic follow-up: quadratic Misiurewicz and arbitrary two-bridge Riley polynomials

Date: 14 December 2026. Original catalogue baseline: `a56765ba3ac82ad14179f15a36c8af72f97e5ebf`. This review concerns the original full rows, not a replacement by a strict subfamily. No repository file or remote record was edited.

## Finding

No complete factorization theorem for any of these three original rows was established by this follow-up. The two-variable Riley row was also checked to prevent transferring its prime-determinant theorem to a specialized one-variable polynomial. The correct proposed status remains **Partial** for all three rows. This is a finding of the source and proof review, not a claim that a completion cannot exist.

| Original row | Entire original scope | What remains after the checked results |
|---|---|---|
| `misiurewicz-quadratic` | Exact critical tail `m >= 2` and period `n >= 1`, for the monic parameter polynomial over Q | Uniform irreducibility for each small tail `m = 2,3,4,5` as `n` varies beyond 3. The supplied all-period theorem starts at `m = 6`. Some individual small-tail instances are already known; the missing assertion is uniform in period. |
| `parabolic-riley-polynomials-of-two-bridge-knots` | Every Schubert two-bridge knot `S(p,q)`, odd determinant `p > 1`, over Q | Complete rational factorization, including irreducibility of every resulting factor, beyond the stated prime-order criterion and special knot families. |
| `riley-character-polynomial-with-variable-meridian-trace` | Every two-bridge knot, with meridian trace transcendental and base field Q(t) | Complete factorization at unrestricted composite determinant; prime determinant and the twist subfamily do not cover this row. |

## 1. Quadratic Misiurewicz polynomials

Put `a_0(c)=0` and `a_{j+1}(c)=a_j(c)^2+c`. In the normalization of the row and Benedetto–Goksel,

\[
G_{m,n}(c)=\prod_{d\mid n}(a_{m+d-1}(c)+a_{m-1}(c))^{\mu(n/d)}
\left(\prod_{d\mid n}a_d(c)^{\mu(n/d)}\right)^{-\mathbf 1_{n\mid m-1}}.
\]

Its roots have **exact** critical portrait `(m,n)`. Factorization of a larger orbit-relation polynomial into these portrait factors does not settle whether each `G_{m,n}` is irreducible over Q.

### 1.1 Published range and the exact missing implication

Goksel's *A note on Misiurewicz polynomials*, Theorem 1.4 and Corollaries 1.5–1.6, supplies the local factor restriction and the all-tail cases `n <= 3` in degree two. The reduction criterion does not automatically extend to larger periods. For instance,

\[
\overline G_{2,0,4}(c)=(c^2+c+1)(c^4+c+1)\quad\text{in }\mathbb F_2[c].
\]

The resulting local restriction permits a prospective rational splitting into degrees `2E` and `4E`, where `E=2^{m-1}-1_{4 | m-1}`. It is a restriction, not a proof that such a splitting does or does not occur. The published paper explicitly singles out period four as a case where that criterion leaves work to do.

Primary source: [Goksel, JTNB 32 (2020), 373–385](https://www.numdam.org/item/10.5802/jtnb.1126.pdf); author version [arXiv:1908.07361](https://arxiv.org/pdf/1908.07361).

Buff–Epstein–Koch, *Rational maps with a preperiodic critical point*, Theorem 19 and Corollaries 20–22, likewise distinguish irreducibility of parameter polynomials from geometric irreducibility of moduli curves. Their finite-field irreducibility input gives periods two and three in the quadratic case. The remark after Corollary 22 explicitly limits the periods for which that input is irreducible. Thus this earlier theorem does not supply an overlooked all-period result at tail two, three, four, or five.

Primary source: [authors' manuscript, Section 3](https://www.math.univ-toulouse.fr/~buff/Preprints/Misiurewicz/Misiurewicz.pdf).

### 1.2 The supplied all-period manuscript does not close the small tails

The source `literature/manuscripts/2026-12-11-uniform-families/dynamical-portraits.tex`, dated 5 November 2026, proves the asserted range `m >= 6`, every `n`. Its quadratic lattice bound is `E < 28+2/(3n)` for `n >= 6`, contradicting `E >= 31`. The separate small-period arguments cover its remaining periods.

A further remark refers to a separate accompanying note entitled *Supplementary estimates for uniform irreducibility of quadratic Misiurewicz polynomials*. It attributes to that note the additional range `m=5` with `n <= 5` or `n >= 29`. The note is neither included among the checkout's files nor linked by a URL in its bibliography; its full argument was therefore not available for this review. Even accepting the stated supplementary range would leave all three unbounded ranges `m=2,3,4`, `n >= 4`, and the finite interval `m=5`, `6 <= n <= 28`. It cannot complete the original all-tail row.

The original row already distinguishes its published input from the unpublished uniform manuscript. This follow-up does not change that attribution or purport to re-audit the manuscript in its entirety.

### 1.3 A quantitative limitation of merely retuning the displayed lattice constants

This calculation is an independent analysis of the **particular coarse estimate**, not a theorem about the impossibility of a stronger method.

For the quadratic criterion let

\[
T=(R+1)\nu+\frac{\nu(\nu-1)}2,
\qquad \gamma=n-3,
\qquad k/D\le\frac12.
\]

The criterion needs the norm inequality `2^b A(R,n)<2^nu`, the dimension inequality

\[
\frac{kT}{b}\le (R-\gamma)D-1,
\]

and then forces `E < T/(nb)`. Suppose one only uses the displayed bound

\[
A(R,n)\le 3^n\operatorname{poly}(n),
\]

with linearly growing parameters `R=an+o(n)`, `nu=vn+o(n)`, `b=bn+o(n)`. To avoid using `b` for both an integer and its limiting ratio, write the last ratio as `h`, so `b=hn+o(n)`. Set `alpha=log_2 3`. A sufficient norm condition requires `h < v-alpha`, and the worst-case dimension condition is

\[
C:=\frac{v(a+v/2)}h\le 2(a-1).
\]

For fixed `a`, the infimum of the left side allowed by the norm condition occurs as `h` approaches `v-alpha` and

\[
v=\alpha+\sqrt{\alpha^2+2a\alpha}.
\]

The infimum is

\[
C_a=a+\alpha+\sqrt{\alpha^2+2a\alpha}.
\]

The boundary `C_a=2(a-1)` has the relevant solution

\[
a=2+2\alpha+2\sqrt{\alpha(\alpha+1)}.
\]

Consequently the infimum of `C` for this coarse strategy is

\[
C_* =2+4\alpha+4\sqrt{\alpha(\alpha+1)}>16.
\]

In fact `C_*` is approximately `16.43634`. Therefore changing only the three linear constants while retaining that norm majorant and the generic factor-size bound cannot force a contradiction for `E <= 16`, the entire small-tail range `m <= 5`. A genuine improvement would require a stronger norm estimate, additional restrictions on possible rational factors, a different section construction, or another argument. This calculation explains why the manuscript's reference to more delicate supplementary estimates cannot simply be replaced by a choice of better-looking constants. It does not exclude such improved arguments.

Keeping the displayed binomial sum instead of its `3^n` upper bound does not change this exponential rate when `R/n` has a finite limit at least one. The term with `j` nearest `2n/3` has size at least `3^n` times a reciprocal polynomial in `n`, and the associated digit-sum factor is at least one. The whole sum is at most `3^n` times a polynomial in `n`. Thus a finite-constant refinement of that same positive-term majorant does not remove the asymptotic threshold.

The half-degree bound is also asymptotically sharp as a restriction on admissible residue-factor subsets. For an odd prime period `n`, the roots of `a_n mod 2` are the trace-zero elements of `F_(2^n)`. After removing zero, every such root has degree `n` over F2, so `G_(2,0,n) mod 2` has `(2^(n-1)-1)/n` irreducible factors, all of degree `n`. This number is odd and tends to infinity with `n`. Permitted subsets can therefore have degrees approaching `D/2` from below. Merely remembering that the subset degree is a multiple of `n` does not produce a fixed improvement over `k/D <= 1/2`. Additional arithmetic information about which subsets can actually occur is required.

More generally, replacing the coarse norm exponent by any positive `alpha` gives the same expression for `C_*`. Solving `C_*(alpha)=E` gives

\[
\alpha_{\mathrm{boundary}}(E)=\frac{(E-2)^2}{8E}\qquad(E\ge2).
\]

At large prime periods, the four remaining tails have `E=2,4,8,16`. Their boundary exponents are respectively `0`, `1/8`, `9/16`, and `49/32`. This quantifies the amount of new information needed within this particular framework: the change from tail six to tail five may be accessible to a modest norm improvement, while the very small tails require a much stronger change. These boundaries do not themselves establish any irreducibility case.

Independent review: the arithmetic subagent verified both the optimization and the determinant-nine Riley example below. A second derivation eliminates `a`: feasibility requires `2h>v`, and gives

\[
C\ge\frac{v(v+2)}{2h-v}>\frac{v(v+2)}{v-2\alpha}.
\]

Putting `u=v-2alpha` expresses the last quantity as

\[
u+(4\alpha+2)+\frac{4\alpha(\alpha+1)}u,
\]

whose infimum is the stated `C_*` by the arithmetic-geometric mean inequality.

### 1.4 Recent titles that do not supply the missing theorem

* **Benedetto–Goksel, 2026.** Theorem 1.3 of *The non-unit conjecture for Misiurewicz parameters* assumes the required parameter-polynomial irreducibility. Its conclusion concerns non-unit values. Using it to establish that assumption would be circular. The correct author-version identifier is `2506.05254`.
  Primary sources: [Acta Arithmetica 224 (2026), 117–139](https://doi.org/10.4064/aa250908-21-5), [author version](https://arxiv.org/pdf/2506.05254).
* **Mihalache–Vigneron, 2026.** *Factorization of the Misiurewicz-Thurston polynomials* gives the factorization of orbit-relation polynomials **over C**, describing exact portraits and root multiplicities. It does not establish rational irreducibility of every portrait factor.
  Primary sources: [NYJM article record](https://nyjm.albany.edu/j/2026/32-39.html), [paper](https://nyjm.albany.edu/j/2026/32-39p.pdf), published 9 June 2026.
* **Benedetto–Ghioca–Juul–Tucker, 2026.** The strictly preperiodic arboreal paper describes iterated preimage fields for an already fixed PCF polynomial. Its root variable and extension tower differ from the critical-parameter polynomial in this row. It cannot be used as a parameter irreducibility theorem.
  Primary source: [arXiv:2507.08347](https://arxiv.org/pdf/2507.08347).
* **Sano, November 2026.** The indexed primary abstract of *Postcritically Finite Unicritical Polynomials over CM Fields* classifies parameters lying in CM fields and in Q-ab. This is a restriction on possible root fields, not a transitivity assertion on all roots of an arbitrary portrait polynomial. The primary full-text URL could not be retrieved in this review, so no claim of full proof inspection is made.
  Primary abstract: [arXiv:2611.16354](https://arxiv.org/abs/2611.16354).

Geometric irreducibility of a dynatomic curve also cannot replace the missing step: restriction to a specified section is a specialization, and irreducibility need not survive it. [Gao–Ou, Theorems 1.1–1.2](https://arxiv.org/pdf/1304.4751), concern the curve in `(c,z)`. The supplied uniform manuscript has a substantial lattice argument precisely to supply information absent from geometric irreducibility alone. Similarly, [Hutz–Towsley, Theorem 1.1](https://nyjm.albany.edu/j/2015/21-13p.pdf), constructs the exact portrait polynomial and proves that its roots are simple. Neither of those conclusions is a rational irreducibility theorem for all portraits.

## 2. Parabolic Riley polynomials

### 2.1 What the splitting identity does and does not prove

Jo–Kim express the signed square pullback as

\[
R_{p,q}(-u^2)=\pm g_{p,q}(u)g_{p,q}(-u).
\]

Their Corollaries 5.3–5.4 identify rational irreducibility of `R` with that of either half `g`; their Theorem 6.1 proves a sufficient primitive-root criterion. This does not turn the displayed two factors into universally irreducible factors. Section 6 also shows that the all-positive word is cyclotomic and illustrates both reducible and irreducible cases at determinant nine. The original Atlas row already uses the sharper signed-order formulation of the mod-2 criterion.

Primary source: [Jo–Kim, arXiv:2201.03922v2](https://arxiv.org/pdf/2201.03922), Sections 5–6.

### 2.2 A precise obstruction to using the universal mod-2 reduction as a classification

Use the convention

\[
X=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
Y=\begin{pmatrix}1&0\\\lambda&1\end{pmatrix}.
\]

Direct multiplication of the Schubert words gives

\[
R_{9,1}(\lambda)
=\lambda^4+7\lambda^3+15\lambda^2+10\lambda+1
=(\lambda+1)(\lambda^3+6\lambda^2+9\lambda+1),
\]

whereas

\[
R_{9,5}(\lambda)=\lambda^4-\lambda^3+3\lambda^2-2\lambda+1
\]

is irreducible over Q. Here is an elementary proof of the latter claim. A rational root must be `+1` or `-1`, and the respective values are `2` and `8`. A product of two monic integral quadratics would have the form `(lambda^2+a lambda+b)(lambda^2+c lambda+d)` with `bd=1`, hence `b=d=1` or `b=d=-1`. Its linear coefficient would then equal respectively `a+c` or `-(a+c)`. Its cubic coefficient is `a+c=-1`; the linear coefficient would be `-1` or `1`, contradicting the required `-2`.

Both polynomials reduce to

\[
\lambda^4+\lambda^3+\lambda^2+1
=(\lambda+1)(\lambda^3+\lambda+1)\pmod 2.
\]

Thus even identical complete mod-2 factorization, and therefore identical Frobenius data at 2, can accompany different rational factorization behavior. This is a conceptual counterexample to a proposed shortcut, not an attempt to settle an infinite family by finite computations. The change of sign from the alternative `-u` matrix convention does not alter the conclusion.

### 2.3 Divisibility and epimorphisms do not classify arbitrary factors

Kitano–Morifuji's Theorem 3.1 says that divisibility by the **entire** Riley polynomial of another two-bridge knot implies an epimorphism onto that knot group. It does not assert that every irreducible divisor is itself a knot's entire Riley polynomial. Their classification result distinguishes knots whose full Riley polynomials agree; it is not a classification of rational irreducible factors.

Primary source: [Kitano–Morifuji, AFST 26 (2017), 1211–1217](https://www.numdam.org/item/10.5802/afst.1565.pdf), Theorems 1.1 and 3.1.

There is a concrete reason to distrust an epimorphism-only completion. Chu's infinite family `J(2n,2n)` has distinct curve components of irreducible characters, while Claim 6.1 excludes epimorphisms onto another nontrivial knot group. Its additional components arise through symmetry. This rules out the assertion that all character components arise from lower knot quotients. It does not by itself classify the arithmetic factorization of their parabolic sections.

Primary source: [Chu, AGT 17 (2017), 2893–2914](https://msp.org/agt/2017/17-5/agt-v17-n5-p12-s.pdf), Sections 3 and 6.

### 2.4 The 2026 structural papers checked

| Primary source | Actual result relevant to this audit | Why it does not settle the original row |
|---|---|---|
| [Jo–Kim, arXiv:2601.17433](https://arxiv.org/pdf/2601.17433), January 2026 | A generalized symplectic-quandle description and recurrences for two-variable Riley polynomials | The recurrences compute the defining polynomial; they give no uniform rational irreducible-factor classification. |
| [Cho–Kim–Kim–Yoon, arXiv:2608.06890](https://arxiv.org/pdf/2608.06890), August 2026 | Scheme descriptions from sign-refined arc colorings; computations of characters and multiplicities through 12 crossings | Complete finite crossing data and a general computational method are not an all-knot arithmetic factorization theorem. |
| [Bailly-Hall et al., arXiv:2610.23731](https://arxiv.org/abs/2610.23731), October 2026 | Character-component intersections for an infinite ORS family admitting epimorphisms onto the trefoil | Its scope is the selected epimorphism family and its conclusion concerns nonintegrality and detected surfaces, not all factors for every knot. The indexed primary abstract was read; the primary full-text URL was unavailable. |
| [González-Prieto–Martínez, arXiv:2611.35327](https://arxiv.org/pdf/2611.35327), November 2026 | A functorial character-variety construction and the interpretation of the Riley polynomial as a coordinate-ring relation; applications to pretzel knots | A generator of the relation ideal over C is not a list of its irreducible factors over Q. The paper's occurrences of irreducible parabolic representations do not assert polynomial irreducibility over Q. |

The newer traceless-character formulas concern meridian trace zero. The original parabolic row has meridian trace `+2` (or equivalently `-2` after a sign change of the representation). Transferring the trace-zero cyclotomic factorization to the parabolic fiber would change the problem.

## 3. Variable meridian trace

Lê–Zhang explicitly describes the relevant Riley equation as a polynomial in **two variables** before recalling Lê–Tran's prime-determinant irreducibility theorem. This supports the prime-determinant part of the original Q(t) row. It does not prove irreducibility of its parabolic specialization, and it does not classify unrestricted composite determinants. Their discussion records both reducible and irreducible composite examples. The already completed twist-knot theorem remains a separate subfamily.

Primary source: [Lê–Zhang, AGT 17 (2017), 157–188](https://www.nsm.buffalo.edu/~xinzhang/LZ-agt.pdf), Corollary 1.8 and pp. 161–162.

## 4. Editorial conclusion and limits

The proof tasks still required are substantive: a uniform argument connecting the local pieces of every small-tail quadratic portrait, and a rational factorization theorem controlling the Schubert-word dependence of arbitrary Riley polynomials. The latest sources checked provide additional structure, geometric descriptions, or finite classifications. None supplies those missing assertions.

The 56-row audit therefore remains at **zero new deterministic whole-scope completions**, alongside the six separately proved probability deductions from the external zero-free input. No deterministic original row should be promoted because of the results in this note. No status change, generic factorization algorithm, unverified supplementary claim, or finite computation is counted as a complete solution.
