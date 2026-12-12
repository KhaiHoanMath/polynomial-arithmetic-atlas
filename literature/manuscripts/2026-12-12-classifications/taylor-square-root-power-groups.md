# Square-root Taylor sections under every power

## 1. Exact classification {#taylor-square-root-power-groups-theorem}

Write
\[
 B_n(Y)=\sum_{k=0}^{n}\frac{(-1/2)_k}{k!}Y^k,\qquad
 c_n=\frac{(-1/2)_n}{n!}.
\]
These are the Taylor sections of \(\sqrt{1-Y}\). Every \(B_n(X^d)\)
with \(n,d\ge1\) is irreducible over \(\mathbb Q\).
For \(n\ge2\) the exact group is given by the
[signed-norm formula](taylor-signed-norm-groups.html#signed-norm-formula)
with
\[
 H=S_n,\qquad \lambda=\frac{(-1)^n}{c_n},\qquad
 \Delta=(-1)^{n(n-1)/2}\frac{(-1/2)(n-1/2)^{n-1}}{c_n^n}.
\]
It acts by \((i,j)\mapsto(\sigma(i),zj+b_i)\) with the two explicit
character tests there. For the valuation gcd \(h\) and \(e=d/\gcd(d,h)\),
\[
 h=\begin{cases}3& n=2,\\4& n=3,\\1& n\ge4,\end{cases}
 \qquad
 |G|=\frac{n!\,d^{n-1}e\varphi(2d)}{\varepsilon J\kappa}.
\]
For example, the orders at \((n,d)=(2,3),(2,6),(3,4),(3,8)\) are
\(12,48,192,768\). The powers of the two small products affect the answer.

At \(n=1\) the polynomial is proportional to \(X^d-2\). It is
Eisenstein at two. The group consists of \(j\mapsto zj+t\) with
\(z\in(\mathbb Z/d\mathbb Z)^\times\), \(t\in\mathbb Z/d\mathbb Z\).
Impose \((-1)^t=\chi_2(z)\) exactly when \(8\mid d\).
Indeed, among radicals \(2^{1/r}\) with \(r\mid d\), only the square
root can be nonrational and abelian, since higher positive-root fields
are real and nonnormal. Its conductor is eight.

## 2. Proof above degree three

The [seed theorem](half-integral-taylor-complete-groups.html#half-integral-complete)
establishes \(S_n\) in every degree and records the computational
antecedent of Katz and Rivin. The
[earlier factorization](half-integral-taylor-powers.html#ffi-thm-taylor-negative)
already covers every power. For the exact group, the
[Taylor identities](taylor-local-and-radical-tests.html#taylor-translation)
give the displayed product and discriminant, whose degree-four square
class is \(-7\). The
[prime and Frobenius proof](taylor-local-and-radical-tests.html#fixed-half-progressions)
gives a prime of product valuation \(-1\) and an unequal-coordinate
Kummer vector at every prime exponent. The additional Frobenius tests
occur precisely in degrees four through seven. Thus all hypotheses
of the signed-norm theorem hold.

## 3. The nonprimitive products in degrees two and three

For \(n=2\) the monic polynomial is \(Y^2+4Y-8\). Its field
\(\mathbb Q(\sqrt3)\) has only the roots of unity \(\pm1\).
The product is \(-8\), and the three classes \(3,-2,-6\) are
distinct and omit \(-1\). The ratio of the two roots in one order is
\(-(2+\sqrt3)\). The positive unit \(2+\sqrt3\) is the least unit
greater than one in \(\mathbb Z[\sqrt3]\). Indeed norm \(-1\)
is impossible modulo three and the first solution of \(u^2-3v^2=1\)
with \(u,v>0\) is \((2,1)\). A putative odd-prime root of the ratio
would be a unit, whose negative lies strictly between one and this
least unit. This proves the
[quadratic criterion](taylor-signed-norm-groups.html#small-descent).

For \(n=3\) the monic polynomial is \(Y^3+2Y^2+8Y-16\). Its
discriminant is \(-12800\) of class \(-2\). At two its Newton
vertices are \((0,4),(2,1),(3,0)\). One root lies in
\(\mathbb Q_2\), while the other two have valuation \(3/2\), so the
local splitting field is ramified quadratic. Thus the normalized
vector is \((3,3,2)\). The coordinates differ by one and the sum
is nonzero modulo three. Consequently the conjugates span the full
permutation module modulo three, proving the
[cubic criterion](taylor-signed-norm-groups.html#small-descent).
The product \(16\) gives \(h=4\).

Finally \(n\nmid h\) for every \(n\ge2\). The
[rational scaling lemma](taylor-signed-norm-groups.html#rational-rescaling)
therefore gives the same irreducibility and group prescription for
\(B_n(cX^d)\) with any \(c\in\mathbb Q^\times\), after recomputing
the norm data from \(\lambda/c^n\).
