# Higher-order Eulerian groups under rational parameter covers

Research proof, 13 December 2026. The higher-order Eulerian recurrence and
the previously proved independent-order symmetric group are established
inputs. The additions here are a branch-support criterion, its application
to all rational parameter maps with genus-zero geometric Galois closure,
and the complete low-index classification for cyclic rational covers.
No claim of historical priority is made.

## 1. Definitions and complete statements

Use the internal-descent normalization
\[
 C_1(Y;r)=1,\qquad
 C_{n+1}(Y;r)=(1+rnY)C_n(Y;r)+Y(1-Y)\partial_Y C_n(Y;r).
 \tag{1}
\]
For positive integral order this is the higher-order Eulerian family of
Stirling permutations, with the forced terminal descent removed. Put
\(D=n-1\), and let \(R(t)\in\mathbb Q(t)\) be nonconstant. The parameter
\(t\) remains indeterminate throughout. We study
\[
 C_n(X^d;R(t)),\qquad d\ge1.
 \tag{2}
\]
Clear denominators and remove their common coefficient factor when a
primitive polynomial in \(\mathbb Q[t,X]\) is wanted.

The phrase **genus-zero geometric Galois closure** means that the normal
closure of \(\mathbb C(t)/\mathbb C(R(t))\) is a rational function field
\(\mathbb C(z)\). It includes every rational Galois map, every intermediate
quotient of such a map, and every Chebyshev polynomial parameter map.

**Theorem A.** Suppose \(n\ge4\) and \(R\) has genus-zero geometric
Galois closure. Then (2) is irreducible over \(\mathbb C(t)\) and
\(\mathbb Q(t)\), and its exact groups are
\[
 G_{\rm geom}=C_d^D\rtimes S_D=C_d\wr S_D,
 \qquad
 G_{\rm arith}=C_d^D\rtimes
       \bigl(S_D\times(\mathbb Z/d\mathbb Z)^*\bigr).
 \tag{3}
\]
The exact constant field is \(\mathbb Q(\zeta_d)\). The two orders are
\(d^D D!\) and \(d^D D!\varphi(d)\). On labels
\((i,j)\in\{1,\ldots,D\}\times\mathbb Z/d\), the arithmetic action is
\[
 (i,j)\longmapsto(\sigma(i),uj+v_i),
 \quad v\in(\mathbb Z/d)^D,\quad \sigma\in S_D,
 \quad u\in(\mathbb Z/d)^*.
 \tag{4}
\]

In particular, for every \(n\ge4,d,b\ge1\), every nonzero rational
\(\eta\), every rational \(\lambda\), and every rational Möbius
coordinate \(M(t)\), both
\[
 C_n(X^d;\lambda+\eta M(t)^b),\qquad
 C_n(X^d;\lambda+\eta T_b(M(t)))
 \tag{5}
\]
have the groups (3). A rational Möbius transformation may also be applied
to either displayed order parameter. Here \(T_b\) is the classical
Chebyshev polynomial defined by \(T_b(\cos\theta)=\cos(b\theta)\).

For the unshifted Chebyshev order itself the restriction can be removed:
**\(C_n(X^d;T_b(t))\) has (3) for every \(n\ge2,d,b\ge1\)**,
with \(D=n-1\), including the single-block cyclic group at \(n=2\).

For the next theorem assume instead that
\(\mathbb C(t)/\mathbb C(R(t))\) itself is cyclic of degree \(b\).
When \(b>1\), it has exactly two branch values. If those values are
rational, a rational change of source coordinate puts it in the form
\[
 R=\lambda+\eta z^b\quad(\mu=\infty),\qquad
 R=\frac{\lambda-\mu\eta z^b}{1-\eta z^b}
       \quad(\lambda,\mu\in\mathbb Q),
 \tag{6}
\]
where \(\eta\in\mathbb Q^*\). This normal form is proved below.

For \(n=3\), put \(W=C_d^2\rtimes S_2\), and write
\[
 \chi_S(v,\sigma)=\operatorname{sgn}(\sigma),\qquad
 \chi_N(v,\sigma)=(-1)^{v_1+v_2},\qquad
 \chi_M=\chi_N\chi_S.
 \tag{7}
\]
The last two characters are used only when \(d\) is even.

**Theorem B.** For \(n=3\), every cyclic rational order map is completely
classified as follows. The geometric group is \(W\), except precisely
in the following three cases. The order of the branch pair in the table
fixes the multiplier \(\eta\) in (6).

| Ordered pair \((\lambda,\mu)\) | Condition | Geometric group | Constant square class \(E\) |
|---|---|---|---|
| \((0,-1/2)\) | \(2\mid b\) | \(\ker\chi_S=C_d^2\) | \(2\eta\) |
| \((0,1/2)\) | \(2\mid d,b\) | \(\ker\chi_N\) | \(2\eta\) |
| \((-1/2,1/2)\) | \(2\mid d,b\) | \(\ker\chi_M\) | \(\eta\) |

Each exceptional geometric group has order \(d^2\). The latter two
are transitive on the \(2d\) roots. In the first row there are exactly
two irreducible geometric factors of degree \(d\).

In a full-group case, the arithmetic group is all of (4), with \(D=2\),
and constants \(F_d=\mathbb Q(\zeta_d)\). In an exceptional row the
constant field is exactly
\[
 K=F_d(\sqrt E).
 \tag{8}
\]
Write \(E=e q^2\) with \(e\) a squarefree integer and
\(q\in\mathbb Q^*\). If \(e=1\), put \(\Delta=1\); otherwise let
\(\Delta\) be the fundamental discriminant of \(\mathbb Q(\sqrt e)\).
If \(|\Delta|\nmid d\), the arithmetic group is all of (4) and has
order \(2d^2\varphi(d)\). If \(|\Delta|\mid d\), its exact elements
are those satisfying
\[
 \chi(v,\sigma)=(\Delta/u),
 \tag{9}
\]
where \(\chi\) is the row's character and the right side is the
Kronecker symbol. Its order is \(d^2\varphi(d)\).

Arithmetic irreducibility fails exactly in the first row when
\(2\eta\in\mathbb Q^{*2}\). The two spectral roots then lie in
\(\mathbb Q(t)\), and their degree-\(d\) binomials are the complete
irreducible factorization. In every other case (2) is irreducible over
\(\mathbb Q(t)\). No numerical rational specialization assertion is
included in these function-field theorems.

The indices \(n=1,2\) are fully described in Section 8. Thus Theorems A
and B together give every index under every cyclic rational cover,
and the stronger genus-zero-closure result at every \(n\ge4\).

## 2. A branch-support criterion

Let \(F=\mathbb C(r)\) and let \(E/F\) be finite Galois with group
\(G\). A nontrivial character means a homomorphism from \(G\) to a
finite cyclic group with nontrivial image. Its branch support is the
set of places at which its corresponding cyclic subextension ramifies.

**Lemma 1.** Suppose that every nontrivial quotient of \(G\) has a
nontrivial cyclic quotient, and every nontrivial character of \(G\)
has branch support of size at least three. If \(K/F\) is a finite
extension with rational Galois closure, then \(E\) and that Galois
closure are linearly disjoint over \(F\). In particular base change
to \(K\) preserves \(G\).

**Proof.** Write the normal closure as \(L=\mathbb C(z)\), with
\(L/F\) Galois. Their intersection \(I=E\cap L\) is Galois over
\(F\). If \(I\ne F\), its group is a nontrivial quotient of \(G\),
so it has a nontrivial cyclic quotient. Let \(J/F\) be that cyclic
subextension. Since \(F\subset J\subset\mathbb C(z)\), Lüroth's
theorem gives \(J=\mathbb C(w)\). A nontrivial cyclic Galois map
between rational curves has exactly two branch points: diagonalize a
generator of its finite cyclic subgroup of \(\operatorname{PGL}_2(\mathbb C)\)
and obtain the invariant field \(\mathbb C(w^h)\). This contradicts
the support hypothesis. Hence \(I=F\), which for two Galois extensions
is equivalent to linear disjointness. The assertion for \(K\subset L\)
follows. \(\square\)

**Lemma 2.** For \(D\ge2\) and \(d\ge1\), every nontrivial quotient
of \(C_d^D\rtimes S_D\) has a nontrivial cyclic quotient. Its
abelianization is \(C_d\times C_2\), with characters
\[
 (v,\sigma)\longmapsto
       \zeta_d^{a\sum_i v_i}\operatorname{sgn}(\sigma)^e,
 \quad a\in\mathbb Z/d,\quad e\in\{0,1\}.
 \tag{10}
\]

**Proof.** The permutation commutators identify all coordinate rotations
in the abelianization, leaving their sum; the symmetric factor leaves
its sign. Both resulting characters are independent, proving (10).
For the first assertion suppose that a quotient \(H\) is perfect.
The image \(A\) of the rotation subgroup is abelian and normal.
Then \(H/A\) is a perfect quotient of \(S_D\). The normal subgroups
of a symmetric group show that its only perfect quotient is trivial:
for \(D\ge5\) its nontrivial proper quotient is \(C_2\), and the
groups of degrees two, three and four have the same assertion by their
elementary normal-subgroup lists. Thus \(H=A\) is abelian and perfect,
so trivial. Every nontrivial quotient therefore has a nontrivial finite
abelianization, which has a nontrivial cyclic quotient. \(\square\)

The criterion is a combination of ordinary Galois theory, Lüroth's
theorem and the two-branch form of a cyclic rational cover. Its value
here is that it reduces a potentially complicated parameter-cover
problem to the supports of two explicit abelian characters.

## 3. The independent-order seed, with its proof inputs made explicit

The recurrence gives
\[
 C_n(0;r)=1,\quad C_n(Y;0)=1,\quad
 \ell_n(r):=[Y^D]C_n(Y;r)
    =\prod_{j=1}^{D}(1+(r-1)j),
 \tag{11}
\]
and
\[
 C_n(1;r)=\prod_{j=1}^{D}(1+jr).
 \tag{12}
\]
The zeros of \(\ell_n\) are the \(D\) distinct numbers
\(r_j=1-1/j\), \(1\le j\le D\).

The seed theorem already proved in the Atlas is
\[
 \operatorname{Gal}(C_n(Y;r)/\mathbb C(r))
 =\operatorname{Gal}(C_n(Y;r)/\mathbb Q(r))=S_D.
 \tag{13}
\]
For clarity, the all-degree ingredients of that proof are recalled here.
The monic reversal is Eisenstein at \(r=0\), by (11), proving geometric
irreducibility. Section 4 below proves a geometric transposition at
\(r=-1/2\). For \(D\ge4\), choose a prime
\(D/2<p<D\), supplied by Bertrand's postulate. Specialize to \(r=2p\).
The coefficients linear in the parameter satisfy
\[
 [rY^j]C_n(Y;r)=(-1)^{j-1}(j-1)!
 [z^{n-j-1}]\frac{1}{(1-z)^2\prod_{k=2}^{j+1}(1-kz)}.
 \tag{14}
\]
This follows by differentiating (1) at \(r=0\) and using the resulting
two-term coefficient recurrence.

Every positive-degree coefficient of \(C_n(Y;2p)\) has \(p\)-valuation
at least one; every coefficient above degree \(p\) has valuation at
least two, by the factorial in (14). At degree \(p\), reduction of
\(\prod_{k=2}^{p+1}(1-kz)\) modulo \(p\) gives \(1-z^{p-1}\).
For \(k=D-p\in\{1,\ldots,p-1\}\), the coefficient of \(z^k\)
in \((1-z)^{-2}(1-z^{p-1})^{-1}\) is \(k+1\) if \(k<p-1\),
and is \(p+1\) at \(k=p-1\). It is nonzero modulo \(p\), so the
valuation at degree \(p\) is exactly one. The leading coefficient
has valuation two: only the factors \(j=1,p+1\) in (11) are divisible
by \(p\), and they equal \(2p\) and \(p(2p+1)\). Thus the Newton
polygon has vertices
\[
 (0,0),\quad(p,1),\quad(D,2).
 \tag{15}
\]
Its first slope shows that the local splitting group has order divisible
by \(p\); Cauchy's theorem supplies one \(p\)-cycle on the \(D<2p\)
roots. The specialization is separable, since the recurrence proves
simple negative roots for every real order \(r\ge1\). Its group embeds
in the generic arithmetic group. A transitive group containing such a
\(p\)-cycle is primitive: in a proper block system, both block size and
block count would be smaller than \(p\), an impossibility for this
cycle. A primitive group containing a transposition is the full symmetric
group, as follows by taking the graph of its conjugate transpositions.
The geometric group is normal and contains that transposition, so it
too is \(S_D\). In degrees two and three transitivity already gives
primitivity. This proves (13) without a finite group search.

To pass to every coordinate power, use \(r_D=1-1/D\), for \(D\ge2\).
Up to the final step, the recurrence at this positive parameter produces
simple negative roots by interlacing. In the final step the leading term
vanishes, and the same signs give exactly \(D-1\) simple finite negative
roots. The leading coefficient has a simple parameter zero, so exactly
one root has valuation \(-1\), all others valuation zero. Conjugating
this valuation by \(S_D\) gives every singleton valuation. Consequently
the roots \(y_i\) of \(C_n(Y;r)\) are independent in the spectral
splitting field modulo \(d\)-th powers: any relation
\(\prod y_i^{e_i}\in M^{*d}\) forces every \(e_i=0\pmod d\).
Kummer theory now gives
\[
 \operatorname{Gal}(C_n(X^d;r)/\mathbb C(r))=C_d^D\rtimes S_D.
 \tag{16}
\]
The full geometric order and the evident upper bound (4) show that the
arithmetic constants are exactly \(\mathbb Q(\zeta_d)\). Thus (16),
including the constants, is an all-degree seed theorem rather than a
pattern inferred from computations.

## 4. Three simple branch points in every sufficiently large index

**Lemma 3.** For \(j=2,3,4\) and \(n\ge j+1\), the polynomial
\(C_n(Y;-1/j)\) has exactly one double root, at \(Y=1\), and all
other roots are simple and lie in \((0,1)\). Its discriminant as a
function of \(r\) has a simple zero at \(r=-1/j\).

**Proof.** The starting cases are exact identities:
\[
 \begin{split}
 C_3(Y;-1/2)&=(1-Y)^2,\\
 C_4(Y;-1/3)&=(1-Y)^2(1-5Y/3),\\
 C_5(Y;-1/4)&=(1-Y)^2(33Y^2-36Y+8)/8.
 \end{split}
 \tag{17}
\]
The two roots in the last quotient are
\((18\pm2\sqrt{15})/33\), both in \((0,1)\).
Writing \(C_n=(1-Y)^2D_n\) at the fixed order \(r=-1/j\) gives
\[
 D_{n+1}=(1-(n/j+2)Y)D_n+Y(1-Y)D_n'.
 \tag{18}
\]
If \(D_n\) has \(m\) simple roots in \((0,1)\) and constant term
one, the values of (18) at these roots alternate in sign. Its value
at zero is one, and
\[
 D_{n+1}(1)=-(1+n/j)D_n(1)\ne0.
 \tag{19}
\]
There is therefore one new root in the interval before the first old
root, one in each old gap, and one after the last old root but before
one. Its degree is exactly \(m+1\), since the leading multiplier is
\(-(n/j+m+2)\ne0\). These roots are all simple and exhaust the
degree. The constant case starts the same induction directly. Thus
the double root at one stays exactly double and all other roots are
simple.

By (12), \(C_n(1;r)\) has a simple zero at \(r=-1/j\). Near the
unique double root, the local equation consequently has a nonzero
quadratic coefficient in \(Y-1\) and a nonzero linear coefficient in
\(r+1/j\). Its two local roots separate to order \((r+1/j)^{1/2}\),
while all other roots are unramified. Thus inertia is one transposition
and the discriminant has valuation one. \(\square\)

For \(n\ge5\), these are three distinct negative parameter points.
None is a zero or pole of the spectral norm
\[
 N_n(r)=\prod_{i=1}^D y_i=(-1)^D/\ell_n(r).
 \tag{20}
\]

At the remaining index \(n=4\), direct application of the cubic
discriminant formula gives
\[
 \operatorname{disc}_Y C_4(Y;r)
  =4r^2(2r+1)(3r+1)(181r^2-26r-27).
 \tag{21}
\]
The four roots of the last three factors are distinct and are not any
of \(0,1/2,2/3\), the poles of (20). The quadratic discriminant is
\(20224\ne0\); substitution at the two linear roots and three norm
poles checks the remaining disjointness assertions exactly.

## 5. Proof of Theorem A

Consider a nontrivial character (10) of the seed group (16).
If \(e=1\), its sign component ramifies at all three negative points
of Lemma 3 when \(n\ge5\). The rotation component cannot cancel that
ramification, because its defining radical is a power of (20), which
is a unit at these points. Thus every mixed character with \(e=1\)
has at least three branch points. When \(n=4\), the same argument
uses the four simple zeros in (21).

If \(e=0\), then \(a\ne0\pmod d\). Its defining norm character
ramifies at each of the \(D\) simple poles of (20): the local residue
\(-a/d\) is nonintegral. Since \(D\ge3\), this again gives at least
three branch points. We have exhausted all characters, including the
mixed ones. Lemmas 1 and 2 prove that every base change in Theorem A
preserves the full geometric wreath group.

The group is transitive on all \(dD\) roots, which proves geometric
and arithmetic irreducibility. The splitting field contains \(\mu_d\),
by ratios of roots in a single radical fiber. The full upper bound (4)
has order equal to the geometric degree multiplied by \(\varphi(d)\).
The geometric degree and the visible constants attain that bound,
proving the arithmetic group and exact constants in (3).

For the Chebyshev examples, put \(t=(z+z^{-1})/2\). Then
\[
 T_b(t)=(z^b+z^{-b})/2.
 \tag{22}
\]
The right side is fixed by \(z\mapsto\zeta_bz\) and
\(z\mapsto z^{-1}\); their invariant field is generated by it.
Hence the geometric Galois closure is contained in \(\mathbb C(z)\),
and is rational by Lüroth's theorem. Changes of source or target by
Möbius maps preserve this property. This proves (5).

To extend the unshifted Chebyshev assertion to \(n=2,3\), note that
the powered seed at \(n=2\) branches only at \(0,\infty\), and at
\(n=3\) only at \(0,1/2,-1/2,\infty\), by (23). The Chebyshev
normal closure branches only at \(1,-1,\infty\). Their intersection
can therefore ramify only at infinity. A nontrivial characteristic-zero
Galois cover of a rational curve cannot have only one branch point,
by Riemann--Hurwitz. The intersection is trivial, giving the full seed
group. The constants and arithmetic action follow by the same order
comparison. This proves the unshifted Chebyshev assertion at every index.

## 6. The exhaustive cyclic exceptions at index three

One has
\[
 C_3(Y;r)=1+4rY+r(2r-1)Y^2,
 \quad N_3=\frac1{r(2r-1)},\quad
 \operatorname{disc}_Y C_3=4r(2r+1).
 \tag{23}
\]
The seed group is \(W=C_d^2\rtimes S_2\). Put
\(\rho=(y_1y_2)^{1/d}\) and \(\omega=\sqrt{r(2r+1)}\).
Its maximal abelian subextension is generated by \(\rho\) and
\(\omega\). A character has rotation exponent
\(x=a/d\in\mathbb Q/\mathbb Z\) and sign exponent
\(y=e/2\in\{0,1/2\}\). Its local residues at
\(0,1/2,-1/2,\infty\), respectively, are
\[
 -x+y,\qquad -x,\qquad y,\qquad 2x.
 \tag{24}
\]
The sign radical has even valuation at infinity, so contributes zero
there. Nonzero residues are exactly the ramified places.

For \(y=0\), a nonzero \(x\) has support of size at most two only
when \(x=1/2\); its support is then \(\{0,1/2\}\). For
\(y=1/2\), the only such possibilities are \(x=0\), with support
\(\{0,-1/2\}\), and \(x=1/2\), with support
\(\{-1/2,1/2\}\). Every other choice has at least three nonzero
residues. Thus the only cyclic subextensions with two-point support
are precisely the three quadratic characters in Theorem B.

Every nontrivial subextension of a cyclic rational cover ramifies at
both its branch values. The intersection with the seed splitting field
is therefore either trivial or the unique quadratic subfield just
listed; it equals that quadratic field exactly when the pair matches
and \(b\) is even. The rotation and mixed characters additionally
require even \(d\). This proves that the exception list is exhaustive.
In particular a nonrational branch pair never causes a drop here.

For completeness, the rational normal form (6) follows from cyclic
diagonalization. The two branch values are Galois-stable; either both
are rational or they are conjugate quadratic points. Over a rational
branch value the unique totally ramified preimage is rational. A
rational Möbius coordinate sends the two preimages to zero and
infinity. The function \((R-\lambda)/(R-\mu)\) then has divisor
\(b[0]-b[\infty]\), hence is \(\eta z^b\) with rational \(\eta\).

## 7. Arithmetic actions and factorization at index three

Let \(\beta_i^d=y_i\). In the sign row put
\(u=r/(r+1/2)=\eta z^b\). Since
\(\omega^2=2u(r+1/2)^2\), the splitting field contains
\[
 \kappa=\frac{\omega}{(r+1/2)z^{b/2}},\qquad\kappa^2=2\eta,
 \tag{25}
\]
and its automorphism character is \(\chi_S\).

In the norm row put \(u=r/(r-1/2)=\eta z^b\), and
\(B_0=(\beta_1\beta_2)^{d/2}\). Then
\[
 \kappa=2\eta z^{b/2}(r-1/2)B_0,\qquad\kappa^2=2\eta,
 \tag{26}
\]
with character \(\chi_N\). In the mixed row,
\(u=(r+1/2)/(r-1/2)=\eta z^b\), and
\[
 \kappa=B_0\omega/z^{b/2},\qquad\kappa^2=\eta,
 \tag{27}
\]
with character \(\chi_M\). Root choices can be normalized to these
identities, and rational scalar factors do not change the characters.

The quadratic conductor theorem says that
\(\sqrt E\in F_d\) exactly when \(|\Delta|\mid d\), and then
\(\zeta_d\mapsto\zeta_d^u\) acts on it by \((\Delta/u)\). This
gives (9). If the square root is not in \(F_d\), its sign can be
chosen independently. In either case the resulting upper permutation
bound has order equal to \(d^2[K:\mathbb Q]\). The previously proved
geometric degree and the visible constant field (25)--(27) attain this
bound. Thus the arithmetic groups and exact constants follow.

The kernels of \(\chi_N\) and \(\chi_M\) are transitive. Their
rotation subgroups can add one to each of the two coordinates, so are
transitive within a radical fiber, and they contain an element exchanging
the two fibers. The first row fixes the two spectral fibers geometrically.
At \(r=1/2\), outside its branch pair, exactly one spectral root has
a simple pole. The two points of the spectral double cover above this
fiber give one such pole for each spectral root. The cyclic cover is
unramified there. Hence each binomial \(X^d-y_i\) is geometrically
irreducible by a primitive valuation.

The two fibers are exchanged arithmetically exactly when
\(\sqrt{2\eta}\notin\mathbb Q\). If \(2\eta\) is a rational square,
the two irreducible factors are explicitly
\[
 X^d-\frac{-2r+\sqrt{r(2r+1)}}{r(2r-1)},\qquad
 X^d-\frac{-2r-\sqrt{r(2r+1)}}{r(2r-1)},
 \tag{28}
\]
where (25) expresses the displayed square root rationally in \(z\).
This completes the factorization assertions in Theorem B.

For example, \(d=b=2\) and
\[
 R(t)=\frac{t^2+1}{2(t^2-1)}
 \tag{29}
\]
give the mixed row with \(\eta=1\). After clearing denominators,
\[
 (t^2+1)X^4+2(t^4-1)X^2+(t^2-1)^2
 \tag{30}
\]
has regular cyclic group \(C_4\). This example was already known in
the Atlas; the table determines all cyclic covers around it. In the
norm row, \(d=b=2,\eta=2\) gives a regular Klein-four group; with
\(\eta=1\), the geometric group is still Klein four and the arithmetic
group is dihedral of order eight, with constants \(\mathbb Q(\sqrt2)\).

## 8. The indices one and two

Index one gives the unit \(1\). At index two,
\(C_2(X^d;R)=1+RX^d\), so the root equation is
\(X^d=-1/R\). For a cyclic rational cover, unless its branch pair is
\(\{0,\infty\}\), the radicand has a simple zero or pole. The
polynomial is then geometrically irreducible with geometric group
\(C_d\), arithmetic group \(C_d\rtimes(\mathbb Z/d)^*\), and
constants \(F_d\).

For the exceptional pair write \(R=\eta z^b\), put
\(h=\gcd(d,b)\), \(m=d/h\), \(q=b/h\), and
\(\epsilon=-1/\eta\). The roots satisfy
\[
 X^d=\epsilon z^{-b}.
 \tag{31}
\]
Let \(\delta^h=\epsilon\). The geometric group is \(C_m\),
the exact constants are \(F_d(\delta)\), and the arithmetic action
on \(j\in\mathbb Z/d\) is
\[
 j\longmapsto uj+v,\qquad v\equiv J(u)\pmod s,
 \quad s=h/[F_d(\delta):F_d].
 \tag{32}
\]
The complete valuation-and-quadratic-character rule for the degree and
\(J\) is recorded in the [complete rational-radical table](binomial-tree-groups.html#binomial-tree-radical-table);
it is reproduced in their proofs and applies to every rational
\(\epsilon\), including negative fourth-power exceptions. Thus (32)
is an explicitly evaluated action, not an unspecified Kummer rank.

Equivalently, arithmetic irreducibility holds exactly when
\[
 \epsilon\notin\mathbb Q^p\quad\text{for every prime }p\mid h,
 \qquad
 \epsilon\notin-4\mathbb Q^4\quad\text{if }4\mid h.
 \tag{33}
\]
For complete factorization, let \(A_\nu(Z)\) be the irreducible factors
of \(Z^h-\epsilon\), or equivalently the root orbits of the explicit
constant action in (32). The factors in \(X\), up to nonzero rational
functions, are
\[
 A_\nu(z^qX^m).
 \tag{34}
\]
If \(A_\nu(\theta)=0\), then \(X^m=\theta z^{-q}\) has degree
\(m\) over \(\mathbb Q(\theta)(z)\), since \(\gcd(m,q)=1\).
Also a root recovers \(\theta=z^qX^m\). Taking degrees proves that
each factor (34) is irreducible. This proves (33) by the classical
Vahlen--Capelli criterion for \(Z^h-\epsilon\), and completes every
index under cyclic rational covers.

## 9. Scope, sources and checks

Theorem A determines every parameter in its stated infinite family.
It does not classify arbitrary rational maps whose geometric Galois
closures have positive genus, and it does not classify every fixed
numerical order. Theorem B completely classifies cyclic rational covers
at the remaining nonlinear index; noncyclic index-three covers have a
different scope. In particular the generic \(S_D\) seed and the single
example (30) are prior Atlas results, not additional claims of this note.

1. J. Haglund and M. Visontai, *Stable multivariate Eulerian polynomials
   and generalized Stirling permutations*, European Journal of
   Combinatorics **33** (2012), 477--487, Section 3.2 and equation (19),
   DOI <https://doi.org/10.1016/j.ejc.2011.10.007>.
   Inspected full text:
   <https://sites.math.washington.edu/~billey/classes/561.fall.2021/past.articles/haglund.vis.2012.pdf>.
   This is the source of the combinatorial family, with its terminal
   descent convention explicitly adjusted in (1).
2. J. S. Milne, *Fields and Galois Theory*, version 5.10 (2022),
   Kummer theory in Section 5 and Lüroth's theorem in Section 9:
   <https://www.jmilne.org/math/CourseNotes/FT.pdf>.
   These are the field-theoretic inputs to Lemma 1 and (16).
3. B. Conrad, *Quadratic characters associated to quadratic fields*,
   Lemma 1.1 and Theorems 3.3--3.4:
   <https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf>.
   This supplies the exact conductor and character rule in (8)--(9).
4. The Atlas, *Higher-order Eulerian polynomials with simultaneous
   powers*, and its linked independent-order proof:
   <https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/higher-eulerian-native-power-groups.html>.
   The seed and its prior cyclic quartic example are reused with the
   all-degree proof ingredients reproduced in Section 3.
5. B. Koley and A. S. Reddy, *Irreducibility of* \(x^n-a\),
   arXiv:2006.03787v1, Theorem 1:
   <https://arxiv.org/pdf/2006.03787v1>.
   This records the classical Vahlen--Capelli theorem used in (33).

The companion exact checker verifies the recurrence identities, the
cubic discriminant and its coprimality assertions, the three starting
interlacing cases, the residue classification, and the displayed low-index
examples. These finite identities support specified steps of the proofs;
the all-index conclusions follow from the inductions and field arguments
above, not from a finite group computation.
