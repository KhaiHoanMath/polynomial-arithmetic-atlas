# Binomial Taylor sections at thirds

## 1. Factorization and full group {#taylor-third-power-groups-theorem}

For \(a\in\{-2,-1,1,2\}\), put \(s=a/3\) and
\[
 B_{s,n}(X^d)=\sum_{j=0}^{n}\frac{(s)_j}{j!}X^{dj},
 \qquad n,d\ge1 .
\]
The factorial \((s)_j\) is rising. Every member is irreducible over
\(\mathbb Q\), of degree \(nd\). Its group on the \(n\) blocks is
\[
 H=\begin{cases}
 A_n & a>0,\quad n=a(t^2-1)/3,\quad
          t\ge5\text{ odd},\quad 3\nmid t,\\
 S_n & \text{otherwise}.
 \end{cases}
 \tag{1}
\]
Here \(t\) is an integer. In particular the cube-root sequence
\(s=-1/3\) has \(S_n\) on the blocks in every degree.

For \(n\ge4\) set
\[
 c_n=\frac{(s)_n}{n!},\qquad
 \lambda=\frac{(-1)^n}{c_n},\qquad
 \Delta=(-1)^{n(n-1)/2}\frac{s(s+n)^{n-1}}{c_n^n}.
\]
The exact action is
\((i,j)\mapsto(\sigma(i),zj+b_i)\) with \(\sigma\in H\) and the
[explicit sum and sign tests](taylor-signed-norm-groups.html#signed-norm-formula)
for \(\lambda,\Delta\), taking \(h=1\).
Its order is \(|H|d^n\varphi(2d)/(\varepsilon J\kappa)\).
For \(n\le3\) the exact action is specified in Section 2.

**Proof.** Irreducibility in the full range is the
[all-power factorization theorem for thirds](third-taylor-powers.html#third-taylor-powers-theorem).
The [complementary-cycle criterion](taylor-small-denominator-witnesses.html#denominator-criterion)
proves the primitive product, all Kummer witnesses and the alternating
test in degrees at least four. A negative \(a\) could pass the even-degree
square test only if \(|a|(3n-|a|)\) were square, impossible modulo three.
A positive \(a\) requires \(4\mid n\) and \(a(a+3n)\) square. As \(a=1\)
or \(2\) is squarefree this is equivalent to \(a+3n=at^2\). The
divisibility by four forces \(t\) odd, and reduction modulo three
excludes \(3\mid t\). Conversely those conditions give \(4\mid n\)
and the required square. This proves (1), and the signed-norm theorem
applies. It also applies for \(n\ge4\) to any \(B_{s,n}(cX^d)\) with
\(c\in\mathbb Q^\times\) after
[recomputing the norm](taylor-signed-norm-groups.html#rational-rescaling)
as \(\lambda/c^n\). This argument treats the power explicitly, beyond
the [original cube-root group](cube-root-taylor-complete-groups.html).

## 2. Every power in the first three degrees

Use the following data in the
[rational-seed construction](taylor-local-and-radical-tests.html#rational-seeds),
with the roots of \(B_{a/3,n}\) as written. For a linear seed use the
single root \(-3/a\) and trivial group. The other two columns give
the square classes of the discriminants.

| \(a\) | Quadratic, \(H=C_2\) | Cubic, \(H=S_3\) |
|:--:|:--:|:--:|
| \(-2\) | \(2\) | \(-6\) |
| \(-1\) | \(5\) | \(-15\) |
| \(1\) | \(-7\) | \(-42\) |
| \(2\) | \(-1\) | \(-15\) |

The [small-degree proof](taylor-small-denominator-witnesses.html#denominator-small)
checks every entry. For \(n=2,a=2\) use \(w=\gcd(d,4)\), and elsewhere
\(w=\gcd(d,2)\). Thus the relation lattice and its phase congruences
require only a seed field of degree at most six and at most two successive
square tests per relation in its cyclotomic compositum.

For example at \(s=-1/3,n=2\) the monic polynomial is \(Y^2+3Y-9\).
Its root product \(-9\) has valuation gcd two. Over
\(\mathbb Q(\sqrt5)\) neither root is square since its norm is negative,
and their product is also nonsquare there. Thus \(d=2\) gives two
independent flips and the group \(C_2\wr S_2\) of order eight.
The low-degree test takes account of this nonprimitive product at every
exponent.
