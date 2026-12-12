# Reflected half-integral Taylor sections

## 1. All indices and powers {#taylor-reflected-power-groups-theorem}

For \(n,d\ge1\) put
\[
 P_n(Y)=\sum_{k=0}^n\frac{(1/2-n)_k}{k!}Y^k,\qquad
 \lambda=\frac{4^n}{\binom{2n}{n}},\qquad
 \Delta=(-1)^{n(n+1)/2+1}(2n-1)(\lambda/2)^n .
\]
Then \(P_n(X^d)\) is irreducible over \(\mathbb Q\).
For \(n\ge2\) its Galois group acts by
\[
 (i,j)\longmapsto(\sigma(i),zj+b_i),\quad
 \sigma\in S_n,\quad z\in U_d=(\mathbb Z/d\mathbb Z)^\times,\quad
 b_i\in\mathbb Z/d\mathbb Z .
\]
Choose the \(d\)-th roots of the seed roots with product
\(\lambda^{1/d}>0\). The index \(j\) multiplies the chosen radical
in block \(i\) by \(\zeta_d^j\).

Write \(t=\sum_i b_i\). With \(D(a)\) the fundamental discriminant of
\(\mathbb Q(\sqrt a)\) and \(\chi_a\) its quadratic character, impose
exactly the following conditions.

* If \(2\mid d\) and \(D(\lambda)\mid d\), require
  \((-1)^t=\chi_\lambda(z)\) and set \(\varepsilon=2\).
  Otherwise set \(\varepsilon=1\).
* If \(|D(\Delta)|\mid d\), require
  \(\operatorname{sgn}\sigma=\chi_\Delta(z)\) and set \(J=2\).
* If the preceding discriminant test fails, but \(2\mid d\) and
  \(|D(\Delta\lambda)|\mid d\), require
  \(\operatorname{sgn}\sigma=(-1)^t\chi_{\Delta\lambda}(z)\)
  and set \(J=2\). If neither sign test applies, set \(J=1\).

Thus \(|G|=n!d^n\varphi(d)/(\varepsilon J)\). At \(n=1\) the polynomial
is proportional to \(X^d-2\), and only the norm test applies, imposing
\((-1)^t=\chi_2(z)\) exactly when \(8\mid d\).
For \(n\ge2\), every \(P_n(cX^d)\), \(c\in\mathbb Q^\times\), is
also irreducible. The [general scaling rule](taylor-signed-norm-groups.html#rational-rescaling)
gives its full action after replacing \(\lambda\) by \(\lambda/c^n\).

**Example.** For \(n=2,d=8\), the three fields of classes
\(\lambda,\Delta,\lambda\Delta\) have conductors \(24,12,8\).
Only the last test applies. The allowed tuples satisfy
\(\operatorname{sgn}\sigma=(-1)^t\chi_2(z)\), and the order is \(256\).
Thus the sum of the shifts can constrain the sign even when neither
quadratic field separately lies in \(\mathbb Q(\zeta_d)\).

## 2. Reflection and the local calculation

The [Pfaff identity](taylor-local-and-radical-tests.html#taylor-translation)
identifies the roots of \(P_n\) with those of
\(B_{-1/2,n}\) by \(y=x/(x-1)\), a rational involution. Neither
section vanishes at zero or one. Hence the
[square-root seed theorem](taylor-square-root-power-groups.html#taylor-square-root-power-groups-theorem)
gives \(S_n\) on the blocks. The leading coefficient is
\((-1)^n/\lambda\), and the general Taylor discriminant identity gives
the indicated \(\Delta\) for the monic polynomial. For \(n\ge2\),
Bertrand's postulate supplies a prime \(n<q<2n\), so
\(v_q(\lambda)=-1\). This primitive valuation already proves
[all-power irreducibility](half-integral-taylor-powers.html#ffi-cor-taylor-reflected).
Indeed, if \(\beta^d=y\) and
\(u=[\mathbb Q(\beta):\mathbb Q(y)]\), the absolute norm of \(\beta\)
satisfies \(N(\beta)^d=\lambda^u\), forcing \(d\mid u\).

For \(n\ge4\) take \(n<q\le2n-3\) prime, \(j=(q+1)/2\).
In the reflected numerator the unique multiple of \(q\) occurs at
index \(n-j\), since \(1-2n+2(n-j)=-q\). The two tame edges in the
[translated Newton polygon](taylor-local-and-radical-tests.html#taylor-translation)
therefore give normalized root valuations
\[
 \left(0^{\,n-j},\left(-\frac{n-j}{\gcd(j,n)}\right)^{j}\right),
\]
where superscripts denote multiplicities.
For \(n\ge2^{20}\), the [prime interval lemma](taylor-local-and-radical-tests.html#odd-centre)
with \(P=n+100\) and \(A=2n-1\) gives gcd one for the
integers \((A-q)/2=n-j\), and hence for the normalized values.
For \(4\le n<2^{20}\), `verify_reflected_taylor_packet_bridge.py`
sieves the primes, runs the same gcd for each index, and stops at one.
All \(1{,}048{,}572\) indices pass after \(2{,}425{,}930\) prime
records. Thus for every exponent prime there is a valuation vector
with unequal coordinates modulo that prime. Since the quartic
discriminant has class \(-7\), the
[positive primitive formula](taylor-signed-norm-groups.html#signed-norm-formula)
proves Section 1 throughout this range.

## 3. The two small degrees

At \(n=2\) the monic seed is \(Y^2-4Y+8/3\). Its root ratio
\(2+\sqrt3\) is the least unit greater than one of
\(\mathbb Z[\sqrt3]\), since norm \(-1\) is impossible modulo three
and the first nontrivial positive solution of \(a^2-3b^2=1\) is
\((2,1)\). A proper odd-prime root would itself be a smaller unit
greater than one. The field has only the roots of unity \(\pm1\),
and \(\Delta,\lambda,\Delta\lambda\) have classes \(3,6,2\).

At \(n=3\) the monic seed is \(Y^3-6Y^2+8Y-16/5\), of
discriminant \(-512/25\). The Newton vertices at two are
\((0,4),(2,1),(3,0)\). The simple width-one part splits over
\(\mathbb Q_2\), and the other part is quadratic of ramification
index two by its fractional slope. The normalized vector
\((3,3,2)\) has unequal entries modulo every prime and sum nonzero
modulo three. Thus both [small-degree criteria](taylor-signed-norm-groups.html#small-descent)
hold. For \(n=1\), Eisenstein at two and the positive radical
calculation in the [arithmetic proof](taylor-signed-norm-groups.html#signed-norm-proof)
give the remaining assertions.
