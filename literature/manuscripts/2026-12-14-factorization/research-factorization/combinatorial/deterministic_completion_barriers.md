# Final deterministic completion search: exact barriers

Research date: 14 December 2026. This note records unsuccessful approaches, not catalogue upgrades. It concerns the complete original scopes of the two rows below. No finite verification or restricted subfamily is presented as a completion.

## 1. Exact original scopes

`frobenius-euler-arithmetic` asks for factorization over \(\mathbb Q\) of every
\[
\frac{(1-u)e^{xt}}{e^t-u}
=\sum_{n\geq0}H_n(x\mid u)\frac{t^n}{n!},
\qquad u\in\mathbb Q\setminus\{0,1,-1\},\quad n\geq1.
\]
The existing valuation theorem says that every factor degree is divisible by
\(n/\gcd(n,h)\), where \(h\) is the gcd of the nonzero \(|v_p(u)|\). The Atlas also already proves the complete degree-three classification. Neither statement determines all degrees when \(\gcd(n,h)>1\).

`lanneauthiffeault-polynomials` asks for factorization of every
\[
L_{a,b}(X)=X^{2b}-X^{b+a}-X^b-X^{b-a}+1,
\qquad 0<a<b,\quad\gcd(a,b)=1.
\]
The existing notes determine all cyclotomic factors and prove irreducibility of the noncyclotomic residual for every \(b\leq250\). The question left here is the residual for unbounded \(a,b\).

## 2. Frobenius–Euler: the valuation failure is substantive

The rational change of variable
\[
F_n(z,u)=(1-u)^nH_n\left(\frac{z+1}{1-u}\middle|u\right)
\]
preserves rational factor degrees. Its generating series is
\[
\sum_{n\geq0}F_n(z,u)\frac{t^n}{n!}
=\frac{(1-u)e^{(z+1)t}}{e^{(1-u)t}-u}.
\]
Consequently
\[
\begin{aligned}
F_1&=z,\\
F_2&=z^2+u,\\
F_3&=z^3+3uz-u(u+1),\\
F_4&=z^4+6uz^2-4u(u+1)z+u(u^2+7u+1).
\end{aligned}
\]
In particular, for every allowed rational \(u\), the quadratic splits over \(\mathbb Q\) if and only if \(-u\) is a rational square. Its roots in the original coordinate are
\[
x=\frac{1\pm\sqrt{-u}}{1-u}.
\]
Thus one cannot replace the valuation theorem by an assertion that all the remaining specializations are irreducible. For instance, \(u=-4\) is allowed and \(H_2(x\mid-4)=(x-3/5)(x+1/5)\).

The first genuinely new higher-degree factorization pattern already creates a nontrivial rational-point problem. Suppose \(u\neq0,-1\). Then \(F_4\) is a product of two rational monic quadratics precisely when there is an \(a\in\mathbb Q^\times\) for which, on writing \(w=a^2\),
\[
w^3+12uw^2-4u(u-1)^2w-16u^2(u+1)^2=0. \tag{1}
\]
Indeed, compare coefficients in
\[
F_4=(z^2+az+b)(z^2-az+d).
\]
The cubic coefficient forces the displayed opposite signs, and the nonzero linear coefficient forces \(a\neq0\). The remaining equations are
\[
b+d=6u+a^2,\quad a(d-b)=-4u(u+1),\quad bd=u(u^2+7u+1).
\]
Eliminating \(b,d\) gives (1). Conversely, from a nonzero rational square \(w=a^2\) satisfying (1), define
\[
b=\frac{6u+w+4u(u+1)/a}{2},\qquad
d=\frac{6u+w-4u(u+1)/a}{2}.
\]
Then all three equations hold, proving sufficiency.

Put \(c=w/u\). Equation (1) becomes
\[
4(c+4)(u+u^{-1})=N(c),\qquad N(c)=c^3+12c^2+8c-32.
\]
The case \(c=-4\) is impossible, since \(N(-4)=64\). Rational solutions therefore give rational points on
\[
v^2=N(c)^2-64(c+4)^2
=c(c^2+12c+16)(c^3+12c^2-64). \tag{2}
\]
Conversely, away from the exceptional denominator, recover
\[
u=\frac{N(c)+v}{8(c+4)}
\]
and additionally require \(cu\) to be a nonzero rational square. The degree-six polynomial on the right of (2) has discriminant \(2^{60}3^4\cdot5\neq0\), so its smooth projective double cover has genus two. This is an exact reduction of the quadratic-times-quadratic question, not a solution of its rational points. It also leaves the linear-times-cubic pattern and every higher degree untreated.

For positive shapes, positivity supplies a useful but incomplete extra constraint. If \(0<u<1\), expansion of the generating function gives
\[
H_n(x\mid u)=(1-u)\sum_{m\geq0}u^m(x-m-1)^n.
\]
Every even-degree member is strictly positive on the real line; hence it has no odd-degree real factor. The identity
\(H_n(1-x\mid u^{-1})=(-1)^nH_n(x\mid u)\)
extends this conclusion to \(u>1\). It does not exclude quadratic factors in degree four or other even-degree factors. Thus it does not close the original scope.

The similarly named Sharma–Straus paper, *On the irreducibility of a class of Euler–Frobenius polynomials* (1974), studies the determinant polynomials \(\Pi_{n,r}\), not the rational-shape Appell polynomials above. Its prime-index theorems cannot be transferred merely by identifying the family names.

Primary sources checked:

- A. Sharma and E. G. Straus, Canadian Mathematical Bulletin 17 (1974), 265–273, [publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C8F1019355B9DAEDF0FC0F60677DEAC7/S0008439500070818a.pdf/on_the_irreducibility_of_a_class_of_euler_frobenius_polynomials.pdf), especially the definition on p. 265 and Theorems 6–8.
- D. S. Kim and T. Kim, *Some new identities of Frobenius–Euler numbers and polynomials* (2012), [publisher article](https://link.springer.com/article/10.1186/1029-242X-2012-307), equations (1)–(5), for the exact Appell convention and difference identity.

## 3. Lanneau–Thiffeault: two tempting uniform proofs do not close

### 3.1 Nonreciprocal is different from noncyclotomic

Filaseta–Murphy–Vincent classify the small-norm polynomials whose **nonreciprocal part** is reducible. Their definition removes every irreducible reciprocal factor, including reciprocal factors that are not cyclotomic. It follows directly that a theorem controlling that remaining part cannot exclude two distinct noncyclotomic reciprocal factors in the discarded part.

This distinction is essential for \(L_{a,b}\), which is reciprocal. A reciprocal polynomial may also have paired nonreciprocal irreducible factors, so reciprocity of the whole polynomial alone does not say that its nonreciprocal part is one. Even where a sparse-polynomial theorem rules out such a pair, it still does not count the noncyclotomic reciprocal factors.

Filaseta–Solan's earlier positive pentanomial theorem likewise concerns the nonreciprocal part. The remark following their Theorem 1 explicitly distinguishes the noncyclotomic question. A positive-coefficient twist is available when \(b\) is odd and \(a\) is even, but the other parity patterns in the original coprime scope are not covered by that twist. Moreover, the special exponent-sum remark in that paper is not a separately proved uniform theorem for the present signed reciprocal family.

Their signed theorem does give a useful exact uniform reduction:

**Auxiliary theorem.** Every irreducible rational factor of \(L_{a,b}\) is reciprocal and has even degree. This does not assert that the noncyclotomic residual is irreducible.

**Proof.** Except when \(b=2a\) or \(b=3a\), the square \(L_{a,b}^2\) has no cancellation between contributions of opposite signs. Indeed, its negative contributions have exponents
\[
b-a,\ b,\ b+a,\ 3b-a,\ 3b,\ 3b+a,
\]
whereas the positive contributions have exponents
\[
0,\ 2b-2a,\ 2b-a,\ 2b,\ 2b+a,\ 2b+2a,\ 4b.
\]
By reflection about \(2b\), an equality between these two lists reduces to comparing \(b-a,b,b+a\) with \(2b-2a,2b-a\). Under \(0<a<b\), the only possibilities are \(b=2a\) and \(b=3a\). Thus the sum of the absolute coefficients of \(L_{a,b}^2\) is \(25\) outside these two cases.

Because \(L_{a,b}\) is its own reciprocal, Filaseta–Solan Theorem 2 applies: in every factorization \(L_{a,b}=gh\) with integer coefficients, at least one of \(g,h\) is reciprocal. If an irreducible factor \(g\) were nonreciprocal, its cofactor would be reciprocal; reciprocity of both the whole polynomial and the cofactor would then force \(g\) to be reciprocal, a contradiction. Gauss's lemma supplies integral monic factors.

Coprimality reduces the excluded ratios to \((a,b)=(1,2),(1,3)\). Their trace polynomials are respectively
\(Y^2-Y-3\) and \(Y^3-4Y-1\). Both are irreducible over \(\mathbb Q\), both are totally real, and each has a root in \((-2,2)\). For such a trace root \(y\), the corresponding root \(x\) of \(X^2-yX+1\) is nonreal, hence does not belong to the totally real field \(\mathbb Q(y)\). Its degree is therefore twice the trace degree, proving irreducibility of the corresponding degree-four or degree-six polynomial. For the quadratic trace, use its nonsquare discriminant \(13\). For the cubic trace, use the rational-root test and the three sign-change intervals \((-2,-1),(-1,0),(2,3)\).

Finally \(L_{a,b}(1)=-1\), and \(L_{a,b}(-1)\) is respectively \(1,3,5\) in the three possible coprime parity patterns. Hence it has no linear factor \(X\pm1\). An irreducible anti-reciprocal polynomial has root \(1\), and a reciprocal polynomial of odd degree has root \(-1\). Therefore every irreducible factor here is reciprocal of even degree. \(\square\)

This explains precisely what the sparse-polynomial theorem achieves: it removes the possibility of paired nonreciprocal factors, but still permits several noncyclotomic reciprocal factors. It does not finish the original row.

Primary sources checked:

- M. Filaseta and I. Solan, *An extension of a theorem of Ljunggren*, Math. Scand. 84 (1999), 5–10, [publisher PDF](https://journals.msp.org/mscand/article/download/968/967/999), Theorem 1 and the following remark on p. 6. The signed extension, Theorem 2, still yields a reciprocal factor conclusion, rather than irreducibility after removing only cyclotomic factors.
- M. Filaseta, R. Murphy and A. Vincent, *Computationally classifying polynomials with small Euclidean norm having reducible non-reciprocal parts*, Banach Center Publications 118 (2019), 245–259, [publisher PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/113109), definitions on p. 246 and Theorems 1.1 and 3.6.
- L. Christie, K. Dykema and I. Klep, *Classifying minimal vanishing sums of roots of unity*, [arXiv:2008.11268v2](https://arxiv.org/abs/2008.11268v2). These results classify roots-of-unity relations and so help identify cyclotomic divisors; they do not classify the remaining irreducible factors.

### 3.2 The single off-circle pair argument already fails at \((a,b)=(1,7)\)

Let \(T_0(Y)=2\), \(T_1(Y)=Y\), and \(T_{j+1}=YT_j-T_{j-1}\). Then
\[
L_{a,b}(X)=X^b\bigl(T_b(X+X^{-1})-T_a(X+X^{-1})-1\bigr).
\]
For \((a,b)=(1,7)\), the trace polynomial is
\[
Q(Y)=Y^7-7Y^5+14Y^3-8Y-1.
\]
A Sturm sequence, with each element independently scaled by a positive rational number, is
\[
\begin{aligned}
&Y^7-7Y^5+14Y^3-8Y-1,\\
&7Y^6-35Y^4+42Y^2-8,\\
&14Y^5-56Y^3+48Y+7,\\
&14Y^4-36Y^2+7Y+16,\\
&20Y^3+7Y^2-32Y-7,\\
&2377Y^2-812Y-2857,\\
&91423Y-271922,\\
&-1.
\end{aligned}
\]
Its sign-variation counts at \(-\infty,-2,2,+\infty\) are respectively \(6,6,2,1\). Therefore \(Q\) has four roots in \((-2,2)\), one root in \((2,\infty)\), no root below \(-2\), and two nonreal roots. The nonzero final Sturm remainder also proves squarefreeness.

Each of the four interior real trace roots gives two unit-circle roots of \(L_{1,7}\). The real trace root above two gives a positive real reciprocal pair. The two nonreal trace roots give four further roots off the unit circle, since \(X+X^{-1}\) is real whenever \(|X|=1\). Thus \(L_{1,7}\) has **six**, not two, roots off the unit circle. A proof asserting that every non-Perron factor has all roots on the unit circle, and then invoking Kronecker's theorem, has a false premise already in this small example.

## 4. Research outcome

No complete deterministic factorization theorem for either original whole-family scope was established in this focused search. The existing Partial labels should remain. The exact reductions above identify why the most promising short arguments fail and prevent a nonreciprocal-factor theorem, a positivity observation, or a finite calculation from being promoted to an all-parameter proof.
