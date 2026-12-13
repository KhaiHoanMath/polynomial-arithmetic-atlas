# Logarithmic Taylor sections in every degree \(3p^e\) with \(p\ne3\)

## Complete theorem

Let
\[
 F_n(X)=1+\sum_{j=1}^{n}\frac{X^j}{j}.
\]
For every prime \(p\ne3\) and every integer \(e\ge1\),
\[
 \boxed{\operatorname{Gal}_{\mathbb Q}(F_{3p^e})=S_{3p^e}.}
\]
There is no residual discriminant test in this theorem. The restriction \(p\ne3\) is material: the proof does not settle all degrees \(3^{2h}\), or Yamamura's all-degree conjecture.

The established input is that every \(F_n\) is irreducible with group containing \(A_n\), and that its group is \(S_n\) when \(n\not\equiv1\pmod4\). These results and their attribution to Shokri–Shaffaf–Taleb are recorded in Cullinan–Gajek-Leonard, *On the Discriminants of Truncated Logarithmic Polynomials*, **Integers 25 (2025), A39**, [published article](https://math.colgate.edu/~integers/z39/z39.pdf). That article's Proposition 2 proves the case \(n=3p\). The argument here treats every exponent.

## 1. A prime-power valuation principle

Write \(D_n=\operatorname{disc}F_n\). Since
\[
 F_n'(X)=\frac{X^n-1}{X-1},
\]
the resultant formula is
\[
 D_n=(-1)^{n(n-1)/2}n
       \prod_{\substack{\zeta^n=1\\\zeta\ne1}}F_n(\zeta). \tag{1}
\]

The following observation extends the usual single-prime-cofactor reduction. Let \(m<p\), \(a\ge1\), and \(n=mp^a\). Put
\[
 A(X)=p^aF_n(X),\qquad
 R_m(X)=\sum_{j=1}^{m}\frac{X^j}{j}.
\]
The polynomial \(A\) has \(p\)-integral coefficients. Exactly the terms whose indices have \(p\)-adic valuation \(a\) survive modulo \(p\), giving
\[
 A(X)\equiv R_m(X^{p^a})\pmod p. \tag{2}
\]
Suppose \(R_m\) has no common zero with \(X^m-1\) over \(\overline{\mathbb F}_p\). For any \(n\)-th root of unity \(\zeta\), its reduction is an \(m\)-th root of unity. Equation (2) then shows that \(A(\zeta)\) is a \(p\)-adic unit. Formula (1) yields the exact equality
\[
 v_p(D_n)=a-a(n-1)=a(2-n). \tag{3}
\]
When \(n\) and \(a\) are odd, this valuation is odd, so the group is \(S_n\).

Reduction in this argument takes place in the ring of integers of a finite extension of \(\mathbb Q_p\) containing all the relevant roots of unity. Its valuation is normalized by \(v_p(p)=1\); no unramifiedness assumption is made.

## 2. Cofactor three: only two residue primes need attention

Take \(m=3\). Then
\[
 R_3(X)=X\left(1+\frac X2+\frac{X^2}{3}\right).
\]
For a primitive cube root \(\omega\),
\[
 R_3(1)=\frac{11}{6},\qquad
 R_3(\omega)R_3(\omega^2)=\frac{13}{36}.
\]
Consequently
\[
 \operatorname{Res}\left(X^3-1,1+\frac X2+\frac{X^2}{3}\right)
 =\frac{143}{216}. \tag{4}
\]
For every prime \(p>3\) other than 11 and 13, the hypothesis of Section 1 holds.

Consider now \(n=3p^e\). If \(p=2\), if \(p\equiv1\pmod4\), or if \(e\) is even, then \(n\not\equiv1\pmod4\), so the published theorem already gives \(S_n\). The only case still requiring proof has
\[
 p>3,\qquad p\equiv3\pmod4,\qquad e\text{ odd}.
\]
Here \(p=13\) cannot occur. Equation (3) proves the assertion for every remaining prime except \(p=11\).

## 3. The prime 11, uniformly in the exponent

Let \(p=11\), \(a=e\ge1\), \(n=3p^a\), and \(A=p^aF_n\). Partition the nontrivial \(n\)-th roots of unity into those of \(p\)-power order and the other roots. The latter reduce to primitive cube roots, so (4) shows that \(A(\zeta)\) is a unit for all of them.

It remains to consider \(\zeta^{p^a}=1\). Decomposing indices according to their \(p\)-adic valuations gives the exact expression
\[
 A(\zeta)=p^a+
 \sum_{k=0}^{a}p^k
 \sum_{\substack{1\le j\le3p^k\\p\nmid j}}
 \frac{\zeta^{j p^{a-k}}}{j}. \tag{5}
\]
The \(k=0\) term is
\[
 1+\frac12+\frac13=\frac{11}{6}=\frac p6. \tag{6}
\]
For every \(k\ge1\), the inner sum in (5) has strictly positive valuation. Indeed, a \(p\)-power root of unity reduces to 1, and reducing that inner sum modulo the maximal ideal gives
\[
 3p^{k-1}\sum_{r=1}^{p-1}\frac1r=0
 \quad\text{in }\mathbb F_p. \tag{7}
\]
The last sum vanishes because inversion permutes the nonzero elements of \(\mathbb F_p\), whose sum is zero. Therefore each term with \(k\ge1\) has valuation strictly greater than \(k\), in particular strictly greater than one.

If \(a\ge2\), equations (5)–(7) show that the unique contribution of valuation one is \(p/6\); hence \(v_p(A(\zeta))=1\). If \(a=1\), the constant \(p^a\) combines with it to give \(7p/6\), still of valuation one. Thus, for every \(a\ge1\),
\[
 v_{11}(A(\zeta))=1
 \quad\text{for every }\zeta^{11^a}=1. \tag{8}
\]
Exactly \(11^a-1\) nontrivial roots in (1) belong to this set. All other terms have valuation zero. Consequently
\[
 v_{11}(D_{3\cdot11^a})
 =a\bigl(2-3\cdot11^a\bigr)+(11^a-1). \tag{9}
\]
For odd \(a\), the first summand is odd and the second is even. The discriminant is therefore nonsquare, proving \(S_n\). Even \(a\) were already covered by the congruence \(n\equiv3\pmod4\). This proves the complete theorem.

## What this adds and what remains

Every prime-power cofactor of three relatively prime to three is now covered, with arbitrary exponent. The proof resolves the only exceptional residue prime, 11, by an exact valuation formula valid in every exponent. It does not infer an infinite statement from finite computations, and it does not settle the unrestricted logarithmic-Taylor family.
