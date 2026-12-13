# Zero-base big q-Hermite groups under normalized rational cyclic covers

Research appendix, 13 December 2026. This extends the separately proved
zero-base shifted-power theorem to every rational coordinate shift and
every normalized cyclic parameter cover with two rational branch points.
The geometric group, arithmetic action, constant field and its degree
are all evaluated explicitly. No historical priority claim is made.

<span id="zero-base-cyclic-cover-theorem"></span>

## 1. Family and geometric group

Let \(R_0(Y)=1\), \(R_1(Y)=Y\), and
\(R_{j+1}(Y)=YR_j(Y)-R_{j-1}(Y)\), so \(R_j(Y)=U_j(Y/2)\).
The zero-base monic continuous big q-Hermite polynomial is
\(R_n(Y)-aR_{n-1}(Y)\).

Fix \(n,d,b\ge1\), \(B\in\mathbb Q\), and distinct
\(\lambda,\mu\in\mathbb Q\cup\{\infty\}\). Put the infinite
point second when it occurs, and define the **normalized cover**
\[
 T(t)=\begin{cases}
 \lambda+t^b,&\mu=\infty,\\[2mm]
 (\lambda-\mu t^b)/(1-t^b),&\lambda,\mu\in\mathbb Q.
 \end{cases}
 \tag{1}
\]
For a finite pair, exchanging its points replaces \(t\) by \(1/t\).
Consider
\[
 F(X,t)=R_n(B+X^d)-T(t)R_{n-1}(B+X^d).
 \tag{2}
\]
For a finite pair, multiplication by \(1-t^b\) gives the primitive
polynomial model: at \(t^b=1\), its value is
\((\mu-\lambda)R_{n-1}(B+X^d)\ne0\).

Write \(P=R_n\), \(Q=R_{n-1}\). Define \(h\mid d\) and
\(\epsilon\in\mathbb Q^*\) by this exhaustive table:

| Condition | \(h\) | \(\epsilon\) |
|---|---:|---:|
| \(Q(B)=0\) | \(d\) | \((-1)^nP(B)\) |
| \(Q(B)\ne0\), \(\mu=\infty\), \(\lambda=P(B)/Q(B)\) | \(\gcd(d,b)\) | \((-1)^{n+1}Q(B)\) |
| Every other case | \(1\) | \(1\) |

**Theorem 1.** For \(n\ge2\), (2) is irreducible over
\(\mathbb C(t)\) and \(\mathbb Q(t)\). Its exact geometric group is
\[
 G_{n,d,h}=\left\{(v,\sigma)\in(\mathbb Z/d)^n\rtimes S_n:
          \sum_i v_i=0\pmod h\right\},
 \qquad |G_{n,d,h}|=n!d^n/h.
 \tag{3}
\]
On root labels \((i,j)\), \(1\le i\le n\), \(j\in\mathbb Z/d\),
the action is \((i,j)\mapsto(\sigma(i),j+v_i)\).
Its exact field of constants is
\[
 K=\mathbb Q(\zeta_d,\delta),\qquad \delta^h=\epsilon.
 \tag{4}
\]
Sections 2--3 evaluate both the degree of (4) and the entire arithmetic
permutation group by integer valuations and a quadratic character.

For \(n=1\) the same group formulas hold. Reducibility occurs exactly
when \(\mu=\infty\), \(\lambda=B\), and \(\gcd(d,b)>1\).
In that parameter boundary (2) is \(X^d-t^b\), with complete
irreducible factorization over \(\mathbb Q(t)\)
\[
 X^d-t^b=\prod_{e\mid h}t^{(b/h)\varphi(e)}
 \Phi_e(X^{d/h}/t^{b/h}),\qquad h=\gcd(d,b).
 \tag{5}
\]

<span id="rational-radical-constants"></span>

## 2. Completely evaluated cyclotomic radical constants

For this section, \(h\mid d\) and \(\epsilon\in\mathbb Q^*\) are
arbitrary. Put \(F_d=\mathbb Q(\zeta_d)\), and choose
\[
 \delta=\begin{cases}
 \epsilon^{1/h}>0,&\epsilon>0,\\
 |\epsilon|^{1/h}\zeta_{2h},&\epsilon<0.
 \end{cases}
 \qquad k=[F_d(\delta):F_d],\qquad s=h/k.
 \tag{6}
\]

### The two unit cases

If \(\epsilon=1\), then \(k=1\), \(s=h\). If \(\epsilon=-1\),
then \(k=2\) exactly when \(h\) is even and \(d/h\) is odd;
otherwise \(k=1\). This follows from
\(K=\mathbb Q(\zeta_{\operatorname{lcm}(d,2h)})\).

### All other rational constants

Suppose \(|\epsilon|\ne1\), and compute
\[
 g=\gcd\{|v_p(|\epsilon|)|:v_p(|\epsilon|)\ne0\},\qquad
 q=|\epsilon|^{1/g}\in\mathbb Q_{>0},
 \tag{7}
\]
\[
 a=\gcd(g,h),\qquad m=h/a,\qquad r=g/a.
 \tag{8}
\]
Let \(D>1\) be the squarefree positive integer representing the
square class of \(q\), and let \(\Delta=D\) if \(D\equiv1\pmod4\),
\(\Delta=4D\) otherwise. For example \(q=2/3\) gives
\(D=6\), \(\Delta=24\).

| Sign and parity | Exact relative degree \(k\) |
|---|---|
| \(\epsilon>0\), \(m\) odd | \(m\) |
| \(\epsilon>0\), \(m\) even | \(m/2\) if \(\Delta\mid d\); otherwise \(m\) |
| \(\epsilon<0\), \(m\) odd | \(2m\) if \(h\) is even and \(d/h\) is odd; otherwise \(m\) |
| \(\epsilon<0\), \(m\) even, and either \(4\mid m\) or \(d/h\) is even | \(m/2\) if \(\Delta\mid d\); otherwise \(m\) |
| \(\epsilon<0\), \(m\equiv2\pmod4\), and \(d/h\) odd | \(m/2\) if \(\Delta\mid2d\) and \(\Delta\nmid d\); otherwise \(m\) |

In every case \(k\mid h\), and
\[
 [K:\mathbb Q]=k\varphi(d).
 \tag{9}
\]
The last line includes the cancellation
\((-4)^{1/4}=1+i\in\mathbb Q(i)\).

<span id="cyclic-cover-arithmetic-action"></span>

## 3. Exact arithmetic permutation group

For \(u\in(\mathbb Z/d)^*\), choose any odd integer lift. When
\(d\) is odd, add \(d\) if needed. Define \(J(u)\in\mathbb Z/s\).
If \(\epsilon=1\), put \(J(u)=0\); if \(\epsilon=-1\), put
\(J(u)=(u-1)/2\pmod s\). For \(|\epsilon|\ne1\), put
\[
 J(u)=\begin{cases}
 0,&\epsilon>0,\ k\ne m/2,\\
 a(1-\chi_\Delta(u))/2,&\epsilon>0,\ k=m/2,\\
 (u-1)/2,&\epsilon<0,\ k\ne m/2,\\
 (u-1)/2+a(1-\chi_\Delta(u))/2,&\epsilon<0,\ k=m/2,
 \end{cases}
 \tag{10}
\]
where \(\chi_\Delta(u)=(\Delta/u)\) is the Kronecker symbol. The
case \(k=m/2\) occurs only for even \(m\), with \(s=2a\); each
occurrence of the character has \(\Delta\mid2d\).

**Theorem 2.** The exact arithmetic group consists of all permutations
\[
 (i,j)\longmapsto(\sigma(i),u j+v_i),\qquad
 \sum_i v_i\equiv J(u)\pmod s,
 \tag{11}
\]
where \(\sigma\in S_n\), \(v\in(\mathbb Z/d)^n\), and
\(u\in(\mathbb Z/d)^*\). Its order is
\[
 n!d^n\varphi(d)/s=(n!d^n/h)[K:\mathbb Q].
 \tag{12}
\]
All finite branch pairs, unless \(Q(B)=0\), therefore give the full
semilinear wreath product: then \(h=s=1\).

Formula (10) is independent of the odd lift of \(u\). The only subtle
case is the last line of the degree table with \(k=m/2\). Replacing
\(u\) by \(u+d\) changes \((u-1)/2\) by \(a\) modulo \(2a\),
and changes the quadratic character's sign; the two changes cancel.

<span id="cyclic-cover-geometric-proof"></span>

## 4. Proof of the geometric theorem

We recall the precise seed facts proved in the
[companion zero-base theorem](continuous-big-q-hermite-zero-base-shifted-powers.html).
The polynomials \(P,Q\) are monic,
coprime and squarefree, of degrees \(n,n-1\). The rational map
\(f=P/Q\) has spectral group \(S_n\). Every branch value of \(f\)
is nonreal, and infinity is unramified. To see the assertion about real
values directly, the partial fraction expansion is
\[
 f(Y)=Y-\sum_\nu\frac{c_\nu}{Y-a_\nu},\qquad c_\nu>0,
 \tag{13}
\]
where the poles \(a_\nu\) are real and simple. Thus \(f\) maps each
open half-plane into itself and has strictly positive derivative on
its real regular locus. A critical point cannot be real; its value
cannot be real either. The seed \(S_n\) statement follows from the
Riccati identity in the companion proof: every critical point is simple
and no two have the same critical value.

Let \(M/\mathbb C(T)\) be the spectral splitting field and \(y_i\)
its roots. Since every rational finite point and infinity are unramified
in \(M\), this field is linearly disjoint from the cyclic extension
\(\mathbb C(t)/\mathbb C(T)\) in (1). Indeed every nontrivial
subextension of the latter is ramified at both \(\lambda\) and
\(\mu\). The spectral group after the cover is still \(S_n\).

Set \(w_i=y_i-B\) and choose \(\beta_i^d=w_i\). Their product satisfies
\[
 \prod_iw_i=(-1)^n(P(B)-TQ(B)).
 \tag{14}
\]
Before any parameter cover, if \(Q(B)\ne0\), a place over infinity
has valuation \(-1\) on one \(w_i\) and zero on all the others.
Conjugating by \(S_n\) gives every singleton valuation; thus the
classes \(w_i\) are independent modulo \(d\)-th powers in \(M\).

For a finite branch pair, infinity remains unramified after the cover,
so these singleton valuations persist and the Kummer kernel is the full
\((\mathbb Z/d)^n\). For \(T=\lambda+t^b\) with
\(\lambda\ne T_0:=P(B)/Q(B)\), use instead a point satisfying
\(t^b=T_0-\lambda\). It is simple and nonzero. Since \(T_0\) is real
and unramified in the spectral map, one \(w_i\) has valuation one and
all the others have valuation zero. This again gives full independence.

It remains, with \(Q(B)\ne0\), to treat
\(T=T_0+t^b\). The cyclic eigenvector descent of Lemma 2 in the
companion proof applies unchanged after translating \(T_0\) to zero.
For completeness, put \(U=T-T_0\); \(M/\mathbb C(U)\) is unramified
at zero, and \(M(t)/M\) has degree \(b\), with \(t^b=U\).
If \(z^d=\prod w_i^{e_i}\) in \(M(t)\), cyclic invariance makes
\(z=z_0t^j\) for an eigenvector, with \(z_0\in M\) and \(b\mid jd\).
The original independence, together with
\(\prod w_i=\epsilon U\), then forces every
\(e_i\equiv jd/b\pmod d\). Conversely the norm supplies precisely
these relations. The relation group is therefore generated by
\((d/h)(1,\ldots,1)\), where \(h=\gcd(d,b)\).

If \(Q(B)=0\), at infinity one \(w_i\) has a simple pole and a
different one has a simple zero. All other valuations are zero.
Double transitivity gives every difference of coordinate vectors, so
every Kummer relation is a constant vector. The constant norm (14)
supplies all constant vectors over \(\mathbb C\). Thus the seed
kernel is \(\sum v_i=0\pmod d\). Its complete radical splitting
field is unramified at every finite real parameter: the spectral fiber
is simple and none of the \(w_i\) is zero there. Consequently it is
linearly disjoint from every cyclic cover (1), using either finite
rational branch point. Its group is unchanged.

In all cases, the displayed norm constraint gives the upper permutation
bound (3), while the exact Kummer degree and spectral quotient have its
order. Equality follows, including the indicated splitting. If \(n\ge2\),
the kernel can add one to any selected coordinate and subtract one from
a different coordinate. Together with \(S_n\), this makes (3)
transitive on all \(nd\) roots and proves irreducibility. When \(n=1\),
the same valuation argument proves all nonboundary cases; the binomial
boundary is the usual homogenized cyclotomic factorization (5).

<span id="cyclotomic-radical-proof"></span>

## 5. Proof of the radical degree and character formulas

We use two classical facts about quadratic cyclotomic subfields:
\[
 \mathbb Q(\sqrt D)\subseteq\mathbb Q(\zeta_N)
 \quad\Longleftrightarrow\quad \Delta\mid N,
 \qquad
 \sigma_u(\sqrt D)=\chi_\Delta(u)\sqrt D.
 \tag{15}
\]
They follow from quadratic Gauss sums and the primitivity of the
quadratic character of fundamental discriminant \(\Delta\). A primary
author reference with proofs is Brian Conrad's *Quadratic characters
associated to quadratic fields*, Lemma 1.1, Theorem 3.3 and Theorem 3.4:
<https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf>.

Here is the elementary reason that no higher pure-radical obstruction
has been missed. If a positive real number \(\gamma\) satisfies
\(\gamma^N\in\mathbb Q\) and belongs to an abelian extension of
\(\mathbb Q\), then \(\mathbb Q(\gamma)/\mathbb Q\) is Galois and
contained in \(\mathbb R\). Its conjugates are real members of
\(\{\gamma\zeta_N^j\}\), hence are contained in \(\{\gamma,-\gamma\}\).
Thus \(\gamma^2\in\mathbb Q\).

Since \(F_d\) contains \(\mu_h\), Kummer theory makes
\(F_d(\delta)/F_d\) cyclic. Its degree \(k\) is the least positive
integer for which \(\delta^k\in F_d\), and \(k\mid h\).
If \(\delta^j\in F_d\), then its positive absolute-value factor
\(q^{gj/h}\) lies in an abelian extension: divide by the appropriate
root of unity in a cyclotomic extension. The preceding observation and
the valuation gcd-one property of \(q\) imply
\[
 h\mid2gj,\qquad\text{equivalently }m\mid2j.
 \tag{16}
\]

For positive \(\epsilon\), \(\delta^m=q^r\) is rational. If \(m\)
is odd, (16) forces \(k=m\). If \(m\) is even, only \(m/2\) and
\(m\) can occur; \(r\) is then odd and
\(\delta^{m/2}=q^{r/2}\) is a nonzero rational multiple of \(\sqrt D\).
Criterion (15) proves both positive lines of the degree table.

For negative \(\epsilon\),
\[
 \delta^m=q^r\zeta_{2a},\qquad
 \delta^{m/2}=q^{r/2}\zeta_{4a}\quad(m\text{ even}).
 \tag{17}
\]
If \(m\) is odd, (16) and (17) leave only \(k=m\) or \(2m\).
The root \(\zeta_{2a}\) belongs to \(F_d\) except exactly when
\(h\) is even and \(d/h\) is odd. This proves the odd line.

If \(m\) is even, \(2a\mid h\mid d\), so \(\delta^m\in F_d\),
and only \(m/2,m\) remain. When \(4\mid m\) or \(d/h\) is even,
\(4a\mid d\), and (17) is in \(F_d\) precisely when \(\sqrt D\)
is. In the remaining case, \(m\equiv2\pmod4\) and \(d/h\) odd,
\[
 F_d(\zeta_{4a})=\mathbb Q(\zeta_{2d}),\qquad
 [\mathbb Q(\zeta_{2d}):F_d]=2.
\]
Its nonidentity automorphism sends \(\zeta_{4a}\) to its negative.
The product \(\sqrt D\zeta_{4a}\) is in \(F_d\) if and only if
\(\sqrt D\) lies in this quadratic extension but not in \(F_d\).
By (15), that is exactly \(\Delta\mid2d\), \(\Delta\nmid d\).
The degree table is complete.

To compute automorphisms, any extension of \(\sigma_u\) sends
\(\delta\) to \(\zeta_h^j\delta\). Writing \(s=h/k\), the sole
condition is
\[
 \zeta_s^j=\sigma_u(\delta^k)/\delta^k.
 \tag{18}
\]
Indeed \(X^k-\delta^k\) is the minimal polynomial over \(F_d\).
For positive \(\epsilon\) with \(k=m\), the right side is one.
For \(k=m/2\), it is \(\chi_\Delta(u)\), giving
\(j\equiv a(1-\chi_\Delta(u))/2\pmod{2a}\).

For negative \(\epsilon\) without the half-degree case,
\(\delta^k\) is a rational multiple of \(\zeta_{2s}\), so (18)
gives \(j\equiv(u-1)/2\pmod s\). In the half-degree case it is a
rational multiple of \(\sqrt D\zeta_{2s}\), and the two contributions
add, giving the last line of (10). When neither factor lies in \(F_d\),
compute in \(\mathbb Q(\zeta_{2d})\); the two possible lifts of
\(u\) change both factors' signs, so the answer is independent of
the lift. The unit cases follow directly from roots of unity.
This proves (10) and evaluates the full constant-field Galois action.

## 6. Proof that the constants and arithmetic group are exact

Let \(\beta_i^d=w_i\). If \(Q(B)=0\), choose the radicals so that
\(\prod\beta_i=\delta\); here \(h=d\). In the exceptional affine
case, normalize them so that
\[
 (\prod_i\beta_i)^{d/h}=\delta\,t^{b/h}.
 \tag{19}
\]
Both normalizations are possible because the product changes by any
\(d\)-th root of unity when one radical is changed. Thus \(K\) is
visibly contained in the splitting field. For \(h=1\) only the
already visible \(\mu_d\) is needed.

An arithmetic automorphism permutes the \(y_i\), acts on \(\mu_d\)
by a unit \(u\), and sends
\(\beta_i\mapsto\zeta_d^{v_i}\beta_{\sigma(i)}\).
Equation (19), or the constant product when \(h=d\), forces
\(\delta\mapsto\zeta_h^{\sum v_i}\delta\). Section 5 says this is
an automorphism of the known constant field precisely when
\(\sum v_i\equiv J(u)\pmod s\). This proves the upper bound (11).

The upper bound has order \(n!d^n\varphi(d)/s\). The already proved
geometric group and visible constants give the matching lower bound
\((n!d^n/h)[K:\mathbb Q]\). Equality proves (11), and also excludes
any larger field of constants. This argument applies unchanged to
\(n=1\), including the reducible binomial boundary.

<span id="rational-norm-examples"></span>

## 7. Explicit nonunit-norm examples

Take \(n=2\), so \(P(Y)=Y^2-1\), \(Q(Y)=Y\).

1. Let \(B=4\), \(d=b=4\),
   \(T=15/4+t^4\). Then \(h=4\), \(\epsilon=-4\).
   The negative half-degree cancellation gives \(k=1\), \(s=4\),
   and constants \(\mathbb Q(i)\). The geometric group is dihedral
   of order eight; the arithmetic group has order sixteen, with
   \(\sum v_i\equiv0\pmod4\) for \(u=1\), and
   \(\sum v_i\equiv3\pmod4\) for \(u=3\).

2. Let \(B=2\), \(d=b=4\),
   \(T=3/2+t^4\). Then \(\epsilon=-2\), \(k=4\), \(s=1\).
   The same geometric dihedral group has order eight, while the
   arithmetic group is the full semilinear wreath group of order
   sixty-four. Its constants are
   \(\mathbb Q(i,(-2)^{1/4})\), of degree eight.

3. Let \(B=-2\), \(d=b=8\),
   \(T=-3/2+t^8\). Then \(\epsilon=2\), \(k=4\), \(s=2\).
   The constants have degree sixteen; the geometric group has order
   sixteen and the arithmetic group order 256. The exact constraint is
   \(\sum v_i\equiv(1-(2/u))/2\pmod2\).

The companion zero-base theorem is recovered by setting
\(\lambda=0\), \(\mu=\infty\). This appendix also applies, with
the identical proof, to any monic coprime real polynomials of degrees
\(n,n-1\) having squarefree fibers over every real parameter and at
infinity, spectral group \(S_n\), and the singleton/difference
valuations used in Section 4. No such broader family is claimed
without checking those hypotheses.
