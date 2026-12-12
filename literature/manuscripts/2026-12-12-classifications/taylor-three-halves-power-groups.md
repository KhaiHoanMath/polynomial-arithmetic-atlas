# Binomial Taylor sections at three halves

## 1. The action on all roots {#taylor-three-halves-power-groups-theorem}

Let \(B_n(Y)=\sum_{k=0}^n c_kY^k\), \(c_k=(3/2)_k/k!\).
For \(n,d\ge1\) the polynomial \(B_n(X^d)\) is irreducible over
\(\mathbb Q\). For \(n\ge2\) define
\[
\begin{aligned}
 H&=\begin{cases}
 A_n&n=6r(r+1),\quad r\in\mathbb Z_{\ge1},\\
 S_n&\text{otherwise},
 \end{cases}\\
 \lambda&=\frac{(-1)^n}{c_n},\\
 \Delta&=(-1)^{n(n-1)/2}\frac{(3/2)(n+3/2)^{n-1}}{c_n^n}.
\end{aligned}
\]
The full group acts by \((i,j)\mapsto(\sigma(i),zj+b_i)\),
where \(\sigma\in H\) and the
[signed-norm sum and character tests](taylor-signed-norm-groups.html#signed-norm-formula)
apply with \(h=1\). Its order is
\(|H|d^n\varphi(2d)/(\varepsilon J\kappa)\).
The first alternating group on blocks occurs at \(n=12\).
For any \(c\in\mathbb Q^\times\) and \(n\ge2\), the
[rational scaling rule](taylor-signed-norm-groups.html#rational-rescaling)
also gives irreducibility and the full group of \(B_n(cX^d)\), with
norm data recomputed from \(\lambda/c^n\).

At \(n=1\), use \(X^d+2/3\). The group consists of \(j\mapsto zj+t\)
with \(z\in(\mathbb Z/d\mathbb Z)^\times\), \(t\in\mathbb Z/d\mathbb Z\).
Impose \((-1)^t=\chi_{-6}(z)\) exactly when \(24\mid d\). Indeed
the valuation of \(-2/3\) at two is one, giving irreducibility.
By the [abelian radical lemma](cubic-seed-radical-groups.html#abelian-radicals)
an \(r\)-th root in the cyclotomic field with \(r\mid d\) forces
\(r\mid\gcd(2,r)\). The quadratic field has discriminant \(-24\),
so Kummer duality gives the displayed action.

## 2. Proof of the group criterion

The [seed calculation](half-integral-taylor-complete-groups.html#half-integral-complete)
gives the stated \(H\) in all degrees. For even \(n\) the
[discriminant identity](taylor-local-and-radical-tests.html#taylor-translation)
gives the class \((-1)^{n/2}3(3+2n)\). A square requires
\(3+2n=3(2r+1)^2\), hence \(n=6r(r+1)\), and these indices
are all multiples of four. In particular the quartic has class \(33\).

At \(n\ge4\) the [fixed-half progression](taylor-local-and-radical-tests.html#fixed-half-progressions)
proves the primitive product and every unequal-coordinate witness.
The only extra case is \(n=5,p=2\). Modulo \(17\) the monic seed
has factor degrees \(1,4\), with phases \(1,-1\), so the same
criterion holds.

At \(n=2\) the monic polynomial \(Y^2+4Y/5+8/15\) has field
\(\mathbb Q(\sqrt{-21})\), with only \(\pm1\) as roots of unity.
The classes of its discriminant, product and their product are
\(-21,30,-70\), distinct and omitting \(-1\). The prime \(q=5\)
gives \(j=1\) in the local calculation, hence valuations \(0,-1\).
The ratio is no proper power. At \(n=3\) the monic polynomial
\[
 Y^3+\frac67Y^2+\frac{24}{35}Y+\frac{16}{35}
\]
has discriminant \(-124416/42875\) of class \(-210\).
At \(q=5\) its normalized vector is \((0,-1,-1)\).
This has unequal entries at every prime and nonzero sum modulo three.
Thus the [two lower-degree criteria](taylor-signed-norm-groups.html#small-descent)
apply, and the product has valuation \(-1\) in both cases.
The group calculation recovers the
[earlier all-power irreducibility](half-integral-taylor-powers.html#ffi-thm-taylor-positive).
