# Laguerre groups under parameter covers of arbitrary length

Related proof: [Exact preservation from branch intersections](parameter-branch-intersection.html).

## 1. Definition and exact theorem {#laguerre-positive-branch-covers-theorem}

Use the monic normalization
\[
 \mathcal L_n(Y;s)=(-1)^n n! L_n^{(s)}(Y)
                 =(-1)^n C_n(s+n;Y).
\]
Fix \(n,d\ge1\), \(A\in\mathbb C^*\), and real \(B\le0\).
Let \(R(t)\in\mathbb R(t)\) be nonconstant, with all its finite
branch values in \([0,\infty)\). Then the following is a complete
classification of
\[
                         \mathcal L_n(A X^d+B;R(t)).        \tag{1}
\]
For arithmetic conclusions assume \(A,B,R\) rational.

**Theorem.** Outside the case \(n=2,B=-1/4,d\) even,
polynomial (1) is geometrically irreducible, with exact geometric
group \(C_d\wr S_n\). Its exact arithmetic group is
\[
              C_d^n\rtimes(S_n\times(\mathbb Z/d)^*),
\]
and its constant field is exactly \(F_d=\mathbb Q(\zeta_d)\).
The root action is \((i,j)\mapsto(\sigma(i),uj+v_i)\), and
the orders are \(d^n n!\) and \(d^n n!\varphi(d)\).

For \(n=2,B=-1/4,d=2e\), there are exactly two geometric
irreducible factors of degree \(d\), up to a nonzero scalar:
\[
                   A X^{2e}\pm\sqrt A X^e-R(t)-7/4.         \tag{2}
\]
The geometric joint group has order \(2e^2\). The exact
arithmetic constants are \(K=F_d(\sqrt A)\), and the full
arithmetic action is
\[
 (i,j)\longmapsto(\sigma(i),uj+v_i),\qquad
 (-1)^{v_i}=\operatorname{sgn}(\sigma)
                         \frac{\tau(\sqrt A)}{\sqrt A},
 \quad i=1,2,                                             \tag{3}
\]
where \(\tau\in\operatorname{Gal}(K/\mathbb Q)\) and
\(\tau(\zeta_d)=\zeta_d^u\). Its order is
\(2e^2[K:\mathbb Q]\). For square \(A\in\mathbb Q^*\),
the two factors in (2) are separately irreducible over
\(\mathbb Q(t)\); for nonsquare \(A\), their product is
irreducible over \(\mathbb Q(t)\). If \(A\) is nonsquare and
\(\Delta_A\) is its quadratic fundamental discriminant,
\([K:\mathbb Q]=\varphi(d)\) when \(|\Delta_A|\mid d\),
and \(2\varphi(d)\) otherwise. This also explicitly evaluates
the quadratic character in (3). Geometrically take \(\tau=1\).
Degree zero is a unit.

## 2. Proof

For every real \(s\ge0\), Laguerre orthogonality with weight
\(Y^s e^{-Y}\) on \((0,\infty)\) gives \(n\) distinct
strictly positive roots. Thus every radicand \((y_i-B)/A\)
is nonzero. The entire polynomial \(\mathcal L_n(AX^d+B;s)\)
has simple roots in \(X\) and constant nonzero leading
coefficient. Its splitting field is unramified at every \(s\ge0\).

The normal closure of \(s=R(t)\) can therefore share at most
the branch point infinity with this full splitting field. The
branch-intersection theorem proves geometric linear disjointness.
Its arithmetic-transfer part preserves the full arithmetic action,
the exact constants, and the individual root orbits. Consequently
it suffices to use the already completed affine spectral-power
classification over \(\mathbb C(s)\) and \(\mathbb Q(s)\).
That classification gives the full group in every degree and shift,
apart from precisely the even-power quadratic exception displayed
here. The explicit quadratic factorization is checked by multiplying
(2), using
\(\mathcal L_2(Y;s)=Y^2-2(s+2)Y+(s+1)(s+2)\).
Each geometric factor remains irreducible by the preserved orbit
calculation, and conjugation of \(\sqrt A\) exchanges them.
This proves every case, including the arithmetic factorization.

## 3. Explicit parameter maps

The theorem includes every tower
\[
 R_0(t)=t,\qquad R_j(t)=R_{j-1}(t)^{m_j}+a_j,
 \qquad m_j\ge1,\quad a_j\ge0,
\]
with arbitrary length and exponents. It also includes
\(R(t)=b^b-\prod_{j=0}^{b-1}(t-j)\), \(b\ge2\).
The branch-value verification is in the shared method note.
These statements concern function fields with a transcendental
parameter; they make no assertion at every numerical specialization.

## 4. Sources and exact proof dependency

Laguerre orthogonality is recorded in NIST DLMF
[18.3](https://dlmf.nist.gov/18.3). The uncomposed exact
classification is proved in the Atlas's
[Laguerre affine-power proof](laguerre-affine-powers.html) and
[explicit affine actions, Sections 7--8](charlier-laguerre-affine-actions.html).
The new extension is proved above using the accompanying
branch-intersection theorem. The quadratic constant-field criterion
is as in Brian Conrad, *Quadratic characters associated to quadratic
fields*, <https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf>.
