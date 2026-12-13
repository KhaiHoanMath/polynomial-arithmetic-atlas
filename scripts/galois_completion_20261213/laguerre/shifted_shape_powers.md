# Laguerre polynomials with a translated shape parameter: all degrees and both powers

Research note prepared 13 December 2026. The parameter is transcendental.
The theorem determines every group in the stated family, including its
reducible boundaries. It does not determine all fixed numerical Laguerre
shapes or every rational parameter substitution. No historical-priority
claim is made.

## 1. Definition and complete classification

Use the monic normalization

\[
 \mathcal L_n(Y;s)=(-1)^n n!L_n^{(s)}(Y)
 =\sum_{k=0}^n(-1)^{n+k}\frac{n!}{k!}
       \binom{n+s}{n-k}Y^k.
 \tag{1}
\]

Here the binomial coefficient is a polynomial in its upper argument.
For integers \(n,d,b\ge1\), a rational number \(c\), and an indeterminate
\(t\), put

\[
 F_{n,d,b,c}(X,t)=\mathcal L_n(X^d;c+t^b).
 \tag{2}
\]

Let \(C_d=\mathbb Z/d\mathbb Z\), written additively, and
\(W_{n,d}=C_d^n\rtimes S_n\). The action on \(nd\) roots is

\[
 (i,j)\longmapsto(\sigma(i),j+v_i),
 \qquad v\in C_d^n,\quad\sigma\in S_n.
 \tag{3}
\]

When \(d\) is even define the subgroup

\[
 H_d=\left\{(v_1,v_2,\sigma)\in C_d^2\rtimes S_2:
       v_1+v_2\equiv\operatorname{par}(\sigma)\pmod2\right\},
 \tag{4}
\]

where \(\operatorname{par}(\sigma)\) is zero or one. In particular
\(H_2\cong C_4\); this is a twisted condition, not the ordinary
rotation-sum-zero subgroup.

**Theorem 1 (complete geometric groups).** For \(n\ge2\), the group of
(2) over \(\mathbb C(t)\) is exactly as follows.

| Scope | Geometric group | Geometric factorization |
|---|---|---|
| \(n\ge4\), all \(c,d,b\) | \(W_{n,d}\) | Irreducible |
| \(n=3\), except \(c=-2\) and even \(b\) | \(W_{3,d}\) | Irreducible |
| \(n=3,c=-2\), even \(b\) | \(C_d^3\rtimes A_3\) | Irreducible |
| \(n=2,c=-2\), even \(b\) | \(C_d^2\) on two fixed blocks | Two irreducible factors of degree \(d\) |
| \(n=2,c=-1\), both \(b,d\) even | \(H_d\) | Irreducible |
| Every other \(n=2\) case | \(W_{2,d}\) | Irreducible |

In the split quadratic row, writing \(m=b/2\), the exact factors are

\[
 F_{2,d,b,-2}
 =\bigl(X^d-t^{2m}-t^m\bigr)
  \bigl(X^d-t^{2m}+t^m\bigr).
 \tag{5}
\]

The assertion of irreducibility therefore has no unlisted exception.
The group orders in the six rows are respectively
\(n!d^n,6d^3,3d^3,d^2,d^2,2d^2\).

**Theorem 2 (arithmetic groups and exact constants).** In every row
except the exceptional cubic row, the exact constant field of the
splitting field over \(\mathbb Q(t)\) is \(\mathbb Q(\zeta_d)\).
The arithmetic action consists of all permutations

\[
 (i,j)\longmapsto(\sigma(i),u j+v_i),
 \qquad u\in(\mathbb Z/d\mathbb Z)^\times,
 \tag{6}
\]

whose \((v,\sigma)\) obey the corresponding row of Theorem 1.
For \(H_d\), the parity condition (4) is unchanged; all units modulo
an even \(d\) are odd.

In the exceptional cubic row the exact constant field is

\[
 K=\mathbb Q(\zeta_d,\sqrt3).
 \tag{7}
\]

The arithmetic permutations are (6), with arbitrary \(v\in C_d^3\),
and with \(\sigma\in S_3\) and \(\tau\in\operatorname{Gal}(K/\mathbb Q)\)
satisfying

\[
 \tau(\zeta_d)=\zeta_d^u,
 \qquad \operatorname{sgn}(\sigma)
            =\frac{\tau(\sqrt3)}{\sqrt3}.
 \tag{8}
\]

This description includes the case \(\sqrt3\in\mathbb Q(\zeta_d)\);
one must not count that quadratic constant twice.

### The degree-one boundary

For \(n=1\), equation (2) is

\[
 X^d-t^b-c-1.
 \tag{9}
\]

If \(c\ne-1\), it is geometrically irreducible with geometric group
\(C_d\), arithmetic group \(C_d\rtimes(\mathbb Z/d\mathbb Z)^\times\),
and constant field \(\mathbb Q(\zeta_d)\).

If \(c=-1\), put \(g=\gcd(d,b)\), \(D=d/g\), \(B=b/g\).
Its geometric group is \(C_D\), with \(g\) orbits, and its arithmetic
splitting field is

\[
 \mathbb Q(\zeta_d,t^{1/D}).
 \tag{10}
\]

On root labels \(j\in\mathbb Z/d\mathbb Z\), its arithmetic group is

\[
 j\longmapsto u j+g h,
 \qquad h\in\mathbb Z/D\mathbb Z,
 \quad u\in(\mathbb Z/d\mathbb Z)^\times.
 \tag{11}
\]

For the homogeneous cyclotomic polynomial
\(\Phi_e(U,V)=V^{\varphi(e)}\Phi_e(U/V)\), the exact irreducible
factorization over \(\mathbb Q(t)\) is

\[
 X^d-t^b=\prod_{e\mid g}\Phi_e(X^D,t^B).
 \tag{12}
\]

Each displayed factor has degree \(D\varphi(e)\). This also covers
\(d=1\), \(D=1\), and all linear factors.

## 2. The local Laguerre fibers

For \(1\le j\le n\), the finite sum (1) gives

\[
 \mathcal L_n(Y;-j)
       =Y^j\mathcal L_{n-j}(Y;j),
 \qquad
 \mathcal L_n(0;s)=(-1)^n\prod_{k=1}^n(s+k).
 \tag{13}
\]

The first identity can be checked coefficient by coefficient; it includes
\(j=n\), with \(\mathcal L_0=1\). The polynomial
\(\mathcal L_{n-j}(Y;j)\) has distinct positive roots, and its constant
term is nonzero. These facts follow from Laguerre orthogonality for the
positive weight \(Y^j e^{-Y}\) on \((0,\infty)\); see DLMF
Sections 18.3 and 18.2(vi).

Write \(z=s+j\). In the local equation at \((s,Y)=(-j,0)\), the
coefficient of \(Y^j\) is a nonzero constant modulo \(z\), and the
constant coefficient has valuation exactly one by (13). Every coefficient
of \(Y^k\), \(0\le k<j\), vanishes modulo \(z\).
The Newton polygon has a segment from \((0,1)\) to \((j,0)\).
Thus the \(j\) roots approaching zero have valuation \(1/j\);
the other \(n-j\) roots are distinct nonzero analytic units.

More explicitly, after \(z=w^j\), write \(Y=w Z\) and divide the
local equation by \(w^j\). At \(w=0\) it becomes
\(a Z^j+a_0=0\) with \(aa_0\ne0\). Its roots are simple, so Hensel's
lemma lifts all of them. Positive local monodromy is one \(j\)-cycle,
and fixes every other root.

After substituting \(Y=X^d\), the same calculation gives a single
cycle of length \(jd\) on the roots tending to zero. In the wreath
coordinates (3), its image has a \(j\)-cycle in \(S_n\) and has

\[
 \sum_i v_i=1\pmod d,
 \qquad \operatorname{par}(\sigma)=j-1\pmod2.
 \tag{14}
\]

One may label the radicals so that the sum is one: after \(j\) turns,
one spectral root makes one positive turn around zero, so its chosen
\(d\)-th root is multiplied by \(\zeta_d\). The same conclusion
also follows directly from the \(jd\)-cycle.

## 3. The full group before translating and powering the parameter

Let \(E/\mathbb C(s)\) be the splitting field of
\(\mathcal L_n(Y;s)\), with \(n\ge2\).
The local fiber at \(s=-n\) gives an \(n\)-cycle, so the group is
transitive. For \(n\ge3\), the fiber at \(s=-(n-1)\) gives an
\((n-1)\)-cycle with one fixed root. A point stabilizer is therefore
transitive on the remaining points, making the group doubly transitive.
The fiber at \(s=-2\) gives a transposition. Conjugating that
transposition by a doubly transitive group supplies every transposition,
and hence the group is \(S_n\). For \(n=2\) the same conclusion
follows directly from its transposition.

At \(s=-1\), all spectral roots are simple, exactly one is zero,
and that root has valuation one. Label the roots \(y_i\).
If

\[
 \prod_i y_i^{a_i}\in E^{\times d},
 \qquad a_i\in\mathbb Z/d\mathbb Z,
 \tag{15}
\]

take a place of \(E\) at which \(y_i\) is the sole zero. It is
unramified over \(s=-1\), so (15) gives \(a_i=0\pmod d\).
The \(S_n\)-conjugates of this place give the same conclusion for every
\(i\). Therefore the \(y_i\) have no nonzero multiplicative relation
modulo \(d\)-th powers. Kummer theory gives the full kernel \(C_d^n\).
The whole group embeds in \(W_{n,d}\), surjects to \(S_n\), and has
this full kernel. Consequently

\[
 \operatorname{Gal}_{\mathbb C(s)}\mathcal L_n(X^d;s)=W_{n,d}.
 \tag{16}
\]

This argument proves irreducibility and the complete group; no numerical
specialization or assertion about the size of a Galois group is being
inferred from a finite calculation.

## 4. Cyclic base change and the complete exception list

We record the elementary character calculation used to pass from (16)
to (2).

**Lemma 3 (characters of a full radical wreath product).** For
\(n\ge2\), every character of \(W_{n,d}\) into \(\mathbb C^\times\)
has the form

\[
 \chi_{a,\epsilon}(v,\sigma)
   =\zeta_d^{a\sum_i v_i}\operatorname{sgn}(\sigma)^\epsilon,
 \quad a\in\mathbb Z/d\mathbb Z,\quad\epsilon\in\{0,1\}.
 \tag{17}
\]

Indeed, conjugation by \(S_n\) makes the character equal on all coordinate
generators of \(C_d^n\), and the abelianization of \(S_n\) is its sign
quotient. Thus \(W_{n,d}^{\mathrm{ab}}=C_d\times C_2\).

Let \(L/\mathbb C(s)\) be the field in (16), and let
\(T=\mathbb C(t)\) with \(s=c+t^b\). The extension
\(T/\mathbb C(s)\) is cyclic of degree \(b\) and is ramified only at
\(s=c,\infty\). Its subextensions are
\(\mathbb C((s-c)^{1/e})\), for \(e\mid b\).
The intersection \(I=L\cap T\) is consequently a cyclic extension
ramified at no finite point other than \(c\).

Every character of \(\operatorname{Gal}(I/\mathbb C(s))\), pulled back
to \(W_{n,d}\), must therefore be trivial on inertia at \(s=-j\) whenever
\(-j\ne c\). By (14) and (17), this condition is

\[
 \zeta_d^a(-1)^{\epsilon(j-1)}=1
 \qquad(-j\ne c).
 \tag{18}
\]

If \(c\ne-1\), the equation with \(j=1\) forces \(a=0\).
For \(n\ge4\), at least one of \(-2,-4\) differs from \(c\),
so (18) also forces \(\epsilon=0\). Hence \(I=\mathbb C(s)\).
For \(n=2,3\), the only remaining possibility is \(c=-2\),
with the sign character.

If \(c=-1\) and \(n\ge3\), the equations at \(j=2,3\) are
\(\zeta_d^a(-1)^\epsilon=1\) and \(\zeta_d^a=1\), so again both
characters are trivial. If \(c=-1,n=2\), a nontrivial character is
possible precisely when \(d\) is even, and it is

\[
 \chi(v,\sigma)=(-1)^{\sum_i v_i}
                         \operatorname{sgn}(\sigma).
 \tag{19}
\]

These arguments bound every possible intersection, including cyclic
quotients of composite order. In particular no other prime or higher
power can enter the exception list.

We next show that the remaining quadratic intersections really occur.
The two explicit discriminants are

\[
 \operatorname{disc}_Y\mathcal L_2(Y;s)=4(s+2),\qquad
 \operatorname{disc}_Y\mathcal L_3(Y;s)=108(s+2)(s+3)^2.
 \tag{20}
\]

Over \(\mathbb C(s)\), the sign field in either case is
\(\mathbb C(s,\sqrt{s+2})\). When \(c=-2\), it is contained in
\(T\) if and only if \(b\) is even. The resulting groups are the
kernels of sign, namely \(C_d^2\) and \(C_d^3\rtimes A_3\).

For \(n=2\), put \(r=\sqrt{s+2}\). Its two spectral roots are
\(y_1=r^2+r\), \(y_2=r^2-r\). Choose \(\beta_i^d=y_i\).
When \(d\) is even the element

\[
 z=\frac{(\beta_1\beta_2)^{d/2}}{r}
 \quad\text{satisfies}\quad z^2=s+1.
 \tag{21}
\]

A permutation in \(W_{2,d}\) acts on \(z\) by exactly (19).
Thus the quadratic field for (19) is
\(\mathbb C(s,\sqrt{s+1})\). For \(c=-1\), it lies in \(T\) exactly
when \(b\) is even. Its kernel is (4).

For finite Galois extensions, the group after base change is
\(\operatorname{Gal}(L/I)\); this proves every row of Theorem 1.
The two factors (5) are immediate from the quadratic formula. Each
radicand has a simple nonzero zero, so each binomial factor is
irreducible over \(\mathbb C(t)\). All other displayed groups act
transitively. For \(H_d\), the rotations \((a,-a)\) act transitively
within each block, and a lift of the swap has rotation sum odd, so it
connects the two blocks.

## 5. Arithmetic descent and constant fields

The roots can be labeled \(\zeta_d^j\beta_i\), with
\(\beta_i^d=y_i\). Hence every arithmetic automorphism has form (6),
and the splitting field contains \(\zeta_d\), since it contains the
ratios of roots in each block. When \(d=1\), this statement simply
means \(\mathbb Q(\zeta_1)=\mathbb Q\).

In each full-wreath row, the group over \(\mathbb Q(\zeta_d)(t)\)
embeds in \(W_{n,d}\), while its geometric subgroup is already
\(W_{n,d}\). These groups agree. Consequently the field is regular over
\(\mathbb Q(\zeta_d)\), so there are no further constants. Restriction
to the constants is surjective; the full geometric kernel then supplies
every permutation (6).

In the split quadratic row, the two spectral roots in (5) belong to
\(\mathbb Q(t)\). Thus the arithmetic projection fixes both blocks.
Over \(\mathbb Q(\zeta_d)(t)\) the upper bound \(C_d^2\) agrees with
the geometric group, giving the same constant-field conclusion and all
of the asserted semilinear actions.

In the twisted quadratic row, normalize (21) as
\(z=t^{b/2}\). It is a rational function, so every arithmetic
automorphism fixes it. The same calculation as in (21) imposes
\((-1)^{v_1+v_2}\operatorname{sgn}(\sigma)=1\), independent of the
cyclotomic multiplier \(u\). Thus its upper bound over
\(\mathbb Q(\zeta_d)(t)\) is \(H_d\), already its geometric group.
This proves the remaining assertion with constant field
\(\mathbb Q(\zeta_d)\).

In the exceptional cubic row, (20) becomes

\[
 \operatorname{disc}_Y\mathcal L_3(Y;t^b-2)
       =108t^b(t^b+1)^2.
 \tag{22}
\]

The Vandermonde in the three spectral roots, divided by
\(6t^{b/2}(t^b+1)\), is a square root of three. Thus the splitting
field contains \(K\) in (7), and the sign action is exactly (8).
Over \(K(t)\), the group embeds in \(C_d^3\rtimes A_3\), which is
already the geometric subgroup. Again the upper and lower bounds agree,
showing that \(K\) is the entire constant field. Surjectivity on the
constants and the full geometric kernel give every compatible action
in (8). This proves Theorem 2.

For the degree-one boundary with \(c\ne-1\), the radicand
\(t^b+c+1\) has simple nonzero zeros. A valuation at one of them gives
its order exactly \(d\) modulo \(d\)-th powers, proving the claimed
cyclic group. When \(c=-1\), the identity \(\gcd(B,D)=1\) identifies
the radical extension with \(\mathbb Q(t^{1/D})\), which proves
(10) and (11). A root of \(\Phi_e(X^D,t^B)\) recovers its primitive
\(e\)-th root of unity from \(X^D/t^B\). Over that cyclotomic field
the valuation \(B\) is coprime to \(D\), so the binomial is
irreducible of degree \(D\). Its degree over \(\mathbb Q(t)\) is
therefore \(D\varphi(e)\). This proves (12).

## 6. An explicit cyclic quartic and the role of specialization

The exceptional case \(n=d=b=2,c=-1\) is

\[
 X^4-2(t^2+1)X^2+t^2(t^2+1).
 \tag{23}
\]

It is irreducible over \(\mathbb Q(t)\), with geometric and arithmetic
group \(C_4\). A lift with \(\sigma=(12)\), \(v=(1,0)\) is a
four-cycle, so its cyclicity is visible in the root action.

For every nonzero integer \(m\), the specialization of (23) at \(t=m\)
is also irreducible with group \(C_4\). This additional numerical
statement has a separate elementary proof. Put \(a=m^2+1\); it is not
a rational square. Over \(K=\mathbb Q(\sqrt a)\), the two quadratic
radicands are \(a\pm\sqrt a\), of norm \(m^2a\), which is not a
rational square. Thus \(a+\sqrt a\) is not a square in \(K\), and
the quartic is irreducible. If
\(u^2=a+\sqrt a\), choose \(v=m\sqrt a/u\). Then
\(v^2=a-\sqrt a\), and conjugation of \(K/\mathbb Q\) extends as
\(u\mapsto v\), \(v\mapsto-u\). It generates the cyclic quartic
splitting field. This elementary fixed-shape argument also appears in
the Atlas's earlier integral Laguerre power note; it is an illustration
of the present parameter classification, not a separate novelty claim.

No such conclusion about arbitrary numerical specializations is inferred
from Theorem 1. For example, specialized cubic or higher-degree base
polynomials can acquire rational factors or a different discriminant
class. The theorem concerns precisely the function fields stated above.

## 7. Sources and comparison with the earlier scope

1. NIST Digital Library of Mathematical Functions,
   [18.5.12](https://dlmf.nist.gov/18.5.E12), the finite Laguerre expansion;
   [18.3](https://dlmf.nist.gov/18.3), the classical orthogonality data;
   [18.2(vi)](https://dlmf.nist.gov/18.2#vi), simplicity and location of
   zeros of orthogonal polynomials. The local calculations (13)--(14)
   are supplied here.
2. J. S. Milne, [Fields and Galois Theory, version 5.10
   (2022)](https://www.jmilne.org/math/CourseNotes/FT.pdf), Chapter 5,
   Kummer theory. The exact relation calculation used in (15) is supplied
   here, rather than assumed from a maximal possible radical group.
3. K.-H. Nguyen-Dang, [Charlier and Laguerre affine
   powers](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/charlier-laguerre-affine-actions.html),
   Polynomial Arithmetic Atlas, 12 December 2026. That theorem allows
   arbitrary spectral shifts with the parameter of form \(\eta t^b\).
   The present theorem allows every additive shape shift \(c+t^b\)
   with spectral substitution \(X^d\), and determines the extra
   low-degree groups and constant fields that the additive shift creates.
4. K.-H. Nguyen-Dang, [Integral Laguerre power
   actions](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/integral-laguerre-power-actions.html),
   Section 6, for the earlier fixed-shape cyclic-quartic argument cited
   after (23). Its separate arithmetic ranges are retained.

The method of Section 4 is a calculation of a cyclic field intersection
from explicit inertia characters. The completed exception list follows
from that proof in unbounded degree and exponents; finite checks are
diagnostics for the identities, labels, and small exceptional actions.
