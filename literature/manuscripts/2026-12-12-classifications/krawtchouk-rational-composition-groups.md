# Krawtchouk under rational composition

<span id="krawtchouk-rational-composition-groups-theorem"></span>

## Polynomial and parameters

Let \(k\) be a field of characteristic zero. Take \(p,N\) algebraically independent over \(k\). Write \(\mathbf t\) for the tuple of all independent parameters.

Use the rising factorial \((u)_j=\prod_{i=0}^{j-1}(u+i)\) and put \(D_j(u)=(u+j)_{n-j}\).

The cutoff \(N\) is a continuation parameter. Put \(A=-N\) and \(z=1/p\). Multiplication by the parameter unit \((-N)_n\) gives
\[
\begin{aligned}
F_n(Y)&=(-N)_n K_n(Y;p,N)\\
&=\sum_{j=0}^n\binom nj D_j(A)Y^{\underline j}z^j,
\end{aligned}
\]
where \(Y^{\underline j}=\prod_{i=0}^{j-1}(Y-i)\).

## The composition and its groups

Take any fixed \(G=U/V\in k(X)\) of degree \(e\ge1\), with \(\gcd(U,V)=1\), independent of \(\mathbf t\). The substitution is in the polynomial coordinate \(Y=x\). For each admissible \(n\ge1\),
\[
V(X)^n F_n(G(X))
\]
is irreducible of degree \(ne\) over both \(k(\mathbf t)\) and \(\bar k(\mathbf t)\). The index-zero polynomial is a unit.

Let \(H_{\rm ar}\) and \(H\) be the arithmetic and geometric groups of \(U(X)-YV(X)\) over \(k(Y)\) and \(\bar k(Y)\). Let \(K\) be the exact constant field of its arithmetic splitting field. Then the composition has groups
\[
\begin{aligned}
\mathcal G_{\rm geom}&=H^n\rtimes S_n,\\
\mathcal G_{\rm ar}&=J_n\rtimes S_n,\\
J_n&=\{(h_i)\in H_{\rm ar}^n:h_1|_K=\cdots=h_n|_K\}.
\end{aligned}
\]
The inverse images of individual roots of \(F_n\) form \(n\) blocks of size \(e\). The exact constant field is \(K\). For the original polynomial, \(G=X\) and both groups are \(S_n\).

For \(n\ge2\) the same conclusions hold after any [dominant monomial substitution](newton-pencil-composition-groups.html#torus-inertia) of \(p,N\). In degree one, a monomial substitution can change the group or the factorization, as detailed [below](#linear-pullback).

## Proof

The two coordinates \(A,z\) are independent and recover \(N=-A\), \(p=1/z\). The signs in \((-n)_j\) and \((-Y)_j\) cancel. This is [the first Newton pencil](newton-pencil-composition-groups.html#pencils) with \(a_i=-i\), \(c_i=i\) and \(\lambda_j=\binom nj\), proving the fixed rational composition theorem.

For \(n\ge2\) the divisors \(A=-1,\ldots,1-n\) lie inside the parameter torus. Use the [additional line \(A=-nz\)](newton-pencil-composition-groups.html#first-grid-point) to replace \(A=0\). The nongrid evaluation divisors have positive degree in both parameters, and a base transposition occurs near \(A=1-n\) with \(z\) small and nonzero. Hence the [inertia criterion](newton-pencil-composition-groups.html#torus-inertia) applies in the original coordinates \(p,N\).

The same inertia argument allows any nonconstant rational change of \(p\) alone, since all the required divisors dominate the \(z\)-line. More generally, [separate rational changes](newton-pencil-composition-groups.html#separate-rational-changes) of \(p\) and \(N\) always preserve \(S_n\) for the original polynomial \(G=X\).

## The degree-one monomial pullback {#linear-pullback}

The base root is \(pN\). After a dominant monomial change, write \(pN=\eta W^r\), where \(\eta\in k^\times\), \(r\ge1\) is the positive gcd of the exponents, and \(W\) is a monomial with primitive exponent vector. This vector extends to an integral basis of the exponent lattice. Consequently the other variables give a purely transcendental extension of \(k(W)\). We must determine the group and the factors of
\[
U(X)-\eta W^r V(X).
\]
For example, \(p=u^2,\ N=v^2,\ G=X^2\) produces the two factors \(X-uv\) and \(X+uv\).

**Irreducibility.** The polynomial is primitive in both directions. Indeed \(U,V\) are coprime, and a common factor in \(k[W]\) of all coefficients in \(X\) would give a value at which \(U\) and \(V\) become proportional. By Gauss's lemma irreducibility over \(k(W)\) is equivalent to irreducibility of \(W^r-G(X)/\eta\) over \(k(X)\). By the [Vahlen–Capelli criterion, as stated by Jones and Phillips in Theorem 2.2](https://doi.org/10.1017/S0004972717000648), this holds exactly when
\[
\begin{aligned}
G/\eta&\notin k(X)^\ell &&\text{for every prime }\ell\mid r,\\
G/\eta&\notin -4k(X)^4 &&\text{if }4\mid r.
\end{aligned}
\]

Here is a short proof of the criterion for any nonzero \(a\) in a characteristic-zero field \(F\), applied here to \(a=G/\eta\). If \(a=b^\ell\) with \(\ell\mid r\) prime, the difference of powers factors. If \(a=-4b^4\) and \(4\mid r\), put \(D=W^{r/4}\) and use
\[
D^4+4b^4=(D^2+2b^2)^2-(2bD)^2.
\]

For sufficiency use induction on \(r\), the case \(r=1\) being immediate. If an odd prime \(\ell\) divides \(r\), take \(\alpha^{r/\ell}=a\). By induction \([F(\alpha):F]=r/\ell\). A prime-degree binomial \(W^\ell-\alpha\) reducible over \(F(\alpha)\) has a root of some degree \(d<\ell\). Taking norms gives \(\alpha^d\) an \(\ell\)-th power, hence so is \(\alpha\) since \(\gcd(d,\ell)=1\). Taking norms again would make \(\pm a\) an \(\ell\)-th power in \(F\), impossible for odd \(\ell\). Thus adjoining the final root multiplies the degree by \(\ell\).

It remains to treat \(r\) a power of two, with \(r=2\) immediate. For \(r\ge4\) put \(\alpha=\sqrt a\), so \(L=F(\alpha)\) is quadratic. If \(\alpha=(u+v\alpha)^2\) with \(u,v\in F\), then \(2uv=1\) and \(u^2+av^2=0\), forcing \(a=-4u^4\). Nor can \(\alpha=-4w^4\) in \(L\), since then
\[
-a=16N_{L/F}(w)^4.
\]
This puts a square root of \(-1\) in \(L\) and makes \(-4w^4\) a square there. The induction therefore applies to \(W^{r/2}-\alpha\) over \(L\), giving total degree \(r\).

**The group.** Let \(M\) be the splitting field of \(U(X)-YV(X)\) over \(k(Y)\). In \(\bar k M\), choose the largest divisor \(s\) of \(r\) for which \(Y/\eta\) has an \(s\)-th root \(w\).

One can obtain \(s\) directly from the map inertia. Let \(N_0\lhd H\) be generated normally by the inertia groups over all finite nonzero branch values. Then
\[
s=\gcd(r,[H:N_0]).
\]
Indeed, the fixed field of \(N_0\) gives a cover of degree \(m=[H:N_0]\) branched at most over \(0,\infty\). Riemann–Hurwitz shows that its genus is zero and there is a unique point above each end, since the total ramification contribution is at most \(2m-2\). Choosing those points as zero and infinity of a parameter writes the map as its \(m\)-th power up to a scalar. Conversely any root of \(Y/\eta\) inside \(\bar k M\) defines a subcover unramified away from \(0,\infty\), and lies in this fixed field.

Choose a finite Galois extension \(E/k\) containing \(K\), the \(r\)-th roots of unity and the finitely many constants needed to express \(w\) in \(ME\). Embed the fields compatibly with \(Y=\eta W^r\) and \(w=W^{r/s}\). Put
\[
\begin{aligned}
\Gamma&=\operatorname{Gal}(K/k),\\
D&=H_{\rm ar}\times_{\Gamma}\operatorname{Gal}(E/k),\\
D_w&=\{(h,\tau)\in D:(h,\tau)w=w\}.
\end{aligned}
\]
The arithmetic permutation group on the \(e\) roots is the projection of \(D_w\) to \(H_{\rm ar}\). The geometric group is the subgroup of \(H\) fixing \(w\) when constants are fixed. The exact constant field is
\[
E^{\{\tau:(1,\tau)\in D_w\}}.
\]
In reducible cases the orbits of the indicated arithmetic action give precisely the irreducible factors by taking the monic root product of each orbit.

To verify the formulas, \(E(W)/E(Y)\) is cyclic of degree \(r\). Its subfields have the form \(E(W^{r/d})\) for \(d\mid r\), so
\[
\begin{aligned}
ME\cap E(W)&=E(w),\\
ME\cap k(W)&=k(w).
\end{aligned}
\]
The first equality follows from maximality of \(s\), also over \(\bar k\). The second follows by taking the intersection of \(E(w)\) with \(k(W)\), since every \(k\)-automorphism of \(E\) can fix \(W\). Every intermediate field of \(E(Y)/k(Y)\) is obtained by extending constants. Hence \(M\cap E(Y)=K(Y)\), since the exact constants of \(M\) are \(K\). This gives \(D=\operatorname{Gal}(ME/k(Y))\). Restriction identifies \(\operatorname{Gal}(ME(W)/k(W))\) with \(D_w\). Over \(E(W)\) its order is \(|H|/s\), unchanged after extending constants to \(\bar k\). Hence \(ME(W)\) has exact constants \(E\). Passing to the splitting field \(M k(W)\) fixes the kernel of the projection to \(H_{\rm ar}\), giving the asserted action and constants.

As an arithmetic example, take \(k=\mathbb Q\), \(G=X^2\), \(p=2u^2\) and \(N=v^2\). The polynomial \(X^2-2(uv)^2\) is irreducible over \(\mathbb Q(u,v)\). Its arithmetic group is \(C_2\), its geometric group is trivial and its exact constant field is \(\mathbb Q(\sqrt 2)\).

## Sources and related results

The normalization follows [Koekoek–Swarttouw, report 98-17, equation (1.10.1)](https://tudelft.roelofkoekoek.nl/documents/as98.pdf#page=48). See also [DLMF 18.20.6](https://dlmf.nist.gov/18.20.E6). The [earlier proof of composition irreducibility](denominator-reversal-hypergeometric-rational-compositions.html) uses denominator reversal.

The case of a fixed integer cutoff uses the [separate Krawtchouk argument](krawtchouk-meixner-rational-parameter-powers.html).
