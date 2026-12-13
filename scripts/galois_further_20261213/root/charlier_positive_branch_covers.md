# Charlier groups under parameter covers of arbitrary length

Related proof: [Exact preservation from branch intersections](parameter-branch-intersection.html).

## 1. Definition and complete scope {#charlier-positive-branch-covers-theorem}

Use the monic Charlier polynomial
\[
 C_n(Y;s)=\sum_{j=0}^n\binom nj Y^{\underline j}(-s)^{n-j}.
\]
Fix \(n,d\ge1\), \(A\in\mathbb C^*\), and a real shift
\(B\le0\). Let \(R(t)\in\mathbb R(t)\) be nonconstant.
Require every finite branch value of \(R\) to be strictly positive
if \(B=0\), and nonnegative if \(B<0\). We determine
\[
                         C_n(A X^d+B;R(t)).                 \tag{1}
\]
For arithmetic assertions assume \(A,B\in\mathbb Q\) and
\(R\in\mathbb Q(t)\).

**Theorem.** The following cases are exhaustive in this scope.

1. If \(B<0\), or if \(n=1\), the polynomial is geometrically
   irreducible and has group \(C_d\wr S_n\). Its arithmetic
   group is \(C_d^n\rtimes(S_n\times(\mathbb Z/d)^*)\), and
   its exact constant field is \(F_d=\mathbb Q(\zeta_d)\).
2. If \(B=0\) and \(n\ge3\), put \(J=\gcd(n,d)\). The
   polynomial is geometrically irreducible. Its geometric group is
   \[
   \{(v,\sigma)\in(\mathbb Z/d)^n\rtimes S_n:
                               \sum_i v_i=0\pmod J\}.
   \tag{2}
   \]
   The arithmetic group adds every common multiplier
   \(u\in(\mathbb Z/d)^*\), with the same sum condition.
   The exact constants are \(F_d\), and the orders are
   \(d^n n!/J\) and \(d^n n!\varphi(d)/J\).
3. If \(B=0,n=2\), and \(d\) is odd, the groups and constants
   are the full groups in case 1.
4. If \(B=0,n=2,d=2e\), the two geometric irreducible factors
   are, up to a nonzero scalar,
   \[
                 A X^{2e}\pm\sqrt A X^e-R(t).              \tag{3}
   \]
   Each has degree \(d\). The geometric joint group has order
   \(2e^2\). Its exact arithmetic constants are
   \(K=F_d(\sqrt A)\). All arithmetic root permutations are
   \[
    (i,j)\longmapsto(\sigma(i),uj+v_i),\qquad
    (-1)^{v_i}=\operatorname{sgn}(\sigma)
                         \frac{\tau(\sqrt A)}{\sqrt A},
    \quad i=1,2,                                          \tag{4}
   \]
   where \(\tau\in\operatorname{Gal}(K/\mathbb Q)\) and
   \(\tau(\zeta_d)=\zeta_d^u\). The order is
   \(2e^2[K:\mathbb Q]\). Over \(\mathbb Q(t)\), the two
   factors remain separate exactly when \(A\) is a rational
   square; otherwise their product is irreducible.

The actions in cases 1--3 use the same indexing
\((i,j)\mapsto(\sigma(i),uj+v_i)\), taking \(u=1\)
geometrically. In case 4 the geometric action takes \(\tau=1\).
To evaluate its constant degree, if \(A\) is nonsquare let
\(\Delta_A\) be the fundamental discriminant of
\(\mathbb Q(\sqrt A)\). Then \([K:\mathbb Q]=\varphi(d)\)
when \(|\Delta_A|\mid d\), and \(2\varphi(d)\) otherwise.
For square \(A\), it is \(\varphi(d)\). The character in (4)
is the corresponding quadratic character when \(\sqrt A\in F_d\),
and an independent sign otherwise. Degree zero is a unit.

## 2. Proof of preservation for every stated cover

For every real \(s>0\), the Charlier polynomial is orthogonal
for the positive Poisson measure on \(\{0,1,2,\ldots\}\).
Its spectral roots are therefore simple and strictly positive.
At \(s=0\), the roots are the simple grid \(0,1,\ldots,n-1\).
Thus none equals \(B\le0\) when \(s>0\); none equals
\(B<0\) when \(s=0\). For the entire polynomial
\(C_n(A X^d+B;s)\), all spectral radicands are consequently
nonzero, and the roots in \(X\) are distinct. Its leading
coefficient is the nonzero constant \(A^n\). The splitting field
of the entire polynomial is unramified at each of these parameter
values, including all its radical extensions.

The branch-intersection theorem proves that \(s=R(t)\)
preserves its full geometric group, arithmetic group, constants,
and irreducible-factor orbits. This argument works also in the
geometrically reducible case 4, by using the joint splitting field.

It remains to identify the groups before substitution. The earlier
complete affine-action theorem in the Atlas gives the full wreath
group for every nonzero Charlier shift. At shift zero, its norm is
\(A^{-n}s^n\); the diagonal relation index is
\(J=\gcd(n,d)\), and the normalizing radical
\(A^{-n/J}\) is rational. This gives case 2 and its exact
constants. The linear case is \(AX^d+B-s\), which has full
cyclic group over \(\mathbb C(s)\). The earlier theorem's
explicit quadratic calculation yields cases 3--4; multiplying the
two expressions in (3) directly verifies the factorization.
Preservation of each orbit proves their irreducibility after the
allowed covers. Thus no unevaluated relation lattice or subgroup
remains in the theorem.

## 3. Explicit unbounded parameter families

Every tower \(R_0=t\),
\(R_j=R_{j-1}^{m_j}+a_j\), with \(m_j\ge1\) and all
\(a_j>0\), works for every shift \(B\le0\). If \(B<0\),
one may allow all \(a_j\ge0\). The length and every exponent
are unrestricted. The covers
\(b^b-\prod_{j=0}^{b-1}(t-j)\), \(b\ge2\), work as well.

This result completes these parameter-cover families; it does not
assert preservation for arbitrary rational maps or at all numerical
specializations of the parameter.

## 4. Sources and prior exact input

The positive Charlier measure is recorded in NIST DLMF Sections
[18.19](https://dlmf.nist.gov/18.19) and
[18.20](https://dlmf.nist.gov/18.20). The exact uncomposed group,
including its low-degree exceptions, is proved in the Atlas's
[Charlier affine-power proof](charlier-affine-powers.html),
[Laguerre affine-power proof](laguerre-affine-powers.html), and
[explicit affine actions, Sections 7--8](charlier-laguerre-affine-actions.html).
The new extension is the complete branch-intersection argument in
Section 2 and the accompanying shared-method note. The quadratic
constant criterion is the classical conductor criterion, as in
Brian Conrad, *Quadratic characters associated to quadratic fields*,
<https://math.stanford.edu/~conrad/676Page/handouts/quadchar.pdf>.
