# Every cubic quadratic-seed Stern residual, under every input power

## 1. Scope and explicit answer {#stern-cubic-all-powers-theorem}

Let \(p\ge3\) be prime, \(1\le c\le p-2\), and
\[
 Q_{p,c}(X)=pX^3+(2p-c)X^2+(p+2-c)X+1.
 \tag{1}
\]
This is exactly the degree-three slice \(m=2\) of the atlas's
quadratic-seed Stern family. This theorem covers **every** allowed
\(p,c\) and every positive input power. It makes no claim that the
higher-degree slices have now been completed.

For the group formulas it is convenient to use the reciprocal
\[
 f(Y)=Y^3+aY^2+bY+p,\qquad a=p+2-c,\quad b=2p-c,\quad \nu=-p.
 \tag{2}
\]
The polynomials \(Q_{p,c}(X^u)\) and \(f(X^u)\) have the same
splitting field, via inversion of roots. Put
\[
 v=c(p-c),\qquad
 \Delta=v^2+(10p-4)v-4p^3+13p^2-32p.                 \tag{3}
\]
The integer \(\Delta\) is nonzero, odd, and congruent to one modulo
four. Let \(\mathcal E\) be the following explicitly specified set:
\[
 (p,c)\in\mathcal E
 \quad\Longleftrightarrow\quad
 p=t^2+1\text{ is prime and }c=(t-1)^2
 \text{ for an even integer }t\ge2.                 \tag{4}
\]

For maximum usefulness allow a cyclotomic companion: fix positive
integers \(u\mid M\), and determine the splitting field of
\(f(X^u)\) together with \(\mu_M\). For the polynomial alone take
\(M=u\). Write \(U_M=(\mathbb Z/M\mathbb Z)^\times\).
For a rational nonsquare \(w\), write \(d(w)\) for the fundamental
discriminant of \(\mathbb Q(\sqrt w)\), and \(\chi_{d(w)}\) for its
Kronecker character. Thus this notation requires only squarefree
factorization, not a number-field calculation.

### The noncyclic case

Suppose \(\Delta\) is not an integer square. Set
\[
 d_0=d(\Delta),\qquad q=d(\nu),\qquad q'=d(\nu\Delta),
 \qquad c_0=\begin{cases}2,&|d_0|\mid M,\\1,&\text{otherwise}.
 \end{cases}
\]
In this family \(\nu\Delta\) is never a rational square, as proved
below. Define
\[
 B=\{(\sigma,h)\in S_3\times U_M:
       \operatorname{sgn}\sigma=\chi_{d_0}(h)
       \text{ if }c_0=2\}.                           \tag{5}
\]
Let \(\eta=1\) if \(|q|\mid M\) or \(|q'|\mid M\), and let
\(\eta=0\) otherwise. When \(\eta=1\), put
\[
 \rho(\sigma,h)=
 \begin{cases}
 \chi_q(h),&|q|\mid M,\\
 \operatorname{sgn}\sigma\,\chi_{q'}(h),&|q|\nmid M,
                       \ |q'|\mid M.
 \end{cases}                                         \tag{6}
\]
The two expressions agree whenever both apply. Put \(\kappa=2\)
if \(u\) is even and \(\eta=1\); otherwise put \(\kappa=1\).

If \((p,c)\notin\mathcal E\), the answer is
\[
 \boxed{\mathcal G=
 \{(e,\sigma,h)\in(\mathbb Z/u)^3\rtimes B:
 (-1)^{e_1+e_2+e_3}=\rho(\sigma,h)
 \text{ when }\kappa=2\}.}                          \tag{7}
\]
Its order is \(6\varphi(M)u^3/(c_0\kappa)\).

If \((p,c)\in\mathcal E\), the answer is the subgroup of the same
ambient group specified by
\[
 \boxed{e_1\equiv e_2\equiv e_3\pmod2
       \quad\text{when }2\mid u,}                   \tag{8}
\]
together, when \(\kappa=2\), with
\[
 \boxed{(-1)^{e_1}=\rho(\sigma,h).}                  \tag{9}
\]
When \(u\) is odd, neither (8) nor (9) imposes a condition. Its order is
\[
 \frac{6\varphi(M)u^3}{c_0\kappa\gcd(2,u)^2}.       \tag{10}
\]

### The cyclic case

Suppose \(\Delta=k^2\) for a positive integer \(k\). Section 5 gives
an explicit arithmetic construction of a conductor \(F\) and a cubic
Dirichlet character \(\chi_F:U_F\to C_3\) from \(a,b,p,k\). It uses
only factorization in the Euclidean ring \(\mathbb Z[\zeta_3]\), a
congruence modulo \((1-\zeta_3)^3\), and finite cubic-residue symbols.
In particular \(F\) is not left as an unevaluated field conductor.
Set
\[
 c_0=\begin{cases}3,&F\mid M,\\1,&\text{otherwise},\end{cases}
 \quad B=\{(\sigma,h)\in C_3\times U_M:
          \sigma=\chi_F(h)\text{ if }F\mid M\}.     \tag{11}
\]
Let \(q=d(-p)\), set \(\eta=[|q|\mid M]\), and let \(\kappa=2\)
if \(2\mid u\) and \(\eta=1\), or \(\kappa=1\) otherwise.
Then
\[
 \boxed{\mathcal G=
 \{(e,\sigma,h)\in(\mathbb Z/u)^3\rtimes B:
 (-1)^{e_1+e_2+e_3}=\chi_q(h)
 \text{ when }\kappa=2\},}                          \tag{12}
\]
of order \(3\varphi(M)u^3/(c_0\kappa)\).

In all formulas \(B\) acts on exponent vectors by permutation and
multiplication by \(h\). With \(\beta_i^u=\alpha_i\), the faithful
root action is
\[
 \beta_i\zeta_u^j\longmapsto
 \beta_{\sigma(i)}\zeta_u^{hj+e_{\sigma(i)}},\qquad
 \zeta_M\longmapsto\zeta_M^h.                       \tag{13}
\]
All displayed group elements occur. Every \(Q_{p,c}(X^u)\) and
\(f(X^u)\) is irreducible over \(\mathbb Q\).

## 2. Irreducibility and local facts {#stern-cubic-irreducibility-local}

For completeness, here is the unit-circle argument inherited from the
atlas, specialized to this slice. Put
\[
 A(X)=pX^2+pX+2,\quad
 D(X)=cX^3+pX^2+(p+1-c)X+1.
\]
All roots of \(A\) are strictly inside the unit disk. If they are
nonreal, their common modulus is \(\sqrt{2/p}<1\); if they are
real, they are negative and sum to minus one, so both lie between
minus one and zero. Also \(X^2A-D=(X-1)Q_{p,c}\).
For \(|z|=1\), with \(y=z+z^{-1}\),
\[
 |A(z)|^2-|D(z)|^2=(2-y)
 \{c(y+2)^2-[c^2-(p-1)c+p](y+2)+1\}.               \tag{14}
\]
For \(c=1\) the braced term is \((y+1)^2\). For \(c\ge2\),
convexity gives \(c^2-(p-1)c+p\le2\), and the braced quadratic is
strictly positive for \(y+2\ge0\): if
\(c^2-(p-1)c+p\le0\) this is immediate, and otherwise its discriminant is
at most \(4-4c<0\). Rouché applied to \(X^2A-rD\), \(0\le r<1\),
and then continuity place all roots of \(X^2A-D\) in the closed
disk. The only boundary root is \(1\): the extra possible primitive
cube roots when \(c=1\) do not solve \(X^2A=D\). The root at one is
simple because its derivative is \(4p+3-2c>0\).
Thus every root of \(Q_{p,c}\) has modulus strictly less than one.

In any factorization over \(\mathbb Z\), the prime leading
coefficient leaves a monic nonconstant factor unless the polynomial is
irreducible. But such a factor would have a nonzero integer constant
term of absolute value less than one. Hence \(Q_{p,c}\), and therefore
\(f\), is irreducible. The same argument applies after any input
power. Alternatively, if \(\beta^u=\alpha\), the norm identity
\[
 \bigl(N_{\mathbb Q(\beta)/\mathbb Q}\beta\bigr)^u
    =(-p)^{[\mathbb Q(\beta):\mathbb Q(\alpha)]}
\]
forces the latter degree to be \(u\) by taking the \(p\)-adic
valuation. This proves strong irreducibility independently of the
group computations.

The usual cubic discriminant is (3). Since \(v\) is even, (3) is
odd and \(1\pmod4\). Irreducibility implies \(\Delta\ne0\), and the
seed group is \(C_3\) or \(S_3\) according as \(\Delta\) is or is not
a square.

Modulo \(p\) one has
\[
 \Delta\equiv c^2(c^2+4)\pmod p.                    \tag{15}
\]
If \(p\nmid c^2+4\), the splitting field \(L\) is unramified at
\(p\). At a suitable prime of \(L\), root valuations are
\((1,0,0)\), and conjugation gives every coordinate position.

If \(p\mid c^2+4\), then \(p\equiv1\pmod4\) and \(p\ge5\).
Write \(c^2+4=pk\), and \(t=c-k\). Then
\[
 v=4+pt,\qquad
 \Delta=p\{4t+8+p(t^2+10t+13-4p)\}.               \tag{16}
\]
Here \(0\le t<p/4\), so \(0<t+2<p\); consequently
\(v_p(\Delta)=1\). The zero root modulo \(p\) is simple, while the
two unit roots coincide:
\[
 f(Y)\equiv Y\bigl(Y-(c-2)/2\bigr)^2\pmod p.
\]
The local splitting field has tame inertia of order two, so normalized
root valuations in \(L\) are \((2,0,0)\), in all conjugate positions.
Thus the three root classes are independent modulo every odd prime in
all cases. The bad-prime case is necessarily noncyclic.

Finally \(\nu=-p\) is never square in a noncyclic seed field \(L\).
At a good \(p\), this follows from ramification at \(p\). At a bad
\(p\), the quadratic field \(\mathbb Q(\sqrt{-p})\) ramifies at two,
whereas the odd polynomial discriminant makes \(L\) unramified at two.

## 3. The complete square-class exception {#stern-cubic-square-exception}

Suppose the seed group is \(S_3\). The square-relation space in
\(\mathbb F_2^3\) is stable under all coordinate permutations.
The permutation module is the direct sum of the all-ones line and the
irreducible two-dimensional augmentation module. Since \(\nu\) is
not square, the relation space is either zero or precisely that
augmentation module. In the latter case all root square classes equal
\(\nu\).

Let \(K=\mathbb Q(\alpha_1)\). Since \(L=K(\sqrt\Delta)\), the
fact that \(\alpha_1/\nu\) is square in \(L\) implies it is either a
square in \(K\), or \(\Delta\) times a square in \(K\). The latter
is impossible on taking \(K/\mathbb Q\) norms: the norm of
\(\alpha_1/\nu\) is the square \(1/\nu^2\), whereas the other norm
has nonsquare class \(\Delta\). Thus it is square in \(K\).

Put \(\delta=\sqrt{-p}\). Taking conjugates of a square root in
\(K\) yields a cubic factor of \(f(X^2)\) over \(\mathbb Q(\delta)\)
of the form
\[
 X^3+\delta rX^2+sX-\delta,\qquad r,s\in\mathbb Z.
\]
Indeed its roots are integral, its first coefficient is a trace-zero
quadratic integer, its second is a rational integer, and signs can be
chosen to give the displayed constant. In fact this relation case
can occur only at a bad prime, where \(p\equiv1\pmod4\), so
\(\mathcal O_{\mathbb Q(\delta)}=\mathbb Z[\delta]\); the
integrality of \(r\) is immediate. Multiplication by its quadratic
conjugate gives
\[
 a=2s+pr^2,\qquad b=s^2-2pr.                        \tag{17}
\]
Since \(b<2p\), the second equation excludes \(r\le-1\).
For \(r\ge2\),
\[
 a\ge pr^2-2\sqrt{2p(r+1)}
   \ge4p-2\sqrt{6p}>p+1\ge a
\]
for \(p\ge5\), a contradiction. The middle bound follows from
\(2(r+1)\le3r^2/2\) and monotonicity in \(r\ge2\).
The prime three was already a good-prime case.
If \(r=1\), eliminating \(s\) in (17) gives
\(c^2+4=16p\), impossible modulo sixteen. If \(r=0\), then
\(s=a/2>0\), and (17) gives
\[
 p=(s-1)^2+1,\qquad c=(s-2)^2.
\]
These are exactly (4), with \(t=s-1\).

Conversely, for (4), put \(s=t+1\). Then
\[
 f(Y)=Y(Y+s)^2+p,\qquad
 \alpha_i=\frac{-p}{(\alpha_i+s)^2}.                \tag{18}
\]
The augmentation relation space therefore really occurs. Also
\(c^2+4\equiv0\pmod p\), so (16) shows that all these seeds have
group \(S_3\). This proves that (4) is the complete exception, with
no unresolved square-class criterion.

## 4. Kummer descent and the full arithmetic action {#stern-cubic-kummer-action}

We record precisely the prime-norm method needed here. Let \(z_1,z_2,z_3\)
be conjugate algebraic integers with product \(\nu=-p\), splitting
field \(L\), and seed group \(S_3\) or \(C_3\). Assume their classes
are independent in \(L^\times/L^{\times\ell}\) for every prime
\(\ell\). Put \(C=\mathbb Q(\zeta_M)\), \(E=LC\), with \(u\mid M\).

For \(S_3\), the maximal abelian subfield of \(L\) is
\(\mathbb Q(\sqrt\Delta)\). Its intersection with \(C\) gives (5).
The commutator of \(\operatorname{Gal}(E/\mathbb Q)\) is \(C_3\),
so its maximal abelian subfield is \(C\mathbb Q(\sqrt\Delta)\).
The quadratic fields there are those in \(C\) and their products
with \(\mathbb Q(\sqrt\Delta)\). The quadratic conductor criterion
therefore proves exactly the test defining \(\eta\) and character (6).
For a cyclic seed, \(L\cap C=L\) if its conductor divides \(M\),
and \(L\cap C=\mathbb Q\) otherwise, proving (11). Every quadratic
field in \(LC\) already lies in \(C\), since \([LC:C]\) is odd.

There are no odd-prime relations over \(E\). For a cyclic seed,
\(E/\mathbb Q\) is abelian and \(L\) is totally real. If a real
\(a\in L\) has an odd-prime root in \(E\), choose its unique real
root \(\beta\). Central complex conjugation makes every conjugate
of \(\beta\) real. Thus \(\operatorname{Gal}(E/L)\) fixes
\(\beta\), because only one root of \(X^\ell-a\) is real. Hence
\(\beta\in L\), where the assumed independence applies.

For a noncyclic seed, first suppose \(\zeta_\ell\notin L\).
If \(a\) is not an \(\ell\)-th power in \(L\), then
\(X^\ell-a\) is irreducible: the constant coefficient of a proper
degree-\(r\) factor would give \(b^\ell=a^r\), and Bezout with
\(r,\ell\) makes \(a\) an \(\ell\)-th power. Such a radical cannot
lie in the abelian extension \(E/L\), since its degree-\(\ell\)
root field would then be normal and contain \(\zeta_\ell\), whose
nontrivial degree over \(L\) divides \(\ell-1\).
The only remaining case is \(\ell=3\) and
\(\mathbb Q(\sqrt\Delta)=\mathbb Q(\sqrt{-3})\).
Then \(T=L(z_1^{1/3},z_2^{1/3},z_3^{1/3})\) has group
\(\mathbb F_3^3\) over \(L\), with conjugation action
\(\operatorname{sgn}(\sigma)P_\sigma\). But
\(\operatorname{Gal}(E/L)\) is central in
\(\operatorname{Gal}(E/\mathbb Q)\), so the quotient corresponding
to \(T\cap E\) must have trivial conjugation action. A transposition
fixing coordinate \(i\) acts on that coordinate by minus one, so
all coinvariants vanish. Hence \(T\cap E=L\).

For square roots the same argument uses the permutation module
\(\mathbb F_2^3\). Its coinvariants under either transitive seed
group form the one-dimensional sum quotient. Thus the only possible
square relation over \(E\) is the norm relation, occurring exactly
when \(\sqrt\nu\in E\), as explicitly evaluated above.

For odd prime powers, reduce a relation modulo \(\ell\), divide
all exponents by \(\ell\), and absorb the resulting root of unity
using \(\mu_{\ell^j}\subset E\); iteration proves independence.
For \(2^j\), subtract any permutation conjugate of a relation
vector. Its coordinate sum is zero, whereas its reduction modulo two
must be a constant vector. Since three is odd that vector is zero.
Keep the original integer difference with coordinate sum exactly
zero; every division by two preserves that exact zero sum.
Divide by two and iterate, absorbing roots of unity at every stage.
The original relation vector is therefore constant modulo \(2^j\),
so all its possible relations come from the rational norm \(\nu\).

The number \(-p\) cannot be a fourth power in \(E\) when
\(\mu_4\subset E\). Otherwise \(E\) contains the splitting field
of \(X^4+p\), whose group is dihedral of order eight: Eisenstein
gives irreducibility, its two distinct quadratic subfields
\(\mathbb Q(\sqrt{-p})\), \(\mathbb Q(\sqrt p)\) exclude a cyclic
quartic group, and its nonsquare discriminant excludes the Klein
group. Such a quotient is impossible, since its commutator is
\(C_2\), while that of \(\operatorname{Gal}(E/\mathbb Q)\) is
\(C_3\) or trivial. Consequently the entire relation module is
\[
 \{0\}\quad(\kappa=1),\qquad
 \{0,(u/2,u/2,u/2)\}\quad(\kappa=2).                \tag{19}
\]
Kummer duality gives a kernel of order \(u^3/\kappa\). When
\(\kappa=2\), normalize the chosen radicals so that their product
raised to \(u/2\) equals the indicated \(\sqrt\nu\). This gives
(7) or (12). Comparing orders proves that every allowed element occurs.

For a nonexceptional Stern seed, Section 2 gives odd-prime
independence and Section 3 gives square independence, so the lemma
applies directly. For an exceptional seed put
\(z_i=\alpha_i+s\), where \(s=t+1\). They are roots of
\(Z^3-sZ^2+p\), again with product \(\nu\). At the prime \(p\),
their valuations in \(L\) are the permutations of \((0,1,1)\).
The resulting matrix has determinant two, giving independence modulo
every odd prime. Modulo two its only possible relation is the
all-ones vector, excluded by the fact that \(\nu\) is not square
in \(L\). Thus the lemma applies to the shifted roots.

Now \(\alpha_i=(z_1z_2z_3)/z_i^2\). Choose \(\gamma_i^u=z_i\)
and \(\beta_i=(\gamma_1\gamma_2\gamma_3)/\gamma_i^2\).
On rotation vectors this applies the integer matrix \(J-2I\), whose
Smith invariants are \(1,2,2\). It is invertible modulo odd \(u\).
For even \(u\), its image consists exactly of triples with common
parity, and its kernel has order four. Every kernel vector has sum
zero modulo \(u\), so the kernel also lies in the norm-restricted
kernel. The image sum equals the original sum. Thus the norm
character becomes exactly (9), with no further condition, and the
fourfold quotient gives (10). The original-root field still contains
the whole seed field and \(\mu_M\); no additional base element is lost.

## 5. Explicit cyclic conductor and character {#stern-cubic-cyclic-conductor}

This supplies the numerical data in (11), including nontrivial
polynomial-index squares. It is a direct application of classical
cubic Kummer and conductor theory, with the local computations given
explicitly.

Assume \(\Delta=k^2>0\), and put
\[
 P=a^2-3b,\qquad Q=2a^3-9ab+27p.
\]
The positive cubic discriminant gives three distinct real roots,
so \(P>0\) (it is half the sum of their squared pairwise
differences). Also
\[
 4P^3=Q^2+27k^2.                                    \tag{20}
\]
Let \(\omega=\zeta_3\), \(\lambda=1-\omega\), and
\(\mathcal O=\mathbb Z[\omega]\). Use
\(\sqrt{-3}=1+2\omega\), and form
\[
 R=\frac{-Q+3k\sqrt{-3}}2
   =\frac{-Q+3k}{2}+3k\omega\in\mathcal O,
 \qquad N(R)=P^3.                                   \tag{21}
\]
Here \(Q,k\) are odd. Factor \(R\) in this Euclidean ring and
remove cube powers of prime elements. Record the exact equality
\[
 R=z^3R_0,\qquad R_0=\varepsilon\prod_\pi\pi^{r_\pi},
 \quad r_\pi\in\{0,1,2\},                          \tag{22}
\]
where \(\varepsilon\in\{\pm1,\pm\omega,\pm\omega^2\}\).
**Retain this unit.** Dropping it changes the conductor test and
character. Any consistent prime associates may be used; their choices
alter \(R_0\) only by an actual cube.

Because \(N(R)\) is a cube, the prime \(\lambda\) and all inert
rational primes have exponents divisible by three and disappear from
\(R_0\). At a split rational prime the two residual exponents are
\((0,0),(1,2)\), or \((2,1)\). Let \(R_{\rm tame}\) be the product
of rational primes with either of the latter pairs; all are
\(1\pmod3\). Set
\[
 \epsilon_3=
 \begin{cases}
 0,&R_0\equiv1\text{ or }-1\pmod{\lambda^3},\\
 1,&\text{otherwise},
 \end{cases}
 \qquad\boxed{F=9^{\epsilon_3}R_{\rm tame}.}          \tag{23}
\]

Here is the exact character. For \(h\in U_F\), choose a positive
integer \(r\equiv h\pmod F\) with \(3\nmid r\), and factor it
over \(\mathbb Z\). Such an \(r\) always exists. For every prime
\(q\mid r\), choose a prime ideal \(\mathfrak q\mid q\) in
\(\mathcal O\) and compute in its finite residue field
\[
 \varepsilon_q\equiv R_0^{(N\mathfrak q-1)/3}
       \pmod{\mathfrak q},\qquad
 \varepsilon_q\in\{1,\omega,\omega^2\}.             \tag{24}
\]
These are unit computations since \(q\nmid F\). Define
\[
 \chi_F(q)=
 \begin{cases}
 \varepsilon_q,&q\equiv1\pmod3,\\
 \varepsilon_q^2,&q\equiv2\pmod3,
 \end{cases}
 \qquad
 \boxed{\chi_F(h)=\prod_{q\mid r}\chi_F(q)^{v_q(r)}.}\tag{25}
\]
Identify \(\omega\) with the root cycle \((0\ 1\ 2)\) in the
Cardano labeling below. Equations (21)–(25) evaluate the conductor and
character using finite integer and finite-field arithmetic. They do
not require an unresolved class-group, relation-rank, or field-
intersection test. Neither choice of representative nor choice of a
split prime in (24) affects the result.

### Proof

Choose \(\theta^3=R\). Cardano gives the roots
\[
 \alpha_j=\frac{-a+\omega^j\theta+P/(\omega^j\theta)}3,
 \qquad j=0,1,2.                                    \tag{26}
\]
The Fourier resolvent of the roots recovers \(\theta\), and hence
\[
 L(\omega)=\mathbb Q(\omega,R^{1/3})
           =\mathbb Q(\omega,R_0^{1/3}).
\]
Complex conjugation fixes \(L\) and sends \(\theta\) to
\(P/\theta\); it commutes with \(\theta\mapsto\omega\theta\).
Thus the degree-six field is abelian over \(\mathbb Q\), and the
cubic generator acts on (26) by \(j\mapsto j+1\).

Away from three, a valuation not divisible by three forces Kummer
ramification index three. A cube root of a unit, by contrast, has
an integral polynomial with unit derivative, and therefore gives an
unramified algebra. This proves exactly the tame primes in (23).

At three, \(R_0\) is a \(\lambda\)-adic unit. If
\(R_0=b^3(1+A\lambda^3)\), \(b=1\) or \(-1\), put
\(R_0^{1/3}=b(1+\lambda Z)\). The equation becomes
\[
 Z^3+(3/\lambda)Z^2+(3/\lambda^2)Z-A=0.
\]
As \(\lambda^2=-3\omega\), its reduction is
\(Z^3-Z-\bar A\), with derivative minus one. Its splitting field
is therefore unramified. Conversely, if a cube root lies in an
unramified extension of \(\mathbb Q_3(\omega)\), its residue is
\(1\) or \(-1\), since cubing is an automorphism of the residue
field \(\mathbb F_{3^f}\): its cube is \(1\) or \(-1\) in
\(\mathbb F_3\), whose unique cube root in \(\mathbb F_{3^f}\)
is that same \(1\) or \(-1\). Writing the root as
\(b(1+\lambda Z)\) then forces
\(R_0\equiv b^3\pmod{\lambda^3}\). Thus (23) exactly detects
ramification at three.

Kronecker–Weber identifies a cyclic cubic field with a primitive
order-three Dirichlet character. At a ramified prime \(q\ne3\),
the conductor exponent is one. At three, every order-three character
of \((\mathbb Z/3^e)^\times\) factors through modulus nine, and
a nontrivial one has conductor nine. These elementary unit-group
facts prove that the local calculation gives exactly (23), not
merely a modulus containing the conductor.

The arithmetic Frobenius at \(\mathfrak q\) multiplies
\(R_0^{1/3}\) by (24). If \(q\equiv1\pmod3\), the residue degree
in \(\mathbb Q(\omega)\) is one. If \(q\equiv2\pmod3\), it is
two, so this Frobenius is the square of rational Frobenius, requiring
the inverse exponent \(2^{-1}=2\pmod3\). This proves (25).
For a split prime, the two Frobenius elements are conjugate in
\(\operatorname{Gal}(L(\omega)/\mathbb Q)\). That group is
abelian, as proved above, so the two multipliers in (24) agree as
global elements of \(\{1,\omega,\omega^2\}\).
The abelian Artin map proves the asserted independence of choices
and identifies this character with restriction from
\(\mathbb Q(\zeta_F)\) to \(L\).

## 6. Examples and diagnostic scope {#stern-cubic-examples}

The cyclic cases already show why the conductor calculation matters.
The following values are obtained from (21)–(25); the index is
\(\sqrt\Delta/F\), since the field discriminant of a cyclic cubic
field is the square of its conductor.

| \(p,c\) | \(\Delta\) | Exact conductor \(F\) | Polynomial index |
|---|---:|---:|---:|
| \(13,6\) | \(7^2\) | 7 | 1 |
| \(17,7\) | \(9^2\) | 9 | 1 |
| \(29,11\) | \(91^2\) | 7 | 13 |
| \(37,15\) | \(209^2\) | 19 | 11 |
| \(41,14\) | \(203^2\) | 7 | 29 |
| \(53,22\) | \(513^2\) | 9 | 57 |

For \((p,c)=(17,7)\), cube reduction gives the unit
\(R_0=-\omega\). Its nontrivial unit is the entire source of the
factor nine in the conductor. Discarding the unit would give the
wrong answer, even in this small example.

The first exceptional noncyclic seed is
\[
 f(Y)=Y^3+6Y^2+9Y+5=Y(Y+3)^2+5.
\]
Its square-input polynomial is irreducible of degree six, with
group \(C_2\times S_3\), of order twelve. A nonexceptional
noncyclic cubic seed at input power two has the full group
\(C_2^3\rtimes S_3\), of order forty-eight. A cyclic seed at
input power two has \(C_2^3\rtimes C_3\), of order twenty-four.
At general powers the quadratic and cubic conductor conditions in
the theorem supply all further changes, including the arithmetic
coupling to roots of unity.

The supplied exact diagnostic script checks all 5,724 allowed
\((p,c)\) with \(p<250\), including all 47 bad-prime instances,
all 26 cyclic instances, and five square-class exceptions in that
range. It checks cube-removal identities in \(\mathbb Z[\omega]\),
708 character-period comparisons, 510 independent factorization-
type comparisons with Frobenius, and the exceptional image matrix
for powers one through twenty-four. Seven independent sextic Galois
computations give the predicted orders twelve, twenty-four and
forty-eight. These are finite diagnostics of
the formulas; the preceding proof is uniform and does not infer a
theorem from these samples. The special condition that \(t^2+1\)
is prime is used exactly as written; no infinitude assertion for
such primes is needed or made.

## 7. Sources and exact provenance {#stern-cubic-sources}

The new atlas conclusion here is the full all-power arithmetic
classification of the cubic slice (1), including its complete
square-class exception and every cyclic cubic conductor. The
irreducibility theorem for the whole quadratic-seed family is an
existing atlas result; its proof is reproduced in Section 2 for this
slice. No conclusion for the unresolved higher-degree slices is
asserted.

The Kummer descent is a specialized extension of the existing atlas
`odd_prime_norm_kummer` argument: the good-prime hypothesis is
replaced by the exhaustive square-class calculation in Section 3,
and the cyclic cubic case is treated explicitly. Section 5 is an
explicit use of classical Cardano, Kummer, Frobenius, and conductor
theory. No historical priority is claimed for these methods or for
the resulting specialization.

Primary and author sources:

* J. S. Milne, *Class Field Theory*, version 4.03 (2020),
  [author PDF](https://www.jmilne.org/math/CourseNotes/CFT.pdf).
  Theorem I.4.16 proves Kronecker–Weber; Chapter V, Section 1
  gives arithmetic Frobenius and its residue-degree tower rule;
  the Kummer-theory appendix gives the degree/radical duality.
  These supply the standard field-theoretic inputs of Sections 4–5.
* Alan K. Silvester, Blair K. Spearman, and Kenneth S. Williams,
  *Cyclic Cubic Fields of Given Conductor and Given Index*,
  Canadian Mathematical Bulletin **49** (2006), 472–480,
  [author PDF](https://people.math.carleton.ca/~williams/papers/pdf/292.pdf),
  [publisher DOI](https://doi.org/10.4153/CMB-2006-046-1).
  The introduction records the cyclic cubic conductor shape
  \(9^\epsilon\prod_{q\equiv1\ (3)}q\) and field discriminant
  \(F^2\). This confirms the conductor/index distinction used
  above; the paper's counting results are not needed here.
* Brian Conrad, *Quadratic characters associated to quadratic
  fields*, [author note](https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf).
  Lemma 1.1 and Theorems 3.3–3.4 supply the fundamental-discriminant
  conductor criterion and the quadratic restriction characters
  used in (5)–(12).
* Maciej Ulas and Oliwia Ulas, *On certain arithmetic properties
  of Stern polynomials*,
  [author preprint](https://arxiv.org/abs/1102.5109).
  This is background for the ordinary Stern recurrence; it is not
  cited as a source for the new complete Galois classification of
  the atlas's extended quadratic-seed family.




