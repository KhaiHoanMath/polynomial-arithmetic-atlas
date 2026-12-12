# Charlier polynomials: complete native-coordinate power groups

<span id="charlier-native-power-groups-theorem"></span>

## Scope

The theorem concerns \(\mathcal C_n(X^a;Z^b)\), for all positive
integers \(n,a,b\). Arbitrary affine shifts have a separate scope;
their Galois groups are not determined by this theorem.

Put
\[
\mathcal C_n(Y;A)=\sum_{k=0}^n\binom nk(-A)^{n-k}Y^{\underline k}.
\]
The polynomial variable is \(X\), and \(Z\) is transcendental.

## 1. The theorem in degrees at least three

For \(g\mid a\), define
\[
V(a,g,n)=\{u\in(\mathbb Z/a\mathbb Z)^n:
u_1+\cdots+u_n\equiv0\pmod g\}.
\]
This includes \(a=1\) and \(g=1\).

**Theorem.** For \(n\ge3\), set \(g=\gcd(a,bn)\). Then
\[
\boxed{G^{\rm geom}=V(a,g,n)\rtimes S_n,\qquad
G^{\rm arith}=V(a,g,n)\rtimes
\bigl(S_n\times(\mathbb Z/a\mathbb Z)^\times\bigr).}
\tag{1.1}
\]
The fields are respectively \(\mathbb C(Z)\) and \(\mathbb Q(Z)\).
This geometric group is the complex reflection group \(G(a,g,n)\).
The constant field is exactly \(\mathbb Q(\zeta_a)\). The orders
are \(a^n n!/g\) and \(a^n n!\varphi(a)/g\).

Label the roots by \((i,j)\), \(1\le i\le n\),
\(j\in\mathbb Z/a\mathbb Z\). All arithmetic permutations are
\[
(i,j)\longmapsto(\sigma(i),hj+u_i),
\qquad \sigma\in S_n,\quad u\in V(a,g,n),\quad
h\in(\mathbb Z/a\mathbb Z)^\times.
\tag{1.2}
\]
Geometrically \(h=1\). The unit group scales the rotation coordinates.
The action is transitive, so every such polynomial is irreducible.

## 2. Complete lower-degree boundaries

For \(n=2\), put \(c=\gcd(a,2)\), \(e=a/c\), and \(g_0=\gcd(e,b)\).
The geometric group of the whole polynomial is abstractly
\[
\boxed{V(e,g_0,2)\rtimes S_2,}
\tag{2.1}
\]
of order \(2e^2/g_0\). For odd \(a\), it has its natural transitive
action on \(2a\) roots. Its arithmetic group is (1.1) with \(n=2\)
and \(g=\gcd(a,b)\).

If \(a=2e\), the complete factorization is
\[
\mathcal C_2(X^{2e};Z^b)
=(X^{2e}-X^e-Z^b)(X^{2e}+X^e-Z^b).
\tag{2.2}
\]
Each factor is irreducible of degree \(2e\). Here is the exact joint
arithmetic action, including the intersection of their splitting
fields. Label roots by \((i,j)\), \(i\in\{1,2\}\),
\(j\in\mathbb Z/(2e)\mathbb Z\). Choose \(u_1,u_2\pmod e\) with
\(u_1+u_2\equiv0\pmod{g_0}\), and \(h\in U_{2e}\).
The permutations with trivial base action are
\[
(i,j)\longmapsto(i,hj+2u_i).
\]
Those with nontrivial base action are
\[
(1,j)\longmapsto(2,hj+2u_1+1),\qquad
(2,j)\longmapsto(1,hj+2u_2-1).
\tag{2.3}
\]
Every displayed permutation occurs. Geometrically \(h=1\).
The two orbits are distinguished by the parity of \(j+i-1\).
The arithmetic constant field is \(\mathbb Q(\zeta_a)\), and the
arithmetic order is \(2e^2\varphi(a)/g_0\).

For \(n=1\), put \(g_1=\gcd(a,b)\), \(e_1=a/g_1\). The polynomial
is \(X^a-Z^b\). Its geometric group is \(C_{e_1}\), and its \(g_1\)
irreducible factors are
\[
X^{e_1}-\eta Z^{b/g_1},\qquad \eta^{g_1}=1.
\]
Its arithmetic constants are \(\mathbb Q(\zeta_a)\); the arithmetic
group has order \(e_1\varphi(a)\), and on all \(a\) root labels it is
\[
j\longmapsto hj+g_1v\pmod a,\qquad h\in U_a,\quad v\pmod{e_1}.
\]
Its rational factorization is
\(\prod_{d\mid g_1}\Phi_d(X^{e_1},Z^{b/g_1})\), with homogeneous
cyclotomic factors. Each is irreducible.

## 3. Baseline and rational split fiber

We first reproduce the complete Charlier baseline, using the signed
Hermite theorem proved in the [signed Hermite proof](hermite.html):
\[
\operatorname{Gal}(\mathcal C_n(Y;A)/\mathbb Q(A))
=\operatorname{Gal}(\mathcal C_n(Y;A)/\mathbb C(A))=S_n.
\tag{3.1}
\]
As a polynomial in \(A\), \((-1)^n\mathcal C_n(Y;A)\) is monic
and Eisenstein at the prime \(Y\) in \(\mathbb Q[Y]\). Every
nonleading coefficient is divisible by \(Y\), and the constant
coefficient \(Y^{\underline n}\) has a simple zero there. Gauss's
lemma, in both variable orders, gives irreducibility over
\(\mathbb Q(A)\), hence transitivity of the arithmetic group.

The defining finite sum gives the recurrence
\[
\mathcal C_{j+1}=(Y-A-j)\mathcal C_j-jA\mathcal C_{j-1}.
\]
Under
\[
D_j(Z,t)=t^j\mathcal C_j(2/t^2+Z/t;2/t^2),
\]
it becomes
\[
D_{j+1}=(Z-jt)D_j-2jD_{j-1}.
\]
At \(t=0\), the limit is \(H_j(Z/2)\). It is separable, so
the full signed Hermite group \(C_2^m\rtimes S_m\) embeds in
the arithmetic Charlier group; in odd degree it fixes the one
additional root. This is a degree-preserving separable
specialization after a rational parameter change. Making that
base extension can only decrease the generic group.

For odd \(n\ge3\), the stabilizer of that additional root contains
a group transitive on all the other roots. Combined with
transitivity, this makes the entire group doubly transitive.
It contains a transposition, namely an individual Hermite-pair
flip, and hence equals \(S_n\). One elementary justification of
the last step is that the graph of all conjugates of a
transposition has components forming blocks; primitivity makes
this graph connected, and its edge transpositions generate \(S_n\).

For even \(n=2m\ge4\), any nontrivial block system must be precisely
the partition into Hermite pairs. Indeed, if the two entries
exchanged by an individual pair flip belonged to different blocks
of size greater than one, the flip would move one entry of a block
while fixing another, contradicting the block property. Every block
is therefore a union of Hermite pairs. The full \(S_m\) action on
those pairs allows only singleton-pair blocks or the whole set.

Suppose this pair partition were preserved by the whole group.
At infinity, with \(A=2/t^2\), Hensel expansions give
\[
\alpha=A+h/t+O(1),
\]
where \(h\) runs over the Hermite roots and paired roots have
opposite \(h\). Thus for any paired roots \(\alpha,\alpha^*\),
the element \(z=\alpha+\alpha^*-2A\), and all its group conjugates,
are bounded at infinity. These elements are integral over
\(\mathbb Q[A]\). The coefficients of their minimal polynomial
therefore lie in \(\mathbb Q[A]\) and are bounded at infinity,
so belong to \(\mathbb Q\).

Now
\[
\mathcal C_n(Y;0)=Y(Y-1)\cdots(Y-n+1)
\tag{3.2}
\]
is a simple rational split fiber. Its Hensel expansions embed the
splitting field in \(\mathbb Q((A))\), whose algebraic constants
are just \(\mathbb Q\). Consequently the bounded pair sum \(z\)
is rational, and transitivity forces the same value for every
pair. The total root sum gives \(z=n-1\).

All roots would therefore occur in opposite pairs about
\(A+(n-1)/2\), forcing their third centered power sum to vanish.
But the characteristic tridiagonal matrix has diagonal \(A+j\),
\(0\le j<n\), and adjacent off-diagonal products \(jA\),
\(1\le j<n\). Its centered cubic trace is
\[
3A\sum_{j=1}^{n-1}j(2j-n)
=\frac12A n(n-1)(n-2)\ne0.
\]
This contradiction proves primitivity, and the transposition
already present gives \(S_n\).

For \(n=2\), the discriminant \(4A+1\) gives \(S_2\) directly;
\(n=1\) is immediate. Finally, the rational split fiber above
shows that the base splitting field has constant field exactly
\(\mathbb Q\). Its geometric group therefore equals its
arithmetic group, proving (3.1). Let \(E_{\mathbb Q}\) denote
that splitting field and put \(E=\mathbb C E_{\mathbb Q}\).

The same fiber proves that replacing \(A\) by \(Z^b\) preserves the
baseline group \(S_n\): the intersection with the cyclic cover
\(\mathbb C(Z)/\mathbb C(A)\) is trivial, because every nontrivial
subcover is ramified at zero and \(E\) is split there. The rational
split fiber gives regularity after the substitution too.

For the roots \(Y_1,\ldots,Y_n\), the exact product is
\[
Y_1\cdots Y_n=A^n.
\tag{3.3}
\]

## 4. Constant descent excludes every root-ratio power

**Lemma.** If \(n\ge3\), \(i\ne j\), and \(p\) is any prime, then
\[
Y_i/Y_j\notin E^{\times p}.
\tag{4.1}
\]

Suppose otherwise and choose \(s^p=Y_i/Y_j\) in \(E\). Since
\(E_{\mathbb Q}\) is regular over \(\mathbb Q\), the algebraic
closure of \(E_{\mathbb Q}\) inside \(\mathbb C E_{\mathbb Q}\) is
\(\overline{\mathbb Q}E_{\mathbb Q}\), and every finite subextension
of the latter constant extension is induced by a number field.
Consequently
\[
E_{\mathbb Q}(s)=E_{\mathbb Q}K
\]
for a number field \(K\). We may choose \(s\) so that
\([K:\mathbb Q]\) is either \(1\) or \(p\): for a prime exponent,
\(X^p-r\) is irreducible in characteristic zero unless \(r\) is
already a \(p\)-th power; in the latter case choose a root in
\(E_{\mathbb Q}\).

Every \(\sigma\in S_n\) extends to \(E_{\mathbb Q}K\) by fixing
\(K\), since regularity gives linear disjointness. Thus this field
contains a \(p\)-th root of every ratio \(Y_r/Y_t\), by
two-transitivity of \(S_n\).

At \(A=0\), simple-root lifting embeds
\(E_{\mathbb Q}K\) in \(K((A))\). Whenever the numerator and
denominator roots have nonzero residues, these radicals are units
and their residues are \(p\)-th roots of the corresponding rational
ratios.

For \(n\ge4\), the nonzero residues include \(1,2,3\). Hence \(K\)
contains a \(p\)-th root of both \(2\) and \(3\), impossible in degree
at most \(p\). For odd \(p\), a root of \(X^p-2\) generates a
degree-\(p\) field ramified at \(2\), while a root of \(X^p-3\)
generates a degree-\(p\) field unramified at \(2\), since the
polynomial discriminant is \(\pm p^p3^{p-1}\). The fields cannot
coincide. For \(p=2\), the distinct fields
\(\mathbb Q(\sqrt2)\) and \(\mathbb Q(\sqrt3)\) give the contradiction.

For \(n=3\), also use infinity. Put \(A=2/t^2\). The recurrence
gives the limiting polynomial \(H_3(Z/2)=Z^3-6Z\), hence
\[
E_{\mathbb Q}\hookrightarrow\mathbb Q(\sqrt6)((t)),\qquad
Y_i=2/t^2+h_i/t+O(1),\quad h_i\in\{0,\sqrt6,-\sqrt6\}.
\]
Every ratio has leading term \(1\); its unique formal \(p\)-th root
with leading term \(1\) belongs to the same Laurent field by the
formal binomial expansion. Choose that root \(s\). This preserves
the degree-one-or-\(p\) conclusion: if a root already belongs to
\(E_{\mathbb Q}\), its leading coefficient is a \(p\)-th root of
unity in the real field \(\mathbb Q(\sqrt6)\), hence is \(1\) for
odd \(p\), or is \(\pm1\) for \(p=2\). A rational sign adjustment
then gives precisely the chosen formal root. Its constant
field \(K\) lies in \(\mathbb Q(\sqrt6)\). For odd \(p\), this forces
\(K=\mathbb Q\). For \(p=2\), neither \(\mathbb Q\) nor
\(\mathbb Q(\sqrt6)\) contains \(\sqrt2\). Specialization at the
split fiber with residues \(1,2\) contradicts both possibilities.
This proves (4.1).

The proof does not invoke an abelian-radical lemma after adjoining
roots of unity. It uses a constant extension of degree at most \(p\)
over the original rational splitting field, with its actual residue
fields and, in degree three, its actual Laurent coefficient field.

## 5. The full joint Kummer relation lattice

The \(n\) elements \(Y_1,\ldots,Y_{n-1},A\) are jointly independent
modulo every prime in \(E^\times\). Indeed, in a proposed relation
\[
Y_1^{e_1}\cdots Y_{n-1}^{e_{n-1}}A^f\in E^{\times p},
\]
conjugate by the transposition exchanging \(Y_i\) and the omitted
root \(Y_n\), and divide. The result is
\((Y_i/Y_n)^{e_i}\in E^{\times p}\), so (4.1) forces \(p\mid e_i\).
After all these exponents are removed, the split place at \(A=0\),
with \(v(A)=1\), forces \(p\mid f\).

Over algebraically closed constants, independence modulo every prime
implies independence at every integer exponent, by stripping powers
and absorbing the resulting roots of unity. Thus (3.3) generates
the entire joint relation lattice among \(Y_1,\ldots,Y_n,A\).

We need a base-change lemma also when a prime divides the parameter
power. Suppose \(x_1,\ldots,x_r,t\) are jointly independent modulo
every prime over a field \(F\) containing all roots of unity, and
\(z^b=t\). Then \(x_1,\ldots,x_r,z\) remain jointly independent in
\(F(z)\). For a proposed relation
\(\prod x_i^{e_i}z^f=\beta^p\), a generator
\(\sigma(z)=\zeta_b z\) satisfies
\((\sigma\beta/\beta)^p=\zeta_b^f\). The quotient is a constant
root of unity, so \(\beta\) is an eigenvector and has the form
\(c z^j\), \(c\in F\). Then
\[
\prod x_i^{e_i}=c^p z^{pj-f}.
\]
The left side lies in \(F\), so \(pj-f=b\ell\), and
\(\prod x_i^{e_i}=c^p t^\ell\). Original independence gives
\(p\mid e_i,\ell\); then \(p\mid f\). This proves the lemma, and
prime-power stripping gives its every-exponent version.

Apply it with \(t=A\), \(z=Z\): after \(A=Z^b\),
\(Y_1,\ldots,Y_{n-1},Z\) remain jointly independent.

## 6. Recovering the complete group for n at least three

Set \(g=\gcd(a,bn)\), \(e=a/g\), and choose
\[
x_i^a=Y_i\ (i<n),\qquad \gamma^e=Z^{bn/g}.
\]
Since \(\gcd(e,bn/g)=1\), the last radical has degree \(e\).
Joint independence gives degree \(a^{n-1}e=a^n/g\). Define
\[
x_n=\gamma/(x_1\cdots x_{n-1}).
\]
Then \(x_n^a=Y_n\), and all roots are \(\zeta_a^j x_i\).

Since \(\prod_i x_i=\gamma\), the rotation vectors satisfy
\(\sum_i u_i\equiv0\pmod g\). The computed degree attains every
such rotation. Permuting the \(x_i\), fixing their product
\(\gamma\), gives lifts of all baseline permutations. Their
defining relations impose no further restriction. This proves the
geometric assertion and the explicit action.

Arithmetically, the common cyclotomic unit \(h\) gives the upper
bound (1.1). The splitting field contains \(\zeta_a\) as a ratio of
roots, so its arithmetic degree is at least the geometric degree
times \(\varphi(a)\). The matching upper bound proves the exact
arithmetic group and constant field.

## 7. Verification of the lower-degree descriptions

For \(n=2\), write
\[
t^2=1+4A,\quad r_1=(1+t)/2,\quad r_2=(t-1)/2.
\]
Then \(r_1-r_2=1\), \(r_1r_2=A\), and the two Charlier roots are
\(Y_1=r_1^2,Y_2=r_2^2\). In \(\mathbb C(t)\), the elements
\(r_1,A\) are jointly Kummer-independent: at \(t=-1,1\) their
valuation vectors are \((1,1)\) and \((0,1)\). The cyclic
base-change lemma preserves this after \(A=Z^b\).
The base involution sends \(r_1\) to \(-r_2\), and \(r_2\) to
\(-r_1\).

For odd \(a\), raising to the second power is invertible modulo
\(a\). Thus adjoining the \(a\)-th roots of \(Y_i\) is equivalent
to adjoining the \(a\)-th roots of \(r_i\); the Kummer degree is
\(a^2/\gcd(a,b)\). The product relation gives the stated reflection
group. One can choose the Charlier radical roots with their product
equal to the square of a chosen \(a\)-th root of \(A\), so the
baseline involution lifts by exchanging them. The arithmetic upper
bound and cyclotomic constants prove the odd-\(a\) assertion.

For \(a=2e\), choose \(x_i^e=r_i\), with \(x_1x_2=s\) and
\(s^e=Z^b\). All roots are \(\zeta_{2e}^j x_i\), and the Kummer
degree is \(e^2/\gcd(e,b)\). A lift of the base involution is
\[
x_1\longmapsto\zeta_{2e}x_2,\qquad
x_2\longmapsto\zeta_{2e}^{-1}x_1.
\]
It fixes \(s\) and has order two. Rotations satisfy
\(u_1+u_2\equiv0\pmod{g_0}\), giving exactly (2.3). The attained
geometric degree and affine arithmetic upper bound prove its exact
order and constants. Both parity orbits are transitive, proving
the two factors in (2.2) irreducible.

The degree-one statements follow from the primitive exponent vector
\((a/g_1,b/g_1)\) and the cyclotomic action.

The degree-zero member is the unit \(\mathcal C_0=1\), with trivial splitting group.

## Proof inputs

The Charlier baseline is reproduced in the Atlas chapter “The
geometric Charlier group in the spectral variable”:

https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/charlier-geometric-group-proof.html

Its full signed Hermite input is proved in the [signed Hermite proof](hermite.html). The finite
series and recurrence are the Charlier identities in DLMF §§18.20
and 18.23:

https://dlmf.nist.gov/18.20

https://dlmf.nist.gov/18.23

The new ingredient is the root-ratio constant-descent lemma, which
determines the whole Kummer lattice simultaneously. No historical
priority claim is made.
