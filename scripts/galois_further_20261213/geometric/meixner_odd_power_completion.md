# Meixner arithmetic constants and a parallel fiber proof

## Parallel-work comparison and current scope {#meixner-parallel-work-comparison}

During this investigation, the upstream Atlas acquired the
[2,198-shape Meixner theorem](meixner-2198-shapes-all-powers.html).
That theorem already proves both parameter conventions for every positive
shape when the degree or input exponent is odd, and in every degree
through twenty-one. It also completes every degree and both powers for
2,198 rational shapes. The geometric results below overlap that work;
this note is retained as a parallel proof and an explicit arithmetic
constant-field supplement, without inserting a duplicate Meixner scope.

Our 182-shape set is a smaller subset: if \(u+20v\le110\), then
\(v\le5\) and \(v(u+21v)\le v(110+v)\le575<1331\).
The degree-dependent rational condition below is likewise covered by
the upstream local-prime argument: it implies
\(v\{u+(n-1)v\}<n^3/8\). The uniform odd-degree condition already
covers the remaining odd indices. The upstream theorem remains the
main current classification.

The independent certificates here use two resultants after parity
reduction and a degree-preserving Bézout identity modulo 101.
[Section 6](#meixner-rational-constants) evaluates the rational constant
field degree and all cyclotomic congruences explicitly by prime valuations
and a quadratic character. The
[Pollaczek companion](meixner-pollaczek-distinguished-powers.html) is an
explicit, credited transfer of the Meixner theorem.

## 1. Scope and complete group statement {#meixner-distinguished-shift-odd-powers-theorem}

Use the monic normalization
\[
 Q_{n,a}(Y,p)=\sum_{j=0}^n\binom nj
 Y^{\underline j}(a+j)_{n-j}p^{n-j},\qquad a>0.                 \tag{1}
\]
Here \((a)_j\) is rising and \(Y^{\underline j}\) is falling.
The standard Meixner parameter is \(c=p/(p-1)\), and
\(Q_{n,a}=(a)_np^nM_n(Y;a,c)\).

The initial Atlas snapshot used in this investigation already supplied
the positive-shape symmetric seed, the nonexceptional-shift theorem,
and the distinguished-shift and six-integer-shape supplements.
The proof below derives the displayed ranges independently from those
inputs. The concurrent stronger theorem and its overlap are stated
above; the present derivation does not replace or restrict it.

**Theorem 1.** Fix \(a>0\), \(A,D\in\mathbb C^*\),
\(B\in\{0,-a\}\), and positive integers \(n,d,b\). Suppose
\[
                 n\le20\quad\hbox{or}\quad\gcd(n,d,2)=1.    \tag{2}
\]
Consider \(Q_{n,a}(AX^d+B,p(t))\), with either
\[
 p(t)=\frac{Dt^b}{Dt^b-1}\quad\text{(native parameter power)},
 \qquad p(t)=Dt^b\quad\text{(direct parameter power)}.        \tag{3}
\]
Let \(J\) and \(\kappa\) be given by this table.

| Parameter convention | Shift | \(J\) | \(\kappa\) |
|---|---|---|---|
| Native | \(0\) | \(\gcd(d,n)\) | \((-1)^n(a)_n/A^n\) |
| Native | \(-a\) | \(\gcd(d,n)\) | \((a)_n/A^n\) |
| Direct | \(0\) | \(\gcd(d,bn)\) | \((-1)^n(a)_nD^n/A^n\) |
| Direct | \(-a\) | \(\gcd(d,n)\) | \((a)_n/A^n\) |

The exact geometric group, on roots indexed by
\((i,j)\in\{1,\ldots,n\}\times\mathbb Z/d\mathbb Z\), is
\[
 G_{n,d,J}=\left\{(v,\sigma)\in(\mathbb Z/d\mathbb Z)^n
       \rtimes S_n:\ \sum_i v_i=0\pmod J\right\},           \tag{4}
\]
acting by \((i,j)\mapsto(\sigma(i),j+v_i)\). Its order is
\(n!d^n/J\). For \(n\ge2\), the polynomial is irreducible over
\(\mathbb C(t)\), including when \(J>1\).

Let \(k\subseteq\mathbb C\) contain the fixed coefficients.
Choose \(\lambda^J=\kappa\). The exact algebraic constant field of
the splitting field over \(k(t)\) is
\[
                         K=k(\zeta_d,\lambda).              \tag{5}
\]
Every arithmetic automorphism is exactly a permutation
\[
 (i,j)\longmapsto(\sigma(i),u j+v_i),\qquad
 \zeta_J^{\sum_i v_i}=\frac{\tau(\lambda)}{\lambda},         \tag{6}
\]
where \(\sigma\in S_n\), \(\tau\in\operatorname{Gal}(K/k)\),
and \(\tau(\zeta_d)=\zeta_d^u\). Section 6 evaluates the constant
degree and every allowed congruence in (6) using only rational prime
valuations and a quadratic character when \(a,A,D\) are rational.
Thus no Kummer rank is left undetermined.

In degree one, the native polynomial and the direct polynomial with
\(B=-a\) are geometrically irreducible. In the direct case with
\(B=0\), put \(h=\gcd(d,b)\). There are exactly \(h\) geometric
irreducible binomial factors, each of degree \(d/h\); in particular,
this boundary is reducible precisely when \(h>1\). Its arithmetic
factorization is specified in Section 7.

Combining Theorem 1 with the existing nonexceptional-shift theorem
determines **every complex spectral shift** under (2). This
unbounded scope includes all odd seed degrees and all spectral
powers, and also every seed degree with odd spectral power.
Section 3.1 further completes every degree and every power for 182
explicit positive rational shapes, including every integer from one
through ninety.

## 2. A Wronskian obstruction to every odd perfect-power fiber {#meixner-odd-fiber-wronskian}

The following elementary lemma is the main argument in this parallel proof.

**Lemma 2.** For every \(a>0\), every \(n\ge1\), every
\(p_0\in\mathbb C\), and every odd prime \(\ell\), the monic
polynomial \(Q_{n,a}(Y,p_0)\) is not an \(\ell\)-th power of a
nonconstant polynomial.

**Proof.** The finite sum (1) gives
\[
 p(Y+a)Q(Y+1,p)+(p-1)YQ(Y-1,p)
   =[n+(2p-1)Y+ap]Q(Y,p).                                  \tag{7}
\]
\[
 Q(Y,0)=Y^{\underline n},\qquad Q(Y,1)=(Y+a)_n.              \tag{8}
\]
\[
 Q(0,p)=(a)_np^n.                                          \tag{9}
\]
\[
 [Y^{n-1}]Q=-\frac{n(n-1)}2+n(a+n-1)p.                     \tag{10}
\]
These are identities of polynomials; the standard Meixner difference
equation is also recorded in DLMF §18.22.

Assume \(Q(Y,p_0)=S(Y)^\ell\), where \(S\) is monic of degree
\(m\ge1\), so \(n=\ell m\). The split fibers (8) imply
\(p_0\ne0,1\). There cannot be two consecutive roots of \(Q\):
if \(z,z+1\) were roots, (7) at \(Y=z\) would give the root
\(z-1\) unless \(z=0\). Iterating either gives infinitely many
roots or reaches zero, and the latter contradicts (9). Therefore
\[
               \gcd(S(Y),S(Y+1)S(Y-1))=1.                  \tag{11}
\]

Write \(S_+=S(Y+1)\), \(S_-=S(Y-1)\), and
\[
 A_0=p_0(Y+a)S_+^\ell,\qquad B_0=(p_0-1)Y S_-^\ell,
 \qquad C_0=[n+(2p_0-1)Y+ap_0]S^\ell.
\]
Equation (7) says \(A_0+B_0=C_0\). Hence
\(A_0'B_0-A_0B_0'=A_0'C_0-A_0C_0'\) is divisible by
\(S^{\ell-1}\). Factoring the left side and using (11) gives
\[
 S^{\ell-1}\ \mid\ D(Y),\qquad
 D=-aS_+S_-+\ell Y(Y+a)(S_+'S_--S_+S_-').                   \tag{12}
\]
This divisibility remains valid when \(S\) has repeated roots;
no squarefreeness assumption on \(S\) was used.

Write \(S=Y^m+sY^{m-1}+O(Y^{m-2})\). Expanding at infinity gives
\[
\begin{split}
 S_+S_-&=Y^{2m}+2sY^{2m-1}+O(Y^{2m-2}),\\
 S_+'S_--S_+S_-'&=-2mY^{2m-2}
                 +4(1-m)sY^{2m-3}+O(Y^{2m-4}).
\end{split}                                                 \tag{13}
\]
Consequently
\[
 D=-(a+2\ell m)Y^{2m}
 +[-2as+4\ell(1-m)s-2\ell ma]Y^{2m-1}+\cdots.              \tag{14}
\]
Because \(a>0\), its degree is exactly \(2m\). For
\(\ell\ge5\), (12) contradicts \((\ell-1)m>2m\).

It remains to treat \(\ell=3\). Degrees and leading coefficients
in (12) now give
\[
                         D=-(a+6m)S^2.                     \tag{15}
\]
Comparison of the next coefficient in (14) and (15) gives
\(12s-6ma=0\), hence \(s=ma/2\). By (10), the coefficient of
\(Y^{n-1}\) in \(S^3\) is both \(3s=na/2\) and
\(-n(n-1)/2+n(a+n-1)p_0\). Thus \(p_0=1/2\).

That fiber has simple roots. One can see this without any analytic
continuation claim: the exact identity
\[
 Q_{n,a}(-a/2-iZ,1/2)=\frac{n!}{(2i)^n}
                 P_n^{(a/2)}(Z;\pi/2)                    \tag{16}
\]
follows from the terminating hypergeometric definitions. The
Meixner–Pollaczek polynomial on the right is orthogonal on the real
line with the positive weight \(|\Gamma(a/2+iZ)|^2\), so all its
zeros are simple. Equivalently, its symmetric Jacobi matrix has
strictly positive off-diagonal entries and therefore simple
spectrum. This contradicts \(Q=S^3\), proving the lemma. \(\square\)

The sharper degree count in (12) also replaces the older
Mason–Stothers argument for primes at least five. The equality case
at exponent three supplies the additional information that the
potential fiber would have to be the orthogonal fiber (16).

## 3. Exact square-fiber certificates through degree twenty {#meixner-square-certificates}

**Lemma 3.** For \(a>0\) and
\(n\in\{4,6,8,10,12,14,16,18,20\}\), no complex fiber
\(Q_{n,a}(Y,p_0)\) is a square.

The proof in degree four is short. Center the polynomial with
\(Y=Z+3/2-(a+3)p\). Its linear coefficient is
\(4(a+3)p(p-1)(2p-1)\). A square of a monic centered quadratic
has zero linear coefficient. Thus \(p=0,1,1/2\), and each such
fiber is simple by (8) or (16).

For the remaining eight degrees the following finite certificate is
exact in the two variables \(a,p\); it does not sample shape values.
Put \(n=2m\) and
\[
 \widehat Q(Z,p)=Q_{2m,a}(Z+(2m-1)/2-(a+2m-1)p,p).
\]
Construct the unique candidate monic square root
\(R(Z)=Z^m+r_1Z^{m-1}+\cdots+r_m\) by successively cancelling
the coefficients of \(Z^{2m-1},\ldots,Z^m\) in
\(\widehat Q-R^2\). Explicitly, with \(r_0=1\),
\[
 r_j=\frac12\left([Z^{2m-j}]\widehat Q
                  -\sum_{i=1}^{j-1}r_i r_{j-i}\right),
                   \qquad 1\le j\le m.                    \tag{17}
\]
Let \(E_1,E_2,E_3\) be the coefficients of
\(Z^{m-1},Z^{m-2},Z^{m-3}\) in \(\widehat Q-R^2\).
They must all vanish in a square fiber.

Reflection in (8), or direct substitution in (1), shows that the
coefficient at \(Z^{2m-j}\) has parity \((-1)^j\) under
\(p\mapsto1-p\). Set \(z=p(p-1)\). For each of the eight
specified degrees, the following extraction gives polynomials in
\(\mathbb Q[a,z]\):

* If \(m\) is odd, take the primitive parts of
  \(E_1\), \(E_2/[p(p-1)(2p-1)(a+2m-1)]\), and \(E_3\).
* If \(m\) is even, take the primitive parts of
  \(E_2\), \(E_1/[p(p-1)(2p-1)(a+2m-1)]\), and
  \(E_3/[p(p-1)(2p-1)]\).

Call the resulting three polynomials \(F_n(a,z),G_n(a,z),H_n(a,z)\).
“Primitive part” here removes only a nonzero rational scalar; it
does not divide by an unevaluated polynomial in \(a\). The displayed
divisions are exact. The factor \(a+2m-1\) is nonzero for \(a>0\).
The values \(p=0,1,1/2\) are already excluded by their simple
fibers. Therefore a square fiber would give a common zero of
\(F_n,G_n,H_n\).

Define the two univariate integer polynomials
\[
 U_n(a)=\operatorname{pp}\operatorname{Res}_z(F_n,G_n),\qquad
 V_n(a)=\operatorname{pp}\operatorname{Res}_z(F_n,H_n),        \tag{18}
\]
where \(\operatorname{pp}\) clears rational denominators and
integer content. The certificate proves
\[
                  \gcd_{\mathbb Q[a]}(U_n,V_n)=1           \tag{19}
\]
for every one of the eight degrees. In particular, it excludes a
common zero over \(\mathbb C\), not just over the positive reals.

The accompanying file `meixner_square_fiber_certificates.json`
contains all coefficient arrays of \(F_n,G_n,H_n,U_n,V_n\), and
finite-field Bézout vectors with degree-preserving reduction. The
standalone verifier reconstructs (17) from (1), reconstructs both
resultants in (18), and verifies every Bézout identity by exact
coefficient arithmetic. The degree and modulus table is as follows;
every Bézout identity is modulo 101, and both resultant degrees
are preserved.

| \(n\) | \((\deg_zF,\deg_zG,\deg_zH)\) | \((\deg_aU,\deg_aV)\) |
|---|---|---|
| 6 | \((2,1,3)\) | \((2,6)\) |
| 8 | \((3,1,2)\) | \((3,9)\) |
| 10 | \((3,2,4)\) | \((6,12)\) |
| 12 | \((4,2,3)\) | \((8,16)\) |
| 14 | \((4,3,5)\) | \((12,20)\) |
| 16 | \((5,3,4)\) | \((15,25)\) |
| 18 | \((5,4,6)\) | \((20,30)\) |
| 20 | \((6,4,5)\) | \((24,36)\) |

The following small row illustrates their
content. At \(n=6\), one may take
\[
\begin{split}
 F_6={}&-80a^2z^2-1440az^2-200az-5200z^2-1000z-21,\\
 G_6={}&20az+116z+13,\\
 H_6={}&-64a^3z^3-2112a^2z^3-432a^2z^2-16832az^3\\
       &-4224az^2-36az-39360z^3-10320z^2-180z-15.
\end{split}                                                 \tag{20}
\]
Their first resultant is
\(128(235a^2+1725a+2708)\), already nonzero for \(a>0\).
The second resultant is coprime to the first over \(\mathbb Q[a]\).

For completeness, degree-preserving coprimality modulo a prime
proves (19): a primitive common divisor over \(\mathbb Z[a]\)
would have leading coefficient prime to that prime, since the two
original leading coefficients are units modulo it. Its reduction
would therefore be a nonconstant common divisor of the two reduced
polynomials, contradicting their Bézout identity. Thus these are
finite algebraic proof certificates, rather than numerical tests.

### 3.1. A smaller 182-shape corollary {#meixner-rational-shape-completion}

Define the finite, explicitly evaluated set
\[
 \mathcal A_{182}=\{u/v:\ u,v\in\mathbb Z_{>0},\ (u,v)=1,
                                  \ u+20v\le110\}.         \tag{2a}
\]

**Theorem 4.** For every \(a\in\mathcal A_{182}\), all the
conclusions of Theorem 1 hold for every \(n,d,b\ge1\), without
condition (2). More generally, they hold at a positive rational
shape \(a=u/v\) in lowest terms whenever
\[
 n\ge21,\qquad v\le n/2,\qquad
                         4\{u+(n-1)v\}<n^2.               \tag{2b}
\]
These are separate, explicitly quantified completions. They include
every integer shape from one through ninety in every degree and
with every spectral and parameter power; they do not assert the
remaining even-power cases at every positive real shape.

We extend the earlier upper-half-prime simple-root argument from
integer to rational shapes. Suppose a prime \(q\) satisfies
\[
 n/2<q<n,\qquad q\nmid v\{u+(n-1)v\}.                     \tag{2c}
\]
Then every complex fiber \(Q_{n,a}(Y,p_0)\) has a simple root.
If \(p_0\) is transcendental, this follows because the nonzero
discriminant polynomial has rational coefficients. Otherwise choose
a valuation above \(q\) in a number field containing \(p_0\),
and write \(n=q+h\), \(1\le h<q\). The fixed rational \(a\)
is integral at this valuation and reduces to an element of
\(\mathbb F_q\).

If \(p_0\) is integral, the finite sum and Lucas's congruence give
\[
 \overline{Q_{n,a}(Y,p_0)}
                  =(Y^q-Y)\overline{Q_{h,a}(Y,p_0)}.        \tag{2d}
\]
For indices \(j\le h\), the rising factorial has at least
\(q\) consecutive factors and vanishes modulo \(q\); for
\(h<j<q\), the binomial coefficient vanishes. The remaining
indices \(j=q+r\) give (2d) term by term. Because \(h<q\),
at least one of the \(q\) distinct roots of \(Y^q-Y\) is not
a root of the residual factor. It is a simple root of (2d).

If \(p_0\) is not integral, substitute \(Y=p_0Z\) and divide
by \(p_0^n\). The resulting monic integral polynomial reduces to
\[
 Z^q\mathcal L_{h,\bar a}(Z),\qquad
 \mathcal L_{h,a}(Z)=\sum_{j=0}^h\binom hj(a+j)_{h-j}Z^j.   \tag{2e}
\]
The identity
\[
 Z\mathcal L''+(a+Z)\mathcal L'-h\mathcal L=0
\]
shows that every nonzero root of \(\mathcal L\) is simple in
characteristic \(q\): since \(h<q\), vanishing of its value
and derivative at an ordinary point would recursively force all
Taylor coefficients to vanish. Its coefficient of \(Z^{h-1}\)
is \(h(a+h-1)\ne0\) by (2c), so it is not \(Z^h\), and has
a nonzero simple root. Thus (2e) has a simple root as well.
Hensel lifting in either case gives a simple characteristic-zero
root, proving the assertion.

The elementary Ramanujan-prime value \(R_3=17\) says that every
interval \((x/2,x]\), \(x\ge17\), contains at least three
primes. Apply this at \(x=n-1\) for \(n\ge21\). At most one
of these primes can equal \(n/2\); hence at least two distinct
primes lie strictly between \(n/2\) and \(n\). Under (2b),
neither divides \(v\), and their product exceeds
\(n^2/4>u+(n-1)v\). They cannot both divide the positive integer
\(u+(n-1)v\). One consequently satisfies (2c).

Every fiber therefore has a simple root under (2b), excluding all
perfect-power fibers, including squares. The radical-lattice proof
in Section 4 then applies without any parity restriction.

Finally, if \(u+20v\le110\), then \(v\le5\), and for
every \(n\ge21\),
\[
 u+(n-1)v\le110+5(n-21)=5n+5<n^2/4.
\]
Thus (2b) holds in every such degree. Degrees at most twenty were
already completed by Lemmas 2 and 3 and the established quadratic
calculation. This proves the first assertion. The possible reduced
denominators \(1,2,3,4,5\) contribute respectively
\(90,35,34,15,8\) shapes, totaling 182.

The prime-interval input is attributed to Ramanujan and is explicitly
stated in Jonathan Sondow, *Ramanujan Primes and Bertrand's
Postulate*, American Mathematical Monthly **116** (2009), 630–635,
<https://arxiv.org/abs/0907.5232>. The rational-shape extension and
the resulting scope are deductions made here. The finite prime
checks in the verifier are diagnostics; the uniform choice of a
prime follows from the quoted interval theorem and the inequalities
above.


## 4. From the fiber obstruction to the complete radical lattice

We spell out the reduction to the preceding lemmas, so that their
consequence is not merely a lower bound for a Galois group.

### 4.1. Established seed facts and the root curve

The positive-shape seed theorem gives
\(\operatorname{Gal}(Q_{n,a}/\mathbb C(p))=S_n\). Denote its
splitting field by \(E\), with roots \(y_1,\ldots,y_n\).
The split fibers (8) show that \(E\) is unramified at zero and one.
At zero one root has order \(n\), by (9) and the implicit-function
theorem, and the other \(n-1\) roots are nonzero units.

At infinity all roots have simple poles, and the extension is
unramified: after \(Y=pZ\), the highest homogeneous part is
\(n!p^n L_n^{(a-1)}(-Z)\). Laguerre orthogonality for \(a-1>-1\)
makes these \(n\) slopes distinct and nonzero.

The affine root curve is smooth. Indeed, for fixed \(Y=y\), the
polynomial in \(p\) satisfies
\[
 p(1-p)Q_{pp}+[1+y-n+(a+2n-2)p]Q_p-n(n+a-1)Q=0.             \tag{21}
\]
At a point with \(p\ne0,1\), simultaneous vanishing of
\(Q,Q_p\) would force this polynomial solution to vanish
identically; its leading coefficient \((a)_n\) excludes that.
At zero and one smoothness follows from the simple split fibers.
In particular, the multiplicity of a \(Y\)-root in a fiber at
\(p_0\ne0,1\) is precisely the ramification index of the root
curve over that parameter value.

### 4.2. Descent of simultaneous ratio powers

We use the following elementary group lemma, already proved in the
Atlas arbitrary-shift note. If \(n\ge5\), the field \(F\)
contains all roots of unity, \(E/F\) has group \(S_n\), and
the \(a_i\) are permuted naturally by \(S_n\), then
\[
 a_i/a_j\in E^{*\ell}\ \text{for every }i,j
 \quad\Longrightarrow\quad
 a_1=h w^\ell,\quad h\in F^*,\quad w\in F(a_1).             \tag{22}
\]
Here \(\ell\) is prime. A brief proof identifies the relevant
group extension: adjoining all \(\ell\)-th roots gives either
trivial kernel or a common scalar kernel \(\mu_\ell\).
It is central. To normalize a transposition lift, choose a radical
in an outside block and multiply the lift by a common scalar so that
it fixes this radical. Its square lies in the central kernel and
fixes that radical, hence is the identity. Two disjoint
transpositions have a common outside block when \(n\ge5\);
both lifts act on its radical by scalars, so their central commutator
fixes it and is trivial. For adjacent involutive lifts, the cube of
their product is central and is inverted by either lift. It is
therefore trivial when \(\ell\) is odd. When \(\ell=2\),
adjust the signs of consecutive lifts successively along the path
of adjacent transpositions to make each such cube the identity.
This preserves their squares and the disjoint commutation relations.
The Coxeter presentation consequently shows that the extension
splits. The character of a point stabilizer extends to \(S_n\)
(only the trivial and sign characters can occur). A normal-basis
eigenvector then gives (22). This also works for \(S_3\); the
quadratic and quartic boundaries are covered by the earlier exact
distinguished-shift calculation.

The precise earlier proof locations are the
[quadratic origin calculation](meixner-distinguished-shift-groups.html#the-quadratic-origin-and-its-exact-divisor-calculation),
the [degree-three and degree-four argument](meixner-distinguished-shift-groups.html#the-exceptional-primes-in-degrees-three-and-four),
and the [direct parameter-power calculation](meixner-six-integer-shapes.html#direct-parameter-powers-at-the-distinguished-shifts).
The last local calculation assumes only \(a>0\), not the integer-shape
restriction of its surrounding global theorem. Its quadratic valuation
argument is reproduced at the end of Section 4.4 below.

Apply (22) to the \(y_i\). If \(\ell\nmid n\), their zero-fiber
valuations already show that not all ratios can be \(\ell\)-th
powers. If \(\ell\mid n\) and all ratios were such powers,
write \(Y=h(p)w^\ell\) on the root curve. At zero, a unit branch
forces \(\operatorname{ord}_0h=0\pmod\ell\); at one every
branch is a unit, so the same holds there. At infinity,
\(\operatorname{ord}_\infty h=-1\pmod\ell\), since every
spectral root has a simple pole. Orders of a rational function sum
to zero. Some finite \(p_0\ne0,1\) therefore has
\(\operatorname{ord}_{p_0}h\ne0\pmod\ell\). By (9), every
spectral root in that fiber is a unit. The valuation equation forces
every ramification index over \(p_0\) to be divisible by \(\ell\).
Smoothness and (21) consequently imply
\[
                          Q(Y,p_0)=S(Y)^\ell.               \tag{23}
\]
For odd \(\ell\) this contradicts Lemma 2. For \(\ell=2\)
under (2), either \(2\nmid n\), \(2\nmid d\), or the relevant
even degree is at most twenty and Lemma 3 applies. Thus all the
simultaneous ratio powers needed for exponents dividing \(d\)
are excluded.

### 4.3. Saturation, including higher prime powers

Suppose a relation modulo \(\ell^r\), for \(\ell^r\mid d\),
has unequal coordinates \(e_i,e_j\). Subtract its image under the
transposition \((i\ j)\). Then \((y_i/y_j)^{e_i-e_j}\) is an
\(\ell^r\)-th power. If \(v_\ell(e_i-e_j)<r\), the presence
of all roots of unity implies that \(y_i/y_j\) itself is an
\(\ell\)-th power. Conjugating under \(S_n\) gives the forbidden
simultaneous ratio assertion. Hence every relation modulo every
prime-power divisor of \(d\), and therefore every relation modulo
\(d\), is diagonal. This proves saturation, not just independence
modulo a single prime.

For \(B=0\), the norm of the radicands \(y_i/A\) is
\((-1)^n(a)_np^n/A^n\). For \(B=-a\), reflection gives norm
\((a)_n(1-p)^n/A^n\). At infinity the unramified valuation of
either norm is \(-n\). A diagonal exponent \(e\) is a relation
exactly when \(d\mid ne\). Necessity follows from this valuation;
sufficiency follows from the displayed norm formula and algebraic
closure of the constant field. The relation module has precisely
\(\gcd(d,n)\) elements, so Kummer theory gives kernel order
\(d^n/\gcd(d,n)\). The norm equation places the total group in
(4), with exactly the same order, proving equality before the
parameter-power substitutions.

### 4.4. Both parameter-power conventions

For the native parameter \(c=p/(p-1)\), the full spectral-power
splitting field is unramified at one of \(c=0,\infty\): the two
spectral fibers are the disjoint grids
\(\{0,\ldots,n-1\}\) and \(\{-a,\ldots,-a-n+1\}\), and
one of them avoids the chosen shift. Every nontrivial subextension
of \(\mathbb C(t)/\mathbb C(c)\), \(c=Dt^b\), is ramified
at both endpoints. Thus the intersection is trivial, proving the
two native rows of the theorem.

For a direct power, the seed field is unramified at zero, so it is
disjoint from \(\mathbb C(t)/\mathbb C(p)\), \(p=Dt^b\).
The group of \(E(t)/\mathbb C(p)\) is \(S_n\times C_b\).
If all ratios acquired \(\ell\)-th roots in \(E(t)\), the
central cyclic factor would act on the root of each ordered ratio
by a character. Double transitivity makes these characters equal.
Multiplication through a third, distinct index gives
\(\chi^2=\chi\), hence \(\chi=1\). All ratio radicals would
already lie in \(E\), a contradiction. This applies for \(n\ge3\)
and preserves the saturated, diagonal-only relation module.

At \(B=0\), the norm is \(\kappa t^{bn}\), and the seed field
after base change is unramified at zero. Its diagonal relations are
exactly \(d\mid bne\), giving \(J=\gcd(d,bn)\). At \(B=-a\),
the norm is \(\kappa(1-Dt^b)^n\); its simple parameter zeros lie
over the unramified split fiber \(p=1\), giving
\(J=\gcd(d,n)\). The already proved explicit quadratic root-field
calculation gives these same two rows for \(n=2\), with no
restriction on \(a>0\), and the binomial calculation handles
\(n=1\). This proves all geometric assertions of Theorem 1.

For clarity, here are the quadratic details. Set \(v=a(a+1)>0\)
and \(z=y_1/(\sqrt v\,p)\). The seed splitting field is
\(\mathbb C(z)\), with
\[
 p=\frac{z}{D_0(z)},\quad
 D_0(z)=\sqrt v\,z^2+2(a+1)z+\sqrt v,\quad
 y_1=\frac{\sqrt v\,z^2}{D_0(z)},\quad
 y_2=\frac{\sqrt v}{D_0(z)}.
\]
The roots of \(D_0\) are distinct and nonzero because its
discriminant is \(4(a+1)>0\). Before base change, valuations at
zero, infinity, and a root of \(D_0\) impose
\(2e_1=2e_2=e_1+e_2=0\pmod d\), giving exactly the diagonal
norm relations. After \(p=Dt^b\), the radicands are constant
multiples of \(t^bz\) and \(t^b/z\). At either root of
\(D_0\), the extension \(E(t)/E\) is totally ramified of degree
\(b\), \(t\) has order \(-1\), and \(z\) is a unit. A
radical relation first forces \(d\mid b(e_1+e_2)\). The
remaining extension obtained by extracting a root of a power of
\(z\) is unramified there, and cannot be a nontrivial subextension
of \(E(t)/E\). Its radical already lies in \(E\), so the
valuation of \(z\) at zero forces \(e_1=e_2\pmod d\).
Thus \(J=\gcd(d,2b)\) at the direct origin. At the other shift,
the full radical splitting field is unramified at \(p=0\), so
the direct power cover preserves the group with \(J=\gcd(d,2)\).

## 5. Exact arithmetic groups and constants

Choose \(\beta_i^d=(y_i-B)/A\). In each row of the table, the norm
has the form \(\kappa R(t)^J\), where
\[
 R(t)=p(t)^{n/J},\quad (1-p(t))^{n/J},\quad
 t^{bn/J},\quad\text{or}\quad(1-Dt^b)^{n/J},
\]
respectively. Choose the radicals so that
\[
                     (\beta_1\cdots\beta_n)^{d/J}
                                 =\lambda R(t).            \tag{24}
\]
This identity and within-block ratios show that (5) lies in the
arithmetic splitting field. Every arithmetic automorphism must
satisfy (6). For every \(\tau\) and \(\sigma\), that equation
allows exactly \(d^n/J\) translation vectors. The known geometric
group, together with surjective restriction to the visible constants
\(K\), attains this upper bound. Hence every allowed permutation
occurs, and there are no further algebraic constants.

For \(n\ge2\), the translations include all \(e_i-e_j\).
They act transitively inside each radical block; \(S_n\) then
permutes the blocks transitively. This proves the asserted geometric
and arithmetic irreducibility, even in the norm-index cases.

## 6. Fully evaluated rational constants {#meixner-rational-constants}

Assume now \(a,A,D\in\mathbb Q\), \(a>0\), \(AD\ne0\),
so \(\epsilon=\kappa\in\mathbb Q^*\). Put \(h=J\),
\(F_d=\mathbb Q(\zeta_d)\), and choose
\(\lambda=\epsilon^{1/h}>0\) when \(\epsilon>0\), or
\(\lambda=|\epsilon|^{1/h}\zeta_{2h}\) when \(\epsilon<0\).
Let \(k_0=[F_d(\lambda):F_d]\) and \(s=h/k_0\).
The complete arithmetic action can then be written without an
unspecified auxiliary Galois group:
\[
 (i,j)\mapsto(\sigma(i),u j+v_i),\qquad
 \sum_i v_i\equiv J_0(u)\pmod s,\quad
 u\in(\mathbb Z/d\mathbb Z)^*,\quad\sigma\in S_n.          \tag{25}
\]
Its order is \(n!d^n\varphi(d)/s\); the constant degree is
\(k_0\varphi(d)\). The following table explicitly computes
\(k_0\) and \(J_0\).

For \(\epsilon=1\), use \(k_0=1\), \(J_0(u)=0\pmod h\).
For \(\epsilon=-1\), use \(k_0=2\) exactly when \(h\) is even
and \(d/h\) is odd, and otherwise \(k_0=1\); in either case
\(J_0(u)=(u-1)/2\pmod s\), using any odd lift of \(u\).

For \(|\epsilon|\ne1\), write \(|\epsilon|=q^g\), with
\(q>0\) rational and its nonzero prime valuations having gcd one.
Thus \(g\) is the gcd of the absolute nonzero valuations of
\(|\epsilon|\). Put
\[
 g_0=\gcd(g,h),\qquad m_0=h/g_0,
\]
and let \(\Delta_0>0\) be the fundamental discriminant of the
positive nonsquare rational square class of \(q\).

| Case | Exact \(k_0\) |
|---|---|
| \(\epsilon>0\), \(m_0\) odd | \(m_0\) |
| \(\epsilon>0\), \(m_0\) even | \(m_0/2\) if \(\Delta_0\mid d\), otherwise \(m_0\) |
| \(\epsilon<0\), \(m_0\) odd | \(2m_0\) if \(h\) is even and \(d/h\) is odd, otherwise \(m_0\) |
| \(\epsilon<0\), \(m_0\) even, and \(4\mid m_0\) or \(2\mid d/h\) | \(m_0/2\) if \(\Delta_0\mid d\), otherwise \(m_0\) |
| \(\epsilon<0\), \(m_0\equiv2\pmod4\), and \(d/h\) odd | \(m_0/2\) if \(\Delta_0\mid2d\) but \(\Delta_0\nmid d\), otherwise \(m_0\) |

For any odd lift of \(u\), put
\[
J_0(u)=
\begin{cases}
0,&\epsilon>0,\ k_0\ne m_0/2,\\
g_0(1-(\Delta_0/u))/2,&\epsilon>0,\ k_0=m_0/2,\\
(u-1)/2,&\epsilon<0,\ k_0\ne m_0/2,\\
(u-1)/2+g_0(1-(\Delta_0/u))/2,&\epsilon<0,\ k_0=m_0/2.
\end{cases}                                                  \tag{26}
\]
All values are taken modulo \(s\), and \((\Delta_0/u)\) denotes
the Kronecker symbol. In the last cancellation case the two summands
change together by \(g_0\pmod{2g_0}\) when an odd lift is changed
by \(d\), so their sum is independent of the lift.

Here is the short justification of the table, reproduced to make the
arithmetic conclusion complete. A positive pure radical in an
abelian extension of \(\mathbb Q\) has rational square: its field
is real and Galois, so its binomial conjugates can only be its two
real values. If \(\lambda^j\in F_d\), remove the root-of-unity
factor in a cyclotomic extension and apply this observation. The
valuation gcd-one condition gives \(m_0\mid2j\). Since \(F_d\)
contains \(\mu_h\), the least positive such exponent is precisely
\(k_0\). The only values to test are consequently \(m_0/2\),
\(m_0\), and, in the indicated negative case, \(2m_0\).
The criterion
\(\sqrt{D_0}\in\mathbb Q(\zeta_N)\iff\Delta_0\mid N\)
gives the table. In its final row, two factors absent from \(F_d\)
cancel their signs in the quadratic extension
\(F_d(\zeta_{2d})/F_d\). Applying
\(\sqrt{D_0}\mapsto(\Delta_0/u)\sqrt{D_0}\) to
\(\lambda^{k_0}\) gives (26). These conductor and character
facts are proved in Conrad's author note cited below.

## 7. The linear boundary and the Pollaczek transfer {#meixner-linear-boundary}

At \(n=1\), the only geometrically reducible case is the direct
origin with \(h=\gcd(d,b)>1\). Up to a nonzero scalar it is
\(X^d-\epsilon t^b\), \(\epsilon=-aD/A\). Put
\(d=hd_0\), \(b=hb_0\). If \(A_\nu(Z)\) run through the
irreducible factors of \(Z^h-\epsilon\) over \(k\), the full
irreducible factorization over \(k(t)\) is
\[
 t^{b_0\deg A_\nu}\,
                A_\nu(X^{d_0}/t^{b_0}).                    \tag{27}
\]
The coprime integers \(d_0,b_0\) prove irreducibility of each
lifted factor by the valuation of \(t\). Over \(\mathbb Q\),
the constant action (25) explicitly determines these factors as
orbits. Equivalently, the polynomial is arithmetically irreducible
exactly when \(\epsilon\notin\mathbb Q^\ell\) for every prime
\(\ell\mid h\), and also
\(\epsilon\notin-4\mathbb Q^4\) if \(4\mid h\), by the
classical binomial criterion.

The exact terminating identity in the angular coordinate
\(T=e^{i\varphi}\) is
\[
 P_n^{(\lambda)}(Z;T)=
 \frac{(T^2-1)^n}{n!T^n}
 Q_{n,2\lambda}\left(-\lambda-iZ,
                         \frac{T^2}{T^2-1}\right).         \tag{28}
\]
Thus Theorem 1 also completes the two distinguished Meixner–Pollaczek
shifts \(Z=AX^d\pm i\lambda\), for \(\lambda>0\), under (2),
with \(J=\gcd(n,d)\) and the exact geometric group (4).
All other complex shifts were already covered by the earlier theorem.

A rational arithmetic form of this corollary is particularly simple.
For \(\lambda,A\in\mathbb Q\), \(\lambda>0\), \(A\ne0\),
the polynomials
\[
 P_n^{(\lambda)}\bigl(i(AX^d+\lambda);T^b\bigr),\qquad
 P_n^{(\lambda)}\bigl(i(AX^d-\lambda);T^b\bigr)              \tag{29}
\]
have coefficients in \(\mathbb Q(T)\), as (28) directly shows.
They correspond respectively to the native Meixner shifts \(0\)
and \(-2\lambda\), with \(a=2\lambda\), \(D=1\), and native
power exponent \(2b\). Their constants and arithmetic actions are
exactly (5), (25), and (26), with
\(\kappa=(-1)^n(2\lambda)_n/A^n\) and
\(\kappa=(2\lambda)_n/A^n\), respectively. Both are irreducible
for every stated index, including \(n=1\).

## 8. Two explicit consequences

For \(a=1/2,n=9,d=3,A=D=1\), the native polynomial
\[
 Q_{9,1/2}\left(X^3,\frac{t^b}{t^b-1}\right)
\]
is irreducible of degree twenty-seven. Its geometric group is the
index-three subgroup \(\sum v_i=0\pmod3\) of \(C_3\wr S_9\).
Its exact constants are
\(\mathbb Q(\zeta_3,\sqrt[3]{-(1/2)_9})\), of degree six.
The arithmetic group is the full semilinear wreath group: a prime
valuation equal to one in \((1/2)_9\), for example at seventeen,
gives \(k_0=3\), \(s=1\). The conclusion holds for every
\(b\ge1\), with no numerical specialization assertion.

For \(a=1/2,n=6,d=2,A=D=1\), the native polynomial has degree
twelve, geometric group \(C_2^5\rtimes S_6\), and exact constants
\(\mathbb Q(\sqrt{1155})\), since
\((1/2)_6=9\cdot1155/64\). Its arithmetic group is the full
\(C_2\wr S_6\). This case uses the symbolic square certificate,
and lies outside the former six-integer-shape scope.

## 9. Sources, dependencies, and provenance

* NIST DLMF [18.20.7](https://dlmf.nist.gov/18.20.E7) and
  [18.20.10](https://dlmf.nist.gov/18.20.E10) give the terminating
  Meixner and Meixner–Pollaczek definitions. Section
  [18.22](https://dlmf.nist.gov/18.22) records their difference and
  recurrence equations; [18.19](https://dlmf.nist.gov/18.19) records
  the positive orthogonality measure used in (16).
* The Atlas's earlier positive-shape Meixner seed proof establishes
  \(S_n\) and the first transposition collision. Its arbitrary-shift
  note proves the group descent (22), and its distinguished-shift and
  six-integer-shape notes prove the quadratic boundary and direct
  parameter transfer. Those established inputs are retained with
  their original hypotheses. The parallel arguments here are Lemma 2 and
  the exact square-fiber certificates in Lemma 3; their group
  consequences are derived explicitly above. The concurrent
  [2,198-shape theorem](meixner-2198-shapes-all-powers.html) already
  contains the geometric scopes, as explained at the start.
* Brian Conrad, *Quadratic characters associated to quadratic
  fields*, Lemma 1.1 and Theorems 3.3–3.4,
  <https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf>,
  supplies the quadratic conductor and character facts in Section 6.
  The rational-radical degree rule itself is the previously audited
  Atlas cyclic-cover lemma, reproduced here with its proof.
* Kummer theory and normal bases may be read in J. S. Milne,
  *Fields and Galois Theory*,
  <https://www.jmilne.org/math/CourseNotes/FT.pdf>.

The literature search also found Stoll and Tichy's work on
Diophantine equations involving general Meixner and Krawtchouk
polynomials; its numerical-parameter Diophantine statements are not
used to justify the present function-field theorem. No historical
priority is asserted for the Wronskian argument or its consequences.
The broad all-complex-shape catalogue record remains partial. The
proved completions are exactly the explicitly quantified scopes
(2), (2a), and (2b).
