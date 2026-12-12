# Ternary necklaces at prime powers with smooth exponent

<span id="ternary-necklace-smooth-groups-theorem"></span>

## 1. The family and an explicit answer

Let \(p\) be any prime, let \(k=2^a3^b\) with \(a,b\)
nonnegative integers, and let \(d\) be any positive integer.
Put \(c=p^k\). Both polynomials

\[
F_{d,-}(X)=X^{3d}-X^d-c,\qquad F_{d,+}(X)=X^{3d}-X^d+c
\]

are irreducible over \(\mathbb Q\). We give their exact arithmetic
Galois groups, as explicit permutation groups on \(3d\) letters,
for all the indicated parameters.

The construction uses only gcd, a fundamental discriminant, Kronecker symbols, and congruences in finite cyclic groups. In particular it does not take an unknown Galois group or an unresolved Diophantine assertion as an input.

Write

\[
g=(d,k),\quad e=d/g,\quad k'=k/g,\quad \Delta=4-27p^{2k}<0.
\]

For a nonzero nonsquare rational number \(q\), write \(D(q)\)
for the fundamental discriminant of \(\mathbb Q(\sqrt q)\). Let

\[
D_p=D(p),\qquad D_0=D(\Delta),\qquad D_1=D(p\Delta).
\]

The radicands \(p,\Delta,p\Delta\) are nonsquares, and \(D_0\) and \(D_1\) are
negative. The notation \(|D|\mid M\) always refers to the absolute
value. If \(|D|\mid M\), let \(\chi_D\) be the associated
quadratic character of \((\mathbb Z/M\mathbb Z)^*\): explicitly
\(\chi_D(u)\) is the Kronecker symbol \((D/u)\), with its usual
conductor \(|D|\).

For \(M\) divisible by \(d\), define

\[
\varepsilon_M=\begin{cases}2,&2\mid e\text{ and }D_p\mid M,\\1,&\text{otherwise,}\end{cases}
\]

The finite set \(T_M\) of affine binomial automorphisms consists
of pairs
\[
(t,u)\in\mathbb Z/e\mathbb Z\times(\mathbb Z/M\mathbb Z)^*
\]
satisfying

\[
(-1)^t=\chi_{D_p}(u)\qquad\text{if }\varepsilon_M=2.
\]

Define \(j_M\) and, when \(j_M=2\), a character \(\lambda_M\)
on \(T_M\) as follows:

* If \(|D_0|\mid M\), put \(j_M=2\) and
  \(\lambda_M(t,u)=\chi_{D_0}(u)\).
* Otherwise, if \(e\) is even and \(|D_1|\mid M\), put
  \(j_M=2\) and \(\lambda_M(t,u)=(-1)^t\chi_{D_1}(u)\).
* Otherwise put \(j_M=1\), and impose no \(\lambda\) condition below.

Now let \(H_M\) consist of the tuples

\[
(v_1,v_2,v_3,\sigma,t,u),
\]

where \(v_i\in\mathbb Z/d\mathbb Z\), \(\sigma\in S_3\),
and \((t,u)\in T_M\), satisfying

\[
\begin{aligned}
v_1+v_2+v_3&\equiv gk't\pmod d,\\
\operatorname{sgn}(\sigma)&=\lambda_M(t,u)\quad\text{if }j_M=2.
\end{aligned}
\tag{1}
\]

The following are complete formulas, including all boundary cases.

**Theorem 1 (negative constant term).** The Galois group of \(F_{d,-}\)
is the permutation group consisting of

\[
(i,h)\longmapsto(\sigma(i),uh+v_i),
\tag{2}
\]

where \(i\in\{1,2,3\}\), \(h\in\mathbb Z/d\mathbb Z\),
and the tuple ranges over \(H_d\). Its order is

\[
|\operatorname{Gal}(F_{d,-})|=\frac{6d^2e\varphi(d)}{\varepsilon_d j_d}.
\tag{3}
\]

**Theorem 2 (positive constant term).** The Galois group of \(F_{d,+}\)
is the image of \(H_{2d}\) under the explicitly specified permutations

\[
(i,h)\longmapsto\left(\sigma(i),uh+v_i+\frac{u-1}{2}\right)\pmod d.
\tag{4}
\]

Here \(u\) is an odd representative modulo \(2d\), so \((u-1)/2\)
is well defined modulo \(d\). The order of this group is

\[
|\operatorname{Gal}(F_{d,+})|=\frac{6d^2e\varphi(2d)}{\varepsilon_{2d} j_{2d}\kappa},
\tag{5}
\]

where \(\kappa\) is the following explicit number, always one or two.
It is two exactly when \(d\) and \(e\) are even and the tuple

\[
v_1=v_2=v_3=d/2,\quad \sigma=1,\quad t=e/2,\quad u=1+d\pmod{2d}
\tag{6}
\]

belongs to \(H_{2d}\); otherwise \(\kappa=1\). Membership is
tested by the two character conditions already displayed. For odd \(d\),
the change \(X\mapsto-X\) identifies the two groups, as is also
implicit in these formulas.

For \(d=1\) both groups are \(S_3\). For \(d=2\), before any
further character coincidences, the negative constant-term group has
order 48 when \(k\) is odd and 24 when \(k\) is even. Formula
(4) is necessary for the other sign: replacing the level by its negative
can change the arithmetic group.

## 2. Strong irreducibility

We use Capelli's two standard statements. If \(f\) is irreducible
over a characteristic-zero field \(K\) and \(\alpha\) is a root, then
\(f(X^d)\) is irreducible if and only if \(X^d-\alpha\) is
irreducible over \(K(\alpha)\). For any characteristic-zero field
\(E\) and \(\alpha\in E^*\), the binomial \(X^d-\alpha\)
is irreducible over \(E\) if and only if \(\alpha\notin E^{*\ell}\)
for every prime \(\ell\mid d\), and, when \(4\mid d\),
\(\alpha\notin-4E^4\). These are used only in the form just stated.

Let \(c\) be either \(p^k\) or \(-p^k\), and
\(f(Y)=Y^3-Y-c\). A rational root would be an integer \(t\)
with \(t(t-1)(t+1)=c\). For \(|t|\ge2\), this product contains
a factor two and a nontrivial odd factor: if \(t\) is even, its
two odd neighbours have product at least three in absolute value; if
\(t\) is odd, \(t\) itself is an odd factor of absolute value
at least three. Thus it cannot be a prime power. The cases
\(t=0,1,-1\) give zero. Consequently \(f\) is irreducible.
Its discriminant \(\Delta=4-27c^2\) is negative, and its Galois
group is \(S_3\).

Fix a root \(\alpha\) and \(K_0=\mathbb Q(\alpha)\). Its norm
is \(c\). If \(\ell\ge5\) is prime, \(\alpha\) cannot be an
\(\ell\)-th power in \(K_0\), because the \(p\)-adic valuation
of its norm is \(k=2^a3^b\), which is not divisible by \(\ell\).
The same norm argument treats \(\ell=3\) when \(3\nmid k\).

Suppose \(\alpha=\beta^2\) in \(K_0\). Then \(\beta\) is an
algebraic integer generating \(K_0\). Write its minimal polynomial
as \(T^3+uT^2+vT+w\), with integers \(u,v,w\). The trace and
second elementary symmetric function of \(\beta_i^2\) give

\[
u^2-2v=0,\qquad v^2-2uw=-1.
\]

The first equality implies \(u=2s\) and \(v=2s^2\). The left
side of the second equality is then divisible by four, a contradiction.
The same argument applies to \(-\alpha\), since it is a root of the
opposite-sign cubic. If \(\alpha=-4\beta^4\), then
\(-\alpha=(2\beta^2)^2\), which has just been excluded. This
also deals with Capelli's exceptional fourth-power condition.

It remains to exclude \(\alpha=\beta^3\) when \(3\mid k\).
Again \(\beta\) is integral of degree three and has minimal
polynomial \(T^3+uT^2+vT+w\). The trace equation and the second
elementary symmetric function give

\[
-u^3+3uv-3w=0,\qquad v^3-3uvw+3w^2=-1.
\tag{7}
\]

The first equation implies \(u=3s\) and \(w=3s(v-3s^2)\).
Since \(w\) is a signed power of \(p\), this is already impossible
if \(p\ne3\). If \(p=3\), the second equation modulo three gives
\(v\equiv-1\pmod3\). Thus \(v-3s^2\) is prime to three
and divides \(w\), so it equals \(-1\). Hence

\[
v=3s^2-1,\quad w=-3s,\quad
v^3-3uvw+3w^2=27s^6+54s^4+9s^2-1.
\]

Equality to \(-1\) forces \(s=0\) and \(w=0\), another
contradiction. This proves strong irreducibility for both signs and
for every \(d\).

## 3. The essential Kummer assertion

In the rest of the proof take \(c=p^k>0\), and let
\(\alpha_1,\alpha_2,\alpha_3\) be the roots of \(Y^3-Y-c\).
Write \(L\) for its splitting field. Its unique quadratic subfield is
\(F=\mathbb Q(\sqrt{\Delta})\). We first record that \(F\) is
neither \(\mathbb Q(i)\) nor \(\mathbb Q(\sqrt{-3})\).
Indeed \(\Delta\equiv1\pmod3\), so its 3-adic valuation is zero,
excluding the square class \(-3\); and \(-\Delta\equiv2\pmod3\),
excluding a rational square. The latter excludes square class \(-1\).
In particular \(\zeta_\ell\notin L\) for any odd prime \(\ell\):
an abelian subfield of an \(S_3\) extension has degree at most two,
and the only possible odd prime would be \(\ell=3\).

**Proposition 3.** For every \(M\ge1\) and every distinct \(i,j\),
the ratio \(\alpha_i/\alpha_j\) is not an \(\ell\)-th power in
\(L\mathbb Q(\zeta_M)\), for any prime \(\ell\).

The proof is divided into the odd-prime and quadratic cases.

### 3.1 An abelian radical lemma

If \(\ell\) is an odd prime, \(\zeta_\ell\) is not in a
characteristic-zero field \(K\), and \(u\) is not an \(\ell\)-th
power in \(K\), then \(u\) cannot become an \(\ell\)-th power in
any abelian extension of \(K\). Indeed \(X^\ell-u\) is irreducible.
If a root \(\beta\) belongs to an abelian extension,
\(K(\beta)/K\) is normal of degree \(\ell\), and therefore contains
all conjugates \(\beta\zeta_\ell^j\). Thus it contains
\(\zeta_\ell\). But \([K(\zeta_\ell):K]\) divides both \(\ell\)
and \(\ell-1\), which would put \(\zeta_\ell\) in \(K\), a
contradiction.

### 3.2 Ramification of the cubic splitting field

Every finite ramification index of \(L/\mathbb Q\) is one or two.
At 3 the discriminant is a unit. At 2 with \(c\) odd it is a unit.
At 2 with \(c\) even the reduction is \(Y(Y+1)^2\), with simple
root zero; Hensel lifting splits off a linear factor and leaves a
quadratic polynomial, so its local splitting field has degree at most
two. At a prime \(\ell\ge5\) dividing \(\Delta\), the reduction
has one double root and one distinct simple root. To check this
directly, a common root \(r\) of \(f\) and \(f'\) satisfies
\(3r^2=1\) and \(r=-3c/2\); here \(c\) is a unit because
\(\Delta\) is 4 modulo a prime dividing \(c\). The remaining root
is \(-2r\), distinct from \(r\). Again Hensel lifting leaves only
a quadratic splitting problem. At primes not dividing \(\Delta\)
the extension is unramified.

At a prime above \(p\), exactly one \(\alpha_i\) has positive
valuation: modulo \(p\) the root zero is simple, while the other two
roots are units. For the distinguished root,

\[
v_{\mathfrak P}(\alpha_i)=e(\mathfrak P/p)k,
\]

because \(\alpha_i(\alpha_i^2-1)=c\) and \(\alpha_i^2-1\) is a
unit. The other two valuations are zero. By conjugating the prime,
any desired root can be the distinguished one.

It follows that no ratio is an \(\ell\)-th power in \(L\) for
\(\ell\ge5\), and also not for \(\ell=3\) when \(3\nmid k\).
The ramification indices are at most two and \(k\) has no prime
factors except 2 and 3. The abelian radical lemma then extends these
nonpower statements to every \(L\mathbb Q(\zeta_M)\).

### 3.3 The cubic descent when \(3\mid k\)

Suppose, for a contradiction, that some \(\alpha_i/\alpha_j\) is a
cube in \(L\). The \(S_3\) action implies that all root ratios are
cubes. Put \(K=\mathbb Q(\zeta_3)\) and \(E=LK\). Since \(F\ne K\),
\(\operatorname{Gal}(E/K)=S_3\). Also \(\alpha_1\) is not a cube
in \(L\): strong irreducibility of \(f(X^3)\) gives degree three
over \(\mathbb Q(\alpha_1)\), whereas
\([L:\mathbb Q(\alpha_1)]=2\). By the abelian radical lemma
\(\alpha_1\) is not a cube in \(E\) either.

Kummer theory therefore gives

\[
M=E(\sqrt[3]{\alpha_1},\sqrt[3]{\alpha_2},\sqrt[3]{\alpha_3}),\qquad
\operatorname{Gal}(M/E)=C_3.
\]

The extension \(M/K\) is Galois. The quotient \(S_3\) acts trivially
on its \(C_3\) kernel, because \(K\) contains \(\zeta_3\) and all
three root classes in \(E^*/E^{*3}\) are the same. Hence
\(\operatorname{Gal}(M/K)\) is a central extension of \(S_3\) by
\(C_3\).

Every such central extension splits. Here is a direct proof. Write
\(z\) for a generator of the central kernel. Choose a lift \(\tau\)
of a transposition and multiply it by a power of \(z\) so that
\(\tau^2=1\). Choose a lift \(\sigma\) of a 3-cycle. Then
\(\tau\sigma\tau^{-1}=\sigma^{-1}z^a\). Cubing and using centrality
of \(\sigma^3\) shows \(\sigma^3=\sigma^{-3}\), hence
\(\sigma^3=1\). Multiplying \(\sigma\) by a suitable \(z^b\),
with \(a+2b\equiv0\pmod3\), makes
\(\tau\sigma\tau^{-1}=\sigma^{-1}\). These lifts generate a
complement isomorphic to \(S_3\). Thus
\(\operatorname{Gal}(M/K)=S_3\times C_3\).

It follows that \(M=ED\) for a cyclic cubic extension \(D/K\).
Since \(K\) contains \(\zeta_3\), write
\(D=K(\sqrt[3]{\gamma})\), with \(\gamma\in K^*\).
Kummer theory gives \(\alpha_1=\gamma^jv^3\) for some
\(j\in\{1,2\}\) and \(v\in E\). Every finite valuation of
\(\alpha_1\) is divisible by three, since \(3\mid k\).
The finite ramification indices of \(E/K\) are one or two: away from
3 this follows by the preceding local calculation and base change,
and at 3 the extension \(L/\mathbb Q\) is unramified. Therefore
every finite valuation of \(\gamma\) is divisible by three.

The Eisenstein integers \(\mathbb Z[\zeta_3]\) form a Euclidean
domain for the norm, hence have class number one. One elementary
verification of the Euclidean assertion is to choose, in the triangular
lattice, a nearest lattice point to any complex number; the squared
distance is at most \(1/3\), strictly below one. Thus a principal ideal
whose valuations are all multiples of three is the cube of a principal
fractional ideal. It follows that \(\gamma=\varepsilon\eta^3\),
with \(\eta\in K^*\) and \(\varepsilon\) a unit. The units are the
sixth roots of unity. Consequently \(D\subseteq K(\zeta_9)\) and
\(M\subseteq L(\zeta_9)\).

But \(L(\zeta_9)/L\) is abelian, while \(\alpha_1\) is not a cube
in \(L\) and \(\zeta_3\notin L\). This contradicts the abelian
radical lemma. Thus no root ratio is a cube in \(L\), and the same
lemma proves the assertion over all cyclotomic composita.

### 3.4 Quadratic relations

For distinct \(i,j,k\), the square class of \(\alpha_i/\alpha_j\)
in \(L\) equals the square class of \(c\alpha_k\), since
\(\alpha_1\alpha_2\alpha_3=c\). We show that \(c\alpha_k\)
is not a square in \(L\).

Let \(K_0=\mathbb Q(\alpha_k)\). Then \(L=K_0(\sqrt{\Delta})\).
An element \(z\in K_0\) is a square in \(L\) if and only if
\(z\) or \(z\Delta\) is a square in \(K_0\), as follows by
squaring \(a+b\sqrt{\Delta}\). At the real embedding of \(K_0\),
the root \(\alpha\) is positive, and \(c\alpha\Delta\) is
negative. Thus the second possibility is excluded for \(z=c\alpha\).

Suppose \(c\alpha=\beta^2\) in \(K_0\). The integral element
\(\beta\) generates \(K_0\) and has minimal polynomial
\(T^3+uT^2+vT+w\). The trace equation again gives \(u=2s\)
and \(v=2s^2\). Its norm gives \(w=\pm c^2\). The second
elementary symmetric function gives

\[
4s^4-4s w=-c^2,
\qquad c^2(\pm4s-1)=4s^4.
\tag{8}
\]

The odd integer \(\pm4s-1\) is coprime to \(s\) and divides
\(4s^4\), so it equals \(\pm1\). If \(s\ne0\), positivity in
(8) forces it to be \(+1\), which would require \(\pm4s=2\),
impossible. If \(s=0\), equation (8) contradicts \(c\ne0\).
This proves the desired non-square statement in \(L\).

Let \(M_2=L(\sqrt{\alpha_1},\sqrt{\alpha_2},\sqrt{\alpha_3})\),
and let \(V=\operatorname{Gal}(M_2/L)\). The only possible relation
among the three root square classes is their total product: a relation
with two nonzero coefficients is a forbidden ratio, and a relation with
one nonzero coefficient would, by conjugation, yield such a relation.
Hence \(V\) is either \(\mathbb F_2^3\) or its augmentation plane
\[
A=\{(v_1,v_2,v_3):v_1+v_2+v_3=0\}.
\]
In both cases \([V,\operatorname{Gal}(M_2/\mathbb Q)]\) contains
\(A\); for the full permutation module this is immediate from the
differences of coordinate vectors, and for \(A\) it follows because
a 3-cycle has no fixed nonzero vector and the map \(\sigma-1\)
is invertible on \(A\).

For \(C=\mathbb Q(\zeta_M)\), the commutator subgroup of
\(\operatorname{Gal}(LC/\mathbb Q)\) has order dividing three:
this Galois group embeds into
\(S_3\times\operatorname{Gal}(C/\mathbb Q)\), with the second
factor abelian. Put \(I=M_2\cap LC\). The image of \(A\) in
\(\operatorname{Gal}(I/\mathbb Q)\) belongs to its commutator
and is a 2-group, so it is trivial. Therefore
\(\operatorname{Gal}(M_2/I)\) contains \(A\). Kummer duality
says that every square relation over \(LC\) is orthogonal to
\(A\), hence has three equal coefficients. A root ratio does not
have this form. This proves Proposition 3 for \(\ell=2\) and
finishes its proof.

## 4. All higher-power relations are norm relations

Fix \(M\) divisible by \(d\), set \(E=L\mathbb Q(\zeta_M)\),
and consider the relation module

\[
R_d(E)=\{(a_1,a_2,a_3)\in(\mathbb Z/d\mathbb Z)^3:
\alpha_1^{a_1}\alpha_2^{a_2}\alpha_3^{a_3}\in E^{*d}\}.
\]

**Proposition 4.**

\[
R_d(E)=\{(t,t,t):c^t\in E^{*d}\}.
\tag{9}
\]

Indeed a transposition of two roots lifts to an automorphism of
\(E/\mathbb Q\). Apply it to a relation and divide by the original
relation. This yields
\[
(\alpha_i/\alpha_j)^{a_i-a_j}\in E^{*d}.
\]
If \(\ell^h\mid d\) and the \(\ell\)-adic valuation of
\(a_i-a_j\) is \(s<h\), write \(a_i-a_j=\ell^s b\) with
\(\ell\nmid b\). From \(r^{\ell^s b}=z^{\ell^h}\) one obtains
\[
r^b=z^{\ell^{h-s}}\xi,\qquad \xi\in\mu_{\ell^s}.
\]
Since \(\mu_{\ell^h}\subset E\), the element \(\xi\) is itself
an \(\ell^{h-s}\)-th power in \(E\). Bézout's identity then
makes \(r\) an \(\ell\)-th power, contrary to Proposition 3.
Thus \(a_i\equiv a_j\) modulo every prime power dividing \(d\).
All three coefficients are equal. Their product is \(c^t\),
proving (9).

Choose \(\beta_i\) with \(\beta_i^d=\alpha_i\) and product
\(\beta_1\beta_2\beta_3=\rho=p^{k/d}>0\). Let \(N_-\) be the
splitting field of \(F_{d,-}\), and \(B\) the splitting field of
\(X^d-c\). Then \(L\) and \(B\) are subfields of \(N_-\).
By Kummer duality, (9) gives the exact sequence

\[
1\longrightarrow A_d\longrightarrow\operatorname{Gal}(N_-/\mathbb Q)
\longrightarrow\operatorname{Gal}(LB/\mathbb Q)\longrightarrow1,
\tag{10}
\]

where
\[
A_d=\{(v_1,v_2,v_3)\in(\mathbb Z/d\mathbb Z)^3:\sum v_i=0\}.
\]

In particular \(\operatorname{Gal}(N_-/LB)=A_d\cong C_d^2\).
This is a full relative degree statement, not merely a lower bound.
More generally,
\[
\operatorname{Gal}\bigl(
N_-\mathbb Q(\zeta_M)/LB\mathbb Q(\zeta_M)\bigr)=A_d
\]
for every \(M\) divisible by \(d\).

## 5. The binomial quotient and its intersection with the cubic field

Let \(C_M=\mathbb Q(\zeta_M)\), \(\theta=p^{1/e}>0\), and
\(B_M=C_M(\theta)\). Since \((k',e)=1\), the identity
\(\rho=\theta^{k'}\) and Bézout's identity show \(B_M=BC_M\).

The only possible extraction of a proper root of \(p\) within an
abelian extension of \(\mathbb Q\) is the square root. More
explicitly, if \(p^{1/s}\), with \(s>2\), belonged to an abelian
extension, its field \(\mathbb Q(p^{1/s})\) would be normal;
it is real, while \(X^s-p\) is Eisenstein and has nonreal
conjugates, a contradiction. Because \(C_M\) contains \(\mu_e\),
any relation \(p^a\in C_M^{*e}\) produces
\(p^{1/(e/(e,a))}\in C_M\) by multiplication by a root of unity
and Bézout's identity. Hence the order of \(p\) in
\(C_M^*/C_M^{*e}\) is \(e/\varepsilon_M\). The square root
of \(p\) belongs to \(C_M\) exactly when \(D_p\mid M\),
the standard conductor criterion for quadratic cyclotomic subfields.

It follows that \(\operatorname{Gal}(B_M/\mathbb Q)\) is exactly
\(T_M\), with \((t,u)\) acting by

\[
\theta\longmapsto\zeta_e^t\theta,\qquad \zeta_M\longmapsto\zeta_M^u.
\tag{11}
\]

If \(\varepsilon_M=2\), compatibility on
\(\theta^{e/2}=\sqrt p\) is precisely
\((-1)^t=\chi_{D_p}(u)\). These are all the constraints,
by the degree \(e\varphi(M)/\varepsilon_M\).

The maximal abelian subfield of \(B_M\) is \(C_M\) if \(e\)
is odd, and \(C_M(\sqrt p)\) if \(e\) is even. To prove this
without invoking any Galois-group classification, note that \(B_M/C_M\)
is cyclic of degree \(h=e/\varepsilon_M\). An intermediate field
of degree \(r\) over \(C_M\) is
\[
C_M(\theta^{h/r})=C_M\bigl(p^{1/(\varepsilon_M r)}\bigr).
\]
If this intermediate field is abelian over \(\mathbb Q\), the
preceding real-radical argument gives \(\varepsilon_M r\le2\).
This yields exactly the asserted field.

We next prove that \(L\) is not a subfield of \(B_M\). If it
were, the cyclic normal subgroup \(\operatorname{Gal}(B_M/C_M)\)
would map onto \(A_3\) in \(S_3\); hence \(F\subseteq C_M\)
and \(LC_M/C_M\) would be cyclic of order three. Conjugation by
an automorphism \(u\) of \(C_M\) on this cubic quotient is
multiplication by \(u\) modulo three, because
\(\operatorname{Gal}(B_M/C_M)\) is a radical translation group.
On the other hand, in the \(S_3\) extension the same conjugation is
the quadratic character of \(F\). Since every automorphism of
\(C_M\) lifts to \(B_M\), these characters agree on all of
\((\mathbb Z/M\mathbb Z)^*\). This identifies
\(F=\mathbb Q(\sqrt{-3})\), contrary to Section 3.

Thus \(L\cap B_M\) is either \(\mathbb Q\) or \(F\).
By the maximal abelian subfield calculation, it is \(F\) exactly
when \(F\subseteq C_M\), or when \(e\) is even and
\(F\subseteq C_M(\sqrt p)\). The standard quadratic conductor
test converts these alternatives to

\[
|D_0|\mid M,\qquad\text{or}\qquad 2\mid e\text{ and }|D_1|\mid M.
\tag{12}
\]

When \(F\) is already in \(C_M\), its character is
\(\chi_{D_0}(u)\). Otherwise
\(\sqrt{\Delta}=\sqrt{p\Delta}/\sqrt p\), so its character
on \(T_M\) is \((-1)^t\chi_{D_1}(u)\). These are exactly
\(j_M\) and \(\lambda_M\) defined in Section 1. Consequently

\[
[L B_M:\mathbb Q]=\frac{6e\varphi(M)}{\varepsilon_M j_M}.
\tag{13}
\]

## 6. The full permutation group and the second sign

Every automorphism of \(N_-C_M\) has the form

\[
\beta_i\mapsto\zeta_d^{v_i}\beta_{\sigma(i)},\quad
\theta\mapsto\zeta_e^t\theta,\quad\zeta_M\mapsto\zeta_M^u.
\]

The product \(\beta_1\beta_2\beta_3=\theta^{k'}\) gives the
sum congruence in (1), and the intersection \(L\cap B_M\) gives
the sign condition. Conversely the number of tuples satisfying these
conditions is

\[
d^2[L B_M:\mathbb Q]=\frac{6d^2e\varphi(M)}{\varepsilon_M j_M},
\]

which equals the degree furnished by Proposition 4. Thus every displayed
tuple occurs. This proves the asserted \(H_M\) description including
its extension class. For \(M=d\) its action on the roots
\(\beta_i\zeta_d^h\) is faithful and is exactly (2), proving
Theorem 1.

For the other sign set \(\eta=\zeta_{2d}\) and
\(\gamma_i=\eta\beta_i\). Then \(\gamma_i^d=-\alpha_i\)
and the roots \(\gamma_i\zeta_d^h\) are the roots of \(F_{d,+}\).
Moreover

\[
N_+ C_{2d}=N_- C_{2d}.
\]

An element of \(H_{2d}\) sends \(\gamma_i\) to
\(\zeta_d^{v_i+(u-1)/2}\gamma_{\sigma(i)}\), proving (4).
To compute the kernel, a trivial root permutation requires
\(\sigma=1\), \(u\equiv1\pmod d\), and all
\(v_i=-(u-1)/2\). If \(d\) is odd, reduction from
\((\mathbb Z/2d\mathbb Z)^*\) to \((\mathbb Z/d\mathbb Z)^*\)
is injective, so the kernel is trivial. If \(d\) is even, the
only possible nonidentity element has \(u=1+d\) and \(v_i=d/2\).
Its sum congruence is solvable precisely when \(e\) is even, and
then forces \(t=e/2\) because \(k'\) is odd. It is therefore
exactly the candidate (6), provided its two character conditions hold.
This proves the formula for \(\kappa\) and Theorem 2.


## Interpretation and sources

The necklace index \(3^r\) and the further input power \(u\) give \(d=3^{r-1}u\). Taking \(r=1\) gives all \(d\). For other levels the [degree-three algorithm](cubic-seed-radical-groups.html) still applies, while the character formulas here require the displayed hypotheses.

* [E. Rowlinson, *New proofs for two theorems of Capelli*](https://doi.org/10.4153/CMB-1964-042-9) and [N. H. Guersenzvaig, §3](https://arxiv.org/pdf/1303.5333) for composition and the exceptional binomial obstruction.
* [H. W. Lenstra, *Galois Groups of Radical Extensions*](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf), Theorem 1.1 and §3 for Kummer theory and quadratic compatibility.
* [K. S. Kedlaya, *Notes on class field theory*, §1.1](https://kskedlaya.org/cft/sec_kronweb.html) for cyclotomic fields over the rationals. Equivalently, the primitive quadratic character of fundamental discriminant \(D\) factors through the units modulo \(M\) exactly when \(|D|\mid M\).
