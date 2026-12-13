# Wall polynomials with every nonpositive shift and parameter covers

Related proof: [Exact preservation from branch intersections](parameter-branch-intersection.html).

Research proof, 13 December 2026. The Wall and Al-Salam--Carlitz
definitions are classical. The preceding Atlas theorem treated the
unshifted spectral power. Here the spectral shift ranges over the entire
nonpositive real half-line, and the parameter covers include arbitrarily
long compositions. All groups and constants are evaluated.

## 1. Complete theorem {#wall-nonpositive-shift-covers-theorem}

Fix \(Q>1\), and define the polynomial continuation
\[
 H_{n,Q}(Y,z)=\sum_{k=0}^n
 \frac{(Q^{-n};Q)_kQ^k}{(Q;Q)_k}
 Y^k(zQ^{k+1};Q)_{n-k}.
\]
Here \((u;Q)_k=\prod_{j=0}^{k-1}(1-uQ^j)\). This equals
\((zQ;Q)_n p_n(Y;z\mid Q)\), in the standard Wall normalization.
Its leading coefficient in \(Y\) is the nonzero constant
\((-1)^nQ^{-n(n-1)/2}\).

**Theorem.** Let \(n,d\ge1\), \(B\le0\) be real and
\(A\in\mathbb C^\times\). Let \(R(t)\in\mathbb R(t)\) be
nonconstant and have all its finite branch values in \(( -\infty,0]\).
Then
\[
 H_{n,Q}(A X^d+B,R(t))
\]
is irreducible over \(\mathbb C(t)\), with exact geometric group
\[
 \boxed{C_d^n\rtimes S_n=C_d\wr S_n.}
\]
For rational \(Q,A,B,R\), its arithmetic group is
\[
 \boxed{C_d^n\rtimes
  \bigl(S_n\times(\mathbb Z/d\mathbb Z)^\times\bigr),}
\]
acting on \((i,k)\) by
\((i,k)\mapsto(\sigma(i),uk+v_i)\), and its constant field is
exactly \(\mathbb Q(\zeta_d)\). Its geometric and arithmetic
orders are \(d^n n!\) and \(d^n n!\varphi(d)\).

The conclusion also holds for \(R(t)=D t^r\), for arbitrary
\(D\in\mathbb C^\times\) and \(r\ge1\); rational data give
the same arithmetic statement. Such a map has no finite branch value
other than zero, even if \(D\) is nonreal.

In particular every negative parameter tower from the preceding
branch-intersection note is included, with arbitrary length and
exponents. Degree zero is the unit polynomial and is not an
irreducibility case.

## 2. The symmetric spectral group

For \(1\le j\le n\), cancellation in the finite sum gives
\[
 H_{n,Q}(Y,Q^{-j})=c_{n,j}Y^j p_{n-j}(Y;Q^j\mid Q),
 \qquad c_{n,j}\ne0.
\]
The residual roots are simple and nonzero. Indeed the monic Wall
recurrence has diagonal and off-diagonal products
\[
 b_k(z)=Q^k\{1+z-zQ^k(1+Q)\},
\qquad
 e_k(z)=zQ^{2k-1}(1-Q^k)(1-zQ^k).
\tag{2.1}
\]
At \(z=Q^j\), all \(e_k(z)>0\), so its Jacobi matrix has simple
real spectrum. Its constant term is nonzero by the finite product.

The constant term
\(H_{n,Q}(0,z)=(zQ;Q)_n\) has a simple zero at each \(Q^{-j}\).
Hensel factorization isolates the \(j\)-root zero cluster, whose
Newton polygon is Eisenstein of slope \(1/j\). Local monodromy
therefore supplies a pure \(j\)-cycle. In particular the \(n\)-cycle
gives transitivity, the \((n-1)\)-cycle gives double transitivity,
and the transposition gives \(S_n\), for \(n\ge3\). The two smaller
degrees are immediate.

## 3. A dual recurrence proves all parameter zeros simple

Put \(q=Q^{-1}\in(0,1)\). The monic Al-Salam--Carlitz I
polynomials satisfy
\[
 U_0=1,\quad U_1=x-1-a,\qquad
 U_{n+1}=(x-(1+a)q^n)U_n
          +a q^{n-1}(1-q^n)U_{n-1}.
\tag{3.1}
\]
Define \(V_n(a)=(-1)^nq^{-n(n-1)/2}U_n(x;a;q)\), for fixed
real \(x\le0\). Then
\[
 V_0=1,\quad V_1=a+1-x,
\]
\[
 V_{n+1}=(a+1-xq^{-n})V_n+a(q^{-n}-1)V_{n-1}.
\tag{3.2}
\]
Each \(V_n\) is monic. Its zeros are all simple and negative,
and consecutive polynomials strictly interlace. Here is a direct
induction. The initial root is \(x-1<0\). At a negative root
\(r_i\) of \(V_n\), the second term in (3.2) has sign opposite
to \(V_{n-1}(r_i)\); the coefficient \(r_i(q^{-n}-1)\) is
strictly negative. Interlacing thus supplies one zero in each gap.
The monic leading term supplies a zero to the left of the smallest
root, while
\(V_{n+1}(0)=(1-xq^{-n})V_n(0)>0\)
supplies a zero between the largest root and zero. These \(n+1\)
distinct negative roots exhaust the degree.

For clarity, the all-degree finite-series transformation can be
proved without relying on bounded identity checks. Put
\(P_j(x)=\prod_{r=0}^{j-1}(x-aq^r)\). The recurrence (3.1) gives
\[
 U_n(x;a;q)=\sum_{j=0}^n(-1)^{n-j}
 q^{(n-j)(n-j-1)/2}{n\brack j}_q P_j(x).             \tag{3.3a}
\]
Indeed \(xP_j=P_{j+1}+aq^jP_j\). If \(c_{n,j}\) denotes
the displayed coefficient, then
\((q^j-q^n)c_{n,j}+q^{n-1}(1-q^n)c_{n-1,j}=0\),
while \(c_{n,j-1}-q^nc_{n,j}=c_{n+1,j}\) is precisely
\({n+1\brack j}_q={n\brack j-1}_q+q^j{n\brack j}_q\).
This verifies (3.1) coefficient by coefficient, including the
initial values. Inserting \(Q=q^{-1}\) into the definition of
\(H\), reversing its summation index and using
\[
 \frac{(q^n;q^{-1})_kq^{-k}}{(q^{-1};q^{-1})_k}
       =(-1)^kq^{k(k-1)/2}{n\brack k}_q
\]
gives exactly (3.3a). Consequently
\[
 \boxed{U_n(x;a;q)
    =x^n H_{n,q^{-1}}(x^{-1},q^n a/x).}
\tag{3.3}
\]
Although written with inverses,
it is a polynomial identity after cancellation. For \(B<0\),
put \(x=B^{-1}\), \(a=Q^n z/B\). It follows that
\[
 H_{n,Q}(B,z)=B^n U_n(B^{-1};Q^n z/B;Q^{-1}).
\tag{3.4}
\]
The preceding interlacing lemma shows that this polynomial in \(z\)
has \(n\) distinct positive roots. At \(B=0\) the same statement
is immediate from \((zQ;Q)_n\).

## 4. A private simple zero for every negative shift

For real \(z>Q^{-1}\), every \(e_k(z)>0\) in (2.1), so the
spectral roots are real and simple. In fact they are all negative.
For its monic polynomial of degree \(k\), the constant term is
\((-1)^kQ^{k(k-1)/2}(zQ;Q)_k>0\). Thus the leading principal
minors of minus the Jacobi matrix are positive; Sylvester's criterion
makes the original Jacobi matrix negative definite.

At \(z=Q^{-1}\), the spectrum consists of a simple zero and
\(n-1\) simple negative roots, by the collapse formula with \(j=1\)
and the preceding argument applied to the residual parameter \(Q\).
The largest root therefore tends to zero as \(z\downarrow Q^{-1}\).

The highest homogeneous part in \((Y,z)\) is
\[
 (-1)^nQ^{n(n+1)/2}z^n
 h_n\!\left(\frac{Y}{Q^n z};Q\right),
 \qquad h_n(u;Q)=\sum_{k=0}^n{n\brack k}_Q u^k.
\tag{4.1}
\]
This follows by collecting the top degree in each summand. The
Rogers--Szego recurrence
\[
 h_{n+1}=(1+u)h_n+u(Q^n-1)h_{n-1}
\]
has the same interlacing proof as (3.2), so all roots of \(h_n\)
are simple and negative. Hence every spectral root divided by \(z\)
tends to a strictly negative limit as \(z\to+\infty\). In
particular the largest root tends to minus infinity.

For any fixed \(B<0\), continuity of the largest eigenvalue gives
some \(z_0>Q^{-1}\) with \(H_{n,Q}(B,z_0)=0\). At that point
the spectral polynomial is separable, and (3.4) makes its parameter
zero simple. Thus exactly one spectral root \(y_i-B\) has
valuation one at a place over \(z_0\), and the others have valuation
zero. For \(B=0\), use \(z_0=Q^{-1}\), where the same assertions
follow directly from the collapse formula.

Conjugating this valuation by \(S_n\) supplies every singleton
valuation vector. Consequently a relation
\(\prod_i((y_i-B)/A)^{e_i}\in E^{\times d}\), in the spectral
splitting field, forces every \(e_i\equiv0\pmod d\).
Kummer theory gives the full kernel \(C_d^n\), and hence the full
geometric wreath group. Transitivity proves irreducibility.

## 5. The entire powered polynomial is unramified on the negative ray

For \(z<0\), (2.1) again gives \(e_k(z)>0\), so the roots are
real and simple. The leading principal minors of the Jacobi matrix
are now positive: they equal
\(Q^{k(k-1)/2}(zQ;Q)_k>0\).
Thus all spectral roots are strictly positive. At \(z=0\), the
identity
\[
 H_{n,Q}(Y,0)=(Q^{1-n}Y;Q)_n
\]
gives the distinct positive roots \(1,Q,\ldots,Q^{n-1}\).

For \(B\le0\), none of these roots equals \(B\). Therefore
\(H_{n,Q}(A X^d+B,z)\) has distinct nonzero roots at every
\(z\le0\), and its leading coefficient never vanishes.
Its entire splitting field is unramified there. The branch-intersection
lemma proves preservation under every \(R\) in the theorem.

## 6. Arithmetic group and sources

For rational data the group embeds in the displayed semilinear wreath
group, and the splitting field contains \(\zeta_d\), by ratios of
roots over any spectral root. Its full geometric order and those
visible constants attain that upper bound. This proves both the exact
arithmetic action and the constant field. The arithmetic-transfer lemma
preserves them after the allowed rational parameter covers.

Primary definitions and recurrence identities: R. Koekoek and
R. F. Swarttouw, *The Askey-scheme of hypergeometric orthogonal
polynomials and its q-analogue*, report 98-17 (1998), Sections 3.20
and 3.24, <https://tudelft.roelofkoekoek.nl/documents/as98.pdf>.
The finite-series identities and all recurrence normalizations are
checked in the accompanying exact diagnostic script. The infinite
interlacing, eigenvalue, valuation and branch arguments above establish
the quantified theorem independently of those bounded diagnostics.
