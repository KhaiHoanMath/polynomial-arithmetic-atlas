## The family and its coefficient fields {#rudin-shapiro-fields-definition}

The Rudin–Shapiro polynomials are defined by
\[
P_0(X)=Q_0(X)=1,
\qquad
P_{k+1}(X)=P_k(X)+X^{2^k}Q_k(X),
\qquad
Q_{k+1}(X)=P_k(X)-X^{2^k}Q_k(X).
\]
Their coefficients are signs and their degree is \(2^k-1\). Write \(\epsilon_k=k\bmod2\) for every \(k\ge0\). For \(k\ge2\), put
\[
F_k(X)=\frac{P_k(X)}{(X+1)^{\epsilon_k}},\qquad
G_k(X)=\frac{Q_k(X)}{(X-1)^{\epsilon_k}},
\qquad d_k=2^k-1-\epsilon_k.
\]
The quotients are integral polynomials. They have unit leading and constant coefficients; \(G_k\) is not always monic, so scalar signs in the formulas below are retained.

This guide gives the complete factorization of \(P_k(X^r)\) and \(Q_k(X^r)\) for **every level \(k\ge0\) and every positive input exponent \(r\ge1\)** over
\[
\mathbb Q,\qquad \mathbb Q^{\mathrm{tr}},\qquad \mathbb Q(i).
\]
Here \(\mathbb Q^{\mathrm{tr}}\) is the field of algebraic numbers all of whose rational conjugates are real. It is contained in \(\mathbb R\), but is smaller than the field of all real algebraic numbers.

| Coefficient field | Complete noncyclotomic factorization for \(k\ge2\) |
| --- | --- |
| \(\mathbb Q\) | Each of \(F_k(X^r)\) and \(G_k(X^r)\) is irreducible |
| \(\mathbb Q^{\mathrm{tr}}\) | Each of the same residuals remains irreducible |
| \(\mathbb Q(i)\), \(k\ne3\) | Each of the same residuals remains irreducible |
| \(\mathbb Q(i)\), \(k=3\) | Each residual has exactly two irreducible factors, of degree \(3r\), displayed below |

The forced factors are \(X^r+1\) in the odd-level \(P\) polynomial and \(X^r-1\) in the odd-level \(Q\) polynomial. Their complete factorizations over all three fields are given in this guide. Every nonunit factor occurs once.

## All levels and powers over the rationals {#rudin-shapiro-fields-rational}

For \(k\ge2\), the complete identities are
\[
P_k(X^r)=
\left(\prod_{\substack{d\mid 2r\\d\nmid r}}\Phi_d(X)\right)^{\epsilon_k}
F_k(X^r),
\]
\[
Q_k(X^r)=
\left(\prod_{d\mid r}\Phi_d(X)\right)^{\epsilon_k}
G_k(X^r).
\]
Every displayed cyclotomic polynomial is irreducible over \(\mathbb Q\), and both displayed residuals are irreducible. The cyclotomic factors are distinct and are coprime to the residuals.

The small levels are
\[
P_0(X^r)=Q_0(X^r)=1,
\]
\[
P_1(X^r)=X^r+1=
\prod_{\substack{d\mid2r\\d\nmid r}}\Phi_d(X),
\qquad
Q_1(X^r)=1-X^r=-\prod_{d\mid r}\Phi_d(X).
\]
Thus level zero consists of units, level one consists entirely of the forced cyclotomic factors, every even level \(k\ge2\) is irreducible, and every odd level \(k\ge3\) has its forced cyclotomic factors and one irreducible residual.

The [complete rational proof](rudin-shapiro-rational-proof.html) first establishes the exact reciprocal gcd and integral autocorrelation rigidity. Its all-input-power theorem then removes every restriction on the prime divisors of \(r\). In particular, the classification includes exponents divisible by \(7\) or \(23\), which were outside the earlier restricted composition result.

## Complete factorization over the totally real field {#rudin-shapiro-fields-totally-real}

For every \(k\ge2\) and \(r\ge1\),
\[
F_k(X^r),\ G_k(X^r)
\quad\text{are irreducible over }\mathbb Q^{\mathrm{tr}}.
\]
This follows from the [totally real Littlewood-factor theorem](littlewood-totally-real-factors.html): every nonreciprocal rational irreducible factor of a Littlewood polynomial of length \(2^k\) remains irreducible over every totally real number field after every positive input power. A factorization over \(\mathbb Q^{\mathrm{tr}}\) would involve finitely many coefficients and hence occur over one such number field.

To factor the forced parts, put \(\varepsilon=r\bmod2\). One has
\[
X^r+1=(X+1)^\varepsilon
\prod_{j=0}^{\lfloor r/2\rfloor-1}
\left(X^2-2\cos\frac{(2j+1)\pi}{r}\,X+1\right),
\]
\[
X^r-1=(X-1)(X+1)^{1-\varepsilon}
\prod_{j=1}^{\lfloor(r-1)/2\rfloor}
\left(X^2-2\cos\frac{2j\pi}{r}\,X+1\right).
\]
The coefficients belong to \(\mathbb Q^{\mathrm{tr}}\): they are real cyclotomic traces and all their rational conjugates are real. Every displayed quadratic has negative discriminant in the chosen real embedding and therefore is irreducible over this real field. The index ranges omit the real roots, which are supplied by the displayed linear factors. Empty products include \(r=1,2\).

For \(k\ge2\), multiply the appropriate forced-factor product by \(F_k(X^r)\) or \(G_k(X^r)\) when \(k\) is odd, and use only the residual when \(k\) is even. At \(k=1\), these products are the whole polynomials, with the sign \(-1\) for \(Q_1(X^r)\); at \(k=0\), both are one. This is the complete factorization over \(\mathbb Q^{\mathrm{tr}}\).

## Complete factorization over the Gaussian field {#rudin-shapiro-fields-gaussian}

For every \(k\ge2\) with \(k\ne3\) and every \(r\ge1\), the residuals \(F_k(X^r)\) and \(G_k(X^r)\) are irreducible over \(\mathbb Q(i)\).

There is exactly one exceptional recurrence level. Put
\[
H_r(X)=X^{3r}-X^{2r}+X^r,
\qquad J_r(X)=X^{2r}+X^r+1.
\]
At \(k=3\),
\[
F_3(X^r)=(H_r(X)+i)(H_r(X)-i),
\]
\[
G_3(X^r)=-\bigl(X^{3r}+iJ_r(X)\bigr)
\bigl(X^{3r}-iJ_r(X)\bigr).
\]
All four displayed degree-\(3r\) factors are irreducible over \(\mathbb Q(i)\), for every positive \(r\). Thus
\[
P_3(X^r)=(X^r+1)(H_r+i)(H_r-i),
\]
\[
Q_3(X^r)=-(X^r-1)
\bigl(X^{3r}+iJ_r\bigr)\bigl(X^{3r}-iJ_r\bigr).
\]

The complete Gaussian factorization of every forced cyclotomic factor is as follows. Fix \(\zeta_d=\exp(2\pi i/d)\).

* If \(4\nmid d\), then \(\Phi_d(X)\) is irreducible over \(\mathbb Q(i)\).
* If \(4\mid d\), define
  \[
  \Phi_{d,+}(X)=
  \prod_{\substack{a\in(\mathbb Z/d\mathbb Z)^\times\\a\equiv1\pmod4}}
  (X-\zeta_d^a),
  \qquad
  \Phi_{d,-}(X)=
  \prod_{\substack{a\in(\mathbb Z/d\mathbb Z)^\times\\a\equiv-1\pmod4}}
  (X-\zeta_d^a).
  \]
  These are two distinct irreducible polynomials in \(\mathbb Q(i)[X]\), of degree \(\varphi(d)/2\), and
  \[
  \Phi_d=\Phi_{d,+}\Phi_{d,-}.
  \]

Apply this rule to the [rational cyclotomic products above](#rudin-shapiro-fields-rational). Together with the residual classification, it gives every Gaussian irreducible factor, including the cases \(k=0,1\).

The [full Gaussian proof](rudin-shapiro-gaussian.html) treats the infinite set of levels explicitly. A hypothetical splitting gives an integral sum of two squares. The value at \(-1\) reduces the possible odd levels to \(k=2^b-1\), and a recurrence modulo seven excludes all such levels beyond \(k=3\). The exceptional cubic factors are handled directly. The noncyclotomic Gaussian factors are non-Hermitian-reciprocal, so the phase-alphabet preservation theorem proves their irreducibility after every input power. The conclusion for arbitrary \(r\) does not follow merely from irreducibility at \(r=1\).

## Unit-circle roots and multiplicities {#rudin-shapiro-fields-unit-circle}

For the ordinary reversal \(A^*(X)=X^{\deg A}A(1/X)\), the complete base proof gives monic gcds
\[
\gcd(P_k,P_k^*)=(X+1)^{\epsilon_k},
\qquad
\gcd(Q_k,Q_k^*)=(X-1)^{\epsilon_k}.
\]
At odd levels the forced roots are simple. The residuals have no unit-circle roots: a unit-circle root of a real polynomial would also be a root of its reversal.

After substitution, the unit-circle roots are therefore precisely
\[
\{z:z^r=-1\}\quad\text{for odd-level }P_k(X^r),
\]
\[
\{z:z^r=1\}\quad\text{for odd-level }Q_k(X^r),
\]
and there are none at even levels. Every such root is simple. This includes level one; level zero has no roots. The residuals stay coprime to the forced parts over every coefficient field considered above.

At \(r=1\), this is the unit-circle classification asked for in Problem 2.13 of Erdélyi's author manuscript. The distinct theorem that every nonconstant Rudin–Shapiro polynomial has exactly one real root is attributed there to Brillhart. It is also proved directly in the arithmetic chapter before the signature deductions.

## Arithmetic information and the Galois boundary {#rudin-shapiro-fields-arithmetic-boundary}

For a root \(\beta\) of a rational residual \(F_k(X^r)\) or \(G_k(X^r)\), the [arithmetic supplement](rudin-shapiro-arithmetic.html) gives every prime of \(\mathbb Q(\beta)\) above two, its ramification and residue degrees, the exact two-part of the generated-order index, and the signature. It also gives principal-ideal identities for the \(P\)-residual fields.

The results here determine complete factorizations over the three stated coefficient fields. **The Galois groups of the full splitting fields for arbitrary levels and input powers remain a separate, partial classification.** A field-of-coefficients factorization gives its irreducible root orbits; it does not identify all permutations in the joint splitting group. The special Gaussian splitting at \(k=3\), the local arithmetic, and the known finite group calculations retain their own precise scopes.

The totally real irreducibility theorem implies that each rational residual root field is linearly disjoint from every totally real number field. This statement concerns the field generated by one root; it is not a claim of the same disjointness for the whole splitting field.

## Proofs, sources, and attribution {#rudin-shapiro-fields-sources}

The complete arguments are distributed by their mathematical purpose:

* [Rudin–Shapiro rational factorization and all input powers](rudin-shapiro-rational-proof.html): the recurrence, uniform autocorrelation rigidity, exact Newton polygons, reciprocal gcd, and the rational factorization.
* [Littlewood factors over totally real coefficient fields](littlewood-totally-real-factors.html): the characteristic-two support argument, trace equality, and reduced-denominator descent used for \(\mathbb Q^{\mathrm{tr}}\).
* [Rudin–Shapiro Gaussian classification](rudin-shapiro-gaussian.html): the unique exceptional level, the infinite modular obstruction, all input powers, and Gaussian autocorrelation mates.
* [Rudin–Shapiro root-field arithmetic](rudin-shapiro-arithmetic.html): complete local decomposition and signatures for the rational residual root fields.

The recurrence and standard reciprocal identities agree with T. Erdélyi, *On the oscillation of the modulus of the Rudin–Shapiro polynomials on the unit circle*, *Mathematika* **66** (2020), 144–160, [author manuscript](https://people.tamu.edu/~terdelyi/papers-online/RS17_rev.pdf). Problem 2.13 there states the unit-circle question. The following paragraph attributes the exactly-one-real-zero theorem to J. Brillhart, *On the Rudin–Shapiro polynomials*, *Duke Mathematical Journal* **40** (1973), 335–353, [DOI](https://doi.org/10.1215/S0012-7094-73-04028-3).

The new factorization and coefficient-field proofs are credited to Khai-Hoan Nguyen-Dang. Classical ingredients and predecessors retain their attribution in the linked proof chapters. Support of the Morningside Center of Mathematics, Chinese Academy of Sciences, is acknowledged.
