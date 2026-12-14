## Excluding noncyclotomic inverse pairs {#necklace-2pq-reciprocal}

Let \(p>q\ge5\) be distinct odd primes, and set

\[
P_{2pq}(X)=X^{2pq}-X^{pq}-X^{2p}-X^{2q}+X^p+X^q+X^2-X,
\qquad F(X)=P_{2pq}(X)/X.
\]

The following analytic arguments show that a pair of roots \(\alpha,\alpha^{-1}\) of \(F\), with \(\alpha\) not a root of unity, can exist only in the finite range

\[
5\le q<67,\qquad q<p<64q.
\tag{R1}
\]

The finite certificates in the accompanying directory exclude that range as well. This proves that every reciprocal irreducible factor of \(F\) is cyclotomic. The same property then holds for every power substitution \(F(X^s)\).

The analytic argument invokes Dimitrov's explicit Schinzel–Zassenhaus theorem. All elimination, degree, and specialization steps are proved below.

### The house lower bound used here

We use the following consequence of Dimitrov's theorem: if a nonzero algebraic integer \(\alpha\) of degree \(d\) is not a root of unity, then some conjugate \(z\) of \(\alpha\) satisfies

\[
|z|\ge2^{1/(4d)}.
\tag{R2}
\]

For the algebraic units in this proof, this follows directly from the formulation for integer polynomials with constant term \(1\): apply it to the reversal of the monic minimal polynomial, normalized to have constant term \(1\), and invert the root obtained. The reversal is an integer polynomial, and it cannot be a product of cyclotomic polynomials when \(\alpha\) is not a root of unity.

Primary source: Vesselin Dimitrov, *The Schinzel–Zassenhaus conjecture*, Annals of Mathematics, article page <https://annals.math.princeton.edu/articles/22975>; preprint <https://arxiv.org/abs/1912.12545>. The explicit statement on the journal page is the disk bound \(2^{-1/(4d)}\).

Every root of \(F\) is an algebraic unit: \(F\) is monic with integer coefficients and constant term \(-1\).

### A uniform upper bound for every root outside the unit circle

Let \(z\) be any root of \(F\) with \(|z|>1\), and put \(t=|z|^{pq}>1\). The eight-term equation gives

\[
t^2
\le t+t^{2/q}+t^{1/q}+t^{2/p}+t^{1/p}
       +t^{2/(pq)}+t^{1/(pq)}.
\tag{R3}
\]

Because \(p>q\ge5\), every exponent in the six terms after \(t\) is strictly less than \(1/2\). If \(t\ge4\), the right side is strictly less than

\[
t+6\sqrt t\le4t\le t^2,
\]

a contradiction. Therefore

\[
|z|^{pq}<4.
\tag{R4}
\]

No hypothesis \(p>4q\) is needed for this bound.

### A short Laurent elimination gives \(q<64\)

Define

\[
A(X)=X^{2p}-X^p+X^{2q}-X^q-X^2+X,
\qquad B(X)=A(X^{-1}).
\]

Suppose that both \(\alpha\) and \(\alpha^{-1}\) are roots of \(F\), and put \(Y=\alpha^{pq}\). The two equations are

\[
Y^2-Y-A(\alpha)=0,\qquad
B(\alpha)Y^2+Y-1=0.
\tag{R5}
\]

Eliminating \(Y\) gives the necessary equation

\[
E(\alpha)=0,\qquad
E(X)=(A(X)B(X))^2-3A(X)B(X)-A(X)-B(X).
\tag{R6}
\]

One can verify the elimination without any division: the resultant in \(Y\) of the two quadratics in (R5) is exactly the expression on the right of (R6). Alternatively, their difference gives \((B+1)Y=1-AB\); substitution after multiplication by \((B+1)^2\) yields (R6), including the possible degenerate case \(B=-1\).

The exponents of \(AB\) range from \(-(2p-1)\) to \(2p-1\), and the coefficients at both extreme exponents are \(1\). Since \(p\ge7\), the extreme exponents \(\pm(4p-2)\) in \((AB)^2\) cannot be cancelled by the other terms of \(E\). Therefore

\[
\mathcal E(X):=X^{4p-2}E(X)
\]

is a nonzero monic integer polynomial of degree \(8p-4\), with constant term \(1\).

If \(\alpha\) is not a root of unity, its degree is consequently at most \(8p-4\). Choose the conjugate \(z\) from (R2), and apply (R4). We obtain

\[
2^{pq/(32p-16)}
\le |z|^{pq}<4=2^2.
\]

Thus

\[
pq<64p-32,\qquad q<64-\frac{32}{p}<64.
\tag{R7}
\]

Since \(q\) is prime, this implies \(q\le61\). In particular, all \(q\ge67\) are excluded analytically.

The resultant may have roots unrelated to an actual inverse pair. This does not affect the argument: only the necessary equation and its nonzero degree bound are used.

### The two-function map is generically injective

The next elimination bounds \(p\) for each remaining \(q\). Let

\[
Q(Z)=Z^{2q}-Z^q-Z^2+Z,\qquad m=2q.
\]

Then

\[
P_{2pq}(X)=Q(X^p)-Q(X).
\tag{R8}
\]

We first prove the following general elementary consequence of Lüroth's theorem.

**Lemma.** Let \(Q\in\mathbb C[Z]\) be nonconstant, with \(Q(0)=0\) and nonzero coefficient of \(Z\). Then

\[
\mathbb C(Q(z),Q(1/z))=\mathbb C(z).
\tag{R9}
\]

**Proof.** By Lüroth's theorem, the field on the left is \(\mathbb C(h(z))\) for a nonconstant rational function \(h\). Write \(Q(z)=a(h(z))\) and \(Q(1/z)=b(h(z))\), with rational functions \(a,b\).

The rational function \(Q(z)\) has exactly one pole, at \(z=\infty\). If \(c\) is a pole of \(a\), every point of the nonempty fiber \(h^{-1}(c)\) is a pole of \(a\circ h\). Thus \(h^{-1}(c)=\{\infty\}\). There can be only one such pole value \(c\), necessarily \(h(\infty)\). Similarly, the unique pole of \(Q(1/z)\) at \(z=0\) implies that the pole of \(b\) is \(h(0)\) and that

\[
h^{-1}(h(\infty))=\{\infty\},\qquad
h^{-1}(h(0))=\{0\}.
\]

The two target values are distinct: if they coincided, their fiber would contain both \(0\) and \(\infty\), contrary to either displayed equality.

After a fractional linear change on the target, \(h\) therefore has its only zero at \(0\) and its only pole at \(\infty\). If \(d=\deg h\), each of those points has multiplicity \(d\), and hence \(h(z)=cz^d\) for some \(c\ne0\). It follows that \(Q(z)\in\mathbb C(z^d)\) and is invariant under \(z\mapsto\zeta_dz\). Its nonzero linear coefficient forbids \(d>1\). Thus \(d=1\), proving (R9). \(\square\)

This argument uses full fibers with their possible ramification. Ramification cannot hide a pole or cancel it: at a point mapping to a pole of the outer rational function, the order of the composed pole is the product of two positive integers.

### The divided-difference resultant is nonzero

Put \(L=m-1=2q-1\), and define

\[
H(U,V)=\frac{Q(U)-Q(V)}{U-V},\qquad
H^*(U,V)=(UV)^L H(U^{-1},V^{-1}).
\tag{R10}
\]

Both are integer polynomials of degree at most \(L\) in each variable. We claim

\[
T(U):=\operatorname{Res}_V(H,H^*)\ne0.
\tag{R11}
\]

Here are the potential degenerate components explicitly:

* Neither coordinate axis is a common component. Indeed,
  \[
  H(0,V)=Q(V)/V\ne0,\qquad H^*(0,V)=V^L,
  \]
  and the analogous identities hold after exchanging \(U,V\).
* \(H\) has no vertical component \(U=c\): as a polynomial in \(V\), it is monic of degree \(L\), so \(H(c,V)\) cannot vanish identically. It has no horizontal component for the same reason.
* The diagonal \(U=V\) is not a component of \(H\), since \(H(U,U)=Q'(U)\ne0\).

If \(H,H^*\) nevertheless had a common component, its function field would therefore have nonconstant, nonzero coordinate functions \(U,V\), with \(U\ne V\), and would satisfy

\[
Q(U)=Q(V),\qquad Q(1/U)=Q(1/V).
\tag{R12}
\]

By (R9), there is a rational expression \(R(S,T)\) with

\[
z=R(Q(z),Q(1/z)).
\]

Its denominator is a nonzero rational function of \(z\). Substitution of the nonconstant \(U\) or \(V\) in the component's function field remains injective on \(\mathbb C(z)\), so this denominator remains nonzero. Applying \(R\) to (R12) would then give \(U=V\), a contradiction.

Thus \(H,H^*\) have no common component. Equivalently, they are relatively prime over \(\mathbb C(U)\) as polynomials in \(V\), so their resultant is nonzero. This proves (R11) without a specialization assumption or a genericity hypothesis on \(q\).

### Degree bound and the upper bound \(p<64q\)

Each polynomial in (R10) has \(V\)-degree \(L\), and every coefficient in \(U\) has degree at most \(L\). The Sylvester matrix has \(2L\) rows. Every determinant term is a product of \(2L\) entries, each of degree at most \(L\), so

\[
\deg T\le2L^2=2(2q-1)^2.
\tag{R13}
\]

Now suppose again that \(\alpha,\alpha^{-1}\) are roots of \(F\) and \(\alpha\) is not a root of unity. Then \(\alpha^p\ne\alpha\), since otherwise \(\alpha^{p-1}=1\). Equation (R8) and its inverse give

\[
H(\alpha,\alpha^p)=0,\qquad
H^*(\alpha,\alpha^p)=0.
\]

Hence \(T(\alpha)=0\), and its minimal polynomial degree satisfies

\[
d\le2(2q-1)^2.
\]

Using (R2) and (R4) once more,

\[
2^{pq/[8(2q-1)^2]}\le |z|^{pq}<4.
\]

Therefore

\[
p<\frac{16(2q-1)^2}{q}
  =64q-64+\frac{16}{q}
  <64q.
\tag{R14}
\]

Together, (R7) and (R14) give the finite range (R1).

### What the finite modular gcd certificates prove

For \(p>q\ge5\), define

\[
C_0(X)=
\operatorname{lcm}\bigl(X^{p-1}-1,X^{q-1}-1\bigr)
\,\Phi_6(X)^\delta,
\qquad
\delta=
\begin{cases}
1,&p\equiv q\equiv2\pmod3,\\
0,&\text{otherwise}.
\end{cases}
\tag{R15}
\]

This is a squarefree monic product of cyclotomic polynomials. When \(\delta=1\), neither \(p-1\) nor \(q-1\) is divisible by \(6\), so the extra \(\Phi_6\) is not already in the least common multiple.

We always have \(C_0\mid F\). The divisibility by the first two binomials follows from (R8) and its symmetric version: if \(\zeta^p=\zeta\), then \(Q(\zeta^p)-Q(\zeta)=0\). If \(\delta=1\) and \(\zeta\) is primitive of order \(6\), then

\[
\zeta^p=\zeta^q=\zeta^{-1},\qquad\zeta^{pq}=\zeta,
\qquad
\zeta^2-\zeta=\zeta^{-2}-\zeta^{-1}=-1,
\]

so the displayed formula for \(P_{2pq}(\zeta)\) also vanishes.

Its degree is

\[
c_0=p+q-2-\gcd(p-1,q-1)+2\delta.
\tag{R16}
\]

Because \(C_0\) is reciprocal up to a sign, it divides both \(F(X)\) and the ordinary reversal \(X^{\deg F}F(X^{-1})\).

For a prime \(\ell\), the certificate computes the gcd of these two polynomials in \(\mathbb F_\ell[X]\). Both integer polynomials have leading coefficient a unit, so reduction preserves the degree of any monic integer common divisor. Therefore

\[
\deg\gcd_{\mathbb Q[X]}(F,X^{\deg F}F(X^{-1}))
\le
\deg\gcd_{\mathbb F_\ell[X]}(\bar F,\overline{X^{\deg F}F(X^{-1})}).
\tag{R17}
\]

If the right side is \(c_0\), the known divisor \(C_0\) makes (R17) an equality and proves that the characteristic-zero gcd is exactly \(C_0\), up to its monic normalization. Thus there is no extra reciprocal factor, cyclotomic or otherwise, in that pair. A prime need not be a good-discriminant prime for this gcd upper-bound argument.

The certificate list has two disjoint ranges:

* \(q=5,7,11,\ q<p\le64q\): 266 pairs.
* \(13\le q<67,\ q<p\le64q\): 4,288 pairs.

Their union contains all 4,554 pairs needed in (R1), with the harmless boundary \(p\le64q\). The committed file `certificates/reciprocal.json` lists a witness prime for each pair; the only primes required are 1009 and 10007. The verifier independently reconstructs the complete prime-pair range, rejects missing or duplicate pairs, and recomputes every modular gcd using exact finite-field arithmetic. All 4,554 computations passed both generation and full replay. A separate audit also checked the boundary pairs and every case requiring the larger witness prime.

The program `verify_reciprocal.py` constructs the eight terms directly and accepts a pair only when the gcd degree equals (R16). No irreducibility inference is made from this gcd step alone.

### Power substitutions and the \(q=3\) boundary

If \(\beta,\beta^{-1}\) were non-root-of-unity inverse roots of \(F(X^s)\), their \(s\)-th powers would be inverse roots of \(F\), and \(\beta^s\) would still not be a root of unity. The preceding exclusion therefore applies to every \(s\ge1\).

The separate \(q=3\) family is outside the present theorem and certificate list.
