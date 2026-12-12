# Necklace level three at 2–3-power indices: complete factors and Galois groups

<span id="necklace-level-three-groups-theorem"></span>

## Statement

Let
\[
P_N(X)=\sum_{e\mid N}\mu(e)X^{N/e}.
\]
For every \(a,b,u\ge1\), put
\[
d=2^{a-1}3^{b-1}u.
\]
Then
\[
P_{2^a3^b}(X^u)-3
=(X^{2d}-X^d+1)\,f(X^d),\qquad
f(T)=T^4+T^3-2T-3.
\]
Taking \(a=b=1\) shows that this parameter range gives every positive integer \(d\).

Let
\[
U_{6d}=(\mathbb Z/6d\mathbb Z)^\times,\qquad V_d=(\mathbb Z/d\mathbb Z)^4.
\]
For \(h\in U_{6d}\), let
\[
\chi_{-3}(h)=\left(\frac h3\right)=
\begin{cases}1,&h\equiv1\pmod3,\\-1,&h\equiv2\pmod3.\end{cases}
\]
When \(4027\mid d\), also put \(\chi_{-4027}(h)=(h/4027)\), the Legendre symbol.

The group \(S_4\times U_{6d}\) acts on \(V_d\) by permuting its four coordinates and multiplying them by \(h\bmod d\). Define \(G_d\) to be the following explicit subgroup of the semidirect product
\[
V_d\rtimes(S_4\times U_{6d}):
\]
\[
G_d=\left\{(e,\sigma,h):
\begin{array}{ll}
\operatorname{sgn}(\sigma)=\chi_{-4027}(h)&\text{if }4027\mid d,\\
(-1)^{e_1+e_2+e_3+e_4}=\chi_{-3}(h)&\text{if }2\mid d
\end{array}\right\}.
\]
A condition is omitted when its displayed hypothesis fails. In the parity condition, reducing \(e_i\in\mathbb Z/d\mathbb Z\) modulo 2 is well-defined because \(d\) is even.

**Theorem.** For every \(d\ge1\), the exact Galois group over \(\mathbb Q\) of the whole polynomial \((X^{2d}-X^d+1)f(X^d)\) is \(G_d\). Its order is
\[
|G_d|=
\frac{24\varphi(6d)d^4}
{\gcd(d,2)\,\eta_d},\qquad
\eta_d=\begin{cases}2,&4027\mid d,\\1,&4027\nmid d.\end{cases}
\]

The complete factorization is also explicit. Write \(d=2^r3^s c\), \(\gcd(c,6)=1\). Then
\[
X^{2d}-X^d+1=\prod_{e\mid c}\Phi_{6d/e}(X),
\]
with distinct cyclotomic factors, while \(f(X^d)\) is irreducible of degree \(4d\) for every \(d\). There are no other factors or exceptions.

For example, at \(d=1\) the whole group is \(S_4\times C_2\), of order 48. At \(d=2\), it has order 768. The formulas include all even exponents, all powers of 3, and the cyclotomic entanglement at the prime 4027.

## 1. The base quartic and complete factorization

The displayed necklace factorization follows by putting \(T=X^d\) in
\[
T^6-T^3-T^2+T-3=(T^2-T+1)(T^4+T^3-2T-3).
\]
Modulo 2, \(f\) becomes \(T^4+T^3+1\). This has no root in \(\mathbb F_2\), and it is not divisible by the only irreducible quadratic \(T^2+T+1\); hence it is irreducible. Thus \(f\) is irreducible over \(\mathbb Q\).

The standard cubic resolvent is
\[
R(Z)=Z^3+10Z-1.
\]
Its only possible rational roots are \(\pm1\), and neither is a root. Moreover
\[
\operatorname{disc}(f)=-4027,
\]
where 4027 is prime (trial division by the primes at most 61 suffices). The irreducible quartic with irreducible resolvent has group \(A_4\) or \(S_4\); the nonsquare discriminant selects \(S_4\).

Let \(L\) be its splitting field, with roots \(\alpha_1,\ldots,\alpha_4\). Then
\[
\operatorname{Gal}(L/\mathbb Q)=S_4,\qquad
\alpha_1\alpha_2\alpha_3\alpha_4=-3.
\]
Its maximal abelian subextension is the unique quadratic field
\[
K=\mathbb Q(\sqrt{-4027}).
\]

There is a short norm proof of irreducibility under every input power. If \(\beta^d=\alpha_i\) and \(t=[\mathbb Q(\beta):\mathbb Q(\alpha_i)]\), then \(t\le d\). Both \(\alpha_i\) and \(\beta\) are algebraic integers, and
\[
\operatorname N_{\mathbb Q(\beta)/\mathbb Q}(\beta)^d
=\operatorname N_{\mathbb Q(\alpha_i)/\mathbb Q}(\alpha_i)^t
=(-3)^t.
\]
Taking the 3-adic valuation of this equality gives \(d\mid t\). Hence \(t=d\), so \([\mathbb Q(\beta):\mathbb Q]=4d\). Therefore \(f(X^d)\) is irreducible.

For the cyclotomic factor, a root \(\xi\) has \(\xi^d\) primitive of order 6. Thus its order \(q\) satisfies \(q/\gcd(q,d)=6\), which is equivalent to \(q=6d/e\) with \(e\mid c\). All factors are distinct. In particular, \(\zeta_{6d}\) itself is a root, and the splitting field of the cyclotomic factor is exactly
\[
C_d=\mathbb Q(\zeta_{6d}).
\]

## 2. The base compositum and the two characters

Put
\[
E=L C_d.
\]
Since every abelian subextension of \(L/\mathbb Q\) lies in \(K\), one has
\[
L\cap C_d=
\begin{cases}
\mathbb Q,&4027\nmid d,\\
K,&4027\mid d.
\end{cases}
\]
Indeed, \(-4027\) is a fundamental discriminant of conductor 4027, so \(K\subset C_d\) exactly when \(4027\mid6d\), equivalently \(4027\mid d\).

Consequently
\[
\operatorname{Gal}(E/\mathbb Q)=B_d:=
\left\{(\sigma,h)\in S_4\times U_{6d}:
\operatorname{sgn}(\sigma)=\chi_{-4027}(h)
\ \text{if }4027\mid d\right\}.
\]
Its order is \(24\varphi(6d)/\eta_d\). The field \(C_d\) always contains \(\sqrt{-3}\), on which \(h\) acts through \(\chi_{-3}(h)\).

We shall determine the Kummer extension
\[
M=E(\beta_1,\ldots,\beta_4),\qquad \beta_i^d=\alpha_i.
\]
This is exactly the splitting field of the whole polynomial in the theorem.

## 3. Four independent valuation witnesses at the prime 3

The discriminant is prime to 3, so \(L/\mathbb Q\) is unramified at 3. Modulo 3,
\[
f(T)=T(T-1)(T^2+2T+2),
\]
and all factors are simple. Thus, at a prime of \(L\) over 3, exactly one root has valuation 1, while the other three roots have valuation 0. The value 1 follows either from the simple Hensel lift of zero or from the product \(-3\). Conjugating this prime under \(S_4\) gives, for each \(i\), a valuation \(v_i\) with
\[
v_i(\alpha_i)=1,\qquad v_i(\alpha_j)=0\quad(j\ne i),\qquad v_i(3)=1.
\]
In particular, for every prime \(\ell\), the four root classes are independent in \(L^\times/L^{\times\ell}\).

At a prime of \(E\) above any such valuation, the ramification index over \(L\) is
\[
e_3=\varphi(3^{v_3(6d)})=2\cdot3^{v_3(d)}.
\]
To see this, locally write the cyclotomic field as the compositum of the totally ramified \(3\)-power cyclotomic extension and an unramified extension generated by roots of unity of order prime to 3. Since \(L\) is unramified at 3, the totally ramified degree is unchanged by the compositum. In particular,
\[
v_2(e_3)=1.
\]
The corresponding valuations on \(E\) have value \(e_3\) on the singled-out root and zero on the others.

## 4. Odd-prime Kummer relations do not appear in E

We use the following elementary abelian-radical fact.

**Lemma.** Let \(F\) have characteristic zero, let \(\ell\) be an odd prime with \(\zeta_\ell\notin F\), and let \(A/F\) be an abelian Galois extension. If \(b\in F^\times\) is not an \(\ell\)-th power in \(F\), then it is not an \(\ell\)-th power in \(A\).

**Proof.** Here is a direct proof of the needed prime-exponent irreducibility. If \(X^\ell-b\) had a monic proper factor of degree \(1\le m<\ell\) and constant term \(c\in F\), its root product \(v=(-1)^m c\) would satisfy \(v^\ell=b^m\). Choosing integers \(u,t\) with \(um+t\ell=1\) would give \(b=(v^u b^t)^\ell\), impossible. Thus \(X^\ell-b\) is irreducible. If an \(\ell\)-th root \(\gamma\) lay in \(A\), the degree-\(\ell\) subextension \(F(\gamma)/F\) would be Galois because \(A/F\) is abelian. It would then contain \(\zeta_\ell\). But \([F(\zeta_\ell):F]\) divides both \(\ell\) and \(\ell-1\), so it is 1, a contradiction. ∎

Here \(E/L\) is abelian. No primitive odd-prime root of unity lies in \(L\): an abelian subfield of \(L\) has degree at most 2, and the sole quadratic field is \(K\ne\mathbb Q(\sqrt{-3})\). Therefore, for any odd prime \(\ell\), the valuation independence from §3 and this lemma show that the four classes remain independent in
\[
E^\times/E^{\times\ell}.
\]

The same gives independence for every power \(\ell^k\mid d\). For completeness, suppose
\[
\prod_i\alpha_i^{a_i}=\gamma^{\ell^k}
\]
and some \(a_i\) is not divisible by \(\ell^k\). Put \(t=\min_i v_\ell(a_i)<k\) after ignoring zero exponents. Dividing the powers gives
\[
\prod_i\alpha_i^{a_i/\ell^t}=\xi\gamma^{\ell^{k-t}},\qquad \xi\in\mu_{\ell^t}.
\]
Since \(\mu_{\ell^k}\subset E\) and \(t+1\le k\), the root of unity \(\xi\) is an \(\ell\)-th power in \(E\). This contradicts the independence modulo \(\ell\).

## 5. Exactly one quadratic relation, and no higher 2-primary relation

We first show that every quadratic extension of \(L\) contained in \(E\) is induced by a rational quadratic field. This is immediate if \(L\cap C_d=\mathbb Q\). If the intersection is \(K\), write
\[
H=\operatorname{Gal}(C_d/K)\subset\operatorname{Gal}(C_d/\mathbb Q).
\]
Since \(K\) is imaginary, complex conjugation has order 2 and lies outside \(H\). The abelian cyclotomic Galois group therefore splits as
\[
\operatorname{Gal}(C_d/\mathbb Q)=H\times\langle\text{complex conjugation}\rangle.
\]
Every quadratic character of \(H\) extends to a quadratic character of the full group. Thus in both cases any quadratic field over \(L\) inside \(E\) is \(L(\sqrt q)\) for some \(q\in\mathbb Q^\times\).

Suppose \(\prod_i\alpha_i^{c_i}\) is a square in \(E\), with \(c_i\in\{0,1\}\). The preceding paragraph implies that
\[
\frac{\prod_i\alpha_i^{c_i}}q
\]
is a square in \(L\) for some rational \(q\). At the four valuations from §3 this says
\[
c_i\equiv v_3(q)\pmod2\qquad\text{for every }i.
\]
Therefore all four \(c_i\) agree. Conversely, the all-ones vector gives the genuine relation
\[
\alpha_1\alpha_2\alpha_3\alpha_4=-3=(\sqrt{-3})^2\in E^{\times2}.
\]
Hence the quadratic relation space consists exactly of 0 and \((1,1,1,1)\).

Now let \(2^k\mid d\), \(k\ge1\), and suppose
\[
\prod_i\alpha_i^{a_i}\in E^{\times2^k}.
\]
The valuations on \(E\) from §3 give \(2^k\mid e_3a_i\), and \(v_2(e_3)=1\), so \(2^{k-1}\mid a_i\) for all \(i\). Modulo \(2^k\), write \(a_i=2^{k-1}c_i\), \(c_i\in\{0,1\}\). If
\[
\left(\prod_i\alpha_i^{c_i}\right)^{2^{k-1}}=\gamma^{2^k},
\]
then \(\prod_i\alpha_i^{c_i}/\gamma^2\in\mu_{2^{k-1}}\). Since \(\mu_{2^k}\subset E\), that root of unity is itself a square in \(E\). Thus the vector \((c_i)\) is a quadratic relation and is either zero or all ones.

Combining the odd-prime and 2-primary conclusions, the full relation module
\[
\left\{a\in(\mathbb Z/d\mathbb Z)^4:
\prod_i\alpha_i^{a_i}\in E^{\times d}\right\}
\]
is trivial for odd \(d\). For even \(d\), it has precisely two elements, 0 and
\[
(d/2,d/2,d/2,d/2).
\]
Kummer theory therefore gives
\[
\operatorname{Gal}(M/E)=
\begin{cases}
(\mathbb Z/d\mathbb Z)^4,&d\text{ odd},\\
\{e\in(\mathbb Z/d\mathbb Z)^4:\sum_i e_i\equiv0\pmod2\},&d\text{ even}.
\end{cases}
\]
Its order is \(d^4/\gcd(d,2)\).

## 6. The exact arithmetic group, including its extension structure

For even \(d\), choose the roots \(\beta_i\) so that
\[
(\beta_1\beta_2\beta_3\beta_4)^{d/2}=\sqrt{-3}.
\]
This is possible: the left side is one of the two square roots of \(-3\), and multiplying one \(\beta_i\) by \(\zeta_d\) changes its sign. For odd \(d\), choose the roots arbitrarily.

Every automorphism of \(M/\mathbb Q\) induces \((\sigma,h)\in B_d\) and has the form
\[
\beta_i\longmapsto\zeta_d^{e_{\sigma(i)}}\beta_{\sigma(i)},\qquad
\zeta_{6d}\longmapsto\zeta_{6d}^h.
\]
This gives a faithful embedding into
\[
V_d\rtimes(S_4\times U_{6d}),
\]
with the stated coordinate permutation and cyclotomic scalar action. When \(d\) is even, applying this automorphism to the chosen product identity gives exactly
\[
(-1)^{\sum_i e_i}=\chi_{-3}(h).
\]
The only other necessary condition is the already identified compatibility on \(L\cap C_d\): the sign character equals \(\chi_{-4027}\) when \(4027\mid d\). On the residual roots, written as \((i,j)\leftrightarrow\beta_i\zeta_d^j\), the action is \((i,j)\mapsto(\sigma(i),hj+e_{\sigma(i)})\). On the cyclotomic roots \(\zeta_{6d}^r\), where \(r\equiv1,5\pmod6\), it is \(r\mapsto hr\pmod{6d}\). These formulas specify the full permutation action on all \(6d\) roots.

Thus the image lies in \(G_d\). The latter has order
\[
|B_d|\frac{d^4}{\gcd(d,2)}=[E:\mathbb Q][M:E]=[M:\mathbb Q].
\]
The faithful image must therefore be all of \(G_d\). This identifies the whole extension, not merely its Kummer kernel or its order, and finishes the proof.

## 7. The quartic-derived residual by itself

The same argument also gives the exact group of \(f(X^d)\) without its cyclotomic companion. Put \(U_d=(\mathbb Z/d\mathbb Z)^\times\), with \(U_1\) trivial. Its splitting group is
\[
G_d^{\mathrm{res}}=\left\{(e,\sigma,h)\in
(\mathbb Z/d\mathbb Z)^4\rtimes(S_4\times U_d):
\begin{array}{ll}
\operatorname{sgn}(\sigma)=\chi_{-4027}(h),&4027\mid d,\\
(-1)^{\sum_i e_i}=\chi_{-3}(h),&6\mid d
\end{array}\right\}.
\]
Again each condition is omitted unless its hypothesis holds. Its order is
\[
|G_d^{\mathrm{res}}|=
\frac{24\varphi(d)d^4}{\eta_d\epsilon_d},\qquad
\epsilon_d=\begin{cases}2,&6\mid d,\\1,&6\nmid d.\end{cases}
\]
The action on the \(4d\) roots is the residual action specified in §6.

Here the base field is \(E_0=L\mathbb Q(\zeta_d)\). The only modifications to §§2–6 are these. If \(3\nmid d\), then \(E_0\) is unramified at 3, so the four valuation witnesses already make all prime-power root classes independent; for the odd primes dividing a ramification index, the abelian-radical argument remains available. In particular the 2-primary part is full. If \(3\mid d\), then \(\sqrt{-3}\in E_0\) and the local 3-adic ramification index is \(2\cdot3^{v_3(d)-1}\), still of 2-adic valuation one. The same quadratic descent and higher-2 argument give precisely the order-two diagonal relation when \(d\) is even. Thus the parity condition occurs exactly at \(6\mid d\). The discriminant-field compatibility is unchanged.

For clarity, when \(3\nmid d\), \(\sqrt{-3}\notin E_0\): its quadratic field is ramified at 3, whereas both components of \(E_0\) are unramified there. For even \(d\) the residual splitting field itself then acquires \(\sqrt{-3}\) through \((\prod_i\beta_i)^{d/2}\); its automorphism character is the unrestricted parity \((-1)^{\sum_i e_i}\), rather than a constraint on a cyclotomic character already present in the base.

## Sources and verification

- H. W. Lenstra, [*Galois Groups of Radical Extensions*](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf), Theorem 1.1, for the finite Kummer pairing.
- J. S. Milne, [*Algebraic Number Theory*, version 3.08](https://www.jmilne.org/math/CourseNotes/ANTc.pdf), §6, especially Proposition 6.2, and §7, for cyclotomic and local ramification.
- Keith Conrad, [*Galois groups of cubics and quartics (not in characteristic 2)*](https://kconrad.math.uconn.edu/blurbs/galoistheory/cubicquartic.pdf), Theorem 3.6, for the quartic-resolvent criterion.

The companion `scripts/family_groups/sparse/verify_necklace_level_three.py` checks the exact base factorization, the prime discriminant, the resolvent, the cyclotomic identities and the character constraints. Finite power checks are diagnostics; the norm and Kummer arguments prove the conclusions for every positive \(d\). The [prime-norm theorem](arithmetic-kummer-methods.html#prime-norm-theorem) gives the corresponding general construction.
