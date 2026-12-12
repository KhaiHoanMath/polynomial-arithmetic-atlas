# Even–odd q-Lommel polynomials: complete groups under every input power

<span id="q-lommel-evenodd-complete-groups-theorem"></span>

## Whole-family theorem

Let \(k\) be a field of characteristic zero, and let \(c,q\) be algebraically independent over \(k\). Define the monic sequence by

\[
P_{-1}=0,\qquad P_0=1,\qquad P_1=X,\qquad
P_{j+1}(X)=XP_j(X)-\lambda_jP_{j-1}(X),\quad j\ge1,
\]

where

\[
\lambda_{2s}=\frac{cq^{3s-1}}{(1-cq^{2s-1})(1-cq^{2s})}\quad(s\ge1),
\qquad
\lambda_{2s+1}=\frac{q^s}{(1-cq^{2s})(1-cq^{2s+1})}\quad(s\ge0).
\]

For every \(n=2m+\varepsilon\ge2\), with \(\varepsilon\in\{0,1\}\), and every \(d\ge1\), put \(r=2d\). The residual

\[
\mathcal P_{n,d}(X;c,q)=\frac{P_n(X^d;c,q)}{X^{d\varepsilon}}
\]

is irreducible of degree \(2dm\) over \(\overline{k}(c,q)\), and hence over \(k(c,q)\). Its exact geometric Galois group is

\[
\boxed{C_{2d}\wr S_m=C_r^m\rtimes S_m.}
\]

Write \(\Gamma_r(k)=\operatorname{Gal}(k(\zeta_r)/k)\), regarded as a subgroup of \((\mathbb Z/r\mathbb Z)^\times\). The exact arithmetic group is

\[
\boxed{C_r^m\rtimes\bigl(S_m\times\Gamma_r(k)\bigr).}
\]

The symmetric group permutes the cyclic coordinates. The cyclotomic group multiplies all cyclic coordinates by the same unit. The splitting field's algebraic constant field is exactly \(k(\zeta_r)\). In particular its arithmetic degree over \(\mathbb Q(c,q)\) is \(r^m m!\varphi(r)\).

For odd \(n\), the complete factorization consists of \(X^d\), giving multiplicity \(d\) at zero, and the displayed irreducible residual. At \(n=0,1\), the residuals are units and their splitting fields are trivial. The two parameters remain independent throughout.

## 1. A degree-preserving specialization principle

Let a monic polynomial over \(K(t)\) have coefficients regular at \(t=0\), and suppose its specialization is separable of the same degree. Its generic Galois group contains the specialization's group over \(K\). To see this, pass to \(K((t))\). Every specialized root lifts uniquely in the unramified extension whose residue field is the splitting field of the specialized polynomial. Its residue automorphisms act on the lifts, giving the specialized group inside a decomposition group of the generic splitting extension.

A finite extension of the generic parameter field can only reduce its Galois group to a subgroup. Consequently, if a separable specialization after such an extension already attains a known permutation upper bound, that bound is attained before the extension as well.

## 2. The classical Lommel input

The [free-order Lommel theorem](lommel-free-order-complete-groups.html) proves that, for

\[
h_{-1}=0,\quad h_0=1,\quad
h_{j+1}(X;a)=2X(a+j)h_j(X;a)-h_{j-1}(X;a),
\]

the residual \(h_n(\gamma X^d;a)/X^{d\varepsilon}\) has geometric group \(C_{2d}\wr S_m\) for every \(\gamma\ne0\), every \(d\ge1\), and every \(n\ge2\), with \(a\) indeterminate. Its complete proof appears in that family chapter.

The monic normalization needed here is

\[
M_j(Z;a)=\frac{h_j(Z/2;a)}{(a)_j},\qquad
M_{j+1}=ZM_j-\frac{M_{j-1}}{(a+j-1)(a+j)}.
\]

The classical proof supplies the exact identity

\[
h_n(X;1-h)=(-1)^h h_{n-2h}(X;h+1),\qquad1\le h\le m.
\]

Positive-order interlacing makes every noncentral residual root of the right side simple. The reciprocal folded polynomial has isolated Eisenstein clusters of every size \(1,\ldots,m\), giving \(S_m\). At \(a=0\), a single folded root has a simple pole while all others are units. Its radical inertia gives one full rotation of order \(2d\), and permutation conjugation supplies all independent rotations. These arguments establish the input for every degree, with no finite computational dependency.

## 3. A regular degeneration preserving the power coordinate

Fix \(d\), introduce independent \(a,T\), and put

\[
\delta=T^d,\qquad q=1-\delta,\qquad c=1-a\delta.
\]

This gives a finite extension \(k(c,q)\subset k(a,T)\), because \(T^d=1-q\) and \(a=(1-c)/(1-q)\). For each fixed integer \(j\),

\[
1-cq^j=(a+j)\delta+O(\delta^2).
\]

The numerator is \(cq^{3s-1}\) when \(j=2s\) and \(q^s\) when \(j=2s+1\). Both have value one at \(\delta=0\).

Therefore \(\delta^2\lambda_j\) is regular at \(T=0\) and specializes to

\[
\frac{1}{(a+j-1)(a+j)}.
\]

Define

\[
\widehat P_j(Z)=\delta^jP_j(Z/\delta;1-a\delta,1-\delta).
\]

The recurrence becomes

\[
\widehat P_{j+1}=Z\widehat P_j-\delta^2\lambda_j\widehat P_{j-1},
\qquad\widehat P_0=1,\quad\widehat P_1=Z.
\]

All coefficients are regular at \(T=0\), and the specialized polynomial is \(M_j(Z;a)\). In particular,

\[
\frac{\widehat P_n(X^d)}{X^{d\varepsilon}}
=T^{d(n-\varepsilon)}
\left.\frac{P_n(Y^d;c,q)}{Y^{d\varepsilon}}\right|_{Y=X/T}
\]

is a monic polynomial regular at \(T=0\). Its specialization is

\[
\frac{M_n(X^d;a)}{X^{d\varepsilon}}
=\frac{1}{(a)_n}\frac{h_n(X^d/2;a)}{X^{d\varepsilon}},
\]

of the same degree \(2dm\), separable, and with group \(C_{2d}\wr S_m\) by Section 2 with \(\gamma=1/2\). The finite parameter extension and the scaling \(Y=X/T\) preserve the power coordinate exactly; no extra root of the input coordinate is introduced.

The specialization principle puts this full group inside the original geometric group. Parity and the substitution \(X\mapsto X^d\) put the original group inside \(C_{2d}\wr S_m\). The two bounds coincide, proving the geometric theorem and the irreducibility assertion.

## 4. Arithmetic action and exact constants

Let \(E\) be the arithmetic splitting field. It contains \(k(\zeta_r)\): ratios of roots in any nonzero radical block give every \(r\)-th root of unity. If \(\beta_i^r=\alpha_i\) are chosen block representatives, every arithmetic automorphism has the form

\[
\zeta_r\longmapsto\zeta_r^u,\qquad
\beta_i\longmapsto\zeta_r^{c_i}\beta_{\sigma(i)},
\quad
u\in\Gamma_r(k),\ \sigma\in S_m,\ c_i\in\mathbb Z/r\mathbb Z.
\]

This embeds the arithmetic group into

\[
C_r^m\rtimes\bigl(S_m\times\Gamma_r(k)\bigr).
\]

Its geometric subgroup already has order \(r^m m!\), and its constant quotient maps onto \(\Gamma_r(k)\). The resulting lower bound on its order equals the displayed upper bound. Equality proves the exact arithmetic group. The arithmetic-to-geometric degree ratio is precisely \([k(\zeta_r):k]\); since that cyclotomic field is contained in \(E\), no additional algebraic constants occur.

## Sources and dependencies

- J. S. Kim and D. Stanton, *Three families of q-Lommel polynomials*, Séminaire Lotharingien de Combinatoire **87B**, article 8 (2023), Definitions 2.1 and 2.3: <https://www.mat.univie.ac.at/~slc/wpapers/lattpath/KimStanton/KimStanton.pdf>.
- [Free-order Lommel polynomials: complete groups](lommel-free-order-complete-groups.html), the full classical theorem used in Section 2.

The coefficient degeneration and every arithmetic assertion are proved here. Finite recurrence checks are supplementary diagnostics and are not premises of the theorem.
