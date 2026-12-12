# Binomial Taylor sections at five halves

## 1. Exact arithmetic group {#taylor-five-halves-power-groups-theorem}

Write
\[
 c_k=\frac{(5/2)_k}{k!},\qquad B_n(Y)=\sum_{k=0}^n c_kY^k .
\]
For every \(n,d\ge1\), \(B_n(X^d)\) is irreducible over \(\mathbb Q\).
For \(n\ge2\) the group on the blocks is alternating exactly at
\(n=10r(r+1)\), \(r\in\mathbb Z_{\ge1}\), beginning at \(20\).
Denote this group by \(H=A_n\) there, and set \(H=S_n\) otherwise.
The full permutation group comes from the
[signed-norm formula](taylor-signed-norm-groups.html#signed-norm-formula)
with \(h=1\) and
\[
 \lambda=(-1)^n/c_n,\qquad
 \Delta=(-1)^{n(n-1)/2}\frac{(5/2)(n+5/2)^{n-1}}{c_n^n}.
\]
The action is \((i,j)\mapsto(\sigma(i),zj+b_i)\), with exactly
the linked sum and sign constraints, and its order is
\(|H|d^n\varphi(2d)/(\varepsilon J\kappa)\).
In degrees \(n\ge2\), the same statement of irreducibility and the
[group rule for rational scales](taylor-signed-norm-groups.html#rational-rescaling)
hold for \(B_n(cX^d)\), \(c\in\mathbb Q^\times\), after computing
the new norm data from \(\lambda/c^n\).

For \(n=1\) the sole seed root is \(-2/5\) of valuation one at two.
Its \(d\)-th roots have group \(j\mapsto zj+t\) with
\(z\in(\mathbb Z/d\mathbb Z)^\times\), \(t\in\mathbb Z/d\mathbb Z\),
subject only to \((-1)^t=\chi_{-10}(z)\) when \(40\mid d\).
Indeed the valuation proves irreducibility and the
[abelian radical lemma](cubic-seed-radical-groups.html#abelian-radicals)
allows only a square-root relation in \(\mathbb Q(\mu_d)\).
The discriminant of \(\mathbb Q(\sqrt{-10})\) is \(-40\).

## 2. Proof in every degree

The [undilated theorem](half-integral-taylor-complete-groups.html#half-integral-complete)
proves \(H\). In even degree the
[Taylor discriminant identity](taylor-local-and-radical-tests.html#taylor-translation)
reduces its class to \((-1)^{n/2}5(5+2n)\). A square requires
\(5+2n=5(2r+1)^2\), equivalently \(n=10r(r+1)\), and all
these indices are multiples of four. The quartic class is \(65\).

For \(n\ge4\) the [prime-interval calculation](taylor-local-and-radical-tests.html#fixed-half-progressions)
gives a prime of norm valuation \(-1\). In this progression the
normalized local values \(j/\gcd(j,n)\), \(j=(q-5)/2\) for
\(q>n\) and \(1\le j<n\), have gcd one at every index.
They alone give all required prime radical witnesses.

In the first two nonlinear degrees the prime \(q=7\) has \(j=1\).
At \(n=2\) the monic seed \(Y^2+4Y/7+8/35\) has field
\(\mathbb Q(\sqrt{-5})\), with roots of unity \(\pm1\).
The classes of the discriminant, product and their product are
\(-5,70,-14\), distinct and omitting \(-1\). The local valuations
\(0,-1\) rule out all proper powers of the root ratio.
At \(n=3\) the monic seed
\[
 Y^3+\frac23Y^2+\frac8{21}Y+\frac{16}{105}
\]
has discriminant \(-61952/231525\) of class \(-42\).
The vector \((0,-1,-1)\) gives unequal entries at every prime and
has nonzero sum modulo three. In particular its conjugates span
the full permutation module there. Both root products have valuation
\(-1\) at seven. Thus the [quadratic and cubic tests](taylor-signed-norm-groups.html#small-descent)
complete the proof. The transitive action agrees with the
[all-power factorization theorem](half-integral-taylor-powers.html#ffi-thm-taylor-positive).
