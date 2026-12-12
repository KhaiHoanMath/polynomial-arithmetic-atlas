# Binomial Taylor sections at quarters

## 1. The two exceptional powers and the general group {#taylor-quarter-power-groups-theorem}

Let \(s=a/4\), \(a\in\{-3,-1,1,3\}\). For \(n,d\ge1\) put
\[
 B_{s,n}(X^d)=\sum_{j=0}^{n}\frac{(s)_j}{j!}X^{dj},
\]
with rising factorials. Every member is irreducible over \(\mathbb Q\)
except for the following complete factorizations, \(k\ge1\).
\[
\begin{aligned}
 B_{-1/4,1}(X^{2k})&=-\tfrac14(X^k-2)(X^k+2),\\
 B_{1/4,1}(X^{4k})&=\tfrac14
 (X^{2k}-2X^k+2)(X^{2k}+2X^k+2).
\end{aligned}
\]
This is the [quarter-parameter factorization theorem](quarter-taylor-powers.html#quarter-taylor-powers-theorem).
In the first line both factors are Eisenstein at two. In the second,
the Gaussian roots \(\pm1\pm i\) at \(k=1\) have valuation one
at \(1+i\). A \(k\)-th root therefore has degree \(k\) over
\(\mathbb Q(i)\) and \(2k\) over \(\mathbb Q\).

The group \(H\) on the original \(n\) roots is \(S_n\) except that it
is \(A_n\) precisely for
\[
 a>0,\quad n=a(t^2-1)/4,\quad
 t\ge7,\quad t\equiv\pm1\pmod8,\quad t\in\mathbb Z .
\]
For every \(n\ge4\) put
\[
 c_n=\frac{(s)_n}{n!},\qquad
 \lambda=(-1)^n/c_n,\qquad
 \Delta=(-1)^{n(n-1)/2}\frac{s(s+n)^{n-1}}{c_n^n}.
\]
The full group is the image of the
[signed-norm tuples](taylor-signed-norm-groups.html#signed-norm-formula)
with these data and \(h=1\). It acts by
\((i,j)\mapsto(\sigma(i),zj+b_i)\) and has order
\(|H|d^n\varphi(2d)/(\varepsilon J\kappa)\).

**Proof.** The [common cycle and radical proof](taylor-small-denominator-witnesses.html#denominator-criterion)
verifies all hypotheses. The even-degree discriminant test excludes
negative \(a\), since \(|a|(4n-|a|)\equiv3\bmod4\). For positive
\(a\) it requires \(4\mid n\) and \(a(a+4n)\) square.
The integer \(a\) is odd and squarefree. Thus \(a+4n=at^2\) with
\(t^2\equiv1\bmod16\), equivalently \(t\equiv\pm1\bmod8\),
giving the stated indices in both directions.
For \(n\ge4\) the [rescaling proof](taylor-signed-norm-groups.html#rational-rescaling)
also covers \(B_{s,n}(cX^d)\), \(c\in\mathbb Q^\times\), with the
norm data recomputed from \(\lambda/c^n\).

## 2. Small degrees and the joint actions

Use the [rational-seed test](taylor-local-and-radical-tests.html#rational-seeds)
for \(n=1,2,3\) with the actual seed roots. The linear root is
\(-4/a\). For \(a=-3,-1,1,3\) in order, the quadratic discriminant
classes are \(15,7,-1,-33\), and the cubic classes are
\(-30,-14,-30,-462\). The groups are \(C_2\) and \(S_3\) by the
[small-degree verification](taylor-small-denominator-witnesses.html#denominator-small).
Only \(a=1,n=2\) uses \(w=\gcd(d,4)\). All other cases use
\(w=\gcd(d,2)\). This gives every group by finite congruences in
the corresponding field.

In the two reducible cases one can write the whole action more simply.
Let \(e=d/2\) and \(\theta=2^{1/e}>0\).

* For \(a=-1,n=1,2\mid d\), label the roots by \(\zeta_d^j\theta\).
  The action is \(j\mapsto zj+2t\), where \(z\in U_d\) and
  \(t\in\mathbb Z/e\mathbb Z\). Impose \((-1)^t=\chi_2(z)\)
  exactly when \(8\mid d\).
* For \(a=1,n=1,4\mid d\), label them by
  \(\zeta_d^j\zeta_{2d}\theta\). The action is the image of
  \[
   j\longmapsto zj+2t+\frac{z-1}{2},\qquad
   z\in U_{2d},\quad t\in\mathbb Z/e\mathbb Z,\qquad
   (-1)^t=\chi_2(z).
  \]
  The order is \(d\varphi(d)/4\).

Here \(U_M=(\mathbb Z/M\mathbb Z)^\times\) and \(\chi_2\) is the
quadratic character of discriminant eight. In the first case the field
is \(\mathbb Q(\mu_d,\theta)\). In the second it becomes
\(\mathbb Q(\mu_{2d},\theta)\) after adjoining \(\mu_{2d}\).
The only possible abelian relation on \(\theta\) is the square-root
relation, as in the [positive radical calculation](taylor-signed-norm-groups.html#signed-norm-proof).
In the second case it always occurs because \(e\) is even and
\(8\mid2d\). The kernel on the actual roots then has order two.
Its nonidentity element has \(z=1+d\), \(t=d/4\), which passes the
test since \(\chi_2(1+d)=(-1)^{d/4}\). These actions describe both
irreducible factors simultaneously.
