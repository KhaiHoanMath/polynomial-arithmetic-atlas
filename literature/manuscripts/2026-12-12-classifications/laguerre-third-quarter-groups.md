# Laguerre polynomials at thirds and quarters under every power

## The eight parameters and the arithmetic groups {#laguerre-third-quarter-groups-theorem}

Over \(\mathbb Q\) consider
\[
L_n^{(\alpha)}(X^d),\qquad
\alpha\in\mathcal A=\{-2/3,-1/3,1/3,2/3,-3/4,-1/4,1/4,3/4\},
\quad n,d\ge1,
\]
where \(\alpha\) is fixed. The [factorization theorem](third-quarter-laguerre-powers.html#third-quarter-laguerre-powers-theorem) has three exceptional cases. Here we also compute the group on the union of the roots of the irreducible factors. Multiplication by the nonzero scalar \((-1)^n n!\) does not affect any assertion. Write
\[
f_{n,\alpha}(Y)=(-1)^n n!L_n^{(\alpha)}(Y),\qquad
\lambda_{n,\alpha}=\prod_{j=1}^n(\alpha+j),\qquad
\Delta_{n,\alpha}=\prod_{j=2}^n j^j(\alpha+j)^{j-1}.
\tag{1}
\]
Thus \(\lambda\) is the product of the roots and \(\Delta\) is the discriminant of the monic polynomial by [DLMF 18.16.20](https://dlmf.nist.gov/18.16.E20). Every root is positive and simple, since \(\alpha>-1\).

For a positive rational number \(r\), let \(D(r)\) be the fundamental discriminant of \(\mathbb Q(\sqrt r)\), with \(D(r)=1\) for a rational square. When \(D(r)\mid M\), put
\[
\chi_r(h)=\left(\frac{D(r)}h\right),\qquad h\in U_M=(\mathbb Z/M\mathbb Z)^\times.
\tag{2}
\]
This is the action on the chosen positive square root of \(r\). Values modulo \(M\) determine the character whenever its conductor divides \(M\). All groups below are given as sets of explicit permutations. Consequently the formulas specify the extension as well as its order.

## 1. The group for degrees at least three

Use the [positive-root theorem](positive-root-radical-groups.html#positive-root-radical-groups-theorem). We specify its permutation formula here, including the cubic character particular to this family.

Let \(e\mid M\), let \(\lambda>0\) be rational with relatively prime nonzero prime valuations, and let \(H\le S_r\) be one of \(S_r\), \(A_r\), or the cyclic cubic group described below. Define \(\mathscr G(e,M;H,\lambda,\Delta)\) to consist of the permutations
\[
(i,j)\longmapsto(\sigma(i),hj+u_i),
\qquad u_i\in\mathbb Z/e\mathbb Z,\quad \sigma\in H,\quad h\in U_M,
\tag{3}
\]
subject to the following rules. The parameter \(h\) also acts on \(\mu_M\), so (3), together with that action, is faithful if \(M>e\).

**Norm rule.** If \(e\) is even and \(D(\lambda)\mid M\), require
\[
(-1)^{\sum_i u_i}=\chi_\lambda(h).
\tag{4}
\]
Otherwise there is no norm restriction.

**Symmetric-group rule.** When \(H=S_r\), \(r\ge2\), and \(\Delta\) is nonsquare, impose exactly the applicable line of (5).
\[
\begin{array}{ll}
\operatorname{sgn}\sigma=\chi_\Delta(h),
 &D(\Delta)\mid M,\\[2mm]
\operatorname{sgn}\sigma=(-1)^{\sum_i u_i}\chi_{\Delta\lambda}(h),
 &D(\Delta)\nmid M,\quad 2\mid e,\quad D(\Delta\lambda)\mid M.
\end{array}
\tag{5}
\]
If neither hypothesis holds there is no further restriction. For \(H=A_r\), there is no rule (5).

**Cyclic-cubic rule.** In the special case
\[
(\alpha,n)=(-2/3,3),
\tag{6}
\]
identify \(H=C_3\) with the translations of \(\mathbb Z/3\mathbb Z\). If \(63\mid M\), require
\[
\sigma(i)=i+\ell(h),\qquad
\ell(h)=\log_3(h\bmod7)+\log_2(h\bmod9)\pmod3.
\tag{7}
\]
The logarithms are reduced modulo three. Here \(3\) generates \(U_7\), and \(2\) generates \(U_9\). If \(63\nmid M\), \(\sigma\) is unrestricted in \(C_3\).

Let \(\epsilon=2\) when (4) applies, and \(\epsilon=1\) otherwise. Let \(c=2\) when a line of (5) applies. Let \(c=3\) when (7) applies. Otherwise put \(c=1\). Then
\[
|\mathscr G(e,M;H,\lambda,\Delta)|
=\frac{|H|e^r\varphi(M)}{\epsilon c}.
\tag{8}
\]

### Theorem A

For every \(n\ge3\), the polynomial \(f_{n,\alpha}(X^d)\) is irreducible and its exact Galois group is
\[
\boxed{\mathscr G(d,d;H_{n,\alpha},\lambda_{n,\alpha},\Delta_{n,\alpha}).}
\tag{9}
\]
Here
\[
H_{n,\alpha}=
\begin{cases}
C_3,&(\alpha,n)=(-2/3,3),\\
A_{11},&(\alpha,n)=(-2/3,11),\\
A_7,&(\alpha,n)=(2/3,7),\\
S_n,&\text{otherwise}.
\end{cases}
\tag{10}
\]
The roots in (3) are \(\gamma_i\zeta_d^j\), where the \(\gamma_i\) are the positive \(d\)-th roots of the positive roots of \(f\). The product \(\prod_i\gamma_i\) is the positive \(d\)-th root of \(\lambda\), fixing all signs in (4)–(5).

The cubic in (6) is
\[
f_{3,-2/3}(Y)=Y^3-7Y^2+\frac{28}3Y-\frac{28}{27},
\qquad \operatorname{disc}(f_{3,-2/3})=784.
\tag{11}
\]
The printed statement of [Laishram’s Theorem 1.1](https://hrj.episciences.org/1317/pdf) omits this cyclic cubic. The triple \((-2,3,3)\) does occur in Lemma 2.3 of that paper. The split quadratic \((1/4,2)\) also has square discriminant, as (24) shows. Equation (11) checks the standard normalization directly. Formula (10) includes the correction. The proof and finite certificates check the cubic independently.

## 2. The complete quadratic and linear boundaries

### 2.1 Five ordinary quadratic shapes

For
\[
\alpha\in\{-1/3,1/3,2/3,-1/4,3/4\},\qquad n=2,
\tag{12}
\]
put \(A=\alpha+2\). The exact group is
\[
\boxed{\mathscr G(d,d;S_2,A(A-1),A).}
\tag{13}
\]
The polynomial is irreducible for every \(d\). The quadratic conductor data are
\[
\begin{array}{c|c|c|c}
\alpha&A&\lambda=A(A-1)&(D(A),D(\lambda))\\\hline
-1/3&5/3&10/9&(60,40)\\
1/3&7/3&28/9&(21,28)\\
2/3&8/3&40/9&(24,40)\\
-1/4&7/4&21/16&(28,21)\\
3/4&11/4&77/16&(44,77).
\end{array}
\tag{14}
\]

### 2.2 The square-root quadratic at \(\alpha=-2/3\)

Put \(g=\gcd(d,2)\), \(e=d/g\), and \(M=d\). Let
\[
\beta_\pm=1\pm\frac1{\sqrt3},\qquad
\beta_+\beta_-=\frac23.
\tag{15}
\]
The roots of \(f_{2,-2/3}\) are \(\beta_+^2,\beta_-^2\). Its powered splitting field is the splitting field of
\[
X^{2e}-2X^e+\frac23
\quad\text{together with }\mu_M.
\tag{16}
\]
Its exact abstract group, with the indicated cyclotomic action, is
\[
\boxed{\mathscr G(e,M;S_2,2/3,3).}
\tag{17}
\]
For odd \(d\), its faithful action on the original roots is
\[
(i,j)\mapsto(\sigma(i),hj+2u_i),\qquad j\in\mathbb Z/d\mathbb Z.
\tag{18}
\]
For even \(d=2e\), the same formula holds with \(j\in\mathbb Z/2e\mathbb Z\) and \(u_i\in\mathbb Z/e\mathbb Z\). It has the two parity orbits, agreeing with the exact factorization
\[
L_2^{(-2/3)}(X^{2e})
=\frac1{18}(3X^{2e}-6X^e+2)(3X^{2e}+6X^e+2).
\tag{19}
\]
Both factors are irreducible for every \(e\). For odd \(d\), the whole polynomial is irreducible.

### 2.3 The golden-ratio quadratic at \(\alpha=-3/4\)

This case has both a cubic radical relation and a quartic cyclotomic relation. The following finite permutation formula handles them simultaneously, including their intersections.

Put
\[
\phi=\frac{1+\sqrt5}{2},\qquad \delta=\frac{\sqrt5}{4},\qquad
\alpha_+=\delta\phi^3=\frac{5+2\sqrt5}{4},\quad
\alpha_-=\delta\phi^{-3}=\frac{5-2\sqrt5}{4}.
\tag{20}
\]
Take \(M=\operatorname{lcm}(2d,5)\). For \(h\in U_M\), let \(s\in\{0,1\}\) be determined by \((-1)^s=\chi_5(h)\). If \(d\) is even, define \(\theta(h)\in\mathbb Z/4\mathbb Z\) by
\[
\begin{array}{c|cccc}
h\pmod{20}&\pm1&\pm7&\pm9&\pm3\\\hline
\theta(h)&0&1&2&3.
\end{array}
\tag{21}
\]
Let \(a,b\in\mathbb Z/d\mathbb Z\). For odd \(d\), all \((a,b,h)\) are allowed. For even \(d\), allow precisely those satisfying
\[
a+b\equiv\lfloor\theta(h)/2\rfloor\pmod2.
\tag{22}
\]
As the triples range over the stated finite sets, the exact group on the \(2d\) original roots consists of the permutations
\[
\begin{aligned}
(0,j)&\longmapsto\bigl(s,hj+b+3a+2s\bigr),\\
(1,j)&\longmapsto\bigl(1-s,hj+b-3a-s\bigr),
\end{aligned}
\qquad j\in\mathbb Z/d\mathbb Z.
\tag{23}
\]
Repeated triples giving the same permutation are included only once. Thus (21)–(23) are an exact group formula using integer congruences, with no unresolved field intersection or Galois group in the input. The proof below derives this image from an explicitly determined auxiliary group. The polynomial remains irreducible for every \(d\).

Its order has the following closed form. Put \(g_3=\gcd(d,3)\). For odd \(d\),
\[
|G|=\frac{d^2\varphi(d)}{g_3}
\begin{cases}2,&5\nmid d,\\1,&5\mid d.\end{cases}
\tag{23a}
\]
For even \(d\), put \(c_{20}=4\) if \(20\mid d\), \(c_{20}=2\) if \(5\mid d\) but \(20\nmid d\), and \(c_{20}=1\) if \(5\nmid d\). Then
\[
|G|=\frac{d^2\varphi(d)}{g_3c_{20}}.
\tag{23b}
\]

For example \(d=2\) gives the cyclic group of order four, while \(d=3\) gives a group of order twelve. These examples show why this shape must be separated from (13).

### 2.4 The split quadratic at \(\alpha=1/4\)

The exact factorization is
\[
L_2^{(1/4)}(X^d)=\frac1{32}(4X^d-3)(4X^d-15),
\tag{24}
\]
with both factors irreducible. The group consists of the permutations of the two root orbits
\[
(i,j)\longmapsto(i,hj+u_i),\qquad
u_1,u_2\in\mathbb Z/d\mathbb Z,\quad h\in U_d,
\tag{25}
\]
subject only to
\[
\begin{array}{ll}
(-1)^{u_1+u_2}=\chi_5(h),&2\mid d,\quad5\mid d,\\
(-1)^{u_1}=\chi_3(h),&12\mid d.
\end{array}
\tag{26}
\]
Its order is \(d^2\varphi(d)/2^t\), where \(t\) is the number of applicable lines of (26).

### 2.5 Every linear boundary

For a positive rational \(\rho\) with primitive prime-valuation vector and \(e\mid M\), define
\[
\mathscr B(e,M;\rho)
=\{(k,h)\in(\mathbb Z/e\mathbb Z)\rtimes U_M:\
(-1)^k=\chi_\rho(h)\text{ if }2\mid e\text{ and }D(\rho)\mid M\}.
\tag{27}
\]
No condition is imposed when its hypothesis fails. This is the exact group of \(\mathbb Q(\mu_M,\rho^{1/e})/\mathbb Q\).

If \(n=1\) and \(\alpha\ne-3/4\), the answer is \(\mathscr B(d,d;1+\alpha)\), acting by \(j\mapsto hj+k\). The polynomial is irreducible.

If \((\alpha,n)=(-3/4,1)\), put \(g=\gcd(d,2)\), \(e=d/g\), \(M=d\). The answer is
\[
\mathscr B(e,M;1/2),\qquad j\mapsto hj+2k\pmod d.
\tag{28}
\]
For odd \(d\) the polynomial is irreducible. For \(d=2e\) its two irreducible factors are proportional to \(2X^e-1\) and \(2X^e+1\).

## 3. A local criterion for every radical exponent {#laguerre-tame-prime}

Let \(\alpha=a/b\) be reduced with \(b>0\), and let \(n\ge3\). The following local argument is valid for every such rational shape, including negative parameters in the [half-integral band](laguerre-half-integral-groups.html). Suppose a prime \(q>n\), \(q\nmid b\), and an index \(1\le j<n\) satisfy
\[
q\mid bj+a,\qquad q^2\nmid bj+a.
\tag{29}
\]
There is at most one such index in \(1,\ldots,n\), since \(q>n\). In the monic Laguerre coefficients, every coefficient of \(Y^k\), \(k<j\), has valuation one, and the coefficient of \(Y^j\) is a unit. Thus the Newton polygon has an edge from \((0,1)\) to \((j,0)\), followed by a horizontal edge.

Modulo \(q\), the identity at the negative integral parameter gives
\[
f_{n,\alpha}(Y)\equiv Y^j f_{n-j,j}(Y)\pmod q.
\tag{30}
\]
The second factor has nonzero constant and distinct nonzero roots. Indeed the Laguerre differential equation at a nonzero multiple root would successively force every derivative to vanish. All relevant factorials are invertible because \(n<q\). After adjoining a \(j\)-th root \(\pi\) of the uniformizer \(q\), the substitution \(Y=\pi Z\) followed by division by \(q\) reduces the part with positive valuation to \(a_0+a_j Z^j\) for two nonzero residue classes. It is separable since \(j<q\). Hensel lifting now gives all these roots over an unramified extension of the enlarged field. Conversely their valuation \(1/j\) forces ramification divisible by \(j\). Consequently the splitting-field ramification index is exactly \(j\), and the normalized root valuation vector is
\[
(\underbrace{1,\ldots,1}_{j},0,\ldots,0).
\tag{31}
\]

If the root group is \(S_n\) or \(A_n\), its conjugates include every vector of weight \(j\). Their differences contain every \(e_i-e_k\). Hence, for every prime \(p\),
\[
\prod_i\alpha_i^{a_i}\in L^{\times p}
\quad\Longrightarrow\quad
a_1\equiv\cdots\equiv a_n\pmod p,
\tag{32}
\]
where \(L\) is the splitting field. This holds simultaneously for every prime exponent, including primes dividing the degree.

For all eight shapes and \(n\ge26\), Nagura supplies \(n<q<6n/5\). Choose the unique \(k\in\{1,\ldots,b-1\}\) with \(kq\equiv a\pmod b\), and put \(j=(kq-a)/b\). The bounds \(b\le4\), \(|a|<b\), \(n\ge26\) give \(1\le j<n\). Also \(q^2>bn+a\), proving (29). The finite witness file checks all \(3\le n\le25\). The sole missing pair is (6), treated next. These same witnesses give \(v_q(\lambda)=1\), so \(\lambda\) has primitive valuation vector.

For (6), scale the roots by three. The resulting integral polynomial is
\[
G(Y)=Y^3-21Y^2+84Y-28.
\tag{33}
\]
Its cyclic cubic splitting field is unramified at two. Tame inertia of order three in an abelian extension of \(\mathbb Q_2\) would have to divide \(2-1\), and wild inertia cannot have order three. The two-adic Newton polygon of (33) gives valuations \((1,1,0)\). Its three cyclic conjugates again imply (32). Here \(\lambda=28/27\) is primitive.

## 4. From the original group to the power group

Equation (32) verifies the prime-relation hypothesis of the
[positive-root theorem](positive-root-radical-groups.html#positive-root-radical-groups-theorem).
The proof of that theorem gives, over
\(E=L\mathbb Q(\mu_M,\lambda^{1/e})\), the exact relative group
\[
\operatorname{Gal}\bigl(E(\alpha_i^{1/e}:1\le i\le n)/E\bigr)
=\{u\in(\mathbb Z/e\mathbb Z)^n:\textstyle\sum_i u_i=0\}.
\tag{34}
\]
Its [intersection calculation](positive-root-radical-groups.html#rational-radicals)
gives (4) and (5), with order (8). It remains to identify the cyclic
cubic character, to check degrees one and two, and to supply the
unpowered group (10).

## 5. The cyclic cubic conductor and character

The cubic (33) is irreducible, and its discriminant is \(756^2\), so its splitting field is cyclic of degree three. Only the primes \(2,3,7\) can ramify. The argument in Section 3 excludes two. At seven, (33) is Eisenstein. At three, translation by one gives
\[
G(Y+1)=Y^3-18Y^2+45Y+36.
\tag{35}
\]
Its Newton edge has width three and height two, so three ramifies. A primitive cubic character at seven has conductor seven, and a cubic character of a power of three has conductor nine. This follows directly from the cyclic unit groups. Thus the conductor is \(63\).

There are two cyclic cubic fields of exact conductor \(63\), corresponding to
\[
\log_3(h\bmod7)\pm\log_2(h\bmod9)\pmod3.
\tag{36}
\]
The prime 2 splits in the field of (33). It is unramified, and the unequal root valuations \((1,1,0)\) exclude the only other possibility, inertia degree three. The plus character vanishes at two, since \(\log_3 2=2\) and \(\log_2 2=1\) modulo three. The minus character does not. This proves (7) without relying on a numerical field-identification claim.

## 6. Proof of the quadratic boundary formulas

For (12), the roots are \(A\pm\sqrt A\), with primitive rational norm \(A(A-1)\). For \(\alpha=2/3,-1/4,3/4\), the prime witnesses \(5,3,7\), respectively, give the valuation vector \((1,0)\). For the other two shapes the root ratios are
\[
4+\sqrt{15},\qquad\frac{5+\sqrt{21}}2,
\tag{37}
\]
respectively. These are fundamental units of their real quadratic fields. For the minimal-unit check, use \(x^2-15y^2=\pm1\), respectively \(x^2-21y^2=\pm4\). Negative norm is excluded modulo three and the smallest positive \(y\) gives the displayed unit. Consequently neither ratio is a proper odd-prime power. The same argument applies to (15), whose ratio is the fundamental unit \(2+\sqrt3\).

In all six cases the quadratic fields generated by a root and by the square root of the norm are distinct. For (15) they are \(\mathbb Q(\sqrt3)\) and \(\mathbb Q(\sqrt6)\). Thus the quadratic part of the [positive-root theorem](positive-root-radical-groups.html#norm-descent) proves (13) and (17).

For odd \(d\) the positive \(d\)-th roots of \(\beta_\pm^2\) are the squares of the positive radicals of \(\beta_\pm\), giving (18). Squaring is invertible on \(\mu_d\) and the radicals are recovered using \(\gcd(2,d)=1\). For \(d=2e\), the positive radicals are simply \(\beta_\pm^{1/e}\), so translation by \(u_i\) modulo \(e\) becomes translation by \(2u_i\) modulo \(d\). This gives the same action and the two factors (19).

The two rational radicands \(3/4\), \(15/4\) in (24) have a saturated independent prime-valuation lattice, using the primes three and five. Over a cyclotomic field their only possible relations are quadratic. Their three squareclasses are \(3,15,5\), with conductors \(12,60,5\), respectively. This gives exactly (26). Higher powers introduce no further relations because an irrational real radical of degree greater than two cannot lie in an abelian field. Formula (27) proves all the linear cases.

## 7. Proof of the golden-ratio formula

Set \(F=\mathbb Q(\mu_M)\), \(M=\operatorname{lcm}(2d,5)\), and choose positive radicals
\[
u^d=\phi,\qquad v^d=\delta.
\tag{38}
\]
The group of \(F(u,v)/F\) has order \(d^2\) for odd \(d\), and \(d^2/2\) for even \(d\). Here is a proof covering every exponent.

Put \(L=\mathbb Q(\sqrt5)\). The unit \(\phi\) is a fundamental unit of \(\mathbb Q(\sqrt5)\), and \(\operatorname N(\phi)=-1\), \(\operatorname N(\delta)=-5/16\). For an odd prime \(p\), a relation \(\phi^a\delta^b\in L^{\times p}\) forces \(p\mid b\) by taking norms, and then \(p\mid a\) by the fundamental-unit property. It persists over the abelian extension \(F/L\) by [odd-prime descent](positive-root-radical-groups.html#cyclotomic-descent). Thus there are no odd-prime relations.

Both \(\phi\) and \(\delta\) have a negative real conjugate. Neither can be a square in an abelian extension of \(\mathbb Q\), since a square root at the chosen positive embedding would be real and complex conjugation would commute with every embedding. Their product has a square root in
\[
T=\mathbb Q(\mu_{20})^+.
\tag{39}
\]
Indeed
\[
\beta_+=\sqrt{\alpha_+}
=\frac12\cot\frac{\pi}{10}
=\frac{i}{2}\frac{\zeta_{10}+1}{\zeta_{10}-1},
\qquad \sqrt{\phi\delta}=\beta_+/\phi.
\tag{40}
\]
The polynomial \(f_{2,-3/4}(X^2)\) is irreducible of degree four and has \(\beta_+\) as a root, so (40) proves that its field is exactly (39), a real cyclic quartic field of conductor twenty. Therefore the sole nontrivial square relation between \(\phi,\delta\) over \(F\) occurs exactly when \(20\mid M\), that is, when \(d\) is even, and it is the diagonal relation.

There is no lift of this relation to a fourth-power relation with odd exponents. If \(a,b\) are odd, the positive square root of \(\phi^a\delta^b\) is
\[
\sqrt{\phi\delta}\,\phi^{(a-1)/2}\delta^{(b-1)/2}.
\tag{41}
\]
The nontrivial automorphism of \(T/L\) changes its sign, while fixing the two factors from \(L\). A positive real square in an abelian field cannot have a negative conjugate. Dividing out common powers of two now shows that the entire relation module modulo \(2^k\) is \(\{0,(2^{k-1},2^{k-1})\}\). Combining prime powers proves the asserted degrees.

The field \(F(u,v)\) is normal over \(\mathbb Q\), because a conjugation of \(L\) sends
\[
\phi\mapsto-\phi^{-1},\qquad \delta\mapsto-\delta,
\tag{42}
\]
and \(\mu_{2d}\subset F\). Its automorphisms are exactly
\[
u\mapsto\zeta_{2d}^{s}\zeta_d^a u^{(-1)^s},\qquad
v\mapsto\zeta_{2d}^{s}\zeta_d^b v,
\tag{43}
\]
together with \(h\) on \(\mu_M\). The conductor-twenty action on the four real conjugates of \(\beta_+\) is
\[
\beta_+\longmapsto\beta_-, -\beta_+, -\beta_-\quad
\text{for }\theta=1,2,3,
\tag{44}
\]
which follows directly by applying \(h\) to (40), and gives table (21). Applying (43) to the sole square-root relation \((uv)^{d/2}=\sqrt{\phi\delta}\) gives exactly (22). There are \(\varphi(M)d^2/\gcd(d,2)\) allowed triples, matching the field degree. Thus every allowed triple occurs.

The original roots are
\[
vu^3\zeta_d^j,\qquad vu^{-3}\zeta_d^j.
\tag{45}
\]
Substitution in (43) gives precisely (23). The group of the original splitting field is the faithful permutation image on these roots. This proves the formula including every possible overlap of the auxiliary constants and radicals, even if the auxiliary field is larger than the splitting field.

For completeness, the order can be counted directly in this image. The translation map is \((a,b)\mapsto(b+3a,b-3a)\), with Smith invariants \(1,6\). For odd \(d\) its image has size \(d^2/g_3\), and the distinct pairs \((h\bmod d,\chi_5(h))\) have size \(\varphi(d)\) or \(2\varphi(d)\) according as \(5\mid d\) or not. For even \(d\), the kernel of that translation map has size \(2g_3\) and lies entirely in the even-sum parity class. Its image from either allowed parity class has size \(d^2/(4g_3)\). The remaining distinct data are \((h\bmod d,\theta(h))\), whose number is \(4\varphi(d)/c_{20}\), since the cyclic quartic field (39) intersects \(\mathbb Q(\mu_d)\) in degree \(c_{20}\). This proves (23a)–(23b).

## 8. Irreducibility and the original groups

[Laishram and Shorey, Theorem 1](https://arxiv.org/pdf/1306.0736), in the ordinary variable, supplies every \(n\ge1\) in the eight shapes, with the sole split quadratic \((\alpha,n)=(1/4,2)\). We use only the ordinary-variable assertion of that theorem. For example \(L_1^{(-3/4)}(X^4)=1/4-X^4\) factors. For all other cores with primitive norm \(\lambda\), if \(\gamma^d=\alpha_i\) and \(t=[\mathbb Q(\gamma):\mathbb Q(\alpha_i)]\), then
\[
\operatorname N(\gamma)^d=\lambda^t.
\tag{46}
\]
The gcd of the rational prime valuations of \(\lambda\) is one, so \(d\mid t\), hence \(t=d\). This proves every-power irreducibility. The only nonprimitive norms among the irreducible cores correspond to (19) and (28), already factored above. Every displayed factor in those cases has primitive norm.

For \(n>1325\), Saradha and Shorey's Theorem 1.4, as quoted on
[p. 8 of Laishram](https://hrj.episciences.org/1317/pdf), gives \(S_n\)
for all eight shapes. Its thresholds are \(876\) and \(1325\)
for denominators three and four, respectively.

For the finite range, one convenient test uses a prime
\(p>\max(b,n/2)\) with \(p\le n-3\). Choose \(1\le r<b\)
such that \(rp\equiv a\bmod b\) and require
\((r+b)p\ge a+b+nb\). Then \(j=(rp-a)/b\) satisfies
\(n-p<j\le p\), and \(bj+a\) is the only term divisible by \(p\)
in the product, with valuation one. In
\[
b^n f_{n,\alpha}(Z/b)
=\sum_{k=0}^n(-1)^{n-k}\binom nk
  \left(\prod_{t=k+1}^n(bt+a)\right)Z^k
\]
the constant term has valuation one, the coefficients of degrees below \(p\)
are divisible by \(p\), and the coefficient at \(p\) is a unit.
Indeed the binomial coefficient supplies the required divisibility
for \(n-p<k<p\). The resulting slope \(-1/p\) forces the local
splitting degree to be divisible by \(p\). Cauchy's theorem gives a
\(p\)-cycle since \(2p>n\). This is the criterion in Laishram's
Lemma 2.2, now applied only to explicitly witnessed pairs.

The accompanying program `verify_third_quarter_groups.py` reconstructs the complete data file `third_quarter_group_certificates.json` with 183 tame-prime witnesses for \(3\le n\le25\), the 200 exact small norms, 10,478 witnesses for Laishram's Newton-prime criterion in \(14\le n\le1325\), and 106 finite group records covering all remaining small cases. Every stored finite-field factor is independently checked by the Frobenius irreducibility criterion, and its product is checked against the original polynomial modulo the listed prime. The square-discriminant computation through degree 1325 gives exactly the cyclic cubic, the two alternating cases in (10), and the split quadratic (24).

Ordinary irreducibility gives transitivity. A prime cycle of length strictly between \(n/2\) and \(n-2\) rules out a nontrivial block system because each possible proper block has size at most \(n/2\), and the size of any moved block would have to divide the cycle length. Jordan's theorem then gives alternating containment. In degrees four through seven, the records instead supply a three-cycle in degree four, a transposition in prime degree five, a five-cycle and a transposition in degree six, and a three-cycle in prime degree seven. A transitive group containing an \((n-1)\)-cycle is doubly transitive. A primitive group containing a transposition is symmetric. The discriminant decides between alternating and symmetric whenever alternating containment is used. The cubic cases are decided directly by their discriminants.

The independent coefficient check in `verify_laguerre_third_quarter_packets.py` repeats the local test (29) across all \(488\) pairs in \(4\le n\le64\). The main program also checks the cubic identities (33), (35), and verifies closure, transitivity and the order of the golden-ratio permutation image for eleven representative powers, including powers divisible by two, three, five, and twenty. The proofs above and the published group theorem in large degree cover all exponents and degrees beyond these finite checks.

## Sources

- S. Laishram and T. N. Shorey, *Irreducibility of generalized Hermite–Laguerre polynomials III*, Journal of Number Theory 164 (2016), 303–322, Theorem 1, [published article](https://doi.org/10.1016/j.jnt.2016.01.003), [author version](https://arxiv.org/abs/1306.0736). Only the ordinary-variable irreducibility assertion is used.
- S. Laishram, *On the Galois groups of generalized Laguerre polynomials*, Hardy–Ramanujan Journal 37 (2014), 8–12, [article](https://hrj.episciences.org/1317/pdf). The prime-cycle criterion is Lemma 2.2. The discriminants are recomputed here, including the cyclic cubic in (11).
- N. Saradha and T. N. Shorey, *Squares in blocks from an arithmetic progression and Galois group of Laguerre polynomials*, [International Journal of Number Theory 11 (2015), 233–250](https://doi.org/10.1142/S1793042115500141). This supplies the unbounded base-group range quoted and used in Laishram's proof.
- J. Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy 28 (1952), 177–181, [article](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf).
- [Positive-root radical groups](positive-root-radical-groups.html) proves the common facts about Kummer kernels, rational binomials and quadratic intersections.
