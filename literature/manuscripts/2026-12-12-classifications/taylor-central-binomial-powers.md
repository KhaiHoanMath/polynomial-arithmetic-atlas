# Central-binomial Taylor polynomials under every power

## 1. The group and both standard normalizations {#taylor-central-binomial-powers-theorem}

Write
\[
 C_n(Y)=\sum_{j=0}^n\binom{2j}{j}Y^j=B_{1/2,n}(4Y).
\]
For **every** \(n\ge2\), \(d\ge1\), \(c\in\mathbb Q^\times\),
the polynomial \(C_n(cX^d)\) is irreducible over \(\mathbb Q\).
This includes the original central-binomial sections at \(c=1\) and
\(B_{1/2,n}(X^d)\) at \(c=1/4\). The exact group is the image on
\((i,j)\mapsto(\sigma(i),zj+b_i)\) in the
[signed-norm formula](taylor-signed-norm-groups.html#signed-norm-formula).
Use
\[
\begin{aligned}
 H&=\begin{cases}
 A_n& n=2r(r+1),\quad r\in\mathbb Z_{\ge1},\\
 S_n&\text{otherwise},
 \end{cases}\\
 \lambda&=\frac{(-1)^n}{c^n\binom{2n}{n}},\qquad
 u_n=\frac{\binom{2n}{n}}{4^n},\\
 \Delta&=(-1)^{n(n-1)/2}
       \frac{(1/2)(n+1/2)^{n-1}}{u_n^n}
       \pmod{\mathbb Q^{\times2}} .
\end{aligned}
\tag{1}
\]
Here \(\Delta\) gives the square class, which is unchanged by rational
scaling. There is one extra instruction for the alternating quartic.

**Quartic rule.** When \(n=4\), use no sign condition. Put \(J=1\)
if \(63\nmid d\). If \(63\mid d\), put \(J=3\) and require
\[
 \pi(\sigma)=r_9(z)+r_7(z)\qquad\text{in }\mathbb Z/3\mathbb Z .
 \tag{2}
\]
Here \(z\equiv\pm2^{r_m(z)}\pmod m\) for \(m=9,7\), and
\(\pi:A_4\to\mathbb Z/3\mathbb Z\) is the translation action on
the three pair partitions labeled in Section 4. Use this condition in
the image test for \(\kappa\) as well. With these data the order is
\[
 \frac{|H|\,d^{\,n-1}e\varphi(2d)}{\varepsilon J\kappa}.
\]
For example, at \(n=4\), \(d=63\), \(c=1\), the order is
\(12\cdot63^4\varphi(63)/3\). The factor three records a genuine
cubic intersection.

For \(n=1\) and \(c=1,1/4\), respectively, the monic polynomials are
\(X^d+1/2\) and \(X^d+2\). They are irreducible by the valuation at
two. Both groups act by \(j\mapsto zj+t\), \(z\in U_d\), \(t\in\mathbb Z/d\mathbb Z\),
where \(U_d=(\mathbb Z/d\mathbb Z)^\times\). The sole restriction
is \((-1)^t=\chi_{-2}(z)\) when \(8\mid d\). Indeed, if either
radicand has an \(s\)-th root in \(\mathbb Q(\mu_d)\), \(s\mid d\),
the [abelian radical lemma](cubic-seed-radical-groups.html#abelian-radicals)
forces \(s\mid\gcd(s,2)\) by the valuation at two. Its quadratic field
has discriminant \(-8\). Kummer duality therefore gives exactly the
stated action. At degree zero the section is \(1\).

## 2. Local characters in all degrees {#central-local-characters}

The undilated group \(H\) follows from
[Nguyen-Dang, Theorem D](https://hub.valency.io/works/W_mep2xkcu_v3),
building on Wei's results. See also the
[full seed proof](central-binomial-complete-groups.html#central-binomial-complete-theorem).
The [Taylor discriminant identity](taylor-local-and-radical-tests.html#taylor-translation)
gives (1). First take \(c=1\). For \(n\ge2\), a Bertrand prime
\(n<q<2n\) occurs exactly once in \(\binom{2n}{n}\), so the root
product has valuation \(-1\). At the same prime the coefficient
progression for \(B_{1/2,n}\) has its unique \(q\)-multiple at
\(j=(q-1)/2\). Scaling by the \(q\)-unit \(4\) preserves valuations.
The [two tame factors](taylor-local-and-radical-tests.html#taylor-translation)
give a normalized valuation vector on the roots of \(C_n\) of the form
\[
 \left(0^j,\left(-k_j\right)^{n-j}\right),\qquad
 k_j=\frac j{\gcd(j,n)}.
\]

The gcd of the \(k_j\), for \(q\) as above, equals one except at
\(n=3,5\) where it equals \(2,3\) respectively. For \(n\ge2^{20}\)
apply the [prime-interval lemma](taylor-local-and-radical-tests.html#odd-centre)
with \(P=n+100\), \(A=1\). Its primes are in \((n,2n)\) and the raw
\(j\)'s have gcd one. For \(2\le n<2^{20}\), the exact sieve
`verify_moving_diagonal_all_packets.py` in the
[verification directory](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_classifications)
does the following for each index. It takes the primes in increasing
order from \(n+1\) through \(2n-1\), and updates the gcd of
\(j/\gcd(j,n)\), starting at zero, stopping early only at one.
The full-gcd pass covers \(1\,048\,574\) indices and \(2\,460\,374\)
prime records, with precisely the two exceptions above.

The [Frobenius phase test](taylor-local-and-radical-tests.html#frobenius-phases)
settles both exceptions directly.

* For \(n=3\), modulo \(67\) the monic normalization factors as
  \((Y-7)(Y^2+14Y+11)\). The quadratic discriminant \(152\) is
  nonsquare modulo \(67\). The square phases for Frobenius squared are
  \(7^{66}=1\) and \(11^{33}=-1\) in that field.
* For \(n=5\), modulo \(13\) the five roots are \(1,2,5,8,9\).
  Their fourth powers are \(1,3,1,1,9\), giving unequal cubic phases.

Thus \(N_p\) contains a vector with unequal coordinates for every prime
\(p\). This proves the theorem for \(n\ge5\). Every scale \(c\)
preserves this property by the
[rescaling argument](taylor-signed-norm-groups.html#rational-rescaling).

## 3. Degrees two, three and four

For \(n=2\), the quadratic field has class \(-5\), and the product
of the roots of \(C_2\) is \(1/6\). The three classes \(-5,6,-30\)
are distinct and omit \(-1\), and the roots of unity in
\(\mathbb Q(\sqrt{-5})\) are \(\pm1\). The local vector at \(q=3\)
is \((0,-1)\), hence the ratio of the roots has a valuation of
absolute value one. For \(n=3\), the discriminant class is \(-10\),
and the vector at \(q=5\) is \((0,0,-2)\). Its conjugates generate
the full permutation module modulo three. These checks give the
[quadratic and cubic hypotheses](taylor-signed-norm-groups.html#small-descent),
also after scaling.

For \(n=4\), let \(L\) split the seed and put
\(K=\mathbb Q(\mu_{2d})\operatorname{Spl}_{\mathbb Q}(X^d-\lambda)\).
The group of \(K\) has cyclic commutator, while \(A_4'=V_4\) is
noncyclic. Thus \(V_4\) fixes \(L\cap K\). It lifts fixing \(K\),
so the [descent argument](taylor-signed-norm-groups.html#augmentation-descent)
applies if the commutators of \(V_4\) on each \(N_p\) contain the
augmentation.

For odd \(p\), restriction of the permutation module to the regular
Klein four group splits as the constant line and three nontrivial
character lines. The quotient \(A_4/V_4\) permutes the last three
transitively. A nonconstant vector in \(N_p\) therefore supplies all
three lines, which are commutators with \(V_4\). At \(p=2\), use
\(q=7\), \(j=3\). The valuation vector is \((0,0,0,-3)\), of odd
sum. After scaling it still has odd sum, since the same shift is
subtracted in four coordinates. A binary vector of weight one or three
and its \(V_4\)-translates span the full module. Their differences
generate the augmentation. This proves the required descent in all
characteristics and hence the full relative kernel of order \(d^3\).
Only the intersection in (2) remains to be computed.

## 4. Why the cubic character has conductor sixty-three {#central-cubic-character}

Use the roots \(y_i\) of the monic normalization of \(B_{1/2,4}\),
\[
 Y^4+\frac87Y^3+\frac{48}{35}Y^2+\frac{64}{35}Y+\frac{128}{35}.
\]
The three values \(y_i y_j+y_k y_l\) for partitions into pairs have
resolvent
\[
 T^3-\frac{48}{35}T^2-\frac{21504}{1715}T+\frac{20480}{1715}.
\]
Substitution \(T=16(1+U)/35\) gives \(U^3-63U+63\) up to a constant.
This cubic generates the field of \(A_4/V_4\), since the distinct
resolvent roots are permuted cyclically. Multiplying the four roots
by a common rational scalar preserves the pair labels.

For indices modulo three let
\[
\begin{aligned}
 a_i&=\zeta_9^{\,2^i}+\zeta_9^{-2^i},&
 b_i&=\zeta_7^{\,2^i}+\zeta_7^{-2^i},\\
 u_j&=\sum_{i=0}^2a_i b_{j-i},&
 U_j&=u_{j+1}-u_j .
\end{aligned}
\]
The indices are cyclic since \(2^3\equiv-1\pmod9\) and
\(2^3\equiv1\pmod7\). Direct multiplication gives
\[
 \prod_{j=0}^2(T-u_j)=T^3-21T+35,\qquad
 \prod_{j=0}^2(T-U_j)=T^3-63T+63.
\]
For an exact check, write \(x=a_0,\ y=b_0\). The two triples are
\((x,x^2-2,2-x-x^2)\) and \((y,y^2-2,1-y-y^2)\).
Expanding the products with \(x^3=3x-1,\ y^3=-y^2+2y+1\)
gives the displayed identities. Thus the partition corresponding to
\(16(1+U_j)/35\) has label \(j\). The cyclotomic automorphism with
exponent \(z\) shifts the two triples by \(r_9(z)\), \(r_7(z)\),
respectively, and therefore shifts \(j\) by their sum.

This character does not factor through any proper divisor of \(63\).
The unit congruent to \(4\bmod9\) and \(1\bmod7\) detects reduction
of the \(9\)-part. The unit congruent to \(1\bmod9\) and \(2\bmod7\)
detects deletion of the \(7\)-part. By
\(\mathbb Q(\mu_a)\cap\mathbb Q(\mu_b)=\mathbb Q(\mu_{\gcd(a,b)})\),
the cubic field is contained in \(\mathbb Q(\mu_{2d})\) exactly when
\(63\mid d\). The maximal abelian subfield of \(K\) has degree at
most two over \(\mathbb Q(\mu_{2d})\), so no cubic field first
appears in that enlargement. Since \(V_4\) fixes \(L\cap K\), this
proves the quartic rule. The compatible lifts and their orders now
follow from the [arithmetic action proof](taylor-signed-norm-groups.html#signed-norm-proof),
using the cubic character (2) in place of the sign test.
