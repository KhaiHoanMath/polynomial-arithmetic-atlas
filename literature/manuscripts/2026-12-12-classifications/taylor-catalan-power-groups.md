# Catalan Taylor polynomials under every power

## 1. The complete rational theorem {#taylor-catalan-power-groups-theorem}

Put
\[
 a_k=\frac1{k+1}\binom{2k}{k},\qquad P_n(Y)=\sum_{k=0}^n a_kY^k .
\]
For every \(n\ge2\), \(d\ge1\) and \(c\in\mathbb Q^\times\),
**\(P_n(cX^d)\) is irreducible over \(\mathbb Q\)**. Its exact permutation
group is given by the [signed-norm formula](taylor-signed-norm-groups.html#signed-norm-formula)
with data
\[
 H=S_n,\qquad
 \lambda=\frac{(-1)^n}{a_nc^n},\qquad
 \Delta=\operatorname{disc}\!\left(\frac{P_n(cY)}{a_n c^n}\right).
 \tag{1}
\]
Only the square class of the discriminant enters the formula, so
\(\operatorname{disc}(P_n)\) can be used for the character test.
On the \(nd\) roots the action is
\((i,j)\mapsto(\sigma(i),zj+b_i)\). The allowed sums of the \(b_i\)
and signs of \(\sigma\) are exactly those of the linked theorem. In
particular at \(c=1\) its order is
\[
 \frac{n!\,d^n\varphi(2d)}{\varepsilon J\kappa}
\]
with the explicit conductor and image tests there. The proof below
establishes the required primitive product and all radical exponents.

At \(n=1\) in the original normalization \(c=1\), write
\(d=2^a u\) with \(u\) odd. Then
\[
 P_1(X^d)=X^d+1=\prod_{r\mid u}\Phi_{2^{a+1}r}(X).
\]
These are the irreducible cyclotomic factors, so the polynomial is
irreducible just when \(u=1\). The splitting field is
\(\mathbb Q(\zeta_{2d})\), with \(U_{2d}=(\mathbb Z/2d\mathbb Z)^\times\)
multiplying the odd exponent labels modulo \(2d\). At \(n=0\) the
section is the unit \(1\).

## 2. The local valuation that detects every radical exponent

The group \(S_n\) before substitution is
[Nguyen-Dang, Theorem E](https://hub.valency.io/works/W_mep2xkcu_v3),
using [Seki, Theorem 1.1](https://arxiv.org/abs/2609.10526).
The [all-degree seed proof](catalan-complete-groups.html#catalan-complete-theorem)
also treats number fields under its stated threshold. We use the
rational base group and the following consequence of its
[local factorization](catalan-complete-groups.html#catalan-local-cycles).

First take \(c=1\). For \(n\ge3\) choose a prime \(n+1<q<2n\).
At \(n=3,4,5\) take \(5,7,7\), respectively. For \(n\ge6\),
[Ramanujan, Section 2, (18)](https://ramanujan.sirinudi.org/Volumes/published/ram24.html)
gives two primes between \(n\) and \(2n\), so one exceeds \(n+1\).
Write \(j=(q-1)/2\). The coefficients are units at \(q\) up to index
\(j\) and have valuation one thereafter, since \(k+1<q\) for
\(k\le n\) and \(2n<2q\). In particular \(v_q(\lambda)=-1\).

We have the reduction
\[
 P_n(Y)\equiv
 \frac{1-(1-4Y)^{j+1}}{4(j+1)Y}\pmod q.
 \tag{2}
\]
Indeed \(\binom{2k}{k}\equiv(-4)^k\binom jk\) through degree \(j\),
and integration of \((1-4Y)^j\) gives (2). The right side has \(j\)
distinct nonzero roots, since \(j+1\) is prime to \(q\) and the simple
root zero in its numerator has been removed.

The \(j\) unit roots therefore split over an unramified extension.
The other \(n-j\) roots have valuation \(-1/(n-j)\) from the single
rising edge. They form one tame, totally ramified factor of degree
\(n-j\). Over the maximal unramified field they still form one orbit,
so the splitting field has ramification index exactly \(n-j\).
Its integral valuation vector on the roots is
\[
 (\underbrace{0,\ldots,0}_{j},
   \underbrace{-1,\ldots,-1}_{n-j}).
\]
This gives an [unequal-coordinate Kummer vector](taylor-local-and-radical-tests.html#frobenius-phases)
for every prime \(p\). At \(n=4\) the discriminant of \(P_4\) is
\(533489=11^2\cdot4409\), hence its class is different from \(-3\).
This verifies every hypothesis of the signed-norm theorem in degrees
at least four.

## 3. The two smaller degrees and arbitrary rational scale

At \(n=3\) the polynomial \(1+Y+2Y^2+5Y^3\) has discriminant
\(-543=-3\cdot181\). The valuation vector at \(5\) is
\((0,0,-1)\). Its conjugates span the full permutation module even in
characteristic three, so the [cubic criterion](taylor-signed-norm-groups.html#small-descent)
applies.

At \(n=2\), \(P_2(Y)=1+Y+2Y^2\) has splitting field
\(\mathbb Q(\sqrt{-7})\), whose only roots of unity are \(\pm1\).
Its root product is \(1/2\). The three classes \(-7,2,-14\) are
distinct, nontrivial and omit \(-1\). At \(2\) the Newton polygon
has edges of width one with slopes zero and one. Both roots are
therefore in \(\mathbb Q_2\), and their ratio has valuation \(1\)
or \(-1\). It cannot be any proper power in the quadratic field.
These are precisely the hypotheses of the
[quadratic criterion](taylor-signed-norm-groups.html#small-descent).

Finally replacing \(Y\) by \(cY\) divides every root by \(c\).
The [rescaling argument](taylor-signed-norm-groups.html#rational-rescaling)
preserves the unequal phases and both lower-degree criteria. Since the
original product has a valuation \(-1\), the new valuation vector cannot
vanish when \(n\ge2\). The signed-norm result now proves (1), including
transitivity of the full root action. The field and order for \(n=1\)
follow separately from the cyclotomic factorization.
