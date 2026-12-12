# Binomial Taylor sections at fifths

## 1. Factorization and full group {#taylor-fifth-power-groups-theorem}

For \(s=a/5\), \(a\in\{\pm1,\pm2,\pm3,\pm4\}\), put
\[
 B_{s,n}(X^d)=\sum_{j=0}^n\frac{(s)_j}{j!}X^{dj},
 \qquad n,d\ge1 ,
\]
using rising factorials. The [factorization theorem for fifths](fifth-taylor-powers.html#fifth-taylor-powers-theorem)
gives irreducibility over \(\mathbb Q\) throughout this range except
for two quadratic seeds. For every \(d\),
\[
\begin{aligned}
 B_{-1/5,2}(X^d)&=-\tfrac1{25}(2X^d-5)(X^d+5),\\
 B_{-2/5,2}(X^d)&=-\tfrac1{25}(3X^d-5)(X^d+5).
\end{aligned}
\]
Each displayed factor is irreducible by Eisenstein at five.

For \(n\ge4\), let \(H=S_n\) except that \(H=A_n\) exactly when
\(n\) is even and \((-1)^{n/2}a(a+5n)\) is square. Take
\[
 c_n=\frac{(s)_n}{n!},\qquad
 \lambda=\frac{(-1)^n}{c_n},\qquad
 \Delta=(-1)^{n(n-1)/2}\frac{s(s+n)^{n-1}}{c_n^n}.
\]
The full action on \(nd\) roots is
\((i,j)\mapsto(\sigma(i),zj+b_i)\), with the
[signed-norm conditions](taylor-signed-norm-groups.html#signed-norm-formula)
for these data and \(h=1\), of order
\(|H|d^n\varphi(2d)/(\varepsilon J\kappa)\).
The [complementary-cycle proof](taylor-small-denominator-witnesses.html#denominator-criterion)
establishes the group on blocks, primitivity of the norm and every
prime radical hypothesis, including the alternating sextic at
\(a=-3\). The same proof and the
[change-of-scale lemma](taylor-signed-norm-groups.html#rational-rescaling)
allow \(B_{s,n}(cX^d)\) for \(n\ge4,c\in\mathbb Q^\times\), with
norm data recomputed from \(\lambda/c^n\).

## 2. The two split seeds as joint groups {#fifths-joint}

Let \(k=2\) or \(3\) be the leading coefficient of the first linear
factor before the power substitution. Both blocks can be handled
together with positive rational numbers \(v_1=5/k\), \(v_2=5\).
Set \(M=2d\) and
\[
 \mathcal A=
 \begin{cases}
 \{u\in\mathbb F_2^2:D(v_1^{u_1}v_2^{u_2})\mid M\}&2\mid d,\\
 \{0\}&2\nmid d.
 \end{cases}
\]
Here \(D\) denotes the fundamental discriminant, equal to one for a
square, and \(\chi_v\) its quadratic character. Use
\(z\in(\mathbb Z/M\mathbb Z)^\times\) and \(t_i\in\mathbb Z/d\mathbb Z\),
subject to
\[
 (-1)^{u_1t_1+u_2t_2}=\chi_{v_1^{u_1}v_2^{u_2}}(z)
 \qquad (u\in\mathcal A).
\]
The whole group is the image under the two actions
\[
 (1,j)\mapsto(1,zj+t_1),\qquad
 (2,j)\mapsto(2,zj+t_2+(z-1)/2).
\]
In particular no disjointness of splitting fields is assumed.

Indeed, after adjoining \(\mu_M\) the splitting field is
\(\mathbb Q(\mu_M,v_1^{1/d},v_2^{1/d})\) with both radicals chosen
positive. Label the first block by \(\zeta_d^j v_1^{1/d}\) and the
second by \(\zeta_d^j\zeta_{2d}v_2^{1/d}\). The valuation matrix
at \(5,k\) has determinant \(1\). If a product
\(v_1^{a_1/d}v_2^{a_2/d}\) lies in the cyclotomic field, all its
conjugates are real, so its square is rational. Thus \(d\mid2a_i\)
for both indices. Exactly the stated quadratic relations remain by
the conductor criterion. Kummer duality gives
\(d^2/|\mathcal A|\) lifts for each \(z\), the precise number of
allowed shifts. The image removes any automorphism fixing both blocks
pointwise.

## 3. All other small degrees

For \(n=1,2,3\) take the actual roots of \(B_{a/5,n}\) in the
[finite relation test](taylor-local-and-radical-tests.html#rational-seeds).
The linear root is \(-5/a\), the nonsplit quadratic groups are \(C_2\),
and the cubics have group \(S_3\). For \(a=-4,-3,-2,-1,1,2,3,4\)
respectively, the discriminant classes are
\[
\begin{array}{c|rrrrrrrr}
 n=2&6&21&1&1&-11&-6&-39&-14\\
 n=3&-1&-21&-1&-6&-11&-14&-39&-21 .
\end{array}
\]
Use \(w=\gcd(d,4)\) for the two cubic classes \(-1\) and
\(w=\gcd(d,2)\) elsewhere. The [verified field table](taylor-small-denominator-witnesses.html#denominator-small)
proves these inputs. For \(s=-2/5,n=3\) the norm \(125/8\) is
a cube. The relation test still applies. Irreducibility uses the
[separate local obstruction at nineteen](fifth-taylor-powers.html#ffi-the-complete-finite-bridge-and-the-exceptional-cubic),
where a simple root reduces to \(9\) and \(9^6\not\equiv1\bmod19\).
