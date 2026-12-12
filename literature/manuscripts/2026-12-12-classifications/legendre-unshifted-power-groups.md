# Legendre residuals under unshifted power substitutions

## The group for every index and exponent {#legendre-unshifted-power-groups-theorem}

For \(n=2m+\epsilon\ge2\), \(\epsilon\in\{0,1\}\), put
\(\Lambda_n(Y)=P_n(Y)/Y^\epsilon\), with \(P_n(1)=1\).
We compute the arithmetic group over \(\mathbb Q\) of
\(\Lambda_n(X^d)\) for every \(d\ge1\). The
[companion theorem for both shifts](legendre-shifted-power-groups.html#legendre-shifted-power-groups-theorem)
gives the exact groups of \(\Lambda_n(2X^d\pm1)\), including the
Delannoy normalization. If \(n\) is odd,
restoring \(X^d\) adds only a rational zero of multiplicity \(d\).

Let \(e=2d\). Write \(\Lambda_n(X)\) as a nonzero rational multiple
of the monic polynomial \(F(X^2)\), with
\[
F(Y)=\sum_{k=0}^{m}
   \frac{(-1)^k n!(1/2)_{n-k}}{4^k k!(n-2k)!(1/2)_n}Y^{m-k}.
\]
Here \((a)_j\) denotes the rising factorial. Define
\[
\lambda=\frac{n!}{4^m m!(m+\epsilon+1/2)_m},\qquad
\Delta=\operatorname{disc}(F).
\]
The [positive Gegenbauer discriminant formula](gegenbauer-positive-power-groups.html#gegenbauer-positive-power-groups-theorem)
at \(r=0\) computes \(\Delta\) directly.

**Theorem.** The polynomial \(\Lambda_n(X^d)\) is irreducible.
Label its \(2md\) roots as \(w_i^{1/e}\zeta_e^j\), where
\(w_1,\ldots,w_m\) are the roots of \(F\) and the radicals are
positive. Its exact Galois group is
\(\mathscr G(e,e;S_m,\lambda,\Delta)\) in the
[positive-root theorem](positive-root-radical-groups.html#positive-root-radical-groups-theorem).
In detail, the permutations are
\[
(i,j)\longmapsto(\sigma(i),hj+u_i),\qquad
\sigma\in S_m,\quad h\in(\mathbb Z/e\mathbb Z)^\times,\quad
u_i\in\mathbb Z/e\mathbb Z.
\]
Put \(s=\sum_i u_i\), write \(D(a)\) for the fundamental discriminant
of \(\mathbb Q(\sqrt a)\), and let
\(\chi_a(h)=\left(\frac{D(a)}{h}\right)\).

* If \(D(\lambda)\mid e\), impose \((-1)^s=\chi_\lambda(h)\).
* For \(m\ge2\), if \(D(\Delta)\mid e\), impose
  \(\operatorname{sgn}\sigma=\chi_\Delta(h)\). Otherwise, if
  \(D(\Delta\lambda)\mid e\), impose
  \(\operatorname{sgn}\sigma=(-1)^s\chi_{\Delta\lambda}(h)\).

There are no further conditions. The order is
\(m!e^m\varphi(e)/2^t\), where \(t\) is the number of imposed
conditions. In particular \(d=1\) gives the original \(C_2\wr S_m\).
For comparison, at \(n=4\), the discriminant and norm classes are
\(30\) and \(105\). Their product has class \(14\). For \(d=28\)
only the product test applies, so the permutation sign is coupled to
the total translation parity and the character of conductor \(56\).

## The prime separating the folded roots {#proper-prime}

The [unpowered Legendre theorem](legendre-complete-groups.html#legendre-complete-theorem)
gives \(S_m\) on the root squares. At \(m=1\) the folded root is
\(1/3\) or \(3/5\), and the theorem is just the rational-binomial
calculation.

Suppose \(n\ge4\) and choose an odd prime \(q\) with
\[
n+\epsilon+1<q<2n.
\]
The [Jacobi reduction at \(r=0\)](gegenbauer-positive-power-groups.html#pair-groups)
shows that the folded polynomial has \(j=(2n+1-q)/2\) roots of
\(q\)-adic valuation \(-1/j\), and all the others are units.
The splitting field has ramification index \(j\), and \(0<j<m\).
It follows that \(v_q(\lambda)=-1\). The valuation criterion of the
[positive-root theorem](positive-root-radical-groups.html#relation-witnesses)
supplies all prime-exponent tests for \(m\ge3\). At \(n=4\), take
\(q=7\). The ratio of the two roots has normalized valuation
\(\pm1\) and the distinct square classes \(30,105\) above verify
the quadratic hypotheses.

For \(n\ge24\), [Nagura's theorem](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf)
applied at \(n+\epsilon+1\) gives such a prime, since
\(6(n+\epsilon+1)/5<2n\). Between \(6\) and \(23\) inclusive,
the primes \(11,17,23,29\) work respectively on the overlapping
intervals \([6,8],[9,14],[12,20],[15,23]\).
Only the index \(n=5\) remains.

## The exceptional prime interval at degree five {#degree-five}

Here
\[
F(Y)=Y^2-\frac{10}{9}Y+\frac5{21},\quad
w_\pm=\frac{35\pm2\sqrt{70}}{63},\quad
\frac{w_+}{w_-}=\frac{43+4\sqrt{70}}{27}.
\]
The folded splitting field is \(\mathbb Q(\sqrt{70})\), whereas the
norm has square class \(105\) and valuation one at five. The Newton
polygon at three gives root valuations \(-2,1\). Both slopes have
width one, so the field splits at three and the ratio has normalized
valuation \(\pm3\). Every odd-prime power is excluded except possibly
a cube. Reduce at the prime over \(31\) with \(\sqrt{70}\equiv15\).
The ratio becomes \(13\), and \(13^{10}\equiv5\not\equiv1\bmod31\).
It cannot be a cube. This verifies the last quadratic case and proves
the theorem.

The [earlier factorization proof](orthogonal-all-power-transfers.html#wfi-thm-legendre-powers)
also treats the shifted arguments \(2X^d-1\) and \(2X^d+1\).
Their [permutation groups](legendre-shifted-power-groups.html)
use two sets of \(d\) roots for each square, with separate translations.
In the unshifted coordinate these \(2d\) roots form a single orbit of
scalar rotations.
