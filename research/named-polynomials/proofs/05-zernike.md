# Radial Zernike polynomials

Let $a,k$ be nonnegative integers, $n=a+2k$, and use the normalization $R_n^a(1)=1$. The radial Zernike polynomial has a forced factor $r^a$. Its nonzero-root factor is
$$R_{a+2k}^a(r)/r^a=Q_{k,a}(r^2),\qquad Q_{k,a}(Y)=P_k^{(0,a)}(2Y-1).$$
At $k=0$ the quotient is 1. The following arguments determine the signed group at a free Jacobi parameter, reduce every numerical irreducibility problem to its squared coordinate, and classify both properties throughout the first two radial degrees. The numerical and parameter-field results refer to different ground fields. [Radial convention](https://mathworld.wolfram.com/ZernikePolynomial.html); [Jacobi coefficient formulas](https://dlmf.nist.gov/18.5).


## Transfer of irreducibility at every integral parameter {#proof-zernike--transfer-of-irreducibility-at-every-integral-parameter}


The $k$ roots of $Q_{k,a}$ are distinct and belong to $(0,1)$ by Jacobi orthogonality. Their product is
$$D=\frac{\binom{k+a}{k}}{\binom{2k+a}{k}}
=\frac{(a+1)(a+2)\cdots(a+2k)}{((a+k+1)\cdots(a+2k))^2}.$$
For $a\ge0,k\ge1$ this is nonsquare by the Erdős–Selfridge theorem on products of consecutive positive integers (at $a=0$ one may use Bertrand's postulate for $(2k)!$). If $Q$ is irreducible and $u$ is a root, $N_{\mathbb Q(u)/\mathbb Q}(u)=D$. A square in the root field would have square norm. Hence $X^2-u$ is irreducible over $\mathbb Q(u)$, and a square root of $u$ has degree $2k$ over $\mathbb Q$. Conversely any factorization of $Q$ gives one after substitution. This proves an equivalence for all the integer parameters. [Erdős–Selfridge](https://doi.org/10.1215/ijm/1256050816).


## The parameter-field group {#proof-zernike--the-parameter-field-group}


For every $k\ge1$, the polynomial $Q_{k,a}(r^2)$ over $\overline{\mathbb Q}(a)$, and hence over $\mathbb Q(a)$, has group $W_k=C_2^k\rtimes S_k$. Here $a$ is indeterminate and the polynomial under discussion is the Jacobi expression displayed above.

The coefficient of $Y^j$ is
$$(-1)^{k+j}\binom{k+a}{k-j}\binom{k+a+j}{j}.$$
At $a=-h$, for $1\le h\le k$, the leading coefficient is nonzero. The coefficients of powers $j<h$ vanish to order one, and those of powers $j\ge h$ are units. The specialization is $Y^hP_{k-h}^{(0,h)}(2Y-1)$, as follows from the coefficient formula. The second factor has distinct nonzero roots. Over the complete discrete valuation ring in $a+h$, divide by the leading unit and apply Hensel factorization to $Q(r^2)$. The degree-$2h$ factor above zero is Eisenstein. All other roots lift separately over algebraically closed constants. In characteristic zero inertia is tame, so it supplies a single $2h$-cycle fixing every other root. Its action on pairs is an $h$-cycle. For $k\ge3$ the choices $h=k,k-1,2$ show that the action on pairs is transitive, that a point stabilizer is transitive on the remaining points, and that it contains a transposition. Consequently it is $S_k$. For $k=2$ the choice $h=2$ already suffices; $k=1$ is automatic. The choice $h=1$ yields a single flip. Its conjugates generate all $k$ independent flips, giving the asserted group.


## All numerical parameters in radial degrees two and four {#proof-zernike--all-numerical-parameters-in-radial-degrees-two-and-four}


At $k=1$ the residual is $(a+2)r^2-(a+1)$, irreducible with group $C_2$ by the norm argument. At $k=2$ put $t=2a+5$ and write
$$P_j+U_j\sqrt2=(3+2\sqrt2)^j\qquad(j\ge0).$$
The following table is exhaustive for $a\ge0$. Here $D_8$ is the dihedral group of order eight.

| Condition on $t$ | Rational factorization of $R_{a+4}^a/r^a$ | Group on the four roots |
|:---|:---|:---|
| $t=P_j$ for some $j\ge2$ | Two irreducible quadratics | $C_2\times C_2$ |
| $t=3P_j$ for some $j\ge1$ | Irreducible | $C_4$ |
| Every other $t$ | Irreducible | $D_8$ |

Twice the folded quadratic is $(a+3)(a+4)Y^2-2(a+2)(a+3)Y+(a+1)(a+2)$. Its discriminant class is $\Delta=2(a+2)(a+3)$. If $\Delta$ is nonsquare, the norm argument proves irreducibility. Over $K=\mathbb Q(\sqrt\Delta)$ write $u,v$ for the folded roots. Both are nonsquares in $K$ and $uv=D$. If $D$ is nonsquare in $K$, the two square classes are independent and the group has order eight. If $D$ is square in $K$, its rational square class must equal $\Delta$ since $D$ is nonsquare in $\mathbb Q$. The kernel then consists of the simultaneous flip. Any lift of the conjugation swapping $u,v$ acts nontrivially on $\sqrt{uv}$, hence changes an odd number of signs. Its square flips both pairs, making the group cyclic of order four. The class of $D\Delta$ is $2(a+1)(a+4)$.

When $\Delta$ is a square put $h=a+2$ and $v_0=\sqrt{2h(h+1)}/h$. The folded roots are obtained by substituting $w=v_0,-v_0$ into $(w+2)/(w(w+1))$. If this were a rational square, $w(w+1)(w+2)$ would be a nonzero square $z^2$. This gives the point $(w+1,z)$ on $z^2=x^3-x$ with $z\ne0$. The usual rational right triangle with legs $|(x^2-1)/z|$ and $|2x/z|$ would have area one, contradicting Fermat's theorem. Thus the two rational roots are nonsquares. Their product is nonsquare as well, so their two square classes are independent. [Fermat's theorem and the elliptic curve](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/congnumber.pdf).

Finally, the condition that $\Delta$ is a square is $t^2-2y^2=1$. The positive solutions are precisely the powers displayed in the table. The condition that $2(a+1)(a+4)$ is a square is $t^2-2y^2=9$. Reduction modulo 3 forces $3\mid t,y$, reducing this second equation to the same Pell equation. These cases are disjoint because $D$ is nonsquare. For example $a=0$ gives $D_8$, $a=2$ gives $C_4$, and $a=6$ gives $45r^4-72r^2+28=(3r^2-2)(15r^2-14)$ and group $C_2\times C_2$.


## Exact groups in a finite rectangle {#proof-zernike--exact-groups-in-a-finite-rectangle}


For all $1\le k\le12$ and $0\le a\le150$, the arithmetic of all $1,812$ radial residuals is determined. The certificate file stores the factor degrees of the folded polynomial and modular primes for the following description.

- In 1,793 cases the group is $W_k$ and the residual is irreducible. The signed prime tests give $S_k$ on the pairs and an odd-weight flip (of weight less than $k$ when $k>1$), as explained in the Taylor chapter.
- At $k=2$ the remaining $a$ are $2,23,146$ (cyclic quartics), and $6,47$ (two quadratics with group $C_2^2$).
- At $(k,a)=(3,4),(3,70)$ the folded cubic is irreducible with square discriminant, so its group is $A_3$. The flip witnesses at 23 and 7, respectively, have weight one. Thus both groups are $C_2^3\rtimes A_3$.
- At $(4,6)$ and $(10,6)$ the action on pairs is $S_k$. The root product and the folded discriminant have the same nonsquare rational class. The finite primes 41 and 53 give proper flip weights two and four respectively. Conjugation generates the entire even-weight subspace. Equality of the two sign characters gives exactly the subgroup $\{(v,\pi):(-1)^{\sum v_i}=\operatorname{sgn}\pi\}$ at these two pairs.
- At $a=0$, for each $3\le k\le12$ put $m=\lfloor k/2\rfloor$. The group on the signed radial roots is $C_2^k\rtimes W_m$. Here $W_m$ permutes the $m$ unordered pairs $\{Y,1-Y\}$ and fixes the central $Y=1/2$ when $k$ is odd. For even $k$ the residual is irreducible. For odd $k$ its rational factor degrees are $2$ and $2(k-1)$.

To verify the last line use $T=2Y-1$. The ordinary Legendre polynomial has the form $T^{k\bmod2}H(T^2)$. The recorded modular tests on $H$ give the full $W_m$ on the noncentral $Y$ roots. To recover the sign kernel above those $Y$ roots use unramified primes and factor $Q(Y)$ there. If $M$ is the least common multiple of all factor degrees, $\mathrm{Frob}^M$ is a pure flip vector. Its value on a degree-$d$ factor $h$ is one precisely when $M/d$ is odd and $(-1)^d h(0)$ is nonsquare. At a given prime the companion factor for the reflection $Y\mapsto1-Y$ is $(-1)^d h(1-Y)$. A self-companion factor of even degree contributes $d/2$ pairs with equal coordinates. Two exchanged factors of degree $d$ contribute $d$ pairs with the two computed coordinates. The central factor, when present, gives its own coordinate. This recovers the vector up to the known $W_m$ action and determines the vector space spanned by its conjugates. The recorded witnesses span $\mathbb F_2^k$ in each of the ten cases. Consequently the group is the whole preimage of $W_m$. The two orbits in odd degree are the two square roots of $1/2$ and all remaining roots. No coefficients were rounded in these tests.


### Zernike and one-parameter Jacobi polynomials: specialization in integer parameters {#proof-zernike--zernike-and-one-parameter-jacobi-polynomials-specialization-in-integer-parameters}


Let $Q_{k,a}(Y)=P_k^{(0,a)}(2Y-1)$, and consider the Zernike radial residual $Q_{k,a}(X^2)$ after removing its forced power of $X$. Write $W_k=C_2^k\rtimes S_k$ for the group acting by permutations of the root pairs and independent changes of their signs.

**Theorem.** For every fixed $k\ge4$, all sufficiently large nonnegative integers $a$ give an irreducible radial residual with splitting group $W_k$. For fixed $k=3$ and all sufficiently large $a$, the splitting group is $C_2^3\rtimes A_3$ if $6(a+2)(a+5)$ is square, and $W_3$ otherwise. Both outcomes occur infinitely often. At $k=2$, when the folded quadratic splits, the signed residual always has group $C_2^2$.

Here is the specialization argument, also valid for more Jacobi families. Fix a rational number $\alpha>-1$, and write $Q_{k,a}^{[\alpha]}(Y)=P_k^{(\alpha,a)}(2Y-1)$. Over characteristic zero with $a$ independent, its squared-argument polynomial has geometric and arithmetic group $W_k$. The Taylor expansion around $Y=0$ is
$$Q_{k,a}^{[\alpha]}(Y)=\sum_{j=0}^k(-1)^{k+j}\binom{k+a}{k-j}\binom{k+\alpha+a+j}{j}Y^j.$$
At $a=-h$, $1\le h\le k$, coefficients of degrees $j<h$ vanish to exact order one, while those with $j\ge h$ are nonzero. The residual polynomial after the $Y^h$ factor is a nonzero constant times $P_{k-h}^{(\alpha,h)}(2Y-1)$, whose simple zeros are in $(0,1)$ by Jacobi orthogonality. The coefficient conditions and Hensel's lemma imply that inertia is a single $2h$-cycle on the $2k$ signed roots, fixing all other signed roots; its image on pairs is an $h$-cycle. The $k$-cycle and $(k-1)$-cycle give double transitivity of the pair action for $k\ge3$, and the $2$-cycle gives $S_k$. Degree $k\le2$ is immediate. At $h=1$ one individual flip then gives all the others by conjugation. The generic pair and signed actions are therefore $S_k$ and $W_k$.

For specialization at $a=\infty$, put $t=1/a$ and $Y=1-tz$. The expansion
$$P_k^{(\alpha,a)}(2Y-1)=\sum_{j=0}^k\binom{k+\alpha}{k-j}\binom{k+\alpha+a+j}{j}(Y-1)^j$$
gives $P_k^{(\alpha,1/t)}(1-2tz)\to L_k^{(\alpha)}(z)$ at $t=0$. The roots of the latter are distinct. All $k$ rescaled roots $z_i$ lift in $\overline{\mathbb Q}[[t]]$ by Hensel. Thus each $Y_i=1-tz_i$ and each of its two square roots have unramified expansions over algebraically closed constants at infinity. The regular splitting cover for the signed polynomial is unramified over infinity.

For any subgroup $M<W_k$ let $C_M$ be the smooth projective curve of the fixed field of $M$. It has $[W_k:M]$ distinct geometric points above $a=\infty$. At all unbranched rational $a$, having specialized splitting group conjugate to a subgroup of $M$ gives a rational point of $C_M$ in that fiber: in the action on cosets a rational point is a fixed coset. The normalization of $\mathbb Q[a]$ in the fixed field is finite, and its generators are integral over $\mathbb Z[1/N_k,a]$ after clearing the finitely many denominators in their monic equations. At a rational point above an integer $a$, the generator values are therefore $S$-integers for a fixed finite set $S$ of primes. For $[W_k:M]\ge3$ the affine curve obtained by deleting the fiber above infinity has at least three geometric points at infinity. [Siegel's integral-point theorem](https://doi.org/10.1007/s00209-022-03030-7) gives only finitely many such integer specializations. There are finitely many subgroups to consider. No effective size for this exceptional set is asserted.

For $k\ge2$ the only index-two subgroups are the kernels of the characters corresponding to the product $N$ of the $Y$-roots, their discriminant $D$, and $ND$. Indeed symmetry forces a sign character on the flips to treat them all alike. Up to rational function squares, these classes are
$$
N\sim\prod_{j=1}^k(a+j)(a+k+\alpha+j),\qquad
D\sim c_{k,\alpha}\prod_{j=1}^k(a+j)^{j-1}(a+k+\alpha+j)^{k-j},
$$
where $c_{k,\alpha}=\prod_{j=1}^k j^{j-2k+2}(j+\alpha)^{j-1}\ne0$ is rational. The first equality follows from the constant and leading coefficients. The second is [the Jacobi discriminant, Szegő §6.71](https://doi.org/10.1007/s00365-023-09673-x); introducing $2Y-1$ cancels the displayed power of two in the standard formula. The $2k$ linear factors are distinct since $\alpha>-1$. Consequently the square classes of $N,D,ND$ have respectively $2k,2\lfloor k/2\rfloor,2k-2\lfloor k/2\rfloor$ distinct linear factors. For $k\ge4$ all three are at least four. The corresponding squarefree hyperelliptic equations have genus at least one and, by Siegel, only finitely many integral $a$ give a square in any of the three classes. If a rational square root exists, multiplying by the fixed common denominator of the coefficients puts its value in a fixed $S$-integer ring, as required. Hence $W_k$ occurs for all sufficiently large integers $a$, for every fixed rational $\alpha>-1$ and $k\ge4$.

For $k=3$ the squarefree parts of $N,ND$ still have at least four factors. Only $D$ remains. In the Zernike case $\alpha=0$, $c_{k,0}\sim k!$, so $D\sim6(a+2)(a+5)$. Except at finitely many integers the specialized group is therefore $W_3$ or exactly the kernel $C_2^3\rtimes A_3$ of the pair sign. The entire nonnegative integer locus with $D$ square is
$$(2a+7)+s\sqrt6 =3(5+2\sqrt6)^m,\quad m\ge1.$$
Indeed if $z^2=6(a+2)(a+5)$ then $3\mid z$ and with $x=2a+7$, $s=z/3$, one has $x^2-6s^2=9$. Reduction modulo $3$ gives $3\mid x$, and then the equation gives $3\mid s$. Thus $(x/3)^2-6(s/3)^2=1$. Its fundamental positive solution is $(5,2)$, so all positive solutions are as displayed. Conversely these solutions give odd $x$, even $s$ and $6(a+2)(a+5)=9s^2$; the term $m=0$ gives $a=-2$ and all $m\ge1$ give $a\ge0$. Infinitely many nonsquares are furnished by taking $a\equiv0\pmod5$ with $5\parallel a+5$, for example $a=25u$; then the displayed product has odd $5$-adic valuation. The finitely many smaller integral parameters are a separate question.

**Exact split case for $k=2$, $\alpha=0$.** Put $n=a+2$. If the folded discriminant $2n(n+1)$ is square, put $u=\sqrt{2n(n+1)}/n$, so $\sqrt2<u\le\sqrt3$ and $n=2/(u^2-2)$. The two rational folded roots are
$$\frac{u+2}{u(u+1)},\qquad \frac{2-u}{u(u-1)}.$$
The second is the first expression evaluated at $-u$. If either were square, replacing $u$ by $-u$ for the second would give $v^2=u(u+1)(u+2)=(u+1)^3-(u+1)$ for nonzero rational $v$. A point $(x,v)$ of this curve with $v\ne0$ gives a rational right triangle of area $1$ with legs $|(x^2-1)/v|$ and $|2x/v|$, contradicting [Fermat's theorem, Conrad, §2](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/congnumber.pdf). Hence neither folded root is square. Their product is nonsquare by the Erdős–Selfridge theorem since its square class is that of $2k$ consecutive positive integers. The two nontrivial square classes are distinct and thus independent, so the signed group is $C_2^2$.


### Cofinite rational specializations for shifted Jacobi polynomials with squared argument {#proof-zernike--cofinite-rational-specializations-for-shifted-jacobi-polynomials-with-squared-argument}


Fix a rational number $\alpha>-1$ and an integer $k\ge6$. For all but finitely many $a\in\mathbb Q$, the polynomial
$$P_k^{(\alpha,a)}(2X^2-1)$$
is irreducible and has Galois group $W_k=C_2^k\rtimes S_k$ in its natural signed action. The folded polynomial $P_k^{(\alpha,a)}(2Y-1)$ then has group $S_k$. The case $\alpha=0$ is the Zernike radial residual. For $k=5$ the same analysis gives all but finitely many rational parameters group $W_5$ or the subgroup $C_2^5\rtimes A_5$, with the second group occurring precisely when the folded discriminant specializes to a square outside that finite exceptional set. No effective size or complete enumeration of the finite exceptional sets follows from this proof.

Let $a$ be an indeterminate. The generic geometric and arithmetic groups are $W_k$ by the negative cycles described in the accompanying integral-specialization proof. Write $g_h$ for the conjugacy class in $W_k$ of one negative $h$-cycle, fixing all other signed roots. On the signed roots it is a single $2h$-cycle, on the underlying pairs one $h$-cycle. All such elements are conjugate in $W_k$: flip changes along the $h$-cycle can be moved successively around it by relabeling the signs in the individual pairs; the odd parity of the cycle is their single invariant. For every $1\le h\le k$, one branch point of type $g_h$ is $a=-h$.

There is a second branch point of the same type. For $1\le j\le k$ let $a_0=-k-\alpha-j$, $h=k-j+1$. In the expansion around $Y=1$,
$$P_k^{(\alpha,a)}(2Y-1)=\sum_{l=0}^k\binom{k+\alpha}{k-l}\binom{k+\alpha+a+l}{l}(Y-1)^l,$$
the coefficients for $l\ge j$ have order exactly one in $a-a_0$ (the product defining the second binomial has one zero), and those with $l<j$ are nonzero. Thus the specialized polynomial has degree $j-1$. It is a nonzero multiple of $P_{j-1}^{(\alpha,a_0)}(2Y-1)$, by interchanging the two upper parameters $-k,1-j$ in the terminating hypergeometric series. The residual roots are simple since the Jacobi discriminant for degree $j-1$ has no zero factor. In that formula $l+a_0\ne0$ and $(j-1)+l+\alpha+a_0=l-k-1\ne0$ for $1\le l\le j-1$. The constant value of the original polynomial at $Y=0,a=a_0$ is $(-1)^k\binom{-\alpha-j}{k}\ne0$. Thus its finite roots are all nonzero, with both of their square roots lifting unramified. In the reciprocal of the coordinate $Y-1$, the leading coefficient of the original polynomial has order one and the coefficient of degree $j-1$ is a unit. So the remaining $h$ roots each have valuation $-1/h$, by the single primitive Newton segment. In $X$ the $2h$ square roots each have valuation $-1/(2h)$. Over the completed parameter field with algebraically closed constants, the denominator $2h$ forces ramification index divisible by $2h$ for any one of these roots. Since there are $2h$ of them, tame inertia cycles them all. This gives the second $g_h$. All $2k$ branch parameters in these two sets are distinct because $\alpha>-1$.

Take an arbitrary subgroup $M<W_k$ of index $m\ge3$ and the smooth projective connected curve $C_M$ of its fixed field over $\mathbb Q(a)$. The regularity from geometric and arithmetic equality means that $C_M$ is geometrically connected, with degree $m$ projection to the parameter line. For a group element $g$ put $i(g)=m-\#\{\text{cycles of }g\text{ on }W_k/M\}$. In characteristic zero Riemann–Hurwitz, using the two branch points of each type and allowing any additional ramification, gives
$$g(C_M)\ge1-m+\sum_{h=1}^k i(g_h).$$
Here $i$ is constant on conjugacy classes. There is no need to arrange a simultaneous generating branch-cycle tuple with prescribed representatives. For the following inequality on indices choose any convenient representatives of $g_1,g_2,g_k$: take one coordinate flip, a signed adjacent transposition with one flip, and a signed $k$-cycle with underlying cycle $(1\,2\cdots k)$. They generate $W_k$ since conjugation of the first flip by the $k$-cycle gives every flip, and the projected adjacent transposition and $k$-cycle generate $S_k$. Their coset actions generate a transitive subgroup. Each permutation of index $i$ can be written as a product of $i$ transpositions. The graph formed by all these transpositions on the $m$ cosets must be connected; hence $i(g_1)+i(g_2)+i(g_k)\ge m-1$.

For $3\le h\le k-1$, $i(g_h)\ge1$. Indeed let $N$ be any normal subgroup of $W_k$ containing a representative with cycle permutation $\sigma$. Commutators with coordinate flips contain flips on pairs of positions $(i,\sigma(i))$. Since $\sigma$ moves some position, conjugation in $W_k$ shows that $N$ contains the even-weight flip group $V^+$. In $W_k/V^+\cong C_2\times S_k$ the image of $N$ then contains $(1,\sigma)$. Commutators with the $S_k$-factor give a nontrivial normal subgroup of $A_k$ in $\{0\}\times A_k$: at least one commutator is nonidentity since $\sigma$ is noncentral, and its normal closure is still in $A_k$. For $k\ge5$ simplicity gives all of $\{0\}\times A_k$. Thus $N$ contains the derived subgroup of $W_k$ and one more nonzero class in its abelianization $C_2^2$, so $[W_k:N]\le2$. This rules out $g_h$ lying in the core of an index-$m\ge3$ subgroup, proving the index estimate. Combining the two estimates gives
$$g(C_M)\ge k-3\ge2\qquad(k\ge5).$$
By [Faltings's theorem](https://www.mat.uniroma3.it/users/caporaso/ColloquimDG.pdf#page=3) each such $C_M$ has only finitely many rational points, hence only finitely many rational unramified parameters can have a specialization group conjugate into any of these subgroups. The latter implication holds since a fixed coset in the unramified fiber is equivalent to a rational point on $C_M$ above the parameter. There are only finitely many subgroups of $W_k$.

For subgroups of index two, the three nontrivial characters are total flip, pair parity and their sum. The corresponding square classes are $N,D,ND$ as in the integral proof. Their numbers of distinct finite linear factors of odd multiplicity are $2k,2\lfloor k/2\rfloor,2k-2\lfloor k/2\rfloor$, all even, with no other geometric branch points. A double cover with $b$ branch points has genus $(b-2)/2$. For $k\ge6$ all three genera are at least two and Faltings excludes infinitely many rational specializations into any of them. Thus all but finitely many rational $a$ give $W_k$. For $k=5$ only the folded-discriminant character has genus one: after excluding a finite set all specializations have one of the two asserted groups. In particular, no statement about the rational rank of that elliptic curve is needed. The argument for integral parameters gives the stronger unrestricted $W_k$ conclusion there for $k=4,5$ as well.
