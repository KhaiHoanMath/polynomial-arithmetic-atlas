# Every rational nonzero base for quadratic big q-Hermite powers

Research proof, 13 December 2026, second research round. This completes
an unbounded-degree slice of the Atlas's partially determined fixed-base
composition family. No historical-priority claim is made.

## 1. Exact normalization and complete statement

Use
\[
 P_0=1,\quad P_1=Y-a,\quad
 P_{j+1}=(Y-aq^j)P_j-(1-q^j)P_{j-1}.
 \tag{1}
\]
Thus the degree-two seed is exactly
\[
 P_2(Y;a,q)=(Y-a)(Y-qa)-(1-q)
 =Y^2-(1+q)aY+qa^2+q-1.
 \tag{2}
\]
Fix \(q\in\mathbb Q\setminus\{0,1\}\), \(B\in\mathbb Q\),
and \(d,b\ge1\). Set
\[
 F_{q,B,d,b}(X,t)=P_2(B+X^d;t^b,q).
 \tag{3}
\]

**Theorem.** Every polynomial (3) is irreducible over
\(\mathbb C(t)\), hence over \(\mathbb Q(t)\). Its exact groups
are determined by the following disjoint cases.

1. **Cyclic case:** \(q=-1,B=0\). Then
   \[
   F=X^{2d}-t^{2b}-2.
   \tag{4}
   \]
   The geometric group is \(C_{2d}\), the constants are
   \(\mathbb Q(\zeta_{2d})\), and the arithmetic group is the full
   affine action \(j\mapsto uj+v\) on \(\mathbb Z/(2d)\), of order
   \(2d\varphi(2d)\).

2. **Square-norm curve:** \(B^2=4q/(q-1)\). Put \(h=\gcd(d,2)\).
   The geometric group is
   \[
   H_{d,h}=\{v\in(\mathbb Z/d)^2:v_1+v_2=0\pmod h\}\rtimes S_2,
   \qquad |H_{d,h}|=2d^2/h.
   \tag{5}
   \]
   Constants are \(K=\mathbb Q(\zeta_d,q^{1/h})\), with complete
   arithmetic action specified below.

3. **Every other case:** the geometric group is the full
   \(C_d\wr S_2\), constants are \(\mathbb Q(\zeta_d)\), and the
   arithmetic group is the full semilinear action
   \[
   (i,j)\longmapsto(\sigma(i),uj+v_i),
   \tag{6}
   \]
   with \(\sigma\in S_2\), \(u\in(\mathbb Z/d)^*\),
   \(v\in(\mathbb Z/d)^2\), of order \(2d^2\varphi(d)\).

In case 2, odd \(d\) also gives the full group (6). For even \(d\),
write \(q=e r^2\), with squarefree \(e\in\mathbb Z\) and
\(r\in\mathbb Q^*\). Let \(\Delta=1\) if \(e=1\), and otherwise
let \(\Delta\) be the fundamental discriminant of
\(\mathbb Q(\sqrt e)\). If \(|\Delta|\nmid d\), the arithmetic
group is the full (6), and \([K:\mathbb Q]=2\varphi(d)\).
If \(|\Delta|\mid d\), its exact permutations satisfy
\[
 (-1)^{v_1+v_2}=(\Delta/u),
 \tag{7}
\]
and its order is \(d^2\varphi(d)\), with constants
\(\mathbb Q(\zeta_d)\). The character is trivial for square \(q\).

The exceptional curve is equivalently
\[
 B\in\mathbb Q\setminus\{0,2,-2\},\qquad
 q=B^2/(B^2-4).
 \tag{8}
\]
It never has \(q=-1\) in this rational scope, since that would
require \(B^2=2\).

## 2. The spectral field and norm

Before the parameter power let \(a\) be transcendental, with roots
\(y_1,y_2\) of (2). Their discriminant is
\[
 \Delta_Y(a)=(1-q)^2a^2+4(1-q).
 \tag{9}
\]
It has two distinct nonzero roots, so the spectral group is \(S_2\),
before and after \(a=t^b\). Infinity is unramified, and the two
root slopes at infinity are the distinct nonzero numbers \(1,q\).

Put \(w_i=y_i-B\). Their norm and its discriminant are
\[
 N(a)=w_1w_2=qa^2-(1+q)Ba+B^2+q-1,
 \tag{10}
\]
\[
 \operatorname{disc}_aN=(q-1)((q-1)B^2-4q).
 \tag{11}
\]
Hence the repeated-norm locus is exactly case 2.

## 3. Private simple zeros in every generic case

Assume \(B^2\ne4q/(q-1)\), so the norm zeros are distinct.
We prove that, outside the cyclic case, one is nonzero and is not a
spectral branch point. It then has valuation one on one \(w_i\)
and zero on the other; spectral conjugation gives the other singleton.

For \(q=-1\), the norm is \(-a^2+B^2-2\). If \(B\ne0\) is
rational, its roots are nonzero and distinct. At a spectral branch
point \(a^2=-2\), its value is \(B^2\ne0\), so both are private.

Suppose \(q\ne-1\). A norm zero that is a spectral branch point
forces its double root to be \(Y=B\), hence \(a=2B/(1+q)\).
There is at most one such point. If neither norm zero is zero, at
least one is therefore private and nonzero.

If one norm zero is zero, then \(B^2=1-q\) and \(B\ne0\).
The other is \(a_*=(1+q)B/q\ne0\), and
\[
 2B-(1+q)a_*=-B(q^2+1)/q\ne0.
 \tag{12}
\]
Here rationality, hence reality, of \(q\) excludes \(q^2=-1\).
Thus this second point is unramified and private.

Every nonzero private point lifts unramified under \(a=t^b\).
The two singleton valuations prove that \(w_1,w_2\) are independent
modulo \(d\)-th powers in the spectral splitting field. Kummer
duality gives kernel \(C_d^2\), and the spectral quotient is \(S_2\),
so the full wreath group follows.

## 4. Every relation on the square-norm curve

Assume case 2 and set
\[
 a_0=(1+q)B/(2q),\qquad N(a)=q(a-a_0)^2.
 \tag{13}
\]
Here \(B\ne0\), \(q\ne-1\). The fiber at \(a_0\) is unramified:
\[
 2B-(1+q)a_0=-B(q-1)^2/(2q)\ne0.
 \tag{14}
\]
In the spectral splitting field, at the two points above \(a_0\),
the valuation pairs of \((w_1,w_2)\) are \((2,0)\) and \((0,2)\).
At either point above infinity they are \((-1,-1)\), since both
spectral slopes are nonzero. Therefore a relation
\(w_1^{e_1}w_2^{e_2}\in M^{*d}\) must satisfy
\[
 2e_1=2e_2=0\pmod d,\qquad e_1+e_2=0\pmod d.
 \tag{15}
\]
For odd \(d\) only zero is possible. For even \(d\), the only
nonzero possibility is \((d/2,d/2)\), and the norm (13) supplies it.
Thus the full relation group has order \(h=\gcd(d,2)\).

At \(a=0\), the spectral fiber is simple and
\[
 N(0)=B^2+q-1=(q+1)^2/(q-1)\ne0.
 \tag{16}
\]
Hence the full radical splitting field is unramified at zero. Every
nontrivial subextension of \(\mathbb C(t)/\mathbb C(a)\), \(a=t^b\),
ramifies there, so the fields are linearly disjoint and the group
persists for every \(b\).

For even \(d\), choose \(\beta_i^d=w_i\) with
\[
 (\beta_1\beta_2)^{d/2}=\sqrt q\,(t^b-a_0).
 \tag{17}
\]
This imposes exactly the rotation-parity upper bound (5). The exact
Kummer degree and spectral quotient attain its order, proving the
stated semidirect product and not merely its order.

## 5. Exact arithmetic groups and irreducibility

In generic cases, the visible roots of unity and the full geometric
group attain the semilinear upper bound (6); there are no further
constants. On the norm curve, (17) exhibits \(\sqrt q\) in the
constant field, transforming by \((-1)^{v_1+v_2}\). The quadratic
cyclotomic conductor and Kronecker-character theorem give exactly (7).
The geometric order times the visible constant degree again attains
the upper bound, proving arithmetic exactness.

The full wreath group and (5) are transitive on all \(2d\) roots:
the kernel may add one to one coordinate and subtract one from the
other, and \(S_2\) exchanges the blocks. This proves irreducibility.

For (4), the radicand \(t^{2b}+2\) has simple nonzero zeros. The
valuation one proves full radical degree \(2d\) over \(\mathbb C(t)\).
The splitting field over \(\mathbb Q(t)\) is
\[
 \mathbb Q(\zeta_{2d},(t^{2b}+2)^{1/(2d)}).
 \tag{18}
\]
Its geometric degree and visible roots of unity attain the full
affine upper bound, proving the constant field and arithmetic group.
The cyclic geometric group is transitive, proving irreducibility here
as well. This exhausts all cases in the theorem.

## 6. Examples and exact scope

For \(q=-1/3,B=1,d=2\), multiplying (3) by three gives
\[
 3X^4+(6-2t^b)X^2-(t^b+1)^2\qquad(b\ge1).
 \tag{19}
\]
It is irreducible, with geometric Klein four group, arithmetic
dihedral group of order eight, and constants \(\mathbb Q(\sqrt{-3})\).

For \(q=25/9,B=5/2\), the norm curve again holds, but \(q\) is a
rational square. With even \(d\), geometric and arithmetic groups
have the same rotation-parity restriction, with only the ordinary
cyclotomic multiplier action. In particular \(d=2\) gives
irreducible quartics with arithmetic Klein four group for every \(b\).

For \(q=-1,B=0\), the irreducible family is (4), whose cyclic
geometric group is usually a proper subgroup of the generic wreath
group. Its parameter exponent is \(2b\), as follows directly from
the normalization (2).

The base \(q=0\) is omitted because the earlier zero-base theorem
already classifies it in every seed degree. At \(q=1\), (2) is
\((Y-a)^2\), so its powered composition is a repeated binomial and
is outside the irreducible scope. No classification of every higher
seed degree at a nonzero exceptional base is claimed.

## 7. Sources and predecessor comparison

The recurrence (1) is the classical continuous big q-Hermite recurrence
after monic normalization. Koekoek--Swarttouw, *The Askey-scheme of
hypergeometric orthogonal polynomials and its q-analogue*, equation
(3.18.4), printed page 104, records it:
<https://tudelft.roelofkoekoek.nl/documents/as98.pdf>.
Floreanini--LeTourneux--Vinet, equation (13), independently gives the
same recurrence: <https://arxiv.org/pdf/math/9504217v1>.

The Atlas fixed-complex-base composition record has proved
irreducibility and a finite exceptional-base procedure for the group.
Its zero-base and complete-period statements are separate. The present
proof explicitly exhausts every rational base and rational shift for
the quadratic seed and both powers, and computes all arithmetic
constants. The full geometric wreath group fails precisely in the
stated cyclic case and, for even \(d\), on the square-norm curve.
These are evaluated conclusions, with no branch calculation left to
perform for a stated parameter.

The number-field input is the classical quadratic conductor and
character theorem, proved in Brian Conrad's author note, Lemma 1.1
and Theorems 3.3--3.4:
<https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf>.
Kummer duality is standard; every needed relation is computed above.
