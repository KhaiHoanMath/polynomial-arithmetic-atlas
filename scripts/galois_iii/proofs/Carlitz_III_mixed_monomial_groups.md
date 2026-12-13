# Carlitz index three under every dominant integer monomial substitution

We determine the irreducible polynomial, its geometric and arithmetic Galois groups, their complete root actions, and the exact constant field after every dominant integer monomial substitution in the index-three Carlitz polynomial. The argument is independent of the earlier all-index Carlitz monodromy theorem.

## The full theorem

Let \(A,B,C,D\in\mathbb Z\) with
\[
\Delta=AD-BC\ne0.
\]
Consider
\[
F(X,Q)=1+2X^AQ^B+2X^CQ^D+X^{A+C}Q^{B+D}. \tag{1}
\]
Multiply by the power of \(X\) making the least spectral exponent zero. The result has degree \(N=|A|+|C|\), has no zero root, and is irreducible over both \(\mathbb C(Q)\) and \(\mathbb Q(Q)\).

Put
\[
g=\gcd(|A|,|C|),\quad a=A/g,\quad c=C/g,\quad
h=|a|+|c|,\quad \delta=aD-cB,
\]
so \(N=gh\) and \(\Delta=g\delta\).

If \(ac=0\), then \(h=1\). The geometric group is \(C_g\), the arithmetic group is
\[
C_g\rtimes\operatorname{Gal}(\mathbb Q(\zeta_g)/\mathbb Q),
\]
with the usual affine action \(j\mapsto\chi(\gamma)j+t\) on \(\mathbb Z/g\). The constants are exactly \(\mathbb Q(\zeta_g)\).

Suppose \(ac\ne0\). Define
\[
\kappa=-\operatorname{sgn}(a)B-\operatorname{sgn}(c)D,\qquad
d_0=\gcd(g,|\kappa|),\qquad e=g/d_0,\quad k=\kappa/d_0,
\]
where \(\gcd(g,0)=g\), and set
\[
G_0=
\begin{cases}
A_4,&(a,c)\in\{(3,1),(1,3),(-3,-1),(-1,-3)\},\\
S_h,&\text{otherwise}.
\end{cases}
\]
Then the geometric group, in its full action on \(gh\) roots, is
\[
\boxed{\quad
G_{\mathrm{geom}}=
\left\{\mathbf t\in(\mathbb Z/g)^h:
\sum_{i=1}^h t_i\equiv0\pmod{d_0}\right\}\rtimes G_0 .
\quad} \tag{2}
\]
In particular its order is
\[
\frac{g^h}{d_0}|G_0|.
\]
For \(G_0=S_h\), this is the usual imprimitive monomial group \(G(g,d_0,h)\). Formula (2), not the group name, specifies the action also in the exceptional case.

Here is the exact arithmetic group, including all constant-field intersections. Put
\[
K_0=
\begin{cases}
\mathbb Q(\sqrt{-3}),&G_0=A_4,\\
\mathbb Q,&G_0=S_h,
\end{cases}
\qquad
\eta=(-1)^h,
\]
choose \(\rho\) with \(\rho^{d_0}=\eta\), and set
\[
K=K_0(\zeta_g,\rho).
\]
For example one may take \(\rho=\exp(\pi i h/d_0)\). Let
\[
\gamma(\zeta_g)=\zeta_g^{\chi(\gamma)},\qquad
\gamma(\rho)/\rho=\zeta_{d_0}^{r(\gamma)},
\quad \zeta_{d_0}=\zeta_g^e.
\]
The exact constant field is \(K\). Label the roots by \((i,j)\), \(1\le i\le h,\ j\in\mathbb Z/g\). The arithmetic group consists of all actions
\[
(i,j)\longmapsto
\bigl(\sigma(i),\chi(\gamma)j+t_i\bigr), \tag{3}
\]
where \(\gamma\in\operatorname{Gal}(K/\mathbb Q)\), \(\sigma\in S_h\), and
\[
\sum_i t_i\equiv r(\gamma)\pmod{d_0}. \tag{4}
\]
In the nonexceptional case there is no further condition. In the exceptional case require
\[
\operatorname{sgn}(\sigma)
=\frac{\gamma(\sqrt{-3})}{\sqrt{-3}}. \tag{5}
\]
All choices satisfying (4)--(5) occur. Thus (3) describes the actual permutation group, including every possible cyclotomic intersection.

Equivalently, the cyclotomic part of \(K\) is \(\mathbb Q(\zeta_g)\) if \(h\) is even and \(\mathbb Q(\zeta_{\operatorname{lcm}(g,2d_0)})\) if \(h\) is odd. The displayed compositum with \(K_0\) must be retained.

### Entirely explicit arithmetic congruences

All constants here are cyclotomic. Set
\[
\ell=
\begin{cases}
\operatorname{lcm}(g,3),&G_0=A_4,\\
g,&G_0=S_h\ \text{and }h\text{ is even},\\
\operatorname{lcm}(g,2d_0),&G_0=S_h\ \text{and }h\text{ is odd}.
\end{cases}
\]
Then \(K=\mathbb Q(\zeta_\ell)\). Choose \(\rho=1\) when \(h\) is even and \(\rho=\zeta_{2d_0}\) when \(h\) is odd. Represent \(\gamma\) by \(w\in(\mathbb Z/\ell)^\times\). Formula (3) becomes
\[
(i,j)\longmapsto(\sigma(i),wj+t_i),
\]
and the rotation constraint is
\[
\sum_i t_i\equiv
\begin{cases}
0\pmod{d_0},&h\text{ even},\\
(w-1)/2\pmod{d_0},&h\text{ odd}.
\end{cases} \tag{12}
\]
For odd \(h\), \(\ell\) is a multiple of \(2d_0\), so the second residue is well defined. In the tetrahedral case additionally require \(\sigma\) even for \(w\equiv1\pmod3\), and odd for \(w\equiv-1\pmod3\). There is no other condition. The arithmetic order is
\[
|G_{\mathrm{geom}}|\,\varphi(\ell).
\]

## Translation to the original Carlitz variables

For
\[
C_3(T,q)=1+2qT+2q^2T+q^3T^2,
\qquad T=X^\alpha Q^\beta,\quad q=X^\gamma Q^\delta,
\]
use
\[
A=\alpha+\gamma,\quad B=\beta+\delta,\quad
C=\alpha+2\gamma,\quad D=\beta+2\delta.
\]
The sole hypothesis is \(\alpha\delta-\beta\gamma\ne0\). Thus every dominant integer monomial substitution of the two original coordinates is included, with no primitivity restriction. The theorem concerns the entire index-three polynomial, not a residual factor: at odd index three no forced linear factor is present.

## Proof

### 1. Toric connectedness in all directions

Set \(U=qT,\ V=q^2T\). The curve \(1+2U+2V+UV=0\) has rational function field \(\mathbb C(u)\), where
\[
U=u,\qquad V=\psi(u)=-\frac{2u+1}{u+2}.
\]
At \(u=0\), the valuation vector of \((U,V)\) is \((1,0)\); at \(u=-1/2\), it is \((0,1)\). Thus, for every positive integer \(m\),
\[
U^rV^s\in\mathbb C(u)^{*m}
\quad\Longrightarrow\quad m\mid r,\ m\mid s.
\]
The elementary Kummer pairing consequently gives
\[
[\mathbb C(u)(U^{1/m},V^{1/m}):\mathbb C(u)]=m^2.
\]
The pullback of this curve under the equal-power isogeny of the two-dimensional torus is therefore connected.

Every full-rank integer monomial map is a quotient of a sufficiently large equal-power isogeny: multiply its exponent matrix by its adjugate to obtain its nonzero determinant times the identity, and invert torus coordinates if necessary. The pullback under the given map is a quotient of a connected finite cover and is connected. Its coordinate ring is a domain, because the torus isogeny is étale and the original curve is smooth and irreducible. This proves Laurent irreducibility for every exponent matrix of nonzero determinant, and ordinary irreducibility after spectral monomial normalization.

The same argument applies after any further isogeny. In particular, if \(M=\mathbb C(Y,Q)\) is the root field of the primitive-direction polynomial obtained from (1) by \(Y=X^g\), then the classes of \(Y,Q\) are Kummer-independent:
\[
Y^rQ^s\in M^{*m}\quad\Longrightarrow\quad
m\mid r,\ m\mid s. \tag{6}
\]
Indeed adjoining \(m\)-th roots of both \(Y,Q\) corresponds to composing the original full-rank torus map with the equal-power map; its relative degree is \(m^2\).

### 2. Primitive rational maps and their splitting fields

Let
\[
f(u)=u^{-c}\psi(u)^a,\qquad t=f(u).
\]
#### Coprime two-cycle primitivity

**Lemma.** A transitive subgroup of \(S_{a+c}\) containing a permutation consisting of two cycles of coprime lengths \(a,c\ge1\) is primitive.

**Proof.** In a nontrivial block system of common block size \(d>1\), if every block lies in one cycle, then \(d\mid a,c\), impossible. A block meeting both cycles has orbit length under the permutation dividing both \(a\) and \(c\), so is invariant. It then contains both whole cycles, and is the whole set, again impossible. \(\square\)

The degree-\(h\) rational cover \(f:\mathbb P^1_u\to\mathbb P^1_t\) has transitive monodromy. Its zero inertia has the two coprime cycle lengths \(|a|,|c|\). Thus its group is primitive.

#### The additional critical points

The logarithmic derivative is
\[
\frac{f'(u)}{f(u)}=-\frac{c}{u}
 +\frac{3a}{(2u+1)(u+2)}.
\]
The additional critical points are exactly the roots of
\[
2cu^2+(5c-3a)u+2c=0. \tag{P1}
\]
They are outside the four zero/pole locations, because \(ac\ne0\). Their product is one, and the discriminant of (P1) is
\[
3(3a-c)(a-3c). \tag{P2}
\]
If (P2) vanishes, coprimality gives exactly the four exceptional primitive directions. Otherwise there are two distinct critical points, each of ramification index two.

#### Their critical values are distinct

Since \(f(1/u)=1/f(u)\), coincident critical values would imply
\[
f(u)=\pm1,\qquad \psi(u)^a=\pm u^c \tag{P3}
\]
at a root of (P1). Changing both signs replaces \(f\) by \(1/f\). Interchanging \(a,c\) preserves coincidence, since
\[
f_{a,c}(\psi(v))=1/f_{c,a}(v).
\]

If \(a,c\) have opposite signs, take \(a>0,\ c=-b<0\). Equation (P1) becomes
\[
2bu^2+(5b+3a)u+2b=0.
\]
One root is \(-v\) with \(v>2\), the other its reciprocal. At the first,
\[
|f(-v)|=v^b\left(\frac{2v-1}{v-2}\right)^a>1.
\]
The second critical value has reciprocal absolute value. Hence they differ.

Now take \(a,c>0\). All critical points are algebraic, so (P3) can be tested at nonarchimedean valuations.

If a prime \(\ell\ge5\) divides \(a\), it does not divide \(c\). Modulo \(\ell\), (P1) becomes
\[
c(2u+1)(u+2)=0,
\]
with two distinct nonzero roots. at either corresponding \(\ell\)-adic embedding, \(u\) is a unit while \(\psi(u)\) is a nonunit. This contradicts (P3).

If a prime \(\ell\ge5\) divides \(c\), its middle coefficient in (P1) is a unit, and its leading and constant coefficients have equal positive valuation. The two roots have opposite nonzero valuations. at either place \(\psi(u)\) is a unit, again contradicting (P3).

Suppose exactly one of \(a,c\) is even. If \(a\) is even and \(c\) odd, the root valuations at two are \(1,-1\). at a root of valuation \(1\), \(2u+1\) is a unit while \(u+2\) has positive valuation, so \(v_2(\psi(u))<0\). at a root of valuation \(-1\), \(u+2\) has valuation \(-1\) while \(2u+1\) has nonnegative valuation, so \(v_2(\psi(u))>0\). If \(c\) is even and \(a\) odd, the root valuations are \(\pm(v_2(c)+1)\), and the respective valuations of \(\psi(u)\) are \(\mp1\). In all cases \(u,\psi(u)\) have opposite valuation signs, contradicting (P3) with positive \(a,c\).

Thus (P3) forces \(a,c\) to be odd and supported only at the prime three. coprimality and interchange reduce to
\[
(a,c)=(3^j,1),\qquad j\ge0.
\]
For \(j=0\), (P1) gives \(u^2+u+1=0\); then \(\psi(u)=u^2\) and \(f(u)=u\ne\pm1\). For \(j=1\), (P2) vanishes, the separate exceptional case. For \(j\ge2\), put \(r=a/c>3\). There is a positive critical point \(u>1\), and at that point
\[
r=\frac{2u+5+2/u}{3}.
\]
Define
\[
\phi(u)=\frac{2u+1}{u+2},\qquad
H(u)=\frac{2u+5+2/u}{3}\log\phi(u)-\log u.
\]
Since \(H(1)=0\) and
\[
H'(u)=\frac23(1-u^{-2})\log\phi(u)>0\qquad(u>1),
\]
we get \(\log|f(u)|=cH(u)>0\). The other critical value has absolute value below one. This excludes (P3) and proves distinctness in every nonexceptional direction.

#### The base groups

In a nonexceptional direction, a simple critical point lies alone above its critical value, and inertia yields a transposition. A primitive group containing a transposition is symmetric: the graph of conjugate transpositions has invariant connected components, hence is connected, and its edge transpositions generate \(S_h\). Thus the geometric base group is \(S_h\).

For \((a,c)=(3,1)\), the extra critical point is \(u=1\), of ramification index three and value \(-1\). at zero and infinity the inertia cycle type is \((P1)(1)\). Similarly, for \((1,3)\) the extra critical point is \(u=-1\), again with index three and value \(-1\). The two negative directions give inverse maps. The exact discriminants below show that the geometric group lies in \(A_4\). Transitivity forces its order to be divisible by four, and the three-cycle forces divisibility by three; therefore it is \(A_4\).



For the positive exceptional directions, set
\[
P_{3,1}(u,t)=tu(u+2)^3+(2u+1)^3,\qquad
P_{1,3}(u,t)=tu^3(u+2)+(2u+1).
\]
Their exact discriminants are
\[
\operatorname{disc}_uP_{3,1}=-3(324t(t+1))^2,\qquad
\operatorname{disc}_uP_{1,3}=-3(12t(t+1))^2.
\]
The negative directions follow by inversion of \(t\). Thus the primitive
arithmetic group in the exceptional directions is \(S_4\), and its exact
constant field is \(\mathbb Q(\sqrt{-3})\). In every other direction the
geometric group is already \(S_h\), so the arithmetic group is \(S_h\)
and the constant field is \(\mathbb Q\).

#### Base change and root parametrization

The preceding calculation shows that its geometric monodromy is \(G_0\), and after \(t=Q^\delta\) the geometric group remains \(G_0\). Write \(L_0/\mathbb C(t)\) for its Galois closure and
\[
L=L_0\mathbb C(Q),\qquad Q^\delta=t.
\]
The intersection \(L_0\cap\mathbb C(Q)\) is \(\mathbb C(t)\): the only nontrivial cyclic quotient of \(S_h\) is its sign quotient, which ramifies at a nonzero simple critical value; the only nontrivial cyclic quotient of \(A_4\) is \(C_3\), which ramifies at the nonzero triple critical value. Hence \(L/L_0\) is cyclic of degree \(|\delta|\), and every element of \(G_0\) acts on \(L\) while fixing \(Q\).

Choose integers \(r,s\) with \(ra+sc=1\), and put \(b_*=rB+sD\). If \(u_i\) are the \(h\) roots of \(f(u)=t\), the primitive spectral roots are
\[
Y_i=u_i^r\psi(u_i)^sQ^{-b_*}. \tag{7}
\]
Direct substitution, using \(ra+sc=1\) and \(Q^\delta=u_i^{-c}\psi(u_i)^a\), shows that (7) and \(U=Y^aQ^B,\ V=Y^cQ^D\) are inverse rational transformations of the roots, so \(L\) is also the primitive spectral splitting field.

### 3. A cyclic descent lemma

**Lemma.** Suppose \(E\) contains all roots of unity, \(Z^n=t\in E^*\), and \(E(Z)/E\) is cyclic of degree \(n\). If \(a\in E^*\) is an \(m\)-th power in \(E(Z)\), then
\[
a=b^m t^j
\]
for some \(b\in E^*\), \(j\in\mathbb Z\).

**Proof.** Write \(a=w^m\) and let \(\tau(Z)=\zeta_nZ\). Then \(\tau(w)/w\in\mu_m\), so \(w\) is an eigenvector of the cyclic action. The eigenspaces are \(EZ^\ell\), \(0\le\ell<n\). Thus \(w=bZ^\ell\). Since \(w^m\in E\), one has \(n\mid m\ell\), which gives the formula. \(\square\)

Negative \(\delta\) in the application is handled by replacing \(t\) by \(t^{-1}\).

### 4. Only constant Kummer relations occur

Let \(\mathbf e=(e_1,\ldots,e_h)\in(\mathbb Z/g)^h\) satisfy
\[
\prod_iY_i^{e_i}\in L^{*g}. \tag{8}
\]
We claim all its coordinates are equal modulo \(g\).

First suppose \(h\ge3\). For \(\sigma\in G_0\), put
\[
v_i=e_{\sigma^{-1}(i)}-e_i,
\qquad \sum_i v_i=0
\]
using integral representatives. Dividing the image of (8) under \(\sigma\) by (8), and using (7), gives
\[
a_\sigma=\prod_i u_i^{rv_i}\psi(u_i)^{sv_i}\in L_0^*,
\qquad a_\sigma\in L^{*g}.
\]
The cyclic descent lemma yields
\[
a_\sigma=b_\sigma^g t^{j_\sigma}. \tag{9}
\]

Changing \(Y\) to \(Y^{-1}\), if needed, reduces to \(a>0\). Put \(c_*=|c|\); the zero inertia of \(f\) has coprime cycles of lengths \(a,c_*\), and normalized valuation \(ac_*\) on \(t\).

If \(c>0\), let \(S\) be the labels in the \(c\)-cycle, corresponding to \(u=\infty\). At the corresponding place of \(L_0\),
\[
v(u_i)=
\begin{cases}-a&i\in S,\\0&i\notin S,\end{cases}
\qquad
v(\psi(u_i))=
\begin{cases}0&i\in S,\\c&i\notin S.\end{cases}
\]
Therefore \(v(a_\sigma)=-\sum_{i\in S}v_i\), since \(ra+sc=1\) and \(\sum_i v_i=0\).

If \(c<0\), the \(c_*\)-cycle corresponds to \(u=0\); the two nonzero valuations are \(a\) on \(u_i\) in that cycle and \(c_*\) on \(\psi(u_i)\) outside it. Since \(ra-sc_*=1\), we instead get \(v(a_\sigma)=\sum_{i\in S}v_i\).

Equation (9) consequently says that
\[
\sum_{i\in S}v_i
\]
has one fixed residue modulo \(g\), independent of the conjugate place. For \(G_0=S_h\), every \(c_*\)-subset occurs. Comparing two subsets differing in one label proves \(v_i\equiv v_j\pmod g\) for all \(i,j\). For the exceptional \(A_4\) directions, \(c_*=1\) or \(3\); its transitive action likewise supplies all such subsets and gives the same conclusion.

Thus
\[
\sigma\mathbf e-\mathbf e=c_\sigma\mathbf1
\quad\text{in }(\mathbb Z/g)^h.
\]
The function \(\sigma\mapsto c_\sigma\) is a homomorphism to the additive group \(\mathbb Z/g\), since the vector \(\mathbf1\) is invariant. Hence the commutator subgroup of \(G_0\) fixes \(\mathbf e\). That subgroup is transitive: it is \(A_h\) for \(S_h\), \(h\ge3\), and \(V_4\) for \(A_4\). Consequently \(\mathbf e\) is constant, proving the claim.

For \(h=2\), the primitive splitting field equals its root field \(M=\mathbb C(Y_1,Q)\), because its group is \(S_2\). The product of the two roots is \(Q^\kappa\). Thus (8) is
\[
Y_1^{e_1-e_2}Q^{\kappa e_2}\in M^{*g}.
\]
The independence (6) forces \(g\mid e_1-e_2\). This proves the claim for \(h=2\) as well.

### 5. The complete relation group and geometric action

The norm of a primitive root, obtained from the leading and constant coefficients of the normalized primitive polynomial, is
\[
\prod_{i=1}^hY_i=(-1)^hQ^\kappa. \tag{10}
\]
For equal signs this uses the extreme terms \(1\) and \(U V\); for opposite signs it uses \(2U\) and \(2V\). This gives exactly
\[
\kappa=-\operatorname{sgn}(a)B-\operatorname{sgn}(c)D.
\]

The primitive splitting extension \(L/\mathbb C(Q)\) has no nontrivial cyclic subextension ramified only at zero and infinity, by the same critical-inertia argument as in Section 2. Therefore \(Q^m\) is a \(g\)-th power in \(L\) exactly when \(g\mid m\). Constants over \(\mathbb C\) are harmless. The complete relation group in (8) is consequently
\[
\mathcal R=\{r\mathbf1:g\mid\kappa r\},
\]
of order \(d_0\).

Choose \(w_i^g=Y_i\). The kernel over \(L\) acts by \(w_i\mapsto\zeta_g^{t_i}w_i\). The finite pairing
\[
(\mathbf e,\mathbf t)\longmapsto
\zeta_g^{\sum_i e_it_i}
\]
identifies the kernel with the annihilator of \(\mathcal R\): a monomial \(w^\mathbf e\) lies in \(L\) exactly when its \(g\)-th power has a \(g\)-th root in \(L\). Thus the kernel is exactly
\[
\left\{\mathbf t:\sum_i t_i\equiv0\pmod{d_0}\right\}.
\]

Rescale the chosen \(w_i\) by roots of unity so that
\[
\left(\prod_iw_i\right)^e=\rho Q^k,\qquad
\rho^{d_0}=(-1)^h. \tag{11}
\]
Every geometric automorphism has \(\sum_i t_i\equiv0\pmod{d_0}\). Its image on the primitive roots is all of \(G_0\). The candidate group in (2) has exactly the resulting order \((g^h/d_0)|G_0|\), so every candidate permutation occurs. This proves (2), including its semidirect-product action.

### 6. Arithmetic action and exact constants

The arithmetic splitting field contains the primitive splitting field, the ratios \(\mu_g\) of roots within any powered block, and \(\rho\) from (11). Thus it contains \(K=K_0(\zeta_g,\rho)\).

Every arithmetic automorphism is uniquely specified by the permutation \(\sigma\) of primitive roots, its action \(\gamma\) on \(K\), and rotations \(t_i\) in (3). Applying it to (11) gives
\[
\gamma(\rho)/\rho=\zeta_g^{e\sum_i t_i}
=\zeta_{d_0}^{\sum_i t_i},
\]
which is exactly (4). In the exceptional case the primitive discriminant identifies the restriction to \(K_0=\mathbb Q(\sqrt{-3})\) with the sign of \(\sigma\), giving (5).

The candidate group (3)--(5) has order
\[
\frac{g^h}{d_0}|G_0|\,[K:\mathbb Q].
\]
The actual group injects into it. On the other hand its geometric subgroup has order \((g^h/d_0)|G_0|\), and its constant field contains \(K\). Hence its order is at least the same candidate order. Equality follows, proving the entire arithmetic action and showing that no additional constants occur.

### 7. The one-block boundary

If \(h=1\), interchange \(U,V\) and invert \(Y\), if needed, to reduce to \(a=1,c=0\). Here \(D\ne0\), and
\[
Y=-Q^{-B}\frac{1+2Q^D}{2+Q^D}.
\]
This rational function has a simple zero at each nonzero solution of \(Q^D=-1/2\), and a simple pole at each solution of \(Q^D=-2\). Therefore it is not a proper power over \(\mathbb C(Q)\), and \(X^g-Y\) has cyclic geometric group \(C_g\). The splitting field contains \(\mu_g\), while its arithmetic group embeds in \(C_g\rtimes\operatorname{Gal}(\mathbb Q(\zeta_g)/\mathbb Q)\). Comparing the geometric degree with this constant extension gives equality and the exact constants claimed. \(\square\)

## Three exact examples

These are direct consequences of the uniform theorem; they are not numerical specialization tests.

### A sextic with geometric group \(S_3\)

For
\[
C_3(X^3,Q)=1+2QX^3+2Q^2X^3+Q^3X^6,
\]
we have \((A,C,B,D)=(3,3,1,2)\), hence
\[
g=3,\quad h=2,\quad \kappa=-3,\quad d_0=3,\quad \ell=3.
\]
The geometric group is
\[
\{(t,-t):t\in\mathbb Z/3\}\rtimes S_2\cong S_3,
\]
of order six in its transitive action on six roots. Its constants are \(\mathbb Q(\zeta_3)=\mathbb Q(\sqrt{-3})\). The arithmetic group has order twelve and is \(S_3\times C_2\). The nontrivial cyclotomic automorphism and the swap of the two primitive blocks both invert the order-three rotation subgroup, so their product is a central involution.

### A tetrahedral projection with two roots per block

For \((A,C,B,D)=(6,2,1,1)\),
\[
F(X,Q)=1+2QX^6+2QX^2+Q^2X^8,
\]
we get
\[
g=2,\quad(a,c)=(3,1),\quad h=4,\quad
\kappa=-2,\quad d_0=2,\quad\ell=6.
\]
The geometric group is
\[
\{(t_1,t_2,t_3,t_4)\in\mathbb F_2^4:
t_1+t_2+t_3+t_4=0\}\rtimes A_4,
\]
of order \(8\cdot12=96\). Its exact constants are \(\mathbb Q(\sqrt{-3})\). Its arithmetic group is the even-sum subgroup of \(\mathbb F_2^4\) semidirect \(S_4\), of order \(8\cdot24=192\), acting on eight roots. Odd permutations of the four blocks are precisely the automorphisms acting nontrivially on \(\sqrt{-3}\).

### A sextic with an extra constant \(i\)

For \((A,C,B,D)=(2,4,1,-1)\),
\[
F(X,Q)=1+2QX^2+2Q^{-1}X^4+X^6,
\]
the parameter-only factor \(Q\) can be cleared. We get
\[
g=2,\quad(a,c)=(1,2),\quad h=3,\quad
\kappa=0,\quad d_0=2,\quad\ell=4.
\]
The geometric group is
\[
\{(t_1,t_2,t_3)\in\mathbb F_2^3:t_1+t_2+t_3=0\}\rtimes S_3
\cong S_4,
\]
of order twenty-four in its degree-six action on the edges of a tetrahedron. Its exact constant field is \(\mathbb Q(i)\). The arithmetic group is \(C_2\wr S_3\), of order forty-eight: complex conjugation on \(i\) permits precisely the odd-sum rotation vectors absent geometrically.

## Verification scope

The symbolic identities and exceptional quartic discriminants are checked in verify_carlitz3.py. Its finite direction grid independently checks the primitive critical-value statement. The proof of the nonprimitive formula is the unbounded Kummer argument above; no finite computation substitutes for it.


## References and provenance

1. D. Foata, *Eulerian Polynomials: from Euler's Time to the Present*,
   in *The Legacy of Alladi Ramakrishnan in the Mathematical Sciences*
   (2010), Sections 5--6, DOI
   [10.1007/978-1-4419-6263-8_15](https://doi.org/10.1007/978-1-4419-6263-8_15).
   [Author's PDF](https://irma.math.unistra.fr/~foata/paper/pub117EulerUlam.pdf).
   The six-permutation definition of the index-three polynomial is checked
   independently in the accompanying script.
2. The Polynomial Arithmetic Atlas, repository snapshot
   [commit 28b4057](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/28b405798c46c0d9781b30aacadc05e4d4adab0f),
   record *Carlitz q-Eulerian residuals under both coordinate powers*.
   Its all-index mixed monomial group scope was still undetermined.
   The theorem above completes every mixed monomial substitution at index
   three; it does not upgrade the remaining all-index scope.
