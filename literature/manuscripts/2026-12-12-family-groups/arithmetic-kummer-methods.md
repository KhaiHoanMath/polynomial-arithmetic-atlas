# Arithmetic Kummer methods for prime-norm and unit-norm polynomials

These two criteria determine the complete arithmetic group of a power composition, together with any prescribed cyclotomic companion. Every root action, constant-field intersection and norm constraint is part of the statement. The prime-norm criterion applies to [necklace level three](necklace-level-three-groups.html); the unit-norm criterion applies to [Dilcher–Stolarsky Stern polynomials with at most five terms](stern-at-most-five-terms-groups.html).

For the affine groups below, write \((\sigma e)_j=e_{\sigma^{-1}(j)}\). The multiplication law is
\[
(e,\sigma,h)(e',\tau,k)=(e+h\sigma(e'),\sigma\tau,hk).
\]
This is the law corresponding to the root action \((i,j)\mapsto(\sigma(i),hj+e_{\sigma(i)})\). A subgroup described by character constraints need not itself split as an abstract semidirect product.

<span id="prime-norm-theorem"></span>

<span id="arithmetic-kummer-methods-theorem"></span>

## I. Prime norm

### Theorem and exact group

Let \(f\in\mathbb Z[X]\) be monic of degree \(r\ge3\), with
\[
\operatorname{Gal}(f/\mathbb Q)=S_r,
\qquad\prod_{i=1}^r\alpha_i=(-1)^r f(0)=\lambda=\varepsilon p,
\]
where \(p\) is a prime and \(\varepsilon\in\{1,-1\}\). Assume:

1. \(p\nmid\operatorname{disc}(f)\);
2. the discriminant field \(F=\mathbb Q(\sqrt{\operatorname{disc}(f)})\) is imaginary;
3. \(F\ne\mathbb Q(\sqrt{-3})\).

Let \(d,M\ge1\), with \(d\mid M\), and suppose \(\mathbb Q(\sqrt\lambda)\subset\mathbb Q(\zeta_M)\). Equivalently, the conductor of the rational quadratic field \(\mathbb Q(\sqrt\lambda)\) divides \(M\). The prime \(p=2\) is allowed.

Write \(C=\mathbb Q(\zeta_M)\), let \(L\) be the splitting field of \(f\), and put \(E=LC\). Let
\[
c=[F\cap C:\mathbb Q]\in\{1,2\},\qquad
V_d=(\mathbb Z/d\mathbb Z)^r,\quad U_M=(\mathbb Z/M\mathbb Z)^\times.
\]
For \(h\in U_M\), define the quadratic character \(\chi_\lambda(h)\) by its action on \(\sqrt\lambda\). If \(F\subset C\), let \(\chi_F\) be the quadratic character describing the action on \(F\).

Then the splitting field of
\[
f(X^d)(X^M-1)
\]
has the exact Galois group
\[
\mathcal G_{d,M}=\left\{(e,\sigma,h)\in
V_d\rtimes(S_r\times U_M):
\begin{array}{ll}
\operatorname{sgn}(\sigma)=\chi_F(h),&\text{if }F\subset C,\\
(-1)^{\sum_i e_i}=\chi_\lambda(h),&\text{if }d\text{ is even}
\end{array}\right\}.
\]
The action on \(V_d\) is coordinate permutation by \(\sigma\), followed by scalar multiplication by \(h\bmod d\). Conditions whose hypotheses fail are omitted. Its order is
\[
|\mathcal G_{d,M}|=\frac{r!\,\varphi(M)\,d^r}{c\,\gcd(d,2)}.
\]

More precisely, if \(\beta_i^d=\alpha_i\), the splitting field is
\[
E(\beta_1,\ldots,\beta_r).
\]
Its Kummer kernel over \(E\) is all of \(V_d\) for odd \(d\), and
\[
\{e\in V_d:\textstyle\sum_i e_i\equiv0\pmod2\}
\]
for even \(d\). Also \(f(X^d)\) is irreducible for every \(d\ge1\), independently of the cyclotomic auxiliary polynomial.

### 1. Irreducibility under every power and prime valuations

If \(\beta^d=\alpha_i\), put \(t=[\mathbb Q(\beta):\mathbb Q(\alpha_i)]\le d\). Since both numbers are integral,
\[
\operatorname N_{\mathbb Q(\beta)/\mathbb Q}(\beta)^d
=\lambda^t.
\]
Taking the \(p\)-adic valuation gives \(d\mid t\), so \(t=d\). Thus \(\deg\beta=rd\) and \(f(X^d)\) is irreducible.

The discriminant hypothesis makes \(L/\mathbb Q\) unramified at \(p\). Modulo \(p\), zero is a simple root of \(f\), because \(f(0)\) has valuation one and \(f\) has separable reduction. At every prime of \(L\) over \(p\), precisely one root reduces to zero. Its valuation is one, while all other root valuations are zero. Transitivity gives, for each \(i\), a valuation \(v_i\) satisfying
\[
v_i(\alpha_i)=1,\qquad v_i(\alpha_j)=0\ (j\ne i),\qquad v_i(p)=1.
\]
Thus the root classes are independent in \(L^\times/L^{\times\ell}\) for every prime \(\ell\).

### 2. Abelian extensions cannot introduce odd-prime radicals here

The maximal abelian subfield of an \(S_r\)-extension is its discriminant field \(F\). Hence \(L\) contains no primitive odd-prime root of unity: for \(\ell\ge5\), the cyclotomic degree is at least four, and for \(\ell=3\) the explicit hypothesis excludes \(\mathbb Q(\sqrt{-3})\).

If \(A/K\) is an abelian Galois extension, \(\zeta_\ell\notin K\), and \(b\in K\) is not an \(\ell\)-th power, then \(b\) cannot become an \(\ell\)-th power in \(A\). Indeed, \(X^\ell-b\) is irreducible by the following direct prime-exponent argument. If a monic proper factor has degree \(1\le m<\ell\) and constant term \(c\in K\), its root product \(v=(-1)^m c\) satisfies \(v^\ell=b^m\). Choose integers \(u,t\) with \(um+t\ell=1\); then \(b=(v^u b^t)^\ell\), contrary to the hypothesis. An \(\ell\)-th root in \(A\) would generate a Galois subextension of degree \(\ell\), which must contain \(\zeta_\ell\); but \([K(\zeta_\ell):K]\) divides both \(\ell\) and \(\ell-1\), a contradiction.

Apply this with \(K=L\), \(A=E\). The valuation witnesses show that every nontrivial product \(\prod_i\alpha_i^{a_i}\), with exponents modulo \(\ell\), is not an \(\ell\)-th power in \(L\). Thus the classes remain independent modulo every odd \(\ell\) in \(E\), and consequently modulo every odd prime power dividing \(d\). The last assertion follows by dividing any proposed prime-power relation by the smallest common exponent power and absorbing the resulting root of unity using \(\mu_d\subset E\).

### 3. The entire quadratic relation space

Since \(L\cap C\) is either \(\mathbb Q\) or \(F\), every quadratic extension of \(L\) inside \(E\) is induced by a rational quadratic field. When the intersection is trivial, this follows directly from the cyclotomic Galois group. When the intersection is \(F\), let
\[
H=\operatorname{Gal}(C/F).
\]
Because \(F\) is imaginary, complex conjugation is an order-two element outside \(H\). The abelian group \(\operatorname{Gal}(C/\mathbb Q)\) is therefore the direct product of \(H\) with the group generated by complex conjugation. Every quadratic character of \(H\) extends to the full cyclotomic group, proving the assertion.

Suppose \(\prod_i\alpha_i^{a_i}\) is a square in \(E\), where \(a_i\in\{0,1\}\). Then
\[
\prod_i\alpha_i^{a_i}=q\gamma^2
\]
for some \(q\in\mathbb Q^\times\) and \(\gamma\in L\). The prime valuations give
\[
a_i\equiv v_p(q)\pmod2\quad\text{for every }i.
\]
All exponents therefore agree. The all-ones vector is a genuine relation because the root product \(\lambda\) is a square in \(C\) by hypothesis. Thus the quadratic relation space is precisely
\[
\{0,(1,1,\ldots,1)\}.
\]
In particular, since \(r\ge3\), every quotient \(\alpha_i/\alpha_j\), \(i\ne j\), is nonsquare in \(E\).

### 4. Transpositions reduce every higher 2-power relation to the rational norm

We first record a power-saturation fact. If \(u\) is nonsquare in a field containing \(\mu_{2^k}\), then
\[
u^a\in E^{\times2^k}\quad\Longrightarrow\quad2^k\mid a.
\]
Otherwise write \(a=2^t b\), with \(b\) odd and \(t<k\). Dividing the powers gives \(u^b=\xi\gamma^{2^{k-t}}\), with \(\xi\in\mu_{2^t}\). The available \(2^{t+1}\)-st roots of unity make \(\xi\) a square, forcing \(u\) to be a square, a contradiction.

Now suppose
\[
\prod_i\alpha_i^{a_i}\in E^{\times2^k},\qquad2^k\mid d.
\]
Every transposition \((i\ j)\in S_r\) lifts to an automorphism of \(E/\mathbb Q\), because the projection of \(\operatorname{Gal}(E/\mathbb Q)\) onto \(S_r\) is surjective. Compare the relation with its image under this automorphism. Their quotient is
\[
(\alpha_i/\alpha_j)^{a_i-a_j}\in E^{\times2^k}.
\]
Since the quotient is nonsquare, power saturation gives \(a_i\equiv a_j\pmod{2^k}\). Hence every relation vector is constant modulo \(2^k\), and it reduces to a relation
\[
\lambda^a\in E^{\times2^k}.
\]

We claim that \(\lambda\) is not a fourth power in \(E\). The splitting field of \(X^4-\lambda\) over \(\mathbb Q\) has group \(D_4\) of order eight. Indeed, the polynomial is Eisenstein at \(p\), it is biquadratic, its discriminant has nonsquare squareclass \(-\lambda\), and its splitting field contains the two distinct quadratic fields \(\mathbb Q(\sqrt\lambda)\) and \(\mathbb Q(\sqrt{-\lambda})\). These facts exclude \(V_4\) and \(C_4\), leaving \(D_4\).

On the other hand, \(\operatorname{Gal}(E/\mathbb Q)\) is either \(S_r\times\operatorname{Gal}(C/\mathbb Q)\) or their fiber product over the sign character. In either case its commutator subgroup is exactly \(A_r\times\{1\}\): commutators project to those of \(S_r\), and the cyclotomic factor is abelian. The group \(A_r\) has no quotient of order two: \(A_3\cong C_3\), \(A_4^{\mathrm{ab}}\cong C_3\), and \(A_r\) is perfect for \(r\ge5\). A quotient onto \(D_4\) would send this commutator subgroup onto \(D_4'\cong C_2\), impossible.

If a fourth root of \(\lambda\) lay in the normal extension \(E/\mathbb Q\), the entire splitting field of \(X^4-\lambda\) would lie there, giving precisely such a quotient. Therefore \(\lambda\) is not a fourth power.

Since \(\lambda\) is a square but not a fourth power in \(E\), and \(\mu_{2^k}\subset E\), one has
\[
\lambda^a\in E^{\times2^k}\quad\Longleftrightarrow\quad2^{k-1}\mid a.
\]
For the reverse implication use a chosen square root of \(\lambda\). For necessity, if \(a=2^t b\) with \(t<k-1\) and \(b\) odd, divide the powers. The residual root of unity is a fourth power because \(t+2\le k\), so \(\lambda^b\), and hence \(\lambda\), would be a fourth power.

Thus the higher 2-primary relation module contains only zero and the half-diagonal vector. Combining with §2 by the Chinese remainder theorem gives exactly the relation module stated in the theorem. Kummer duality gives the asserted kernel and its order.

### 5. Arithmetic extension structure and root action

The base group is
\[
B=\operatorname{Gal}(E/\mathbb Q)=
\{(\sigma,h):\operatorname{sgn}(\sigma)=\chi_F(h)\text{ if }F\subset C\},
\]
with order \(r!\varphi(M)/c\). For even \(d\), choose \(\beta_i^d=\alpha_i\) so that
\[
\left(\prod_i\beta_i\right)^{d/2}=\sqrt\lambda.
\]
Multiplying one root by \(\zeta_d\) adjusts the sign if necessary.

Every automorphism has the form
\[
\beta_i\longmapsto\zeta_d^{e_{\sigma(i)}}\beta_{\sigma(i)},\qquad
\zeta_M\longmapsto\zeta_M^h.
\]
For even \(d\), the product identity forces
\[
(-1)^{\sum_i e_i}=\chi_\lambda(h).
\]
The resulting explicit subgroup \(\mathcal G_{d,M}\) has order \(|B|d^r/\gcd(d,2)\), exactly the splitting-field degree already proved. The faithful Galois embedding is therefore onto it.

On the roots of \(f(X^d)\), indexed as \((i,j)\leftrightarrow\beta_i\zeta_d^j\), the action is
\[
(i,j)\longmapsto(\sigma(i),hj+e_{\sigma(i)}).
\]
On the roots of \(X^M-1\), it is the usual multiplication by \(h\) on exponents. This completes the proof.


<span id="unit-norm-theorem"></span>

## II. Unit norm

### Theorem

Let \(f\in\mathbb Z[X]\) be monic of degree \(r\ge3\), with constant coefficient \(\pm1\). Let \(\alpha_1,\ldots,\alpha_r\) be its roots, let \(L\) be its splitting field, and put

\[
\nu=\prod_i\alpha_i\in\{1,-1\}.
\]

Assume:

1. \(\operatorname{Gal}(L/\mathbb Q)=S_r\).
2. The unique quadratic subfield \(F\subset L\) is neither \(\mathbb Q(i)\) nor \(\mathbb Q(\sqrt{-3})\).
3. \(f(X^p)\) is irreducible over \(\mathbb Q\) for every odd prime \(p\nmid r\).
4. The Kummer kernel \(\operatorname{Gal}(\operatorname{Spl}(f(X^2))/L)\subseteq\mathbb F_2^r\) contains a nonconstant vector.
5. For every odd prime \(p\mid r\), the kernel
   \[
   \operatorname{Gal}(\operatorname{Spl}(f(X^p))/L(\zeta_p))
   \subseteq\mathbb F_p^r
   \]
   contains a nonconstant vector.

Conditions 4–5 have finite Frobenius certificates: a factorization at one suitable good prime \(q\equiv1\pmod p\), together with the residue norms of the factors, can produce such a vector. Only the finitely many primes dividing \(2r\) occur in these conditions. Condition 3 can be supplied by any strong irreducibility theorem; it does not require separate computation at infinitely many exponents.

Let \(d\ge1\). Choose an integer \(M\) with \(d\mid M\), requiring additionally \(\mu_{2d}\subseteq\mathbb Q(\zeta_M)\) if \(\nu=-1\). The natural choices are \(M=d\) when \(\nu=1\) and \(M=2d\) when \(\nu=-1\); adjoining a cyclotomic companion is allowed. The field condition, rather than \(2d\mid M\), also covers the redundant-conductor case \(\mathbb Q(\zeta_{2d})=\mathbb Q(\zeta_d)\) for odd \(d\). Put

\[
C=\mathbb Q(\zeta_M),\qquad E=LC.
\]

Then the complete relation module is

\[
\boxed{\quad
\{(a_i)\in(\mathbb Z/d\mathbb Z)^r:
\prod_i\alpha_i^{a_i}\in E^{\times d}\}
=\{(a,\ldots,a):a\in\mathbb Z/d\mathbb Z\}.
\quad}
\tag{1}
\]

In particular \(f(X^d)\) is irreducible for every positive integer \(d\), including even powers not assumed in condition 3.

Let \(D\) be the fundamental discriminant of \(F\), and write \(c=2\) if \(|D|\mid M\), \(c=1\) otherwise. The splitting field of \(f(X^d)(X^M-1)\) has degree

\[
\frac{r!\varphi(M)d^{r-1}}{c}.
\tag{2}
\]

Its exact Galois group is the subgroup of

\[
(\mathbb Z/d\mathbb Z)^r\rtimes
\left(S_r\times(\mathbb Z/M\mathbb Z)^\times\right)
\]

consisting of \((e,\sigma,h)\) satisfying

\[
\operatorname{sgn}\sigma=(D/h)\quad\text{if }|D|\mid M,
\]

and

\[
\sum_i e_i\equiv
\begin{cases}
0\pmod d,&\nu=1,\\
(h_2-1)/2\pmod d,&\nu=-1.
\end{cases}
\tag{3}
\]

Here \(h_2\in(\mathbb Z/2d\mathbb Z)^\times\) is the restriction of the cyclotomic automorphism \(h\) to \(\zeta_{2d}\); if \(2d\mid M\), it is simply \(h\bmod2d\). This restriction is defined by the field-containment hypothesis. The group acts by \((i,j)\mapsto(\sigma(i),h j+e_{\sigma(i)})\) on the roots of \(f(X^d)\), and by multiplication by \(h\) on the exponents of \(M\)-th roots of unity.

### Proof

#### 1. Quadratic relations survive every cyclotomic enlargement

Put \(T=\operatorname{Spl}(f(X^2))\) and \(N=\operatorname{Gal}(T/L)\). The conjugation action on \(N\subseteq\mathbb F_2^r\) is the coordinate permutation action of \(S_r\). Any nonconstant vector and its transposition conjugates generate the augmentation subspace \(A_2=\{e:\sum e_i=0\}\). Thus assumption 4 gives \(N\supseteq A_2\).

If \(\nu=1\), choose the square roots of the \(\alpha_i\) with product 1; then \(N=A_2\). If \(\nu=-1\), their product is \(\pm i\). Assumption 2 gives \(i\notin L\), so the sum character of \(N\) is nontrivial, and \(N=\mathbb F_2^r\).

In \(\operatorname{Gal}(LC/\mathbb Q)\subseteq S_r\times\operatorname{Gal}(C/\mathbb Q)\), the subgroup fixing \(L\) is central. Hence \(\operatorname{Gal}((T\cap LC)/L)\), a quotient of \(N\), has trivial \(S_r\)-action. For \(r\ge3\), the coinvariants of \(A_2\) are zero and those of \(\mathbb F_2^r\) form its sum quotient. The first assertion follows from

\[
(e_i+e_j)+(j\ k)(e_i+e_j)=e_j+e_k;
\]

the second follows by identifying all coordinate generators. Therefore

\[
T\cap E=L\quad(\nu=1),\qquad
T\cap E\subseteq L(i)\quad(\nu=-1).
\]

If \(2\mid d\), our choice of \(C\) contains \(i\) when \(\nu=-1\), so the second inclusion is equality. Under this even-\(d\) assumption, Kummer duality now says that the square-relation space over \(E\) is exactly the diagonal in either case. For odd \(d\), no square-relation assertion is needed.

#### 2. Odd-prime relations

No odd-prime root of unity lies in \(L\): its maximal abelian subfield is \(F\), and assumption 2 excludes the only possible odd-prime exception \(\zeta_3\). The elementary abelian-radical lemma says that an element of \(L\) which is not a \(p\)-th power there cannot become one in the abelian extension \(E/L\). Indeed \(X^p-v\) is irreducible if \(v\) is not a \(p\)-th power; a root in an abelian extension would generate a normal degree-\(p\) extension containing \(\zeta_p\), a contradiction. For completeness, irreducibility follows from a proper factor of degree \(m<p\): its constant coefficient gives \(w^p=v^m\), and Bezout for \(m,p\) forces \(v\) to be a \(p\)-th power.

For \(p\nmid r\), assumption 3 shows that no individual \(\alpha_i\) is a \(p\)-th power in \(L\). A root there would, by normality of \(L/\mathbb Q(\alpha_i)\), force all roots of the irreducible binomial \(X^p-\alpha_i\) and hence \(\zeta_p\) into \(L\). It remains nonpower in \(E\) by the abelian-radical lemma. The relation space over \(E\) contains the diagonal, since \(\nu=\pm1\) is a \(p\)-th power. Any nonconstant relation would generate augmentation. Because \(p\nmid r\), the diagonal together with augmentation is the full permutation module, contradicting the individual nonpower conclusion. Thus only diagonal relations occur.

For \(p\mid r\), choose \(p\)-th roots with product \(\nu\), so the kernel in assumption 5 is contained in augmentation. Its nonconstant vector forces the reverse containment. Conjugation may include a cyclotomic scalar, but a vector space is invariant under each nonzero scalar, so the underlying permutation invariance suffices. Kummer duality therefore gives precisely diagonal relations over \(L(\zeta_p)\). Every nondiagonal root product is consequently nonpower in \(L\); the same abelian-radical lemma preserves this in \(E\). Again only diagonal relations occur.

#### 3. Higher powers

If \(\mu_{p^k}\subset E\), \(v\notin E^{\times p}\), and \(v^a\in E^{\times p^k}\), then \(p^k\mid a\). Otherwise divide out the largest \(p\)-power in \(a\); the residual root of unity can be absorbed using \(\mu_{p^k}\), forcing \(v\in E^{\times p}\).

Each ratio \(\alpha_i/\alpha_j\) is nonpower modulo \(p\), since its exponent vector is nondiagonal for \(r\ge3\). Compare a proposed \(p^k\)-power relation with its transposition conjugate. The quotient is \((\alpha_i/\alpha_j)^{a_i-a_j}\), so the preceding paragraph forces \(a_i\equiv a_j\pmod{p^k}\). Do this for every prime power dividing \(d\): every relation modulo \(d\) is diagonal. Conversely diagonal vectors are relations, because \(\nu\) has a \(d\)-th root in \(C\). This proves (1), and Kummer theory gives kernel \(A_d=\{e:\sum e_i=0\}\).

The kernel \(A_d\) can translate any one root fiber by an arbitrary exponent while compensating in another fiber. Together with the transitive \(S_r\)-action on root fibers, this is transitive on all roots of \(f(X^d)\), proving its irreducibility over \(\mathbb Q\).

#### 4. Arithmetic group

The intersection \(L\cap C\) is \(\mathbb Q\) or \(F\), with the latter exactly when \(|D|\mid M\). Thus the pairs acting on \(E\) are exactly the discriminant-compatible pairs in the statement and have order \(r!\varphi(M)/c\). Adjoin \(d\)-th roots \(\beta_i\) with product 1 if \(\nu=1\), or product \(\zeta_{2d}\) if \(\nu=-1\). Their product identity imposes (3). The allowed translations over each base pair form a coset of \(A_d\), of size \(d^{r-1}\). The resulting explicit upper group has order (2), which Kummer theory has already proved is the exact field degree; hence equality holds.


## Applications and sources

For \(f=X^4+X^3-2X-3\), the prime-norm theorem has \(r=4\), \(\lambda=-3\), discriminant \(-4027\), and \(M=6d\). The necklace cyclotomic factor and \(X^{6d}-1\) have the same splitting field, so the resulting group is exactly the group of the necklace polynomial.

For the seven noncyclotomic Stern seeds, the positive few-term theorem and reciprocal gcds supply the strong irreducibility input. Exact finite-field cycle certificates give the symmetric seed groups, and thirteen Frobenius witnesses verify all square and degree-dividing odd-prime kernel assumptions. The family theorem states the appropriate \(M=d,2d,5d\) and every discriminant character.

- H. W. Lenstra, [*Galois Groups of Radical Extensions*](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf), Theorem 1.1: Kummer duality.
- Keith Conrad, [*Galois groups of cubics and quartics (not in characteristic 2)*](https://kconrad.math.uconn.edu/blurbs/galoistheory/cubicquartic.pdf), Theorem 3.6 and §4: the quartic group alternatives.
- J. S. Milne, [*Algebraic Number Theory*, version 3.08](https://www.jmilne.org/math/CourseNotes/ANTc.pdf), §§3, 6–7: discriminants, Frobenius factorization, valuations and cyclotomic ramification.

Both criteria are proved under their stated hypotheses. The imaginary-discriminant hypothesis in the prime-norm criterion and the finite kernel witnesses in the unit-norm criterion are part of the proof and must be checked in each application.
