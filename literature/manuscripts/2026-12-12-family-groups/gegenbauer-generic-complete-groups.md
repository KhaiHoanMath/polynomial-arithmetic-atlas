# Generic Gegenbauer polynomials: exact groups for every input power

<span id="gegenbauer-generic-complete-groups-theorem"></span>

## The whole-family theorem

Let \(k\) be any field of characteristic zero, let \(\lambda\) be transcendental over \(k\), and let \(n\ge2\), \(d\ge1\). Put

\[
m=\lfloor n/2\rfloor,\qquad \varepsilon=n\bmod2,\qquad r=2d,
\]

and remove the forced central factor:

\[
\mathcal G_{n,d}(X,\lambda)
=\frac{C_n^{(\lambda)}(X^d)}{X^{d\varepsilon}}.
\tag{1}
\]

The exact geometric Galois group is

\[
\boxed{\operatorname{Gal}(\mathcal G_{n,d}/\overline{k}(\lambda))
=C_{2d}\wr S_m=(C_{2d})^m\rtimes S_m.}
\tag{2}
\]

Write \(\Gamma_r(k)=\operatorname{Gal}(k(\zeta_r)/k)\), viewed as a subgroup of \((\mathbb Z/r\mathbb Z)^\times\). The exact arithmetic group is

\[
\boxed{\operatorname{Gal}(\mathcal G_{n,d}/k(\lambda))
=(C_r)^m\rtimes\bigl(S_m\times\Gamma_r(k)\bigr).}
\tag{3}
\]

Here \(S_m\) permutes the cyclic coordinates, and a cyclotomic automorphism acts by simultaneous multiplication on them. The constant field of the splitting extension is exactly \(k(\zeta_r)\). In particular, for \(k=\mathbb Q\), the cyclotomic factor is all of \((\mathbb Z/r\mathbb Z)^\times\); for algebraically closed \(k\), it is trivial. Every polynomial (1) is irreducible over \(k(\lambda)\).

The residual has degree \(2dm\). The parameter \(\lambda\) remains indeterminate. At \(n=0\) the polynomial is \(1\); at \(n=1\), \(C_1^{(\lambda)}(X^d)=2\lambda X^d\). In these two cases the residual is a unit and the splitting group is trivial. For every odd \(n\ge3\), the complete factorization is the forced factor \(X^d\), of multiplicity \(d\) at zero, times the irreducible residual (1).

## 1. Coefficients and simple residual roots

The classical finite expansion is

\[
C_n^{(\lambda)}(X)
=\sum_{j=0}^{m}
\frac{(-1)^j2^{n-2j}(\lambda)_{n-j}}
{j!(n-2j)!}\,X^{n-2j}.
\tag{4}
\]

Define \(F_n(Z,\lambda)\in\mathbb Q[Z,\lambda]\) by

\[
C_n^{(\lambda)}(X)=X^\varepsilon F_n(X^2,\lambda).
\tag{5}
\]

Its degree in \(Z\) is \(m\), with leading coefficient \(2^n(\lambda)_n/n!\). Its constant coefficient is

\[
F_n(0,\lambda)
=\frac{(-1)^m2^\varepsilon(\lambda)_{m+\varepsilon}}
{m!\,\varepsilon!}.
\tag{6}
\]

Two elementary identities will locate every possible repeated root of the special fibers:

\[
C_n^{(\lambda)}(1)=\frac{(2\lambda)_n}{n!},
\qquad C_n^{(\lambda)}(-1)=(-1)^n C_n^{(\lambda)}(1),
\tag{7}
\]

\[
(1-X^2)y''-(2\lambda+1)Xy'+n(n+2\lambda)y=0,
\qquad y=C_n^{(\lambda)}(X).
\tag{8}
\]

For clarity, these remain polynomial identities even at negative integral \(\lambda\). Formula (7) follows by setting \(X=1\) in the generating identity

\[
\sum_{n\ge0}C_n^{(\lambda)}(X)t^n
=(1-2Xt+t^2)^{-\lambda}.
\]

Formula (8) follows by substitution of (4) and comparison of consecutive coefficients. Thus no singular hypergeometric normalization is involved.

Fix an integer \(h\) with \(1\le h\le m\), and put

\[
s=n-h,\qquad \lambda_0=-s.
\tag{9}
\]

The coefficient in (4) vanishes at \(\lambda=-s\) precisely when \(j<h\), and its zero is simple. All coefficients with \(j\ge h\) are nonzero there. Consequently

\[
\deg_Z F_n(Z,-s)=m-h.
\tag{10}
\]

Moreover \(s\ge m+\varepsilon\). Equation (6) therefore gives \(F_n(0,-s)\ne0\), and \(2s\ge n\) gives \((-2s)_n\ne0\). By (7), the corresponding polynomial \(C_n^{(-s)}(X)\) is nonzero at both endpoints \(X=\pm1\).

Every other nonzero root is simple. Indeed, if a root \(a\ne\pm1\) of a nonzero polynomial solution of (8) had multiplicity \(e\ge2\), the term \((1-X^2)y''\) would have order exactly \(e-2\) at \(a\), while the other terms have orders at least \(e-1\). Cancellation is impossible in characteristic zero. For odd \(n\), the forced root at zero is simple because the coefficient in (6) is nonzero. It follows that all \(m-h\) roots of \(F_n(Z,-s)\) are distinct and nonzero. This statement includes the degree-zero case.

## 2. Every cycle length from one sequence of fibers

Work over an algebraically closed field \(k\) of characteristic zero. At the parameter value (9), set \(t=\lambda+s\). Consider the reciprocal polynomial

\[
R(W,t)=W^mF_n(W^{-1},-s+t).
\tag{11}
\]

Its reduction modulo \(t\) has a root of multiplicity exactly \(h\) at \(W=0\), while all its other roots are distinct and nonzero. The constant coefficient of \(R\) has valuation exactly one, its coefficients of \(W^j\), \(0\le j<h\), have valuation exactly one, and its \(W^h\)-coefficient is a unit. The Newton polygon for the roots tending to zero therefore has the single segment

\[
(0,1)\longrightarrow(h,0).
\tag{12}
\]

The corresponding degree-\(h\) local factor is Eisenstein. More explicitly, substitute \(t=u^h\) and \(W=uV\). After division by \(u^h\), its initial equation is \(aV^h+b=0\), with \(a,b\ne0\). Its roots are distinct, so Hensel lifting gives all \(h\) branches over \(k((u))\). The automorphism \(u\mapsto\zeta_hu\) permutes them cyclically. Every other root is already a power series in \(t\), by the simple-root conclusion in Section 1. Thus the generic Galois group of \(F_n\) contains an \(h\)-cycle fixing all other roots.

This works for each \(1\le h\le m\). If \(m=1\), the folded group is trivial. If \(m=2\), the cycle at \(h=2\) proves that the group is \(S_2\). If \(m\ge3\), the \(m\)-cycle makes the group transitive, and the \((m-1)\)-cycle makes a point stabilizer transitive on the other points. The group is therefore doubly transitive. It also contains a transposition, from \(h=2\). Conjugating that transposition under double transitivity gives every transposition. Hence

\[
\boxed{\operatorname{Gal}(F_n/\overline{k}(\lambda))=S_m.}
\tag{13}
\]

The same conclusion holds over \(k(\lambda)\): its arithmetic group is a subgroup of \(S_m\) containing the geometric \(S_m\). The folded splitting field is consequently regular over \(k\).

## 3. A single simple pole gives the entire cyclic kernel

Use the fiber \(h=1\), that is \(\lambda=1-n\). Section 2 shows that its folded splitting field is unramified. In the local field at a place above this fiber, one folded root \(\alpha_1\) has a simple pole, and every other folded root is a unit:

\[
v(\alpha_1)=-1,\qquad v(\alpha_i)=0\quad(2\le i\le m).
\tag{14}
\]

Now (1) is exactly \(F_n(X^r,\lambda)\), where \(r=2d\). Over algebraically closed constants, the \(r\)-th roots of every unit \(\alpha_i\), \(i>1\), lift within the local field. The reciprocal of \(\alpha_1\) is a uniformizer times a unit, so adjoining an \(r\)-th root of \(\alpha_1\) gives a cyclic totally ramified extension of degree \(r\). Its inertia acts as one full cyclic rotation on the first root block and fixes every other block.

The global group is contained in \(C_r\wr S_m\) and maps onto \(S_m\), by (13). Conjugating this coordinate rotation by lifts of the symmetric group yields every coordinate rotation. Its kernel is therefore all of \(C_r^m\), proving (2). The local argument is valid for composite \(r\) as well as prime \(r\).

## 4. Arithmetic group and exact constants

Let \(L\) be the splitting field of \(F_n\) over \(k(\lambda)\), and set \(K=k(\zeta_r)\). Section 2 gives \([L:k(\lambda)]=m!\) and regularity over \(k\), whence

\[
[LK:k(\lambda)]=m![K:k].
\tag{15}
\]

Let \(E\) be the splitting field of \(F_n(X^r,\lambda)\). It contains \(K\), since the ratios of roots within any nonzero block include a primitive \(r\)-th root of unity. Writing \(\beta_i^r=\alpha_i\), it satisfies

\[
E=LK(\beta_1,\ldots,\beta_m),\qquad [E:LK]\le r^m.
\]

The geometric degree in (2) forces equality: after extending the constants to \(\overline{k}\), the extension above the folded splitting field already has degree \(r^m\). Hence

\[
[E:k(\lambda)]=r^m m![K:k].
\tag{16}
\]

Every automorphism of \(E\) acts in the form

\[
\zeta_r\mapsto\zeta_r^a,\qquad
\beta_i\mapsto\zeta_r^{c_i}\beta_{\sigma(i)},
\]

where \(a\in\Gamma_r(k)\), \(c_i\in\mathbb Z/r\mathbb Z\), and \(\sigma\in S_m\). This embeds the group into the group displayed in (3), whose order is precisely (16). Equality proves (3). The arithmetic-to-geometric degree ratio is \([K:k]\), and \(K\subset E\), so the constant field is exactly \(K\).

Finally, \(C_r\wr S_m\) is transitive on its \(rm\) roots. Thus (1) is irreducible over every characteristic-zero constant field \(k\), as asserted. At \(n=0,1\), the residual is a unit and is intentionally excluded.

## Sources

- NIST DLMF §18.5, equation 18.5.10, for the Gegenbauer expansion: <https://dlmf.nist.gov/18.5.E10>.
- NIST DLMF §18.8 for its differential equation: <https://dlmf.nist.gov/18.8>.
- NIST DLMF §18.12, equation 18.12.4, for its generating function: <https://dlmf.nist.gov/18.12.E4>.

All local cycles, the entire radical kernel, and the arithmetic constants are proved above for every index. Finite identity checks are supplementary diagnostics.
