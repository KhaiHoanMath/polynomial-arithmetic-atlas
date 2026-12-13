# The ordinary Stern offset-eleven family: exact seed and all-power actions

**Research note, 13 December 2026.** The result below concerns the complete
unbounded offset-eleven sequence. It does not determine the larger prime-leading
three-parameter family in the Atlas. The alternating/symmetric choice is decided
by one explicit integer square test; no seed splitting field is an input.

## 1. Statement

Let
\[
 A_n(X)=3X^n+5\sum_{j=2}^{n-1}X^j+4X+1,\qquad n\ge2,
 \quad \delta=[2\mid n],\quad D=n-\delta,
\]
and put
\[
 R_n(X)=\frac{A_n(X)}{(X+1)^\delta},
 \qquad f_n(Y)=Y^D R_n(1/Y),
 \qquad \Delta_n=\operatorname{disc}(f_n).
\]
The sum in the definition of \(A_2\) is empty. Thus \(D\) is odd,
\(f_n\) is monic, and \(f_n(0)=3\).

**Theorem 1 (seed groups).** For every \(n\ge2\), \(R_n\) is irreducible,
and its exact group, equivalently the group of \(f_n\), is
\[
 G_n=\begin{cases}
 A_D,&\Delta_n\text{ is an integer square},\\
 S_D,&\Delta_n\text{ is not an integer square}.
 \end{cases}                                      \tag{1}
\]
At \(D=1\) this means the trivial group. The discriminant never vanishes.
It can be evaluated with a cubic resultant, without factoring a polynomial
over a number field. Set
\[
 \begin{aligned}
 J_n(Y)&=Y^{n+1}+3Y^n+Y^{n-1}-2Y-3,\\
 C_n(Y)&=2nY^3+(9n-3)Y^2+(11n-4)Y+3(n-1).
 \end{aligned}
\]
Then
\[
 \boxed{\displaystyle
 \Delta_n=
 \frac{(-1)^{n(n+1)/2}4^\delta
       \operatorname{Res}(C_n,J_n)}
 {15(5n-2)^2(n+2)^{2\delta}}.}                     \tag{2}
\]
The displayed quotient is an integer. Formula (1) therefore returns one named
group for every input \(n\), including the two odd residue classes not settled
by the simple congruences in Section 8.

For the full root action after a power substitution, let \(u,M\ge1\) with
\(u\mid M\). If \(\Delta_n\) is nonsquare, write \(d_n\) for the fundamental
discriminant of \(\mathbb Q(\sqrt{\Delta_n})\). Define
\[
 c=\begin{cases}2,&\Delta_n\text{ nonsquare and }|d_n|\mid M,\\1,&\text{otherwise},\end{cases}
 \qquad
 \kappa=\begin{cases}2,&2\mid u\text{ and }3\mid M,\\1,&\text{otherwise}.\end{cases}
\]
Let \(V=(\mathbb Z/u\mathbb Z)^D\), \(U_M=(\mathbb Z/M\mathbb Z)^\times\).
For \(c=2\), let \(\chi_{d_n}(h)=(d_n/h)\) be the quadratic character.
For \(3\mid M\), let \(\chi_{-3}(h)=1\) for \(h\equiv1\pmod3\) and
\(-1\) for \(h\equiv-1\pmod3\).

**Theorem 2 (all powers, with an optional cyclotomic companion).** The splitting
field of \(f_n(X^u)(X^M-1)\) has group exactly
\[
 \boxed{\displaystyle
 \Gamma_{n,u,M}=
 \left\{(e,\sigma,h)\in V\rtimes(G_n\times U_M):
 \begin{array}{ll}
 \operatorname{sgn}\sigma=\chi_{d_n}(h),&c=2,\\
 (-1)^{\sum_i e_i}=\chi_{-3}(h),&\kappa=2
 \end{array}\right\}.}                            \tag{3}
\]
Omit a condition when its indicated hypothesis does not hold. The action on
the roots \(\beta_i\zeta_u^j\), where \(\beta_i^u=\alpha_i\) and the
\(\alpha_i\) are the roots of \(f_n\), is
\[
 (i,j)\longmapsto(\sigma(i),hj+e_{\sigma(i)}).
\]
On the \(M\)-th roots of unity it is multiplication by \(h\). With
\((\sigma e)_j=e_{\sigma^{-1}(j)}\), the multiplication law is
\[
 (e,\sigma,h)(e',\tau,k)=(e+h\sigma(e'),\sigma\tau,hk).
\]
In particular,
\[
 |\Gamma_{n,u,M}|=\frac{|G_n|\varphi(M)u^D}{c\kappa}. \tag{4}
\]
This subgroup description specifies the extension, not only its order.

For the residual \(R_n(X^u)\) alone take \(M=u\), and invert the labeled
roots in the displayed action. Its group has Kummer kernel \(V\), except
when \(6\mid u\), when the kernel is the even-sum subgroup of index two.
For the whole polynomial \(A_n(X^u)\), take \(M=u\) for odd \(n\), and
\(M=2u\) for even \(n\); in the latter case also use the action on the odd
powers of \(\zeta_{2u}\), which are the roots of \(X^u+1\).

For the ordinary Stern recurrence
\[
 S_0=0,\quad S_1=1,\quad S_{2j}=XS_j,\quad
 S_{2j+1}=S_j+S_{j+1},
\]
one has
\[
 S_{2^k-11}=A_{k-3}\qquad(k\ge5).
\]
Consequently (3) determines the complete simultaneous action on every
\(S_{2^h(2^k-11)}(X^u)\), for \(h\ge0,k\ge5,u\ge1\): the extra zero is
fixed. The remaining positive-index boundary \(k=4\) is \(S_5=2X+1\).
Its power compositions have the splitting field of \(X^u+2\); their group
is the subgroup of \((\mathbb Z/u)\rtimes U_u\) with the sole condition
\((-1)^e=\chi_{-8}(h)\) when \(8\mid u\), and no condition otherwise.
Its order is \(u\varphi(u)/2\) when \(8\mid u\), and \(u\varphi(u)\)
otherwise. The same elementary radical argument used below proves this
one-root case.

## 2. Root location and strong irreducibility

The identity
\[
 (X-1)A_n(X)=X^n(3X+2)-(X^2+3X+1)                  \tag{5}
\]
gives, for \(z=e^{it}\),
\[
 |3z+2|^2-|z^2+3z+1|^2=4\sin^2t.
\]
For \(0\le\rho<1\), Rouché's theorem applied on the unit circle shows that
\(X^n(3X+2)-\rho(X^2+3X+1)\) has all \(n+1\) roots inside the circle:
the first term has roots zero and \(-2/3\), and the boundary inequality
is strict after multiplication by \(\rho\). Passing to the limit proves
that all roots of (5) lie in the closed disk.

The only possible roots on its boundary are \(1,-1\). The first is simple
because \(A_n(1)=5n-2>0\). Substituting \(-1\) in (5) gives
\((-1)^n(-1)-(-1)=1-(-1)^n\), so \(-1\) occurs precisely for even \(n\).
There the derivative of (5) at \(-1\) is \(n+2\), hence it too is simple.
All roots of \(R_n\) therefore have modulus strictly below one.

The polynomial \(R_n\) has integral coefficients, constant coefficient one,
and leading coefficient three. In any proper factorization over
\(\mathbb Q\), Gauss's lemma gives a nonconstant monic integral factor,
since the leading coefficients multiply to the prime three. Its roots have
modulus below one and its constant coefficient is a nonzero integer, an
impossibility. This proves irreducibility. The same argument applies to
\(R_n(X^u)\) for every \(u\ge1\), because its roots still lie strictly
inside the unit circle and its extreme coefficients are unchanged.

It follows that \(f_n\) is irreducible and all its complex roots have
modulus strictly greater than one. Their product is \(-3\). In particular,
for the absolute values of the roots,
\[
 |\alpha_i|>1,\qquad\prod_i|\alpha_i|=3.           \tag{6}
\]

The Stern identity follows directly from
\[
 S_{2^k-11}=X S_{2^{k-2}-3}+S_{2^{k-1}-5},
\]
using
\(S_{2^j-3}=1+2\sum_{i=1}^{j-2}X^i\) and
\(S_{2^j-5}=1+3\sum_{i=1}^{j-3}X^i+X^{j-2}\).
These formulas follow by induction from the recurrence.

## 3. Every finite inertia group moves at most six roots

Write \(P(Y)=Y^2+3Y+1\). Then
\[
 J_n=(Y-1)(Y+1)^\delta f_n=Y^{n-1}P(Y)-(2Y+3),
\]
and direct differentiation gives
\[
 YP J_n'-\bigl((n-1)P+YP'\bigr)J_n=C_n.           \tag{7}
\]
The coefficients of \(C_n\) have greatest common divisor one. Indeed, an
odd common prime would divide \(2n\), hence \(n\), and would then divide
both 3 and 4, from its other coefficients. The prime 2 cannot divide all
coefficients: \(9n-3\) is odd for even \(n\), while \(11n-4\) is odd
for odd \(n\).

Thus, over every residue field,
\[
 \deg\gcd(\overline J_n,\overline J_n')\le3.        \tag{8}
\]
At a prime of a splitting field, let the classes of roots with equal
reduction have sizes \(m_i\). Because \(J_n\) is monic, every root is
integral, and (8) gives \(\sum_i(m_i-1)\le3\). This inequality also holds
in wild characteristic: the derivative multiplicity at a root is always
at least \(m_i-1\). The total number of roots in nonsingleton classes is
therefore at most six. Inertia preserves each reduction class. Consequently
the union of the supports of every finite inertia group, acting on the
roots of \(f_n\), has size at most six.

Finite inertia groups generate the Galois group: the fixed field of their
normal closure would be unramified over \(\mathbb Q\) at every finite
prime, and Minkowski's discriminant bound forces that field to be
\(\mathbb Q\).

If a nontrivial block system has block size \(b\), some inertia group must
move a block. This moves at least two blocks, hence at least \(2b\) roots.
Therefore \(b\le3\). Since \(D\) is odd, the only possible nontrivial
block size is three.

## 4. Excluding triples uniformly

Suppose \(D=3r\) and a block system of triples exists. Let \(L\) be the
splitting field and let \(M_0\) be the subfield fixed by a triple's setwise
stabilizer. It has degree \(r\). For its triple \(x,y,z\) put
\[
 v=xyz,\qquad w=x+y+z-xyz+3\quad\in\mathcal O_{M_0}.
\]

We first prove
\[
 w\ne0\quad\Longrightarrow\quad
 |\operatorname{disc}(M_0)|\mid|N_{M_0/\mathbb Q}(w)|. \tag{9}
\]
At a rational prime ramifying in \(M_0\), inertia moves two triples.
The support bound in Section 3 is attained, so exactly three distinct
reduction classes of size two occur, each meeting both triples. Every
inertia element preserves these classes and the block system, so its only
possible nonidentity action is the product of the three pair exchanges.
There are no other moved roots. Its action on the \(r\) blocks is one
transposition.

This cannot occur in characteristic two: modulo two, \(C_n\) is \(Y\)
when \(n\) is odd and \(Y^2+1\) when \(n\) is even. It has fewer than
three distinct roots. It cannot occur in characteristic three either:
\(J_n\) has exactly one root reducing to zero (its linear coefficient is
nonzero modulo three), while \(C_n(0)=0\pmod3\); there are at most two
nonzero collision residues. Thus the block inertia is tame.

At any other such prime, the three paired residues are exactly the roots
of \(C_n\), and its leading coefficient \(2n\) is nonzero. Their first
and third elementary symmetric functions satisfy
\[
 -\frac{9n-3}{2n}-\left(-\frac{3(n-1)}{2n}\right)+3=0.
\]
Thus \(w\) vanishes at a prime of \(M_0\) above the ramified rational
prime. The tame discriminant exponent of \(M_0\) is exactly one, since
inertia acts on its embeddings by a single transposition. This proves (9).

Let \(v_j,w_j\) denote the values over all \(r\) triples, and set
\(t_j=|v_j|\). From (6),
\[
 t_j>1,\qquad\prod_jt_j=3.
\]
For \(a,b,c\ge1\), one has \(a+b+c\le abc+2\), so
\(|w_j|\le2t_j+5\). The elementary inequality
\[
 (2a+5)(2b+5)\le7(2ab+5)\qquad(a,b\ge1)
\]
then gives
\[
 |N(w)|\le11\,7^{r-1}.                             \tag{10}
\]

If \(w=0\), all its conjugates vanish. The coefficient of \(Y^{D-1}\)
in \(f_n\) is 4 for odd \(n\), and 3 for even \(n\). Denote it by \(a\).
Summing the equalities \(x+y+z=v-3\) yields
\(\sum_jv_j=3r-a\). But
\(\sum_j|v_j|\le r-1+\prod_j|v_j|=r+2\).
As \(a\le4\), this is impossible for \(r\ge4\).

For completeness, an unconditional elementary zeta estimate gives, for
every number field of degree \(r\), and every \(s>1\),
\[
 \frac{\log|\operatorname{disc}(M_0)|}{r}
 \ge\log(2\pi)-\psi(s)-\frac{2/s+2/(s-1)}r,         \tag{11}
\]
where \(\psi=\Gamma'/\Gamma\). This is the signature-independent
consequence of the classical Stark bound; see Odlyzko's 1990 survey,
p.120, formulas (1.2) and (1.5). Here is its derivation, including the
zero-sum normalization. Put \(d=|\operatorname{disc}(M_0)|\), and write
\(r=r_1+2r_2\). The completed entire function
\[
 \xi_{M_0}(s)=s(s-1)d^{s/2}
  \bigl(\pi^{-s/2}\Gamma(s/2)\bigr)^{r_1}
  \bigl(2(2\pi)^{-s}\Gamma(s)\bigr)^{r_2}\zeta_{M_0}(s)
\]
has order one and is invariant under \(s\mapsto1-s\). Pair the zeros
\(\rho\) and \(1-\rho\) in its centered Hadamard product, treating any
zero at the center separately. Evenness eliminates the linear exponential
factor. At a real \(s>1\), taking real parts gives
\[
 \frac{\xi'_{M_0}}{\xi_{M_0}}(s)
   =\sum_\rho\Re\frac1{s-\rho}>0.
\]
The real-part series converges, and each summand is positive because
\(0\le\Re\rho\le1<s\). The Euler product gives
\(\zeta'_{M_0}/\zeta_{M_0}<0\). The real gamma contribution per
degree is \(a=-\tfrac12\log\pi+\tfrac12\psi(s/2)\); the complex
contribution per degree is \(b=\tfrac12(-\log(2\pi)+\psi(s))\).
Duplication and the strict increase of \(\psi\) give
\[
 b-a=\tfrac14\bigl(\psi((s+1)/2)-\psi(s/2)\bigr)>0.
\]
Consequently logarithmic differentiation of \(\xi_{M_0}\), followed by
\(r_1a+2r_2b\le rb\), yields (11). This uses no Riemann hypothesis.

Take \(s=5/4\). The identity
\(\psi(5/4)=4-\gamma-\pi/2-3\log2\) gives
\[
 \log(2\pi)-\psi(5/4)-\log7
 =\gamma+\pi/2+\log(16\pi/7)-4>\frac{11}{100}.
\]
Also \(\log(11/7)<46/100\). Thus (11) is strictly larger than the
logarithm per degree of (10) whenever \(r\ge100\), since
\[
 \frac{48/5+46/100}{100}<\frac{11}{100}.
\]
The numerical inequalities are certified by elementary rational bounds:
\(\gamma>57/100\), \(\pi>157/50\),
\(e^{197/100}<7171/1000<16(157/50)/7\), and
\(e^{46/100}>11/7\). For the bound on \(\gamma\), use
\(\gamma>H_{100}-\log101>57/100\). Positive Taylor series with a
geometric tail prove the two exponential comparisons. The accompanying
checker reproduces them exactly with rational arithmetic.

Consequently no triple block system exists for \(r\ge100\).

## 5. Alternating containment and the finite bridge

If \(n>300\), a triple block system would have \(D=3r\) with
\(r\ge101\), contradicting Section 4. Thus \(G_n\) is primitive.
It contains a nonidentity finite inertia element moving at most six roots.
Babai's minimal-degree theorem says that a primitive degree-\(D\) group
not containing \(A_D\) has minimal degree greater than
\((\sqrt D-1)/2\). Since \(D\ge301>169\), this is impossible.

The entire remaining range \(2\le n\le300\) is handled by the finite
certificate `offset11_frobenius.json`, independently regenerated and checked
by `verify_offset11.py`. For \(D=3,5,7\), a squarefree modular factorization
has exactly one factor of degree two and all other factors have odd degree;
an odd power of Frobenius is a transposition. Prime degree gives primitivity.
For every \(D\ge9\), a squarefree modular factorization has a factor of
prime degree \(\ell\) satisfying
\[
 D/2<\ell\le D-3.
\]
The remaining factor degrees are below \(\ell\), so a power of Frobenius
is a single \(\ell\)-cycle. This forces primitivity: both the size and
the number of blocks in a proper block system would be less than \(\ell\).
Jordan's prime-cycle theorem then gives \(A_D\). Every modular witness
uses a rational prime at most **211**. The degree-one case is immediate.

Thus \(A_D\le G_n\le S_D\) in every degree. The usual Vandermonde
criterion now gives (1).

## 6. Uniform squarefree reduction at three

The all-power proof needs more than strong irreducibility. We prove that
\(f_n\) has squarefree reduction modulo three for every \(n\ge2\).

The case \(n=2\) is \(f_2=Y+3\). For \(n\ge3\), the constant and linear
coefficients of \(J_n\) are \(-3,-2\); hence zero is a simple root
modulo three. From (7), every repeated root of \(\overline J_n\) is a
root of \(\overline C_n\), and
\[
 \overline C_n=
 \begin{cases}
 -Y,&n\equiv0\pmod3,\\
 2Y(Y-1)(Y+1),&n\equiv1\pmod3,\\
 Y^3,&n\equiv2\pmod3.
 \end{cases}
\]
For \(n\equiv0,2\), therefore, \(\overline J_n\) is squarefree. For
\(n\equiv1\), a repeated nonzero root can only be \(1\), or \(-1\)
when \(n\) is even. Each has multiplicity at most two because the displayed
cubic has simple roots. Removing the factor \((Y-1)(Y+1)^\delta\) leaves
every root of \(\overline f_n\) simple. This proves
\[
 3\nmid\Delta_n.                                  \tag{12}
\]

The splitting field \(L/\mathbb Q\) is consequently unramified at three.
At a prime of \(L\) above three, exactly one root of \(f_n\) has positive
valuation; its valuation is one, since \(f_n(0)=3\). By transitivity, for
each \(i\) there is a normalized valuation \(v_i\) of \(L\) such that
\[
 v_i(\alpha_i)=1,\qquad v_i(\alpha_j)=0\quad(j\ne i).
                                                               \tag{13}
\]
Thus the root classes are independent modulo every prime power in \(L\).

## 7. Complete Kummer calculation and arithmetic extension

Put \(C=\mathbb Q(\zeta_M)\), \(E=LC\). The maximal abelian subfield
of \(L\) is its discriminant field when \(G_n=S_D\), and is \(\mathbb Q\)
when \(G_n=A_D\) with \(D\ge5\). The only degree-three cases are
\(n=3,4\), with discriminants \(-31,-239\), so both have group \(S_3\).
The degree-one case has \(L=\mathbb Q\).

It follows that \(L\) contains no primitive odd-prime root of unity:
cyclotomic fields of degree at least four cannot lie in its maximal abelian
subfield, and \(\mathbb Q(\sqrt{-3})\) is excluded by (12). Thus
\(L\cap C\) is exactly the quadratic intersection described by \(c\).

### 7.1 Odd-prime relations

If \(A/K\) is abelian Galois, \(\zeta_\ell\notin K\), and
\(b\notin K^{\times\ell}\), for an odd prime \(\ell\), then \(b\)
cannot become an \(\ell\)-th power in \(A\). Indeed \(X^\ell-b\) is
irreducible: a proper factor of degree \(m<\ell\) would have a root
product \(v\in K\) with \(v^\ell=b^m\), and Bezout for \(m,\ell\)
would make \(b\) an \(\ell\)-th power. A root in \(A\) would generate
a normal extension of degree \(\ell\), hence contain \(\zeta_\ell\).
Its degree over \(K\) would divide both \(\ell\) and \(\ell-1\), a
contradiction.

Apply this to \(E/L\), using the valuation witnesses (13) for every
nontrivial root product. There are no nonzero relations modulo any odd
prime \(\ell\) in \(E\). There are likewise none modulo \(\ell^a\)
when \(\mu_{\ell^a}\subset E\): reduce exponents modulo \(\ell\),
divide by \(\ell\), and absorb the resulting root of unity using the
available \(\ell^a\)-th roots of unity; induction finishes the argument.

### 7.2 All quadratic relations, with no sign assumption on the discriminant

Let \(T=L(\sqrt{\alpha_1},\ldots,\sqrt{\alpha_D})\).
By (13), \(N=\operatorname{Gal}(T/L)=\mathbb F_2^D\). Its conjugation
action is the natural permutation action of \(G_n\).

The subgroup \(\operatorname{Gal}(E/L)\) is central in
\(\operatorname{Gal}(E/\mathbb Q)\subset G_n\times U_M\).
Consequently \(\operatorname{Gal}((T\cap E)/L)\) is a quotient of \(N\)
on which \(G_n\) acts trivially. Since \(G_n\) is transitive, the
coinvariants of \(\mathbb F_2^D\) are its one-dimensional sum quotient.
Therefore
\[
 T\cap E\subseteq L(\sqrt{\alpha_1\cdots\alpha_D})
                  =L(\sqrt{-3}).
\]
Equality holds precisely for \(3\mid M\). For that condition the
quadratic field is already in \(C\); otherwise both \(L\) and \(C\)
are unramified at three, so it cannot occur in their compositum. Hence the
square relation space over \(E\) is zero if \(3\nmid M\), and otherwise
is exactly the span of \((1,\ldots,1)\).

### 7.3 Higher powers of two

Suppose \(\prod_i\alpha_i^{a_i}\in E^{\times2^k}\), with
\(2^k\mid u\). Compare this relation with any of its permutation
conjugates. The difference exponent vector \(b\) has coordinate sum zero.
Its reduction modulo two is a relation, hence constant by Section 7.2.
Because \(D\) is odd and the sum is zero, that constant must be zero.
Divide all exponents by two. The resulting root of unity can be absorbed
as a \(2^{k-1}\)-st power, since \(\mu_{2^k}\subset E\). Repeating the
argument shows \(b\equiv0\pmod{2^k}\). Thus every relation vector is
invariant under the transitive group, so it is constant modulo \(2^k\).
It reduces to a relation for the rational norm \(-3\).

The number \(-3\) is not a fourth power in \(E\). Otherwise the normal
extension \(E/\mathbb Q\) would contain the splitting field of
\(X^4+3\), whose group is \(D_4\) of order eight. Indeed the polynomial
is Eisenstein at three. If its quartic root field were normal, it would
contain \(i\) and hence would equal \(\mathbb Q(i,\sqrt{-3})\).
The latter has ramification index two at three, whereas a fourth root of
\(-3\) has three-adic valuation \(1/4\). Thus the root field is not
normal, and its splitting field has degree eight. But the commutator
subgroup of \(\operatorname{Gal}(E/\mathbb Q)\) is \(G_n'\): in the
fiber-product realization its second coordinate is trivial, and its first
coordinate surjects onto \(G_n'\). This group is \(A_D\), or \(C_3\)
in degree three, or trivial in degree one. None has a quotient \(C_2\),
whereas a quotient onto \(D_4\) must map the commutator subgroup onto
\(D_4'=C_2\). This is impossible.

Thus if \(3\nmid M\), the norm is nonsquare and contributes no relation.
If \(3\mid M\), it is square but not a fourth power, and the only
relations modulo \(2^k\) are zero and the constant vector
\((2^{k-1},\ldots,2^{k-1})\). Combining with the odd-primary calculation
by the Chinese remainder theorem gives
\[
 \left\{a\in(\mathbb Z/u)^D:\prod_i\alpha_i^{a_i}\in E^{\times u}\right\}
 =\begin{cases}
 \{0\},&\kappa=1,\\
 \{0,(u/2,\ldots,u/2)\},&\kappa=2.
 \end{cases}                                      \tag{14}
\]
Kummer duality now gives the kernel and its order in Theorem 2.

### 7.4 The full action

The base group on \(E\) is exactly the fiber product of \(G_n\) and
\(U_M\), with the discriminant-character condition when \(c=2\).
If \(\kappa=2\), choose \(\beta_i^u=\alpha_i\) so that
\((\prod_i\beta_i)^{u/2}=\sqrt{-3}\), adjusting one \(\beta_i\) by
\(\zeta_u\) if needed. Every automorphism then satisfies
\((-1)^{\sum e_i}=\chi_{-3}(h)\).
These are precisely the conditions in (3). The group specified there has
the field degree given by (14), so the faithful Galois embedding is onto it.
This proves the entire root action, including the cyclotomic companion.

## 8. Additional explicit symmetric ranges

For every \(n\ge3\), the residual has exactly one real root. For odd
\(n\), its negative roots correspond to zeros in \((0,1)\) of
\[
 t^n(2-3t)+t^2-3t+1.
\]
No root lies below \((3-\sqrt5)/2\) or above \(2/3\), and on the
remaining interval its derivative is negative: the positive term
\(nt^{n-1}(2-3t)\) is at most \(2(2/3)^{n-1}\le8/9\), whereas
\(2t-3\le-5/3\). For even \(n\), use
\(t^2-3t+1-t^n(2-3t)\). On \((0,2/3)\) its derivative is negative,
since the derivative of the subtracted term is at least
\(-2(2/3)^{n-1}\), and \(2t-3\le-5/3\).
On \((2/3,1)\), the expression is at most
\((t-1)(3t^2+2t-1)<0\). The endpoint root at one is the removed factor.
Thus \(\operatorname{sgn}\Delta_n=(-1)^{(D-1)/2}\).

For even \(n\ge4\),
\[
 \Delta_n\equiv(-1)^{n/2}\pmod3.                   \tag{15}
\]
One direct verification uses
\(J_n\equiv YK_n\pmod3\),
\(K_n=Y^n+Y^{n-2}+1\). If \(n\equiv0\pmod3\), its derivative is
\(Y^{n-3}\), giving discriminant sign \((-1)^{n(n-1)/2}\); if
\(n\equiv2\), it is \(-Y^{n-1}\), giving \((-1)^{n(n+1)/2}\).
Removing the simple factors \(Y\), \(Y-1\), and \(Y+1\) changes only
a nonzero square. If \(n\equiv1\), put
\(H=K_n/(Y^2-1)^2\), of even degree \(n-4\). One has
\(H(0)=H(1)=H(-1)=1\) in \(\mathbb F_3\), and at its roots
\(H'=Y^{n-3}/(Y^2-1)\). Its discriminant is
\((-1)^{(n-4)(n-5)/2}\), which gives the same answer for \(f_n\).
Together with the real-root sign, (15) proves
\[
 \boxed{G_n=S_{n-1}\quad\text{for every even }n\ge4.}
\]

For odd \(n\), the same calculation gives
\(\Delta_n\equiv(-1)^{(n-1)/2}\pmod3\) for \(n\equiv0,1\pmod3\),
and \((-1)^{(n+1)/2}\) for \(n\equiv2\pmod3\).
Furthermore \(\Delta_n\equiv5\pmod8\) for \(n\equiv1\pmod8\),
\(n\ge9\). To check the latter, at the roots \(y\) of \(J_n\), (7)
and the resultant computation in Section 9 give
\(\prod_y C_n(y)\equiv\Delta_n\pmod8\).
Here \(C_n(Y)\equiv Y(2Y^2-2Y-1)\pmod8\), and Newton sums of \(J_n\)
give \(p_1=-3,p_2=7,p_3=-18,p_4=47\). For \(a_y=y-y^2\) this yields
\(\sum a_y=-10\), \(\sum_{y<z}a_ya_z=5\), and
\(\prod(1+2a_y)\equiv1\pmod8\). Finally \(\prod y=-3\), proving the
congruence.

Consequently \(G_n=S_D\) for every \(n\ge3\) outside
\[
 n\equiv13,21\pmod{24}.
\]
In those two classes, the exact integer test (2) still determines the
group. This note does not assert that alternating cases occur, or that
they never occur.

## 9. Cubic discriminant formula

At roots of \(J_n\), equation (7) reads \(C_n=YPJ_n'\). We have
\(\operatorname{Res}(J_n,P)=-5\): at a root of \(P\),
\(J_n=-(2Y+3)\), and the product of these two values is \(-5\).
The product of the roots of \(J_n\) is \((-1)^n3\). Therefore
\[
 \operatorname{Res}(C_n,J_n)
 =(-1)^{n(n+1)/2}15\operatorname{disc}(J_n).
\]
For odd \(n\), \(\operatorname{disc}(J_n)=(5n-2)^2\Delta_n\).
For even \(n\),
\(f_n(1)=(5n-2)/2\), \(f_n(-1)=(n+2)/2\), so
\[
 \operatorname{disc}(J_n)
 =\frac{(5n-2)^2(n+2)^2}{4}\Delta_n.
\]
This proves (2).

## Verification files and references

The finite bridge and all rational cutoff comparisons are exact. Small
independent symbolic checks reproduce the group orders for
\((n,u)=(2,2),(2,3),(2,4),(2,5),(2,6),(3,1),(3,2),(4,2),(5,1),(6,1)\),
including the sextic group of order six and both sextic groups of order 48.
These checks are diagnostics; the infinite conclusions come from the proof.

1. L. Babai, *On the order of uniprimitive permutation groups*, Annals of
   Mathematics **113** (1981), 553–568, Theorem 6.14 (minimal-degree bound).
   See also A. Maróti, *Minimal degree, base size, order — selected topics on
   primitive permutation groups*, Theorem 3.1,
   https://www.renyi.hu/~maroti/SelectedTopics.pdf.
2. G. A. Jones, *Primitive permutation groups containing a cycle*, Bulletin
   of the Australian Mathematical Society **89** (2014), 159–165,
   Theorem 1.1 (Jordan's prime-cycle theorem),
   https://doi.org/10.1017/S000497271300049X.
3. H. W. Lenstra, *Galois Groups of Radical Extensions*, Theorem 1.1
   (Kummer duality),
   https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf.
4. J. Neukirch, *Algebraic Number Theory*, Springer, 1999, Chapter VII
   (completed Dedekind zeta function and its functional equation).
5. A. M. Odlyzko, *Bounds for discriminants and related estimates for class
   numbers, regulators and zeros of zeta functions: a survey of recent
   results*, Journal de Théorie des Nombres de Bordeaux **2** (1990),
   119–141, p.120, formulas (1.2) and (1.5),
   https://www.numdam.org/article/JTNB_1990__2_1_119_0.pdf.
6. M. Ulas and O. Ulas, *On certain arithmetic properties of Stern
   polynomials*, https://arxiv.org/abs/1102.5109 (ordinary Stern recurrence).
7. *Polynomial Arithmetic Atlas*, “Prime-leading families and two complete
   strong Stern residual sequences,” source
   `content/named-updates/2026-12-11-further-families/prime-leading-stern-residuals.html`,
   at commit `28b405798c46c0d9781b30aacadc05e4d4adab0f`.
   The irreducibility argument is reproduced in Section 2; the seed and
   all-power Galois arguments above are the present continuation.
