## Complete Gaussian factorization of the Rudin–Shapiro family {#rudin-shapiro-gaussian-scope}

This note determines the irreducible factors of every Rudin–Shapiro polynomial \(P_k(X^r)\) and \(Q_k(X^r)\) over \(\mathbb Q(i)\), for every \(k\ge0\) and \(r\ge1\). The only extra splitting of a rational noncyclotomic residual occurs at \(k=3\). It also gives all normalized Gaussian autocorrelation mates.

The inputs are the [complete rational factorization and reciprocal-gcd theorem](rudin-shapiro-rational-proof.html) and the [prime-power phase preservation theorem](prime-power-phase-cm.html#prime-power-phase-cm-factor-consequences). Their full proofs are available through those links. The argument below supplies the Gaussian extension, including its infinite-index obstruction. The all-level Galois-group question remains separate.

### Definitions and base-level classification {#rudin-shapiro-gaussian-definition}

Let \(P_0=Q_0=1\) and

\[
P_{k+1}=P_k+X^{2^k}Q_k,\qquad
Q_{k+1}=P_k-X^{2^k}Q_k.
\]

For \(k\ge2\), put \(\epsilon_k=k\bmod2\) and

\[
F_k=\frac{P_k}{(X+1)^{\epsilon_k}},\qquad
G_k=\frac{Q_k}{(X-1)^{\epsilon_k}}.
\]

The completed rational theorem says that \(F_k,G_k\) are irreducible over \(\mathbb Q\), and that the only factors of \(P_k\) common to its ordinary reversal are \((X+1)^{\epsilon_k}\); the matching statement for \(Q_k\) has \((X-1)^{\epsilon_k}\).

**Theorem.** Over \(\mathbb Q(i)\), both \(F_k\) and \(G_k\) are irreducible for every \(k\ge2\) except \(k=3\). At that level,

\[
F_3=(X^3-X^2+X-i)(X^3-X^2+X+i),
\tag{G1}
\]

and these cubic factors are irreducible over \(\mathbb Q(i)\). The complete factorization of \(G_3\) follows by the substitution \(X\mapsto-1/X\) and reversal. Thus the only nontrivial Gaussian splitting of a rational Rudin–Shapiro residual occurs at \(k=3\).

The proof does not require a Gaussian version of the first-discrepancy argument. It uses a norm obstruction at \(-1\), followed by one uniform simple-root obstruction modulo seven.

### Gaussian splitting and a polynomial norm {#rudin-shapiro-gaussian-norm}

If a monic rational irreducible polynomial \(f\) splits over \(\mathbb Q(i)\), then its factorization has exactly two conjugate irreducible factors of equal degree. If \(f\in\mathbb Z[X]\), the monic factors are integral, hence lie in \(\mathbb Z[i][X]\). Writing one as \(U+iV\), with \(U,V\in\mathbb Z[X]\), gives

\[
f=U^2+V^2.
\tag{G2}
\]

These assertions follow from the degree-two Galois extension: a rational irreducible polynomial has either one irreducible factor or one orbit consisting of two conjugate factors. In particular, an irreducible polynomial of odd degree stays irreducible over \(\mathbb Q(i)\).

For even \(k\), the degree of \(F_k\) is \(2^k-1\), which is odd, so this settles all even levels. For odd \(k\), \(P_k\), and hence \(F_k\), is monic with constant coefficient one. Thus (G2) is a necessary condition for its Gaussian reducibility.

### The exact value at minus one {#rudin-shapiro-gaussian-minus-one}

For \(k=2m+1\), define \(C_m=F_{2m+1}(-1)=P'_{2m+1}(-1)\). The standard recurrence values are

\[
P_{2m}(1)=Q_{2m}(1)=2^m,\qquad
P_{2m+1}(1)=2^{m+1},\qquad Q_{2m+1}(1)=0.
\]

The identity \(Q_k(X)=(-1)^kX^{2^k-1}P_k(-1/X)\) gives \(C_m=-Q'_{2m+1}(1)\). For an explicit calculation, put \(a_m=P'_{2m}(1)\) and \(b_m=Q'_{2m}(1)\). Differentiating the defining recurrence gives

\[
a_{m+1}=2a_m,\qquad b_{m+1}=2b_m+2^{3m+1},
\qquad C_m=b_m-a_m+2^{3m}.
\]

Consequently

\[
C_0=1,\qquad C_{m+1}=2C_m+2^{3m+3}.
\]

Solving this recurrence gives

\[
F_{2m+1}(-1)=2^m\frac{4^{m+1}-1}{3}.
\tag{G3}
\]

**Arithmetic lemma.** For an integer \(t\ge1\), the integer \((4^t-1)/3\) is a sum of two squares only if \(t\) is a power of two.

**Proof.** Write \(t=2^a u\), with \(u\) odd. If \(u>1\), then \(u\ge3\) and \(M=2^u-1\equiv3\pmod4\). Consequently some prime \(\ell\equiv3\pmod4\) has odd valuation in \(M\). Since \(u\) is odd, \(3\nmid M\). In the exact factorization

\[
4^t-1=(2^u-1)\prod_{j=0}^{a}(2^{u2^j}+1),
\]

each factor in the product is congruent to two modulo \(\ell\). Thus the odd \(\ell\)-valuation is unchanged in \((4^t-1)/3\). A sum of two integer squares has even valuation at every prime congruent to three modulo four: reducing modulo such a prime forces both summands to be divisible by it, and the assertion follows recursively. This is a contradiction. \(\square\)

The converse also holds, although only the necessary direction is needed: for \(t=2^a\), the quotient is the product of \(2^{2^j}+1=(2^{2^{j-1}})^2+1\), for \(1\le j\le a\), and products of sums of two squares are sums of two squares.

Multiplication by \(2^m\) does not alter the odd-prime obstruction. Therefore (G2) and (G3) show that Gaussian reducibility at an odd level is possible only when

\[
m+1=2^a,\qquad k=2^{a+1}-1.
\tag{G4}
\]

The cases \(k=1,3\) are explicit. All remaining possibilities have \(k=2^b-1\), with \(b\ge3\).

### A uniform simple root modulo seven {#rudin-shapiro-gaussian-mod-seven}

All quantities in this section are in \(\mathbb F_7\). For \(j\ge0\), define column vectors

\[
v_j=\begin{pmatrix}P_{2j+1}(5)\\Q_{2j+1}(5)\end{pmatrix},
\qquad
w_j=\begin{pmatrix}P'_{2j+1}(5)\\Q'_{2j+1}(5)\end{pmatrix}.
\]

At the odd level \(2j+1\), the multiplier \(5^{2^{2j+1}}\) is four; at the following even level it is two. The derivatives of the corresponding monomials at five both equal \(3\cdot4^j\). Hence direct multiplication of the two recurrence matrices gives

\[
v_{j+1}=Tv_j,\qquad
w_{j+1}=Tw_j+3\cdot4^jUv_j,
\tag{G5}
\]

where

\[
T=\begin{pmatrix}3&3\\6&5\end{pmatrix},\qquad
U=\begin{pmatrix}1&2\\6&0\end{pmatrix},\qquad
v_0=\begin{pmatrix}6\\3\end{pmatrix},\quad
w_0=\begin{pmatrix}1\\6\end{pmatrix}.
\]

Put \(J=\begin{pmatrix}0&1\\0&6\end{pmatrix}\). The identity \(4JT-TJ=3U\) proves by induction that

\[
w_j=4^jJv_j+T^j\begin{pmatrix}5\\2\end{pmatrix}.
\tag{G6}
\]

The small matrix powers are

\[
T^3=\begin{pmatrix}1&5\\3&2\end{pmatrix},\qquad T^4=5I,
\qquad
T^3v_0=\begin{pmatrix}0\\3\end{pmatrix},\quad
T^3\begin{pmatrix}5\\2\end{pmatrix}=\begin{pmatrix}1\\5\end{pmatrix}.
\]

For \(j=4h+3\), equations (G5)–(G6) consequently give the uniform formulas

\[
P_{8h+7}(5)=0,\qquad
P'_{8h+7}(5)=5^h(1+3\cdot4^h).
\tag{G7}
\]

The latter is nonzero unless \(h\equiv2\pmod3\). For a remaining level \(k=2^b-1\), \(b\ge3\), one has \(h=2^{b-3}-1\), whose residue modulo three is zero or one. Thus \(P_k\) has a simple root at five modulo seven. Because \(5+1\ne0\) in \(\mathbb F_7\), the residual \(F_k=P_k/(X+1)\) has the same simple root.

However, (G2) cannot have a simple root in \(\mathbb F_7\). Since minus one is not a square in this field, \(U(5)^2+V(5)^2=0\) forces \(U(5)=V(5)=0\), and differentiation then gives \(f'(5)=0\). This contradiction excludes every level in (G4) except \(k=1,3\).

### The exceptional level and the companion {#rudin-shapiro-gaussian-exception}

Direct expansion proves (G1). The rational irreducibility of \(F_3\), of degree six, implies that the two displayed cubics are irreducible over \(\mathbb Q(i)\): a degree-two scalar extension can produce at most two irreducible factors. The identity relating \(P_k\) and \(Q_k\) transfers all irreducibility and factorization statements to \(G_k\). This proves the theorem for every index.

More explicitly, put

\[
B_\pm=X^3-X^2+X\pm i,
\qquad C_\pm=X^3\pm i(X^2+X+1).
\]

Then \(P_3=(X+1)B_+B_-\) and \(Q_3=-(X-1)C_+C_-\). Thus

\[
G_3=-\bigl(X^3-i(X^2+X+1)\bigr)
\bigl(X^3+i(X^2+X+1)\bigr).
\]

All four displayed cubics are irreducible over \(\mathbb Q(i)\).

### Every input power and every cyclotomic factor {#rudin-shapiro-gaussian-all-powers}

The [phase-alphabet preservation theorem](prime-power-phase-cm.html#prime-power-phase-cm-factor-consequences) applies to \(K=\mathbb Q(i)\), \(p=2\), and \(s=2\). It states that every non-Hermitian-reciprocal irreducible factor of a polynomial of length \(2^k\), with coefficients in \(\mu_4\), stays irreducible after every positive monomial input power. All noncyclotomic factors identified above satisfy the non-Hermitian-reciprocal condition: otherwise such a factor would divide both \(P_k\) and \(P_k^\dagger=P_k^*\), or the corresponding pair for \(Q_k\), contradicting the completed reciprocal-gcd theorem. A rational Bezout identity shows that this gcd is unchanged by extending the coefficient field.

**All-power classification.** Consequently, for every \(r\ge1\) and \(k\ge2\), \(k\ne3\), the complete noncyclotomic part of the Gaussian factorization consists of the single irreducible factor \(F_k(X^r)\), respectively \(G_k(X^r)\). At \(k=3\), it consists of the two irreducible factors

\[
B_+(X^r),\ B_-(X^r),
\qquad\text{respectively}\qquad C_+(X^r),\ C_-(X^r).
\tag{G8}
\]

For odd \(k\), the remaining factors come from \(X^r+1\), respectively \(X^r-1\), with the unit minus sign retained for \(Q_3\). At \(k=1\), those binomials alone give \(P_1(X^r)\) and \(-Q_1(X^r)\); at \(k=0\), both polynomials equal one.

Here is their explicit irreducible factorization over \(\mathbb Q(i)\). If \(4\nmid d\), the ordinary cyclotomic polynomial \(\Phi_d\) stays irreducible. If \(4\mid d\), choose \(\zeta_d=e^{2\pi i/d}\) and put

\[
\Phi_{d,\pm}(X)=
\prod_{\substack{a\in(\mathbb Z/d\mathbb Z)^\times\\a\equiv\pm1\pmod4}}
(X-\zeta_d^a).
\tag{G9}
\]

These two conjugate irreducible polynomials lie in \(\mathbb Q(i)[X]\), and \(\Phi_d=\Phi_{d,+}\Phi_{d,-}\). Thus take the usual products

\[
X^r-1=\prod_{d\mid r}\Phi_d(X),\qquad
X^r+1=\prod_{\substack{d\mid2r\\d\nmid r}}\Phi_d(X),
\tag{G10}
\]

and replace exactly the factors with \(4\mid d\) by their two factors in (G9).

For completeness, \(\mathbb Q(i,\zeta_d)=\mathbb Q(\zeta_{\operatorname{lcm}(4,d)})\), whose degree over \(\mathbb Q(i)\) is \(\varphi(\operatorname{lcm}(4,d))/2\). If \(4\nmid d\), this equals \(\varphi(d)\), proving irreducibility. If \(4\mid d\), it equals \(\varphi(d)/2\). The subgroup fixing \(i=\zeta_d^{d/4}\) consists exactly of units congruent to one modulo four; its two orbits are the displayed sets, proving their irreducibility. All factors in (G8)–(G10) are simple and mutually disjoint, by separability, the nonzero constant coefficients, and the absence of unit-circle roots in the non-Hermitian-reciprocal factors.

### Complete Gaussian autocorrelation mates {#rudin-shapiro-gaussian-mates}

For a Gaussian polynomial with nonzero constant coefficient, write \(H^\dagger=X^{\deg H}\overline{H(1/X)}\). Normalize an integral mate \(H\in\mathbb Z[i][X]\), satisfying \(HH^\dagger=P_kP_k^*\), by \(H(0)=1\). This normalization is possible because the endpoint identity forces \(H(0)\) to be a Gaussian unit.

There is one normalized mate at \(k=0,1\), two at every \(k\ge2\), \(k\ne3\), and four at \(k=3\). For a nonexceptional \(k\ge2\), they are

\[
P_k\quad\text{and}\quad (-1)^{k-1}P_k^*.
\]

At \(k=3\), they are \(P_3\), \(P_3^*\), \(R\), and \(\bar R\), where

\[
R=1+iX-iX^2+X^3+X^4-iX^5+iX^6+X^7.
\tag{G11}
\]

Indeed, each non-Hermitian-reciprocal irreducible factor has a distinct partner under Hermitian reversal. There is one such pair at every nonexceptional level, and two at level three. The reciprocal-gcd theorem makes these pairs distinct and disjoint from \(X+1\), whose multiplicity in a mate is forced to be one whenever it occurs. Unique factorization in \(\mathbb Q(i)[X]\) therefore gives two, respectively four, choices after normalizing the constant coefficient. Each choice is integral, since the factors have integral coefficients and unit constant coefficients. Conversely, every integral mate arises from these choices. Direct expansion gives the additional pair in (G11), for example \(\bar R=-i(X+1)B_+B_-^\dagger\).

The phase-alphabet theorem states that every such mate has coefficients in \(\mu_4\), and that for \(P_k(X^r)\) all mates are obtained by replacing \(X\) by \(X^r\) in the base list. This proves the same counts and the explicit list for every positive input power. No finite search is an input to these conclusions.

For the companion \(Q_k\), apply
\[
H(X)\longmapsto(-1)^kX^{2^k-1}H(-1/X)
\]
to each normalized base \(P_k\)-mate, and then substitute \(X\mapsto X^r\). The endpoint relation makes the resulting constant coefficient one, and reversal with the sign substitution transports the autocorrelation identity to \(Q_k\). This gives the same counts and all companion mates.

### Proof dependencies and exact checks {#rudin-shapiro-gaussian-checks}

The norm, minus-one evaluation and modulo-seven arguments are uniform in the index; its only finite identities are the displayed small matrix multiplications and the explicit exceptional cubic products. The companion standard-library checker verifies these identities exactly and checks recurrence conventions. The rational irreducibility, reciprocal-gcd, and phase-alphabet theorems are the separately proved inputs. This coefficient-field extension does not change the number of original catalogue rows completed.


### Sources and attribution {#rudin-shapiro-gaussian-sources}

The Gaussian proof and exact checker were supplied by **Khai-Hoan Nguyen-Dang**, *Complete Gaussian factorization of the Rudin–Shapiro family*, 15 December 2026. This family edition makes the two-step derivative calculation explicit and keeps the rational and phase-preservation dependencies linked above. The full supplied source is retained with the research edition.

For the classical recurrence and cyclotomic background, see John Brillhart and Leonard Carlitz, [*Note on the Shapiro polynomials*](https://doi.org/10.1090/S0002-9939-1970-0260955-6), Proceedings of the American Mathematical Society **25** (1970), 114–118, and John Brillhart, John S. Lomont and Patrick Morton, [*Cyclotomic properties of the Rudin–Shapiro polynomials*](https://doi.org/10.1515/crll.1976.288.37), Journal für die reine und angewandte Mathematik **288** (1976), 37–65. The Gaussian classification above has its own proof and is not attributed to those background results.

Support of the **Morningside Center of Mathematics, Chinese Academy of Sciences**, is gratefully acknowledged.
