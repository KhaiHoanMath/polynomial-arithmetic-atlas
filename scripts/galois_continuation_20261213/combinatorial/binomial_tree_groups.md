# Complete Galois groups for binomial-tree root potentials

Research proof, 13 December 2026. All degrees, coordinate powers, real
coordinate shifts and real branch pairs are included geometrically; every
rational instance also has its exact arithmetic group and constants.
The spectral recurrence and iterated-monodromy principle have
published predecessors; the proof below supplies the exact Kummer relations,
arithmetic permutation action, and constants for this family. No historical
priority claim is made.

## 1. The family and its graph interpretation

Put
\[
H(Y)=Y-Y^{-1},\qquad P_0(Y)=Y,\quad Q_0(Y)=1,
\]
\[
P_{r+1}=P_r^2-Q_r^2,\qquad Q_{r+1}=P_rQ_r.
\tag{1}
\]
Then \(H^{\circ r}=P_r/Q_r\), where \(P_r,Q_r\in\mathbb Z[Y]\)
are coprime and monic, of degrees \(2^r,2^r-1\). For example,
\[
P_1=Y^2-1,\quad P_2=Y^4-3Y^2+1,\quad
P_3=Y^8-7Y^6+13Y^4-7Y^2+1.
\]

The rooted binomial tree \(\mathcal B_0\) has one vertex; the root of
\(\mathcal B_r\) is joined to the roots of disjoint copies of
\(\mathcal B_0,\ldots,\mathcal B_{r-1}\). It has \(N=2^r\) vertices.
If \(A_r\) is its adjacency matrix and \(o\) its root, then
\[
\det(YI-A_r)=P_r(Y),\qquad
\det(YI-A_{r,\widehat o})=Q_r(Y).
\tag{2}
\]
Thus its characteristic polynomial with root potential \(T\) is
\(P_r(Y)-TQ_r(Y)\). This is a concrete family in the atlas's
one-moving-graph-potential entry.

Fix integers \(r,d,b\ge1\), a real shift \(B\), a nonzero real
multiplier \(\eta\), and distinct branch points
\(\lambda,\mu\in\mathbb R\cup\{\infty\}\), with infinity placed
second if it occurs. Define
\[
T(t)=\begin{cases}
\lambda+\eta t^b,&\mu=\infty,\\[1mm]
(\lambda-\mu\eta t^b)/(1-\eta t^b),&\lambda,\mu\in\mathbb R.
\end{cases}
\tag{3}
\]
Our polynomial over \(\mathbb C(t)\) is
\[
F_{r,d,B}(X,t)=P_r(B+X^d)-T(t)Q_r(B+X^d).
\tag{4}
\]
For a finite branch pair, clearing the denominator gives the primitive
model in \(\mathbb R[t,X]\); its degree in \(X\) over \(\mathbb C(t)\)
is \(Nd\).

Write \(W_r=\operatorname{Aut}(\mathcal T_{2,r})\) for the automorphism
group of the full rooted binary tree of height \(r\), acting on its
\(N\) leaves. Thus
\[
W_1=C_2,\qquad W_r=C_2^{2^{r-1}}\rtimes W_{r-1},\qquad
|W_r|=2^{N-1}.
\tag{5}
\]
The binary preimage tree in (5) is distinct from the binomial graph
\(\mathcal B_r\) in (2).

## 2. Exact geometric group

There are exactly three cases.

**Pole case.** If \(Q_r(B)=0\), let \(1\le\ell\le r\) be the
least integer for which \(H^{\circ\ell}(B)=\infty\). Equivalently,
\(P_{\ell-1}(B)=0\). Partition the \(N\) leaves
into their canonical blocks \(\mathcal C_\ell\) of size \(2^\ell\),
the descendants of the vertices at level \(r-\ell\). Put
\[
V_{d,\ell}=\left\{v\in(\mathbb Z/d)^N:
\sum_{i\in C}v_i=0\pmod d\quad(C\in\mathcal C_\ell)\right\}.
\tag{6}
\]

**Matching affine case.** Suppose \(Q_r(B)\ne0\), \(\mu=\infty\),
and \(\lambda=H^{\circ r}(B)\). Put
\[
h=\gcd(d,b),\qquad \epsilon=-\eta Q_r(B),\qquad
V_h=\{v\in(\mathbb Z/d)^N:\sum_i v_i=0\pmod h\}.
\tag{7}
\]

**Ordinary case.** All remaining parameters.

**Theorem 1.** The polynomial (4) is irreducible over
\(\mathbb C(t)\), and over \(\mathbb Q(t)\) whenever its displayed
parameters are rational. Its exact geometric group is
the following explicitly specified permutation group:

| Case | Geometric group | Order |
|---|---|---|
| Pole | \(V_{d,\ell}\rtimes W_r\) | \(2^{N-1}d^{N-N/2^\ell}\) |
| Matching affine | \(V_h\rtimes W_r\) | \(2^{N-1}d^N/h\) |
| Ordinary | \((C_d)^N\rtimes W_r\) | \(2^{N-1}d^N\) |

On root labels \((i,j)\), with \(i\) a leaf and \(j\in\mathbb Z/d\),
the action is
\[
(i,j)\longmapsto(\sigma(i),j+v_i),\qquad \sigma\in W_r.
\tag{8}
\]
These cases are exhaustive for all real shifts. For rational shifts the
pole list is particularly short: \(B=0\) has \(\ell=1\), while
\(B=\pm1\) has \(\ell=2\) when \(r\ge2\); there are no others.

## 3. Exact arithmetic group and constants

**Theorem 2.** Assume that \(B,\eta\) and the finite branch points
are rational. In the ordinary case, the constant field is
\(\mathbb Q(\zeta_d)\), and the arithmetic group consists of every
permutation
\[
(i,j)\longmapsto(\sigma(i),uj+v_i),
\quad \sigma\in W_r,\quad u\in(\mathbb Z/d)^*,\quad
v\in(\mathbb Z/d)^N.
\tag{9}
\]
Its order is \(2^{N-1}d^N\varphi(d)\).

In the pole case, the constant field is exactly
\(\mathbb Q(\zeta_{2d})\). The arithmetic group consists of (9),
with \(u\in(\mathbb Z/2d)^*\) reduced modulo \(d\) in its action
on \(j\), subject to
\[
\sum_{i\in C}v_i\equiv\frac{u-1}{2}\pmod d
\qquad\text{for every }C\in\mathcal C_\ell.
\tag{10}
\]
Its order is \(2^{N-1}d^{N-N/2^\ell}\varphi(2d)\).

In the matching affine case, let \(\delta^h=\epsilon\), with the
choice and numerical evaluation in Section 7, and put
\[
K=\mathbb Q(\zeta_d,\delta),\qquad
k=[K:\mathbb Q(\zeta_d)],\qquad s=h/k.
\tag{11}
\]
Then \(K\) is the exact constant field, and the arithmetic group
consists of (9) subject to
\[
\sum_i v_i\equiv J(u)\pmod s.
\tag{12}
\]
Section 7 evaluates \(k\) and \(J\) explicitly by the valuations
of \(\epsilon\) and one quadratic character. The order is
\[
2^{N-1}d^N\varphi(d)/s
=\bigl(2^{N-1}d^N/h\bigr)[K:\mathbb Q].
\tag{13}
\]
No unevaluated multiplicative relation or field-containment question
remains in this description.

## 4. The graph recurrence and binary-tree monodromy

### 4.1 Determinants

Coprimality in (1) follows inductively from
\(\gcd(P_r^2-Q_r^2,P_rQ_r)=1\); the degrees and leading coefficients
follow at once. Also
\[
Q_r=\prod_{j=0}^{r-1}P_j.
\tag{14}
\]
For a rooted tree with root-deleted components \(\mathcal U_j\),
write \(p_j\) for each component's characteristic polynomial and
\(q_j\) for that of its root deletion. Schur complementation, initially
over \(\mathbb Q(Y)\), gives
\[
\frac{p(Y)}{q(Y)}=Y-\sum_j\frac{q_j(Y)}{p_j(Y)},\qquad
q(Y)=\prod_j p_j(Y).
\tag{15}
\]
The defining identity for \(H\) telescopes to
\[
H^{\circ r}(Y)=Y-\sum_{j=0}^{r-1}\frac1{H^{\circ j}(Y)}.
\tag{16}
\]
Induction in (15), using (14) and (16), proves (2). Expansion in the
root's diagonal entry then gives \(P_r-TQ_r\).

The binomial-tree spectral recurrence is established literature:
Barrière, Comellas, Dalfó and Fiol, *On the spectra of hypertrees*,
§2 and §3, give the root-deletion decomposition and the recurrence
\(\phi_r(Y)=Y^{2^{r-1}}\phi_{r-1}(Y-Y^{-1})\).
Our proof makes its root-potential ratio explicit.

### 4.2 Critical orbits

The only critical points of \(H\) are \(i,-i\), both simple.
Define positive rational numbers
\[
a_0=1,\qquad a_{j+1}=a_j+a_j^{-1}.
\tag{17}
\]
They are strictly increasing, and
\[
H^{\circ j}(\pm i)=\pm i a_j.
\tag{18}
\]
Thus the two critical orbits are disjoint and neither repeats. The
branch values of \(H^{\circ r}\) are exactly
\[
\{\pm ia_1,\ldots,\pm ia_r\}.
\tag{19}
\]
Indeed a critical point of the composition first maps to one of
\(\pm i\) at some level \(0\le j<r\). No further iterate is critical,
so its ramification index is two, and its image is
\(\pm ia_{r-j}\). In particular all finite real fibers and the fiber
at infinity are unramified. Over the newest branch value \(ia_r\)
the only ramified point is \(i\), of index two.

Let \(L_r/\mathbb C(T)\) be the splitting field of \(P_r-TQ_r\).
The rational map has degree \(2^r\), so its polynomial is irreducible:
the polynomial \(P_r(Y)-TQ_r(Y)\) is primitive and linear in \(T\),
and \(P_r,Q_r\) are coprime. The roots at all levels form the full
binary preimage tree, giving
\(\operatorname{Gal}(L_r/\mathbb C(T))\le W_r\).

We prove equality by induction. The case \(r=1\) is immediate.
The lower-level field \(L_{r-1}\) is contained in \(L_r\), and is
unramified over \(ia_r\). In \(L_r\), inertia over this point is a
single transposition on the leaves. It fixes the entire previous
level, so it exchanges the two children of exactly one vertex at
level \(r-1\). The restriction to \(L_{r-1}\) is surjective onto
\(W_{r-1}\), which is transitive on those vertices. Conjugation
therefore supplies the independent child exchange at every one of
the \(2^{r-1}\) vertices. These exchanges generate the entire kernel
\(C_2^{2^{r-1}}\) in (5), proving
\[
\operatorname{Gal}(L_r/\mathbb C(T))=W_r.
\tag{20}
\]
This is also a direct application of Juul's published iterated-monodromy
criterion, Theorem 3.1; the binary induction above supplies the whole
specialized argument. Since the arithmetic group acts on the same
binary tree, (20) also proves that the arithmetic spectral group over
\(\mathbb Q(T)\) is \(W_r\), with constants exactly \(\mathbb Q\).

### 4.3 Rational poles

The finite poles of \(H^{\circ r}\) are simple. If a rational number
\(B\) first maps to infinity after \(\ell\) steps, its previous
iterate is zero. For \(\ell=1\), \(B=0\); for \(\ell=2\),
\(H(B)=0\), so \(B=\pm1\). For \(\ell\ge3\), a rational iterate
would map to \(1\) or \(-1\), which is impossible because
\(H(Y)=\pm1\) has discriminant five. This proves the exhaustive
rational-pole list. Moreover
\[
P_1(0)=-1,\qquad P_2(1)=P_2(-1)=-1.
\tag{21}
\]

## 5. Complete Kummer relation calculation

### 5.1 Before the parameter cover

Let \(y_i\) be the leaves, so \(H^{\circ r}(y_i)=T\), and put
\(w_i=y_i-B\). We work first over the geometric spectral splitting
field \(M=L_r\). Choose radicals \(\beta_i^d=w_i\).
Kummer theory identifies the radical Galois kernel as the annihilator
of
\[
\mathcal R_d=\left\{e\in(\mathbb Z/d)^N:
\prod_iw_i^{e_i}\in M^{*d}\right\}.
\tag{22}
\]

If \(Q_r(B)\ne0\), at a place over \(T=\infty\) exactly one
\(w_i\) has valuation \(-1\), and all the others have valuation
zero. The reason is that the fiber of \(H^{\circ r}\) over infinity
has \(N\) distinct points, only one of which is infinity, and none
of the finite points equals \(B\). Transitivity of \(W_r\) supplies
each singleton valuation. Consequently \(\mathcal R_d=0\).

Now suppose that \(B\) is a pole of minimal level
\(1\le\ell\le r\). At a place over infinity, one leaf tends to infinity and
one leaf tends to \(B\). The corresponding valuations of the
\(w_i\) are \(-1,+1\), and all others are zero. In the binary tree,
these two leaves have their lowest common ancestor exactly \(\ell\)
steps above them: their \(j\)-th forward images tend to distinct
points for \(j<\ell\), and both tend to infinity for \(j=\ell\).

The \(W_r\)-orbit of this ordered pair consists of all ordered pairs
with that lowest-common-ancestor level. The graph of these pairs is,
in each block \(C\in\mathcal C_\ell\), the complete bipartite graph
between its two halves. In particular its connected components are
exactly the blocks \(C\). The valuation constraints in (22) therefore
force \(e_i\) to be constant on each such block. This uses the precise
orbit structure of \(W_r\), not double transitivity.

Conversely, every block gives a constant norm. Its leaves satisfy
\(P_\ell(Y)-zQ_\ell(Y)=0\), where \(z\) is the vertex above that
block. The degree \(2^\ell\) is even, so evaluation at \(B\) gives
\[
\prod_{i\in C}(y_i-B)=P_\ell(B)=-Q_{\ell-1}(B)^2\ne0.
\tag{23}
\]
For the rational poles this value is \(-1\), by (21).
Constants are \(d\)-th powers over \(\mathbb C\). Thus the relation
module (22) is exactly the free \(\mathbb Z/d\)-module generated by
the block indicators \(\mathbf1_C\), and the Kummer kernel is (6).
This proves that no additional relation has been omitted.

### 5.2 Parameter covers in the pole case

The full radical splitting field is unramified at every finite real
value of \(T\): the spectral fiber is simple by (19), and none of
its leaves equals \(B\), since \(B\) is a pole. Locally each
\(w_i\) is therefore a unit, and adjoining its \(d\)-th roots is
unramified in characteristic zero over the algebraically closed
constant field.

Every nontrivial subextension of the geometric cyclic cover (3) is
ramified at both \(\lambda\) and \(\mu\). At least one of these
is finite and real. Hence that cover is linearly disjoint from the
full radical splitting field. Both the spectral group and the
Kummer kernel in the pole case remain unchanged.

### 5.3 Parameter covers at a nonpole

The spectral field alone is unramified at both branch points, so
its group remains \(W_r\) after every cover (3). For a finite pair,
the cover is unramified above \(T=\infty\); consequently all the
singleton valuations from §5.1 persist and the kernel is full.

For an affine cover, put \(T_0=H^{\circ r}(B)\). If
\(\lambda\ne T_0\), choose a point with
\(t^b=(T_0-\lambda)/\eta\). It is nonzero and the cover is
unramified there. In the simple real fiber over \(T_0\), exactly one
\(w_i\) vanishes, to order one, and all the others are units.
Conjugation again supplies all singleton valuations, proving full
independence.

Finally let \(T=T_0+\eta t^b\). Put \(U=(T-T_0)/\eta=t^b\).
Before the cover, the \(w_i\) are independent in
\(M^*/M^{*d}\), and
\[
\prod_i w_i=P_r(B)-TQ_r(B)=\epsilon U,
\qquad \epsilon=-\eta Q_r(B).
\tag{24}
\]
The extension \(M(t)/M\) has degree \(b\), since \(M\) is
unramified at \(U=0\). If
\(z^d=\prod_iw_i^{e_i}\) in \(M(t)\), a generator \(\tau\)
of this cyclic extension satisfies \(\tau(z)/z\in\mu_d\).
Hence \(z=z_0t^j\), with \(z_0\in M\) and \(b\mid jd\).
Using (24) and independence in \(M^*/M^{*d}\) gives
\[
e_i\equiv jd/b\pmod d\qquad\text{for every }i.
\tag{25}
\]
Conversely, (24) supplies each such relation. Therefore the entire
new relation module is generated by \((d/h)\mathbf1\), where
\(h=\gcd(d,b)\), and its annihilator is precisely (7).

### 5.4 Equality and irreducibility

The norm relations (23) and (24) give the upper permutation groups
in Theorem 1, after normalizing the radicals as in Section 6. The
computed Kummer kernels and spectral quotient \(W_r\) have exactly
their orders, so these upper bounds are attained. This also proves
the displayed semidirect product descriptions.

Each of the groups is transitive on the \(Nd\) roots. In the pole
case a rotation can add one at any chosen leaf and subtract one
at another leaf in its block; those blocks have at least two leaves.
In the matching affine case the same operation is allowed using any
two leaves. The ordinary kernel is already transitive within each
radical fiber. Together with the transitivity of \(W_r\), these
observations prove irreducibility over \(\mathbb C(t)\), and hence
over \(\mathbb Q(t)\) when the parameters are rational.

## 6. Arithmetic equality and exact constants

Throughout this section the parameters are rational, as in Theorem 2.
All splitting fields contain \(\mu_d\), by taking ratios of the
roots in any one radical fiber. An arithmetic automorphism therefore
has the form (9), since it also acts on the binary preimage tree.

In the pole case, independently rescale one radical in each block
by a \(d\)-th root of unity to arrange
\[
\prod_{i\in C}\beta_i=\zeta_{2d}\qquad(C\in\mathcal C_\ell).
\tag{26}
\]
This is possible by (23), and makes \(\mathbb Q(\zeta_{2d})\)
visible in the splitting field. Applying an automorphism to (26)
gives exactly (10). The upper bound has order
\(2^{N-1}d^{N-N/2^\ell}\varphi(2d)\). The geometric degree
multiplied by the degree of the visible constant field is the same
number. Consequently the arithmetic group attains this upper bound
and there are no further constants.

In the matching affine case, rescale the radicals so that
\[
\left(\prod_i\beta_i\right)^{d/h}
=\delta\,t^{b/h},\qquad \delta^h=\epsilon.
\tag{27}
\]
Thus \(K\) in (11) is visible. An automorphism with rotation vector
\(v\) must send \(\delta\) to \(\zeta_h^{\sum v_i}\delta\).
Section 7 identifies precisely the allowed exponents, giving (12).
Again the resulting upper bound (13) is the geometric degree times
\([K:\mathbb Q]\), proving both equality and exactness of constants.

In the ordinary case the unconstrained upper bound (9) is likewise
the geometric degree times \([\mathbb Q(\zeta_d):\mathbb Q]\).
This proves Theorem 2 in all cases.

## 7. Explicit evaluation of the rational radical constants

This section applies to any \(h\mid d\) and
\(\epsilon\in\mathbb Q^*\). It reproduces, with proof, the
cyclotomic-radical calculation used in the earlier zero-base cyclic-cover
appendix. Set \(F_d=\mathbb Q(\zeta_d)\), and choose
\[
\delta=\begin{cases}
\epsilon^{1/h}>0,&\epsilon>0,\\
|\epsilon|^{1/h}\zeta_{2h},&\epsilon<0.
\end{cases}
\tag{28}
\]

If \(\epsilon=1\), then \(k=1\). If \(\epsilon=-1\), then
\(k=2\) exactly when \(h\) is even and \(d/h\) is odd; otherwise
\(k=1\). In these cases put \(s=h/k\) and, for an odd lift of
\(u\in(\mathbb Z/d)^*\), use respectively
\[
J(u)=0,\qquad J(u)=(u-1)/2\pmod s.
\tag{29}
\]

Suppose now that \(|\epsilon|\ne1\). From its rational prime
factorization compute
\[
g=\gcd\{|v_p(|\epsilon|)|:v_p(|\epsilon|)\ne0\},\qquad
q=|\epsilon|^{1/g}\in\mathbb Q_{>0},
\]
\[
a=\gcd(g,h),\qquad m=h/a,\qquad \rho=g/a.
\tag{30}
\]
Let \(D>1\) be the positive squarefree integer representing the
square class of \(q\), and put \(\Delta=D\) for \(D\equiv1\pmod4\),
and \(\Delta=4D\) otherwise. The exact degree is:

| Sign and parity | \(k=[F_d(\delta):F_d]\) |
|---|---|
| \(\epsilon>0\), \(m\) odd | \(m\) |
| \(\epsilon>0\), \(m\) even | \(m/2\) if \(\Delta\mid d\); otherwise \(m\) |
| \(\epsilon<0\), \(m\) odd | \(2m\) if \(h\) even and \(d/h\) odd; otherwise \(m\) |
| \(\epsilon<0\), \(m\) even, and \(4\mid m\) or \(d/h\) even | \(m/2\) if \(\Delta\mid d\); otherwise \(m\) |
| \(\epsilon<0\), \(m\equiv2\pmod4\), and \(d/h\) odd | \(m/2\) if \(\Delta\mid2d\) and \(\Delta\nmid d\); otherwise \(m\) |

In every row \(k\mid h\), and \([K:\mathbb Q]=k\varphi(d)\).
Put \(s=h/k\). With \(\chi_\Delta(u)=(\Delta/u)\) the Kronecker
symbol and any odd lift of \(u\), the character residue is
\[
J(u)=\begin{cases}
0,&\epsilon>0,\ k\ne m/2,\\
a(1-\chi_\Delta(u))/2,&\epsilon>0,\ k=m/2,\\
(u-1)/2,&\epsilon<0,\ k\ne m/2,\\
(u-1)/2+a(1-\chi_\Delta(u))/2,&\epsilon<0,\ k=m/2,
\end{cases}\pmod s.
\tag{31}
\]
The half-degree rows have \(s=2a\).

**Proof.** The classical quadratic cyclotomic criterion and its action are
\[
\sqrt D\in\mathbb Q(\zeta_L)\iff\Delta\mid L,
\qquad \sigma_u(\sqrt D)=\chi_\Delta(u)\sqrt D.
\tag{32}
\]
Conrad's quadratic-character handout proves these facts in Lemma 1.1
and Theorems 3.3--3.4. To exclude all other possible radical relations,
observe that a positive real pure radical in an abelian extension
generates a real Galois extension of \(\mathbb Q\). Its conjugates
are real root-of-unity multiples of itself, so there are at most two,
and its square is rational.

Kummer theory says that \(k\) is the least positive \(j\) with
\(\delta^j\in F_d\), and that \(k\mid h\). If such a \(j\)
exists, divide \(\delta^j\) by its root-of-unity factor in a larger
cyclotomic field. The preceding real-radical observation, and the fact
that the valuations of \(q\) have gcd one, force
\(m\mid2j\). For positive \(\epsilon\), one has
\(\delta^m=q^\rho\in\mathbb Q\). If \(m\) is even,
\(\rho\) is odd and \(\delta^{m/2}\) is a nonzero rational
multiple of \(\sqrt D\). This proves the positive rows.

For negative \(\epsilon\),
\[
\delta^m=q^\rho\zeta_{2a},\qquad
\delta^{m/2}=q^{\rho/2}\zeta_{4a}\quad(m\text{ even}).
\tag{33}
\]
When \(m\) is odd, the first root of unity is absent from \(F_d\)
exactly when \(h\) is even and \(d/h\) odd, giving degree \(2m\)
instead of \(m\). For even \(m\), \(\delta^m\in F_d\), so only
degrees \(m/2\) and \(m\) remain. If \(4a\mid d\), the smaller
degree is precisely the criterion \(\Delta\mid d\). Otherwise
\(m\equiv2\pmod4\), \(d/h\) is odd, and
\(F_d(\zeta_{4a})=F_{2d}\) is quadratic over \(F_d\). Its
nontrivial automorphism negates \(\zeta_{4a}\). Thus
\(\sqrt D\zeta_{4a}\in F_d\) exactly when \(\sqrt D\in F_{2d}\)
but \(\sqrt D\notin F_d\). By (32), this is the last row.

Finally, an extension of \(\sigma_u\) sends
\(\delta\) to \(\zeta_h^j\delta\) precisely when
\[
\zeta_s^j=\sigma_u(\delta^k)/\delta^k.
\tag{34}
\]
The expressions above for \(\delta^k\) give (29) and (31).
In the negative half-degree row where neither factor is in \(F_d\),
use either lift to \(F_{2d}\): changing the lift negates both
\(\sqrt D\) and \(\zeta_{4a}\). Equivalently, replacing \(u\)
by \(u+d\) changes \((u-1)/2\) by \(a\) modulo \(2a\) and
also changes the character contribution by \(a\). Their sum is
unchanged. All other lift-independence assertions follow directly
from the indicated divisibilities. This proves the table and the
complete arithmetic action.

## 8. Examples and scope

For the eight-vertex binomial tree, \(r=3\), the unpowered spectral
group is \(W_3\), of order \(128\), over both \(\mathbb C(t)\)
and \(\mathbb Q(t)\). It is strictly smaller than \(S_8\).

For \(r=3,d=2\), with any parameter cover (3), the shift \(B=0\)
gives geometric order \(128\cdot2^4=2048\) and arithmetic order
\(4096\), with constants \(\mathbb Q(i)\). The shifts \(B=\pm1\)
give geometric order \(128\cdot2^6=8192\) and arithmetic order
\(16384\), again with constants \(\mathbb Q(i)\). These different
groups arise from pair constraints and quartet constraints, respectively.

For \(r=2,B=2,d=b=4\), one has \(Q_2(2)=6\) and
\(H^{\circ2}(2)=5/6\). Take \(\eta=2/3\) and
\(T=5/6+(2/3)t^4\). Then \(h=4\), \(\epsilon=-4\), and
\(\delta=1+i\in\mathbb Q(i)\). The geometric order is
\(8\cdot4^3=512\), the arithmetic order is \(1024\), and the
constant field is \(\mathbb Q(i)\). In contrast, taking \(\eta=1\)
makes \(\epsilon=-6\), yielding constant degree eight and arithmetic
order \(4096\).

The results are function-field theorems: \(t\) remains indeterminate.
They do not assert that every rational numerical potential has these
groups. For example, \(P_2\) itself factors over \(\mathbb Q\) as
\((Y^2-Y-1)(Y^2+Y-1)\). The root-potential family and its cyclic
covers are nevertheless irreducible with the groups proved above.

## 9. Primary sources and contribution boundary

1. L. Barrière, F. Comellas, C. Dalfó and M.A. Fiol,
   *On the spectra of hypertrees*, Linear Algebra and its Applications
   **428** (2008), 1499--1510, DOI
   <https://doi.org/10.1016/j.laa.2007.09.039>.
   Author manuscript inspected: <https://upcommons.upc.edu/bitstreams/5ac0c1fa-3fb7-4a71-9352-ca9d993ab60f/download>.
   Its §2, pp. 3--4, supplies the binary hypertree definition and root
   deletion; §3, pp. 5--6, equations (1)--(5), supplies the adjacency
   recurrence and Boole-map inverse eigenvalue construction. These are
   established inputs, not new spectral claims here.
2. The same authors, *On the hierarchical product of graphs and the
   generalized binomial tree*, Linear and Multilinear Algebra **57**
   (2009), 695--712, DOI <https://doi.org/10.1080/03081080802305381>.
   Its introductory terminology identifies these hierarchical powers
   of \(K_2\) as binomial trees. No theorem from this second paper is
   needed in the supplied proof.
3. J. Juul, *Iterates of generic polynomials and generic rational
   functions*, Transactions of the American Mathematical Society
   **371** (2019), 809--831; author preprint
   <https://arxiv.org/abs/1410.3814v6>, full text
   <https://arxiv.org/pdf/1410.3814>.
   Theorem 3.1, preprint pp. 8--10, gives full iterated symmetric
   monodromy from a simple critical point whose iterates avoid the
   other critical orbits. Theorem 1's unpowered spectral group is a
   specialization of this published result, with a complete binary
   proof in §4.2.
4. H. Lenstra, *Galois Groups of Radical Extensions*, Theorem 1.1,
   <https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf>.
   This is the Kummer duality used in (22).
5. B. Conrad, *Quadratic characters associated to quadratic fields*,
   Lemma 1.1 and Theorems 3.3--3.4,
   <https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf>.
   These supply (32), including the minimal cyclotomic conductor.
6. R. L. Adler and B. Weiss, *The ergodic infinite measure preserving
   transformation of Boole*, Israel Journal of Mathematics **16**
   (1973), DOI <https://doi.org/10.1007/BF02756706>.
   The authors' institutional abstract identifies \(Y-1/Y\) as the
   Boole transformation:
   <https://research.ibm.com/publications/the-ergodic-infinite-measure-preserving-transformation-of-boole>.
   Its ergodic theorem is not used here.

The additional determination in this note is the complete powered
root-potential action for every binomial-tree level: the exact block
relation module for every real pole depth, the exhaustive rational-pole
list and its pair/quartet modules, their
persistence under all covers (3), and the exact arithmetic constants
and permutation constraints. The matching-affine descent and rational
radical table reuse the earlier proved general mechanisms; they are
not presented as new general principles.


