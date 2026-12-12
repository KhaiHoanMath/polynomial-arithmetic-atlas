# Positive half-integral Gegenbauer residuals under both shifted powers

## Factorization and group in every degree {#gegenbauer-shifted-power-groups-theorem}

For integers \(1\le r\le13\), \(n=2m+\epsilon\ge2\),
\(\epsilon\in\{0,1\}\), and \(d\ge1\), let
\[
G_{r,n}(X)=\frac{C_n^{(r+1/2)}(X)}{X^\epsilon}.
\]
We determine the factorizations and arithmetic groups over
\(\mathbb Q\) of
\[
G_{r,n}(2X^d-1),\qquad G_{r,n}(2X^d+1).
\tag{1}
\]
For the normalization and all unshifted powers see the
[positive-parameter classification](gegenbauer-positive-power-groups.html).
At \(r=0\), the [Legendre calculation](legendre-shifted-power-groups.html)
gives both shifted groups in every degree.

**Factorization.** The two polynomials in (1) are irreducible
except at the five rows of the following table. Each row gives
the two irreducible factors up to rational scalars, with
\(Y=2X^d-1\) or \(Y=2X^d+1\). There is no further exception at any
power.

| \((r,n)\) | Factors in the shifted variable \(Y\) |
|---|---|
| \((3,2)\) | \(3Y-1,\quad 3Y+1\) |
| \((5,9)\) | \(5Y^2-1,\quad 345Y^6-391Y^4+115Y^2-5\) |
| \((10,4)\) | \(5Y^2-1,\quad 45Y^2-1\) |
| \((11,2)\) | \(5Y-1,\quad 5Y+1\) |
| \((11,3)\) | \(3Y-1,\quad 3Y+1\) |

In particular \(G_{12,2}(2X^d\pm1)\) is irreducible also when
\(3\mid d\). Here the shift changes the product of the two radicands
from \(-1/27\), a cube, to \(13/54\).

**Group.** Let \(F\) be monic with \(G_{r,n}(X)\) proportional to
\(F(X^2)\). Its [coefficients and discriminant](gegenbauer-positive-power-groups.html#gegenbauer-positive-power-groups-theorem)
are explicit. Put
\[
\begin{gathered}
F(Y)=\prod_{i=1}^m(Y-w_i),\qquad
\lambda=\prod_i w_i,\qquad \Delta=\operatorname{disc}(F),\\
y_{i,\pm}=\frac{1\pm\sqrt{w_i}}2,\qquad
v_i=\frac{1-w_i}{4},\qquad
\rho=\prod_i v_i=2^\epsilon\frac{\binom{n+r}n}{\binom{2n+2r}n}.
\end{gathered}
\tag{2}
\]
Use the label \(a=(i,\pm)\). Take \(b=0\) for \(2X^d-1\),
\(b=1\) for \(2X^d+1\), and set \(M=2^b d\). On the roots
\(\zeta_{2d}^b y_a^{1/d}\zeta_d^j\) the permutations are
\[
(a,j)\longmapsto
\left(\tau(a),\,hj+u_a+\frac{b(h-1)}2\right),
\quad h\in(\mathbb Z/M\mathbb Z)^\times,\quad
j,u_a\in\mathbb Z/d\mathbb Z.
\tag{3}
\]

* For \(n\ge10\), take \(\tau\in C_2\wr S_m\) and impose exactly
  the [norm and two sign tests](legendre-shifted-power-groups.html#legendre-shifted-power-groups-theorem)
  with the data \(\rho,\lambda,\Delta\) from (2).
  With \(\eta,I,\kappa\) defined there, the order is
  \(2^m m!\,d^{2m}\varphi(M)/(\eta I\kappa)\).
* For \(2\le n\le9\), the [bounded-degree calculation](#small-shifts)
  below gives every allowed tuple of (3) and its exact image order.
  It treats both factors in a split row together. All root-field
  computations before adjoining roots of unity have degree at most
  \(384\), independent of \(d\).

### Example at the extra unshifted exception

For \((r,n,d)=(12,2,3)\), the unshifted primitive residual is
\[
27X^6-1=(3X^2-1)(9X^4+3X^2+1).
\]
Its splitting field \(\mathbb Q(\sqrt3,\zeta_6)\) has degree four.
Both shifted residuals \(27(2X^3\pm1)^2-1\) are irreducible, and
their groups have order \(36\). Indeed
\(y_\pm=(1\pm1/(3\sqrt3))/2\) have product \(13/54\).
Their ratio and its conjugate have valuations \(1,-1\) at a prime
above \(13\), since \(13\) splits in \(\mathbb Q(\sqrt3)\), the
\(y_\pm\) have sum one and product of valuation one.
The ratio therefore passes the odd-prime test. The product has
square class \(78\), distinct from \(3\), so the
[quadratic radical formula](positive-root-radical-groups.html#positive-root-radical-groups-theorem)
applies with exponent and modulus three. There are no character
restrictions, giving \(2\cdot3^2\varphi(3)=36\).
The two shifted groups agree here also by the substitution
\(X\mapsto-X\).

## The two root products {#two-products}

The underlying Jacobi polynomial is \(P_n^{(r,r)}\). Its leading
coefficient is \(2^{-n}\binom{2n+2r}n\) and its value at one is
\(B=\binom{n+r}n\), giving the formula for \(\rho=4^{-m}F(1)\).
The folded polynomial is proportional to
\(P_m^{(r,\epsilon-1/2)}(2Y-1)\). Evaluating at the endpoints gives
\[
\frac{\lambda}{\rho}=
\frac{4^m\binom{m+\epsilon-1/2}m}{\binom{m+r}m}
=\frac{(2m+1)^\epsilon\binom{2m}m}{\binom{m+r}m}.
\tag{4}
\]

For \(n\ge10\) the prime \(q\) in the next section has
\(v_q(\rho)=-1\). For the \(104\) pairs \(2\le n\le9\),
the numerator and denominator of \(\rho\) in lowest terms
always have prime exponents of gcd one. This small check only
requires evaluating (2), cancelling, and trial division. In all
irreducible original cases the norm of either choice of signed
radicand is \(\rho\). If \(z^d=(-1)^b y_a\) and
\(u=[\mathbb Q(z):\mathbb Q(y_a)]\), then
\(N(z)^d=\rho^u\), so \(d\mid u\), giving irreducibility for all powers.

For each split row, apply this argument to each original factor
separately, taking absolute norms. For the linear factors these
are \(1/3,2/3\) or \(2/5,3/5\). At \((5,9)\) they are \(1/5,1/345\),
and at \((10,4)\) they are \(1/5,11/45\). All have primitive prime
valuations, proving the entire factorization statement.

## A prime for the original signs {#original-signs}

Let \(K\) split \(F\) and \(L=K(\sqrt{w_i}:1\le i\le m)\).
Suppose \(n\ge10\). The [original group on squares](gegenbauer-positive-power-groups.html#pair-groups)
is \(S_m\). A prime
\[
n+2r+1+\epsilon<q\le2n+2r,\qquad
j=\frac{2n+2r+1-q}{2},
\tag{5}
\]
gives \(0<j<m\) and normalized valuations \(-1\) at exactly
\(j\) of the roots \(w_i\) and zero elsewhere in \(K\). This is
the [folded local calculation](gegenbauer-positive-power-groups.html#pair-groups).
Both \(\lambda\) and \(\rho\) have rational valuation \(-1\)
at \(q\), so the valuations of the \(v_i\) in \(K\) are identical
to those of the \(w_i\). Indeed the negative valuations agree, and
the remaining nonnegative valuations must sum to zero.

If \(j\) is odd, \(\lambda\) is nonsquare in \(K\). For
\(10\le n\le38\), enumerating the primes in (5) gives a prime for
every pair. The only pairs with no odd \(j\) are
\[
(r,n)=(2,11),(3,10),(9,11),(10,10).
\]
Here the positive squarefree representatives of \(\lambda\Delta\)
are respectively \(1870,85,93,12090\), by the folded determinant
formula. Since \(K\) has just one quadratic subfield
\(\mathbb Q(\sqrt\Delta)\) and \(v_q(\lambda)=-1\), again
\(\lambda\) is nonsquare in \(K\).

For \(39\le n<887\), each row in the table contains a prime
\(n+28<q<2n+2\) for every \(n\) in this range. This can be checked
by the overlapping intervals \((q-2)/2<n<q-28\).

| \(q\bmod4\) | Available primes |
|---|---|
| \(1\) | \(73,89,113,157,257,457,857,1657\) |
| \(3\) | \(79,103,151,239,419,751,1447\) |

For \(n\ge887\), [Cullinan–Hajir, Theorem 1 and Table 1](https://math.colgate.edu/~integers/m56/m56.pdf)
give primes in both odd classes modulo four between
\(x=n+2r+1+\epsilon\) and \(1.048x\), strictly above \(x\).
Since \(1.048x<2n+2r\), one can again choose
\(q\equiv2n+2r-1\bmod4\) for odd \(j\).

Thus \(\lambda\) is nonsquare in \(K\) throughout this range.
The \(S_m\)-conjugates of the valuation vector in (5) exclude
every nonconstant square relation among the \(w_i\) in \(K\).
A nonzero constant relation would make \(\lambda\) a square.
Hence \(\operatorname{Gal}(L/\mathbb Q)=C_2\wr S_m\).

## An odd-prime argument with denominators {#ratio-denominator}

Take \(n\ge10\), \(x=\sqrt{w_i}\), and
\(t=(1+x)/(1-x)\). Its conjugates are positive, paired by
inversion. If \(z^p=t\) in \(L\) for an odd prime \(p\), then
\(z\in\mathbb Q(t)\) by uniqueness of the real root.
All conjugates of \(z\) are positive and \(N(z)=1\).
We claim
\[
|N(z-1)|\ge B^{-1/p},\qquad B=\binom{n+r}n.
\tag{6}
\]

In fact an integral polynomial of degree \(2m\), leading coefficient
\(B\), and root \(t\) is
\[
\frac{(T+1)^n}{(T-1)^\epsilon}
 P_n^{(r,r)}\!\left(\frac{T-1}{T+1}\right)
=
\frac{\sum_{k=0}^n(-1)^{n-k}\binom{n+r}k\binom{n+r}{n-k}T^k}
     {(T-1)^\epsilon}.
\]
The finite [Jacobi expansion](https://dlmf.nist.gov/18.5.E8) gives
the equality. Since \(\mathbb Q(t)=\mathbb Q(x)\) has degree \(2m\),
these are exactly the conjugates of \(t\). For each rational prime
\(\ell\), multiplicativity of the polynomial Gauss norm gives
\[
v_\ell(B)+\sum_\sigma\min(0,v_\ell(\sigma t))\ge0,
\]
using all embeddings into an algebraic closure of \(\mathbb Q_\ell\)
with \(v_\ell(\ell)=1\). As
\(v_\ell(\sigma z-1)\ge\min(0,v_\ell(\sigma t))/p\), the denominator
of \(N(z-1)\) divides \(\prod_\ell\ell^{\lfloor v_\ell(B)/p\rfloor}\).
It is at most \(B^{1/p}\), proving (6).

In every real embedding, \(1+z+\cdots+z^{p-1}\ge pz^{(p-1)/2}\).
Taking norms gives \(|N(t-1)|\ge p^{2m}B^{-1/p}\).
On the other hand, the product over all pairs gives
\(|N(t-1)|=\lambda/\rho\). The inequality
\(B\le\binom{m+r}m^3\) follows by counting multisets of \(n\)
elements from \(r+1\) symbols. In sorted order cut each into
three lists of sizes \(m,m,\epsilon\). The last list has at most
\(\binom{m+r}m\) possibilities. Therefore (4) yields
\[
B^{1/p}|N(t-1)|\le (2m+1)^\epsilon\binom{2m}m <3^{2m},
\]
the last inequality following from successive ratios at most \(6\).
This contradiction excludes all odd prime powers at once.

In any \(p\)-th power relation among the \(y_a\) over \(L\), comparison
with a single flip now forces both exponents in that pair to agree
modulo \(p\). This reduces the relation to one among the \(v_i\).
Since \([L:K]\) is a power of two, it descends to \(K\) for odd
\(p\). The valuations in (5), permuted by \(S_m\), force the
remaining exponents to agree.

## Squares and the second prime {#square-tests}

For \(n\ge10\), we prove
\[
\prod_i v_i^{c_i}\in L^{\times2}
\ \Longrightarrow\
c_1\equiv\cdots\equiv c_m\pmod2.
\tag{7}
\]
By Kummer theory over \(K\), the hypothesis implies
\(\prod_i v_i^{c_i} w_i^{a_i}\in K^{\times2}\) for some \(a_i\).
The prime (5) shows that \(c_i+a_i\) is constant modulo two.

Take a prime \(\ell\) such that
\[
\max\{m+r,2(n+r)/3\}<\ell<n-1+\epsilon.
\tag{8}
\]
Put \(u=(\ell+1)/2-\epsilon\), so \(0<u<m\).
The Jacobi reduction here is
\[
P_n^{(r,r)}(X)\equiv X^\ell P_{n-\ell}^{(r,r)}(X)\pmod\ell.
\]
Indeed, in the finite expansion
\[
2^{-n}\!\sum_{k=0}^n
\binom{n+r}k\binom{n+r}{n-k}(X+1)^k(X-1)^{n-k},
\]
put \(s=n+r-\ell\). We have \(2s<n\) and \(2s<\ell\).
Using \((1+Z)^{n+r}\equiv(1+Z^\ell)(1+Z)^s\bmod\ell\)
on the two binomial coefficients shows that exactly one of
\(k,n-k\) must be at least \(\ell\) for a nonzero term.
The two sums combine by
\((X+1)^\ell+(X-1)^\ell\equiv2X^\ell\).

The leading coefficient of \(P_n^{(r,r)}\) is an \(\ell\)-unit, as
are its values at the endpoints. The reduced polynomial of degree
\(n-\ell\) on the right has unit leading coefficient and simple
roots by the Jacobi differential equation, since \(2s<\ell\).
Thus \(F\) reduces to \(Y^u\) times a polynomial with simple nonzero
roots. By (4), \(v_\ell(\lambda)=1\), since
\(m+r<\ell\le2m\), \(\ell\nmid(2m+1)^\epsilon\) and
\(v_\ell(\rho)=0\). The Newton edge has width \(u\) and height
one. Substitution of \(\ell^{1/u}Z\) and division by \(\ell\)
give a separable binomial on the edge. Hensel lifting gives
ramification index exactly \(u\) as in the
[Legendre proof](legendre-shifted-power-groups.html#square-relations).
The normalized valuations of the \(w_i\) are one on a proper
nonempty subset and zero elsewhere. Every \(v_i\) is a unit.
Consequently the \(a_i\) are constant modulo two, proving (7).

For \(n\ge58\), apply [Nagura's theorem](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf)
at \(\lfloor2(n+r)/3\rfloor\). Then \(2(n+r)/3>m+r\) and
\(4(n+r)/5<n-1\). In the intervals
\([39,42],[43,48],[49,51],[52,57]\) take
\(\ell=37,41,43,47\), respectively.

### Finite square tests

Among the \(377\) pairs \(1\le r\le13,\ 10\le n\le38\), exactly
\(204\) have no prime (8). In these cases the following calculation
proves (7) directly. For an odd prime \(q_0\le191\) and
\(1\le D\le120\), reduce \(F\) modulo \(q_0\), skipping denominators
divisible by \(q_0\). Put \(A=(q_0^D-1)/2\). In the polynomial
quotient by \(F\) check
\[
Y^A=1,\qquad ((1-Y)^A)^2=1,\qquad (1-Y)^A\notin\{1,-1\}.
\tag{9}
\]
The first identity forces squarefree splitting over
\(\mathbb F_{q_0^D}\), since \(F\) divides \(Y^A-1\).
All roots are squares there. The other two identities say that
\(1-w_i\) have mixed quadratic characters. By Hensel lifting, \(L\)
embeds in the unramified extension of degree \(D\), so any square
relation among the \(v_i\) must respect these signs and their
\(S_m\)-conjugates. This proves (7).

One can reproduce the search without any factorization data. For each
eligible prime, form \(Z_1=Y^{(q_0-1)/2}\) and
\(U_1=(1-Y)^{(q_0-1)/2}\) in the quotient. Start with
\(Z=U=1\). For each \(D=1,\ldots,120\) replace
\((Z,U)\) by \((Z^{q_0}Z_1,U^{q_0}U_1)\). The pair is now
\((Y^A,(1-Y)^A)\), so (9) is a direct test. At each \((r,n)\)
stop on the first success.

In ascending order of \(r\), the counts are
\(3,4,6,8,11,14,17,19,21,23,24,26,28\) successful tests, one for
each missing pair. The checker `verify_gegenbauer_shifts.py` supplies
the witnesses \(q_0,D\) and verifies (9) by binary exponentiation.
It uses the monic coefficient recursion \(F(Y)=\sum_{k=0}^m c_kY^{m-k}\)
with
\[
c_0=1,\qquad
c_k=-c_{k-1}
\frac{(n-2k+1)(n-2k+2)}
     {2k(2r+1+2(n-k))}.
\]
It also checks the prime intervals, the four square classes and the
\(104\) low norms in this proof.

### Completion for degrees ten and higher

A square relation among the \(y_a\), compared with a pair flip,
must have equal exponents modulo two in that pair. Otherwise
\(y_{i,+}/y_{i,-}\) would be square, making \(v_i\) square in
contradiction to (7). Thus (7) proves that every square relation
is constant modulo two.

The remaining steps of the [Legendre argument](legendre-shifted-power-groups.html#shifted-fields)
use only the totally real group \(C_2\wr S_m\), a primitive
\(\rho\), the two quadratic characters of \(\lambda,\Delta\), and
the constant-vector conclusion over \(L\) at every prime.
All hold here with \(m\ge5\). In detail, adjoining the cyclotomic
field and \(\rho^{1/d}\) leaves just the constant relations over
the enlarged field by the [square descent](legendre-shifted-power-groups.html#square-descent)
and the [odd-prime descent](legendre-shifted-power-groups.html#odd-relations).
The [full lift](legendre-shifted-power-groups.html#full-lift)
gives (3) and the stated order.

## A bounded-degree calculation for the first eight indices {#small-shifts}

Let \(2\le n\le9\) and \(s=2m\le8\). The following finite procedure
works for every \(d\) with no input about unknown Galois groups.

1. **Original field.** Construct the real splitting field \(L\) of
   \(G_{r,n}\) by successively adjoining the roots. Its group \(H\)
   on the labels \(a\) is the [original group](gegenbauer-positive-power-groups.html)
   at power one, with the exceptional actions there included.
   In particular \([L:\mathbb Q]\le2^4\,4!=384\).
   The projection of each original root \(x_a\) to \(y_a=(1+x_a)/2\)
   is invertible, so this is also the field of the \(y_a\).
2. **Cyclotomic compatibility.** Put \(E_0=L(\mu_M)\). To compute
   \(\Gamma=\operatorname{Gal}(E_0/\mathbb Q)\), choose a monic
   irreducible factor \(g\) of \(\Phi_M\) over \(L\) and take
   \(\zeta_M\) as the corresponding root. Use the pairs
   \((\tau,h)\in H\times(\mathbb Z/M\mathbb Z)^\times\) satisfying
   \((\tau g)(\zeta_M^h)=0\). This is exactly the test for the two
   maps to extend simultaneously to the compositum.
3. **Relations.** For each \(c\in\{0,\ldots,d-1\}^s\), put
   \(A_c=\prod_a y_a^{c_a}\). Keep \(c\) in \(R\) precisely when
   \(\beta_c=A_c^{1/d}>0\) belongs to \(E_0\), using the explicit
   test below. Since \(E_0\) contains \(\mu_d\), this detects every
   \(d\)-th power relation there.
4. **Lifts.** For each \((\tau,h)\in\Gamma\), keep precisely the
   translations \(u\in(\mathbb Z/d\mathbb Z)^s\) satisfying
   \[
   \zeta_d^{\,\sum_a c_a u_a}
   =\frac{(\tau,h)(\beta_c)}{\beta_{P_\tau c}}
   \quad(c\in R),\qquad (P_\tau c)_{\tau(a)}=c_a.
   \tag{10}
   \]
   The right side is a \(d\)-th root of unity by taking powers, so
   these are finite linear congruences. The permutations (3) for
   these tuples constitute the exact answer.

The order in this range is
\[
\frac{|\Gamma|d^s}{|R|\kappa},
\]
where \(\kappa=2\) precisely for \(b=1\), \(2\mid d\) when the tuple
\((1,1+d,(d/2)_a)\) passes steps 2 and 4. Otherwise \(\kappa=1\).
Indeed the positive radicals have product with exponents \(c\)
equal to \(\beta_c\), proving necessity of (10). Kummer duality gives
the annihilator of \(R\) as the translation kernel, of order
\(d^s/|R|\). Every \((\tau,h)\) lifts by normality, so the full
coset given by (10) occurs. Enlarging by \(\mu_M\) and passing
back to the roots costs precisely the kernel tested by \(\kappa\),
as in the degree-ten-and-higher calculation.

### The relation test

Put \(w=\gcd(2,d)\). If \(\beta_c\in E_0\), all its conjugates
are real since complex conjugation is central in
\(\operatorname{Gal}(E_0/\mathbb Q)\). Over \(L\) it can therefore
only be sent to itself or, for even \(d\), its negative. Hence
\(z=\beta_c^w\in L\). Search for the unique positive \(z\) such that
\(z^{d/w}=A_c\). If none exists in \(L\), reject \(c\).
For odd \(d\), this \(z\) is \(\beta_c\). For even \(d\), use
one square test in \(E_0\), taking the positive root in the
chosen embedding when the test succeeds.

To bound the search independently of \(d\), take \(B_0>0\) to be
the leading coefficient of the primitive integral normalization of
\(G_{r,n}(2X-1)\). Each \(B_0y_a\) is integral. Then
\(B_0^{2s}z\) is integral because its \((d/w)\)-th power
\(B_0^{2sd/w}A_c\) is integral. All conjugates of \(z\) have
absolute value at most one since \(0<y_a<1\) for every label.
Thus it suffices to enumerate algebraic integers of \(L\) of absolute
value at most \(B_0^{2s}\) in every embedding. This is a finite lattice
search. Equivalently, enumerate monic integral polynomials of degrees
\(k\le384\), bounding the coefficient of degree \(k-j\) by
\(\binom kj B_0^{2sj}\) in absolute value, and take their roots in
\(L\). This proves termination independently of the size of the
power-composed polynomial.
