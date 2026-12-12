# The first three degrees of half-integral Laguerre and the quartic base check

## The low-degree algorithm {#laguerre-half-integral-boundaries-theorem}

Fix integers \(-18\le u\le45\), \(1\le n\le3\) and \(d\ge1\).
We give a finite group construction for \(L_n^{(u+1/2)}(X^d)\)
over \(\mathbb Q\), including the joint action in the reducible cubic
case. For the [general theorem](laguerre-half-integral-groups.html)
we also verify the original group at \(n=4\).

## 1. Normalization and exact original groups {#small-seeds}

Put
\[
 p_{n,u}(Y)=(-1)^n n!L_n^{(u+1/2)}(Y),\qquad
 P_{n,u}(Z)=2^np_{n,u}(Z/2).
\]
The latter is the monic integer polynomial
\[
 P_{n,u}(Z)=\sum_{j=0}^n(-1)^{n-j}{n\choose j}
       \left(\prod_{t=j+1}^n(2u+2t+1)\right)Z^j.             \tag{1}
\]
If its roots are \(z_i\), the radicands for the requested composition are
\(\alpha_i=z_i/2\). We always use these actual radicands. Replacing them by
\(z_i\) would in general change the arithmetic group of the power composition.
Their common splitting field is denoted by \(L\).

The original root actions and the orders of the roots of unity in \(L\) are
\[
\begin{array}{c|c|c|c}
 n&\text{shape}&G=\operatorname{Gal}(L/\mathbb Q)&|\mu(L)|\\\hline
1&\text{all}&1&2\\
2&\text{all}&C_2&2\\
3&u\ne10&S_3&2\\
3&u=10&C_2&2
\end{array}                                                \tag{2}
\]
All seed roots are distinct and nonzero. The only reducible seed is
\[
 P_{3,10}(Z)=(Z-15)(Z^2-66Z+1035),                          \tag{3}
\]
whose quadratic discriminant is \(216=36\cdot6\).

Direct computation from (1) gives
\[
\begin{aligned}
 \operatorname{disc}P_{2,u}&=8(2u+5),\\
 \operatorname{disc}P_{3,u}&=864(2u+5)(2u+7)^2,\\
 \operatorname{disc}P_{4,u}&=1769472(2u+5)(2u+7)^2(2u+9)^3.
\end{aligned}                                             \tag{4}
\]
Their respective square classes are
\(2(2u+5)\), \(6(2u+5)\), and \(3(2u+5)(2u+9)\).
The first two have odd \(2\)-adic valuation and hence are not squares. The last
is congruent to 3 modulo 4 and hence is not a square either.

The accompanying certificate file gives a prime of irreducible reduction for
all 63 nonexceptional cubics and all 64 quartics. For each quartic
\(Z^4+bZ^3+cZ^2+eZ+f\), it also gives a prime of irreducible reduction for
\[
 R(T)=T^3-cT^2+(be-4f)T+(4cf-b^2f-e^2).                    \tag{5}
\]
This is the cubic resolvent on the three pair partitions of four roots.
An irreducible quartic with irreducible resolvent has group \(A_4\) or
\(S_4\). The nonsquare discriminant forces \(S_4\). Thus (2), and the additional assertion that all 64 quartic seeds have group
\(S_4\), follow from exact certificates.

There are **191** irreducibility witnesses and the largest prime is **53**.
The independent standard-library program
`verify_laguerre_small_seed_certificates.py` reconstructs every polynomial
from (1), checks the resolvent formula, verifies every finite-field
irreducibility assertion by Frobenius powers and polynomial gcds, and checks
all 192 discriminant identities by exact Sylvester determinants. It also
verifies (3).

For the roots of unity in (2), an \(S_3\) or \(S_4\) splitting field has
only its discriminant quadratic field as a possible nontrivial abelian
subfield. A quadratic field contains additional roots of unity only if it
is \(\mathbb Q(i)\) or \(\mathbb Q(\sqrt{-3})\). The first two square
classes in (4) have odd 2-adic valuation and cannot be either of these.
The quartic class is positive except at \(u=-4,-3\), when it is \(-9\)
and the field is \(\mathbb Q(i)\). It is never the square class \(-3\).
The exceptional cubic's quadratic field is \(\mathbb Q(\sqrt6)\).
These facts establish every roots-of-unity entry. In the boundary \(n\le3\),
the roots of unity are always exactly \(\{1,-1\}\).

## 2. The complete group for every input power

Set \(E=L(\zeta_d)\), and put \(w=\gcd(d,2)\), so \(w=1\) or \(2\). The seed group in (2) has its displayed action on the \(n\) actual roots
\(\alpha_i\). At the exceptional cubic it fixes \(15/2\) and interchanges
the two quadratic roots.

The group \(\Gamma=\operatorname{Gal}(E/\mathbb Q)\) is explicit. For
\(G=S_3\), let \(D\) be the fundamental discriminant of the
corresponding square class in (4). If \(|D|\nmid d\), then
\(\Gamma=G\times(\mathbb Z/d)^\times\). If \(|D|\mid d\), impose exactly
\(\operatorname{sgn}(\sigma)=\chi_D(z)\). The same rule applies for the
quadratic seed fields, with their nontrivial involution as sign. For the
linear seed, \(\Gamma=(\mathbb Z/d)^\times\).

For each vector \(v\in\{0,\ldots,d-1\}^n\), set
\(A_v=\prod_i\alpha_i^{v_i}\). Determine whether it is a \(d\)-th power in
\(E\) in two steps.

1. Find \(b\in L\) with \(b^d=A_v^w\), using the finite procedure in
   Section 3. If none exists, reject the vector.
2. Put \(h=d/w\), and write \(A_v/b^h=\zeta_w^j\). Test whether
   \(b\zeta_d^j\) is a \(w\)-th power in \(E\). This is trivial for
   \(w=1\), and one square test for \(w=2\).

The [abelian-radical lemma](cubic-seed-radical-groups.html#abelian-radicals)
makes this necessary and sufficient. That proof applies to any finite abelian
extension \(E/L\), without an integrality hypothesis on \(A_v\).
Let \(R\) be the passing vectors and \(\Lambda\) their inverse image in
\(\mathbb Z^n\). Use the coherent relation construction of that chapter to
choose
\[
 \lambda:\Lambda\to E^*,\qquad
 \lambda(v)^d=A_v,\quad\lambda(de_i)=\alpha_i.
\]
For every \(\tau=(\sigma,z)\in\Gamma\) and every lattice basis vector
\(v\), compute
\[
 \zeta_d^{q_\tau(v)}=\tau(\lambda(v))/\lambda(P_\sigma v).
\]
The Galois group consists precisely of the permutations
\[
 \boxed{\begin{aligned}
 (i,j)&\longmapsto(\sigma(i),zj+t_i),\\
 (\sigma,z)&\in\Gamma,\\
 \sum_i v_i t_i&=q_\tau(v)\pmod d.
 \end{aligned}}                                            \tag{6}
\]
The last congruence is imposed for each lattice basis vector \(v\).
The order is \(|\Gamma|d^n/|R|\). For each orbit \(\mathcal O\) of (6),
take \(\prod_{\rho\in\mathcal O}(X-\rho)\) to obtain one monic
irreducible factor. Thus this also gives the exact group
of the product of the two exceptional cubic factors, including every possible
intersection between their splitting fields.

The proof of (6), including the extension class,
is the [coherent-relation argument](cubic-seed-radical-groups.html).
Here \(P_\sigma v\) has coordinate \(v_i\) at \(\sigma(i)\).
The value \(z\) in \(\tau\) denotes the cyclotomic multiplier,
independently of the fixed shape index. That argument has no restriction on the number of seed
roots. Here there are at most three of them and their seed group is already
fully known. The field \(E\) is constructed explicitly by adjoining seed
roots of degree at most three, followed by a quadratic discriminant root, to \(\mathbb Q(\zeta_d)\). No unspecified field intersection occurs.

## 3. A uniform bound for computing with rational denominators

This step is needed because the actual roots are \(z_i/2\).
Let \(B\) be any integer strictly larger than one and than the Cauchy root
bound for the monic integer polynomial \(P_{n,u}\). Then
\(|\sigma(\alpha_i)|<B\) in every embedding. A solution of
\(b^d=A_v^w\) satisfies
\[
 |\sigma(b)|<B^{nw}.
\]
Moreover
\[
 B_0=2^{nw}b
\]
is an algebraic integer. To prove this, let \(\nu\) be any normalized
finite valuation of \(L\). Since \(2\alpha_i\) is integral,
\(\nu(\alpha_i)\ge-\nu(2)\), so
\[
 d\nu(b)=w\sum_i v_i\nu(\alpha_i)
       \ge-w\sum_i v_i\nu(2)>-wn d\nu(2)
\]
when \(\nu(2)>0\), and \(\nu(b)\ge0\) otherwise. This proves integrality
of \(B_0\), and its conjugates satisfy
\[
 |\sigma(B_0)|<(2B)^{nw}\le(2B)^6.                       \tag{7}
\]
The field \(L\) has degree at most six. Enumerate every monic integer
polynomial of degree \(q\le6\) whose coefficient of degree \(q-j\) has
absolute value at most
\[
 {q\choose j}(2B)^{nwj}.
\]
Find its linear factors over \(L\). For every resulting root \(B_0\), test
\((B_0/2^{nw})^d=A_v^w\). This list is finite and contains every solution
by (7). Its degree and coefficient bounds are independent of \(d\).

Hence the small-degree boundary is completely determined using fixed-degree
number-field arithmetic and only quadratic tests over the cyclotomic
compositum. The potentially large input degree \(nd\) is never submitted
to an unspecified factorization or Galois-group procedure.

## 4. A closed formula at degree one and the exceptional cubic

At \(n=1\), put \(a=(2u+3)/2\), and let \(D_a\) be the fundamental
discriminant of \(\mathbb Q(\sqrt a)\). The 2-adic valuation of \(a\) is
\(-1\), so it is not a proper power in \(\mathbb Q\). The group of
\(X^d-a\) is
\[
 \{(t,v):t\in\mathbb Z/d,\ v\in(\mathbb Z/d)^\times\},
\]
acting by \(j\mapsto vj+t\), except that when \(2\mid d\) and
\(|D_a|\mid d\) one imposes
\[
 (-1)^t=\chi_{D_a}(v).
\]
Its order is \(d\varphi(d)\), or half this in the stated exceptional case.
Indeed the abelian-radical lemma and \(v_2(a)=-1\) show that the only
possible nonzero relation modulo \(d\) is \(d/2\). It occurs precisely when
\(\sqrt a\in\mathbb Q(\zeta_d)\). This proves the formula for every shape
and input power, including negative \(a\).

At \((u,n)=(10,3)\), the original normalization gives
\[
 L_3^{(21/2)}(X^d)
 =-\frac1{48}(2X^d-15)(4X^{2d}-132X^d+1035).
\]
Both factors remain irreducible for every \(d\). The first radicand has
valuation \(-1\) at 2, and the quadratic root has norm \(1035/4\), with
valuation one at 5. Taking norms in a root extension forces its degree to
be the full input exponent. Formula (6) determines the exact joint group
of these two irreducible factors.

The [original factorization](half-integral-laguerre-powers.html#half-integral-laguerre-powers-theorem)
and [certificate guide](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_classifications)
give the remaining references and replay procedure. The low-degree
witnesses are in `laguerre_small_seed_certificates.json`.
