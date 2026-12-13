# Complete joint groups at the nonzero base q = -1

Research proof, 13 December 2026. This completes the residual-factor
action at every incomplete period of order two, with every rational
shift and both positive powers. The periodic factorization is an
established recurrence consequence; the exact joint actions and
arithmetic constants are proved below. No historical-priority claim
is made.

## 1. Factorization in every seed degree

Use the monic continuous big q-Hermite recurrence
\[
 P_0=1,\quad P_1=Y-a,\quad
 P_{j+1}=(Y-aq^j)P_j-(1-q^j)P_{j-1}.
 \tag{1}
\]
At \(q=-1\), put \(A(Y,a)=Y^2-a^2-2\). Then
\[
 P_{2m}=A^m,\qquad P_{2m+1}=A^m(Y-a)\qquad(m\ge0).
 \tag{2}
\]
Induction proves this: the coefficient \(1-q^{2m}\) vanishes,
and the next step multiplies by \((Y+a)(Y-a)-2=A\).

Fix \(B\in\mathbb Q\), \(d,b\ge1\), and substitute
\(Y=B+X^d\), \(a=t^b\). Define
\[
 A_B=(B+X^d)^2-t^{2b}-2,\qquad C_B=X^d+B-t^b.
 \tag{3}
\]
They are coprime: at \(Y=a\), the first seed has value \(-2\).
The factor \(A_B\) is irreducible over \(\mathbb C(t)\), by the
[companion quadratic-seed theorem](continuous-big-q-hermite-quadratic-seed-powers.html). If \(B\ne0\), \(C_B\) is also
irreducible because \(t^b-B\) has simple zeros.

For \(B=0\), put \(h=\gcd(d,b)\), \(D=d/h\), \(c=b/h\).
Its complete irreducible factorization over \(\mathbb Q(t)\) is
\[
 C_0=X^d-t^b=\prod_{e\mid h}t^{c\varphi(e)}\Phi_e(X^D/t^c).
 \tag{4}
\]
Over \(\mathbb C(t)\), it has \(h\) binomial factors of degree
\(D\). Every factor of \(A_B\) occurs with multiplicity \(m\) in
(2), while the factors of \(C_B\), when present, have multiplicity
one. This completes factorization in every seed degree.

## 2. Exact groups for even seed degree

Let \(n=2m\ge2\). If \(B\ne0\), the geometric group is
\(C_d\wr S_2\), of order \(2d^2\), constants are
\(\mathbb Q(\zeta_d)\), and the arithmetic action is every
\[
 (i,j)\longmapsto(\sigma(i),uj+v_i),
 \tag{5}
\]
of order \(2d^2\varphi(d)\).
If \(B=0\), the geometric group is \(C_{2d}\), constants are
\(\mathbb Q(\zeta_{2d})\), and the arithmetic action is
\(j\mapsto uj+v\) on \(\mathbb Z/(2d)\), of order
\(2d\varphi(2d)\). Multiplicity \(m\) does not affect the splitting
field or the action on distinct roots.

## 3. Exact joint groups for odd seed degree

Let \(n=2m+1\ge3\).

**Nonzero rational shift.** If \(B\ne0\), the geometric group of
\(A_BC_B\) is
\[
 (C_d\wr S_2)\times C_d,\qquad\text{of order }2d^3.
 \tag{6}
\]
Constants are exactly \(\mathbb Q(\zeta_d)\). On the disjoint root
labels \((i,j)\), \(i=1,2\), \(j\in\mathbb Z/d\), for \(A_B\),
and \(k\in\mathbb Z/d\) for \(C_B\), all arithmetic permutations are
\[
 (i,j)\mapsto(\sigma(i),uj+v_i),\qquad k\mapsto uk+w,
 \tag{7}
\]
with arbitrary \(\sigma\in S_2\), \(v_1,v_2,w\in\mathbb Z/d\),
and one common \(u\in(\mathbb Z/d)^*\). Its order is
\(2d^3\varphi(d)\). The common multiplier is essential: this is not
the direct product of the two separate arithmetic groups.

**Zero shift.** If \(B=0\), use \(h,D\) from (4). The geometric
group is
\[
 C_{2d}\times C_D,\qquad\text{of order }2d^2/h.
 \tag{8}
\]
Constants are exactly \(\mathbb Q(\zeta_{2d})\). The arithmetic
action on the \(2d\) roots of \(A_0\) and \(d\) roots of \(C_0\) is
\[
 j\mapsto uj+v\pmod{2d},\qquad k\mapsto uk+w\pmod d,
 \qquad w=0\pmod h,
 \tag{9}
\]
where \(v\) is arbitrary and \(u\in(\mathbb Z/(2d))^*\), reduced
modulo \(d\) in the second action. Its order is
\(2d^2\varphi(2d)/h\).

For seed degree \(n=1\), only \(C_B\) remains. If \(B\ne0\),
its groups are \(C_d\) and the full affine group on \(\mathbb Z/d\),
with constants \(\mathbb Q(\zeta_d)\). If \(B=0\), use (4) and
the second action in (9), now with multiplier only modulo \(d\)
and constants \(\mathbb Q(\zeta_d)\); its arithmetic order is
\(d\varphi(d)/h\).

## 4. Proof of the joint-field assertions

For \(B\ne0\), the spectral fiber of \(Y^2-a^2-2\) at the real
point \(a=B\) is simple, and neither root is \(B\). Thus the
whole radical splitting field of \(A_B\) is unramified at every
point satisfying \(t^b=B\); these points are nonzero, so the
parameter power is unramified there as well. The cyclic splitting
field of \(C_B\) over \(\mathbb C(t)\) is totally ramified of
degree \(d\) at each such point. Every nontrivial subextension
remains ramified there. Its intersection with the first splitting
field is therefore trivial, proving (6).

For \(B=0\), the splitting field of \(A_0=X^{2d}-t^{2b}-2\) is
unramified at \(t=0\). The geometric splitting field of \(C_0\) is
\(\mathbb C(t^{1/D})\), which, with every nontrivial subextension,
is totally ramified there. Thus the intersection is trivial, proving
(8).

The arithmetic upper bounds (7) and (9) follow from the root labels
and their shared roots of unity. For \(C_0\), choose a radical with
\(\beta^D=t^c\), forcing \(w=0\pmod h\). In both cases the upper
bound equals the geometric product order times the degree of the
visible cyclotomic field. This proves equality and excludes all
extra constants or further coupling.

## 5. Predecessor comparison

The Atlas's complete-period theorem already gives the Chebyshev block
at a root-of-unity base. Its incomplete-period note explicitly leaves
the joint action with the residual factor to a branch calculation.
At the nonzero base \(-1\), formula (2) lists every period and
residual. The private ramification points above prove the exact joint
group uniformly in every seed degree, rational shift and both powers;
the arithmetic multiplier and constants are also specified completely.
The classical recurrence and the single-block results retain their
prior attribution. The companion quadratic-seed proof gives the
original recurrence references and the complete single-block arguments.
