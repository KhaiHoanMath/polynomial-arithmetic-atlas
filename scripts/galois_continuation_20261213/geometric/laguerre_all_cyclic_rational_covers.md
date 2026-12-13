# Laguerre groups under every cyclic rational parameter cover

Research proof, 13 December 2026, second research round. The normalized
two-branch theorem is an established input from the earlier Atlas proof.
This note adds arbitrary rational twists, every rational map with cyclic
geometric covering group, exact arithmetic constants and actions, and
the resulting arithmetic irreducibility classification. No historical
priority claim is made.

## 1. The family and a rational normal form

Use the monic normalization
\[
 \mathcal L_n(Y;s)=(-1)^n n!L_n^{(s)}(Y)
 =\sum_{j=0}^n(-1)^{n+j}\frac{n!}{j!}
       \binom{n+s}{n-j}Y^j.
 \tag{1}
\]
Let \(R(t)\in\mathbb Q(t)\) be nonconstant of degree \(b\), and
assume \(\mathbb C(t)/\mathbb C(R(t))\) is Galois with cyclic group.
Study
\[
 \mathcal L_n(X^d;R(t)),\qquad n,d\ge1.
 \tag{2}
\]
For a polynomial model, clear parameter denominators and remove the
coefficient content. The parameter \(t\) is transcendental.

If \(b=1\), the answer is the seed group below. Suppose \(b\ge2\).
The map has exactly two branch points. Either both are rational, or
they are conjugate over a quadratic field.

**Rational normal-form lemma.** If the branch points are rational,
there is a rational Möbius coordinate \(z\) and \(\eta\in\mathbb Q^*\)
such that
\[
 R=\lambda+\eta z^b\quad(\mu=\infty),\qquad
 R=\frac{\lambda-\mu\eta z^b}{1-\eta z^b}
       \quad(\lambda,\mu\text{ finite}).
 \tag{3}
\]
For a finite pair we fix its order when naming \(\eta\); exchanging
the two points replaces \(z\) by \(1/z\) and \(\eta\) by
\(1/\eta\). Groups are unchanged by the rational source coordinate.

**Proof.** A finite-order projective matrix over \(\mathbb C\) is
diagonalizable; a nonidentity cyclic generator has two fixed points.
Putting these at zero and infinity gives \(z\mapsto\zeta_bz\), whose
invariant field is \(\mathbb C(z^b)\). This proves the two-branch
assertion. The branch set is Galois stable. A rational branch value
has a unique preimage, which is therefore rational. Choose a rational
coordinate taking the two preimages to zero and infinity. Then
\((R-\lambda)/(R-\mu)\), or \(R-\lambda\) for \(\mu=\infty\),
has divisor \(b[0]-b[\infty]\), hence equals \(\eta z^b\).
Rational coefficients force \(\eta\in\mathbb Q^*\). \(\square\)

Write
\[
 W_{n,d}=C_d^n\rtimes S_n,\qquad p(\sigma)\in\{0,1\},\qquad
 \chi_{\rm tw}(v,\sigma)=(-1)^{\sum v_i+p(\sigma)},
 \tag{4}
\]
using the last character only for even \(d\).

## 2. Complete geometric classification

**Theorem 1.** For \(n\ge2\), if \(b=1\), or if the two branch
points are not rational, the geometric group is \(W_{n,d}\). For
rational branch points the same holds except in this exhaustive table.
An unmet condition leaves the full group.

| \(n\) | Branch pair | Condition | Exact geometric group | \(D\) |
|---:|---|---|---|---:|
| 5 | \(\{-2,-4\}\) | \(2\mid b\) | \(\ker(\operatorname{sgn})\) | 15 |
| 4 | \(\{-2,-4\}\) | \(2\mid b\) | \(\ker(\operatorname{sgn})\) | 3 |
| 3 or 4 | \(\{-1,-3\}\) | \(2\mid d,b\) | \(\ker\chi_{\rm tw}\) | 3 |
| 3 | \(\{-2,\infty\}\) | \(2\mid b\) | \(\ker(\operatorname{sgn})\) | 3 |
| 2 | \(\{-2,\infty\}\) | \(2\mid b\) | \(C_d^2\), fixing both spectral blocks | 1 |
| 2 | \(\{-1,\infty\}\) | \(2\mid d,b\) | \(\ker\chi_{\rm tw}\) | 1 |
| 2 | \(\{-1,-2\}\) | \(h=\gcd(d,b,4)>1\) | \(J_{d,h}\) | — |

In the last row order the pair as \(\lambda=-1,\mu=-2\), and put
\[
 \theta_2(v,\sigma)=\sum v_i\pmod2,\qquad
 \theta_4(v,\sigma)=\sum v_i+2p(\sigma)\pmod4,\qquad
 J_{d,h}=\ker\theta_h.
 \tag{5}
\]
The quadratic kernels have order \(n!d^n/2\); the last row has order
\(2d^2/h\). The full group has order \(n!d^n\).

In particular **every \(n\ge6\) has the full geometric wreath group
under every cyclic rational parameter cover**.

All groups are transitive except the displayed
\(n=2,\{-2,\infty\},2\mid b\) row. There, write \(b=2m\); the
complete geometric factorization consists of the two irreducible factors
\[
 X^d-\eta z^{2m}-\sqrt\eta\,z^m,\qquad
 X^d-\eta z^{2m}+\sqrt\eta\,z^m.
 \tag{6}
\]

## 3. Completely evaluated arithmetic groups

In every full-group case, constants are \(F_d=\mathbb Q(\zeta_d)\),
and the arithmetic group consists of all permutations
\[
 (i,j)\longmapsto(\sigma(i),uj+v_i),\quad
 u\in(\mathbb Z/d)^*,\quad v\in(\mathbb Z/d)^n,\quad\sigma\in S_n.
 \tag{7}
\]
Its order is \(n!d^n\varphi(d)\).

### 3.1. The quadratic rows

Let \(\chi\) be the character in the table; the block-fixing row
uses \(\chi=\operatorname{sgn}\). Put
\[
 E=D\eta,\qquad K=F_d(\sqrt E).
 \tag{8}
\]
Write \(E=e r^2\), with \(r\in\mathbb Q^*\) and squarefree
\(e\in\mathbb Z\). If \(e=1\), set \(\Delta=1\) and
\(\chi_\Delta=1\). Otherwise let \(\Delta\) be the fundamental
discriminant of \(\mathbb Q(\sqrt e)\): \(\Delta=e\) when
\(e\equiv1\pmod4\), and \(\Delta=4e\) otherwise.

If \(|\Delta|\nmid d\), the arithmetic group is the full group (7),
and \([K:\mathbb Q]=2\varphi(d)\). If \(|\Delta|\mid d\), its
exact elements are those in (7) satisfying
\[
 \chi(v,\sigma)=(\Delta/u),
 \tag{9}
\]
and \([K:\mathbb Q]=\varphi(d)\). Here \((\Delta/u)\) is the
Kronecker symbol, including the trivial character for \(\Delta=1\).
In the latter case the arithmetic order is \(n!d^n\varphi(d)/2\).

### 3.2. The quartic-character row

Here \(n=2\), \(h=\gcd(d,b,4)>1\), and the pair is ordered
\((-1,-2)\). The exact constants are
\[
 K=F_d(\delta),\qquad\delta^h=\eta.
 \tag{10}
\]
Section 6 explicitly computes \(k=[K:F_d]\), \(s=h/k\), and
\(J(u)\pmod s\). The complete arithmetic group consists of (7) with
\[
 \theta_h(v,\sigma)\equiv J(u)\pmod s.
 \tag{11}
\]
Its order is \(2d^2\varphi(d)/s\), and the constant degree is
\(k\varphi(d)\). Only integer valuations, divisibility, and one
quadratic character enter Section 6; no radical rank or auxiliary
Galois group remains unspecified.

### 3.3. Exact arithmetic irreducibility

For \(n\ge2\), (2) is irreducible over \(\mathbb Q(t)\) except
exactly when
\[
 n=2,\quad\{\lambda,\mu\}=\{-2,\infty\},\quad2\mid b,
 \quad\eta\in\mathbb Q^{*2}.
 \tag{12}
\]
Then the two factors (6) are its complete irreducible factorization
over \(\mathbb Q(t)\). If \(\eta\) is nonsquare, the polynomial
is irreducible over \(\mathbb Q(t)\), although geometrically reducible:
the nontrivial action on \(\sqrt\eta\) exchanges the two blocks.

## 4. Geometric proof and completeness of the exception table

We record the seed facts to identify precisely what is reused. The
powered spectral family \(\mathcal L_n(X^d;s)\) has geometric group
\(W_{n,d}\), constants \(F_d\), and arithmetic group (7). Its only
possible branch points in the \(s\)-line are
\(-1,-2,\ldots,-n,\infty\). At \(s=-j\),
\[
 \mathcal L_n(Y;-j)=Y^j\mathcal L_{n-j}(Y;j).
 \tag{13}
\]
The nonzero roots on the right are simple. Expanding around this fiber
gives one \(j\)-cycle on spectral roots, and after \(Y=X^d\), one
\(jd\)-cycle with total coordinate rotation one. These yield the
symmetric seed and full Kummer group: the \(n\)- and \((n-1)\)-cycles
give double transitivity, the transposition gives \(S_n\), and the
single simple zero at \(s=-1\) gives every private Kummer valuation.
For \(n=2\), the transposition alone gives the symmetric seed.

Schur's discriminant formula is
\[
 \operatorname{disc}_Y\mathcal L_n(Y;s)
 =\prod_{j=2}^n j^j(s+j)^{j-1}.
 \tag{14}
\]
The previous normalized-cover proof supplies its direct resultant
derivation and the local expansion in (13). A primary printed source
for (14), with attribution to Schur, is Hajir (2005), equation (1.1).

If the two branch points of \(R\) are nonrational, they are disjoint
from this seed branch set. Every nontrivial subextension of the cyclic
cover ramifies at both branch points. Consequently its intersection
with the seed splitting field is trivial, and the full wreath group
persists. This already proves the genuinely nonrational branch case.

For a rational pair, rescaling \(z\) over \(\mathbb C\) absorbs
\(\eta\), so the geometric classification agrees with the normalized
one. Its completeness can also be seen directly. For \(n\ge2\),
\(W_{n,d}^{\rm ab}=C_d\times C_2\), with all characters
\[
 \rho_{a,e}(v,\sigma)=\zeta_d^{a\sum v_i}(-1)^{e p(\sigma)},
 \qquad e\in\{0,1\}.
 \tag{15}
\]
Writing \(q=\zeta_d^a\), the value on inertia at \(-j\) is
\(q(-1)^{e(j-1)}\); at infinity it is
\(q^{-n}(-1)^{e n(n-1)/2}\), the inverse product of finite values.
An intersection with a cyclic two-point cover is detected exactly by
characters supported on that branch pair, of order dividing \(b\).

For \(e=0,q\ne1\), every finite point occurs, so only \(n=2\)
is possible; infinity disappears only for \(q=-1\). For \(e=1,q=1\),
the finite support is the even negative integers, giving the sign rows.
For \(e=1,q=-1\), it is the odd negative integers, giving the twisted
rows. For \(e=1,q\ne\pm1\), every finite point again occurs;
\(n=2\) is necessary and infinity disappears precisely for \(q=\pm i\).
These are exactly the order-four row. The infinity formula excludes
every additional pair and every higher degree. This proves the table
without relying on a finite search.

The transitivity assertions follow from the displayed permutation
groups. The exceptional block-fixing factors (6) are irreducible:
each radicand has a simple zero away from \(z=0\), which gives a
primitive Kummer valuation for every \(d\).

### 4.1. A stronger full-group theorem for every degree at least six

**Corollary.** Let \(n\ge6\), \(d\ge1\), and let
\(R(t)\in\mathbb Q(t)\) be nonconstant. Suppose the geometric
Galois closure of \(\mathbb C(t)/\mathbb C(R(t))\) has genus zero.
Then \(\mathcal L_n(X^d;R(t))\) is irreducible and has geometric
group \(W_{n,d}\), constant field \(\mathbb Q(\zeta_d)\), and the
full arithmetic semilinear action (7). No cyclicity assumption on
the parameter map is needed in this corollary.

**Proof.** The splitting group \(G=W_{n,d}\) has no nontrivial
perfect quotient. Indeed the image of its normal abelian rotation
subgroup in a perfect quotient is abelian, and the quotient by that
image is a perfect quotient of \(S_n\). The normal-subgroup
classification of \(S_n\), for \(n\ge6\), leaves only the trivial
perfect quotient; the original quotient would then be both abelian
and perfect, hence trivial. It follows that every nontrivial quotient
of \(G\) has a nontrivial cyclic quotient.

Every nontrivial cyclic quotient of the seed splitting field has at
least three branch points. This is exactly the character-support
calculation above: for \(n\ge6\), neither the even-index support,
the odd-index support, nor the full finite support can fit in two
points.

Let \(E/\mathbb C(s)\) be the seed splitting field, and let
\(\mathbb C(z)/\mathbb C(s)\) be the geometric Galois closure of
the parameter map. If their intersection were nontrivial, its Galois
group would be a nontrivial quotient of \(G\), hence would have a
nontrivial cyclic quotient. The associated cyclic subfield lies in
\(\mathbb C(z)\) and is rational by Lüroth's theorem. A nontrivial
cyclic map between rational curves has exactly two branch points,
by the projective-matrix proof in Section 1. This contradicts the
three-branch lower bound. Thus the fields are linearly disjoint.
The full group persists over the closure and therefore over its
intermediate field \(\mathbb C(t)\). The ordinary arithmetic
upper-bound argument gives (7) and its exact constants. \(\square\)

This includes every rational Galois map and every intermediate
quotient of one. For example, all Chebyshev parameter maps
\(R(t)=T_b(t)\) qualify: with \(t=(z+z^{-1})/2\), one has
\(T_b(t)=(z^b+z^{-b})/2\), whose geometric normal closure is the
rational dihedral cover. The corollary also applies after rational
Möbius transformations on either side. The low-degree exception
table in Section 2 remains a statement only about cyclic parameter
covers; it is not asserted for arbitrary genus-zero closures.

## 5. Arithmetic proof: the twist is retained exactly

Let \(N_n=\prod_{j=1}^n(s+j)\), the product of the spectral roots,
and let \(\Delta_n\) denote (14). The relevant square classes are
\[
 \begin{array}{c|c}
 \text{sign character}&\text{square class of }\Delta_n\\\hline
 n=2&s+2\\
 n=3&3(s+2)\\
 n=4&3(s+2)(s+4)\\
 n=5&15(s+2)(s+4)
 \end{array}
 \tag{16}
\]
and the twisted character is realized by a square root of
\(N_n\Delta_n\), whose square class is \(s+1\) for \(n=2\),
and \(3(s+1)(s+3)\) for \(n=3,4\).

For a finite exceptional pair \(\lambda=-j,\mu=-k\), formula (3)
gives
\[
 (s+j)(s+k)=(k-j)^2\frac{\eta z^b}{(1-\eta z^b)^2}.
 \tag{17}
\]
For an infinite pair the relevant factor is simply
\(s-\lambda=\eta z^b\). Thus when \(b\) is even the character
square root becomes a rational function times \(\sqrt{D\eta}\).
This proves the constants and compatibility (8)--(9), including the
sign. The quadratic conductor theorem determines exactly whether
these constants already lie in \(F_d\).

For the order-four row, write \(r^2=s+2\) and choose
\(y_1=r^2+r\), \(y_2=r^2-r\), with \(\beta_i^d=y_i\). Then
\[
 Z=\frac{(\beta_1\beta_2)^{d/4}}r,
 \qquad Z^4=\frac{s+1}{s+2},
 \tag{18}
\]
and \(Z\mapsto i^{\sum v_i+2p(\sigma)}Z\). For the order-two
subcharacter use
\[
 Z_2=\frac{(\beta_1\beta_2)^{d/2}}{s+2},
 \qquad Z_2^2=\frac{s+1}{s+2},
 \tag{19}
\]
which transforms by \((-1)^{\sum v_i}\). With the fixed pair order
\((-1,-2)\), the ratio in (18)--(19) is exactly \(\eta z^b\).
Normalize the relevant radical as \(\delta z^{b/h}\); then
\(\delta^h=\eta\), and the arithmetic action on \(\delta\) gives
precisely (11).

All these are exact upper permutation bounds. The geometric groups
already proved, multiplied by the degrees of the visibly contained
constant fields, attain the upper-bound orders. Equality proves the
arithmetic groups and excludes further constants. This also proves
the arithmetic factorization statement (12).

## 6. An explicit rational-radical rule

This elementary rule is included to make the arithmetic actions fully
evaluated. It is proved in the earlier zero-base cyclic-cover appendix;
we reproduce the proof and formulas needed here. Let \(h\mid d\),
\(\epsilon\in\mathbb Q^*\), and choose
\(\delta=\epsilon^{1/h}>0\) for positive \(\epsilon\), and
\(\delta=|\epsilon|^{1/h}\zeta_{2h}\) for negative \(\epsilon\).
Put \(k=[F_d(\delta):F_d]\), \(s=h/k\).

For \(\epsilon=1\), \(k=1\) and \(J(u)=0\pmod h\).
For \(\epsilon=-1\), \(k=2\) exactly when \(h\) is even and
\(d/h\) is odd, and otherwise \(k=1\); set
\(J(u)=(u-1)/2\pmod s\).

For \(|\epsilon|\ne1\), write \(|\epsilon|=q^g\), where
\(q>0\) is rational and its nonzero prime valuations have gcd one.
Thus \(g\) is the gcd of the absolute nonzero valuations of
\(|\epsilon|\). Put
\[
 a=\gcd(g,h),\qquad m=h/a,\qquad r=g/a.
 \tag{20}
\]
Let \(D_0>1\) represent the positive square class of \(q\), and
let \(\Delta_0\) be the fundamental discriminant of
\(\mathbb Q(\sqrt{D_0})\).

| Case | Exact \(k\) |
|---|---|
| \(\epsilon>0\), \(m\) odd | \(m\) |
| \(\epsilon>0\), \(m\) even | \(m/2\) if \(\Delta_0\mid d\); otherwise \(m\) |
| \(\epsilon<0\), \(m\) odd | \(2m\) if \(h\) even and \(d/h\) odd; otherwise \(m\) |
| \(\epsilon<0\), \(m\) even, and \(4\mid m\) or \(2\mid d/h\) | \(m/2\) if \(\Delta_0\mid d\); otherwise \(m\) |
| \(\epsilon<0\), \(m\equiv2\pmod4\), and \(d/h\) odd | \(m/2\) if \(\Delta_0\mid2d\), \(\Delta_0\nmid d\); otherwise \(m\) |

Choose any odd lift of \(u\in(\mathbb Z/d)^*\). Define
\[
 J(u)=\begin{cases}
 0,&\epsilon>0,\ k\ne m/2,\\
 a(1-(\Delta_0/u))/2,&\epsilon>0,\ k=m/2,\\
 (u-1)/2,&\epsilon<0,\ k\ne m/2,\\
 (u-1)/2+a(1-(\Delta_0/u))/2,&\epsilon<0,\ k=m/2.
 \end{cases}
 \tag{21}
\]
Every result is taken modulo \(s\). These formulas are independent
of the odd lift; in the last cancellation case both terms change by
\(a\pmod{2a}\) when the lift is changed by \(d\).

**Proof.** A positive pure radical \(\gamma\) in an abelian extension
of \(\mathbb Q\) satisfies \(\gamma^2\in\mathbb Q\): its field
is Galois and real, so its conjugates, roots of the same binomial,
can only be \(\gamma,-\gamma\). If \(\delta^j\in F_d\), divide by
its root-of-unity factor in an abelian cyclotomic extension. Applying
this observation and the valuation gcd-one condition gives
\(m\mid2j\). Kummer theory makes \(k\) the least positive exponent
with \(\delta^k\in F_d\).

For positive \(\epsilon\), \(\delta^m=q^r\), while for even
\(m\), \(\delta^{m/2}=q^{r/2}\) is a rational multiple of
\(\sqrt{D_0}\). For negative \(\epsilon\), the corresponding values
are \(q^r\zeta_{2a}\) and \(q^{r/2}\zeta_{4a}\). The cyclotomic
criterion
\[
 \sqrt{D_0}\in\mathbb Q(\zeta_N)\iff\Delta_0\mid N
 \tag{22}
\]
gives the table. In its final line \(\zeta_{4a}\notin F_d\) but
\(F_d(\zeta_{4a})=\mathbb Q(\zeta_{2d})\) is quadratic over \(F_d\).
The product \(\sqrt{D_0}\zeta_{4a}\) belongs to \(F_d\) exactly
when both factors change sign over this quadratic extension, which
means \(\Delta_0\mid2d\) and \(\Delta_0\nmid d\).

An automorphism extending \(\zeta_d\mapsto\zeta_d^u\) sends
\(\delta\mapsto\zeta_h^j\delta\) precisely when
\[
 \zeta_s^j=\sigma_u(\delta^k)/\delta^k.
 \tag{23}
\]
Quadratic cyclotomic action is \(\sqrt{D_0}\mapsto
(\Delta_0/u)\sqrt{D_0}\); inserting the preceding expressions for
\(\delta^k\) gives (21). This proves the complete degree and action
rule, including all higher-power exclusions. \(\square\)

The quadratic conductor and character facts in (22)--(23) are proved
in Brian Conrad's author note, *Quadratic characters associated to
quadratic fields*, Lemma 1.1 and Theorems 3.3--3.4.

## 7. Degree one, including all reducible boundaries

For \(n=1\), (2) is \(X^d-R(t)-1\). Unless the branch pair is
\(\{-1,\infty\}\), its radicand has a simple zero or pole, and the
geometric group is \(C_d\), with full affine arithmetic action and
constants \(F_d\).

For the exceptional pair, use \(R=-1+\eta z^b\). Put
\(h=\gcd(d,b)\). The polynomial is \(X^d-\eta z^b\); its geometric
group is \(C_{d/h}\), its constants are
\(F_d(\eta^{1/h})\), and its exact arithmetic permutations are
\[
 j\longmapsto uj+v\quad(j\in\mathbb Z/d),\qquad
 v\equiv J(u)\pmod s,
 \tag{24}
\]
where Section 6 uses \(\epsilon=\eta\). Its arithmetic order is
\(d\varphi(d)/s\).

The arithmetic irreducibility criterion is entirely explicit:
\[
 \eta\notin\mathbb Q^{p}\ \text{for every prime }p\mid h,
 \qquad
 \eta\notin-4\mathbb Q^4\ \text{if }4\mid h.
 \tag{25}
\]
When \(h=1\), these conditions are empty. This is the classical
Vahlen--Capelli binomial criterion, applied to \(Z^h-\eta\).
For a complete factorization, let its monic irreducible factors be
\(A_\nu(Z)\); equivalently they are the explicitly determined orbits
of the constant action (23) on its \(h\) roots. Then the irreducible
factors over \(\mathbb Q(t)\) are exactly
\[
 z^{(b/h)\deg A_\nu}
 A_\nu(X^{d/h}/z^{b/h}).
 \tag{26}
\]
Indeed if \(A_\nu(\theta)=0\), the valuation of
\(\theta z^{b/h}\) is coprime to \(d/h\), so
\(X^{d/h}-\theta z^{b/h}\) has full degree over
\(\mathbb Q(\theta)(z)\). Taking degrees proves irreducibility of
each lifted factor. This also proves the equivalence used in (25).

## 8. Explicit regular alternating and quaternionic examples

### Regular \(A_4\) and \(A_5\)

For any \(m\ge1\), set \(u=3t^{2m}\), \(w=1-u\). The quartic
\[
 w^4X^4-8w^3X^3+12(1+u)w^2X^2
 -16u(1+u)wX+4u(1+u)(3u-1)
 \tag{27}
\]
is irreducible over \(\mathbb Q(t)\) with arithmetic and geometric
group \(A_4\), and constants \(\mathbb Q\). It equals
\(w^4\mathcal L_4(X;(-2+4u)/(1-u))\). Its discriminant square
class is \(3\eta=9\), so the quadratic constants are removed exactly.

For any \(m\ge1\), set \(u=15t^{2m}\), \(w=1-u\). The quintic
\[
 \begin{split}
 w^5X^5&-5(3-u)w^4X^4+20(3-u)w^3X^3\\
 &-20(1+u)(3-u)w^2X^2+20u(1+u)(3-u)wX\\
 &-4u(3u-1)(1+u)(3-u)
 \end{split}
 \tag{28}
\]
is irreducible with arithmetic and geometric group \(A_5\), and
constants \(\mathbb Q\). It is
\(w^5\mathcal L_5(X;(-2+4u)/(1-u))\); the discriminant square
class \(15\eta=225\) is a rational square. These are regular
function-field realizations, with no claim that every numerical
specialization preserves the group.

### All rational twists of the quaternionic octic

For \(\eta\in\mathbb Q^*\) and \(m\ge1\),
\[
 (1-\eta t^{4m})^2X^8-2(1-\eta t^{4m})X^4+\eta t^{4m}
 \tag{29}
\]
is irreducible and has geometric group \(Q_8\). Its constants are
\(\mathbb Q(i,\eta^{1/4})\), and (11), with \(d=h=4\), gives
every arithmetic permutation. For \(\eta=1,4,2\), the arithmetic
orders are respectively \(16,32,64\). In the last case it is the full
semilinear \(C_4\wr S_2\) group. The \(Q_8\) assertion follows from
the generators \(r=((1,-1),1)\), \(q=((2,0),(12))\) of \(J_{4,4}\),
which satisfy \(r^4=1\), \(r^2=q^2\ne1\), and \(qrq^{-1}=r^{-1}\).

### An explicit nonrational branch pair in every covering degree

Define rational polynomials by
\[
 (t+i)^b=A_b(t)+iB_b(t),\qquad R_b(t)=A_b(t)/B_b(t).
 \tag{30}
\]
Thus \(R_1=t\), \(R_2=(t^2-1)/(2t)\), and
\(R_3=(t^3-3t)/(3t^2-1)\). They have rational coefficients and
\[
 R_b=i\frac{(t+i)^b+(t-i)^b}{(t+i)^b-(t-i)^b},\qquad
 A_b'B_b-A_bB_b'=b(t^2+1)^{b-1}.
 \tag{31}
\]
The map is conjugate over \(\mathbb C\) to the power map. For
\(b\ge2\) it has branch pair \(\{i,-i\}\), while \(R_1=t\)
is unramified. Consequently
\(\mathcal L_n(X^d;R_b(t))\) has full geometric \(C_d\wr S_n\)
and full arithmetic semilinear action, for every \(n\ge2,d,b\ge1\).

## 9. Sources and scope comparison

- The [earlier Atlas normalized cyclic-cover proof](laguerre-normalized-cyclic-parameter-covers.html) supplies the seed
  monodromy and complete geometric character-support computation.
  The current additions retain arbitrary rational twists and all
  geometrically cyclic rational maps; those arithmetic conclusions
  were not part of the normalized theorem.
- F. Hajir, *On the Galois group of generalized Laguerre polynomials*,
  J. Théor. Nombres Bordeaux 17 (2005), 517--525, equation (1.1):
  <https://ftp5.gwdg.de/pub/EMIS/journals/JTNB/2005-2/article6.pdf>.
  This is the inspected source for Schur's discriminant formula;
  Schur's original paper was not inspected here.
- B. Conrad, *Quadratic characters associated to quadratic fields*,
  Lemma 1.1 and Theorems 3.3--3.4:
  <https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf>.
- B. Koley and A. S. Reddy, *Irreducibility of* \(x^n-a\),
  arXiv:2006.03787v1, Theorem 1, for the classical Vahlen--Capelli
  criterion: <https://arxiv.org/pdf/2006.03787v1>.
  Attribution to Vahlen and Capelli is retained.
