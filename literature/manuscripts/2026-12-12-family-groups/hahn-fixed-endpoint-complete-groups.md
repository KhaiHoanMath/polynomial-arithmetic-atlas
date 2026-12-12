# Hahn polynomials at eighteen ordered endpoint shapes: complete groups under every input power

<span id="hahn-fixed-endpoint-complete-groups-theorem"></span>

## Whole-family theorem

Let \(N\) be transcendental over \(\mathbb Q\). For a positive integer \(n\), put

\[
Q_n(X;a,b,N)
={}_3F_2\!\left(\begin{matrix}-n,n+a+b+1,-X\\a+1,-N\end{matrix};1\right).
\]

Fix

\[
(a,b)\in\{(j,0),(0,j):1\le j\le9\},
\qquad n,d\ge1.
\]

Then the entire displayed family has the following exact groups:

\[
\boxed{\operatorname{Gal}\bigl(Q_n(X^d;a,b,N)/\mathbf C(N)\bigr)
=(C_d)^n\rtimes S_n=C_d\wr S_n,}
\tag{1}
\]

and

\[
\boxed{\operatorname{Gal}\bigl(Q_n(X^d;a,b,N)/\mathbf Q(N)\bigr)
=(C_d)^n\rtimes
\bigl(S_n\times(\mathbf Z/d\mathbf Z)^\times\bigr).}
\tag{2}
\]

Here \(S_n\) permutes the \(n\) cyclic coordinates, and a unit modulo \(d\) acts on every cyclic coordinate by the same multiplication. The constant field of the arithmetic splitting field is exactly \(\mathbb Q(\zeta_d)\). The conventions include \(d=1\) and \(n=1\). Both groups are transitive, so every displayed polynomial is irreducible over both indicated fields.

There are nine endpoint parameters \(j\) and eighteen ordered shapes \((j,0),(0,j)\). The degree is \(nd\); the degree-zero convention is \(Q_0=1\). The shape parameters are fixed as displayed, while \(N\) remains transcendental.

The proof establishes Hahn transitivity and the full symmetric base group independently. It proves the unbounded range \(n\ge1024\) and exhausts the smaller range with explicit exact certificates. Each finite-field factor is supplied and verified by a separate Python-standard-library replay; polynomial factorization software is not a required verifier dependency.

The resultant argument follows the Atlas's direct Jacobi-edge method. Its local and real estimates are derived in Section 2. The antecedent resultant work of Deng and Nguyen-Dang is identified in the references; their main irreducibility theorems are not used as assumptions here.

## 1. Polynomial normalization, the split fiber, and the limit

Write \(X^{\underline j}\) for the falling factorial \(X(X-1)\cdots(X-j+1)\). Define the monic polynomial

\[
H_n^{(a,b)}(X,N)=
\frac{(a+1)_n(-N)_n}{(n+a+b+1)_n}Q_n(X;a,b,N).
\]

Expanding the terminating hypergeometric sum gives the polynomial identity

\[
H_n^{(a,b)}(X,N)=
\frac1{(n+a+b+1)_n}
\sum_{j=0}^{n}\binom nj(n+a+b+1)_j
(a+j+1)_{n-j}(-N+j)_{n-j}X^{\underline j}.
\tag{3}
\]

Thus \(H\) belongs to \(\mathbb Q[N,X]\), is monic of degree \(n\) in \(X\), and has total degree at most \(n\). Its constant coefficient is

\[
H_n^{(a,b)}(0,N)
=\frac{(a+1)_n(-N)_n}{(n+a+b+1)_n}.
\tag{4}
\]

At \(N=n-1\), every summand in (3) except \(j=n\) vanishes. Consequently

\[
H_n^{(a,b)}(X,n-1)=X(X-1)\cdots(X-n+1).
\tag{5}
\]

This is a simple rational split fiber for every listed \(a,b\) and \(n\).

Let \(L\) be the splitting field over \(\mathbb Q(N)\), and set \(t=N-n+1\). Hensel lifting of the \(n\) distinct rational roots in (5) embeds \(L\) into \(\mathbb Q((t))\); in fact all its roots lie in \(\mathbb Q[[t]]\). The only elements of \(\mathbb Q((t))\) algebraic over \(\mathbb Q\) are rational: an algebraic nonzero element has \(t\)-valuation zero, and after subtracting its rational constant term the same fact rules out positive valuation. Hence

\[
L\cap\overline{\mathbf Q}=\mathbf Q.
\tag{6}
\]

In characteristic zero this regularity implies that the arithmetic and geometric groups of the base polynomial \(H_n\) are identical.

For \(T=1/N\), set

\[
\mathcal H_n(Z,T)=T^nH_n^{(a,b)}(Z/T,1/T)\in\mathbf Q[T,Z].
\]

It is monic in \(Z\), and its fiber at \(T=0\) is

\[
\mathcal H_n(Z,0)=
\frac{(-1)^n n!}{(n+a+b+1)_n}P_n^{(a,b)}(1-2Z).
\tag{7}
\]

This follows term by term from (3), or directly from the terminating sum. All roots of this Jacobi polynomial are simple for \(a,b\ge0\), by orthogonality. Its arithmetic splitting group therefore embeds in the generic Hahn group: at the \(T\)-adic place the splitting extension is unramified and its residue group is the splitting group of (7). In particular every permutation supplied by that Jacobi group occurs in the generic Hahn group.

If the Jacobi polynomial in (7) is irreducible over \(\mathbb Q\), then \(H_n\) is irreducible over \(\mathbb Q(N)\): a monic factorization over \(\mathbb Q(T)\) would have monic factors in \(\mathbb Q[T,Z]\) and would specialize to a nontrivial monic factorization at \(T=0\). Equation (6) then proves geometric transitivity as well.

The endpoint interchange is

\[
H_n^{(0,a)}(X,N)=(-1)^nH_n^{(a,0)}(N-X,N).
\tag{8}
\]

For example, this follows for every integer \(N\ge n\) from reflection of the positive Hahn orthogonality measure, and thus identically because both sides have polynomial coefficients in \(N\). We may therefore prove the base-group claim for \((a,0)\). The power conclusion will subsequently be proved separately from (4)–(5), so no claim that reflection commutes with \(X\mapsto X^d\) is needed.

## 2. An independent Jacobi irreducibility argument

We prove that, for \(1\le a\le9\), \(P_n^{(a,0)}\) is irreducible over \(\mathbb Q\) for every \(n\ge1\) except \((a,n)=(6,2)\). This is an input to the Hahn proof, not an unverified catalogue assumption.

### 2.1. The exact root identity

Put

\[
f_n(x)=P_n^{(a,0)}(x),\quad
J_n(X)=f_n(2X+1),\quad
I(h)=\int_{-1}^{0}h(t)(-t)^a\,dt,
\]

and define

\[
V_n(X)=I_t\!\left(\frac{J_n(X)-J_n(t)}{X-t}\right).
\]

The coefficients and moments are

\[
J_n(X)=\sum_{j=0}^{n}
\binom{n+a}{n-j}\binom{n+a+j}{j}X^j,
\qquad I(t^j)=\frac{(-1)^j}{j+a+1}.
\tag{9}
\]

The polynomial \(J_n\) is integral and primitive, since \(J_n(-1)=(-1)^n\).

The shifted Rodrigues formula is

\[
X^aJ_n(X)=\frac1{n!}\frac{d^n}{dX^n}
\left(X^{n+a}(X+1)^n\right).
\]

Integration by parts gives \(I(J_nq)=0\) when \(\deg q<n\). In particular all its \(n\) roots are simple and lie in \((-1,0)\): otherwise multiplying by the product of the sign-change factors on this interval would contradict orthogonality and positivity of the weight.

Writing \(\gamma_n=\operatorname{lc}J_n\) and \(h_n=I(J_n^2)\), the same identity gives

\[
\gamma_n=\binom{2n+a}{n},\qquad
h_n=\frac1{2n+a+1}.
\]

Coefficient comparison in (9) yields

\[
(2n+a)X(X+1)J_n'(X)
=n((2n+a)X+n)J_n(X)-n(n+a)J_{n-1}(X).
\tag{10}
\]

For a root \(z\) of \(J_n\), the quotient \(q_z(t)=J_n(t)/(t-z)\) has leading coefficient \(\gamma_n\). Orthogonality gives

\[
I(q_zJ_{n-1})=\frac{\gamma_n}{\gamma_{n-1}}h_{n-1}
=J_{n-1}(z)V_n(z).
\]

The coefficient on the left is \((2n+a)/(n(n+a))\). Combining this with (10) proves the exact identity

\[
z(z+1)J_n'(z)V_n(z)=-1.
\tag{11}
\]

All quantities here are rational polynomial identities, so (11) holds at roots over every completion of \(\mathbb Q\).

### 2.2. A projective valuation bound

Fix a prime \(p\) and normalize \(v_p(p)=1\). For distinct roots \(z,w\) define

\[
\Delta_p(z,w)=v_p(z-w)-\min(v_p(z),0)-\min(v_p(w),0).
\]

This quantity is nonnegative and invariant under inversion. Put

\[
S=2n+a+1,\qquad L_p=\lfloor\log_p S\rfloor.
\]

For every primitive polynomial \(U\) over \(\mathbb Z_p\), multiplicativity of the Gauss norm gives

\[
v_p(\operatorname{lc}U)
=-\sum_{U(w)=0}\min(v_p(w),0).
\tag{12}
\]

If \(z\) is integral, (12) says its complete distance row equals \(v_p(J_n^{\prime}(z))\). Every coefficient of \(V_n\) is an integral linear combination of moments with indices at most \(n\)−1, so \(v_p(V_n(z))\ge-L_p\). Identity (11), together with \(v_p(z(z+1))\ge0\), gives

\[
\sum_{w\ne z}\Delta_p(z,w)\le L_p.
\tag{13}
\]

For a nonintegral root \(z\), put \(b=z^{-1}\) and \(r=v_p(b)>0\). The polynomial \(q(t)=J_n(t)/(1-bt)\) has integral coefficients in the valuation ring containing b; this follows by coefficient recurrence from \(J_n=(1-bt)q\). Orthogonality gives \(I(t^jq)=bI(t^{j+1}q)\) for \(0\le j<n\), and hence \(I(q)=b^nI(t^nq)\).

Let

\[
\widehat J(X)=X^nJ_n(1/X),\qquad
\widehat V(X)=X^{n-1}V_n(1/X).
\]

Then

\[
\widehat V(b)=-b^{2n}I(t^nq),
\qquad
(1+b)\widehat J'(b)\widehat V(b)=b^{2n-1}.
\]

The needed moments have indices at most \(2n-1\), so \(v_p(\widehat V(b))\ge2nr-L_p\). Therefore \(v_p(\widehat J^{\prime}(b))\le L_p-r\le L_p\). Applying (12) to the primitive reversed polynomial proves (13) for nonintegral roots also.

For a primitive integral factorization \(J_n=FG\), (12) furthermore gives

\[
v_p(\operatorname{Res}(F,G))
=\sum_{F(z)=0}\sum_{G(w)=0}\Delta_p(z,w).
\]

If \(\deg F=d\), nonnegativity and (13) prove

\[
v_p(\operatorname{Res}(F,G))\le dL_p.
\tag{14}
\]

### 2.3. Exactly which large primes must be retained

Write \(n=2m+\delta\), \(\delta\in\{0,1\}\), and put \(M=m+a\). We use \(n\ge2\), so \(m\ge1\). Define \(s=\lfloor(a-\delta)/2\rfloor\) and the integer polynomial

\[
U_{a,\delta}(n)=
\sum_{i=0}^{s}(-1)^i\binom a{\delta+2i}
\prod_{v=0}^{i-1}(n-\delta-2v)
\prod_{v=0}^{s-i-1}(n+\delta+2i+2+2v).
\tag{15}
\]

The coefficient extraction

\[
2^nf_n(0)=[t^n](1+t)^a(1-t^2)^n
\]

gives

\[
2^nf_n(0)=(-1)^m\binom nm
\frac{U_{a,\delta}(n)}
{\prod_{v=1}^{s}(n+\delta+2v)}.
\tag{16}
\]

Set \(b_m=4^{-m}\binom{2m}{m}\) and write \(|f_n(0)|=b_m A/D\), with \(A,D\) positive coprime integers. The chosen central value is nonzero in every case used below.

Let \(p>M\). Then \(p>a\), \(p>m\), \(n+a<2p\), and \(p^2>S\). The last assertion follows already from

\[
(m+a+1)^2>4m+a+3\ge S
\]

for \(m,a\ge1\). All denominators in the central ratios from (16) are products of powers of two and numbers \(m+v\le m+a\), so they are \(p\)-units.

Suppose \(p\) does not divide \(U=U_{a,\delta}(n)\). If \(\delta=0\), (16) shows \(v_p(f_n(0))\in\{0,1\}\). If \(\delta=1\), the ratio to \(b_m\) has an additional factor \(n\). Such a \(p\) can divide \(n\) only when \(n=p\); in that case \(b_m\) is a unit. Thus again

\[
v_p(f_n(0))\le1.
\tag{17}
\]

The leading coefficient \(2^{-n}\binom{2n+a}{n}\) has valuation at most one by the one-digit binomial-carry formula; no \(p^2\) is present. The endpoint values \(f_n(-1)=(-1)^n\) and \(f_n(1)=\binom{n+a}{a}\) likewise have valuations at most one.

If \(p\le n\), write \(n=p+j\). We have \(j+a<p\), and Lucas reduction in the binomial expansion gives

\[
\overline f_n(x)=x^p\overline f_j(x).
\tag{18}
\]

The residual polynomial has degree less than \(p\) and unit endpoint values. Its Jacobi differential equation

\[
(1-x^2)y''+\{-a-(a+2)x\}y'+j(j+a+1)y=0
\]

makes every nonendpoint multiple root impossible: a multiplicity \(2\le t<p\) would leave the nonzero lowest-order coefficient \(t(t-1)(1-x^2)\) from \(y^{\prime\prime}\). Thus every nonzero finite residual root is simple. If \(p>n\), the same differential-equation argument applies directly to the reduction of \(f_n\), which has degree less than \(p\); only the endpoints and infinity need separate treatment.

For any primitive \(\mathbb Z_p\)-polynomial \(U_0\) with nonzero constant term, (12) gives

\[
v_p(U_0(0))=\sum_{U_0(z)=0}\max(v_p(z),0),
\qquad
v_p(\operatorname{lc}U_0)
=-\sum_{U_0(z)=0}\min(v_p(z),0).
\]

Each sum is an integer for each rational factor. Therefore a total valuation at most one prevents two primitive rational factors from both containing roots in the same zero residue class or infinity residue class. The same assertion after translation excludes sharing an endpoint residue class when its endpoint valuation is at most one. All remaining finite residue classes are simple by the differential equation. It follows that every cross distance between two rational factors is zero.

The affine change \(x=2X+1\) belongs to \(\operatorname{GL}_2(\mathbb Z_p)\), because \(p\) is odd; it preserves the projective distances. Consequently

\[
p>M,\quad p\nmid U_{a,\delta}(n)
\quad\Longrightarrow\quad
v_p(\operatorname{Res}(F,G))=0.
\tag{19}
\]

Define

\[
Z_M=\prod_{p\le M}p^{\lfloor\log_p S\rfloor},\qquad
W=\prod_{\substack{p>M\\p\mid U_{a,\delta}(n)}}p.
\]

By (14), (19), and \(L_p\le1\) for \(p>M\),

\[
|\operatorname{Res}(F,G)|^{1/d}\le Z_MW.
\tag{20}
\]

Notice that this argument includes roots at infinity and all endpoint residue classes; it does not assume every root is \(p\)-integral.

### 2.4. The real lower estimate

Let f have \(n\) distinct roots in \((-1,1)\), suppose \(J(X)=f(2X+1)\) is primitive integral, and suppose \(|f^{\prime}(\alpha)|>\gamma\) at every root. If \(J=FG\) is a primitive integral factorization with \(d=\deg F\le\deg G=e\), choose the leading coefficient \(u\) of F positive and denote its roots by \(t_1,\ldots,t_d\in(-1,0)\).

Since \(F(0)\) and \(F(-1)\) are nonzero integers,

\[
u^2=\frac{|F(0)F(-1)|}{\prod_i(-t_i)(1+t_i)}
\ge4^d.
\tag{21}
\]

The monic Chebyshev polynomial of degree \(j\ge1\) on \([-1,0]\) has uniform norm \(2^{1-2j}\). Replace the columns of the Vandermonde determinant by these monic polynomials and use Hadamard's inequality. This gives

\[
V_F=\prod_{i<j}(t_i-t_j)^2
\le d^d2^{-2(d-1)^2}.
\tag{22}
\]

The derivative-resultant identity is

\[
|\operatorname{Res}(F,G)|
=\frac{u^{e-d}}{V_F}\prod_i|J'(t_i)|.
\]

Because \(|J^{\prime}(t_i)|>2\gamma\), (21)–(22) imply

\[
|\operatorname{Res}(F,G)|^{1/d}
>\frac{2^{n-3}\gamma}{d}.
\tag{23}
\]

For our Jacobi polynomial put \(\lambda=n(n+a+1)\) and

\[
E(x)=(1-x^2)f_n'(x)^2+\lambda f_n(x)^2.
\]

The Jacobi differential equation gives \(E^{\prime}(x)=2(a+(a+1)x)f_n^{\prime}(x)^2\). Its minimum occurs at \(x_0=-a/(a+1)\). On \([x_0,0]\),

\[
0\le E'/E\le \frac{2(a+(a+1)x)}{1-x^2}.
\]

The integral of the right side is \(-2\log c_a\), where

\[
c_a=\frac{(a+1)^{a+1}}{(2a+1)^{a+1/2}}.
\]

Thus \(E(x_0)\ge c_a^2\lambda f_n(0)^2\). The elementary central-binomial inequality \(b_m\ge1/(2\sqrt m)\) follows by induction. Since \(\sqrt\lambda>2m\), every derivative at a root satisfies

\[
|f_n'(\alpha)|>\gamma:=c_a\sqrt m\,A/D.
\tag{24}
\]

A nontrivial factorization has \(d\le m\). Combining (20), (23), and (24) proves the following entirely rational criterion:

\[
\boxed{
(a+1)^{2a+2}4^nA^2
>64(2a+1)^{2a+1}mD^2Z_M^2W^2
\quad\Longrightarrow\quad f_n\text{ irreducible}.
}
\tag{25}
\]

### 2.5. A uniform infinite range for all nine endpoint parameters

Here are the exact numerator polynomials from (15):

| \(a\) | \(U_{a,0}(n)\) | \(U_{a,1}(n)\) |
|---|---|---|
| \(1\) | \(1\) | \(1\) |
| \(2\) | \(2\) | \(2\) |
| \(3\) | \(-2(n-1)\) | \(2(n+5)\) |
| \(4\) | \(-4(n^2+5n-2)\) | \(16\) |
| \(5\) | \(-4(n^2+11n-2)\) | \(-4(n^2+n-32)\) |
| \(6\) | \(-24(3n^2+21n-2)\) | \(-8(n^2+7n-26)\) |
| \(7\) | \(8(n^3-2n^2-117n+6)\) | \(-8(n^3+26n^2+107n-302)\) |
| \(8\) | \(16(n^4+18n^3-13n^2-846n+24)\) | \(-256(n^2+9n-16)\) |
| \(9\) | \(16(n^4+38n^3+167n^2-1526n+24)\) | \(16(n^4+2n^3-373n^2-2534n+3984)\) |

After removal of their nonzero scalar constants, all listed polynomials have positive coefficients in \(n-32\). They therefore do not vanish for \(n\ge32\). Identity (15) also supplies an independent exact derivation of every entry.

Put \(E_0=|U_{a,\delta}(n)|\). Formula (16) gives

\[
\frac{|f_n(0)|}{b_mE_0}
=
\begin{cases}
[2^s\prod_{v=1}^{s}(m+v)]^{-1},&\delta=0,\\[1mm]
n[2^{s+1}\prod_{v=1}^{s+1}(m+v)]^{-1},&\delta=1.
\end{cases}
\tag{26}
\]

For \(m\ge1\), \(\prod_{v=1}^{h}(m+v)\le(h+1)!m^h\). Also \(c_a>1/150\) for every \(1\le a\le9\); this is the finite set of exact integer inequalities

\[
150^2(a+1)^{2a+2}>(2a+1)^{2a+1}.
\]

Since \(s\le4\) and \(n\ge2m\), (24)–(26) give the uniform bound

\[
\frac{\gamma}{E_0}>
\frac1{1728000\,m^{7/2}}.
\tag{27}
\]

We use Hanson's classical inequality \(\operatorname{lcm}(1,\ldots,r)<3^r\). If \(M\ge9\) and \(S\le5M\), then

\[
Z_M\le
\operatorname{lcm}(1,\ldots,M)
\operatorname{lcm}(1,\ldots,\lfloor\sqrt S\rfloor)
<3^{M+\sqrt S}.
\tag{28}
\]

For completeness, for \(p\le M\) write \(\ell=\lfloor\log_p M\rfloor\), \(k=\lfloor\log_p S\rfloor\). Because \(M\ge9\) we have \(p^\ell\ge5\). Then \(S<5p^{\ell+1}\le p^{2\ell+1}\), so \(k\le2\ell\) and \(k\le\ell+\lfloor k/2\rfloor\), proving the primewise divisibility in (28).

For \(n=2m+\delta\) and \(a\le9\) we have \(M\le m+9\) and \(S\le4(m+3)\). Also \(W\le E_0\). Therefore (20), (23), and (27) are incompatible whenever

\[
m\log(4/3)>
(9+2\sqrt{m+3})\log3+
\log(13824000\,m^{9/2}).
\tag{29}
\]

At \(m=512\), use \(\sqrt{515}<23\), \(\log3<11/10\), \(\log(4/3)>2/7\), and

\[
13824000\cdot512^4\cdot23<(8/3)^{46}<e^{46}.
\]

The right side of (29) is less than \(55\cdot11/10+46=106.5\), whereas its left side exceeds \(1024/7>146\). Every term on the right divided by \(m\) decreases for \(m\ge512\): \(\sqrt{m+3}/m\) decreases, and

\[
\frac{d}{dm}\frac{\log(Cm^{9/2})}{m}
=\frac{9/2-\log C-(9/2)\log m}{m^2}<0
\]

with \(C=13824000\). Thus (29) holds for all \(m\ge512\). This proves the required Jacobi irreducibility for every \(n\ge1024\) and all nine endpoint parameters.

The logarithmic estimates have elementary rational proofs: \(\log(4/3)=2\operatorname{arctanh}(1/7)>2/7\); the Taylor sum through degree seven gives \(\exp(11/10)>3\); and \(e>8/3\) follows from its Taylor series. The replay checks the remaining displayed integer inequalities exactly.

### 2.6. Every finite transitivity case

For all \(9\cdot1022=9198\) pairs with \(1\le a\le9\) and \(2\le n<1024\), the supplied data give a disjoint exhaustive partition:

| Method | Number of pairs |
|---|---:|
|Exact inequality (25)|7961|
|Explicit modular factor-degree exclusions|1236|
|Direct Hahn quadratic at \((a,n)=(6,2)\)|1|

The modular cases use 4056 explicit full-degree squarefree factorizations of the integer polynomial (9), containing 18465 irreducible finite-field factors. Their largest degree is 261. For each reduction, every irreducible factor is listed. The completed replay verifies coefficient reconstruction, factor multiplication, canonical residues, distinct factors, and irreducibility by

\[
X^{q^r}\equiv X\pmod h,\qquad
\gcd(X^{q^{r/\ell}}-X,h)=1
\quad(\ell\mid r\text{ prime})
\]

for each degree-\(r\) factor h over \(\mathbb F_q\). These are the exact finite-field irreducibility criteria. The possible proper rational factor degrees belong to the subset sums of the factor degrees of every good reduction. The intersection of those subsets is checked to be empty in every case.

For (25), the replay reconstructs \(A,D\),\(Z_M\) and the central numerator. It verifies that \(W\) contains every prime divisor of \(U\) above M without needing an integer-factorization oracle: remove all primes \(\le M\) from \(|U|\), and repeatedly divide the remainder by its gcd with \(W\). Completion at 1 proves rad(remainder) divides \(W\). This is sufficient for the bound (20). It then checks the integer inequality.

The exceptional Jacobi quadratic is

\[
P_2^{(6,0)}(X)=\frac{(3X+1)(15X+13)}4.
\]

Its Hahn replacements are

\[
H_2^{(6,0)}=X^2-\frac{8N-3}{5}X+\frac{28N(N-1)}{45},
\]

\[
H_2^{(0,6)}=X^2-\frac{2N+3}{5}X+\frac{N(N-1)}{45}.
\]

Both have discriminant

\[
\frac{16N^2+128N+81}{225}.
\]

Its numerator has discriminant \(11200\ne0\), so this rational function has simple zeros and is not a square in \(\mathbb C(N)\). These Hahn quadratics are irreducible. Degree one is immediate. Equations (6)–(7) and the completed Jacobi proof therefore show that every Hahn base group in the stated scope is transitive, geometrically and arithmetically.

## 3. Full symmetric base groups

### 3.1. A local prime criterion

Fix \(a\le9\) and suppose a prime \(p\) satisfies

\[
p\ge5,\quad p>a,\quad
\frac{2n+a}{3}<p\le n-3,\quad
p^2>2n+a,\quad
p\nmid U_{a,0}(n)U_{a,1}(n).
\tag{30}
\]

Write \(n=p+j\). Then \(j\ge3\) and \(2j+a<p\). The coefficient identity

\[
P_n^{(a,0)}(X)
=[t^n]\left(1+\frac{X+1}{2}t\right)^{n+a}
       \left(1+\frac{X-1}{2}t\right)^n
\]

gives, modulo \(p\),

\[
\overline{P_n^{(a,0)}}(X)
=X^p\overline{P_j^{(a,0)}}(X).
\tag{31}
\]

In (16), \(\binom n{\lfloor n/2\rfloor}\) has \(p\)-valuation one, and all denominator factors lie strictly between \(p\) and \(2p\). Hence \(v_p(P_n^{(a,0)}(0))=1\). The parity of j is opposite to that of \(n\). Formula (16) for degree j, together with \(U_{a,1-\delta}(j)\equiv U_{a,1-\delta}(n)\pmod p\), shows that \(P_j^{(a,0)}(0)\) is a \(p\)-unit. Its leading coefficient is also a unit because \(2j+a<p\).

The Newton polygon therefore begins with the edge \((0,1)\longrightarrow(p,0)\), followed by a horizontal edge. It supplies an irreducible totally ramified degree-\(p\) factor over \(\mathbb Q_p\). Inertia in the splitting field has order divisible by \(p\), so it contains an element of order \(p\). Since \(n<2p\), this element is a single \(p\)-cycle on the \(n\) roots.

The Jacobi discriminant is

\[
D_n=
2^{-n(n-1)}
\prod_{h=1}^{n}
h^{2h-2n+1}(h+a)^{h-1}(n+h+a)^{n-h}.
\tag{32}
\]

Under (30), the only occurrences of a multiple of \(p\) are at \(h=p\), \(p-a\), and \(2p-n-a\); there is no multiple \(3p\) or \(p^2\). Their valuation contributions sum to

\[
(2p-2n+1)+(p-a-1)+(2n+a-2p)=p.
\]

Thus \(D_n\) is nonsquare and the Jacobi group contains an odd permutation.

Both permutations transfer to the generic Hahn group by (7). That group is transitive by Section 2. A transitive group containing a \(p\)-cycle with \(p>n/2\) is primitive: in a nontrivial block system both the block size and block count are \(<p\), so an order-\(p\) element can neither move the blocks nor act nontrivially inside them. Jordan's prime-cycle theorem, with \(p\le n-3\), now gives \(A_n\); the odd permutation gives \(S_n\).

### 3.2. A suitable prime for every \(n\ge1024\)

Let

\[
A=\frac{2n+9}{3},\quad B=n-3,\quad c=1.25506.
\]

Rosser–Schoenfeld's explicit inequalities are

\[
\pi(x)>x/\log x\quad(x\ge17),\qquad
\pi(x)<cx/\log x\quad(x>1).
\]

Therefore the number of primes in \((A,B]\) exceeds

\[
R(n)=\frac B{\log B}-c\frac A{\log A}.
\]

At \(n=1024\), the rational estimates \(\log1021<7\) and \(\log(2057/3)>13/2\) give

\[
R(1024)>
\frac{1021}{7}-\frac{62753}{50000}\frac{4114}{39}
=\frac{91894553}{6825000}>12.
\tag{33}
\]

The two logarithmic estimates can be checked without floating point: \(e>65/24\) and \(65^7>1021\cdot24^7\) imply the first. The Taylor-series tail gives \(e<65/24+1/100<49/18\), and

\[
9\cdot49^{13}<2057^2\cdot18^{13}
\]

implies the second.

For monotonicity put \(g(x)=(\log x-1)/(\log x)^2\). For \(n\ge1024\), \(B/A<3/2\), \(\log B-\log A<1/2\), and \(\log B>6\). Consequently

\[
\frac{g(B)}{g(A)}
>\left(\frac{\log A}{\log B}\right)^2
>\left(\frac{11}{12}\right)^2
=\frac{121}{144}
>\frac{62753}{75000}=\frac{2c}{3}.
\]

Thus \(R^{\prime}(n)=g(B)-(2c/3)g(A)>0\). At least twelve primes lie in \((A,B]\) for every \(n\ge1024\).

From (15), each \(|U_{a,\delta}(n)|\) is at most \(2^{a-1}(n+a)^s\). Since \(s_0+s_1=a-1\),

\[
0<|U_{a,0}(n)U_{a,1}(n)|
\le2^{2a-2}(n+a)^{a-1}
\le2^{16}(n+9)^8.
\tag{34}
\]

The product of any twelve distinct primes in \((A,B]\) exceeds \((2n/3)^{12}\). For \(n\ge1024\),

\[
(2n/3)^{12}>2^{16}(n+9)^8.
\]

Indeed \(n+9\le2n\) reduces this to \(n^4>6^{12}\), which follows from \(n>216\). Hence those twelve primes cannot all divide the nonzero integer in (34). A prime avoiding it satisfies every part of (30); \(p>a\), \(p\ge5\), and \(p^2>2n+a\) are automatic in this range. This proves \(S_n\) for every \(n\ge1024\).

### 3.3. Every smaller base group

The group certificate covers every pair \(1\le a\le9\), \(2\le n<1024\):

| Method | Pairs |
|---|---:|
|A prime satisfying (30)|9037|
|Remaining pairs|161|

The largest remaining degree is 43. Degree two uses transitivity alone. For degree three, a transposition suffices. For every remaining degree \(n\ge4\), exact squarefree reductions of a rational Hahn specialization supply:

- a permutation of cycle type \((1,n-1)\);
- a permutation with precisely one 2-cycle and otherwise only odd cycles.

The shape-four cubic, whose Jacobi limit has cyclic group rather than \(S_3\), also has a transparent direct transposition fiber:

\[
H_3^{(4,0)}(X,0)=\frac{X(5X^2+6X+3)}5,\qquad
H_3^{(0,4)}(X,0)=\frac{X(5X^2-6X+3)}5.
\]

Each quadratic has discriminant \(-24\), and each displayed fiber is separable. Its quadratic Galois group supplies the required transposition. The already proved cubic transitivity then gives \(S_3\).

An odd power of the second permutation is a transposition. A transitive group containing an \((n-1)\)-cycle is doubly transitive: the stabilizer of the cycle's fixed point is transitive on all other points. A doubly transitive group containing a transposition contains every transposition by conjugation and equals \(S_n\).

There are 295 listed factorizations, with 1854 irreducible finite-field factors. All are independently replayed. The replay reconstructs the monic Hahn coefficients from (3), verifies each full squarefree factorization by the same Frobenius/gcd criterion, and checks the claimed cycle patterns and exhaustive coverage. All specialization primes exceed \(2n+a\), so the constant monic denominator is a unit; squarefree reduction ensures a good characteristic-zero specialization.

Combining the finite and infinite cases proves

\[
\operatorname{Gal}(H_n^{(a,b)}/\mathbf C(N))
=\operatorname{Gal}(H_n^{(a,b)}/\mathbf Q(N))=S_n
\]

for every endpoint pair and every \(n\ge1\).

## 4. Every power, all rotations, and exact constants

Let the \(n\) roots of the base Hahn polynomial be \(\alpha_1,\ldots,\alpha_n\). They are nonzero elements of its splitting field because (4) is not identically zero.

At a place above \(N=n-1\), (5) shows that precisely one root, say \(\alpha_1\), vanishes. The other roots are units. Formula (4) has a simple zero there, and the base splitting field is unramified at the split fiber. Hence the normalized valuations are

\[
v(\alpha_1)=1,\qquad v(\alpha_i)=0\quad(i>1).
\tag{35}
\]

Work first over \(\mathbb C(N)\). The base splitting field contains every \(d\)-th root of unity. In a completion at this place, all unit radicals are unramified (in fact their roots lie in the residue-characteristic-zero unramified closure), whereas \(X^d-\alpha_1\) is Eisenstein and has ramification degree \(d\). Thus inertia contains the full generator of one coordinate \(C_d\) in the kernel of the power-polynomial group over the base splitting field.

The quotient is \(S_n\). Conjugating this coordinate rotation by lifts of \(S_n\) supplies every coordinate rotation. Therefore the entire kernel is \((C_d)^n\). The natural embedding in \(C_d\wr S_n\) now has full order \(d^n n!\), proving (1). This also proves all-power irreducibility directly, including composite \(d\).

For the arithmetic field, let \(L_{\mathbb Q}\) denote the regular \(S_n\) splitting field of the base polynomial and set \(K=\mathbb Q(\zeta_d)\). Regularity gives

\[
[L_{\mathbb Q}K:\mathbb Q(N)]=n!\,[K:\mathbb Q]=n!\varphi(d).
\]

The geometric Kummer degree is \(d^n\), and the arithmetic Kummer degree is at most \(d^n\); hence it is exactly \(d^n\) over \(L_{\mathbb Q}K\). The splitting field contains \(\zeta_d\) because the ratio of two roots of \(X^d-\alpha_i\) is \(\zeta_d\). Its degree over \(\mathbb Q(N)\) is consequently \(d^n n!\varphi(d)\).

Every automorphism has the form

\[
\zeta_d\mapsto\zeta_d^u,\qquad
\beta_i\mapsto\zeta_d^{c_i}\beta_{\sigma(i)},
\quad \beta_i^d=\alpha_i,
\]

where \(u\) is a unit modulo \(d\), \(c_i\in\mathbb Z/d\mathbb Z\), and \(\sigma\in S_n\). This embeds the arithmetic group in the group displayed in (2), whose order is the degree just computed. Equality follows. The geometric degree \(d^n n!\) also shows that the full constant field has degree \(\varphi(d)\) over \(\mathbb Q\), and since it contains \(K\) it is exactly \(K\). This proves every assertion.

## 5. Certificate files and reproducibility

The files accompanying this proof are:

- `scripts/family_groups/orthogonal/computations/arithmetic_hahn_certificates.json`: exact finite base-group witnesses.
- `scripts/family_groups/orthogonal/computations/arithmetic_hahn_replay.py`: standard-library verification of all base-group witnesses.
- `scripts/family_groups/orthogonal/computations/arithmetic_hahn_verification.json`: its completed verification report.
- `scripts/family_groups/orthogonal/computations/arithmetic_hahn_transitivity_certificates.json.gz`: all finite Jacobi/transitivity inputs.
- `scripts/family_groups/orthogonal/computations/arithmetic_hahn_transitivity_replay.py`: standard-library verification of the independent transitivity inputs.
- `scripts/family_groups/orthogonal/computations/arithmetic_polynomial_exact.py`: exact arithmetic used by that replay.
- `scripts/family_groups/orthogonal/computations/arithmetic_hahn_transitivity_verification.json`: its completed verification report.
- Generator programs are unnecessary for checking the proof; the explicit certificate data and the two replays suffice.

From the containing directory, run:

~~~sh
python scripts/family_groups/run_checks.py --suite hahn
~~~

The arithmetic module uses exact Kronecker packing for polynomial multiplication. Each binary digit is wider than the largest possible convolution coefficient, so no carries occur between coefficient slots. Polynomial division uses a coefficientwise-constructed inverse of the reversed monic modulus; every high coefficient of the claimed remainder is checked to vanish. A separate elementary long-division implementation is used in gcds and in deterministic cross-checks. These are exact integer algorithms, without floating point.

## 6. Sources and attribution

1. Atlas direct Jacobi-edge resultant proof:
   <https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/jacobi-edge-direct-resultants.html>.
   Sections 2.1, 2.2, and 2.4 reproduce the algebraic estimates needed here, and Section 2.3 specifies exactly which large primes must be retained.

3. NIST DLMF §18.5, Jacobi coefficient formulas:
   https://dlmf.nist.gov/18.5
   DLMF §18.20, equation 18.20.5, Hahn definition:
   https://dlmf.nist.gov/18.20
   DLMF equation 18.16.19, Jacobi discriminant:
   https://dlmf.nist.gov/18.16.E19

4. D. Hanson, “On the product of the primes,” Canadian Mathematical Bulletin 15 (1972), 33–37, Theorem 1:
   https://doi.org/10.4153/CMB-1972-007-7
   Original paper: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EBCBB4096EBC2A145C743C4C0E123E69/S0008439500060835a.pdf/div-class-title-on-the-product-of-the-primes-div.pdf
   Only \(\operatorname{lcm}(1,\ldots,r)<3^r\) is used from this source.

5. J. B. Rosser and L. Schoenfeld, “Approximate formulas for some functions of prime numbers,” Illinois Journal of Mathematics 6 (1962), 64–94, Corollary 1, equations (3.5)–(3.6), printed page 69:
   https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf
   DOI: https://doi.org/10.1215/ijm/1255631807

6. Jordan's prime-cycle theorem; see G. A. Jones, “Primitive permutation groups containing a cycle,” Bulletin of the Australian Mathematical Society, Theorem 1.1:
   https://doi.org/10.1017/S000497271300049X
   Author's preprint, Theorem 1.1: https://arxiv.org/pdf/1209.5169



7. Z. Deng, *A proof of the irreducibility conjecture for Legendre polynomials*, arXiv:2609.22336:
   https://arxiv.org/abs/2609.22336
   Methodological antecedent for the resultant approach; no theorem from this paper is needed as an unproved input here.

8. K.-H. Nguyen-Dang, *Arithmetic of Jacobi polynomials*, arXiv:2611.35364:
   https://arxiv.org/abs/2611.35364
   Methodological antecedent and source of the Jacobi resultant strategy credited in Section 2; the local and real estimates used here are proved in Section 2.

All finite calculations in this proof concern the exact bounded remainder of a proved infinite argument. They are not evidence substituted for an all-degree argument.
