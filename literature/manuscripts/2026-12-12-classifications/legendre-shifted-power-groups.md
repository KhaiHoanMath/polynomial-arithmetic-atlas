# Legendre and Delannoy residuals under shifted powers

## The permutation group for both shifts {#legendre-shifted-power-groups-theorem}

Write \(n=2m+\epsilon\ge2\), \(\epsilon\in\{0,1\}\), and
\(\Lambda_n(X)=P_n(X)/X^\epsilon\) with \(P_n(1)=1\).
For every \(d\ge1\) we determine the groups over \(\mathbb Q\) of
\[
\Lambda_n(2X^d-1),\qquad \Lambda_n(2X^d+1).
\]
The second expression is also \(D_n(X^d)/(2X^d+1)^\epsilon\) for the
Delannoy polynomial \(D_n(T)=P_n(2T+1)\).
The [unshifted power](legendre-unshifted-power-groups.html)
has \(m\) sets of \(2d\) roots. Each shift gives \(2m\) sets of
\(d\) roots, grouped in pairs. The extra step is to prove that taking
radicals of the two members of each pair introduces no unexpected
relations. The [Gegenbauer extension](gegenbauer-shifted-power-groups.html)
also treats the next thirteen positive half-integral parameters.

Let \(F\) be monic with \(\Lambda_n(X)\) proportional to \(F(X^2)\).
Use the [explicit coefficients and discriminant](legendre-unshifted-power-groups.html#legendre-unshifted-power-groups-theorem)
or calculate directly. Label the roots of \(F\) by \(w_i\). Put
\[
\begin{gathered}
\lambda=\prod_i w_i,\qquad \Delta=\operatorname{disc}(F),\\
y_{i,\pm}=\frac{1\pm\sqrt{w_i}}2,\qquad
v_i=y_{i,+}y_{i,-}=\frac{1-w_i}{4},\qquad
\rho=\prod_i v_i=\frac{2^\epsilon}{\binom{2n}{n}}.
\end{gathered}
\tag{1}
\]
The numbers \(y_{i,\pm}\) are positive. Write \(a=(i,\pm)\) for a
label. Let \(B=C_2\wr S_m\) act by permuting pairs and independently
interchanging the two labels in each pair. For \(\tau\in B\), write
\(W(\tau)\) for the product of the within-pair signs and \(S(\tau)\)
for the sign of the pair permutation.

**Theorem.** Both residuals are irreducible. Set \(b=0\) for
\(2X^d-1\) and \(b=1\) for \(2X^d+1\), and put \(M=2^bd\). Label
the roots by
\[
(a,j)\longleftrightarrow
\zeta_{2d}^{\,b}y_a^{1/d}\zeta_d^j,\qquad j\in\mathbb Z/d\mathbb Z,
\tag{2}
\]
using the positive radicals and compatible roots of unity.
The group consists of exactly the permutations
\[
(a,j)\longmapsto
\left(\tau(a),\,hj+u_a+\frac{b(h-1)}2\right),
\quad
\tau\in B,\quad h\in(\mathbb Z/M\mathbb Z)^\times,\quad
u_a\in\mathbb Z/d\mathbb Z
\tag{3}
\]
allowed by the following rules. The last summand is zero for \(b=0\).
For a positive rational \(A\), let \(D(A)\) be the fundamental
discriminant of \(\mathbb Q(\sqrt A)\), taken as one for a square,
and let \(\chi_A(h)=\left(\frac{D(A)}{h}\right)\) when \(D(A)\mid M\).
Set \(s=\sum_a u_a\).

* If \(2\mid d\) and \(D(\rho)\mid M\), require
  \((-1)^s=\chi_\rho(h)\) and put \(\eta=2\).
  Otherwise put \(\eta=1\).
* Use the square classes \(A=\lambda^i\Delta^j\) for \(i,j\in\{0,1\}\),
  using only \(j=0\) when \(m=1\). For each one require whichever
  lines apply in
  \[
  W(\tau)^iS(\tau)^j=
  \begin{cases}
  \chi_A(h)&D(A)\mid M,\\
  (-1)^s\chi_{A\rho}(h)&2\mid d,\ D(A\rho)\mid M.
  \end{cases}
  \tag{4}
  \]
  If both apply they agree by the first rule. Let \(I\) be the number
  of these classes with at least one applicable line, including \(1\).

The order is
\[
\frac{2^m m!\,d^{2m}\varphi(M)}{\eta I\kappa}.
\tag{5}
\]
Take \(\kappa=2\) precisely when \(b=1\), \(d\) is even and the tuple
\(\tau=1,\ h=1+d,\ u_a=d/2\) for all \(a\) satisfies the rules.
In every other case take \(\kappa=1\).

For example, at \(n=2,d=2\), we have \(\lambda=1/3\) and
\(\rho=1/6\). The only class counted by \(I\) is \(1\), and
\(\eta=1\). For the negative constant in the argument we get
\(M=2,\kappa=1\). For the positive constant we get \(M=4,\kappa=2\).
Both groups have order eight.

## Rational and original fields {#shifted-fields}

Let \(K\) split \(F\) and let \(L=K(\sqrt{w_1},\ldots,\sqrt{w_m})\).
The [Legendre group theorem](legendre-complete-groups.html#legendre-complete-theorem)
gives
\[
\operatorname{Gal}(K/\mathbb Q)=S_m,\qquad
\operatorname{Gal}(L/\mathbb Q)=B.
\]
The roots of \(\Lambda_n\) lie in \((-1,1)\), so \(L\) is totally
real. Evaluation at \(1\), using leading coefficient
\(2^{-n}\binom{2n}{n}\), gives (1). A prime between \(n\) and \(2n\)
has valuation \(-1\) on \(\rho\). Consequently a degree argument with
norms proves both irreducibilities. Indeed, if \(z^d=(-1)^by_a\) and
\(t=[\mathbb Q(z):\mathbb Q(y_a)]\), then
\(N_{\mathbb Q(z)/\mathbb Q}(z)^d=\rho^t\), so \(d\mid t\).
The degree of \(y_a\) is \(2m\).

Put
\[
C=\mathbb Q(\mu_M),\qquad R=C(\rho^{1/d}),\qquad E=LR.
\]
The [rational radical calculation](positive-root-radical-groups.html#rational-radicals)
gives \([R:\mathbb Q]=d\varphi(M)/\eta\). If the action on
\(\rho^{1/d}\) is multiplication by \(\zeta_d^s\), its only
constraint with \(h\) is the first rule of the theorem. The maximal
abelian subfield of \(R\) is \(C\) for odd \(d\) and \(C(\sqrt\rho)\)
for even \(d\). Every totally real normal subfield of \(R\) is abelian.

It follows that \(L\cap R\) is abelian. In an abelian quotient of
\(B\), the independent flips all have the same image by conjugacy.
The pair permutations contribute only their sign. The characters
\(W\) and \(S\) act on \(\prod_i\sqrt{w_i}=\sqrt\lambda\) and on a
Vandermonde product \(\sqrt\Delta\), respectively. They are independent
when \(m\ge2\). At \(m=1\) only \(W\) remains. Thus \(L\cap R\) is
generated by the quadratic subfields belonging to the classes in (4),
and \([L\cap R:\mathbb Q]=I\). Compatibility on these square roots is
precisely (4). In particular
\[
[E:\mathbb Q]=\frac{2^m m!\,d\varphi(M)}{\eta I}.
\tag{6}
\]

We will prove that for every prime \(p\mid d\),
\[
\prod_a y_a^{c_a}\in E^{\times p}
\quad\Longrightarrow\quad
c_a\equiv c_{a'}\pmod p\quad\text{for every }a,a'.
\tag{7}
\]
Since \(\rho\) already has a \(d\)-th root in \(E\), constant vectors
always give relations.

## The two labels of each pair at odd primes {#odd-relations}

Take an original root \(x=\sqrt{w_i}\) and set \(t=(1+x)/(1-x)\).
Its conjugates are all positive. We first show that \(t\) is not a
\(p\)-th power in \(L\) for any odd prime \(p\).

The monic polynomial of \(t\) is
\[
H(T)=\frac{(T+1)^n}{(T-1)^\epsilon}P_n\!\left(\frac{T-1}{T+1}\right)
=\frac{\sum_{k=0}^n(-1)^{n-k}\binom nk^2T^k}{(T-1)^\epsilon}.
\tag{8}
\]
The second equality follows by expanding Rodrigues' formula with
the product rule. Its coefficients are integral, its constant term
is a unit, and its degree is \(2m=[\mathbb Q(x):\mathbb Q]\).
The value at \(1\) is read off from the constant term of \(\Lambda_n\),
giving
\[
\big|N_{\mathbb Q(t)/\mathbb Q}(t-1)\big|
=(2m+1)^\epsilon\binom{2m}{m}<3^{2m}.
\tag{9}
\]
For the inequality, the successive ratios of
\((2m+1)\binom{2m}{m}\) starting at \(m=0\) are \(4+2/(m+1)<9\).

If \(z^p=t\) in \(L\), the real \(p\)-th root is unique. Every
automorphism fixing \(t\) fixes \(z\), so \(z\in\mathbb Q(t)\)
is a totally positive unit. In each embedding the arithmetic–geometric
mean inequality gives
\[
\frac{z^p-1}{z-1}=1+z+\cdots+z^{p-1}\ \ge\ pz^{(p-1)/2}.
\]
Taking norms gives \(|N(t-1)|\ge p^{2m}|N(z-1)|\ge3^{2m}\),
contradicting (9).

Now consider a relation as in (7) over \(L\). Divide by its conjugate
under the flip of a single pair. Its two exponents must agree modulo
\(p\) by the result for \(t\). We have reduced to
\(\prod_i v_i^{c_i}\in L^{\times p}\). Since \([L:K]\) is a power of
two, taking the norm to \(K\) and using Bézout gives the same relation
over \(K\).

When \(m\ge2\) and \(n\ne5\), take the
[prime \(q\) separating the folded roots](legendre-unshifted-power-groups.html#proper-prime).
In \(K\), the normalized valuations of \(w_i\) are \(-1\) on a
proper nonempty subset and zero elsewhere. The valuations of \(v_i\)
are identical. In fact the negative entries coincide, all other entries
are nonnegative, and the sums agree because \(v_q(\lambda)=v_q(\rho)=-1\).
Taking the valuation of the relation and its \(S_m\)-conjugates forces
all \(c_i\) equal modulo \(p\).

At \(n=5\), \(K=\mathbb Q(\sqrt{70})\) and
\(v_\pm=(14\mp\sqrt{70})/126\). Their ratio or its inverse is
\((19+2\sqrt{70})/9\). This has valuations \(2,-2\) over three,
since \(19^2-4\cdot70=81\) and the two numerator conjugates cannot
both vanish at the same prime over three. Dividing a relation by its
conjugate thus gives equality of the exponents modulo every odd prime.
At \(m=1\) there is only one exponent left.

This proves (7) over \(L\) for odd \(p\). A non-\(p\)-th power in
\(L\) remains so in \(LC\) by the
[totally real descent](positive-root-radical-groups.html#cyclotomic-descent).
In particular \(\rho\) remains a non-\(p\)-th power, as its positive
\(p\)-th root has nonreal conjugates. The only new \(p\)-th power
classes in \(E/LC\) are generated by \(\rho\), because the cyclic
extension has the unique degree-\(p\) subfield \(LC(\rho^{1/p})\).
This changes only constant vectors, proving (7) over \(E\).

## Square classes from two different primes {#square-relations}

Suppose first that \(m\ge3\). We show
\[
\prod_i v_i^{c_i}\in L^{\times2}
\quad\Longrightarrow\quad
c_1\equiv\cdots\equiv c_m\pmod2.
\tag{10}
\]
By the description of \(L/K\), a relation in (10) implies
\[
\prod_i v_i^{c_i}\prod_i w_i^{a_i}\in K^{\times2}
\tag{11}
\]
for some integers \(a_i\). The valuation at \(q\) just used shows that
\(a_i+c_i\) is constant modulo two.

Choose a second prime \(\ell\) with
\[
\frac{2n}{3}<\ell<n-1+\epsilon,\qquad
u=\frac{\ell+1}{2}-\epsilon.
\tag{12}
\]
Then \(0<u<m\). We claim the normalized valuations in \(K\) of the
\(w_i\) are one on a subset of size \(u\) and zero elsewhere, and
those of the \(v_i\) are all zero. Indeed the
[Legendre generating function](https://dlmf.nist.gov/18.12.E11)
factors modulo \(\ell\) as
\[
(1-2Xt+t^2)^{(\ell-1)/2}
(1-2X^\ell t^\ell+t^{2\ell})^{-1/2}.
\]
The first factor has degree \(\ell-1\) in \(t\), and its coefficients
up to that degree are the reductions of the Legendre polynomials.
Thus \(P_n(X)\equiv X^\ell P_{n-\ell}(X)\pmod\ell\).
The leading coefficient of \(P_n\) is a unit, because
\(2\ell<2n<3\ell\). After parity removal the reduction of \(F(Y)\)
is \(Y^u\) times the monic folded polynomial for \(P_{n-\ell}\).
The latter has simple nonzero roots. Indeed \(2(n-\ell)<\ell\),
the constant term after parity removal is a unit by (9), and a
multiple root away from \(\pm1\) would force all derivatives to vanish
by the Legendre differential equation. At the endpoints the polynomial
has value \(\pm1\).

The constant term of \(F\) has valuation one by (9), since
\(m<\ell\le 2m\) and \(\ell\nmid (2m+1)^\epsilon\).
The Newton edge has width \(u\) and height one. On substituting
\(Y=\ell^{1/u}Z\) and dividing by \(\ell\), the terms on the edge
reduce to a separable binomial of degree \(u<\ell\). Hensel lifting,
also for the other simple roots, gives splitting ramification index
exactly \(u\). This proves the claim about the \(w_i\), and all
\(1-w_i\) are units by evaluation at \(1\). Applying these valuations
and their conjugates to (11) shows that \(a_i\) is constant modulo
two, proving (10).

For \(n\ge38\), [Nagura's theorem](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf)
at \(\lfloor2n/3\rfloor\) gives (12). Below that bound one may take

| \(n\) | \(7\) | \(9,10\) | \(13\)–\(16\) | \(17\)–\(19\) | \(20\)–\(25\) | \(26\)–\(28\) | \(29\)–\(34\) | \(35\)–\(37\) |
|---|---|---|---|---|---|---|---|---|
| \(\ell\) | \(5\) | \(7\) | \(11\) | \(13\) | \(17\) | \(19\) | \(23\) | \(29\) |

## Four finite square-class checks {#four-finite-checks}

The remaining indices with \(m\ge3\) are \(6,8,11,12\). The table
gives the monic factorizations of \(F\bmod q_0\). The two final
columns give the lcm \(D\) of the factor degrees and the signs of
\(1-w_i\) in \(\mathbb F_{q_0^D}\), one sign per factor in listed order.

| \(n\) | \(q_0\) | Factors | \(D\) | Signs |
|---|---|---|---|---|
| \(6\) | \(59\) | \(Y+19,\quad Y^2-15Y+28\) | \(2\) | \(+,-\) |
| \(8\) | \(109\) | \(Y-45,\quad Y^3-15Y^2+22Y+21\) | \(3\) | \(-,+\) |
| \(11\) | \(53\) | \(Y^2+24Y-17,\quad Y^3-14Y^2+6Y-24\) | \(6\) | \(-,+\) |
| \(12\) | \(31\) | \(Y-9,\quad Y^2+Y+10,\quad Y^3-7Y^2+10Y-12\) | \(6\) | \(+,-,+\) |

Here are direct checks of all data. Multiply the factors and compare
with the monic normalization of
\[
\sum_{k=0}^m(-1)^k\binom nk\binom{2n-2k}{n}Y^{m-k}.
\]
Every nonlinear factor \(g\) has degree two or three and satisfies
\(\gcd(g,Y^{q_0}-Y)=1\), which verifies irreducibility. For
\(f=\deg g\), reducing
\[
\left((-1)^f g(0)\right)^{(q_0-1)D/(2f)},\qquad
g(1)^{(q_0-1)D/(2f)}
\pmod{q_0}
\]
gives \(+1\) in the first calculation for every factor and the signs
listed in the second. These are the quadratic characters of \(w_i\)
and \(1-w_i\) by finite-field norms. The distinct roots of \(F\)
lift over the unramified extension of degree \(D\), and the first
calculation shows their square roots also lift there. Thus a square
in \(L\) that is a unit at this prime reduces to a square in
\(\mathbb F_{q_0^D}\). The mixed signs, permuted by \(S_m\), force
all exponents in (10) to agree. This finishes (10) for every \(m\ge3\).

## Passing the square relations to the norm field {#square-descent}

The conclusion (10) excludes a square \(v_i\) in \(L\) when \(m\ge3\).
If the exponents in a pair differ modulo two in a square relation among
the \(y_a\), comparison with that pair's flip would make
\(y_{i,+}/y_{i,-}\) a square. Its class is \(v_i\), a contradiction.
The exponents therefore agree inside pairs, and (10) makes them all
equal. This proves (7) over \(L\) at two.

For the step to \(LC\), let \(T=L(\sqrt{y_a}:a)\). The last result
means that the sign kernel over \(L\) contains the sum-zero subspace
\(V\) of \(\mathbb F_2^{2m}\). Its quotient on \(T\cap LC\) has
trivial \(B\)-action since \(\operatorname{Gal}(LC/L)\) is central
in \(\operatorname{Gal}(LC/\mathbb Q)\). In any such quotient the
differences of two coordinates in different pairs have a common image
by transitivity. A triangle using three distinct pairs makes this
image zero. The difference inside a pair is a sum of two differences
across pairs, so it too has zero image. Hence \(V\) survives over
\(LC\), proving (7) there.

Now let \(2\mid d\). If \(\rho\) is nonsquare in \(LC\), adjoining
\(\rho^{1/d}\) can only kill the class of \(\rho\). If \(\rho\)
is square and \(4\nmid d\), the extension has odd degree. When
\(4\mid d\) and \(\rho\) is square, it cannot be a fourth power in
\(LC\). Indeed \(LC\) contains \(\mu_4\) and complex conjugation
is central there. The positive fourth root would have all conjugates
real, contrary to the irreducibility of \(X^4-\rho\).
Consequently the only new square class that can vanish is
\(\sqrt\rho\), by cyclicity of \(E/LC\). If a product of \(y_a\)
has this class, comparison with its conjugates gives square relations
over \(LC\), since \(-1\) is square there. The difference of the
exponent vector and each conjugate is constant modulo two. Each
single flip and each interchange of two pairs has a fixed coordinate
when \(m\ge3\), so for these generators the difference is zero.
Transitivity forces the vector itself to be constant. This proves (7)
in all cases with \(m\ge3\).

## One or two pairs {#small-pairs}

For \(m=1\) use the quadratic case of the
[positive-root theorem](positive-root-radical-groups.html#positive-root-radical-groups-theorem)
on the two numbers \(y_{1,\pm}\). Their ratio passes the odd-prime
test by (8)–(9), and the square classes of \((\lambda,\rho)\) are
\((3,6)\) at \(n=2\) and \((15,10)\) at \(n=3\). This proves (7)
directly.

For \(m=2\), the square classes of \((\lambda,\Delta,\rho)\) are
\((105,30,70)\) at \(n=4\) and \((105,70,14)\) at \(n=5\).
In both cases \(\sqrt\rho\notin L\) by the abelian quotient of \(B\).
The field
\[
T_0=K(\sqrt{v_1},\sqrt{v_2})
\]
is dihedral of order eight over \(\mathbb Q\). Indeed \(v_1v_2=\rho\)
is nonsquare in \(K\), and neither \(v_i\) is square there by taking
the norm to \(\mathbb Q\). The two independent flips are interchanged
by the nontrivial element of \(\operatorname{Gal}(K/\mathbb Q)\).
The center fixes \(\sqrt\rho\).

Suppose \(2\mid d\) and \(v_i\) is square in \(E\). By normality
\(T_0\subseteq E\). Write the action on \(L,\rho^{1/d},\mu_M\)
by \((\tau,s,h)\), with \(s\) the translation of the positive radical.
Complex conjugation \((1,0,-1)\) acts trivially on \(T_0\). Its
commutators with these elements give \((1,\pm2s,1)\), also trivial
on \(T_0\). All \(s\) occur because \(X^d-\rho\) is irreducible.
These even translations fix exactly \(LC(\sqrt\rho)\), so
\(T_0\subseteq LC(\sqrt\rho)\). But
\(\operatorname{Gal}(LC(\sqrt\rho)/L)\) is central over \(\mathbb Q\)
and therefore maps into the center of the dihedral group. It must fix
\(\sqrt\rho\), forcing \(\sqrt\rho\in L\), a contradiction.

Thus neither \(v_i\) is square in \(E\). Comparing a square relation
with a pair flip again forces the two exponents in that pair to agree.
The remaining exponents of \(v_1,v_2\) must agree as well. This proves
(7) in the last case.

## The full lift and its kernel {#full-lift}

As in the [passage to every exponent](positive-root-radical-groups.html#norm-descent),
subtracting a constant vector and dividing by a prime divisor of \(d\)
turns (7) into the full relation statement modulo \(d\). Thus
\[
\operatorname{Gal}\bigl(E(y_a^{1/d}:a)/E\bigr)
=\left\{u\in(\mathbb Z/d\mathbb Z)^{2m}:\ \sum_a u_a=0\right\}.
\]
All lifts with prescribed sum occur. The sum is the translation of
\(\rho^{1/d}\), since the positive radicals have product
\(\rho^{1/d}\). Equation (6) therefore gives the asserted tuple count
before dividing by \(\kappa\). Formula (3) follows by acting on (2).

For a tuple to act trivially in (3) we need \(\tau=1\) and
\(h\equiv1\bmod d\). Except for \(b=1\) and \(d\) even, this forces
\(h=1\) modulo \(M\) and all translations zero. In the exceptional
case \(h=1+d\) is the only additional possibility, forcing
\(u_a=d/2\) for every label. The test in (5) therefore gives the
exact kernel. This completes the group determination.
