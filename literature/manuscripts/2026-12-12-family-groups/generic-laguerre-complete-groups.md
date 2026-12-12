# Generic generalized Laguerre polynomials: exact groups for every input power

<span id="generic-laguerre-complete-groups-theorem"></span>

## Complete statement

Let \(k\) be any field of characteristic zero, let \(\alpha\) be transcendental over \(k\), and let \(n,d\ge1\). Then

\[
\boxed{\operatorname{Gal}(L_n^{(\alpha)}(X^d)/\overline{k}(\alpha))
=C_d\wr S_n=C_d^n\rtimes S_n.}
\tag{1}
\]

Let \(\Gamma_d(k)=\operatorname{Gal}(k(\zeta_d)/k)\), viewed in \((\mathbb Z/d\mathbb Z)^\times\). The exact arithmetic group is

\[
\boxed{\operatorname{Gal}(L_n^{(\alpha)}(X^d)/k(\alpha))
=C_d^n\rtimes\bigl(S_n\times\Gamma_d(k)\bigr).}
\tag{2}
\]

The symmetric group permutes the cyclic coordinates, and the cyclotomic subgroup multiplies all cyclic coordinates by the same unit. The exact constant field of the splitting extension is \(k(\zeta_d)\). In particular the polynomial is irreducible of degree \(nd\) over every \(k(\alpha)\). The conventions \(C_1=1\), \(\zeta_1=1\), and \(S_1=1\) include all boundary cases.

The shape parameter remains indeterminate throughout. The case \(n=0\) is the unit polynomial \(1\), with trivial splitting group.

## 1. Every supported cycle occurs

The polynomial coefficient formula is

\[
L_n^{(\alpha)}(Z)
=\sum_{j=0}^n
\frac{(-1)^j(\alpha+j+1)_{n-j}}
{j!(n-j)!}\,Z^j.
\tag{3}
\]

The leading coefficient \((-1)^n/n!\) is constant. For any integer \(1\le h\le n\), specialize \(\alpha=-h\). Every coefficient with \(j<h\) then has a simple parameter zero, while every coefficient with \(j\ge h\) is nonzero. In particular the constant coefficient

\[
L_n^{(\alpha)}(0)=\frac{(\alpha+1)_n}{n!}
\tag{4}
\]

has a simple zero. Direct comparison in (3) gives

\[
L_n^{(-h)}(Z)
=(-Z)^h\frac{(n-h)!}{n!}\,L_{n-h}^{(h)}(Z).
\tag{5}
\]

Thus zero has multiplicity exactly \(h\).

All other roots of this fiber are distinct. Indeed the coefficient formula satisfies the differential equation

\[
Zy''+(\alpha+1-Z)y'+ny=0,
\qquad y=L_n^{(\alpha)}(Z).
\tag{6}
\]

If a nonzero root \(z_0\) of this nonzero polynomial had multiplicity \(e\ge2\), then \(Zy''\) would have order exactly \(e-2\) at \(z_0\), while the other two terms have orders at least \(e-1\). This is impossible in characteristic zero. The coefficient at \(Z^h\) in (3) is \((-1)^h/h!\), so the remaining \(n-h\) roots are also nonzero.

Now work over algebraically closed constants and set \(t=\alpha+h\). Hensel factorization separates the cluster of \(h\) roots at zero from the other simple roots. Its monic degree-\(h\) factor reduces to \(Z^h\); its constant coefficient has valuation exactly one by (4), and all other nonleading coefficients are divisible by \(t\). It is Eisenstein, with Newton segment

\[
(0,1)\longrightarrow(h,0).
\tag{7}
\]

To identify its permutation rather than only its ramification index, put \(t=u^h\) and \(Z=uV\). After division by \(u^h\), the initial equation is \(V^h+c=0\), \(c\ne0\). Its distinct roots Hensel-lift over \(\overline{k}((u))\), and \(u\mapsto\zeta_hu\) permutes them cyclically. Every root outside the cluster lies in \(\overline{k}[[t]]\) and is fixed. Thus the generic group contains an \(h\)-cycle supported on precisely this cluster.

We have proved this for every \(1\le h\le n\). For \(n=1\), the base group is trivial; for \(n=2\), the two-cycle gives \(S_2\). For \(n\ge3\), an \(n\)-cycle makes the group transitive, an \((n-1)\)-cycle makes a point stabilizer transitive on the remaining points, and a two-cycle supplies a transposition. The group is therefore doubly transitive and contains every transposition by conjugation. Consequently

\[
\operatorname{Gal}(L_n^{(\alpha)}/\overline{k}(\alpha))=S_n.
\tag{8}
\]

The arithmetic group lies in \(S_n\) and contains this geometric group, so it is also \(S_n\). In particular the base splitting field is regular over \(k\).

## 2. One simple zero supplies all cyclic coordinates

Take the special fiber \(\alpha=-1\), corresponding to \(h=1\). All \(n\) roots are simple there, exactly one is zero, and the constant coefficient has a simple parameter zero. The base splitting field is unramified. At any place above this fiber, label its roots \(\rho_1,\ldots,\rho_n\) so that

\[
v(\rho_1)=1,\qquad v(\rho_i)=0\quad(i>1).
\tag{9}
\]

Over algebraically closed constants, every \(d\)-th root of a unit \(\rho_i\), \(i>1\), is already in the local field by Hensel lifting. Adjoining a \(d\)-th root of \(\rho_1\) gives a cyclic totally ramified extension of degree \(d\). Its inertia rotates exactly one of the \(n\) blocks of \(d\) roots and fixes every other block.

The group of \(L_n^{(\alpha)}(X^d)\) lies in \(C_d\wr S_n\) and maps onto \(S_n\), by (8). Conjugating this single full coordinate rotation by lifts of \(S_n\) yields every coordinate rotation, so the kernel is \(C_d^n\). This proves (1) for every \(d\), including composite values and \(d=1\).

## 3. Arithmetic constants and exact arithmetic action

Let \(L\) be the base splitting field over \(k(\alpha)\), put \(K=k(\zeta_d)\), and let \(E\) be the splitting field of the composed polynomial. Regularity gives

\[
[LK:k(\alpha)]=n![K:k].
\tag{10}
\]

The field \(E\) contains \(K\), since ratios of roots in any nonzero block supply all \(d\)-th roots of unity. If \(\beta_i^d=\rho_i\), then

\[
E=LK(\beta_1,\ldots,\beta_n),\qquad [E:LK]\le d^n.
\]

After extending the constants to \(\overline{k}\), the degree of this radical extension is already \(d^n\) by (1). Therefore equality holds, and

\[
[E:k(\alpha)]=d^n n![K:k].
\tag{11}
\]

Every automorphism acts as

\[
\zeta_d\mapsto\zeta_d^u,\qquad
\beta_i\mapsto\zeta_d^{c_i}\beta_{\sigma(i)},
\]

with \(u\in\Gamma_d(k)\), \(c_i\in\mathbb Z/d\mathbb Z\), and \(\sigma\in S_n\). This embeds the group into the group in (2), whose order is exactly (11). Equality proves (2). Comparing the arithmetic and geometric degrees shows that the entire constant field is exactly \(K\).

The geometric wreath product is transitive on all \(nd\) roots, proving irreducibility. For \(n=1\), this reduces to the familiar binomial \(X^d-(\alpha+1)\), so the linear boundary is also explicit.

## Sources

- NIST DLMF §18.5, equation 18.5.12, for the Laguerre coefficient formula: <https://dlmf.nist.gov/18.5.E12>.
- NIST DLMF §18.8, Table 18.8.1, for the differential equation: <https://dlmf.nist.gov/18.8>.

The full group theorem is proved above from these coefficient and differential identities. Its proof does not require a finite computation.
